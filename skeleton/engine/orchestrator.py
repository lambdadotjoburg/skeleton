import asyncio

from .ready import ready
from .portal import open
from .watch import watch

from pathlib import Path
from typing import Callable
from watchfiles import Change

from ..runtime.service import Service
from ..runtime.process import Process
from ..runtime.config import RuntimeConfig

# CLEAN UP THIS CODE!
class Orchestrator:

    def __init__(self, config: RuntimeConfig) -> None:

        self.config = config

        self.processes: dict[Service, Process] = {}

        self.watchers: dict[Service, asyncio.Task[None]] = {}

        gateway = config.repository.gateway
        backend = config.repository.backend
        frontend = config.repository.frontend

        self.processes[Service.GATEWAY] = Process(
            gateway.command(
                cwd=config.cwd,
                core=config.core,
                services=config.services,
            )
        )

        if frontend is not None:
            self.processes[Service.FRONTEND] = Process(
                frontend.command(mode=config.mode)
            )

        if backend is not None:
            self.processes[Service.BACKEND] = Process(
                backend.command(mode=config.mode)
            )

    async def monitor(self) -> int:

        try:

            print("running skeleton orchestrator ...")

            await self.start()
            await self.start_watchers()
            await self.supervise()

            return 0

        finally:

            print(
                "Gracefully Terminating Skeleton Processes ...",
                flush=True,
            )

            await self.stop_watchers()
            await self.terminate()

    async def start(self) -> None:

        repository = self.config.repository

        gateway = repository.gateway
        backend = repository.backend
        frontend = repository.frontend

        # Gateway

        await self.processes[Service.GATEWAY].start()

        await ready(
            process=self.processes[Service.GATEWAY],
            url=f"{gateway.url.resolve()}/ping",
            name=Service.GATEWAY,
            mode=self.config.mode,
        )

        # Frontend

        if frontend is not None:

            await self.processes[Service.FRONTEND].start()

            await ready(
                process=self.processes[Service.FRONTEND],
                url=frontend.url.resolve(),
                name=Service.FRONTEND,
                mode=self.config.mode,
            )

        # Backend

        if backend is not None:

            await self.processes[Service.BACKEND].start()

            await ready(
                process=self.processes[Service.BACKEND],
                url=f"{backend.url.resolve()}/openapi.json",
                name=Service.BACKEND,
                mode=self.config.mode,
            )

        # Display URLs

        from .info import print_url_info

        print_url_info(
            services={
                Service.GATEWAY: gateway.url,
                **(
                    {Service.BACKEND: backend.url}
                    if backend is not None else {}
                ),
                **(
                    {Service.FRONTEND: frontend.url}
                    if frontend is not None else {}
                ),
            }
        )

        # Open portals

        if backend is not None:
            open(
                service=Service.BACKEND,
                url=backend.url,
                portal=backend.portal,
            )

        if frontend is not None:
            open(
                service=Service.FRONTEND,
                url=frontend.url,
                portal=frontend.portal,
            )

        open(
            service=Service.GATEWAY,
            url=gateway.url,
            portal=gateway.portal,
        )

    async def supervise_process(
        self,
        service: Service,
        process: Process,
    ) -> None:

        returncode = await process.wait()

        raise RuntimeError(
            f"{service} process exited unexpectedly "
            f"(exit code: {returncode})."
        )

    async def supervise(self) -> None:

        process_tasks = [
            asyncio.create_task(
                self.supervise_process(service, process),
                name=f"{service} supervisor",
            )
            for service, process in self.processes.items()
        ]

        tasks = [
            *process_tasks,
            *self.watchers.values(),
        ]

        try:

            done, _ = await asyncio.wait(
                tasks,
                return_when=asyncio.FIRST_COMPLETED,
            )

            for task in done:
                task.result()

                raise RuntimeError(
                    "A supervised task stopped unexpectedly."
                )

        finally:

            for task in process_tasks:
                if not task.done():
                    task.cancel()

            await asyncio.gather(
                *process_tasks,
                return_exceptions=True,
            )

    async def terminate(self) -> None:

        for process in reversed(
            list(self.processes.values())
        ):
            await process.stop()

    async def stop_watchers(self) -> None:

        tasks = list(self.watchers.values())

        for task in tasks:
            if not task.done():
                task.cancel()

        await asyncio.gather(
            *tasks,
            return_exceptions=True,
        )

        self.watchers.clear()

    # split into two separate watches!
    async def start_watchers(self) -> None:

        # backend configured watcher!

        backend = self.config.repository.backend

        if backend is not None and backend.reload.enabled:

            reload = backend.reload

            directories = tuple(
                backend.root / directory
                for directory in reload.directories
            )

            extensions = {
                extension.lower()
                for extension in reload.extensions
            }

            watch_filter: Callable[[Change, str], bool] = (

                lambda change, path: (

                    Path(path).suffix.lower() in extensions
                )
            )

            async def backend_ready() -> None:

                await ready(
                    process=self.processes[Service.BACKEND],
                    url=f"{backend.url.resolve()}/openapi.json",
                    name=Service.BACKEND,
                    mode=self.config.mode,
                )

            self.watchers[Service.BACKEND] = asyncio.create_task(
                watch(
                    process=self.processes[Service.BACKEND],
                    directories=directories,
                    watch_filter=watch_filter,
                    ready=backend_ready,
                    name="Backend",
                ),
                name="Backend watcher",
            )

        # gateway cerfile + keyfile watcher!

        gateway = self.config.repository.gateway
        tls = gateway.tls

        if tls is not None and tls.configured:

            certfile = tls.ssl_certfile
            keyfile = tls.ssl_keyfile

            if certfile is None or keyfile is None:
                raise ValueError(
                    "Gateway TLS requires both certificate and key files!"
                )

            paths = {
                (self.config.cwd / certfile).resolve(),
                (self.config.cwd / keyfile).resolve(),
            }

            directories = tuple(
                {
                    path.parent
                    for path in paths
                }
            )

            def gateway_filter(change: Change, path: str) -> bool:
                return Path(path).resolve() in paths

            async def gateway_ready() -> None:
                await ready(
                    process=self.processes[Service.GATEWAY],
                    url=f"{gateway.url.resolve()}/ping",
                    name=Service.GATEWAY,
                    mode=self.config.mode,
                )

            self.watchers[Service.GATEWAY] = asyncio.create_task(
                watch(
                    process=self.processes[Service.GATEWAY],
                    directories=directories,
                    watch_filter=gateway_filter,
                    validate=tls.validate,
                    ready=gateway_ready,
                    name="Gateway TLS",
                ),
                name="Gateway TLS watcher",
            )

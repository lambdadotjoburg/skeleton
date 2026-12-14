import sys

import dataclasses

from ..runtime.config import RuntimeConfig

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class Engine:

    config: RuntimeConfig

    def on_interrupt(self) -> None:
        
        print(
            "\nSkeleton orchestrator interrupted!",
            "\nshutdown complete!",
            flush=True,
        )

    def on_error(self, error: Exception) -> int:
        
        print(
            "\nOrchestration failed:"
            f"\n{error}",
            file=sys.stderr,
        )

        return 1

    def run(self) -> int:

        from .run import run

        return run(
            operation=self.start(self.config),
            on_error=self.on_error,
            on_interrupt=self.on_interrupt,
        )

    async def start(self, config: RuntimeConfig) -> int:

        import shutil

        from .config import dump_runtime_config

        created = False

        try:
            # 1. Validate TLS configuration.
            gateway = config.repository.gateway

            if gateway.tls is not None:
                gateway.tls.validate()

            # 2. Create temporary runtime configuration.
            created = not config.skeleton.exists()

            config.skeleton.mkdir(parents=True, exist_ok=True)

            if not config.skeleton.is_dir():
                raise NotADirectoryError(
                    "Runtime config path is not a dir: "
                    f"{config.skeleton}"
                )

            dump_runtime_config(config)

            frontend = config.repository.frontend

            if frontend is not None:

                from .config import dump_webpack_config

                dump_webpack_config(
                    frontend.webpack.resolve(
                        mode=config.mode,
                        profile=config.profile
                    )
                )

            # 3. Start and supervise processes.
            from .orchestrator import Orchestrator

            return await Orchestrator(config).monitor()

        finally:

            if created and config.skeleton.exists():

                shutil.rmtree(config.skeleton)

                print("skeleton config removed!", flush=True)
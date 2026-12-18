import dataclasses

from pathlib import Path

@dataclasses.dataclass(
    frozen=True,
    kw_only=True,
)
class NodeLayout:

    root: Path

    @property
    def package(self) -> Path:
        return self.root / "package.json"
    
    @property
    def npm(self) -> str:

        import shutil
        
        # npm = "npm.cmd" if os.name == "nt" else "npm"
        # gets npm from ENV vars!
        npm = shutil.which("npm")
    
        if npm is None:
            raise FileNotFoundError(
                "npm was not found:\n"
                "Install Node.js & npm first!"
            )

        return npm

    @property
    def node(self) -> str:

        import shutil

        node = shutil.which("node")

        if node is None:
            raise FileNotFoundError(
                "Node.js was not found:\n"
                "Install Node.js first!"
            )

        return node

    @property
    def node_modules(self) -> Path:
        return self.root / "node_modules"

    def npm_install_command(
        self,
        *,
        workspaces: list[str] | None = None,
    ) -> list[str]:
        
        command = [self.npm, "install"]

        if workspaces is not None:

            command.extend(
                f"--workspace={workspace}"
                for workspace in workspaces
            )

        return command

    def install(
        self,
        *,
        description: str,
        dry: bool = False,
        verbose: bool = False,
        workspaces: list[str] | None = None,
    ) -> int:

        if not self.package.is_file():

            print(
                "Package manifest not found:\n"
                f"{self.package}"
            )

            return 1

        command = self.npm_install_command(workspaces=workspaces)

        if dry:

            from ..utils.display import display

            display(
                description=description,
                command=command,
                cwd=self.root,
            )

            return 0

        from ..environment.runner import run

        return run(
            command=command,
            cwd=self.root,
            verbose=verbose,
            check=False,
            description=description,
        )

    
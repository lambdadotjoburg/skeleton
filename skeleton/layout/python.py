from pathlib import Path

from ..environment.resolver import resolve_interpreter

from ..environment.resolver import Resolver

class PythonLayout:

    root: Path
    
    resolver: Resolver = staticmethod(resolve_interpreter)

    @property
    def main(self) -> Path:
        return  self.root / "main.py"

    @property
    def module(self) -> str:
        return self.main.stem

    @property
    def venv(self) -> Path:
        return self.root / ".venv"

    @property
    def venv_python(self) -> Path:
        return self.resolver(self.venv)

    @property
    def pyproject(self) -> Path:
        return self.root / "pyproject.toml"

    # -----------------------------------------------------------------------
    # pip
    # -----------------------------------------------------------------------

    def pip_install_command(
        self, *,
        editable: bool = False,
    ) -> list[str]:

        command = [
            str(self.venv_python),
            "-m",
            "pip",
            "install",
        ]

        if editable:
            command.append("-e")

        command.append(".")

        return command

    def install(
        self, *,
        description: str,
        editable: bool = False,
        dry: bool = False,
        verbose: bool = False,
    ) -> int:

        python = self.venv_python

        if not python.is_file():

            print(
                "Backend venv missing or incomplete:\n"
                f"{python}\n"
                "Run skeleton --init first."
            )

            return 1

        command = self.pip_install_command(editable=editable)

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

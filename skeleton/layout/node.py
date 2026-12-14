from pathlib import Path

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
    
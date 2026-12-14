## Client Project Structure

A client project consists of three main directories:

- `backend/` - (optional) Python backend API application.
- `frontend/` - (optional) TypeScript frontend, including static assets.
- `plugins/` - (optional) skeleton command-line extension point.

These folder names depend on the client's `skeleton.json` config,
and are created for the first time after project initialization!

The project root also contains `README.md`, `LISENCE` & `.gitignore` files.

Dependency installation creates a backend `.venv/` & frontend `node_modules/` directory.

The exact structure depends on the selected frontend profile & project config.

The framework does NOT manager client project dependencies.

The client's backend boilerplate includes `pyproject.toml`

The client's frontend boilerplate includes `package.json`

Optional VSCode settings are generated in `.vscode/`.

To generate the optional `.vscode` settings for pylance support, run:

```bash
skeleton --vscode --feature pylance
```

To generate the optional `.vscode` settings for markdown support, run:

```bash
skeleton --vscode --feature markdown
```
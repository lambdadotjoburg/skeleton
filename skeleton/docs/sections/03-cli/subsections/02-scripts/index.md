## Client-defined scripts

Skeleton exposes client-defined npm scripts through `--script`,
allowing scripts in the frontend, workspace root, or individual
workspace packages to be executed directly.

Define scripts in the relevant `package.json`:

```json
{
    "scripts": {
        "build:packages": "tsc --build",
        "watch:packages": "tsc --build --watch"
    }
}
```

Target the project containing the script:

```bash
skeleton --script frontend build:packages
skeleton --script workspace build:packages
skeleton --script packages client-package build:packages
```

- `frontend` executes scripts from the frontend project.
- `workspace` executes scripts from the root-level workspace.
- `packages` targets an individual workspace package.

Skeleton delegates execution to npm from the selected project's directory.

This provides flexible project-specific automation
without modifying Skeleton's built-in operations,
such as `--start`, `--dist`, and `--preview`.
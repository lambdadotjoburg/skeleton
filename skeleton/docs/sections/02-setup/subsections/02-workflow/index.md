## Workflow

Skeleton provides individual commands for managing the application lifecycle.

### Configure

```bash
skeleton --config frontend --profile <profile>
```

Generates project config for the selected frontend profile.

### Initialize

```bash
skeleton --init
```

Creates the app structure from the framework's boilerplate.

### Install

```bash
skeleton --install
```

Installs frontend & backend dependencies.

### Start

```bash
skeleton --start
```

Starts the app services.

### Common Flags

Most commands support additional execution flags:

| Flag        | Purpose                                         |
|-------------|-------------------------------------------------|
| `--dry`     | Previews an operation without applying changes. |
| `--verbose` | Displays additional execution information.      |

Flags are command-specific. Use `--help` to inspect their availability.
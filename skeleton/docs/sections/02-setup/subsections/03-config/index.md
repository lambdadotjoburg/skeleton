## Configuration

Skeleton uses `skeleton.json` as the authoritative configuration file for a client project.

Project config is managed through the `--config` operation,
which supports both command-line & an interactive prompt workflow.

### Incremental Configuration

Config input can be supplied incrementally, allowing clients to configure
individual services & scopes without overwriting existing unrelated settings.

For example, to configure a frontend project:

```bash
skeleton --config frontend \
    --profile vue \
    --dir frontend
```

This configures the frontend profile & frontend project directory.

A more deeply nested configuration can be supplied in the same way:

```bash
skeleton --config --dry --verbose backend \
    --venv .venv \
    --dir backend \
    --host 127.0.0.1 \
    --port 8080 \
    schemas http \
        --routes /api \
        --strip
```

The resulting configuration is merged with existing settings.

Unspecified values are preserved,
while explicitly supplied values
update corresponding settings.

This means clients can configure a project incrementally:

```bash
skeleton --config frontend --profile vue
skeleton --config backend --dir backend
skeleton --config gateway network --port 8443
```

Each input updates only the specified section/scope!

### Configuration Scopes

Skeleton uses hierarchical command scopes to organise configuration.

Root-level flags & arguments are available only before entering a scope.

Scope-level flags & arguments are available only within their respective scopes.

Nested scopes change the active parsing context.

For example:

```bash
skeleton --config \
    --mode development \
    frontend \
        --profile vanilla \
        --dir frontend \
        network \
            --host 127.0.0.1 \
            --port 3000 \
        build \
            --outdir dist
```

Here:

- `--mode` belongs to the root scope.
- `--profile` & `--dir` belong to the frontend scope.
- `--host` & `--port` belong to the frontend network scope.
- `--outdir` belongs to the frontend build scope.

Values are assigned to the configuration section corresponding to their declaration.

Root-level options cannot accidentally be interpreted as scope-level options & vice versa.

### Interactive Configuration

Running `--config` without explicit configuration values starts the interactive configuration workflow.

```bash
skeleton --config
```

Skeleton guides the client through the available configuration scopes & settings.

This is the same workflow used by `--quickstart` when no explicit configuration is supplied.

### Configuration Persistence

Skeleton preserves existing configuration when applying incremental updates.

Only explicitly supplied settings are updated.

Unspecified settings retain their existing values,
allowing clients to configure their projects without
repeatedly supplying the complete configuration.

Operational flags such as `--dry` & `--verbose`
control the operation itself & are not persisted
as project settings.
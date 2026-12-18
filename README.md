# Skeleton Framework

![Skeleton Logo](https://raw.githubusercontent.com/lambdadotjoburg/skeleton/main/skeleton.png)

## Overview

Skeleton is a full-stack application orchestration framework
that combines a Python orchestration layer, a FastAPI reverse-proxy gateway,
and optional services, like a Python backend & a TypeScript frontend.

It provides a structured development workflow for configuring,
initializing, installing, building & running full-stack applications.

Skeleton supports multiple frontend profiles and manages the development
environments, workspaces & tooling required by each application component.

## Technology Ecosystem

Skeleton integrates a collection of technologies to support frontend
development, application orchestration & backend infrastructure.

### Frontend Profiles

Choose from a range of frontend frameworks to build app interfaces,
with each profile integrated into skeleton's development & build workflow.

<table>
    <tr>
        <td width="5%"></td>
        <td align="center" width="80%">
            <img src="https://icon.icepanel.io/Technology/svg/React.svg" height="64" alt="React">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/Solid.js.svg" height="64" alt="SolidJS">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/Svelte.svg" height="64" alt="Svelte">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/Vue.js.svg" height="64" alt="Vue.js">
        </td>
        <td width="15%"></td>
    </tr>
</table>

### Frontend Tooling

The frontend toolchain provides the runtime, language, package management,
and bundling capabilities required to develop & build frontend applications.

<table>
    <tr>
        <td width="5%"></td>
        <td align="center" width="80%">
            <img src="https://icon.icepanel.io/Technology/svg/TypeScript.svg" height="64" alt="TypeScript">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/Webpack.svg" height="64" alt="Webpack">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/Node.js.svg" height="64" alt="Node.js">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/NPM.svg" height="64" alt="NPM">
        </td>
        <td width="15%"></td>
    </tr>
</table>

### Backend Infrastructure

Python provides the foundation for skeleton's orchestration & backend
runtime, while FastAPI powers the gateway & (optional) backend service.

<table>
    <tr>
        <td width="5%"></td>
        <td align="center" width="80%">
            <img src="https://icon.icepanel.io/Technology/svg/Python.svg" height="64" alt="Python">
            &nbsp;&nbsp;&nbsp;
            <img src="https://icon.icepanel.io/Technology/svg/FastAPI.svg" height="64" alt="FastAPI">
        </td>
        <td width="15%"></td>
    </tr>
</table>

## Features

- **Python orchestration** for project configuration, initialization, dependency installation & service execution.
- **FastAPI gateway** for centralizing request routing and communication with backend services.
- **Python backend** for application APIs.
- **Multiple frontend profiles** supports Vanilla TypeScript, React, SolidJS, Vue & Svelte.
- **Webpack tooling** for frontend development & production builds.
- **JSON-based configuration** for project metadata, structure, dependencies, schemas, servers, etc.
- **Command-line interface** for project management, development, versioning, distribution, & cleanup.
- **Plugins & Extension Points** for extending skeleton framework internals like custom commands & scripts.
- **Workspace orchestration** for managing packages in a mono-repo workspace setup.

# Architecture

Skeleton employs a modular, layered architecture
to separate project orchestration, gateway services,
backend APIs, and frontend tooling.

## Layers

Skeleton separates the application into cooperating layers:

| Layer                     | Technology  |
|---------------------------|-------------|
| Orchestration and CLI     | Python      |
| Gateway                   | FastAPI     |
| Backend APIs              | FastAPI     |
| HTTP server               | Uvicorn     |
| HTTP communication        | HTTPX       |
| Frontend                  | TypeScript  |
| Frontend bundling         | Webpack     |
| Development file watching | watchfiles  |
| Dependency management     | pip and npm |

The gateway provides a central entry point for browser requests
and coordinates communication between the frontend and backend.

## Default Ports

The default development config uses the following ports:

| Service                     | Address               |
|-----------------------------|-----------------------|
| Gateway / reverse proxy     | http://127.0.0.1:80   |
| Backend API                 | http://127.0.0.1:8000 |
| Frontend development server | http://127.0.0.1:3000 |

The gateway is the normal entry point for browser access.

For example, the index API endpoint can be accessed through:

```text
http://127.0.0.1:80/api/
```

The corresponding backend endpoint may be available directly at:

```text
http://127.0.0.1:8000/
```

Actual routes depend on the client's `skeleton.json` server & gateway config.

### HTTP & WebSocket Protocols

The gateway supports both HTTP and WebSocket connections.

HTTP connections use `http://` or `https://` when gateway TLS is configured.

WebSocket connections use `ws://` or `wss://` when gateway TLS is configured.

For example, a backend WebSocket endpoint exposed through the gateway can be accessed using:

`ws://127.0.0.1:80/echo`

With TLS configured:

`wss://127.0.0.1:80/echo`

The gateway forwards both HTTP & WebSocket traffic according to the client's configured routes.

Actual ports & routes depend on the client's `skeleton.json` service & gateway config.

## Client Project Structure

A client project consists of two main directories:

- `backend/` - (optional) Python backend API application.
- `frontend/` - (optional) TypeScript frontend, including static assets.

Optional directories are created dependening on the client's configuration:

- `plugins/` - (optional) skeleton command-line extension point.
- `packages/` - (optional) monorepo workspace packages directory.

These folder names depend on the client's `skeleton.json` config,
and are created for the first time after project initialization!

The project root also contains a `README.md`, `LISENCE` and a `.gitignore` file.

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

# Project Setup

Skeleton Framework is distributed through [PyPI](https://pypi.org/project/skeleton-framework/)
and its source code is hosted on [GitHub](https://github.com/lambdadotjoburg/skeleton).

This section covers installing Skeleton, creating a project & configuring its environment.

## Installation

### 1. Requirements

Before getting started, install:

- Node.js & npm.
- Python 3.11 or later & pip.

### 2. .venv

It is recommended to create & activate a Python virtual environment before installing Skeleton.

From your project directory, run:

```bash
python -m venv .my-venv
```

Activate the environment using the command for your shell:

**Windows CMD**

```bat
.my-venv\Scripts\activate.bat
```

**Windows PowerShell**

```powershell
.\.my-venv\Scripts\Activate.ps1
```

**Git Bash**

```bash
source .my-venv/Scripts/activate
```

On **macOS / Linux** do:

```bash
source .my-venv/bin/activate
```

### 3. pip installation

Install Skeleton from PyPI:

```bash
python -m pip install skeleton-framework
```

The installed Python distribution provides the `skeleton` command.

## Quickstart

Create or enter an empty directory for your application:

```bash
mkdir my-app
cd my-app
```

Use the `quickstart` operation to configure & initialize
a client project & install its dependencies, for example:

```bash
skeleton --quickstart --profile solid
```

The frontend profile is optional.

If omitted, skeleton cli enters into interactive mode.

```bash
skeleton --quickstart
```

Follow the terminal output for service config instructions.

To run the application:

```bash
skeleton --start
```

Follow the terminal output & open the app at the advertized local address.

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

# Command Line Interface

Skeleton provides commands for managing the client project lifecycle,
from initial configuration and dependency installation to running and building the application.

This section covers the available CLI commands, plugins, and client-defined scripts.

## Command-Line Interface

### Help

Display available commands:

```bash
skeleton --help
```

Display help for a specific command:

```bash
skeleton --help --<command>
```

### Project inspection

Inspect the project directory structure:

```bash
skeleton --tree
```

Control the displayed depth:

```bash
skeleton --tree --depth 5
```

Inspect Skeleton documentation:

```bash
skeleton --readme
```

Display a specific documentation section:

```bash
skeleton --readme --section architecture
```

Write documentation to a file/output:

```bash
skeleton --readme --write README.md
```

Or write a documentation section to a file/output:
```bash
skeleton --readme --section architecture --write ARCHITECTURE.md
```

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

## Plugins

Skeleton supports client-defined CLI commands via plugins.

Plugins are Python modules placed inside
the client's configured plugin directory.

The default directory is `plugins/`

The `plugins` directory can be configured:

```bash
skeleton --config plugins --dir "./plugins"
```

The resulting config in `skeleton.json`:

```json
{
    ...

    "plugins": {
        "dir": "./plugins"
    }

    ...
}
```

### Creating a command

Use the `@command` decorator to register a custom command.

```python
from skeleton.cmd.types import Values
from skeleton.cmd.command import Command
from skeleton.context.context import CLIContext
from skeleton.decorators.command import command

@command(
    factory=lambda context: Command.Definition(
        name="custom-client-command",
        description="Custom command using client context!",
        arguments={"arg": "*"},
    ),
)
def custom_client_command(
    *,
    values: Values,
    context: CLIContext,
) -> int:
    print(context.root)
    print(values["arg"])
    return 0
```

## Discovery

Skeleton recursively discovers Python modules
inside the configured plugin directory.

Modules containing a `@command` declaration are imported
and their commands are registered with the CLI.

This allows client projects to add custom commands
without modifying the framework itself.

## Workspace & Package Management

Skeleton supports workspace-level operations for configuring,
initializing, installing, distributing & purging workspace packages.

### Initialize the Workspace

Configure & initialize a root-level workspace before managing packages:

```bash
skeleton --config workspace
skeleton --init workspace
```

### Install Packages

Install workspace dependencies or individual packages:

```bash
skeleton --install workspace
skeleton --install packages client-packages
```

Running `--install packages` without explicitly specifying
(a) package(s) installs **all discovered workspace packages**.

### Create & Remove Packages

Create a new workspace package:

```bash
skeleton --workspace --create client-packages
```

Follow the interactive prompts to provide the package metadata,
including author, version, license & description.

Alternatively, supply the metadata through the command's supported arguments.

Remove an existing package:

```bash
skeleton --workspace --remove client-packages
```

### Distribute & Purge

Build workspace dependencies or individual packages for distribution:

```bash
skeleton --dist workspace
skeleton --dist packages client-packages
skeleton --dist packages
```

Purge generated workspace files and package build artifacts:

```bash
skeleton --purge workspace
skeleton --purge packages client-packages
skeleton --purge packages
```

As with installation, omitting the package name applies
the operation to **all discovered workspace packages**.

### Config Utils

Skeleton provides useful CLI operations for inspecting, generating & reproducing project config.

**`--cli` - Generate CLI config**

The `--cli` operation translates client's config into command-line input strings.

It supports `shell` & `token` formats to feed it back into the `--config` operation for reproducibiliy.

```bash
skeleton --cli --format shell
skeleton --cli --format token
```

**`--cli --template` - Generate a config Template**

The `--template` flag generates a complete, editable `skeleton.json` template.

The template includes the available config structure, scopes &
template variables that a clients app can replace acceptable values:

```bash
skeleton --cli --template --format json --write skeleton.json
```

This provides the user with a fully structured json config as a starting point.

**`--layout` - Inspect Project config**

The `--layout` operation displays the client's current `skeleton.json` configuration.

```bash
skeleton --layout
```

Unlike the generated template, `--layout` displays only settings actually configured by the client.

It does not include internal framework defaults and does NOT automatically expand missing configurations.

# Lifecycle

Skeleton provides commands for maintaining client projects,
managing their versions throughout the application lifecycle,
generating a docker build file recipe & setting up TLS.

## Maintenance

To manage generated project dist, build artifact & outputs, skeleton provides lifecycle commands:

| Command            | Purpose                            |
|--------------------|------------------------------------|
| `skeleton --dist`  | Builds the client distribution.    |
| `skeleton --purge` | Removes generated build artifacts. |

**CAUTION**

`--purge` is destructive & will remove all build artifacts including `node_modules`, if configured!

## Versioning

Use `--bump` to update project versions using semantic versioning.

The `--major`, `--minor`, and `--patch` options accept an optional integer.

If omitted, the selected component increments by one.

```bash
skeleton --bump --major
skeleton --bump --minor 4
skeleton --bump --patch 2
```

Version components follow these rules:

- **Major:** Updates the major component, resets minor & patch to zero.
- **Minor:** Updates the minor component, resets patch to zero.
- **Patch:** Updates only the patch component.

Negative values decrement the selected component, provided the result remains positive.
Otherwise, that component is set to zero. Version components never become negative.

For example:

```bash
skeleton --bump --patch -2
```

Decrements the patch component by two, or sets it to zero if the result would be zero or negative.

Use `--dry` to preview the proposed version without modifying files:

```bash
skeleton --bump --patch --dry
```

Add `--verbose` for additional execution information:

```bash
skeleton --bump --patch --dry --verbose
```

### Targeting project components

In client projects, `--bump` can target individual components:

```bash
skeleton --bump frontend --patch
skeleton --bump backend --minor
skeleton --bump workspace --patch
skeleton --bump packages client-packages --minor
```

Omitting a package name targets all discovered workspace packages.

The operation updates the relevant version metadata:

- **Framework development:** `pyproject.toml`.
- **Backend:** `pyproject.toml`.
- **Frontend & workspace packages:** `package.json`.

Each target is versioned independently.

### Docker Builds

A missing `skeleton.json` file is not (necessarily) required during development.

```bash
skeleton --config frontend --profile <profile>
```

In this case, Skeleton can discover a frontend profile
from the project's frontend app & use default configs
during development.

#### Generating Dockerfile

To generate a dockerfile build script from an existing skeleton project, run:

```bash
skeleton --docker
```

Production builds must be reproducible, thus custom
client configurations must be managed in `skeleton.json`

This ensures that skeleton can behave deterministically
& re-generate an identical project structure during deployment.

Consequently, the Docker build workflow consumes the client's `skeleton.json`
& re-generates the client's skeleton original project from the development config.

**framework defaults may be discovered, but client-specific config must be reproducible**.

#### Deployment Networking

Docker containers must bind services to an externally accessible interface.

Thus, skeleton defaults the generated gateway host `0.0.0.0` rather than the development default `127.0.0.1`

The deployment host can also be explicitly overridden:

```bash
skeleton --docker --host 0.0.0.0
```

Similarly, the gateway port can be overridden:

```bash
skeleton --docker --port 8443
```

These options affect the generated deployment config
without requiring changes to the client's development config.

When TLS is configured, skeleton defaults the gateway port
to `443` unless an explicit port override is supplied.

## Gateway TLS Configuration

Skeleton's gateway supports HTTPS through TLS certificates supplied by the client.

Skeleton does not generate, issue, or renew SSL/TLS certificates.

Clients are responsible for obtaining and maintaining their own
certificate & private-key files from a trusted certificate authority,
using tools such as [OpenSSL](https://www.openssl.org/) or [certbot](https://certbot.eff.org/).

### Configuring TLS

TLS is configured through the gateway's `tls` scope:

```bash
skeleton --config gateway tls \
    --ssl-certfile ./certificates/localhost/localhost-cert.pem \
    --ssl-keyfile ./certificates/localhost/localhost-key.pem
```

Both the certificate and private-key paths must be supplied.

Relative paths are resolved against the client project root.

The resulting configuration is stored in `skeleton.json`:

```json
{
    ...

    "gateway": {
        
        ... 

        "tls": {
            "ssl_certfile": "./certificates/localhost/localhost-cert.pem",
            "ssl_keyfile": "./certificates/localhost/localhost-key.pem"
        }

        ...
    }

    ...
}
```

Once configured, skeleton uses these files when starting the gateway with HTTPS.

### Generating TLS Certificates

Certificate generation and renewal are managed independently of skeleton.

For local development, OpenSSL can generate a self-signed certificate and private key.

First, create a directory for the certificates:

```bash
mkdir -p certificates/localhost
```

Generate the certificate and private key:

```bash
MSYS_NO_PATHCONV=1 openssl req -x509 -newkey rsa:2048 -sha256 \
    -days 365 \
    -nodes \
    -keyout ./certificates/localhost/localhost-key.pem \
    -out ./certificates/localhost/localhost-cert.pem \
    -subj "/CN=localhost" \
    -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
```

This produces:

```text
certificates/
└── localhost/
    ├── localhost-cert.pem
    └── localhost-key.pem
```

Self-signed certificates are suitable for local development & testing,
but are not generally trusted by browsers or external clients.

Skeleton does not manage certbot installation, issuance,
renewal scheduled chronjobs, or cert+key pair storage.

### Automatic Certificate Reload

Skeleton monitors the configured TLS cert+key pair using `watchfiles`.

When changes are detected, skeleton automatically restarts the gateway
so that updated certificates can be loaded without requiring the client
to manually restart the application.

For a successful reload, both the cert+key pairs must be available, valid & compatible.

If certificate renewal fails, or the resulting cert+key pair is invalid/incompatible,
the gateway cannot successfully apply the renewed TLS configuration & does NOT auto-restart.

A file change alone does not guarantee a successful certificate reload.

This allows clients to use external certificate-renewal tools while skeleton handles gateway restart.

# Development

This section covers working on the Skeleton Framework itself,
including repository setup, development operations,
and publishing framework distributions.

## Repository Setup

Clone the repository and enter its directory:

```bash
git clone https://github.com/lambdadotjoburg/skeleton.git
cd skeleton
```

Follow the [Installation](#installation) instructions
to create and activate a virtual environment.

Install the framework in editable mode with development dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Editable installation allows framework source
changes to take effect without reinstalling the package.

## Development Commands

Framework development commands are run from the repository root using `python run.py`.

| Command                 | Purpose                                 |
|-------------------------|-----------------------------------------|
| `python run.py --dist`  | Builds the framework distribution.      |
| `python run.py --demo`  | Creates a demo project & installs dist. |
| `python run.py --purge` | Removes framework build artifacts.      |

To specify a demo project location:

```bash
python run.py --demo --target path/to/demo/project
```

The demo operation creates the project directory,
including its `.venv` environment, and installs
the framework dist into that environment.

## Publish

Install or update Twine & validate the generated artifacts:

```bash
python -m pip install --upgrade twine
python -m twine check dist/*
```

Upload the distribution to TestPyPI first:

```bash
python -m twine upload --repository testpypi dist/*
```

After verifying the TestPyPI installation, upload the **same artifacts** to PyPI:

```bash
python -m twine upload dist/*
```

Use the appropriate API token when prompted. TestPyPI and PyPI require separate credentials.

Never commit API tokens or other publishing credentials to the repository.

Do not rebuild or modify the distribution between the TestPyPI and PyPI uploads.

## Project Status

Skeleton is an experimental framework under active development.

Its goal is to provide a clear, reproducible foundation for full-stack
application development while keeping project configuration, frontend tooling,
backend services, and deployment independently manageable.

Skeleton provides a unified configuration interface, service orchestration,
a reverse-proxy gateway, and project initialization and installation workflows.

## TODO

### 1. API Documentation

- [ ] Evaluate Sphinx for Skeleton's own framework documenting (NOT for client)

### 2. Configuration & Project Management

- [ ] Reduce unnecessary normalization internally, i.e. apply normalization always at the CLI input boundary.
- [ ] Extract common service resolution and selection logic from `--init` and `--install` into reusable helper(s).
- [ ] Client config to be updated throughout project build lifecycle, i.e. reconcile `package.json` and `pyproject.toml` with `skeleton.json`

### 3. Docker & Deployment

- [ ] Complete the multi-stage Docker build workflow.
- [ ] Update `--docker` & `--cli` to reproduce the complete client project configuration.
- [ ] Configure Skeleton's gateway to serve the frontend distribution directly, not from `npx serve`.
- [ ] Ensure production frontend & backend services consume their respective `dist` outputs instead of `src`.

### 4. Project Refactoring

- [ ] Move server-relevant payloads into server package, separate from engine.
- [ ] Extract server & cmd packages into their very own isolated python projects.
- [ ] Independently publish skeleton server and skeleton cmd onto pypi & consume dependencies.

### 5. Gateway & Production Readiness

- [ ] Improve rate limiting, connection limits & denial-of-service mitigation.
- [ ] Complete WebSocket error handling, disconnect-reason propagation & resource cleanup.
- [ ] Harden HTTP request handling, including request limits, header validation & timeout enforcement.
- [ ] Complete WebSocket security, including connection limits, authentication, timeouts & resource management.
- [ ] Review proxy security, including forwarded-header trust, hop-by-hop headers, and request-smuggling considerations.
- [ ] Improve availability through graceful shutdown, worker/process management & crash recovery.
- [ ] Improve operational visibility through logging, health checks & monitoring.

### 6. Publishing & Release

- [ ] Build and install framework distribution in a clean demo project.
- [ ] Test the installed distribution using the standard client workflow.
- [ ] Perform integration testing before publishing releases through Hatch/Twine.
- [ ] Publish a stable major release.

## Licence

Skeleton Framework is proprietary software. Copyright © 2026 lambdadotjoburg.
All rights reserved.

The source code is publicly available for inspection, but public availability
does not grant unrestricted rights to use, modify, or redistribute the framework.

Personal learning, educational activities, and non-commercial experimentation
are permitted under the terms of the root [LICENSE](./LICENSE) file.

Commercial use requires a separate paid licence from the copyright holder.
Redistribution requires prior written permission.

Third-party dependencies remain subject to their respective licences.

For commercial licensing, redistribution requests, or other permissions,
contact [lambdadotjoburg@gmail.com](mailto:lambdadotjoburg@gmail.com).

See the [LICENSE](./LICENSE) file for the complete terms.

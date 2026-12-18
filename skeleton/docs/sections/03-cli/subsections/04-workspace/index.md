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
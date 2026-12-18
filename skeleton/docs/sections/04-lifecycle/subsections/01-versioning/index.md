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
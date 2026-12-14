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
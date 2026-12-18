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
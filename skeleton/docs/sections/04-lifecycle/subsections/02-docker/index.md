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

Thus,
    
    skeleton defaults the generated gateway host:
    
        port `0.0.0.0`
    
... rather than the development default:
    
        port `127.0.0.1`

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
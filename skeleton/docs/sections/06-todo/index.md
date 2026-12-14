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
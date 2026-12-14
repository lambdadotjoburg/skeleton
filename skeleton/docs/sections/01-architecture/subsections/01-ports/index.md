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
http://127.0.0.1:8080/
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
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
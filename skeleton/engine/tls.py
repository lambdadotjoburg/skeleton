import ssl

from ..runtime.mode import RuntimeMode

def create_tls_context(mode: RuntimeMode) -> ssl.SSLContext:

    if mode in (RuntimeMode.DEV, RuntimeMode.PREVIEW):

        context = ssl.SSLContext(
            ssl.PROTOCOL_TLS_CLIENT
        )

        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE

        return context

    return ssl.create_default_context()

from typing import TypeAlias

from urllib.parse import urljoin

from ..runtime.service import Service

from ..payload.url import URL

from ..payload.portal import (
    FrontendPortal,
    BackendPortal,
    GatewayPortal
)

ServicePortal: TypeAlias = (
    FrontendPortal
    | BackendPortal
    | GatewayPortal
)

def open(
    *,
    service: Service,
    url: URL,
    portal: ServicePortal,
) -> None:

    destinations: list[str] = []

    base = f"{url.resolve().rstrip('/')}/"

    if portal.open:
        destinations.append(base.rstrip("/"))

    if isinstance(portal, (GatewayPortal)):

        doc = portal.docs

        if doc is not None:

            if service != Service.GATEWAY or doc.enabled:

                if doc.open:
                    destinations.append(
                        urljoin(
                            base,
                            doc.url.lstrip("/")
                        )
                    )

    elif isinstance(portal, (BackendPortal)):
    
        doc = portal.docs

        if doc is not None and doc.open:

            destinations.append(
                urljoin(
                    base,
                    doc.url.lstrip("/")
                )
            )

    if not destinations:
        return

    import webbrowser

    dashboard = (
        webbrowser.get()
        if portal.browser == "default"
        else webbrowser.BackgroundBrowser(portal.browser)
    )

    for target in destinations:
        dashboard.open(target, new=2)
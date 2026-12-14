import os

from ..payload.url import URL

from ..runtime.service import Service

def print_url_info(services: dict[Service, URL]) -> None:

    color = "\033[96m" if "NO_COLOR" not in os.environ else ""
    reset = "\033[0m" if color else ""

    print(
        "\n",
        f"{color}",
        "SKELETON URL's\n",
        flush=True,
    )

    for service, url in services.items():
        print(
            f"{service.value.title():<9}"
            f"{url.resolve()}",
            flush=True,
        )

    print(f"{reset}\n", flush=True)
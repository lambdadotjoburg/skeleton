from typing import Any

from typing import cast

from collections.abc import Mapping

from ....cmd.types import Rules

from ....validation.validate import validate

from ....validation.metadata import METADATA_RULES
from ....validation.plugins import PLUGINS_RULES
from ....validation.workspace import WORKSPACE_RULES

from ....validation.frontend import (
    FRONTEND_RULES,
    FRONTEND_LIB_RULES,
    FRONTEND_BUILD_RULES,
)

from ....validation.backend import (
    BACKEND_RULES,
    BACKEND_LIB_RULES,
    BACKEND_BUILD_RULES,
)

from ....validation.network import NETWORK_RULES
from ....validation.reload import RELOAD_RULES
from ....validation.schemas import SCHEMA_RULES
from ....validation.tls import TLS_RULES
from ....validation.portal import PORTAL_RULES

from ....utils.normalize import snake_case_to_kebab_case

def normalize(
    values: Mapping[str, Any],
) -> dict[str, Any]:

    return {
        snake_case_to_kebab_case(name): value
        for name, value in values.items()
    }

def validate_init(
    *,
    values: Mapping[str, Any],
    frontend: bool,
    backend: bool,
    plugins: bool,
    workspace: bool,
) -> list[str]:

    errors: list[str] = []

    def mapping(value: object) -> Mapping[str, Any] | None:

        if isinstance(value, Mapping):
            return cast(Mapping[str, Any], value)

        return None

    def section(
        name: str,
        rules: Rules,
        parent: Mapping[str, Any],
        prefix: str,
    ) -> None:

        value = mapping(parent.get(name))

        if value is None:
            return

        errors.extend(
            f"{prefix}{error}"
            for error in validate(
                values=normalize(value),
                rules=rules,
            )
        )

    # Metadata

    section(
        name="metadata",
        rules=METADATA_RULES,
        parent=values,
        prefix="",
    )

    # Plugins

    if plugins:

        section(
            name="plugins",
            rules=PLUGINS_RULES,
            parent=values,
            prefix="",
        )

    if workspace:
    
        section(
            name="workspace",
            rules=WORKSPACE_RULES,
            parent=values,
            prefix="",
        )

    # Frontend

    if frontend:

        section(
            name="frontend",
            rules=FRONTEND_RULES,
            parent=values,
            prefix="",
        )

        frontend_config = mapping(values.get("frontend"))

        if frontend_config is not None:

            section(
                name="lib",
                rules=FRONTEND_LIB_RULES,
                parent=frontend_config,
                prefix="frontend.",
            )

            section(
                name="build",
                rules=FRONTEND_BUILD_RULES,
                parent=frontend_config,
                prefix="frontend.",
            )

            section(
                name="network",
                rules=NETWORK_RULES,
                parent=frontend_config,
                prefix="frontend.",
            )

    # Backend

    if backend:

        section(
            name="backend",
            rules=BACKEND_RULES,
            parent=values,
            prefix="",
        )

        backend_config = mapping(values.get("backend"))

        if backend_config is not None:

            section(
                name="lib",
                rules=BACKEND_LIB_RULES,
                parent=backend_config,
                prefix="backend.",
            )

            section(
                name="build",
                rules=BACKEND_BUILD_RULES,
                parent=backend_config,
                prefix="backend.",
            )

            section(
                name="network",
                rules=NETWORK_RULES,
                parent=backend_config,
                prefix="backend.",
            )

            section(
                name="reload",
                rules=RELOAD_RULES,
                parent=backend_config,
                prefix="backend.",
            )

            schema = mapping(backend_config.get("schema"))

            if schema is not None:

                section(
                    name="http",
                    rules=SCHEMA_RULES,
                    parent=schema,
                    prefix="backend.schema.",
                )

                section(
                    name="ws",
                    rules=SCHEMA_RULES,
                    parent=schema,
                    prefix="backend.schema.",
                )

    # Gateway -- always validate when configured

    gateway_config = mapping(values.get("gateway"))

    if gateway_config is not None:

        section(
            name="tls",
            rules=TLS_RULES,
            parent=gateway_config,
            prefix="gateway.",
        )

        section(
            name="network",
            rules=NETWORK_RULES,
            parent=gateway_config,
            prefix="gateway.",
        )

        portal = mapping(gateway_config.get("portal"))

        if portal is not None:

            section(
                name="docs",
                rules=PORTAL_RULES,
                parent=portal,
                prefix="gateway.portal.",
            )

    return errors
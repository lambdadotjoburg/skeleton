from ..cmd.command import Command

from .context import CLIContext
from .predicates import Predicate

class Authorization:

    def __init__(
        self,
        *,
        context: CLIContext,
        predicates: dict[str, Predicate],
    ) -> None:

        self.context = context
        self.predicates = predicates

    def permits(self, command: Command[CLIContext]) -> bool:

        definition = command.definition

        if definition is None:
            raise RuntimeError(
                "Command definition has not been resolved."
            )

        if not definition.roles:
            return True

        for role in definition.roles:

            predicate = self.predicates.get(role)

            if predicate is not None and predicate(self.context):
                return True

        return False

    def authorize(self, command: Command[CLIContext]) -> None:

        if not self.permits(command):
            raise PermissionError(
                f"Command '--{command.name}' is not permitted."
            )
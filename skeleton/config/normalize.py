from ..utils.normalize import (
    camel_case_to_snake_case,
)

def normalize(name: str) -> str:

    return camel_case_to_snake_case(
        name.replace("-", "_")
    )
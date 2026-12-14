import re

def slug(value: str) -> str:

    value = value.strip().lower()

    value = re.sub(r"[^a-z0-9]+", "-", value)

    return value.strip("-")

def kebab_case_to_snake_case(value: str) -> str:
    
    return slug(value).replace("-", "_")

def snake_case_to_kebab_case(value: str) -> str:

    return slug(value)

def camel_case_to_snake_case(value: str) -> str:

    return re.sub(r"(?<!^)(?=[A-Z])", "_", value).lower()

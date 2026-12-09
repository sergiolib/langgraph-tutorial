from typing import Optional


def exampleNoOptional(name):
    # Lint error, no type safety
    if name is None:
        return "Hello"
    elif type(name) is str:
        return f"Hello {name}"


def exampleOptional(name: Optional[str]):
    # Deprecated as from Python 3.10
    if name is None:
        return "hello"
    elif type(name) is str:
        return f"hello {name}"


def exampleOptionalImplicit(name: str | None):
    # Correct
    if name is None:
        return "Hello"
    elif type(name) is str:
        return f"Hello {name}"

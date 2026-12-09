from typing import Any


def exampleNoAny(x) -> Any:  # pyright: ignore[reportAny, reportExplicitAny]
    # Lint error, no type safety
    return x  # pyright: ignore[reportUnknownVariableType]


def exampleAny(x: Any) -> Any:  # pyright: ignore[reportAny, reportExplicitAny]
    # Deprecated as from Python 3.10
    return x  # pyright: ignore[reportAny]

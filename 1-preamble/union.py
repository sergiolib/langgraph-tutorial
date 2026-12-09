from typing import Union


def exampleNoUnion(x) -> float:
    # Lint error, no type safety
    return float(x * x)


def exampleUnion(x: Union[float, int]) -> float:
    # Deprecated as from Python 3.10
    return float(x * x)


def exampleUnionImplicit(x: float | int) -> float:
    # Correct
    return float(x * x)

from typing import Callable


def square_no_lambda(x: int | float) -> float:
    return float(x * x)


square_lambda: Callable[[int | float], float] = lambda x: float(x * x)

# Mapping
numbers = [1, 2, 3]
cubes = list(map(lambda x: x * x * x, numbers))

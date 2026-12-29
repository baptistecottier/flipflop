"""
FlipFlop Codes - 2025
Puzzle 2: Rollercoaster Heights
"""

from collections.abc import Callable
from functools import lru_cache
from itertools import accumulate, groupby


def preprocessing(puzzle_input: str) -> list[tuple[int, int]]:
    """
    Return the (direction, length) of each run, direction being 1 or -1.
    """
    return [
        (1 if char == "^" else -1, len(list(run)))
        for char, run in groupby(puzzle_input.strip())
    ]


def solver(coasters: list[tuple[int, int]]):
    """
    Yield the answer to each part.
    """
    yield highest_point(coasters, lambda x: x)
    yield highest_point(coasters, lambda x: x * (x + 1) // 2)
    yield highest_point(coasters, fib)


def highest_point(
    coaster: list[tuple[int, int]], metric: Callable[[int], int]
) -> int:
    """
    Return the highest point reached, scoring each run with metric.
    """
    steps = (direction * metric(length) for direction, length in coaster)
    return max(accumulate(steps, initial=0))


@lru_cache
def fib(s: int) -> int:
    """
    Return the s-th Fibonacci number.
    """
    if s in [0, 1]:
        return s
    return fib(s - 1) + fib(s - 2)

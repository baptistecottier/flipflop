"""
FlipFlop Codes - 2025
Puzzle 4: Beach Cleanup
"""

from collections.abc import Callable


def preprocessing(puzzle_input: str) -> list[tuple[int, ...]]:
    """
    Return the (x, y) position of each piece of trash.
    """
    return [
        tuple(map(int, trash.split(',')))
        for trash in puzzle_input.splitlines()
    ]


def solver(trashes: list[tuple[int, int]]):
    """
    Yield the answer to each part.
    """
    yield cnt_step(trashes, sum)
    yield cnt_step(trashes, max)
    yield cnt_step(sorted(trashes, key=sum), max)


def cnt_step(
    trashes: list[tuple[int, int]], func: Callable[[tuple[int, int]], int]
) -> int:
    """
    Return the steps needed to visit each piece of trash in order from (0, 0),
    func giving the steps of a move from its (x, y) distances.
    """
    steps = 0
    x, y = 0, 0
    for nx, ny in trashes:
        steps += func((abs(x - nx), abs(y - ny)))
        x, y = nx, ny
    return steps

"""
FlipFlop Codes - 2025
Puzzle 3: Bush Salesman
"""

from functools import lru_cache


def preprocessing(puzzle_input: str) -> list[tuple[int, ...]]:
    """
    Return each color as a tuple of its three RGB values.
    """
    return [
        tuple(map(int, color.split(',')))
        for color in puzzle_input.splitlines()
    ]


def solver(colors: list[tuple[int, int, int]]):
    """
    Yield the answer to each part.
    """
    yield ','.join(str(c) for c in max(colors, key=colors.count))
    yield sum(label(color) == 'G' for color in colors)
    pointers = {'R': 5, 'G': 2, 'B': 4, 'S': 10}
    yield sum(pointers[label(color)] for color in colors)


@lru_cache
def label(color: tuple[int, int, int]) -> str:
    """
    Return the largest channel, or S if at least two values are equal.
    """
    if len(set(color)) != 3:
        return 'S'
    return "RGB"[color.index(max(color))]

"""
FlipFlop Codes - 2025
Puzzle 1: Banana Contest
"""

from collections.abc import Iterator


def preprocessing(puzzle_input: str) -> list[str]:
    """
    Split the puzzle input into a list of lines.
    """
    return puzzle_input.splitlines()


def solver(bananas: list[str]) -> Iterator[int]:
    """
    Yield the answer to each of the three parts.
    """
    yield sum(banana_score(banana) for banana in bananas)
    yield sum(banana_score(banana, mod=2) for banana in bananas)
    yield sum(banana_score(banana, dep=("ne",)) for banana in bananas)


def banana_score(
    banana: str, mod: int = 1, dep: tuple[str, ...] = ()
) -> int:
    """
    Return the banana score, or 0 if it breaks the mod or dep rule.
    """
    score = sum(banana.count(s) for s in ("ba", "na", "ne"))
    return (
        score
        if score % mod == 0 and all(d not in banana for d in dep)
        else 0
    )

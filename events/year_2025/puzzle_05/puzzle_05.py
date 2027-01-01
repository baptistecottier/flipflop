"""
FlipFlop Codes - 2025
Puzzle 5: Strange Tunnels
"""


def preprocessing(puzzle_input: str) -> str:
    """
    Return the puzzle input unchanged.
    """
    return puzzle_input


def solver(tunnels: str):
    """
    Yield the answer to each part.
    """
    path = get_path(tunnels)
    yield sum(path.values())
    yield "".join(t for t in path if path[t] == 0)
    yield sum(d if t.islower() else -d for t, d in path.items())


def get_path(tunnels: str) -> dict[str, int]:
    """
    Return the total distance travelled in each tunnel, 0 if never taken.
    """
    i = 0
    path = {t: 0 for t in tunnels}
    while i != len(tunnels):
        tunnel = tunnels[i]
        ridx, idx = tunnels.rindex(tunnel), tunnels.index(tunnel)
        path[tunnel] += ridx - idx
        i = ridx + idx - i + 1
    return path

"""Integer lower bound for the closed vertex neighbourhood of a cube.

Run with uv run --no-project harper.py. No third-party packages are required.
"""

from math import comb


def closed_bound(dimension: int, maximum: int) -> list[int]:
    bound = [0, 1]
    for j in range(1, dimension + 1):
        half = 1 << (j - 1)
        previous = bound
        bound = []
        for size in range(min(maximum, 2 * half) + 1):
            # The larger and smaller sections have sizes a and b, respectively.
            best = 2 * half
            for b in range(max(0, size - half), size // 2 + 1):
                a = size - b
                value = max(previous[a], b) + max(previous[b], a)
                if value < best:
                    best = value
            bound.append(best)
    return bound


if __name__ == "__main__":
    n = 13
    majoranas = 2 * n
    odd_dimension = majoranas + comb(majoranas, 3)
    image_bound = closed_bound(n, odd_dimension)[odd_dimension]
    rank = image_bound - 1 - comb(majoranas, 2)
    hessian_rank = 2 * rank - ((1 << n) - 2)
    result = (odd_dimension, image_bound, rank, hessian_rank)
    assert result == (2626, 4496, 4170, 150)
    print(result)

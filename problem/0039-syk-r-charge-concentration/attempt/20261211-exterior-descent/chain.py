"""Extra nine-variable minors, with the same fixed forms as in quintic.py."""
from quintic import C, R, S, basis, minor, system


def matrix(i):
    def x(k, b=0):
        return basis(k, i + b)

    return system([x(3, -2), x(3), x(3, 2), x(0, -1), x(0, 1)], [
        (x(8, -2), {0: C}), (x(8), {1: C}), (x(8, 2), {2: C}),
        (x(5, -1), {0: R, 1: S, 3: C}), (x(5, 1), {1: R, 2: S, 4: C})])


if __name__ == "__main__":
    for i, expected in enumerate([834, 456, 896, 24, 923, 74, 520, 413, 207]):
        m = matrix(i)
        rank, det = minor(m)
        assert rank == len(m[0]) and det == expected != 0
        print(i, len(m[0]), len(m), rank, det)

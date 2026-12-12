"""Exact cyclic minors in the thirteen-variable pair lemma. No random data."""
from functools import cache
from itertools import combinations

from quintic import block, minor, prime, system


@cache
def basis(k, i):
    return [a for a in combinations(range(13), k) if sum(a) % 13 == i % 13]


def form(k, i, seed):
    return {a: pow(j + seed, 11, prime) for j, a in enumerate(basis(k, i), 1)}


C = form(5, 0, 2)
L = form(2, 0, 27)
M = form(2, 1, 41)


def nullspace(matrix):
    """Deterministic basis of the kernel by free columns, over F_1009."""
    a = [row.copy() for row in matrix]
    width = len(a[0])
    pivots, free = [], []
    for j in range(width):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(a)) if a[i][j] % prime), None)
        if pivot is None:
            free.append(j)
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][j], -1, prime)
        a[rank] = [u * inv % prime for u in a[rank]]
        for i in range(rank + 1, len(a)):
            factor = a[i][j] % prime
            if factor:
                a[i] = [(u - factor*v) % prime for u, v in zip(a[i], a[rank])]
        pivots.append(j)
    out = []
    for j in free:
        x = [0] * width
        x[j] = 1
        for i in reversed(range(len(pivots))):
            x[pivots[i]] = -sum(u*v for u, v in zip(a[i], x)) % prime
        assert all(sum(u*v for u, v in zip(row, x)) % prime == 0 for row in matrix)
        out.append(x)
    return out


def reduced(i):
    return basis(5, i)[int(i % 13 == 0):]


@cache
def second(i):
    # Eliminate the boundary line in each E^5, then impose the two cycle
    # equations and L*a + M*b + C*u = 0.
    a, b = reduced(i+1), reduced(i)
    matrix = system([a, b, basis(2, i+1)], [
        (basis(10, i+1), {0: C}), (basis(10, i), {1: C}),
        (basis(7, i+1), {0: L, 1: M, 2: C})])
    return [x[len(a):len(a)+len(b)] for x in nullspace(matrix)]


def images(i, vertex):
    k = (i - vertex) % 13
    action = block(L, reduced(k), basis(7, k))
    final = block({(vertex,): 1}, basis(7, k), basis(8, i))
    for b in second(k):
        y = [sum(u*v for u, v in zip(row, b)) % prime for row in action]
        yield [sum(u*v for u, v in zip(row, y)) % prime for row in final]


def verify():
    for i in range(13):
        rank, det = minor(block(C, basis(4, i), basis(9, i)))
        assert rank == 55
        print("strong", i, rank, det)
    for i in range(13):
        boundary = block(C, basis(3, i), basis(8, i))
        cols = list(images(i, 0)) + list(images(i, 1))
        matrix = [a + list(b) for a, b in zip(boundary, zip(*cols))]
        rank, det = minor(matrix)
        print("pair", i, len(second(i)), len(matrix[0]), rank, det)
        assert rank == len(matrix[0])
    assert sum(len(second(i)) for i in range(13)) == 375


if __name__ == "__main__":
    verify()

"""Exact block verification for the linear maps B -> K/LA on 13 variables."""
from pair import C, L, M, basis, form, nullspace, reduced
from quintic import block, minor, prime, system

N = form(2, -1, 73)


def jbasis(i):
    all_j = basis(6, i)
    line = block(C, basis(1, i), all_j)
    pivot = next(k for k, row in enumerate(line) if row[0])
    return all_j[:pivot] + all_j[pivot+1:]


def equations(i):
    j = jbasis(i)
    matrix = system([j, basis(3, i), reduced(i), basis(2, i)], [
        (basis(11, i), {0: C}),
        (basis(8, i), {0: L, 1: C}),
        (basis(7, i), {0: {(0,): 1}, 2: L, 3: C}),
        (basis(10, i), {2: C})])
    ker = nullspace(matrix)
    print("first", i, len(matrix[0]), len(ker))
    return [x[:len(j)] for x in ker]


def on_kernel(k, i, multiplier, vectors):
    rows = block(multiplier, jbasis(i), basis(k, i + sum(next(iter(multiplier)))))
    return [[sum(u*v for u, v in zip(row, x)) % prime for x in vectors]
            for row in rows]


def verify():
    ker = [equations(i) for i in range(13)]
    assert [len(x) for x in ker] == [1] + [0]*12
    second = [300, 794, 562, 956, 96, 959, 646, 32, 640, 888, 482, 14, 948]
    independent = [554, 341, 893, 956, 153, 300, 846, 375, 686, 947, 561, 397, 488]
    for i in range(13):
        j = (i - 1) % 13
        extra = on_kernel(7, j, {(1,): 1}, ker[j])
        part = system([reduced(i), basis(2, i)], [
            (basis(7, i), {0: L, 1: C}), (basis(10, i), {0: C})])
        extra += [[0]*len(ker[j]) for _ in basis(10, i)]
        mat = [p + q for p, q in zip(part, extra)]
        rank, det = minor(mat)
        print("second", i, len(mat[0]), rank, det)
        assert rank == len(mat[0]) and det == second[i] != 0
        part = block(C, basis(3, i), basis(8, i))
        a = on_kernel(8, j, M, ker[j])
        b = on_kernel(8, (i+1) % 13, N, ker[(i+1) % 13])
        mat = [p + q + r for p, q, r in zip(part, a, b)]
        rank, det = minor(mat)
        print("independent", i, len(mat[0]), rank, det)
        assert rank == len(mat[0]) and det == independent[i] != 0


if __name__ == "__main__":
    verify()

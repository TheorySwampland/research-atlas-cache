from itertools import combinations
from math import factorial
from sympy import Matrix, Rational


for k in range(2, 7):
    n = k + 5
    A = Matrix(k, k + 3, lambda i, j: (j + 1) ** i)
    B = Matrix(k - 1, k + 1, lambda i, j: (j + 1) ** i)
    C = A[:, :4].row_join(A[:, 4:] * B)
    ext = tuple(range(4, n))
    ks = list(combinations(range(n), k))

    def minor(M, cols):
        return M[:, list(cols)].det(method="domain-ge")

    minors = {s: minor(C, s) for s in ks}
    assert {s for s, v in minors.items() if v == 0} == set(combinations(ext, k))
    assert all(v >= 0 for v in minors.values())
    physical = {
        tuple(sorted(set(range(n)) - set(s)))
        for s in combinations(range(n), 4)
        if all(minors[t] == 0 for t in combinations(sorted(set(range(n)) - set(s)), k))
    }
    assert physical == {ext}

    kap = Matrix([[Rational((-1) ** j, factorial(j) * factorial(n - 1 - j)) for j in range(n)]])
    assert C[:, 4:].col_join(kap[:, 4:]).rank() == k
    # Replace top by a positive polynomial on the four inside nodes, vanishing
    # on the k-1 original outside nodes; the new row frame has determinant +1.
    from sympy import prod
    top = Matrix([[prod(i - j for j in range(5, k + 4)) * (-1) ** (k - 1)
                   for i in range(1, k + 4)]])
    adapted = top.col_join(A[: k - 1, :])
    C = adapted[:, :4].row_join(adapted[:, 4:] * B)
    assert all(C[0, j] == 0 for j in ext) and C[0, 0] > 0
    shifted = C.copy()
    shifted[0, :] += kap
    ls, rs = ext[:-1], ext[1:]
    rho, rslope = minor(shifted, ls), minor(shifted, rs)
    mu = -rslope / rho
    opening = C.copy()
    opening[0, n - 1] += (-1) ** (k + 1)
    derivative = minor(opening, rs)
    assert rho != 0 and mu > 0 and derivative > 0
    assert derivative == minor(C[1:, :], ext[1:-1])
    # Determine exact step size from all signed derivatives, not a float
    # positivity filter. Opening and the required kernel shift are linear.
    shifted = opening.copy()
    shifted[0, :] += (derivative / (2 * mu * rho)) * kap
    slopes = {s: minor(shifted, s) - minors[s] for s in ks}
    assert all(slopes[s] > 0 for s in combinations(ext, k))
    h = min([Rational(1)] + [minors[s] / (-2 * v) for s, v in slopes.items()
                            if minors[s] > 0 and v < 0])
    assert all(minors[s] + h * slopes[s] > 0 for s in ks)
    print(f"k={k}: {len(ks)} minors; {k-1} tangent shifts; strict opening verified")

"""Exact check of the real wedge at one positive moment-curve Z."""
from itertools import combinations


def det(rows):
    """Bareiss elimination over integers."""
    a = [list(row) for row in rows]
    previous = sign = 1
    for j in range(len(a) - 1):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            sign = -sign
        d = a[j][j]
        for i in range(j + 1, len(a)):
            for k in range(j + 1, len(a)):
                a[i][k], remainder = divmod(
                    d * a[i][k] - a[i][j] * a[j][k], previous
                )
                assert remainder == 0
            a[i][j] = 0
        previous = d
    return sign * a[-1][-1]


def moment(t, n):
    return tuple(t**k for k in range(n))


bases = list(combinations(range(9), 4))
edges = [(i, (i + 1) % 9) for i in range(9)]
physical = sorted(
    {tuple(sorted(set(a + b))) for a, b in combinations(edges, 2)
     if len(set(a + b)) == 4}
)
z = [moment(t, 8) for t in range(1, 10)]
inside = [moment(t, 4) for t in range(1, 6)]
v, dv = moment(6, 4), (0, 1, 12, 108)
assert len(bases) == 126 and len(physical) == 27
assert all(det([z[i] for i in rows]) > 0 for rows in combinations(range(9), 8))
for tau, eta, count, zero in [
    (0, 0, 105, {"1234", "1245", "2345"}),
    (1, 0, 121, {"2345"}),
    (0, 1, 121, {"1234"}),
    (1, 1, 125, set()),
]:
    cols = inside + [
        tuple(10000 * (100 * a + j * b) + j*j*(eta*y - tau*x)
              for a, b, x, y in zip(v, dv, inside[0], inside[-1]))
        for j in range(1, 5)
    ]
    minors = [det([cols[i] for i in rows]) for rows in bases]
    assert min(minors) >= 0 and sum(m > 0 for m in minors) == count
    y = [[sum(cols[i][k] * z[i][j] for i in range(9)) for j in range(8)]
         for k in range(4)]
    brackets = {
        "".join(str(i + 1) for i in rows): det(y + [z[i] for i in rows])
        for rows in physical
    }
    assert all(x >= 0 for x in brackets.values())
    assert {s for s, x in brackets.items() if not x} == zero
    print(tau, eta, count, sorted(zero))

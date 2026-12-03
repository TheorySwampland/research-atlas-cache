"""Exact corank-one rank-four interval wall fixture."""
from itertools import combinations
from math import comb


def det(a):
    if not a:
        return 1
    return sum((-1)**i * x * det([r[:i] + r[i+1:] for r in a[1:]])
               for i, x in enumerate(a[0]) if x)


def add(a, b, t):
    return [x + t * y for x, y in zip(a, b)]


I = range(5)
J = range(5, 9)
E, V = [1, 6, 36, 1], [0, 1, 12, 3]
C = [[1, i, i*i, 0] for i in range(1, 6)] + [add(E, V, s) for s in range(4)]
K = [(-1)**j * comb(8, j) for j in range(9)]
bases = list(combinations(range(9), 4))


def minor(C, S):
    return det([C[i] for i in S])


def phys(C, S):
    return det([C[i] + [K[i]] for i in sorted(set(range(9)) - set(S))])


def move(e, t):
    return [add(c, e, t*k) for c, k in zip(C, K)]


for S in bases:
    inside = sum(i in I for i in S)
    assert minor(C, S) > 0 if 2 <= inside <= 3 else minor(C, S) == 0
assert sum(minor(C, S) > 0 for S in bases) == 100
edges = [(i, (i+1) % 9) for i in range(9)]
physical_labels = {tuple(sorted(set(a+b))) for a, b in combinations(edges, 2) if len(set(a+b)) == 4}
assert {tuple(i+1 for i in S) for S in physical_labels if phys(C, S) == 0} == {
    (1, 2, 3, 4), (1, 2, 4, 5), (2, 3, 4, 5), (6, 7, 8, 9)
}
S1, S2 = (0, 1, 2, 3), (1, 2, 3, 4)
g1 = [minor(move(e, 1), S1) for e in (E, V)]
g2 = [minor(move(e, 1), S2) for e in (E, V)]
assert g1[0] != 0 and g1[0] * g2[0] < 0 and det([g1, g2]) == 0

def h(A):
    return phys(A, J)

plus = [c[:] for c in C]
plus[0][3] = -1
assert h(plus) > 0
assert h(move(E, 1)) == h(move(V, 1)) == h(C) == 0
print("100 positive minors; physical zero set {1234,1245,2345,6789}")
print("Opposite gradient rows:", g1, g2, "; H derivative:", h(plus))

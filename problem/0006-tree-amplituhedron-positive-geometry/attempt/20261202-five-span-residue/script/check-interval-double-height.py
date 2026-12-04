"""Exact checks at the angular wall with consecutive zero exterior heights."""
from itertools import combinations

import sympy as s

h, k, j, J = s.symbols("h k j J", positive=True)
s7, s8 = h*j, J+k*j
M = s.expand(h*s8-k*s7)
assert M == h*J
assert s.Matrix([h, s7, k, s8]).jacobian([h, j, k, J]).det() == h
assert s.cancel(h/(s7*k*M) - 1/(h*k*j*J)) == 0

for rho, h8 in ((0, 0), (0, 1), (1, 0), (1, 1)):
    C = [
        (1, 0, 0, 0), (3, 1, -3*rho, 3), (2, 2, -4*rho, 4),
        (1, 3, -3*rho, 3), (0, 1, 0, 0), (0, 0, 1, 0),
        (0, 0, 2, 1), (0, 0, h8, 2), (0, 0, 0, 1),
    ]
    for I in combinations(range(1, 10), 4):
        M = s.Matrix([C[i-1] for i in I]).det()
        count = sum(i <= 5 for i in I)
        if count == 3:
            _, _, hcol, scol = C[I[-1]-1]
            positive = hcol+rho*scol > 0
        elif count == 2:
            positive = I[-2:] != (8, 9) or h8 > 0
        else:
            positive = False
        assert (M > 0 if positive else M == 0), (rho, h8, I, M)
print("Double exterior height wall: exterior unit volume and four all-minor fixtures passed.")

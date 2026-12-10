from fractions import Fraction as F
from itertools import product


def solve(matrix, rhs):
    rows = [list(row) + [F(value)] for row, value in zip(matrix, rhs)]
    for i, row in enumerate(rows):
        pivot = row[i]
        assert pivot > 0  # The covariance is positive definite.
        row[:] = [x / pivot for x in row]
        for j, other in enumerate(rows):
            if i != j:
                m = other[i]
                other[:] = [x - m * y for x, y in zip(other, row)]
    return [row[-1] for row in rows]


def log_bounds(r, n=40):
    x = (r - 1) / (r + 1)
    lo = 2 * sum(x ** (2 * k + 1) / (2 * k + 1) for k in range(n))
    return lo, lo + 2 * x ** (2 * n + 1) / ((2 * n + 1) * (1 - x * x))


# The numbers are 1000 exp(2J); an absent edge has factor 1000.
slab = (
    (0, 1, 1885), (0, 2, 1313), (0, 3, 1184), (0, 4, 1979),
    (1, 2, 3658), (1, 3, 1197), (1, 4, 2213), (2, 4, 2626),
    (3, 4, 3403),
)
seam = ((0, 5, 2442), (2, 7, 2646), (3, 8, 2820))
edges = slab + tuple((i + 5, j + 5, e) for i, j, e in slab) + seam
states = []
for s in product((-1, 1), repeat=10):
    weight = 1
    for i, j, e in edges:
        weight *= e if s[i] == s[j] else 1000
    states.append((s, weight))
total = sum(w for _, w in states)

G = [[F(sum(w * s[i] * s[j] for s, w in states), total)
      for j in range(10)] for i in range(10)]
v = [0, F(-559, 200), 0, 0, 1]
left = solve(G, v + [0] * 5)
right = solve(G, [0] * 5 + v)
products = [(s, w, sum(x * y for x, y in zip(left, s))
             * sum(x * y for x, y in zip(right, s))) for s, w in states]
mean = sum(w * xy for _, w, xy in products) / total
lower = upper = F(0)
for i, j, e in seam:
    covariance = sum(w * (xy - mean) * s[i] * s[j]
                     for s, w, xy in products) / total
    bare = v[i] * v[j - 5]
    assert bare == 0
    lo, hi = log_bounds(F(e, 1000))
    vals = [covariance * lo / 2, covariance * hi / 2]
    lower += min(vals)
    upper += max(vals)
assert -F(13, 10**6) < lower <= upper < -F(4, 10**6)
print("Strictly negative derivative certified:", float(lower), float(upper))

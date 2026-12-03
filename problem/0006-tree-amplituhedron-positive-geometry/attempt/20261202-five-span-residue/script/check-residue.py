"""Exact signed residue fixture for the five-span branch at (k,n)=(4,9)."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb

one = {(0, 0): 1}


def add(a, b):
    c = a.copy()
    for ij, v in b.items():
        c[ij] = c.get(ij, 0) + v
        if c[ij] == 0:
            del c[ij]
    return c


def times(a, b):
    c = {}
    for (i, j), v in a.items():
        for (k, l), w in b.items():
            ij = i + k, j + l
            c[ij] = c.get(ij, 0) + v * w
    return {ij: v for ij, v in c.items() if v}


def scale(a, v):
    return {ij: v * w for ij, w in a.items() if v * w}


def det(a):
    u = {}
    for p in permutations(range(len(a))):
        v = one
        for i, j in enumerate(p):
            v = times(v, a[i][j])
        sg = (-1) ** sum(x > y for x, y in combinations(p, 2))
        u = add(u, scale(v, sg))
    return u


def constant_det(cols):
    return det([[{(0, 0): x} if x else {} for x in c] for c in cols]).get((0, 0), 0)


def v(t, dim):
    return [t**i for i in range(dim)]


n = 9
z = [v(i, 8) for i in range(1, 10)]
kap = [(-1)**j * comb(8, j) for j in range(n)]
assert all(sum(k * c[i] for k, c in zip(kap, z)) == 0 for i in range(8))


def source_cols(x, y):
    c = [v(i, 4) for i in range(1, 6)]
    dv = [0, 1, 12, 108]
    c += [[u + h * d for u, d in zip(v(6, 4), dv)] for h in range(1, 5)]
    c[-1] = [a - x*b + y*d for a, b, d in zip(c[-1], c[0], c[4])]
    return c


tiny = F(1, 10**9)
for x, y, positive in [(0, 0, 105), (tiny, 0, 117), (0, tiny, 117), (tiny, tiny, 120)]:
    c = source_cols(x, y)
    minors = [constant_det([c[i] for i in j]) for j in combinations(range(n), 4)]
    assert min(minors) >= 0 and sum(w > 0 for w in minors) == positive


def affine(values):
    a, b, c = values
    return {ij: v for ij, v in zip([(0, 0), (1, 0), (0, 1)], [a, b-a, c-a]) if v}


def fiber_row(j):
    inds = sorted((j+i) % n for i in range(4))
    evaluations = []
    for x, y in ((0, 0), (1, 0), (0, 1)):
        c = source_cols(x, y)
        cc = [c[i] for i in inds]
        constant = constant_det(cc)
        row = []
        for q in range(4):
            tweaked = [[val+(kap[i] if q==l else 0) for l, val in enumerate(c[i])]
                       for i in inds]
            row.append(constant_det(tweaked)-constant)
        evaluations.append(row+[constant])
    return [affine(w) for w in zip(*evaluations)]


h = [fiber_row(j) for j in range(n)]
edges = [(i, (i+1) % n) for i in range(n)]
facets = {frozenset(a+b) for a,b in combinations(edges,2) if len(set(a+b)) == 4}
fixtures = {}


def terms(j):
    if j not in fixtures:
        a = det([h[i][:4] for i in j])
        assert a
        bs = [det([h[i] for i in j+(q,)]) for q in range(n) if q not in j]
        assert all(bs)
        fixtures[j] = a, bs
    return fixtures[j]


def val(poly, perm):
    lead = min(poly, key=lambda ij: tuple(ij[i] for i in perm))
    return tuple(lead[i] for i in perm), poly[lead]


def coef(a, bs, perm):
    (ax, ay), v = val(a, perm)
    rows = [val(b, perm) for b in bs]
    ox, oy, c = 4*ax, 4*ay, F(v**4 if v > 0 else -v**4)
    for (bx, by), w in rows:
        ox -= bx
        oy -= by
        c /= w
    assert ox >= -1
    if ox != -1:
        return 0
    assert oy >= -1
    return c if oy == -1 else 0


def mapped(p):
    # Middle bracket vanishes at u=0, generic w.
    a, b = 6772211712000000, 270888468480000
    out = {}
    for (i,j), v in p.items():
        for k in range(i+1):
            out = add(out, {(k, i+j-k): v*b**i*a**j*comb(i,k)*(-1)**(i-k)})
    return out


expected = F(173746581464422620741350736392261,
             195179354814413930616707103316004595329654784000000000000)
for point in range(n):
    poles = [tuple(sorted(set(range(n))-f-{point})) for f in facets if point not in f]
    assert len(poles) == 15
    for perm in ((0,1),(1,0)):
        numbers = [coef(*terms(pole), perm) for pole in poles]
        assert sum(bool(x) for x in numbers) == 6
        assert sum(numbers) == expected, (point, perm, sum(numbers))
    middle = []
    for pole in poles:
        a, bs = terms(pole)
        # Keep the sign fixed on the positive wedge when changing coordinates.
        sign = 1 if val(a, (0, 1))[1] > 0 else -1
        assert sign == (1 if val(a, (1, 0))[1] > 0 else -1)
        (au, aw), ac = val(mapped(a), (0, 1))
        u, w, c = 4*au, 4*aw, F(sign*ac**4)
        for b in bs:
            (bu, bw), bc = val(mapped(b), (0, 1))
            u, w, c = u-bu, w-bw, c/bc
        assert u >= -1
        if u == -1:
            assert w == 0  # first residue is regular, not identically zero
            middle.append(c)
    assert middle == [F(49, 67517584299875605250865912348672000000000000)]
print("9 fans, both orders:", expected)
print("Middle divisor: simple pole; its residue is regular along the ridge.")

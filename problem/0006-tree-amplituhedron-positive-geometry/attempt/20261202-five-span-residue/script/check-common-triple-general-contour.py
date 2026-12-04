"""Compare the ambient and reduced coarea residue formulas at three anchors."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from sympy import QQ
from sympy.polys.rings import ring

R, x, y = ring("x,y", QQ)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j * v * det([r[:j]+r[j+1:] for r in rows[1:]])
               for j, v in enumerate(rows[0]) if v)


def lead(poly, order):
    key = min(poly, key=lambda m: tuple(m[i] for i in order))
    return tuple(key[i] for i in order), poly[key]


def signed_fan(rows, order):
    edges = [(j, (j+1) % 9) for j in range(9)]
    facets = {frozenset(a+b) for a, b in combinations(edges, 2) if len(set(a+b)) == 4}
    poles = [tuple(sorted(set(range(9))-facet-{2})) for facet in facets if 2 not in facet]
    total = QQ.zero
    count = 0
    for J in poles:
        power, value = lead(det([rows[j][:4] for j in J]), order)
        power = [4*p for p in power]
        value = value**4 if value > 0 else -value**4
        for i in range(9):
            if i in J:
                continue
            p, v = lead(det([rows[j] for j in (*J, i)]), order)
            power = [a-b for a, b in zip(power, p)]
            value /= v
        assert power[0] >= -1
        if power[0] == -1:
            assert power[1] >= -1
            if power[1] == -1:
                total += value
                count += 1
    assert count == 10
    return total


def residue_cone(rows, direction):
    total = QQ.zero
    count = 0
    for J in combinations(range(len(rows)), 3):
        gradients = [rows[i][:3] for i in J]
        d = det(gradients)
        if not d:
            continue
        if any(d * det(gradients[:j]+[direction]+gradients[j+1:]) <= 0 for j in range(3)):
            continue
        value = 1 / abs(d)
        for i in range(len(rows)):
            if i not in J:
                value *= d / det([rows[j] for j in (*J, i)])
        total += value
        count += 1
    assert count == 10
    return total


def check(nodes, masses, components, new_kernel):
    k = [(-1)**i*comb(8, i)*(1+i%3 if new_kernel else 1) for i in range(9)]
    p1, p2, p3 = masses
    E = [[1, i, i*i] for i in nodes]
    s = F(det([E[i] for i in (0, 4, 5)]), det([E[i] for i in (1, 4, 5)]))
    a, b, c = [F(n, 10**7) for n in components]
    D = [a*u + b*w + c*(u-s*v) for u, v, w in zip(E[0], E[1], E[-1])]
    B = F(k[2], p3) - F(k[1], p2)
    C = [[p1, 0, 0, 0], [p2, 0, 0, 0], [p3, *[p3*B*u for u in D]]]
    C += [[x if j == 0 else -y if j == 5 else 0, *e] for j, e in enumerate(E)]

    def affine(rows, J, indices):
        return [det([r[:d]+[k[i]]+r[d+1:] for r, i in zip(rows, J)]) for d in indices]+[det(rows)]

    all_rows = []
    for j in range(9):
        J = sorted((j+i) % 9 for i in range(4))
        all_rows.append(affine([C[i] for i in J], J, range(4)))
    constant = lambda v: R(v).get((0, 0), QQ.zero)
    rho = abs(constant(all_rows[4][0]))
    assert rho and all(constant(all_rows[j][0]) < 0 for j in (3,5))
    reduced = [[constant(v) for v in row[1:]] for j, row in enumerate(all_rows) if j not in (3,4,5)]
    for J in ((4,5,6),(5,6,7)):  # exterior triples 234 and 345
        reduced.append([constant(v) for v in affine([C[i][1:] for i in J], J, range(3))])
    physical = signed_fan(all_rows, (0,1))
    assert physical == signed_fan(all_rows, (1,0))
    assert physical == residue_cone(reduced, [11,131,211])/rho
    assert physical == residue_cone(reduced, [-17,23,-47])/rho


check(range(6), (1,2,3), (1,2,3), False)
check((0,1,3,4,7,10), (1,3,4), (3,7,2), True)
check((-5,-2,0,3,4,6), (1,4,6), (5,3,7), False)
print("Original fan and reduced coarea residue agree in both orders and two chambers at three anchors.")

"""Identify the surviving bracket factors and compare the ordered edge residues."""
from itertools import combinations
from pathlib import Path
from runpy import run_path

data = run_path(str(Path(__file__).with_name("check-common-triple-octant.py")))
K, R = data["K"], data["R"]
a, b, c = (data[v] for v in ("a", "b", "c"))
det, cols, facets = (data[v] for v in ("det", "cols", "facets"))
F, H = data["out"], data["norm"]
base = [[R(v).get((0, 0), K.zero) for v in col] for col in cols]
Z = [[i**j for j in range(8)] for i in range(1, 10)]


def bracket(I):
    return sum(
        det([base[j] for j in J]) * det([Z[j] for j in (*J, *I)])
        for J in combinations(sorted(set(range(9)) - set(I)), 4)
    )


factors = {
    "4567": a, "5678": c, "6789": b,
    "4578": 3*a+c, "5689": 3*b+c, "4589": 9*a+9*b+4*c,
    "1569": 3+168*a+228*b+188*c,
    "1679": 3+168*a+558*b+518*c,
    "1789": 3+168*a+5838*b+518*c,
    "1459": 3+1752*a+492*b+452*c,
}
product = K.one
for I in sorted(tuple(sorted(f)) for f in facets):
    labels = "".join(str(i+1) for i in I)
    value = K(bracket(I))
    if labels in factors:
        factor = factors[labels]
        scale = value / factor
        assert max(map(sum,scale.numer)) == max(map(sum,scale.denom)) == 0
        assert any(v > 0 for v in scale.numer.values()) and any(v > 0 for v in scale.denom.values())
        product *= factor
    elif labels in {"1234", "1239"}:
        assert not value
    else:
        assert value and max(map(sum,value.numer)) == max(map(sum,value.denom)) == 0
denominator_scale = K(F.denom) / product
assert max(map(sum,denominator_scale.numer)) == max(map(sum,denominator_scale.denom)) == 0


def initial(poly, vanishing):
    low = min(sum(m[j] for j in vanishing) for m in poly)
    return low, poly.ring.from_dict({
        m: coef for m, coef in poly.items() if sum(m[j] for j in vanishing) == low
    })


edges = {
    (0, 2): (37898393403584*b*b+296444045404*b+477063675)
            / (477063675*(164*b+1)*(1946*b+1)),
    (1, 2): (14824690496*a*a+305286016*a+735075)
            / (735075*(56*a+1)*(584*a+1)),
    (0, 1): (4644513921656*c*c+73530733926*c+412377075)
            / (45819675*(452*c+3)*(518*c+3)),
}
for axes, expected in edges.items():
    d, p = initial(H.numer, axes)
    e, q = initial(H.denom, axes)
    assert d == e == (0 if axes == (0, 1) else 1)
    assert K(p)/K(q) == expected
    for i in (axes, axes[::-1]):
        first_p, p0 = initial(H.numer, i[:1])
        first_q, q0 = initial(H.denom, i[:1])
        assert first_p == first_q == 0
        r = K(p0)/K(q0)
        v, rn = initial(r.numer, i[1:])
        w, rd = initial(r.denom, i[1:])
        assert v == w == 0 and K(rn)/K(rd) == expected
print("All ten surviving factors are exact physical brackets on the anchored octant.")
print("Both residue orders on all three edges agree with their transverse radial limits.")

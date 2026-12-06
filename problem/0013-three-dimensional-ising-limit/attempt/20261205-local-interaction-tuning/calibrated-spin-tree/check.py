"""Exact zero-field spin sums for the calibrated common-sign tree and a square separator."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import prod

PAIRS = tuple(combinations(range(4), 2))
WICK = ((0, 5), (1, 4), (2, 3))


def measure(edges, leaves, *, common=()):
    n = max(max(u,v) for u,v,_ in edges)+1
    z = 0
    pair = [0]*6
    fourth = first_cubic = first_mean = 0
    distribution = {}
    for s in product((-1,1), repeat=n):
        if common and any(s[v]!=s[common[0]] for v in common):
            continue
        weight = prod(t.denominator+t.numerator*s[u]*s[v] for u,v,t in edges)
        x = tuple(s[v] for v in leaves)
        z += weight
        distribution[x] = distribution.get(x,0)+weight
        for k,(i,j) in enumerate(PAIRS):
            pair[k] += weight*x[i]*x[j]
        fourth += weight*prod(x)
        first_cubic += weight*x[0]*x[1]**3
        if common:
            first_mean += weight*x[0]*s[common[0]]
    pair = [Fr(p,z) for p in pair]
    wick = sum(pair[i]*pair[j] for i,j in WICK)
    return (pair, wick, wick-Fr(fourth,z), Fr(first_mean,z),
            3*pair[0]-Fr(first_cubic,z), {x:Fr(p,z) for x,p in distribution.items()})


def cube_path():
    # Four marked corners of an eight-site cubic wall, with one external leaf per mark.
    corners = [0,3,5,6]
    cube = [(a,b) for a in range(8) for b in range(a) if a^b in (1,2,4)]
    base = Fr(1,5)
    target = None
    for wall in (base,Fr(1,3),Fr(1,2),Fr(3,4),Fr(1)):
        values = measure([(a,b,wall) for a,b in cube],corners)
        g = values[0][0]
        assert all(v==g for v in values[0])
        if target is None:
            target = base**2*g
        spoke_squared = target/g
        pair = spoke_squared*g
        fourth_ratio = spoke_squared**2*values[2]/target**2
        assert pair==target and 0 <= fourth_ratio <= 2
        print(f"cubic wall tanh={float(wall):.6f}  terminal tanh={float(spoke_squared)**.5:.6f}"
              f"  four-point/pair^2={float(fourth_ratio):.6f}")
    assert fourth_ratio==2


def main():
    r,t = Fr(1,3),Fr(1,2)
    leaves = (5,6,7,8)
    def tree(inside, outside):
        return [(0,i+1,inside) for i in range(4)]+[(i+1,i+5,outside[i]) for i in range(4)]
    native = measure(tree(r,[t]*4), leaves)
    c = native[0][0]
    assert c==(r*t)**2 and native[2]==2*c**2
    for inside in (r,Fr(1,2),Fr(3,4),Fr(1)):
        adjusted = measure(tree(inside,[r*t/inside]*4),leaves)
        assert adjusted[-1]==native[-1]
    hard = measure(tree(r,[r*t]*4),leaves,common=range(5))
    assert hard[-1]==native[-1] and hard[3]**2==c and hard[2]==2*hard[3]**4
    softened = measure(tree(r,[r*t]*4),leaves)
    one = measure(tree(r,[r*t,t,t,t]),leaves)
    assert softened[0][0]/c==r*r and one[0][0]/c==r
    assert native[2]>=softened[1]-hard[3]**4
    assert one[4]>=Fr(3,2)*one[0][0]**3/hard[3]**2

    # A square wall on one layer of a cube, one spoke per room, retaining the loop.
    wall = [(i,(i+1)%4,Fr(2,5)) for i in range(4)]
    def square(outside, hard=False):
        return measure(wall+[(i,i+4,outside[i]) for i in range(4)],
                       (4,5,6,7),common=range(4) if hard else ())
    original = square([t]*4)
    for u in (Fr(1,8),Fr(1,4),Fr(3,8),t):
        h=square([u]*4,True)
        low=square([u]*4)
        asym=square([u,t,t,t])
        assert h[2]==2*h[3]**4 and h[3]==u
        assert original[2]>=low[2]>=low[1]-h[3]**4
        assert original[4]>=asym[4]>=Fr(3,2)*asym[0][0]**3/h[3]**2
    cube_path()
    print("Exact tree, matched cubic wall, common sign moments and two return bounds checked.")


if __name__ == "__main__":
    main()

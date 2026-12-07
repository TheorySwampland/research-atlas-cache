"""Verify the three-portal comparison for every compatible frozen exterior parity."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

def check(units, ports):
    sites = {v for edge in units for v in edge}
    portmask = sum(1<<v for v in ports)
    counts = defaultdict(Counter)
    for colors in product(range(4),repeat=len(units)):
        bd = [0]*4
        for c,(u,v) in zip(colors,units):
            bd[c] ^= (1<<u)^(1<<v)
        for root in sites:
            outside = tuple(value^(1<<root) for value in bd)
            if all((v & ~portmask)==0 for v in outside):
                counts[outside][root] += 1
    tested = 0
    maximum = Fraction()
    for weights in counts.values():
        total = sum(weights[g] for g in ports)
        for x in sites-set(ports):
            if not weights[x]:
                continue
            tested += 1
            assert 2*weights[x] <= 3*total
            maximum=max(maximum,Fraction(weights[x],total))
    assert tested
    return tested, maximum

if __name__ == '__main__':
    # 0,1,2 are external gates. The source x varies over the interior.
    for units in [((0,3),(1,3),(1,3),(2,3),(0,1),(1,2),(0,2)),
                  ((0,3),(1,3),(3,4),(3,4),(1,4),(2,4),(0,2),(1,2))]:
        print('exterior sectors/interior sources and largest C_x / sum C_gate:',check(units,(0,1,2)))

# Two units on every bond of three equal four-step lattice routes from u to h.
# The gate is the midpoint of each route. The four distinct leaves share h's outgoing bundle.
def theta_counts():
    def k2(mask):
        return 4 if mask == 0 else 2 if mask.bit_count() == 2 else 0
    totals = [0] * 4
    for masks in product(range(16), repeat=3):
        for root in range(4):
            if masks[0] ^ masks[1] ^ masks[2] != (15 if root == 3 else 0):
                continue
            at_h = [m ^ (15 if i==root else 0) for i,m in enumerate(masks)]
            if at_h[0] ^ at_h[1] ^ at_h[2] != 15:
                continue
            ways=1
            for m,n in zip(masks,at_h):
                ways *= (k2(m)*k2(n))**2
            totals[root] += ways
    return totals

if __name__ == '__main__':
    gates_and_interior=theta_counts()
    assert len(set(gates_and_interior[:3]))==1
    assert gates_and_interior[3] > gates_and_interior[0]
    print('cubic theta graph, gate scores then interior, divided by common exterior factor:', gates_and_interior)

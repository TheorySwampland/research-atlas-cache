"""Check the marked-cluster intensity and two derivatives by exact enumeration.

Run with Python 3. All edge inputs are exp(J), so no numerical quadrature
or floating-point evaluation of a Gibbs weight is needed.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod

# All inputs below are exponentials of physical couplings.
edges = [(0, 1, Q(3, 2)), (1, 2, Q(5, 3)), (2, 0, Q(4, 3))]
ports = {0, 2}
vertices = range(3)
spins = list(product((-1, 1), repeat=6))
window = (1, 2, 3)


def vacuum_partitions():
    single = []
    for state in product(range(3), repeat=len(edges)):
        odd = set()
        weight = Q(1)
        for typ, (i, j, h) in zip(state, edges):
            if typ == 1:
                odd ^= {i, j}
            weights = (1, (h - 1/h)/2, (h + 1/h)/2 - 1)
            weight *= weights[typ]
        if not odd:
            single.append((state, weight))
    norm = sum(w for _, w in single)**2
    laws = defaultdict(Q)
    for a, u in single:
        for b, v in single:
            groups = [{i} for i in vertices]
            for sa, sb, (i, j, _) in zip(a, b, edges):
                if sa or sb:
                    gi = next(g for g in groups if i in g)
                    gj = next(g for g in groups if j in g)
                    if gi != gj:
                        gi.update(gj)
                        groups.remove(gj)
            labels = tuple(sorted(tuple(sorted(g)) for g in groups))
            laws[labels] += u*v/norm
    assert sum(laws.values()) == 1
    return laws



def physical(h, gone=()):
    alive = set(vertices)-set(gone)
    physical_edges = [(i+k, j+k, a) for i,j,a in edges if i in alive and j in alive for k in (0,3)]
    physical_edges += [(i, i+3, h) for i in ports & alive]
    z = second = fourth = pair_stat = second_stat = fourth_stat = Q(0)
    for spin in spins:
        w = prod(a**(spin[i]*spin[j]) for i,j,a in physical_edges)
        # Isolated erased spins are averaged out and the source is set to zero.
        x = sum(window[i]*(spin[i]+spin[i+3]) for i in alive)
        energy = sum(spin[i]*spin[i+3] for i in alive & ports)
        z += w
        second += w*x*x
        fourth += w*x**4
        pair_stat += w*energy
        second_stat += w*energy*x*x
        fourth_stat += w*energy*x**4
    v, m = second/z, fourth/z
    dv = second_stat/z-v*pair_stat/z
    dm = fourth_stat/z-m*pair_stat/z
    return z, v, 3*v*v-m, dv, 6*v*dv-dm



def check(h, law):
    z,v,d,dv,dd = physical(h)
    w_full = z/physical(Q(1))[0]
    counts = defaultdict(Q)
    for parts, p0 in law.items():
        exp_weights = [h**len(ports & set(c)) for c in parts]
        tilt = prod((w + 1/w)/2 for w in exp_weights)
        for c in parts:
            n = len(ports & set(c))
            counts[c] += p0*tilt/w_full * 2*n/(1+h**(2*n))
    mean_loss = fourth_rate = Q(0)
    for c, actual in counts.items():
        n = len(ports & set(c))
        zc, vc, dc, _, _ = physical(h, c)
        ratio = (zc/physical(Q(1), c)[0])/w_full
        freq = sum(p for parts,p in law.items() if c in parts)
        assert actual == freq*n*h**(-n)*ratio
        loss = v-vc
        mean_loss += actual*loss
        fourth_rate += actual*(d-dc+3*loss**2)
    assert mean_loss == dv
    assert fourth_rate == dd
    return len(counts)

if __name__ == "__main__":
    law = vacuum_partitions()
    for seam_exp in (Q(1), Q(6, 5), Q(3, 2), Q(2)):
        cluster_count = check(seam_exp, law)
        print(f"exp(s)={seam_exp}: {cluster_count} exact cluster intensities and two exact derivatives")

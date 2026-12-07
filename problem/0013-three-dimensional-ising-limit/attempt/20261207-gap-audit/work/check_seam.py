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


def check_square_loss(law):
    """Check the one-boundary-root estimate and the low-dose square-loss rate."""
    half_states = []
    for spin in product((-1, 1), repeat=len(vertices)):
        weight = prod(a ** (spin[i] * spin[j]) for i, j, a in edges)
        y = sum(weight_i * spin[i] for i, weight_i in enumerate(window))
        half_states.append((spin, y, weight))
    half_z = sum(w for _, _, w in half_states)
    half_v = sum(w * y**2 for _, y, w in half_states) / half_z
    port_i, port_j = sorted(ports)
    port_pair = sum(w * x[port_i] * x[port_j] for x, _, w in half_states) / half_z
    spectral_radius = 1 + port_pair
    full_z0, full_v0, *_ = physical(Q(1))
    assert full_v0 == 2 * half_v

    component_mass = defaultdict(Q)
    for partition, probability in law.items():
        for component in partition:
            component_mass[component] += probability
    deleted_base = {c: physical(Q(1), c)[:2] for c in component_mass}
    initial_loss = {c: 1 - v / full_v0 for c, (_, v) in deleted_base.items()}
    s_sum = mean_square = Q(0)
    for z in ports:
        g = sum(w * x[z] * y for x, y, w in half_states) / half_z
        k = 3 * g * half_v - sum(w * x[z] * y**3 for x, y, w in half_states) / half_z
        first = sum(p * initial_loss[c] for c, p in component_mass.items() if z in c)
        second = sum(p * initial_loss[c]**2 for c, p in component_mass.items() if z in c)
        assert first == g**2 / half_v
        assert 8 * half_v**3 * second >= k**2
        s_sum += first
        mean_square += second
    m = mean_square / s_sum
    for h in (Q(1001, 1000), Q(201, 200), Q(101, 100)):
        assert (h - 1) * spectral_radius <= m / 20  # log(h) <= h - 1
        full_z, full_v, *_ = physical(h)
        rate = Q(0)
        for c, p in component_mass.items():
            n_ports = len(ports.intersection(c))
            if not n_ports:
                continue
            sub_z, sub_v, *_ = physical(h, c)
            relative_z = (sub_z / deleted_base[c][0]) / (full_z / full_z0)
            loss = (full_v - sub_v) / full_v0
            rate += p * n_ports * h**(-n_ports) * relative_z * loss**2
        assert rate >= s_sum * m / 2
    print("two boundary-root square losses and three low-dose rates passed with exact fractions")


if __name__ == "__main__":
    law = vacuum_partitions()
    check_square_loss(law)
    for seam_exp in (Q(1), Q(6, 5), Q(3, 2), Q(2)):
        cluster_count = check(seam_exp, law)
        print(f"exp(s)={seam_exp}: {cluster_count} exact cluster intensities and two exact derivatives")

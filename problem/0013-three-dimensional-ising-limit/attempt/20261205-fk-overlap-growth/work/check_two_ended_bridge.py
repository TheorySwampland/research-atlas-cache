"""Exact middle-root, stopped-query and vacuum comparisons on two weakly coupled squares."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import isqrt, prod

from check_bridge_string import EDGES, FULL, SIZE, graph, source, transform


RATIOS = tuple((200, 10001) if (u ^ v) == 4 else (3, 5) for u, v in EDGES)
EXTERIOR = [1]*SIZE
for missing in range(1, SIZE):
    bit = missing & -missing
    n, d = RATIOS[bit.bit_length() - 1]
    rem = isqrt(d*d - n*n)
    assert rem*rem == d*d - n*n
    EXTERIOR[FULL ^ missing] = EXTERIOR[FULL ^ (missing ^ bit)]*rem


@cache
def partition(src):
    parity = [0]*SIZE
    monomial = [1]*SIZE
    values = [0]*SIZE
    for mask in range(SIZE):
        if mask:
            bit = mask & -mask
            i = bit.bit_length() - 1
            parity[mask] = parity[mask ^ bit] ^ source(EDGES[i])
            monomial[mask] = monomial[mask ^ bit]*RATIOS[i][0]
        if parity[mask] == src:
            values[mask] = monomial[mask]
    transform(values, [d for n, d in RATIOS])
    return values


@cache
def moment(mask, marks):
    return Q(partition(source(marks))[mask], partition(0)[mask])


@cache
def support(first, second=None):
    masses = [z*o for z, o in zip(partition(first), EXTERIOR)]
    if second is not None:
        masses = [z*y*o for z, y, o in zip(masses, partition(second), EXTERIOR)]
    total = masses[-1]
    transform(masses, [-1]*len(EDGES))
    assert min(masses) >= 0 and sum(masses) == total
    return {s: Q(m,total) for s, m in enumerate(masses) if m}


@cache
def remove_component(opened, root):
    labels = graph(opened)
    removed = frozenset(v for v in range(8) if labels[v] == labels[root])
    remaining = sum(1 << e for e, uv in enumerate(EDGES) if removed.isdisjoint(uv))
    return removed, remaining


@cache
def sep_mass(allowed, a, u, z, d):
    def g(x, y):
        return moment(allowed, (x,y))
    return (moment(allowed,(a,u,z,d)) + g(a,u)*g(z,d) - g(a,z)*g(u,d) - g(a,d)*g(u,z))/2


def project(weights, *patches):
    out = defaultdict(Q)
    for s, weight in weights.items():
        out[tuple(s & patch for patch in patches)] += weight
    return out


def ratios(joint):
    left, right = defaultdict(Q), defaultdict(Q)
    for (x,y), p in joint.items():
        left[x] += p
        right[y] += p
    return {k: p/(left[k[0]]*right[k[1]]) for k, p in joint.items()}


def ports(a, u, v, w, z, d, B1, B2):
    bit_e = 1 << EDGES.index(tuple(sorted((u,v))))
    bit_f = 1 << EDGES.index(tuple(sorted((w,z))))
    hot = prod(Q(n*t,t*t - n*n) for i,(n,t) in enumerate(RATIOS) if (bit_e | bit_f) & (1 << i))
    event = Q(0)
    for s, weight in support(source((a,d)), 0).items():
        if s & bit_e and s & bit_f:
            ids = graph(s ^ bit_e ^ bit_f)
            if ids[a] == ids[u] and ids[v] == ids[w] and ids[z] == ids[d] and len({ids[a],ids[v],ids[d]}) == 3:
                event += weight
    mid = support(source((v,w)), 0)
    rooted = Q(0)
    for s, p in mid.items():
        removed, rem = remove_component(s, v)
        if removed.isdisjoint((a,u,z,d)):
            rooted += p * sep_mass(rem,a,u,z,d)
    bare = hot*moment(FULL,(v,w))/moment(FULL,(a,d))
    assert event == bare*rooted

    def local_values(root, tip, distal, patch):
        vac = project(support(0), patch)
        arm = project(support(source((tip,distal))), patch)
        bridge = {}
        failure = {}
        red = patch
        while True:
            def escape(mask):
                removed, rem = remove_component(mask,root)
                return Q(0) if not removed.isdisjoint((tip,distal)) else moment(rem,(tip,distal))/moment(FULL,(tip,distal))
            bridge[red] = sum(p*escape(red | s) for (s,),p in vac.items())
            failure[red] = sum(p for (s,),p in arm.items() if graph(red | s)[root] != graph(red | s)[tip])
            assert bridge[red] <= failure[red]
            if not red:
                break
            red = (red - 1) & patch
        return failure

    first = local_values(v,u,a,B1)
    last = local_values(w,z,d,B2)
    three = sum(p*first[x]*last[y] for (x,y),p in project(support(source((v,w))),B1,B2).items())
    measured = ratios(project(support(0),B1,B2))
    assert event <= bare*moment(FULL,(a,u))*moment(FULL,(z,d))*max(measured.values())*three
    return event


def check_vacuum(bound1, bound2):
    B1 = 1 << EDGES.index(bound1)
    B2 = 1 << EDGES.index(bound2)
    rem = FULL ^ B1 ^ B2
    g = max(moment(FULL,(x,y)) for x,y in product(bound1,bound2))
    tau2 = 16*g*g/(moment(rem,bound1)*moment(rem,bound2))
    assert 0 < tau2 < 1
    measured = ratios(project(support(0),B1,B2))
    assert len(measured) == 4
    assert all((1-tau2)**2 <= value <= 1/(1-tau2)**2 for value in measured.values())
    return max(measured.values())


if __name__ == "__main__":
    bottom = sum(1 << i for i,(u,v) in enumerate(EDGES) if v < 4)
    top = sum(1 << i for i,(u,v) in enumerate(EDGES) if u >= 4)
    cases = 0
    for order in ((2,0,1,5,4,6),(2,1,0,4,5,6),(3,1,0,4,5,7),(3,0,1,5,4,7)):
        assert ports(*order,bottom,top) > 0
        cases += 1
    densities = [check_vacuum((u,v),(u+4,v+4)) for u,v in EDGES if v < 4]
    print(f"Verified {cases} ordered double-bridge masses and three-source bounds, "
          f"{32*cases} fixed-middle local bounds, and {4*len(densities)} vacuum densities.")

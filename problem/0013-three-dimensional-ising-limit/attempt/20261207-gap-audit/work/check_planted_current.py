"""All current multiplicities on a 3-D cube; exact integer high-temperature and support transforms."""
from fractions import Fraction
from itertools import product
from math import prod


def sources(u, v):
    return (1 << u) ^ (1 << v)


def subset_transform(values, edges, coefficient):
    """For each s, sum original[t] coefficient**|s-t| over subsets t of s."""
    out = values.copy()
    for index in range(edges):
        bit = 1 << index
        for start in range(bit, len(out), 2 * bit):
            for subset in range(start, start + bit):
                out[subset] += coefficient * out[subset ^ bit]
    return out


def example():
    n = 8
    edges = [(i, i ^ step) for i in range(n) for step in (1, 2, 4) if i < (i ^ step)]
    m = len(edges)
    total = 1 << m
    a = (0, 3, 5, 6)
    boundary = [0] * total
    sizes = [s.bit_count() for s in range(total)]
    for s in range(1, total):
        bit = s & -s
        i, j = edges[bit.bit_length() - 1]
        boundary[s] = boundary[s ^ bit] ^ sources(i, j)
    # exp(J)=3/2, hence cosh(J)=13/12 and sinh(J)=5/12. Every number below
    # has denominator 12^m for each source current before products are formed.
    masks = {0}
    masks.update(sources(x, b) for x in range(n) for b in a)
    masks.add(sources(a[0], a[1]) ^ sources(a[2], a[3]))
    z = {}
    for mask in masks:
        odd = [5**k if v == mask else 0 for k, v in zip(sizes, boundary)]
        integer = subset_transform(odd, m, 13)
        z[mask] = [v * 12**(m-k) for v, k in zip(integer, sizes)]
    Z = z[0][-1]
    unit = Z**4

    def exact_support(sectors):
        # F(U) permits arbitrary four-color units on U. Inversion extracts the exact uncolored open set U.
        cumulative = [prod(values) for values in zip(*(z[s] for s in sectors))]
        exact = subset_transform(cumulative, m, -1)
        assert min(exact) >= 0 and sum(exact) == cumulative[-1]
        return exact

    arms = [exact_support([sources(v, x) for v in a]) for x in range(n)]
    pairings = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
    native = [exact_support([sources(a[i], a[j]), 0, sources(a[k], a[l]), 0])
              for i, j, k, l in pairings]
    # Exact conditional source-switch inequalities checked on each of 4096 uncolored supports.
    for raw in native:
        assert all(c <= u for row in arms for c, u in zip(row, raw))
    T = sum(map(sum, arms))
    best_fixed = max(map(sum, arms))
    best_support = sum(max(row[s] for row in arms) for s in range(total))
    # Explicit usable decoder needing no likelihoods: maximize the number of open, distinct incident bonds.
    # Equip ties with independent uniform selection, visible to both switchings.
    degree_score = Fraction()
    for s in range(total):
        degree = [0]*n
        for e, (i,j) in enumerate(edges):
            if s>>e & 1:
                degree[i] += 1
                degree[j] += 1
        options = [x for x in range(n) if degree[x] == max(degree)]
        degree_score += Fraction(sum(arms[x][s] for x in options), len(options))
    four = z[sources(a[0], a[1]) ^ sources(a[2], a[3])][-1]
    neg_u = sum(sum(row) for row in native) - four * Z**3
    assert 0 < best_fixed < degree_score <= best_support < T
    assert 2*best_support <= 3*neg_u
    print("3-dimensional cube, exp(J)=3/2, tetrahedral endpoints; all 4096 colorless supports")
    for name, val in (("negative cumulant", Fraction(neg_u,unit)),
                      ("planted normalization T", Fraction(T,unit)),
                      ("fixed accuracy", Fraction(best_fixed,T)),
                      ("degree accuracy",degree_score/T),
                      ("support ML accuracy",Fraction(best_support,T)),
                      ("support ML lower",Fraction(2*best_support,3*unit))):
        print(f"{name:25s} {float(val):.9f}")


def labeled_unit_test():
    # Four odd leaves, a triangular alternative route and parallel copies.
    n=5; arms=(0,1,2,3); units=((0,4),(1,4),(2,4),(3,4),(0,1),(1,4),(4,0),(2,4),(2,4))
    sectors=[tuple(sources(x,b) for b in arms) for x in range(n)]
    pairing=tuple((sources(0,j),0,sources(*[i for i in (1,2,3) if i!=j]),0) for j in (1,2,3))
    arm_counts=[0]*n
    joint=[[0]*n for _ in pairing]
    success=[[0]*n for _ in pairing]

    def reached(colors,start,allowed):
        seen={start}
        while True:
            old=len(seen)
            for c,(u,v) in zip(colors,units):
                if c in allowed and (u in seen or v in seen):seen.update((u,v))
            if len(seen)==old:return seen

    for colors in product(range(4),repeat=len(units)):
        parity=[0]*4
        for c,(u,v) in zip(colors,units):parity[c]^=sources(u,v)
        parity=tuple(parity)
        if parity in sectors:arm_counts[sectors.index(parity)]+=1
        if parity not in pairing:continue
        pi=pairing.index(parity)
        left=reached(colors,0,(0,1));right=reached(colors,2 if pi==0 else 1,(2,3))
        native=reached(colors,0,(0,))
        for x in left & right:
            joint[pi][x]+=1
            if native & right:success[pi][x]+=1
    assert all(z==arm_counts for z in joint)
    assert all(2*arm_counts[x]<=sum(row[x] for row in success) for x in range(n))
    assert sum(v>0 for v in arm_counts)>1
    print("9 labeled units:",4**len(units),"colorings; exact posterior numerators",arm_counts)


if __name__ == "__main__":
    example()
    labeled_unit_test()

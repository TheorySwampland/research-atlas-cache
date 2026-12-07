"""Exact finite two-source, real magnetic weights on a 7 by 2 free ladder."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

WIDTH, HEIGHT = 7, 2
VERTICES = list(product(range(WIDTH), range(HEIGHT)))
START, END = (0, 0), (6, 0)
ANCHORS = (1, 2, 3)
RADII = (1, 2, 3)
EDGES = [(u, v) for u in VERTICES for v in VERTICES
         if u < v and sum(abs(i-j) for i, j in zip(u, v)) == 1]
EDGE_ID = {frozenset(e): i for i, e in enumerate(EDGES)}
DIRECTIONS = [(1,0), (-1,0), (0,1), (0,-1)]


def step(u, v):
    return tuple(x+y for x,y in zip(u,v))


def diff(u, v):
    return tuple(x-y for x,y in zip(u,v))


def norm(v):
    return max(map(abs,v))


def edge_bit(u, v):
    return 1 << EDGE_ID[frozenset((u,v))]


def path_mask(points):
    total = 0
    for u,v in zip(points,points[1:]):
        total ^= edge_bit(u,v)
    return total


def cycles():
    values = [0]
    for x in range(WIDTH-1):
        rect = path_mask([(x,0),(x+1,0),(x+1,1),(x,1),(x,0)])
        values += [k ^ rect for k in values]
    return values


CYCLE_SPACE = cycles()
WEIGHTS = [5**n * 13**(len(EDGES)-n) for n in range(len(EDGES)+1)]


def representative(u, v):
    if u > v:
        u, v = v, u
    line = [(x,u[1]) for x in range(u[0],v[0]+1)]
    if u[1] != v[1]:
        line.append(v)
    return path_mask(line)


def weight(mask):
    return WEIGHTS[mask.bit_count()]


def partition(u, v):
    ref = representative(u,v)
    return sum(weight(ref^c) for c in CYCLE_SPACE)


Z0 = partition(START,START)
ZAB = partition(START,END)
G = {(u,v):F(partition(u,v),Z0) for u,v in product(VERTICES,repeat=2)}


def trace(mask, order):
    retired = 0
    u = START
    walk = [u]
    while u != END:
        for direction in order:
            v = step(u,direction)
            e = EDGE_ID.get(frozenset((u,v)))
            if e is None or (retired>>e)&1:
                continue
            retired |= 1 << e
            if (mask>>e)&1:
                u = v
                walk.append(u)
                break
        else:
            raise AssertionError("trace stuck before terminal")
    return tuple(walk)


def profile(walk):
    result = []
    for t in ANCHORS:
        i = next(i for i,x in enumerate(walk) if x[0] == t)
        x = walk[i]
        offsets = []
        for r in RADII:
            j = next(j for j in range(i,len(walk)) if norm(diff(walk[j],x)) == r)
            offsets.append(diff(walk[j],x))
        result.append((x,tuple(offsets)))
    return tuple(result)


def source_profiles():
    walks = Counter()
    for c in CYCLE_SPACE:
        mask = c ^ representative(START,END)
        for order in permutations(DIRECTIONS):
            walks[trace(mask,order)] += weight(mask)
    assert sum(walks.values()) == 24*ZAB
    hits = Counter()
    profiles = Counter()
    for walk, wt in walks.items():
        profiles[profile(walk)] += wt
        for n in range(1,5):
            ordered = set(combinations((x for x in walk if x not in (START,END)),n))
            for sequence in ordered:
                hits[sequence] += wt
    for seq, wt in hits.items():
        route = (START,)+seq+(END,)
        upper = F(1)
        for u,v in zip(route,route[1:]):
            upper *= G[u,v]
        assert F(wt,24*Z0) <= upper
    print(f"width\t{WIDTH}")
    print(f"vertices\t{len(VERTICES)}")
    print(f"parities_per_pair\t{len(CYCLE_SPACE)}")
    print(f"neighbor_priorities\t24")
    print(f"distinct_complete_traces\t{len(walks)}")
    print(f"distinct_anchor_profiles\t{len(profiles)}")
    print(f"ordered_visit_magnetic_inequalities\t{len(hits)}")
    return profiles


def exact_counts(profiles):
    n = len(ANCHORS)
    total = sum(profiles.values())
    global_moments = [0]*(n+1)
    local_moments = [0]*(len(RADII)+1)
    good_pairs = 0
    eligible_shift_mass = 0
    mark_hist = [Counter() for _ in RADII]
    for profile,wt in profiles.items():
        for _,offsets in profile:
            for j,v in enumerate(offsets):
                mark_hist[j][v] += wt
    for (red,wr),(blue,wb) in product(profiles.items(),repeat=2):
        weight_pair = wr*wb
        multiplicity = Counter()
        good = set()
        for (x,a),(y,b) in product(red,blue):
            w = diff(x,y)
            multiplicity[w] += 1
            matching = sum(u == v for u,v in zip(a,b))
            for k in range(1,len(RADII)+1):
                local_moments[k] += weight_pair * comb(matching,k)
            if matching > 0:
                good.add(w)
                good_pairs += weight_pair
        eligible_shift_mass += len(good)*weight_pair
        assert sum(multiplicity.values()) == n*n
        for k in range(1,n+1):
            global_moments[k] += weight_pair * sum(comb(z,k) for z in multiplicity.values())
    assert local_moments[1] == sum(w*w for hist in mark_hist for w in hist.values())
    # All constants are finite-graph observables. A coordinate plane has two vertices.
    q = {r: max(G[u,v] for u,v in product(VERTICES,repeat=2) if norm(diff(u,v))>=r)
         for r in range(1,WIDTH)}
    first_points = [u for u in VERTICES if u[0] in ANCHORS]
    B = max(F(1),HEIGHT*max(G[START,x]*G[y,END]/G[START,END] for x in first_points for y in VERTICES))
    T = 1 + sum(q.values())
    print(f"magnetic_g_a_b\t{G[START,END]}")
    for k in range(1,n+1):
        val = F(global_moments[k],total*total)
        assert val <= n*n*B*T**(k-1)
        print(f"global_factorial_{k}\t{val}")
    for k in range(1,len(RADII)+1):
        val = F(local_moments[k],n*n*total*total)
        assert val <= B*sum(q[r] for r in RADII)*T**(k-1)
        print(f"radial_factorial_{k}\t{val}")
    print(f"probability_of_a_good_anchor_pair\t{F(good_pairs,n*n*total*total)}")
    print(f"expected_distinct_good_translations\t{F(eligible_shift_mass,total*total)}")
    print("radius_collision_first_moment_identity\texact")


if __name__=="__main__":
    exact_counts(source_profiles())

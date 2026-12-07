"""Exact high-temperature parity audit on the 12-edge cube, tanh J = 1/3."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations

vertices = range(8)
edges = [(u, v) for u in vertices for v in vertices
         if u < v and (u ^ v) in (1, 2, 4)]
full = (1 << len(edges)) - 1
adj = [[(i, u ^ v ^ x) for i, (u, v) in enumerate(edges) if x in (u, v)]
       for x in vertices]
subsets = defaultdict(list)
for mask in range(full + 1):
    syndrome = 0
    for i, (u, v) in enumerate(edges):
        if mask & (1 << i):
            syndrome ^= (1 << u) ^ (1 << v)
    subsets[syndrome].append((mask, Q(1, 3**mask.bit_count())))

@lru_cache(None)
def z(domain, syndrome):
    return sum((weight for mask, weight in subsets[syndrome] if not mask & ~domain), Q())

@lru_cache(None)
def g(domain, a, b):
    return z(domain, (1 << a) ^ (1 << b)) / z(domain, 0)

def trace(domain, occupied, a, b):
    pos, read, seen = a, 0, [a]
    while pos != b:
        for i, nxt in adj[pos]:
            bit = 1 << i
            if not bit & domain or bit & read:
                continue
            read |= bit
            if occupied & bit:
                pos = nxt
                seen.append(pos)
                break
        else:
            raise AssertionError("unfinished source path")
    return tuple(seen), domain ^ read

@lru_cache(None)
def paths(domain, a, b):
    weights = defaultdict(Q)
    for mask, weight in subsets[(1 << a) ^ (1 << b)]:
        if not mask & ~domain:
            weights[trace(domain, mask, a, b)] += weight / z(domain, 0)
    return tuple(weights.items())  # sum = G_domain(a,b), including a=b

def ordered(a, b, x, y):
    direct = sum((w for ((v, _), w) in paths(full, a, b)
                  if x in v and y in v and v.index(x) < v.index(y)), Q())
    stitched = Q()
    one_residual = Q()
    for (eta, rest), h in paths(full, a, x):
        if b in eta or y in eta:
            continue
        one_residual += h * g(rest, x, y) * g(rest, y, b)
        for (xi, last), k in paths(rest, x, y):
            if b not in xi:
                stitched += h * k * g(last, y, b)
    assert direct == stitched
    bare = g(full, a, x) * g(full, x, y) * g(full, y, b)
    assert direct <= one_residual <= bare
    return direct, one_residual, bare

def one(a, b, x):
    direct = sum((h for ((v, _), h) in paths(full, a, b) if x in v), Q())
    stitched = sum((h * g(rest, x, b) for (v, rest), h in paths(full, a, x)
                    if b not in v), Q())
    assert direct == stitched
    return direct

def emit(label, value):
    print(f"{label}\t{value}\t{float(value):.12f}")

@lru_cache(None)
def component_mask(occupied, x):
    visited = 1 << x
    todo = [x]
    for pos in todo:
        for i, nxt in adj[pos]:
            if occupied & (1 << i) and not visited & (1 << nxt):
                visited |= 1 << nxt
                todo.append(nxt)
    return visited

@lru_cache(None)
def roots(s1, s2, rest, x):
    # First integer current is on full, second on rest. Read both within rest.
    mandatory = defaultdict(Q)
    for first, f in subsets[s1]:
        for second, h in subsets[s2]:
            if not second & ~rest:
                mandatory[(first | second) & rest] += f * h
    law = defaultdict(Q)
    for mask, h in mandatory.items():
        free = rest ^ mask
        extra = free
        while True:
            # At an even-even bond the two independent currents open with t^2.
            m = extra.bit_count()
            weight = Q(8**(free.bit_count()-m),9**free.bit_count())
            law[component_mask(mask|extra,x)] += h*weight
            if extra == 0:
                break
            extra = (extra-1) & free
    norm = sum(law.values())
    return tuple((k,w/norm) for k,w in law.items())

def pair(u,v):
    return (1 << u) ^ (1 << v)

def original_weights():
    a,b,c,d = 0,7,1,6
    D = (2,3,4,5)
    dm = sum(1 << x for x in D)
    hit = first = transfer = joint = moment1 = moment2 = reciprocal = joint_exact = Q()
    for (trail, _), h in paths(full,a,b):
        marked = dm & sum(1 << v for v in set(trail))
        for support, prob in roots(pair(c,d),0,full,c):
            n = (support & marked).bit_count()
            hit += h * g(full,c,d)*prob*(n>0)
            moment1 += h * g(full,c,d)*prob*n
            moment2 += h * g(full,c,d)*prob*n*n
    for x in D:
        for (eta, rest), h in paths(full,a,x):
            taboo = sum(1 << v for v in set(eta[:-1]))
            mixed = roots(pair(x,b),0,rest,x)
            for y in D+(b,):
                obs = sum(w for k,w in mixed if k & (1 << y))
                assert obs*g(full,x,b) == g(rest,x,y)*g(full,y,b)
            hx = h*g(full,c,x)*g(full,d,x)*g(rest,x,b)*(b not in eta)
            first += hx*sum(w for k,w in roots(pair(x,c),pair(x,d),full,x)
                            if not k & taboo & dm)
            transfer += hx
            future = past = Q()
            plant = h*g(full,x,b)*g(full,x,c)*g(full,x,d)
            throughput = hx/plant
            for y in (set(eta[:-1]) & set(D)):
                past += g(full,x,y)*(g(full,y,c)/g(full,x,c)+g(full,y,d)/g(full,x,d))
            blue = roots(pair(x,c),pair(x,d),full,x)
            for y in D:
                if y in eta:
                    continue
                joint_exact += plant * (b not in eta) * g(rest,x,y)*g(full,y,b)/g(full,x,b)*sum(
                    w for k,w in blue if k & (1 << y))
                future += h*g(rest,x,y)*g(full,y,b)*g(full,x,y)*(
                    g(full,x,c)*g(full,y,d) + g(full,x,d)*g(full,y,c))
            joint += future
            budget = throughput*(1+past)+future/plant
            if budget:
                reciprocal += plant*throughput**2/budget
    assert reciprocal <= hit
    assert first == hit and transfer == moment1
    assert moment2 <= transfer+2*joint_exact <= transfer+2*joint
    u = sum(g(full,i,j)*g(full,k,l) for i,j,k,l in
            ((a,b,c,d),(a,c,b,d),(a,d,b,c))) - z(full,pair(a,b)^pair(c,d))/z(full,0)
    cert = transfer**2/(transfer+2*joint)
    assert cert <= hit <= u
    print("four distinct cube endpoints and four candidate sites")
    for label, value in (("physical fourth deficit", u),("physical first hit, both enumerations",hit),
                         ("one-visit mass, both enumerations",transfer),
                         ("true second moment",moment2),("ordered second-moment upper",transfer+2*joint),
                         ("ordered four-point certificate",cert),("four-arm joint certificate",transfer**2/(transfer+2*joint_exact)),("reciprocal past/future certificate",reciprocal)):
        emit(label, value)

def check():
    original_weights()
    for a, b, x in permutations(vertices, 3):
        one(a, b, x)
    totals = [Q(), Q(), Q()]
    count = 0
    for a, b, x, y in permutations(vertices, 4):
        data = ordered(a, b, x, y)
        count += 1
        if a == 0 and b == 7:
            for i, value in enumerate(data):
                totals[i] += value * g(full, x, y)
    print(f"one-visit identities\t336\ntwo-visit identities and bounds\t{count}")
    print("weighted sums for a=0,b=7,D=cube minus endpoints\texact\tdecimal")
    for label, value in zip(("exact ordered two-visit", "one deleted-domain bound", "full product bound"), totals):
        emit(label, value)
    emit("one deleted-domain bound / full product bound", totals[1] / totals[2])
    emit("exact ordered two-visit / full product bound", totals[0] / totals[2])
    emit("native one-visit / undepleted one-visit sum",
         sum(one(0,7,x) for x in range(1,7)) /
         sum(g(full,0,x)*g(full,x,7) for x in range(1,7)))

if __name__ == "__main__":
    check()

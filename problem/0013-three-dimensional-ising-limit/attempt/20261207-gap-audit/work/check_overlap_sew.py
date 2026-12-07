"""Check the sewn law and uncolored bounds on a nonuniform four-site diamond."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod


edges = [(0, 1, Q(2)), (1, 2, Q(3, 2)), (2, 3, Q(5, 4)),
         (3, 0, Q(4, 3)), (0, 2, Q(7, 5))]
sites = tuple(range(4))
signs = list(product([1, -1], repeat=4))
f = (Q(2, 3), Q(1, 3), Q(0), Q(0))
k = (Q(0), Q(0), Q(3, 5), Q(2, 5))


def raw(spin):
    return prod(j**(spin[u]*spin[v]) for u, v, j in edges)


def window(spin, weights):
    return sum(x*w for w, x in zip(weights, spin))


partition = sum(map(raw, signs))
prob = {s: raw(s)/partition for s in signs}
X = {s: window(s, f) for s in signs}
Y = {s: window(s, k) for s in signs}


def moment(function):
    return sum(prob[s]*function(X[s], Y[s]) for s in signs)


leg = moment(lambda x, y: x*y)
cumulant = (moment(lambda x, y: x*x*y*y) - 2*leg**2
            - moment(lambda x, y: x*x)*moment(lambda x, y: y*y))
cluster_prob = defaultdict(Q)
disagree_mass = defaultdict(Q)
remaining_mass = defaultdict(Q)
colors = defaultdict(Q)
uncolored = defaultdict(Q)
factorial = Q(0)
paths = [(0, 1), (0, 1, 2), (1, 0, 3)]
path_results = {path: [Q(0) for _ in range(4)] for path in paths}
for first, second in product(signs, repeat=2):
    allowed = [(u, v, j) for u, v, j in edges
               if first[u] == first[v] and second[u] == second[v]]
    for openings in product([0, 1], repeat=len(allowed)):
        weight = prob[first]*prob[second]
        blocks = [{i} for i in sites]
        for opened, (u, v, j) in zip(openings, allowed):
            weight *= 1-j**-4 if opened else j**-4
            if opened:
                a = next(block for block in blocks if u in block)
                b = next(block for block in blocks if v in block)
                if a != b:
                    a.update(b)
                    blocks.remove(b)
        mass = [Q(0), Q(0)]
        measures = {}
        agreeing = []
        for block in blocks:
            root = next(iter(block))
            color = first[root] != second[root]
            key = tuple(sorted(block))
            measures[key] = sum(f[i] for i in block)*sum(k[j] for j in block)
            mass[color] += measures[key]
            if not color:
                agreeing.append(key)
        total = sum(mass)
        open_edges = {frozenset((u, v)) for opened, (u, v, j) in zip(openings, allowed) if opened}
        for path, stats in path_results.items():
            if not all(frozenset(pair) in open_edges for pair in zip(path, path[1:])):
                continue
            root = next(key for key in measures if path[0] in key)
            stats[0] += weight
            stats[1] += weight*(total-measures[root])
            stats[2] += weight*sum(f[i] for i in root)
            stats[3] += weight*sum(k[i] for i in root)
        for key in agreeing:
            cluster_prob[key] += weight
            disagree_mass[key] += weight*mass[1]
            remaining_mass[key] += weight*(total - measures[key])
        colors[tuple(mass)] += weight
        uncolored[total, max(measures.values())] += weight
        factorial += weight*(total**2 - sum(m*m for m in measures.values()))

assert sum(colors.values()) == 1
assert sum(p*a for (a, b), p in colors.items()) == leg/2
assert cumulant == 8*(sum(p*a*b for (a, b), p in colors.items()) - leg**2/4)
assert -cumulant >= 2*leg**2 - 4*factorial
thresholds = sorted({value for pair in colors for value in pair})
for a, b in product(thresholds, repeat=2):
    pa = sum(p for (u, v), p in colors.items() if u >= a)
    pb = sum(p for (u, v), p in colors.items() if v >= b)
    both = sum(p for (u, v), p in colors.items() if u >= a and v >= b)
    assert both <= pa*pb
for cap in thresholds:
    mean = Q(0)
    product_mean = Q(0)
    for (total, largest), p in uncolored.items():
        high = min(cap, max(total/2, largest))
        low = min(cap, min(total/2, total-largest))
        mean += p*(high+low)/2
        product_mean += p*high*low
    assert -cumulant >= 8*(mean**2 - product_mean)
for path, (chance, residual, xmass, ymass) in path_results.items():
    pinned = [s for s in signs if all(s[i] == 1 for i in path)]
    z = sum(prob[s] for s in pinned)
    mean_x = sum(prob[s]*X[s] for s in pinned)/z
    mean_y = sum(prob[s]*Y[s] for s in pinned)/z
    pinned_cov = sum(prob[s]*X[s]*Y[s] for s in pinned)/z - mean_x*mean_y
    assert xmass/chance == mean_x and ymass/chance == mean_y
    assert residual/chance <= pinned_cov
    edge_params = {frozenset((u, v)): j for (u, v, j) in edges}
    assert chance == 4*z*z*prod(1-edge_params[frozenset(pair)]**-4 for pair in zip(path, path[1:]))
for block, chance in cluster_prob.items():
    ext = [i for i in sites if i not in block]
    z = Q(0)
    symmetric = Q(0)
    same_sheet = Q(0)
    for a, b in product(product([1, -1], repeat=len(ext)), repeat=2):
        s, r = dict(zip(ext, a)), dict(zip(ext, b))
        weight = Q(1)
        for u, v, j in edges:
            if u in s and v in s:
                weight *= j**(s[u]*s[v] + r[u]*r[v])
            elif (u in s) != (v in s):
                i = u if u in s else v
                weight *= j**(s[i]*r[i])
        z += weight
        symmetric += weight * sum(f[i]*(s[i]+r[i])/2 for i in ext) * sum(k[i]*(s[i]+r[i])/2 for i in ext)
        same_sheet += weight * sum(f[i]*s[i] for i in ext) * sum(k[i]*s[i] for i in ext)
    assert disagree_mass[block]*z == chance*symmetric
    assert remaining_mass[block]*z == chance*same_sheet
print('Exact mixed fourth cumulant, all threshold pairs, factorial and balanced bounds,',
      len(cluster_prob), 'individual sewn complements and three path-pinned residuals.')

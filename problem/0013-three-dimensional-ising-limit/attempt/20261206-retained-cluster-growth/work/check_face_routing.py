"""Finite checks for plane witnesses, integer routing and controlled FK edits."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, e, floor, isclose, log, log2

from check_protected_face import fk_table


def entropy(weights):
    total = sum(weights)
    return -sum(w / total * log2(w / total) for w in weights if w)


def part(k):
    return k * log2(k) if k else 0.


def tickets(scores, budget):
    occupied = [i for i, score in enumerate(scores) if score is not None]
    increments = sorted(
        ((scores[i] - (part(k) - part(k - 1)), i, -k)
         for i in occupied for k in range(1, budget + 1)), reverse=True
    )
    counts = Counter(i for _, i, _ in increments[:budget])
    return entropy(counts.values()) + sum(counts[i] * scores[i] for i in occupied) / budget


def allocations(k, n):
    if n == 1:
        yield (k,)
    else:
        for i in range(k + 1):
            for rest in allocations(k - i, n - 1):
                yield (i,) + rest


def check_tickets():
    for budget in (4, 8, 16, 32):
        loss = (3/e + 1/(8*(budget // 4))) / (budget * log(2))
        for counts in ((1, 0, 0, 0), (1, 1, 1, 1), (1, 19, 3, 0),
                       (273, 5, 1, 9), (3, 12345, 299, 33)):
            scores = [log2(c) if c else None for c in counts]
            opt = tickets(scores, budget)
            all_counts = (a for a in allocations(budget, len(scores))
                          if all(x == 0 or c > 0 for x, c in zip(a, counts)))
            brute = max(entropy(a) + sum(x * t for x, t in zip(a, scores) if x) / budget
                        for a in all_counts)
            assert isclose(brute, opt, abs_tol=1e-12)
            assert -1e-12 <= log2(sum(counts)) - opt <= loss + 1e-12
        # Carry only a finite score up a four-level asymmetric tree.
        level = [(int((i*i + 7*i + 11) % 17 >= i % 13), None) for i in range(4**4)]
        level = [(n, 0. if n else None) for n, _ in level]
        for h in range(1, 5):
            parents = []
            for j in range(0, len(level), 4):
                n = sum(row[0] for row in level[j:j+4])
                if n:
                    optimum = tickets([row[1] for row in level[j:j+4]], budget)
                    score = floor(64 * optimum + 1e-12) / 64
                    assert -1e-12 <= log2(n) - score <= h * (loss + 1/64) + 1e-12
                else:
                    score = None
                parents.append((n, score))
            level = parents


def check_edits():
    t = Fraction(1, 4)
    edges = [(u, v, t) for u, v in ((0,1), (1,2), (2,3), (3,4), (4,0), (2,4))]
    rows = fk_table(5, edges)
    face = (0, 1, 3, 4)
    weights = {mask: w for mask, _, w in rows}
    maxima = {mask: max(Counter(g[i] for i in face).values()) for mask, g, _ in rows}
    weight_ratio = max(1, (1-t) / t)
    for k in (0, 1, 2):
        changed = Counter()
        for mask, groups, prob in rows:
            target = max(maxima[mask | added] for added in weights if added.bit_count() <= k)
            labels = set(groups)
            quotient = {(groups[u], groups[v]) for u, v, _ in edges if groups[u] != groups[v]}
            best = 0
            for j in range(1, min(k + 1, len(labels)) + 1):
                for subset in combinations(labels, j):
                    seen = {subset[0]}
                    for _ in range(j):
                        for u, v in quotient:
                            if u in subset and v in subset and (u in seen or v in seen):
                                seen.update((u, v))
                    if len(seen) == j:
                        best = max(best, sum(groups[i] in seen for i in face))
            assert target == best
            changed[target] += prob
        for m in range(1, len(face) + 1):
            before = sum(w for mask, w in weights.items() if maxima[mask] >= m)
            after = sum(w for size, w in changed.items() if size >= m)
            assert before <= after <= before * sum(comb(len(edges), i)*weight_ratio**i
                                                  for i in range(k + 1))
    # Each branch of this stopping rule has its own strongest path witness.
    bucket = defaultdict(list)
    for mask, groups, weight in rows:
        seen = 1 | 1 << (2 if mask & 1 else 4)
        bucket[seen, seen & mask].append((groups, weight))
    for (seen, opened), trials in bucket.items():
        mass = sum(w for _, w in trials)
        native = sum(w * max(Counter(g[i] for i in face).values()) for g, w in trials) / mass
        # Known-open edges transmit with probability one; unseen single edges use t.
        path = [[Fraction(i == j) for j in range(5)] for i in range(5)]
        for i, (u, v, _) in enumerate(edges):
            value = 1 if opened >> i & 1 else 0 if seen >> i & 1 else t
            path[u][v] = path[v][u] = value
        for h, i, j in product(range(5), repeat=3):
            path[i][j] = max(path[i][j], path[i][h] * path[h][j])
        assert max(sum(path[i][u] for u in face) for i in range(5)) <= native


def check_address_information():
    # Two successive reveals with an address chosen between them.
    bern = lambda value, chance: chance if value else 1 - chance
    divergence = lambda a, b: sum(bern(i, a) * log(bern(i, a) / bern(i, b)) for i in (0, 1))
    native_first, native_last, trial_first = .25, .4, .6
    by_graph = defaultdict(list)
    edge_cost = divergence(trial_first, native_first)
    offered = 0.
    for first in range(2):
        w = bern(first, trial_first)
        route = .7 if first else .3
        offered += w * entropy((route, 1 - route))
        for address in range(2):
            prior = w * bern(address, route)
            tilt = .8 if address else .2
            edge_cost += prior * divergence(tilt, native_last)
            for last in range(2):
                by_graph[first, last].append(prior * bern(last, tilt))
    posterior, graph_cost = 0., 0.
    for (first, last), weights in by_graph.items():
        mass = sum(weights)
        posterior += mass * entropy(weights)
        graph_cost += mass * log(mass / (bern(first, native_first) * bern(last, native_last)))
    assert 0 < graph_cost < edge_cost
    assert isclose(posterior, offered - (edge_cost - graph_cost) / log(2))


def check_leaf_contacts():
    t = Fraction(1, 4)
    internal = [(0, 1, t), (1, 2, t), (3, 4, t), (4, 5, t)]
    edges = internal + [(i, 3 + i, t) for i in range(3)]
    trials = defaultdict(list)
    for mask, groups, w in fk_table(6, edges):
        maximum = max(max(Counter(groups[i] for i in face).values())
                      for face in (range(3), range(3, 6)))
        trials[mask & 15].append((mask >> 4, maximum, w))
    for mask, labels, _ in fk_table(6, internal):
        data = trials[mask]
        total = sum(w for _, _, w in data)
        for opened in (0, 1, 2, 4):
            # Positions on the chosen common seams may start identified.
            records = [(k, m, w) for k, m, w in data if k & opened == opened]
            mass = sum(w for _, _, w in records)
            assert mass >= total * t**opened.bit_count()
            reach = [[0 if labels[i] == labels[j] else 12 for j in range(6)] for i in range(6)]
            for i in range(3):
                reach[i][i+3] = reach[i+3][i] = int(not (opened >> i & 1))
            for h, i, j in product(range(6), repeat=3):
                reach[i][j] = min(reach[i][j], reach[i][h] + reach[h][j])
            conditional = sum(m*w for _, m, w in records) / mass
            for d in range(4):
                best = max(sum(reach[i][j] <= d for j in face)
                           for i in range(6) for face in (range(3), range(3,6)))
                assert t**d * best <= conditional
    # Projection bound for independent expansion, including signed coefficients.
    rows = fk_table(3, internal[:2])
    for z in range(3):
        for a in ((1,2,0), (2,-1,0), (0,-2,1)):
            first = second = hit = Fraction(0)
            for _, g, w in rows:
                grouped = Counter()
                for i, v in enumerate(a):
                    grouped[g[i]] += v
                first += w * grouped[g[z]]
                second += w * sum(x*x for x in grouped.values())
                hit += w * any(a[i] and g[i] == g[z] for i in range(3))
            assert first**2 <= hit * second


if __name__ == "__main__":
    check_tickets()
    check_edits()
    check_address_information()
    check_leaf_contacts()
    print("Verified integer routing, address information, edits, stopped witnesses and leaf contacts.")

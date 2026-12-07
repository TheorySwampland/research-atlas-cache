"""Finite-graph checks of mass transport, pinning, and the cube transmission threshold."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
import math
from pathlib import Path
import runpy

from check_layer import partition


def states(n, bonds):
    for bits in product((0, 1), repeat=len(bonds)):
        edges = [(i, j) for bit, (i, j, _) in zip(bits, bonds) if bit]
        labels = partition(n, edges)
        weight = Q(2**len(set(labels))) * math.prod(v for bit, (_, _, v) in zip(bits, bonds) if bit)
        yield bits, labels, weight


def check_carried_mass():
    v, w, outside = Q(2, 3), Q(7, 5), Q(5, 7)
    base = [Q(5), Q(3), Q(7)]
    bonus = [Q(11, 5), Q(9, 2), Q(3, 7)]
    total = 2 + v + w
    left, right = v * (base[2] + bonus[0]) / total, w * (base[2] + bonus[1]) / total
    extra = base[2] + bonus[0] + bonus[1] - left - right
    weighted = defaultdict(lambda: [Q(0), Q(0)])
    for bits, labels, weight in states(3, [(0, 2, v), (2, 1, w), (0, 1, outside)]):
        key = (bits[0] and bits[1], bits[2])
        mass = sum(a for a, c in zip(base, labels) if c == labels[0])
        for opened, b, start in zip(bits, bonus, (0, 2, 0)):
            if opened and labels[start] == labels[0]:
                mass += b
        weighted[key][0] += weight
        weighted[key][1] += weight * mass
    for bits, labels, weight in states(2, [(0, 1, v * w / total), (0, 1, outside)]):
        raw_weight, raw_mass = weighted[bits]
        assert raw_weight == total * weight
        reduced = base[0] + left
        if labels[0] == labels[1]:
            reduced += base[1] + right + bits[0] * extra + bits[1] * bonus[2]
        assert reduced == raw_mass / raw_weight
    a = v * w / total
    z = a + outside + a * outside
    parallel = (a * (1 + outside) * extra + outside * (1 + a) * bonus[2]) / z
    grouped = [val for bits, val in weighted.items() if any(bits)]
    assert sum(s for _, s in grouped) / sum(p for p, _ in grouped) == sum(base[:2]) + left + right + parallel


def check_ghost():
    ratio = Q(3, 2)
    terminals = 3
    passive = [(3, 4, 2), (4, 5, 1)]
    direct = [(0, 1, 1)]
    face = [(0, 3, 1), (2, 3, 3), (1, 4, 2), (1, 5, 1)]
    bonds = [(i, j, ratio**n - 1) for i, j, n in passive + direct + face]
    native, pinned = defaultdict(Q), defaultdict(Q)
    for bits, labels, wt in states(6, bonds):
        key = bits[:len(passive)]
        native[key] += wt
        pinned[key] += wt / 2**len(set(labels[:terminals]))
    corrections = {}
    for key in native:
        labels = partition(6, [(i, j) for bit, (i, j, _) in zip(key, passive) if bit])
        connections = defaultdict(list)
        for i, v, n in face:
            connections[labels[v]].append((i, n))
        den = num = Q(0)
        for spin in product((0, 1), repeat=terminals):
            bare = math.prod(ratio**n for i, j, n in direct if spin[i] == spin[j])
            score = Q(1)
            for links in connections.values():
                h = sum(n for _, n in links)
                plus = sum(n for i, n in links if spin[i])
                score *= (ratio**plus + ratio**(h - plus)) / (1 + ratio**h)
            den += bare
            num += bare * score
        corrections[key] = num / den
        assert Q(1, 4) <= corrections[key] <= 1
    recovered = {k: p * corrections[k] for k, p in pinned.items()}
    assert all(native[k] / sum(native.values()) == recovered[k] / sum(recovered.values()) for k in native)


def check_two_terminal_region():
    # The interior diamond has a chord and nonuniform open-edge masses.
    bonds = [(0,2,Q(1,2)),(0,3,Q(4,5)),(2,1,Q(5,4)),(3,1,Q(2)),(2,3,Q(3,2))]
    size = [0, 0, 4, 7]
    bonus = [2, 0, 3, 1, 5]
    sector = [[Q(0)] * 3 for _ in range(2)]
    for bits, labels, weight in states(4, bonds):
        linked = labels[0] == labels[1]
        partial = weight / (2 if linked else 4)
        values = Counter()
        for i, a in enumerate(size):
            values[labels[i]] += a
        for b, (i, _, _), d in zip(bits, bonds, bonus):
            values[labels[i]] += b*d
        row = sector[linked]
        row[0] += partial
        row[1] += partial * values[labels[0]]
        row[2] += partial * values[labels[1]]
    z0, left, right = sector[0]
    z1, joined, _ = sector[1]
    left, right, joined = left/z0, right/z0, joined/z1
    d = joined - left - right
    assert d >= 0
    for exterior in (Q(1,3), Q(5)):
        # Connect an outside probe to endpoint 1, and put a direct alternative
        # between the endpoints. Its mean collected mass must agree.
        env = [(1,4,exterior),(0,1,Q(2))]
        zn = mass = Q(0)
        for bits, labels, w in states(5, bonds + env):
            zn += w
            mass += w * (sum(a for i,a in enumerate(size) if labels[i] == labels[4])
                         + sum(v for b,(i,_,_),v in zip(bits,bonds,bonus) if b and labels[i] == labels[4]))
        zr = reduced = Q(0)
        for bits, labels, w in states(3, [(0,1,z1/z0),(1,2,exterior),(0,1,Q(2))]):
            zr += w
            reduced += w * ((left + bits[0]*d) * (labels[0] == labels[2]) + right * (labels[1] == labels[2]))
        assert zn == z0*zr and mass/zn == reduced/zr


def check_terminal_scores():
    transfer = runpy.run_path(str(Path(__file__).resolve().parents[1] / "probe" / "terminal-transfer.py"))
    beta = math.atanh(.2)
    record = {"masses": [17, 11, 8, 2, 12, 4, 5, 3], "direct": [0] * 12}
    pairs = transfer["PAIRS"]
    direct = [(0, 1, 2), (1, 3, 1), (3, 7, 2)]
    for i, j, n in direct:
        record["direct"][pairs.index((i, j))] = n
    # Two equal contact profiles represent physical clusters of different sizes.
    ns = [0, 3, 2, 0, 1, 0, 0, 0]
    profile = {"multi": [[0, ns, 2, 14]], "pendant": [[6, 2, 1, 10]]}
    core = transfer["identity"]()
    for i, j, n in direct:
        core = transfer["fold"](core, transfer["direct_atom"](i, j, n, beta))
    corr = transfer["correlations"]([(i, j, beta*n) for i, j, n in direct])
    got = transfer["passive_read"](record, core, "star", profile, beta, corr)
    sizes = record["masses"] + [6, 8, 10]
    group_links = [(i, v, n) for i, n in enumerate(ns) if n for v in (8, 9)]
    physical = direct + group_links + [(6, 10, 2)]

    def exhaustive(links):
        norm = Q(0)
        anchored, best = [Q(0)] * 8, Q(0)
        table = defaultdict(lambda: [Q(0), *([Q(0)] * 8)])
        for _, labels, wt in states(11, [(i, j, Q(3, 2)**n - 1) for i, j, n in links]):
            masses = Counter()
            for i, a in enumerate(sizes):
                masses[labels[i]] += a
            key = tuple(next(j for j in range(8) if labels[i] == labels[j]) for i in range(8))
            table[key][0] += wt
            norm += wt
            for i in range(8):
                x = wt * masses[labels[i]]
                anchored[i] += x
                table[key][1+i] += x
            best += wt * max(masses[labels[i]] for i in range(8))
        return max(anchored)/norm, sum(max(v[1:]) for v in table.values())/norm, best/norm

    fixed, credit, best = exhaustive(physical)
    assert math.isclose(got["anchored"], float(fixed), rel_tol=1e-12)
    assert math.isclose(got["credit"], float(credit), rel_tol=1e-12) and credit <= best
    restricted = [e for e in physical if not (e[0] == 4 and e[1] in (8, 9))]
    cut, _, _ = exhaustive(restricted)
    assert math.isclose(got["two_attachment"], float(cut), rel_tol=1e-12)


def check_cube():
    edges = [(i,j) for i,j in combinations(range(8), 2) if i ^ j in (1,2,4)]
    poly, norm = Counter(), Counter()
    for mask in range(1 << len(edges)):
        counts = Counter(partition(8, [e for j,e in enumerate(edges) if mask & (1 << j)]))
        k, weight = mask.bit_count(), 2**len(counts)
        poly[k] += max(counts.values()) * weight
        norm[k] += weight
    v = Q(3, 2)**2 - 1
    ratio = sum(c * v**k for k,c in poly.items()) / (8 * sum(c * v**k for k,c in norm.items()))
    assert ratio == Q(41214078117, 66500450341) and ratio**4 > Q(1, 8)


if __name__ == "__main__":
    check_carried_mass()
    check_ghost()
    check_two_terminal_region()
    check_terminal_scores()
    check_cube()
    print("Checked conditional edge mass, pinned and free marginals, eight-terminal scores, and 4096 cube states.")

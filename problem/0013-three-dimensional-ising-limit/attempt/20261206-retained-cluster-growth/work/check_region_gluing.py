"""Exact FK tests for partial port wiring and mass read after all identifications."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import isclose, prod
from pathlib import Path
import runpy

from check_seam_price import partition


def states(edges):
    for mask in range(1 << len(edges)):
        yield mask, prod(2 * t / (1 - t) for i, (_, _, t) in enumerate(edges) if mask >> i & 1)


def groups(n, edges, mask, wires=()):
    extra = [(a, b, 1) for a, b in wires]
    return partition(n, edges + extra, mask | (((1 << len(extra)) - 1) << len(edges)))


def masses(labels, weights):
    result = defaultdict(int)
    for label, weight in zip(labels, weights, strict=True):
        result[label] += weight
    return result


def moments(rows):
    z = sum(r[0] for r in rows)
    return tuple(sum(r[0] * r[i] for r in rows) / z for i in range(1, len(rows[0])))


def check_partial_wiring():
    # The two copies share three physical ports only at readout.
    edges = [(0, 3, Q(1, 3)), (1, 3, Q(2, 5)), (2, 3, Q(1, 2)), (0, 1, Q(1, 4)),
             (4, 7, Q(1, 2)), (5, 7, Q(2, 7)), (6, 7, Q(1, 5)), (4, 6, Q(1, 3))]
    weights = (6, 5, 7, 13, 0, 0, 0, 11, 17)
    wires = [(0, 4), (1, 5), (2, 6)]
    layers = [[] for _ in range(4)]
    recovered = [[] for _ in range(4)]
    capped = [[] for _ in range(3)]
    for mask, base_weight in states(edges):
        fully_joined = groups(9, edges, mask, wires)
        score = max(masses(fully_joined, weights).values())
        disjoint = groups(9, edges, mask)
        disjoint_count = len(set(disjoint))
        full_count = len(set(fully_joined))
        full_rank = 3 + full_count - disjoint_count
        for cap, layer in enumerate(capped):
            w0 = base_weight * 2**disjoint_count
            h = Q(2)**-max(0, full_rank - cap)
            layer.append((w0, score, 2**min(full_rank, cap), 2**full_rank, h))
        for j, layer in enumerate(layers):
            current = groups(9, edges, mask, wires[:j])
            count = len(set(current))
            next_connected = j < 3 and current[j] == current[j + 4]
            layer.append((base_weight * 2**count, score, int(next_connected), score * next_connected))
            rank = j + count - disjoint_count
            assert 0 <= rank <= full_rank
            recovered[j].append((base_weight * 2**full_count * Q(2)**(rank - full_rank), score))
        left = len(set(disjoint[:3]))
        right = len(set(disjoint[4:7]))
        both = len(set(fully_joined[:3]))
        assert len(set(fully_joined)) - len(set(disjoint)) == both - left - right
    means = [moments(rows) for rows in layers]
    assert [moments(rows)[0] for rows in recovered] == [row[0] for row in means]
    for current, following in zip(means, means[1:]):
        m, prob, joint = current
        assert following[0] - m == (joint - m * prob) / (1 + prob) >= 0
    assert means[0][0] == means[1][0] < means[-1][0]
    for cap, layer in enumerate(capped):
        z0 = sum(r[0] for r in layer)
        z_cap = sum(w*scale for w, _, scale, _, _ in layer)
        z_full = sum(w*scale for w, _, _, scale, _ in layer)
        cap_mean = sum(w*scale*m for w, m, scale, _, _ in layer) / z_cap
        budget = sum(w*scale*(1-h)*m for w, m, _, scale, h in layer) / z_full
        assert 1 <= z_cap/z0 <= 2**cap
        assert means[0][0] <= cap_mean <= means[-1][0] <= cap_mean + budget


def check_two_port_mass():
    inside = [(0, 2, Q(1, 3)), (2, 1, Q(1, 4)), (0, 3, Q(1, 2)),
              (3, 1, Q(2, 5)), (2, 3, Q(1, 5))]
    internal_mass = [0, 0, 6, 13]
    rows = []
    for mask, odds in states(inside):
        labels = groups(4, inside, mask)
        mass = masses(labels, internal_mass)
        joined = labels[0] == labels[1]
        rows.append((odds * 2**len(set(labels)), joined, mass[labels[0]], mass[labels[1]]))
    g, ra, rb = moments(rows)
    _, u1, _ = moments([r for r in rows if r[1]])
    _, ua, ub = moments([r for r in rows if not r[1]])
    d = u1 - ua - ub
    c_a, c_b = ua + g*d/(1+g), ub + g*d/(1+g)
    assert d > 0 and c_a + g*c_b == ra and g*c_a + c_b == rb

    strict_example = False
    for a, b, rival, wired, seeds in product((2, 9), (5, 11), (0, 7, 15, 26),
                                             (False, True), ((0,), (1,), (0, 1), ())):
        values = []
        for raw_w, joined, first, second in rows:
            w = raw_w * (1 + int(wired and joined))
            if joined or wired:
                physical = a + b + first + (0 if joined else second)
                avg = a + b + ua + ub + (d if joined else 0)
                static = a + b + c_a + c_b
                options = [(physical, avg, static)] if seeds else []
            else:
                options = [(a + first, a + ua, a + c_a), (b + second, b + ub, b + c_b)]
                options = [options[i] for i in seeds]
            options.append((rival, rival, rival))
            values.append((w, *(max(column) for column in zip(*options))))
        actual, with_bonus, with_static = moments(values)
        assert actual >= with_bonus >= with_static
        strict_example |= with_bonus > with_static
    assert strict_example


def check_three_port():
    # Two equal independent star centers and a triangle have the same boundary spin weight.
    stars = [(i, hub, Q(1, 3)) for hub in (3, 4) for i in range(3)]
    triangle = [(0, 1, Q(1, 5)), (1, 2, Q(1, 5)), (0, 2, Q(1, 5))]
    one_center = lambda sig: sum(prod(1 + Q(1, 3)*z*s for s in sig) for z in (-1, 1))
    ratios = {one_center(s)**2 / prod(1+t*s[a]*s[b] for a, b, t in triangle)
              for s in product((-1, 1), repeat=3)}
    assert len(ratios) == 1
    tested = set()
    for wires in ([], [(0, 1)], [(1, 2)], [(0, 2)], [(0, 1), (1, 2)]):
        for physical in ((4, 5, 7, 0, 0, 0), (6, 6, 6, 0, 0, 16), (0, 1, 8, 0, 0, 9)):
            reference = groups(6, [], 0, wires)
            sizes = masses(reference, physical)
            touched = sorted(set(reference[:3]), key=sizes.__getitem__, reverse=True)
            outside = max([sizes[k] for k in sizes if k not in touched] + [0])
            low = [k for k in touched[2:]]
            totals, lifts = [], []
            for graph in (stars, triangle):
                values = []
                unjoined_z = Q(0)
                for mask, odds in states(graph):
                    part = groups(6, graph, mask, wires)
                    w = odds * 2**len(set(part))
                    before = groups(6, graph, mask)
                    unjoined_z += odds * 2**len(set(before))
                    exact = max(masses(part, physical).values())
                    kept = [weight if reference[i] not in low else 0 for i, weight in enumerate(physical)]
                    pair_only = max(masses(part, kept).values())
                    connected = len(touched) < 2 or part[touched[0]] == part[touched[1]]
                    values.append((w, exact, pair_only, connected))
                totals.append(moments(values))
                lifts.append(sum(v[0] for v in values) / unjoined_z)
            assert lifts[0] == lifts[1]
            assert totals[0][1:] == totals[1][1:]
            base = max(outside, sizes[touched[0]])
            possible = sum(sizes[k] for k in touched[:2])
            assert totals[0][1] == base + totals[0][2]*max(0, possible-base)
            diff = totals[0][0] - totals[1][0]
            assert abs(diff) <= sum(sizes[k] for k in low)
            tested.add((diff > 0) - (diff < 0))
    assert tested == {-1, 0, 1}


def check_four_trials():
    reducer = Path(__file__).resolve().parents[1] / "probe" / "region-cap.py"
    estimate = runpy.run_path(str(reducer))["four_trial_bound"]
    mass = (4, 13, 26)
    accept = (Q(1), Q(1, 2), Q(1, 4))
    m0 = 4
    full = Q(sum(mass), 3)
    z = sum(accept)/3
    clipped = sum(h*m for h, m in zip(accept, mass)) / (3*z)
    upper = full - clipped + (1-z)**4*(clipped-m0)
    samples = [estimate([mass[i] for i in ids], [float(accept[i]) for i in ids], m0)
               for ids in product(range(3), repeat=4)]
    assert isclose(sum(samples)/len(samples), upper, rel_tol=1e-14)
    assert 0 < full - clipped < upper


if __name__ == "__main__":
    check_partial_wiring()
    check_two_port_mass()
    check_three_port()
    check_four_trials()
    print("Verified partial wiring, rank caps, four-trial budgets, two-port masses and star/triangle readouts.")

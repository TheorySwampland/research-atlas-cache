"""Exhaust the affine hull on five vertices and a pair of joined diamonds."""

from itertools import combinations
from check_cycle_gate import component, parity


def dimension(vectors):
    pivot = {}
    for value in vectors:
        while value:
            bit = value.bit_length() - 1
            if bit not in pivot:
                pivot[bit] = value
                break
            value ^= pivot[bit]
    return len(pivot)


def induced(edges, opened, removed):
    return sum(1 << i for i, (u, v) in enumerate(edges)
               if opened & (1 << i) and not (removed & ((1 << u) | (1 << v))))


def paths(edges, opened, x, y, vertices, current=0):
    if x == y:
        yield current, vertices
        return
    for i, ends in enumerate(edges):
        if x not in ends or not opened & (1 << i):
            continue
        other = ends[0] ^ ends[1] ^ x
        if not vertices & (1 << other):
            yield from paths(edges, opened, other, y, vertices | (1 << other), current | (1 << i))


def check(edges, x, y, configurations, targets):
    cycles = [v for v in range(1 << len(edges)) if parity(edges, v) == 0]
    sourced = [v for v in range(1 << len(edges)) if parity(edges, v) == (1 << x) ^ (1 << y)]
    checked = improved = 0
    for opened in configurations:
        ambient = [v for v in cycles if v & opened == v]
        law = [v for v in sourced if v & opened == v]
        if not law:
            continue
        def space(g):
            return [v for v in ambient if v & g == v]
        for target in targets:
            punctured = induced(edges, opened, target)
            available = list(paths(edges, punctured, x, y, 1 << x))
            avoid = [v for v in law if not component(edges, v, x) & target]
            if not available:
                assert not avoid
                continue
            base, mandatory = available[0]
            for _, sites in available:
                mandatory &= sites
            no_red = space(punctured)
            no_required = space(induced(edges, opened, mandatory))
            neither = space(induced(edges, opened, mandatory | target))
            k = dimension(ambient) - dimension(no_red) - dimension(no_required) + dimension(neither)
            assert k == dimension(ambient) - dimension(no_red + no_required)
            predicted = list(no_red)
            for _, sites in available:
                predicted.extend(space(induced(edges, opened, sites)))
            true_span = [v ^ base for v in avoid]
            assert dimension(predicted) == dimension(true_span) == dimension(predicted + true_span)
            assert len(avoid) * (1 << k) <= len(law)
            required_edges = punctured
            for path, _ in available:
                required_edges &= path
            contacts = sum(1 << e for e, (u, v) in enumerate(edges)
                           if ((1 << u) & mandatory and (1 << v) & target)
                           or ((1 << v) & mandatory and (1 << u) & target))
            coordinate_rank = dimension(v & (contacts | required_edges) for v in ambient)
            assert k >= coordinate_rank
            improved += k > coordinate_rank
            checked += 1
    return checked, improved


if __name__ == "__main__":
    complete = list(combinations(range(5), 2))
    totals = check(complete, 0, 4, range(1 << len(complete)), [a << 1 for a in range(8)])
    assert totals[0] == 5610
    print("five-site avoidable cases and strict rank improvements", totals)
    edges = [(0,1),(1,3),(0,2),(2,3),(3,4),(4,6),(3,5),(5,6),(1,7),(7,4)]
    full = (1 << len(edges)) - 1
    assert check(edges, 0, 6, [full], [1 << 7]) == (1, 1)
    currents = [v for v in range(full + 1) if parity(edges, v) == (1 ^ (1 << 6))]
    hits = [v for v in currents if component(edges, v, 0) & (1 << 7)]
    assert len(currents) == 8 and len(hits) == 4
    print("joined diamonds without any coordinate gate: 4 out of 8 hit")

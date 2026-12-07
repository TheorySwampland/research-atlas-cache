"""Two stopped blue prefixes, common-edge paths and mixed-domain vacuum checks."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache

from check_ordered_bubble import adj, component_mask, edges, full, g, pair, subsets, vertices, z


def stop_at(odd, a, core):
    pos = a
    retired = 0
    while not core & (1 << pos):
        for edge, nxt in adj[pos]:
            bit = 1 << edge
            if retired & bit:
                continue
            retired |= bit
            if odd & bit:
                pos = nxt
                break
        else:
            raise AssertionError("source trail exited before reaching core")
    return pos, full ^ retired


def core_geometry(core):
    internal = external = boundary = 0
    for i, (u, v) in enumerate(edges):
        cu, cv = core & (1 << u), core & (1 << v)
        if cu and cv:
            internal |= 1 << i
        elif not cu and not cv:
            external |= 1 << i
        else:
            boundary |= 1 << (v if cu else u)
    return internal, external, boundary


@lru_cache(None)
def feature(occupied, shared, x, c, d, core):
    _, external, boundary = core_geometry(core)
    root = component_mask(occupied, x)
    reachable = component_mask(occupied & external, c) | component_mask(occupied & external, d)
    forced = nontrivial = 0
    for y in vertices:
        bit = 1 << y
        if root & bit and not (reachable | core) & bit:
            assert component_mask(occupied & shared & external, y) & boundary
            forced += 1
            nontrivial += not bool(boundary & bit)
    return forced, nontrivial


def test_path():
    x = 2
    core = (1 << 2) | (1 << 6)
    c, d = 0, 4
    internal, _, _ = core_geometry(core)
    covered = hits = nontrivial = 0
    domains = set()
    for p, _ in subsets[pair(c, x)]:
        u, left = stop_at(p, c, core)
        for q, _ in subsets[pair(d, x)]:
            v, right = stop_at(q, d, core)
            assert internal & left & right == internal
            assert (1 << u) & core and (1 << v) & core
            domains.add((left, right))
            shared = left & right
            mandatory = p | q
            free = full ^ mandatory
            extra = free
            while True:
                a, b = feature(mandatory | extra, shared, x, c, d, core)
                covered += 1
                hits += a
                nontrivial += b
                if not extra:
                    break
                extra = (extra - 1) & free
    print("integer_support_and_parity_reports", covered, sep="\t")
    print("forced_common_paths", hits, sep="\t")
    print("forced_nonzero_common_paths", nontrivial, sep="\t")
    assert nontrivial > 0
    return domains


def test_mixed(domains):
    _, external, _ = core_geometry((1 << 2) | (1 << 6))
    count = 0
    for h, k in sorted(domains):
        common = h & k & external
        mandatory = defaultdict(Fraction)
        for first, p in subsets[0]:
            if first & ~h:
                continue
            for second, q in subsets[0]:
                if not second & ~k:
                    mandatory[(first | second) & common] += p * q
        norm = z(h, 0) * z(k, 0)
        law = defaultdict(Fraction)
        for required, mass in mandatory.items():
            free = common ^ required
            extra = free
            while True:
                coin = Fraction(8 ** (free.bit_count() - extra.bit_count()), 9 ** free.bit_count())
                law[required | extra] += mass * coin / norm
                if not extra:
                    break
                extra = (extra - 1) & free
        assert sum(law.values()) == 1
        for y in (1, 5):
            for w in (0, 3, 4, 7):
                visited = sum(p for mask, p in law.items() if component_mask(mask, y) & (1 << w))
                assert visited <= g(h, y, w) * g(k, y, w)
                count += 1
    print("distinct_residual_domain_pairs", len(domains), sep="\t")
    print("exact_mixed_domain_vacuum_bounds", count, sep="\t")


if __name__ == "__main__":
    test_mixed(test_path())

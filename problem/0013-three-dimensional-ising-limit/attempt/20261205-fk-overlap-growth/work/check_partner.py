"""Exact source parity, oriented bridge and hidden-window checks on a ladder."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import lcm, prod

from check_common_exploration import (
    EDGES, EXP_J, FULL, NEIGHBORS, PARITIES, T, boundary, ht, leg, source,
)


@cache
def component(support, root):
    sites = 1 << root
    for _ in range(6):
        for e, (u, v) in enumerate(EDGES):
            ends = (1 << u) | (1 << v)
            if support & (1 << e) and sites & ends:
                sites |= ends
    return sites


@cache
def current_weights():
    # The same integer denominator works for every state, even on a removed bond.
    edge_weights = []
    for exp_j in EXP_J:
        weights = (Q(1), (exp_j + 1/exp_j)/2 - 1, (exp_j - 1/exp_j)/2)
        denominator = lcm(*(w.denominator for w in weights))
        edge_weights.append(tuple(int(w*denominator) for w in weights))
    sectors = defaultdict(Counter)
    for counts in product(range(3), repeat=len(EDGES)):
        used = sum(1 << i for i, c in enumerate(counts) if c)
        odd = sum(1 << i for i, c in enumerate(counts) if c == 2)
        sectors[boundary(odd)][used] += prod(ws[c] for ws, c in zip(edge_weights, counts))
    return sectors


@cache
def parity(allowed, x, b, e):
    weights = PARITIES[source(x, b)]
    odd = sum((w for s, w in weights.items() if not s & ~allowed and s & (1 << e)), Q(0))
    return odd / ht(allowed, source(x, b))


def check_bridges():
    sectors = current_weights()
    checks = 0
    unequal = 0
    for allowed in range(1, FULL + 1):
        vacuum = [(s, w) for s, w in sectors[0].items() if not s & ~allowed]
        for b, c in combinations(range(6), 2):
            magnetic = leg(allowed, b, c)
            if not magnetic:
                continue
            unions = Counter()
            for s, w in sectors[source(b, c)].items():
                if not s & ~allowed:
                    for v, z in vacuum:
                        unions[s | v] += w*z
            mass = sum(unions.values())
            full_sector = sectors[source(b, c)]
            keep_magnetic = Q(sum(w for s, w in full_sector.items() if not s & ~allowed),
                              sum(full_sector.values()))
            keep_vacuum = Q(sum(w for _, w in vacuum), sum(sectors[0].values()))
            assert magnetic/leg(FULL, b, c) == keep_magnetic/keep_vacuum
            for e, (x, y) in enumerate(EDGES):
                bit = 1 << e
                if not allowed & bit or {x, y}.intersection((b, c)):
                    continue
                gx = [leg(allowed, x, z) for z in (b, c)]
                if not all(gx):
                    continue
                rho = prod(gx) / magnetic
                observed = sum(w for s, w in unions.items() if component(s, b) & (1 << x))
                assert rho == Q(observed, mass)
                signed = bridges = 0
                for s, w in unions.items():
                    c_side = component(s & ~bit, c)
                    if not s & bit or c_side & (1 << b):
                        continue
                    bridges += w
                    signed += w if c_side & (1 << x) else -w
                exp_j = EXP_J[e]
                sc = (exp_j**2 - exp_j**-2)/4
                probs = [parity(allowed, x, z, e) for z in (b, c)]
                rest = allowed & ~bit
                for g, p, z in zip(gx, probs, (b, c)):
                    gy = leg(rest, y, z)
                    assert p == T[e]*gy/(leg(rest, x, z) + T[e]*gy)
                    assert p == sc*(leg(allowed, y, z)/g - T[e])
                assert rho*(probs[0] - probs[1]) == Q(signed, mass)
                assert 1 - leg(rest, b, c)/magnetic >= Q(bridges, mass)
                checks += 1
                unequal += bool(signed)
    assert unequal
    return checks, unequal


def test_stopping():
    windows = ({2: Q(2, 3), 5: Q(1, 3)}, {2: Q(1, 4), 5: Q(3, 4)})
    windows += (windows[1],)

    def g(allowed, x, f):
        return sum(w*leg(allowed, x, b) for b, w in f.items())

    def pair(allowed, j):
        f, h = (w for i, w in enumerate(windows) if i != j)
        return sum(w*g(allowed, b, h) for b, w in f.items())

    reports = 0
    for a, reverse in product((0, 3), (False, True)):
        c = [pair(FULL, j) for j in range(3)]
        wick = sum(c[j]*g(FULL, a, f) for j, f in enumerate(windows))
        exact = Counter()
        for j, f in enumerate(windows):
            for b, wb in f.items():
                for odd, w in PARITIES[source(a, b)].items():
                    x, asked, trace = a, 0, []
                    while x in (0, 3):
                        neighbors = NEIGHBORS[x][::-1] if reverse else NEIGHBORS[x]
                        for e, y in neighbors:
                            bit = 1 << e
                            if asked & bit:
                                continue
                            asked |= bit
                            trace.append((e, bool(odd & bit)))
                            if odd & bit:
                                x = y
                                break
                        else:
                            raise AssertionError("a two-source trail must reach the separator")
                    exact[tuple(trace), j] += wb*w*c[j]/(ht(FULL)*wick)
        assert sum(exact.values()) == 1
        actual = sum(
            windows[0][b]*windows[1][u]*windows[2][v]*ht(FULL, source(a, b) ^ source(u, v))
            for b, u, v in product(*windows)
        ) / ht(FULL)
        survival = Q(0)
        for trace in {h for h, _ in exact}:
            x, allowed = a, FULL
            direct_live = Q(1)
            for e, positive in trace:
                y = next(y for index, y in NEIGHBORS[x] if index == e)
                rest = allowed & ~(1 << e)
                next_x = y if positive else x
                w = sum(pair(allowed, j)*g(allowed, x, f) for j, f in enumerate(windows))
                new_w = sum(pair(rest, j)*g(rest, next_x, f) for j, f in enumerate(windows))
                direct_live *= ht(rest)*new_w/(ht(allowed)*w)
                if positive:
                    direct_live *= T[e]
                x, allowed = next_x, rest
            bare = ht(allowed)/ht(FULL)*prod((T[e] for e, positive in trace if positive), start=Q(1))
            reference = [bare*c[j]*g(allowed, x, f)/wick for j, f in enumerate(windows)]
            assert reference == [exact[trace, j] for j in range(3)]
            assert direct_live == sum(p*pair(allowed, j)/c[j] for j, p in enumerate(reference))
            survival += direct_live
            reports += 1
        assert actual/wick <= survival <= 1
    return reports


def check_local_screen():
    sectors = current_weights()
    screen = (1 << 1) | (1 << 4)
    checks = strict = 0
    for x, b in product((0, 3), (2, 5)):
        original = sectors[source(x, b)]
        for allowed in range(FULL + 1):
            vacuum = [(s, w) for s, w in sectors[0].items() if not s & ~allowed]
            connected = reached_screen = 0
            for s, w in original.items():
                for v, z in vacuum:
                    sites = component((s & allowed) | v, x)
                    if sites & screen:
                        reached_screen += w*z
                    if sites & (1 << b):
                        connected += w*z
            mass = sum(original.values())*sum(w for _, w in vacuum)
            assert Q(connected, mass) == leg(allowed, x, b)/leg(FULL, x, b)
            assert connected <= reached_screen
            strict += connected < reached_screen
            checks += 1
    assert strict
    return checks


if __name__ == "__main__":
    identities, signed = check_bridges()
    reports = test_stopping()
    screens = check_local_screen()
    print(f"{identities} parity/bridge checks ({signed} with a signed signal), "
          f"{reports} stopped reports with three unrevealed partner labels, "
          f"{screens} mixed-current cut/screen checks.")

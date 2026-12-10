"""Exact finite free graph diagnostic of endpoint-contact/current formulae.

The graph is a nearest-neighbour plaquette with one attached vertex.  Its
four plaquette vertices are the counting core.  All five window weights
are positive and distinct.  This is not a critical asymptotic test.

Run with uv run python check_contact.py.  No external packages.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt, prod

# 3--2--4
# |  |
# 0--1
POINTS = [(0, 0), (1, 0), (1, 1), (0, 1), (2, 1)]
EDGES = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4)]
NVERT, NEDGE = len(POINTS), len(EDGES)
CORE = (1 << 4) - 1
WINDOW = (1, 2, 3, 5, 4)
INCIDENCE = [(1 << x) | (1 << y) for x, y in EDGES]
PAIRS = tuple(product(range(NVERT), repeat=2))
CORE_PAIRS = tuple(product(range(4), repeat=2))


def vertices(mask):
    return (x for x in range(NVERT) if mask & (1 << x))


@cache
def component(x, support):
    """Vertex mask and edge mask of the support component rooted at x."""
    sites, links = 1 << x, 0
    while True:
        old = sites
        for i, ends in enumerate(INCIDENCE):
            if support & (1 << i) and sites & ends:
                sites |= ends
                links |= 1 << i
        if old == sites:
            return sites, links


def current_catalogue():
    # Choose exp(beta)=5/4.  Summing beta^n/n! over each edge category
    # gives 1 (zero), cosh(beta)-1=1/40 (positive even), sinh(beta)=9/40
    # (odd).  Scale every current weight by 40**NEDGE.
    catalog = defaultdict(Counter)
    for states in product(range(3), repeat=NEDGE):
        boundary, support = 0, 0
        for i, state in enumerate(states):
            if state:
                support |= 1 << i
            if state == 2:
                boundary ^= INCIDENCE[i]
        weight = prod((40, 1, 9)[state] for state in states)
        catalog[boundary][support] += weight
    return catalog


def spin_data():
    """Independent spin enumeration; all aligned/unaligned factors scaled."""
    z, second, fourth = 0, 0, 0
    pair_sum = Counter()
    for spins in product((-1, 1), repeat=NVERT):
        weight = prod(25 if spins[x] == spins[y] else 16 for x, y in EDGES)
        mag = sum(f * s for f, s in zip(WINDOW, spins))
        z += weight
        second += weight * mag**2
        fourth += weight * mag**4
        for x, y in PAIRS:
            pair_sum[x, y] += weight * spins[x] * spins[y]
    G = {pair: F(value, z) for pair, value in pair_sum.items()}
    Fwin = [sum(WINDOW[y] * G[x, y] for y in range(NVERT)) for x in range(NVERT)]
    V = F(second, z)
    assert V == sum(f * g for f, g in zip(WINDOW, Fwin))
    d = 3 - F(fourth, z) / V**2
    return G, Fwin, V, d


def root_catalogue(current):
    """Aggregate one source+vacuum experiment by (bare sites, full sites, full links)."""
    roots = Counter()
    bare_reports = Counter()
    vacuum = current[0]
    for a, b in PAIRS:
        source = current[(1 << a) ^ (1 << b)]
        for src, w_src in source.items():
            bare_reports[a, src] += WINDOW[a] * WINDOW[b] * w_src
            bare, _ = component(a, src)
            for vac, w_vac in vacuum.items():
                full, links = component(a, src | vac)
                w = WINDOW[a] * WINDOW[b] * w_src * w_vac
                roots[bare, full, links] += w
    return roots, bare_reports


def switched_catalogue(x, current):
    """Rooted support law of two independent x-to-window source currents."""
    leg = Counter()
    for b in range(NVERT):
        for sup, weight in current[(1 << x) ^ (1 << b)].items():
            leg[sup] += WINDOW[b] * weight
    switched = Counter()
    for sup_a, wa in leg.items():
        for sup_b, wb in leg.items():
            switched[component(x, sup_a | sup_b)] += wa * wb
    return switched


def common_components(common, links):
    """Common-edge components intersecting the core; keep isolated sites."""
    sizes = []
    while common:
        x = next(vertices(common))
        sites, _ = component(x, links)
        assert sites & common == sites
        if sites & CORE:
            sizes.append((sites & CORE).bit_count())
        common ^= sites
    return sizes


def distance(x, y):
    return max(abs(a - b) for a, b in zip(POINTS[x], POINTS[y]))


def check():
    current = current_catalogue()
    G, Fwin, V, d = spin_data()
    Z0 = sum(current[0].values())
    for x, y in PAIRS:
        assert F(sum(current[(1 << x) ^ (1 << y)].values()), Z0) == G[x, y]

    roots, bare_reports = root_catalogue(current)
    norm = sum(roots.values())
    assert norm == Z0**2 * V
    bare_norm = sum(bare_reports.values())
    assert bare_norm == Z0 * V
    # The four-source switching event uses the sum of the FULL two
    # source currents, including detached positive components.  Direct
    # contact between the two bare source components can be smaller.
    four_connected = sum(
        w1 * w2
        for (a, src1), w1 in bare_reports.items()
        for (c, src2), w2 in bare_reports.items()
        if component(a, src1 | src2)[0] & (1 << c)
    )
    assert F(four_connected, bare_norm**2) == d / 2
    print(f"Five-vertex plaquette/tail; {len(roots)} aggregated root reports.")
    print(f"exp(beta)=5/4; window={WINDOW}; V={V}; d={float(d):.9f}")

    # Single and double visits in one suite.
    Pxy = {}
    for x, y in CORE_PAIRS:
        mask = (1 << x) | (1 << y)
        Pxy[x, y] = F(
            sum(
                weight for (_, full, _), weight in roots.items() if full & mask == mask
            ),
            norm,
        )
        lower = Fwin[x] * Fwin[y] * G[x, y] / V
        assert lower <= Pxy[x, y] <= 2 * lower
        if x == y:
            assert Pxy[x, x] == Fwin[x] ** 2 / V

    # Fix x and check exact switched rooted support equality as an
    # unnormalised integer-weight identity.  Then also compare actual
    # common-edge component histograms of two such switched pairs.
    for x in range(4):
        marked = Counter()
        for (_, full, links), weight in roots.items():
            if full & (1 << x):
                marked[full, links] += weight
        switched = switched_catalogue(x, current)
        assert marked == switched

        def common_histogram(report, marked_site):
            hist = Counter()
            for (sites_a, links_a), wa in report.items():
                for (sites_b, links_b), wb in report.items():
                    sites, links = component(marked_site, links_a & links_b)
                    assert sites & sites_a & sites_b == sites
                    hist[sites, links] += wa * wb
            return hist

        assert common_histogram(marked, x) == common_histogram(switched, x)
    print("All marked one-visit switched support/component laws agree exactly.")

    # Two independent suites.  N counts common sites only in the core,
    # D allows bare first root vs full second root contact anywhere.
    # Use the nonconstant distance weight w=1_{distance<=1}* (1+distance).
    # For the Cauchy--Schwarz step involving a square root, bound it above
    # by an exact rational constructed using isqrt.
    pn = Counter()
    ordinary_D = marked_D = sum_n = sum_n2 = sum_Z = sum_weighted = 0
    ordinary_bare = 0
    marked_D_by_site = Counter()
    marked_small_M = Counter()
    sqrt_scale = 10**12
    sqrt_upper_sum = 0
    for (bare1, full1, links1), w1 in roots.items():
        for (bare2, full2, links2), w2 in roots.items():
            weight = w1 * w2
            common = full1 & full2
            core = common & CORE
            N = core.bit_count()
            D = bool(bare1 & full2)
            sizes = common_components(common, links1 & links2)
            M, Z = len(sizes), sum(k * k for k in sizes)
            assert sum(sizes) == N and N * N <= M * Z
            weighted = sum(
                1 + distance(x, y)
                for x, y in CORE_PAIRS
                if core & (1 << x) and core & (1 << y) and distance(x, y) <= 1
            )
            pn[N] += weight
            sum_n += weight * N
            sum_n2 += weight * N * N
            sum_Z += weight * Z
            sum_weighted += weight * weighted
            if bare1 & bare2:
                ordinary_bare += weight
            if D:
                ordinary_D += weight
                marked_D += weight * N
                for x in vertices(core):
                    marked_D_by_site[x] += weight
                marked_small_M[M] += weight * N
                radical = sqrt_scale**2 * weighted
                root = isqrt(radical)
                sqrt_upper_sum += weight * (root + (root * root != radical))

    norm2 = norm**2
    assert sum(pn.values()) == norm2
    prob_D = F(ordinary_D, norm2)
    m = F(sum_n, norm2)
    EN2 = F(sum_n2, norm2)
    EZ = F(sum_Z, norm2)
    END = F(marked_D, norm2)
    weighted_second = F(sum_weighted, norm2)
    assert m == sum(Fwin[x] ** 4 / V**2 for x in range(4))
    assert EN2 == sum(value**2 for value in Pxy.values())
    assert 2 * F(ordinary_bare, norm2) <= d
    assert END / m >= F(2, 3)
    assert d / 2 <= prob_D <= d - d**2 / 4
    marked_probs = [F(marked_D_by_site[x], norm2) / Pxy[x, x] ** 2 for x in range(4)]
    assert all(value >= F(2, 3) for value in marked_probs)
    assert weighted_second == sum(
        (1 + distance(x, y)) * Pxy[x, y] ** 2
        for x, y in CORE_PAIRS
        if distance(x, y) <= 1
    )
    pair_bound = sum(
        (1 + distance(x, y)) * (2 * Fwin[x] * Fwin[y] * G[x, y] / V) ** 2
        for x, y in CORE_PAIRS
        if distance(x, y) <= 1
    )
    assert weighted_second <= pair_bound

    # Endpoint-contact (P1): the unnormalised numerator of
    # E^dagger sqrt(I_w) is E[1_D sqrt(N^2 I_w)].
    numerator_upper = F(sqrt_upper_sum, sqrt_scale * norm2)
    assert numerator_upper**2 <= prob_D * weighted_second
    assert (numerator_upper / END) ** 2 <= d * pair_bound / (F(2, 3) * m) ** 2

    # Endpoint-current (C1): for each possible cutoff A,
    # E[N 1_{D,M<=A}] <= sqrt(A P(D) E[Z]).
    for A in range(1, 5):
        mass = F(sum(weight for M, weight in marked_small_M.items() if M <= A), norm2)
        assert mass**2 <= A * prob_D * EZ <= A * d * EZ

    print(f"m=EN={float(m):.9f}; E[N^2]={float(EN2):.9f}; E[Z]={float(EZ):.9f}")
    print(f"P(D)={float(prob_D):.9f} <= d; P*(D)={float(END / m):.9f} >= 2/3")
    print(f"Sitewise marked P(D) minimum={float(min(marked_probs)):.9f}")
    print(
        f"P(bare roots directly meet)={float(F(ordinary_bare, norm2)):.9f}; "
        f"P(full source sum connects all four ends)=d/2={float(d / 2):.9f}"
    )
    print(
        f"E[N^2 I_w]={float(weighted_second):.9f}; two-visit upper={float(pair_bound):.9f}"
    )
    print("Two-visit second moment and both de-biasing steps passed.")
    print("No inference about critical three-dimensional exponents or asymptotics.")


if __name__ == "__main__":
    check()

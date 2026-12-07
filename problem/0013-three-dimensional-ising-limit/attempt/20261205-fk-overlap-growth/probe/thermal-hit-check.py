"""Enumerate a five-vertex Ising graph independently of the production sampler."""

import argparse
import math
from collections import defaultdict
from functools import cache
from itertools import product
from pathlib import Path
from runpy import run_path


BETA = 0.221654626
EDGES = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3))
SIZE = 1 << len(EDGES)
WINDOWS = ((0, 1), (2,), (3,), (4,))
LEFT = tuple(product(*WINDOWS[:2]))
RIGHT = tuple(product(*WINDOWS[2:]))
CORE = (1 << 2) | (1 << 3)


def subsets(available):
    subset = available
    while True:
        yield subset
        if subset == 0:
            return
        subset = (subset - 1) & available


def boundary(edges):
    result = 0
    for i, (u, v) in enumerate(EDGES):
        if edges & (1 << i):
            result ^= (1 << u) | (1 << v)
    return result


@cache
def component(opened, seed):
    sites = 1 << seed
    while True:
        enlarged = sites
        for i, (u, v) in enumerate(EDGES):
            endpoints = (1 << u) | (1 << v)
            if opened & (1 << i) and sites & endpoints:
                enlarged |= endpoints
        if enlarged == sites:
            return sites
        sites = enlarged


def connected(opened, a, b):
    return bool(component(opened, a) & (1 << b))


@cache
def current(source):
    # Sum the positive even and odd Taylor coefficients independently on each edge.
    factor = (1, math.cosh(BETA) - 1, math.sinh(BETA))
    mass = defaultdict(float)
    for choices in product(range(3), repeat=len(EDGES)):
        odd = sum(1 << i for i, state in enumerate(choices) if state == 2)
        if boundary(odd) == source:
            support = sum(1 << i for i, state in enumerate(choices) if state)
            mass[support] += math.prod(factor[state] for state in choices)
    return dict(mass)


def fk_reconstruction(source):
    p = -math.expm1(-2 * BETA)
    q = 1 - 1 / math.cosh(BETA)
    mass = defaultdict(float)
    for opened in range(SIZE):
        parity_options = [odd for odd in subsets(opened) if boundary(odd) == source]
        if not parity_options:
            continue
        clusters = len({component(opened, v) for v in range(5)})
        fk = 2**clusters * p**opened.bit_count() * (1 - p)**(len(EDGES) - opened.bit_count())
        for odd in parity_options:
            free = (SIZE - 1) ^ odd
            for extra in subsets(free):
                mass[odd | extra] += (
                    fk / len(parity_options) * q**extra.bit_count()
                    * (1 - q)**(free.bit_count() - extra.bit_count())
                )
    return dict(mass)


def source_mask(pair):
    return (1 << pair[0]) | (1 << pair[1])


def normalize(masses):
    norm = math.fsum(masses.values())
    return {key: value / norm for key, value in masses.items()}


def distribution(pairs):
    return normalize(
        {(pair, opened): mass for pair in pairs for opened, mass in current(source_mask(pair)).items()}
    )


def bridge_profile(opened, pair):
    a, b = pair
    assert connected(opened, a, b)
    sites = 0
    edges = 0
    for i, (u, v) in enumerate(EDGES):
        bit = 1 << i
        if opened & bit and not connected(opened ^ bit, a, b):
            sites |= (1 << u) | (1 << v)
            edges |= bit
    return sites, edges


def augmented(sourced, vacuum):
    mass = defaultdict(float)
    for (pair, opened), left in sourced.items():
        for empty, right in vacuum.items():
            mass[bridge_profile(opened | empty, pair)] += left * right
    return mass


def spin_matrices():
    weight = 0.0
    pairs = defaultdict(float)
    moment = 0.0
    for spin in product((-1, 1), repeat=5):
        boltzmann = math.exp(BETA * sum(spin[u] * spin[v] for u, v in EDGES))
        weight += boltzmann
        means = tuple(sum(spin[i] for i in window) / len(window) for window in WINDOWS)
        for i in range(4):
            for j in range(i + 1, 4):
                pairs[i, j] += boltzmann * means[i] * means[j]
        moment += boltzmann * math.prod(means)
    pairs = {key: value / weight for key, value in pairs.items()}
    negative_cumulant = sum(pairs[0, j] * pairs[tuple(i for i in range(1, 4) if i != j)]
                            for j in range(1, 4)) - moment / weight
    return pairs, negative_cumulant


def exact():
    for source in {0, *(source_mask(pair) for pair in LEFT + RIGHT)}:
        rebuilt = fk_reconstruction(source)
        direct = current(source)
        factor = math.fsum(rebuilt.values()) / math.fsum(direct.values())
        assert rebuilt.keys() == direct.keys()
        assert all(math.isclose(rebuilt[key], factor * direct[key], rel_tol=1e-12)
                   for key in direct)
    vacuum = normalize(current(0))
    left, right = distribution(LEFT), distribution(RIGHT)
    positive = math.fsum(
        x * y
        for ((a, _), g), x in left.items()
        for ((b, _), h), y in right.items()
        if connected(g | h, a, b)
    )
    plain_hit = math.fsum(
        x * y
        for (a, g), x in left.items()
        for (b, h), y in right.items()
        if bridge_profile(g, a)[0] & bridge_profile(h, b)[0]
    )
    joint = [
        ((a & b).bit_count(), (a & b & CORE).bit_count(), (e & f).bit_count(), x * y)
        for (a, e), x in augmented(left, vacuum).items()
        for (b, f), y in augmented(right, vacuum).items()
    ]
    hit = math.fsum(w for a, _, _, w in joint if a)
    n = math.fsum(a * w for a, _, _, w in joint)
    core = math.fsum(w for _, a, _, w in joint if a)
    core_n = math.fsum(a * w for _, a, _, w in joint)
    g, k = spin_matrices()
    assert math.isclose(k, 2 * g[0, 1] * g[2, 3] * positive, rel_tol=1e-12)
    assert 0 < core <= hit <= plain_hit <= positive
    return {
        "G01": g[0, 1],
        "G23": g[2, 3],
        "physical": positive,
        "K": k,
        "P(source_only_hit)": plain_hit,
        "P(M>0)": hit,
        "EM": n,
        "E[M|M>0]": n / hit,
        "P(M>0)/physical": hit / positive,
        "(EM)^2/EM^2": n**2 / math.fsum(a**2 * w for a, _, _, w in joint),
        "P(M_core>0)": core,
        "E M_core": core_n,
        "E[M_core|M_core>0]": core_n / core,
        "P(M_core>0)/physical": core / positive,
        "(E M_core)^2/E M_core^2": core_n**2 / math.fsum(a**2 * w for _, a, _, w in joint),
        "P(common_edge)": math.fsum(w for _, _, e, w in joint if e),
        "E common edges": math.fsum(e * w for _, _, e, w in joint),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tiny_csv", nargs="?")
    args = parser.parse_args()
    expected = exact()
    print("Current support, FK parity reconstruction, and spin/current four-point formulas agree.")
    for key, value in expected.items():
        print(f"{key:26} {value:.8g}")
    if args.tiny_csv:
        helpers = run_path(str(Path(__file__).with_name("thermal-hit-summarize.py")))
        seen, chain, block = helpers["report"](0, helpers["read"]([args.tiny_csv])[0])
        discrepancy = {key: abs(seen[key] - value) / max(chain[key], block[key])
                       for key, value in expected.items()}
        key = max(discrepancy, key=discrepancy.get)
        print(f"Largest empirical discrepancy: {discrepancy[key]:.3f} standard errors ({key}).")
        assert discrepancy[key] < 4.5


if __name__ == "__main__":
    main()

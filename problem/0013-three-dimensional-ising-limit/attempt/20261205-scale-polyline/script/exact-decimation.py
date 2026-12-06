#!/usr/bin/env python3
"""Enumerate or evaluate exact retained-spin weights on the 4³ Ising torus."""

import argparse
from collections import deque
from functools import cache
import gzip
from itertools import combinations, permutations, product
import math
from pathlib import Path
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent
HISTOGRAM = ROOT.parent / "output" / "exact-histogram.tsv.gz"
HISTOGRAM_HEADER = "representative\tn2\tn4\tn6\tcount\n"
JCRIT = 0.221654626
JTRIAL = 0.215
CUBE = tuple(product(range(2), repeat=3))
MASKS = range(1 << len(CUBE))
ALL_PLUS = MASKS[-1]
SPIN_COUNT = tuple(bin(mask).count("1") for mask in MASKS)


def vertex_index(vertex, side):
    x, y, z = vertex
    return (x * side + y) * side + z


def cube_maps():
    for axes in permutations(range(3)):
        for translation in CUBE:
            yield tuple(
                vertex_index(tuple(vertex[axis] ^ shift
                                   for axis, shift in zip(axes, translation)), 2)
                for vertex in CUBE
            )


@cache
def spatial_orbit(mask):
    return frozenset(
        sum(((mask >> i) & 1) << translated for i, translated in enumerate(mapping))
        for mapping in cube_maps()
    )


def spin(mask, i):
    return 2 * ((mask >> i) & 1) - 1


def character(mask, monomial):
    return (-1) ** (SPIN_COUNT[monomial & ~mask] % 2)


def assignment_representatives():
    return tuple(min(spatial_orbit(mask) | spatial_orbit(mask ^ ALL_PLUS)) for mask in MASKS)


def parse_histogram(rows):
    histograms = {}
    for line in rows:
        representative, n2, n4, n6, count = map(int, line.split("\t"))
        histograms.setdefault(representative, []).append((n2, n4, n6, count))
    return histograms


def read_histogram():
    with gzip.open(HISTOGRAM, "rt", encoding="ascii") as source:
        assert next(source) == HISTOGRAM_HEADER
        return parse_histogram(source)


def rebuild_histogram(representatives, workers):
    controls = [mask for mask in (79, 194, 255) if representatives[mask] != mask]
    representatives_set = sorted(set(representatives))
    with tempfile.TemporaryDirectory(prefix=".exact-build-", dir=ROOT) as directory:
        binary = Path(directory) / "exact-histogram"
        subprocess.run([
            "clang++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pthread",
            str(ROOT / "exact-histogram.cpp"), "-o", str(binary),
        ], check=True)
        enumeration = subprocess.run([
            str(binary), str(workers), *map(str, representatives_set + controls),
        ], check=True, capture_output=True, text=True)
    histograms = parse_histogram(enumeration.stdout.splitlines())
    for mask in controls:
        assert histograms.pop(mask) == histograms[representatives[mask]], mask
    check_histogram(histograms, representatives)
    lines = [HISTOGRAM_HEADER]
    for representative, bins in histograms.items():
        lines.extend("\t".join(map(str, (representative, *bucket))) + "\n" for bucket in bins)
    HISTOGRAM.write_bytes(gzip.compress("".join(lines).encode("ascii"), mtime=0))
    return histograms, controls


def fine_edges():
    for vertex in product(range(4), repeat=3):
        for coordinate in range(3):
            neighbor = list(vertex)
            neighbor[coordinate] = (neighbor[coordinate] + 1) % 4
            yield vertex_index(vertex, 4), vertex_index(neighbor, 4)


def min_disagreement(mask):
    """Find the minimum number of unsatisfied fine bonds by exact max flow."""
    source, sink = 64, 65
    residual = [{} for _ in range(66)]
    edges = tuple(fine_edges())
    for first, second in edges:
        residual[first][second] = residual[second][first] = 1
    for i, vertex in enumerate(CUBE):
        fixed = vertex_index(tuple(2 * coordinate for coordinate in vertex), 4)
        first, second = (source, fixed) if spin(mask, i) > 0 else (fixed, sink)
        residual[first][second] = len(edges) + 1
        residual[second][first] = 0

    flow = 0
    while True:
        parent = {source: source}
        queue = deque([source])
        while queue and sink not in parent:
            first = queue.popleft()
            for second, capacity in residual[first].items():
                if capacity > 0 and second not in parent:
                    parent[second] = first
                    queue.append(second)
        if sink not in parent:
            return flow
        second = sink
        path = []
        while second != source:
            first = parent[second]
            path.append((first, second))
            second = first
        amount = min(residual[first][second] for first, second in path)
        for first, second in path:
            residual[first][second] -= amount
            residual[second][first] += amount
        flow += amount


def check_histogram(histograms, representatives):
    assert set(histograms) == set(representatives)
    cube_edges = tuple((i, j) for i, j in combinations(range(8), 2) if SPIN_COUNT[i ^ j] == 1)
    for mask, bins in histograms.items():
        assert all(0 <= min(n2, n4, n6) and n2 + n4 + n6 <= 32 and count > 0
                   for n2, n4, n6, count in bins)
        assert len({(n2, n4, n6) for n2, n4, n6, _ in bins}) == len(bins)
        assert sum(count for _, _, _, count in bins) == 1 << 24
        # Two fine length-two paths connect each retained cube edge.
        second_moment = 192 + 4 * sum(spin(mask, i) * spin(mask, j) for i, j in cube_edges)
        assert sum(count * (4 * n2 + 16 * n4 + 36 * n6)
                   for n2, n4, n6, count in bins) == second_moment * (1 << 24)
        # The largest attainable energy agrees with the independent min cut.
        maximum_energy = max(2 * n2 + 4 * n4 + 6 * n6 for n2, n4, n6, _ in bins)
        assert maximum_energy == 192 - 2 * min_disagreement(mask)
    assert [(n2, n4, n6, count) for n2, n4, n6, count in histograms[0]
            if 2 * n2 + 4 * n4 + 6 * n6 == 192] == [(0, 0, 32, 1)]


def log2cosh(x):
    x = abs(x)
    return x + math.log1p(math.exp(-2 * x))


def log_weights(histograms, representatives, coupling):
    common = 32 * math.log(2.0)
    f2, f4, f6 = (log2cosh(n * coupling) - math.log(2.0) for n in (2, 4, 6))
    by_representative = {}
    for representative, bins in histograms.items():
        terms = [math.log(count) + n2 * f2 + n4 * f4 + n6 * f6
                 for n2, n4, n6, count in bins]
        maximum = max(terms)
        by_representative[representative] = common + maximum + math.log(
            math.fsum(math.exp(term - maximum) for term in terms)
        )
    return tuple(by_representative[representative] for representative in representatives)


def walsh(log_weight):
    constant = math.fsum(log_weight) / len(MASKS)
    return (constant,) + tuple(
        math.fsum((value - constant) * character(mask, monomial)
                  for mask, value in enumerate(log_weight)) / len(MASKS)
        for monomial in MASKS[1:]
    )


def check_weights(log_weight, coefficient):
    for mask in MASKS:
        assert log_weight[mask] == log_weight[mask ^ ALL_PLUS]
        assert all(log_weight[mask] == log_weight[image] for image in spatial_orbit(mask))
        recovered = math.fsum(coefficient[monomial] * character(mask, monomial)
                              for monomial in MASKS)
        assert math.isclose(log_weight[mask], recovered, rel_tol=0, abs_tol=2e-14)
    for monomial in MASKS:
        if SPIN_COUNT[monomial] % 2:
            assert abs(coefficient[monomial]) <= 1e-15
        assert all(abs(coefficient[monomial] - coefficient[image]) <= 1e-15
                   for image in spatial_orbit(monomial))


def table(header, rows):
    return "\n".join("\t".join(map(str, row)) for row in (header, *rows)) + "\n"


def write_tables(histograms, representatives):
    zero = log_weights(histograms, representatives, 0.0)
    assert max(zero) - min(zero) <= 1e-14
    assert all(abs(value - 56 * math.log(2.0)) <= 1e-14 for value in zero)
    critical = log_weights(histograms, representatives, JCRIT)
    trial = log_weights(histograms, representatives, JTRIAL)
    critical_coefficient, trial_coefficient = walsh(critical), walsh(trial)
    check_weights(critical, critical_coefficient)
    check_weights(trial, trial_coefficient)
    tables = (
        ("exact-logweight.tsv", table(
            ("mask", "representative", "log_weight_Jcrit", "log_weight_J215"),
            ((mask, representatives[mask], critical[mask], trial[mask]) for mask in MASKS),
        )),
        ("exact-walsh.tsv", table(
            ("order", "monomial_mask", "vertices", "multiplicity", "coefficient_Jcrit", "coefficient_J215"),
            ((SPIN_COUNT[monomial], monomial,
              ",".join("".join(map(str, vertex)) for i, vertex in enumerate(CUBE)
                       if (monomial >> i) & 1) or "∅",
              len(spatial_orbit(monomial)), critical_coefficient[monomial], trial_coefficient[monomial])
             for monomial in sorted(MASKS, key=lambda mask: (SPIN_COUNT[mask], mask))
             if monomial == min(spatial_orbit(monomial))),
        )),
    )
    for filename, contents in tables:
        (ROOT.parent / "output" / filename).write_text(contents, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="rebuild the integer histogram")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--evaluate", metavar="J", type=float,
                        help="emit the full log-weight table at this J to stdout")
    args = parser.parse_args()
    representatives = assignment_representatives()
    controls = []
    if args.rebuild:
        histograms, controls = rebuild_histogram(representatives, args.workers)
    else:
        histograms = read_histogram()
        check_histogram(histograms, representatives)

    if args.evaluate is not None:
        if not math.isfinite(192 * args.evaluate):
            parser.error("192 times J must be representable as a finite float")
        weights = log_weights(histograms, representatives, args.evaluate)
        print(table(("mask", "representative", "log_weight"),
                    ((mask, representatives[mask], weights[mask]) for mask in MASKS)), end="")
        return

    write_tables(histograms, representatives)
    checks = [
        f"The {len(histograms)} representative masks are {', '.join(map(str, sorted(histograms)))}.",
        f"The histograms have {sum(map(len, histograms.values()))} occupied bins.",
        "Each representative has exactly 16777216 (2^24) completions on the even sublattice.",
        "High-temperature second moments agree exactly with the bond-path counts.",
        "Zero-temperature maximum energies agree exactly with independent minimum cuts of the fine graph.",
        "All 256 zero-coupling weights equal 2^56 within 1e-14 on the log scale.",
        "Spatial symmetry, spin-flip symmetry, and Walsh reconstruction hold for both nonzero couplings.",
    ]
    if controls:
        checks.append(f"Separately enumerated symmetry images {controls} have identical histograms.")
    (ROOT.parent / "output" / "exact-check.txt").write_text("\n".join(checks) + "\n", encoding="utf-8")
    print("\n".join(checks))


if __name__ == "__main__":
    main()

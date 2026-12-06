#!/usr/bin/env python3
"""Check the FK lifting and switching against enumeration on the free 2-cube."""

import itertools
import json
import math
from pathlib import Path


OUTPUT = Path(__file__).resolve().parent.parent / "output"


def graph():
    sites = list(itertools.product(range(2), repeat=3))
    return [(i, j) for i, x in enumerate(sites) for j, y in enumerate(sites)
            if i < j and sum(a != b for a, b in zip(x, y)) == 1]


def submasks(mask):
    submask = mask
    while submask:
        yield submask
        submask = (submask - 1) & mask
    yield 0


def even(mask, edges):
    degree_parity = 0
    for e, (x, y) in enumerate(edges):
        if (mask >> e) & 1:
            degree_parity ^= (1 << x) ^ (1 << y)
    return degree_parity == 0


def components(mask, edges):
    labels = list(range(8))
    for e, (x, y) in enumerate(edges):
        if (mask >> e) & 1:
            left, right = labels[x], labels[y]
            labels = [left if value == right else value for value in labels]
    return labels


def zeta(values, edge_count, inverse=False):
    result = list(values)
    for e in range(edge_count):
        bit = 1 << e
        for m in range(len(result)):
            if m & bit:
                result[m] += (-1 if inverse else 1) * result[m ^ bit]
    return result


def normalize(values):
    total = math.fsum(values)
    return [value / total for value in values]


def exact_support(beta, edges, sizes, parity):
    cosh_minus_one = math.cosh(beta) - 1
    sinh = math.sinh(beta)
    weights = [
        math.fsum(sinh**sizes[p] * cosh_minus_one**(sizes[s] - sizes[p])
                  for p in parity if p & s == p)
        for s in range(len(sizes))
    ]
    cdf = zeta(normalize(weights), len(edges))
    return zeta([p * p for p in cdf], len(edges), inverse=True)


def fk_support(beta, edges, sizes, parity):
    p = -math.expm1(-2 * beta)
    k = len(edges)
    fk_parity = [0.0] * len(sizes)
    for omega in range(len(sizes)):
        clusters = len(set(components(omega, edges)))
        cycle_rank = sizes[omega] - 8 + clusters
        weight = p**sizes[omega] * (1 - p)**(k - sizes[omega]) * 2.0**clusters
        compatible = [eta for eta in submasks(omega) if eta in parity]
        assert len(compatible) == 2**cycle_rank
        for eta in compatible:
            fk_parity[eta] += weight / len(compatible)
    cdf = zeta(normalize(fk_parity), k)
    vacancy = 1 / math.cosh(beta)**2
    return zeta([q * q * vacancy**(k - n) for q, n in zip(cdf, sizes)], k, inverse=True)


def spin_two_point(beta, edges, root):
    numerator = [0.0] * 8
    denominator = 0.0
    for spins in itertools.product((-1, 1), repeat=8):
        weight = math.exp(beta * sum(spins[x] * spins[y] for x, y in edges))
        denominator += weight
        for y in range(8):
            numerator[y] += weight * spins[root] * spins[y]
    return [term / denominator for term in numerator]


def trace_statistics(trace_law, edges, root):
    connected = [0.0] * 8
    mass_law = [0.0] * 9
    for support, weight in enumerate(trace_law):
        labels = components(support, edges)
        cluster = [y for y in range(8) if labels[y] == labels[root]]
        mass_law[len(cluster)] += weight
        for y in cluster:
            connected[y] += weight
    return connected, mass_law


def check_tail(sampled_tail, mass_law):
    checked = {}
    for row in sampled_tail:
        n = row["n"]
        if n > 8:
            continue
        estimate = row["probability"]
        exact = math.fsum(mass_law[n:])
        z = (estimate["mean"] - exact) / estimate["se"] if estimate["se"] else None
        assert (abs(z) < 5 if z is not None else abs(estimate["mean"] - exact) < 1e-12)
        checked[n] = {"exact": exact, "sampled": estimate, "difference_in_se": z}
    return checked


def check_paired_runs():
    result = []
    for base, parity in (("small", "small-parity"), ("free", "free-parity"),
                         ("free-large", "free-parity-large")):
        plain_path = OUTPUT / f"vacuum-tail-{base}-result.json"
        parity_path = OUTPUT / f"vacuum-tail-{parity}-result.json"
        if not (plain_path.exists() and parity_path.exists()):
            continue
        plain_runs = {row["side"]: row for row in json.loads(plain_path.read_text())["size"]}
        for run in json.loads(parity_path.read_text())["size"]:
            if run["side"] not in plain_runs:
                continue
            plain = plain_runs[run["side"]]
            assert plain["chains"] == run["chains"]
            assert plain["draws"] == run["draws"]
            for one, two in zip(plain["chain"], run["chain"]):
                assert (one["id"], one["seed"]) == (two["id"], two["seed"])
                for original, paired in zip(one["half"], two["half"]):
                    assert all(paired[key] == value for key, value in original.items())
            result.append({"side": run["side"], "draws": run["draws"], "chains": run["chains"]})
    return result


def main():
    sampling = json.loads((OUTPUT / "vacuum-tail-small-parity-result.json").read_text())
    beta = sampling["beta"]
    edges = graph()
    sizes = [bin(mask).count("1") for mask in range(1 << len(edges))]
    parity = {mask for mask in range(len(sizes)) if even(mask, edges)}
    direct = exact_support(beta, edges, sizes, parity)
    lifted = fk_support(beta, edges, sizes, parity)
    difference = max(abs(a - b) for a, b in zip(direct, lifted))
    assert difference < 1e-12

    root = 7
    two_point = spin_two_point(beta, edges, root)
    connected, mass_law = trace_statistics(direct, edges, root)
    switching_difference = max(abs(p - g * g) for p, g in zip(connected, two_point))
    assert switching_difference < 1e-12
    audit = sampling["size"][0]
    sampled = check_tail(audit["tail"], mass_law)
    single_odd = normalize([math.tanh(beta)**n if m in parity else 0 for m, n in enumerate(sizes)])
    odd_cdf = zeta(single_odd, len(edges))
    union_odd = zeta([p * p for p in odd_cdf], len(edges), inverse=True)
    parity_sampled = {}
    for key, law in (("odd_single_tail", single_odd), ("odd_union_tail", union_odd)):
        _, exact = trace_statistics(law, edges, root)
        parity_sampled[key] = check_tail(audit["parity"][key]["tail"], exact)
    report = {
        "beta": beta, "vertices": 8, "edges": len(edges), "support_configurations": len(sizes),
        "lift_max_pointwise_difference": difference, "switching_max_pointwise_difference": switching_difference,
        "origin_mean_mass_exact": math.fsum(connected), "origin_mass_distribution_exact": mass_law,
        "site_connectivity_exact": connected, "spin_two_point_squared": [g * g for g in two_point],
        "draws": audit["draws"], "chains": audit["chains"], "tail_check": sampled,
        "parity_tail_check": parity_sampled,
        "switching_sampling_audit": audit["switching_audit"],
        "paired_runs_with_identical_full_support_half_chain_counts": check_paired_runs(),
    }
    (OUTPUT / "vacuum-tail-validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"4096 support masses agree within {difference:.2g}, switching agrees within "
          f"{switching_difference:.2g}, and the full and parity sampled tails pass")


if __name__ == "__main__":
    main()

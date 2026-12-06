"""Compare one full native leaf contact's FK charge to port and GHS caps."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from itertools import combinations
import json
from math import isfinite, sqrt, tanh
from pathlib import Path
from statistics import fmean, pstdev
import subprocess

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-port-native"
POLICY = OUTPUT / "raw" / "seam-cycle-probe"
BLOCKS = 8
SWEEPS = 1024
KEPT = 128
CHAINS = 4
BETA = 0.221654626
PAIRING = ((0, 5), (1, 4), (2, 3))
PAIRS = ("01", "02", "03", "12", "13", "23")
FINGERPRINT = ("initial_atoms", *(f"initial_g{p}" for p in PAIRS))


def read_csv(path):
    with path.open() as stream:
        data = [{key: float(value) for key, value in row.items()} for row in csv.DictReader(stream)]
    if len(data) != KEPT or not all(isfinite(v) for row in data for v in row.values()):
        raise ValueError(f"invalid report records in {path}")
    return data


def collect(executable, index):
    seed = int.from_bytes(
        sha256(f"seam-forest/reveal/v1/16/{index}".encode()).digest()[:8], "big"
    )
    path = RAW / f"16-{index}.csv"
    if executable:
        temporary = path.with_suffix(".partial")
        subprocess.run(
            [executable, str(seed), "1024", str(KEPT), "3", str(BLOCKS), str(SWEEPS), temporary],
            check=True,
        )
        temporary.replace(path)
    archive = POLICY / f"nested-16-{index}-{KEPT}.csv"
    reference = read_csv(archive)
    rows = read_csv(path)
    for row, original in zip(rows, reference):
        if any(row[key] != original[key] for key in FINGERPRINT):
            raise ValueError(f"replayed leaf does not match archived report in {path}")
    return rows, reference, dict(seed=seed, file=str(path.relative_to(OUTPUT)),
                                 sha256=sha256(path.read_bytes()).hexdigest())


def products(values):
    return sum(values[i] * values[j] for i, j in PAIRING)


def numerator_charge(row, blocks):
    """Unbiased sum of covariance products from four distinct independent blocks."""
    cov = {}
    for a, b in combinations(blocks, 2):
        cov[a, b] = [
            (row[f"q{a}_h{p}"] + row[f"q{b}_h{p}"] - row[f"q{a}_r"] * row[f"q{b}_g{p}"]
             - row[f"q{b}_r"] * row[f"q{a}_g{p}"]) / 2
            for p in PAIRS
        ]
    estimates = []
    for a, b, c, d in combinations(blocks, 4):
        for left, right in ((cov[a, b], cov[c, d]), (cov[a, c], cov[b, d]), (cov[a, d], cov[b, c])):
            estimates.append(sum((left[i] * right[j] + left[j] * right[i]) / 2 for i, j in PAIRING))
    return fmean(estimates)


def quantities(row, blocks, unit):
    def pooled(key):
        return fmean(row[f"q{b}_{key}"] for b in blocks)

    r = pooled("r")
    j = tanh(BETA * row["multiplicity"])
    p = j * (1 + r) / (1 + j * r)
    if r >= 1:
        raise ValueError("contact ports matched in every observation; port ratios are undefined")
    left = [pooled(f"x{i}") for i in range(4)]
    right = [pooled(f"y{i}") for i in range(4)]
    raw_left = [a - r * b for a, b in zip(left, right)]
    raw_right = [b - r * a for a, b in zip(left, right)]
    # Physical port legs are nonnegative. Keep the unclipped estimate as a check.
    clipped_left = [max(0., x) for x in raw_left]
    clipped_right = [max(0., x) for x in raw_right]
    ghscap = [(left[i] * right[k] + right[i] * left[k]) / (1 + r) for i, k in combinations(range(4), 2)]

    def root_cap(a, b):
        pair = [(a[i] * b[k] + b[i] * a[k]) / (1 - r*r) for i, k in combinations(range(4), 2)]
        return products(pair)

    c = numerator_charge(row, blocks) / (1 + r)**2
    weight = p * (1 - p) / unit
    return dict(
        multiplicity=row["multiplicity"], deleted_port_correlation=r, fk_open_rate=p,
        native_charge=weight*c, ghs_cap_charge=weight*products(ghscap),
        root_cap_charge=weight*root_cap(clipped_left, clipped_right),
        root_unclipped_cap_charge=weight*root_cap(raw_left, raw_right),
        reports_with_clipped_leg=float(min(raw_left + raw_right) < 0),
        reports_with_negative_charge_estimate=float(c < 0),
    )


def summarize(chains, blocks, unit):
    data = [[quantities(report, blocks, unit) for report in chain] for chain in chains]
    means = [{k: fmean(row[k] for row in chain) for k in chain[0]} for chain in data]
    center = {k: fmean(m[k] for m in means) for k in means[0]}
    errors = {k: sqrt(len(chains)-1) * pstdev(
        fmean(m[k] for j, m in enumerate(means) if i != j) for i in range(len(chains))
    ) for k in center}
    return dict(mean=center, chain_se=errors, chain_means=means)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect", action="store_true")
    args = parser.parse_args()
    executable = None
    if args.collect:
        RAW.mkdir(parents=True, exist_ok=True)
        executable = RAW / "sample"
        subprocess.run(["c++", "-std=c++20", "-O3", HERE / "seam-port-native.cpp", "-o", executable],
                       check=True)
        subprocess.run([executable, "--verify"], check=True)
    with ThreadPoolExecutor(CHAINS) as executor:
        records = list(executor.map(lambda i: collect(executable, i), range(CHAINS)))
    chains = [chain for chain, _, _ in records]
    original_variance = fmean(row["native_v"] for _, reference, _ in records for row in reference)
    unit = original_variance**2
    original_leaf_path = OUTPUT / "seam-leaf-charge-128-b4-s1024.json"
    original_leaf = json.loads(original_leaf_path.read_text())
    horizons = Counter(int(row[f"q{b}_horizon"]) for chain in chains for row in chain for b in range(BLOCKS))
    result = dict(
        side=16, beta=BETA, boundary="free", reports_per_chain=KEPT, native_chains=CHAINS,
        equilibrium_blocks=BLOCKS, observations_per_block=SWEEPS, unit=unit,
        choice="Highest initial mass-product times tanh(J), exactly one contact per original nested leaf.",
        graph="All original interactions of the conditional leaf quotient except the selected contact.",
        estimator="Cluster sign integration for the deleted-graph moments. Cross-products of "
                  "covariance numerators use four distinct exact-start blocks. Denominator, FK rate "
                  "and port caps are finite-sample plug-in estimates.",
        coalescence_horizon_histogram=dict(sorted(horizons.items())),
        original_total_leaf_charge=original_leaf["central"]["charge"],
        original_total_leaf_charge_chain_se=original_leaf["chain_se"]["charge"],
        panel=summarize(chains, list(range(BLOCKS)), unit),
        split_replicas=[summarize(chains, list(blocks), unit)
                        for blocks in (range(BLOCKS//2), range(BLOCKS//2, BLOCKS))],
        sources=[record for _, _, record in records],
    )
    path = OUTPUT / "seam-port-native.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(path)


if __name__ == "__main__":
    main()

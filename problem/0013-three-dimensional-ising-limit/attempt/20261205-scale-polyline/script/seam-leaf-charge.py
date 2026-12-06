"""Estimate the initial leaf-report charge with independent conditional FK blocks."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from math import isfinite, sqrt
from pathlib import Path
from statistics import fmean, pstdev
import subprocess

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-leaf-charge"
ARCHIVE = OUTPUT / "raw" / "seam-cycle-probe"
PAIRING = (("01", "23"), ("02", "13"), ("03", "12"))
PAIRS = tuple(sorted(pair for matching in PAIRING for pair in matching))
FINGERPRINT = ("initial_atoms", *(f"initial_g{pair}" for pair in PAIRS))
ENDPOINT = ("initial_k", "child_expected_gain", "parent_gain")
BURN = 1024
STRIDE = 3
CHAINS = 4
SIDE = 16
ARCHIVED_REPORTS = 128
EXTENSION_CHAINS = range(4, 20)
EXTENSION_BLOCKS = 4
EXTENSION_SWEEPS = 512
ORIGINAL_SWEEPS = 1024


def read_csv(path):
    with path.open() as stream:
        rows = [{key: float(value) for key, value in row.items()} for row in csv.DictReader(stream)]
    if not all(isfinite(value) for row in rows for value in row.values()):
        raise ValueError(f"nonfinite data in {path}")
    return rows


def read_chain(index, kept, blocks, sweeps, executable, policy_executable=None):
    seed = int.from_bytes(
        sha256(f"seam-forest/reveal/v1/{SIDE}/{index}".encode()).digest()[:8], "big"
    )
    archive_dir = ARCHIVE if index < CHAINS else RAW
    archive = archive_dir / f"nested-{SIDE}-{index}-{ARCHIVED_REPORTS}.csv"
    base = [str(SIDE), str(seed), str(BURN), str(kept), str(STRIDE)]
    if policy_executable is not None:
        temporary = archive.with_suffix(".partial")
        subprocess.run([policy_executable, *base, temporary, "--nested"], check=True)
        temporary.replace(archive)
    path = RAW / f"{SIDE}-{index}-{kept}-b{blocks}-s{sweeps}.csv"
    if executable is not None:
        temporary = path.with_suffix(".partial")
        subprocess.run(
            [executable, *base, str(blocks), str(sweeps), temporary],
            check=True,
        )
        temporary.replace(path)
    replay = read_csv(path)
    original = read_csv(archive)
    if len(replay) != kept or len(original) != ARCHIVED_REPORTS:
        raise ValueError(f"incorrect report count in {path} or {archive}")
    for row, reference in zip(replay, original):
        if any(row[key] != reference[key] for key in FINGERPRINT):
            raise ValueError(f"initial report mismatch between {path} and {archive}")
        row.update({key: reference[key] for key in (*ENDPOINT, "native_v")})
    return replay, dict(file=str(path.relative_to(OUTPUT)), sha256=sha256(path.read_bytes()).hexdigest(),
                        policy_file=str(archive.relative_to(OUTPUT)),
                        policy_sha256=sha256(archive.read_bytes()).hexdigest(), seed=seed,
                        equilibrium_observations_per_block=sweeps)


def replica_measure(row, blocks):
    """Return block means and unbiased products of conditional means."""
    directly = {p: [row[f"q{b}_g{p}"] for b in blocks] for p in PAIRS}
    mean = {p: fmean(values) for p, values in directly.items()}
    count = len(blocks)
    cross = {
        (x, y): (count * mean[x] * mean[y] - fmean(a * b for a, b in zip(directly[x], directly[y])))
        / (count - 1)
        for x, y in PAIRING
    }
    return mean, cross


def mean(chains, value):
    return fmean(fmean(map(value, chain)) for chain in chains)


def panels(chains, blocks, fixed_variance=None):
    measures = [[replica_measure(row, blocks) for row in chain] for chain in chains]
    chain_means = [{p: fmean(m[p] for m, _ in chain) for p in PAIRS} for chain in measures]
    policy_variance = mean(chains, lambda row: row["native_v"])
    norm = policy_variance if fixed_variance is None else fixed_variance
    unit = norm ** 2
    average_variance = mean(chains, lambda row: fmean(row[f"q{b}_v"] for b in blocks))
    end = mean(chains, lambda row: sum(row[key] for key in ENDPOINT)) / unit
    result = dict(policy_sample_variance=policy_variance, normalization_variance=norm,
                  replay_original_variance=average_variance, endpoint=end)
    for x, y in PAIRING:
        same_report = mean(measures, lambda v: v[1][x, y])
        different_chain = fmean(
            a[x] * b[y] for i, a in enumerate(chain_means) for j, b in enumerate(chain_means) if i != j
        )
        result[f"charge_{x}_{y}"] = (same_report - different_chain) / unit
    result["charge"] = sum(result[f"charge_{x}_{y}"] for x, y in PAIRING)
    result["endpoint_minus_charge"] = end - result["charge"]
    for p in PAIRS:
        result[f"native_g{p}"] = fmean(m[p] for m in chain_means)
    return result


def conditional_mc_se(chains, blocks, fixed_variance=None):
    """Delete each independent block within each report, keeping the old unit fixed."""
    norm = mean(chains, lambda row: row["native_v"]) if fixed_variance is None else fixed_variance
    unit = norm ** 2
    block_means = [[replica_measure(row, blocks)[0] for row in chain] for chain in chains]
    means = [{p: fmean(row[p] for row in chain) for p in PAIRS} for chain in block_means]
    variance = 0.
    for c, chain in enumerate(chains):
        baseline = {p: fmean(m[p] for i, m in enumerate(means) if i != c) for p in PAIRS}
        for row in chain:
            contrasts = []
            for b in blocks:
                retained = [k for k in blocks if k != b]
                first, cross = replica_measure(row, retained)
                contrasts.append(sum(cross[x, y] - first[x] * baseline[y] - first[y] * baseline[x]
                                     for x, y in PAIRING))
            # Across native chains the product baseline is linear in this report.
            variance += (len(blocks) - 1) * (pstdev(contrasts) / (len(chains) * len(chain))) ** 2
    return sqrt(variance) / unit


def summarize(records, blocks, fixed_variance=None):
    chains = [data for data, _ in records]
    block_ids = list(range(blocks))
    count = len(chains)
    kept = len(chains[0])
    center = panels(chains, block_ids, fixed_variance)
    leave_chain_out = [
        panels(chains[:i] + chains[i+1:], block_ids, fixed_variance) for i in range(count)
    ]
    horizon = Counter(int(row[f"q{b}_horizon"]) for chain in chains for row in chain for b in block_ids)
    result = dict(
        beta=0.221654626, side=SIDE, boundary="free", leaf_side=SIDE//4, burn=BURN, stride=STRIDE,
        reports_per_chain=kept, chains=count, independent_blocks_per_report=blocks,
        coalescence_horizon_histogram=dict(sorted(horizon.items())),
        unit="square of the original mean of individual window variances",
        fixed_normalization_variance=fixed_variance,
        sampler="Monotone single-bundle heat-bath CFTP with retained deterministic scan random maps, "
                "then equilibrium FK Swendsen-Wang. Every sample coalesced with the full edge state. "
                "Bernoulli thresholds and seeds use floating-point and pseudorandom arithmetic.",
        estimator="Sum of cross-block, same-report paired products minus cross-chain paired products. "
                  "Independent mean product terms avoid within-chain autocovariance bias in the baseline.",
        central=center,
        chain_se={key: sqrt(count-1)*pstdev(p[key] for p in leave_chain_out) for key in center},
        leave_chain_out=leave_chain_out,
        halves=[panels([chain[:kept//2] for chain in chains], block_ids, fixed_variance),
                panels([chain[kept//2:] for chain in chains], block_ids, fixed_variance)],
        records=[record for _, record in records],
    )
    if blocks > 2:
        result["conditional_mc_jackknife_se_fixed_unit"] = conditional_mc_se(
            chains, block_ids, fixed_variance
        )
    if blocks >= 4:
        mid = blocks//2
        result["split_replicas"] = [
            panels(chains, block_ids[:mid], fixed_variance),
            panels(chains, block_ids[mid:], fixed_variance)
        ]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect", action="store_true")
    parser.add_argument("--extension", action="store_true", help="run the fixed sixteen-chain confirmation")
    parser.add_argument("--kept", type=int, default=ARCHIVED_REPORTS)
    parser.add_argument("--blocks", type=int, default=4)
    parser.add_argument("--sweeps", type=int, default=ORIGINAL_SWEEPS)
    args = parser.parse_args()
    if not 2 <= args.kept <= ARCHIVED_REPORTS or args.blocks < 2 or args.sweeps < 1:
        parser.error("need 2 to 128 archived reports, at least 2 blocks, and at least 1 sweep")
    if args.extension and (args.kept, args.blocks, args.sweeps) != (
        ARCHIVED_REPORTS, EXTENSION_BLOCKS, ORIGINAL_SWEEPS
    ):
        parser.error("the extension uses the fixed original and confirmation designs")
    executable = None
    policy = None
    if args.collect:
        RAW.mkdir(parents=True, exist_ok=True)
        executable = RAW / "sample"
        subprocess.run(["c++", "-std=c++20", "-O3", HERE / "seam-leaf-charge.cpp", "-o", executable],
                       check=True)
        subprocess.run([executable, "--verify"], check=True)
        if args.extension:
            policy = RAW / "nested-policy"
            subprocess.run(
                ["c++", "-std=c++20", "-O3", HERE / "seam-cycle-probe.cpp", "-o", policy], check=True
            )
    if args.extension:
        with ThreadPoolExecutor(8) as executor:
            original = list(executor.map(
                lambda index: read_chain(index, ARCHIVED_REPORTS, EXTENSION_BLOCKS, ORIGINAL_SWEEPS, None),
                range(CHAINS),
            ))
            confirmation = list(executor.map(
                lambda index: read_chain(
                    index, ARCHIVED_REPORTS, EXTENSION_BLOCKS, EXTENSION_SWEEPS, executable, policy
                ),
                EXTENSION_CHAINS,
            ))
        fixed_variance = mean([data for data, _ in original], lambda row: row["native_v"])
        result = dict(
            design="Fixed confirmation on native-chain indices 4 through 19. "
                   "Each report contributes once to the pooled cross-products.",
            original=summarize(original, EXTENSION_BLOCKS, fixed_variance),
            extension=summarize(confirmation, EXTENSION_BLOCKS, fixed_variance),
            pooled=summarize(original + confirmation, EXTENSION_BLOCKS, fixed_variance),
        )
        path = OUTPUT / "seam-leaf-charge-extension.json"
    else:
        with ThreadPoolExecutor(CHAINS) as executor:
            records = list(executor.map(
                lambda index: read_chain(index, args.kept, args.blocks, args.sweeps, executable),
                range(CHAINS),
            ))
        result = summarize(records, args.blocks)
        path = OUTPUT / f"seam-leaf-charge-{args.kept}-b{args.blocks}-s{args.sweeps}.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(path)


if __name__ == "__main__":
    main()

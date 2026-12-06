"""Match partial leaf conditioning and width seven to the archived native reports."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import sqrt
from pathlib import Path
from statistics import fmean, pstdev
import subprocess
from time import monotonic

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("leaf_charge", HERE / "seam-leaf-charge.py")
leaf = module_from_spec(spec)
spec.loader.exec_module(leaf)
RAW = leaf.OUTPUT / "raw" / "seam-partial-leaf"
REPORTS = (3, 35, 67, 99)
CHAINS = tuple(range(20))
BLOCKS = tuple(range(4))
MODES = ("charge", "endpoint")


def collect(index, run):
    sweeps = leaf.ORIGINAL_SWEEPS if index < leaf.CHAINS else leaf.EXTENSION_SWEEPS
    full, metadata = leaf.read_chain(index, leaf.ARCHIVED_REPORTS, len(BLOCKS), sweeps, None)
    panel = [full[i] for i in REPORTS]
    for mode in MODES:
        path = RAW / f"{mode}-{index}.csv"
        if run:
            temporary = path.with_suffix(".partial")
            subprocess.run(
                [RAW / mode, str(metadata["seed"]), str(leaf.BURN), str(leaf.STRIDE), temporary],
                check=True,
                timeout=100,
            )
            temporary.replace(path)
        new = leaf.read_csv(path)
        if tuple(row["report_index"] for row in new) != REPORTS:
            raise ValueError(f"incorrect report indices on chain {index}")
        for archived, current in zip(panel, new):
            keys = (*leaf.FINGERPRINT, "contacts")
            keys += tuple(key for key in ("partial_atoms", "partial_contacts") if key in archived)
            if any(archived[key] != current[key] for key in keys):
                raise ValueError(f"report replay mismatch on chain {index}, report {current['report_index']}")
            archived.update(current)
        metadata[f"{mode}_csv_sha256"] = sha256(path.read_bytes()).hexdigest()
    return panel, full, metadata


def replica_measure(row, prefix):
    values = {pair: [row[f"{prefix}{b}_g{pair}"] for b in BLOCKS] for pair in leaf.PAIRS}
    return products(values)


def products(values):
    means = {pair: fmean(estimates) for pair, estimates in values.items()}
    count = len(BLOCKS)
    cross = {
        (first, second): (
            count * means[first] * means[second]
            - fmean(a * b for a, b in zip(values[first], values[second]))
        ) / (count - 1)
        for first, second in leaf.PAIRING
    }
    return means, cross


def charge(chains, prefix):
    measured = [[replica_measure(row, prefix) for row in chain] for chain in chains]
    means = [
        {pair: fmean(mean[pair] for mean, _ in chain) for pair in leaf.PAIRS}
        for chain in measured
    ]
    result = 0.
    for first, second in leaf.PAIRING:
        conditional = leaf.mean(measured, lambda row: row[1][first, second])
        independent = fmean(
            left[first] * right[second]
            for i, left in enumerate(means) for j, right in enumerate(means) if i != j
        )
        result += conditional - independent
    return result


def saved_charge(row):
    contrasts = {
        pair: [row[f"q{b}_g{pair}"] - row[f"p{b}_g{pair}"] for b in BLOCKS]
        for pair in leaf.PAIRS
    }
    return sum(products(contrasts)[1].values())


def statistics(chains, variance):
    unit = variance**2
    full_end = leaf.mean(chains, lambda row: row["full_width"]) / unit
    partial_end = leaf.mean(chains, lambda row: row["partial_width"]) / unit
    full_charge = charge(chains, "q") / unit
    partial_direct = charge(chains, "p") / unit
    savings = leaf.mean(chains, saved_charge) / unit
    partial_charge = full_charge - savings
    full_net = full_end - full_charge
    partial_net = partial_end - partial_charge
    return dict(
        full_endpoint=full_end,
        partial_endpoint=partial_end,
        endpoint_loss=full_end - partial_end,
        full_charge=full_charge,
        partial_charge=partial_charge,
        paired_charge_savings=savings,
        partial_charge_direct=partial_direct,
        full_net=full_net,
        partial_net=partial_net,
        paired_net_gain=partial_net - full_net,
        full_omitted_bonds=leaf.mean(chains, lambda row: row["full_omitted"]),
        partial_omitted_bonds=leaf.mean(chains, lambda row: row["partial_omitted"]),
        full_contacts=leaf.mean(chains, lambda row: row["contacts"]),
        partial_contacts=leaf.mean(chains, lambda row: row["partial_contacts"]),
        full_atoms=leaf.mean(chains, lambda row: row["initial_atoms"]),
        partial_atoms=leaf.mean(chains, lambda row: row["partial_atoms"]),
        full_sample_variance=leaf.mean(chains, lambda row: fmean(row[f"q{b}_v"] for b in BLOCKS)),
        partial_sample_variance=leaf.mean(chains, lambda row: fmean(row[f"p{b}_v"] for b in BLOCKS)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect", action="store_true", help="recompute the fixed matched panel")
    args = parser.parse_args()
    start = monotonic()
    if args.collect:
        RAW.mkdir(parents=True, exist_ok=True)
        for mode in MODES:
            flag = ["-DPARTIAL_LEAF_ENDPOINT"] if mode == "endpoint" else []
            subprocess.run(
                ["clang++", "-std=c++20", "-O3", "-Wno-return-type", *flag,
                 HERE / "seam-partial-leaf.cpp", "-o", RAW / mode],
                check=True,
            )
            subprocess.run([RAW / mode, "--verify"], check=True)
    with ThreadPoolExecutor(6) as pool:
        collected = list(pool.map(lambda i: collect(i, args.collect), CHAINS))
    chains = [panel for panel, _, _ in collected]
    variance = leaf.mean([full for _, full, _ in collected[:leaf.CHAINS]], lambda row: row["native_v"])
    center = statistics(chains, variance)
    omit = [statistics(chains[:i] + chains[i+1:], variance) for i in CHAINS]
    error = {key: sqrt(len(chains) - 1)*pstdev(item[key] for item in omit) for key in center}
    horizons = Counter(int(row[f"p{b}_horizon"]) for chain in chains for row in chain for b in BLOCKS)
    result = dict(
        side=16,
        leaf_side=4,
        observed_leaves=32,
        chain_indices=CHAINS,
        zero_based_report_indices=REPORTS,
        fixed_normalization_variance=variance,
        unit="Square of the original four-chain mean native individual window variance.",
        partial_rule="Reveal only leaf internal bonds of leaves disjoint from all four original window "
                     "supports. All 4608 hidden internal bonds and all 2304 seam bonds remain live in the "
                     "partial conditional graph. All original source weights are attached.",
        sampler="Reuse four independent archived full-conditional CFTP/SW blocks. Draw four independent "
                "partial-conditional heat-bath CFTP starts on the native residual graph, then average "
                "128 stationary cluster estimators per block. Use independent streams for the new blocks.",
        endpoint="Apply the same immediate width-seven ordering and retained-bond rule to each quotient "
                 "and evaluate every mixed moment by exact elimination up to floating-point arithmetic.",
        estimator="Compute the full charge from independent blocks within reports and independent "
                  "chains for products of overall means. For any complementary pair of pairs, the "
                  "mean product of the full-minus-partial conditional means is exactly the "
                  "full-minus-partial covariance, by the tower property. Use independent blocks "
                  "for each product. Subtract paired savings from full charge to estimate partial "
                  "charge. A direct partial charge repeats the full estimator on the partial blocks.",
        central=center,
        chain_se=error,
        approximate_95_percent_interval={
            key: [center[key] - 2.093*error[key], center[key] + 2.093*error[key]] for key in center
        },
        partial_coalescence_horizon_histogram=dict(sorted(horizons.items())),
        leave_one_chain_out=omit,
        records=[metadata for _, _, metadata in collected],
        wall_seconds=monotonic()-start,
    )
    path = RAW / "result.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for key, value in center.items():
        print(f"{key} {value:.10g} {error[key]:.10g}")
    print(f"wall_seconds {result['wall_seconds']:.3f}")


if __name__ == "__main__":
    main()

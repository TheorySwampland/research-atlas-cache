"""Compare same-width seam selection with immediate width seven on a frozen subset."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import sqrt
from pathlib import Path
from statistics import pstdev
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("leaf_charge", HERE / "seam-leaf-charge.py")
leaf = module_from_spec(spec)
spec.loader.exec_module(leaf)
SELECTION = range(3, leaf.ARCHIVED_REPORTS, 8)
POLICY_GAIN = ("child_width_expected_gain", "parent_width_gain")


def collect(index, executable, temporary):
    sweeps = leaf.ORIGINAL_SWEEPS if index < leaf.CHAINS else leaf.EXTENSION_SWEEPS
    native, metadata = leaf.read_chain(index, leaf.ARCHIVED_REPORTS, leaf.EXTENSION_BLOCKS, sweeps, None)
    path = temporary / f"{index}.csv"
    command = [executable, str(metadata["seed"]), str(leaf.BURN), str(leaf.STRIDE), path]
    subprocess.run(command, check=True)
    policy = leaf.read_csv(path)
    if [row["report_index"] for row in policy] != list(SELECTION):
        raise ValueError(f"incorrect frozen report subset on chain {index}")
    matched = [native[i] for i in SELECTION]
    for reference, current in zip(matched, policy):
        if any(reference[key] != current[key] for key in leaf.FINGERPRINT):
            raise ValueError(f"initial quotient fingerprint differs on chain {index}, report {current['report_index']}")
        reference.update(current)
    metadata["width_policy_sha256"] = sha256(path.read_bytes()).hexdigest()
    return matched, native, metadata


def estimate(chains, variance):
    base = leaf.panels(chains, list(range(leaf.EXTENSION_BLOCKS)), variance)
    unit = variance**2
    immediate = leaf.mean(chains, lambda row: row["initial_width"]) / unit
    expected_gain = leaf.mean(chains, lambda row: sum(row[key] for key in POLICY_GAIN)) / unit
    realized_gain = leaf.mean(chains, lambda row: row["child_width_realized_gain"] + row["parent_width_gain"]) / unit
    endpoint = immediate + expected_gain
    charge = base["charge"]
    return dict(
        immediate_width=immediate,
        child_expected_gain=leaf.mean(chains, lambda row: row["child_width_expected_gain"]) / unit,
        parent_expected_gain=leaf.mean(chains, lambda row: row["parent_width_gain"]) / unit,
        compensated_gain=expected_gain, realized_gain=realized_gain,
        compensated_width_endpoint=endpoint,
        native_charge=charge, immediate_minus_charge=immediate-charge, width_policy_minus_charge=endpoint-charge,
        mean_child_trials=leaf.mean(chains, lambda row: row["child_trials"]),
        mean_child_contracts=leaf.mean(chains, lambda row: row["child_contracts"]),
        parent_selected_share=leaf.mean(chains, lambda row: row["parent_selected"]),
        mean_width_evaluations=leaf.mean(chains, lambda row: row["evaluations"]),
    )


def summarize(chains, variance):
    count = len(chains)
    center = estimate(chains, variance)
    omit = [estimate(chains[:i] + chains[i+1:], variance) for i in range(count)]
    return dict(chains=count, reports_per_chain=len(SELECTION), central=center,
                chain_se={key: sqrt(count - 1)*pstdev(item[key] for item in omit) for key in center})


def main():
    start = monotonic()
    chain_indices = [*range(leaf.CHAINS), *leaf.EXTENSION_CHAINS]
    with TemporaryDirectory(prefix="seam-port-endpoint-policy-") as directory, ThreadPoolExecutor(8) as pool:
        temporary = Path(directory)
        executable = temporary / "sample"
        subprocess.run(["clang++", "-std=c++20", "-O3", HERE / "seam-port-endpoint-policy.cpp", "-o", executable], check=True)
        subprocess.run([executable, "--verify"], check=True)
        collected = list(pool.map(lambda i: collect(i, executable, temporary), chain_indices))
    chains = [matched for matched, _, _ in collected]
    variance = leaf.mean([full for _, full, _ in collected[:leaf.CHAINS]], lambda row: row["native_v"])
    result = dict(
        side=16, zero_based_report_indices=list(SELECTION), fixed_normalization_variance=variance,
        unit="Square of the mean native individual window variance on all 128 archived reports from each of the original four chains.",
        policy="Use the same width-seven terminal functional in the initial, deletion, and contraction scores on the actual graph at each visited stage. Keep the original candidate ranking and shortlist (two within each child, four across the parent), tanh² contraction coins, and skip unless the gain exceeds 1e−16 in unnormalized units. Integrate the final parent coin exactly. Process children in their original order and propagate the actual contracted graph and original marks.",
        estimator="The endpoint equals the initial score plus the sum of conditional expected gains at the visited reports. An independently realized child branch advances the path. The realized net gain is also recorded with only the parent coin integrated. Match both endpoints to the same four CFTP-initialized blocks for the original leaf report and re-estimate the charge on this fixed subset.",
        original=summarize(chains[:leaf.CHAINS], variance),
        extension=summarize(chains[leaf.CHAINS:], variance),
        pooled=summarize(chains, variance),
        records=[record for _, _, record in collected],
        wall_seconds=monotonic()-start,
    )
    path = leaf.OUTPUT / "seam-port-endpoint-policy.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for key, value in result["pooled"]["central"].items():
        print(key, value, result["pooled"]["chain_se"][key])
    print("wall_seconds", result["wall_seconds"])


if __name__ == "__main__":
    main()

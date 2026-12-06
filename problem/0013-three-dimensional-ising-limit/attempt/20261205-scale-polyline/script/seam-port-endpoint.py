"""Match a bounded-width endpoint to the archived two-level policy and CFTP charge."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from statistics import fmean, pstdev
from math import sqrt
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("leaf_charge", HERE / "seam-leaf-charge.py")
leaf = module_from_spec(spec)
spec.loader.exec_module(leaf)
REPLAY = (*leaf.FINGERPRINT, *leaf.ENDPOINT, "child_realized_gain", "arrived_atoms")


def collect(index, executable, temporary):
    report_count = leaf.ARCHIVED_REPORTS
    sweeps = leaf.ORIGINAL_SWEEPS if index < leaf.CHAINS else leaf.EXTENSION_SWEEPS
    native, metadata = leaf.read_chain(index, report_count, leaf.EXTENSION_BLOCKS, sweeps, None)
    reference = leaf.read_csv(leaf.OUTPUT / metadata["policy_file"])
    record = temporary / f"{index}.csv"
    command = [executable, str(metadata["seed"]), str(leaf.BURN), str(report_count), str(leaf.STRIDE), record]
    subprocess.run(command, check=True)
    replay = leaf.read_csv(record)
    if len(replay) != report_count:
        raise ValueError(f"incorrect terminal replay length for chain {index}")
    for draw, (row, old, wide) in enumerate(zip(native, reference, replay)):
        for key in REPLAY:
            if old[key] != wide[key]:
                raise ValueError(f"terminal replay differs on chain {index}, report {draw}, field {key}")
        row.update(wide)
    metadata["endpoint_replay_sha256"] = sha256(record.read_bytes()).hexdigest()
    return native, metadata


def statistics(chains, normalization):
    result = leaf.panels(chains, list(range(leaf.EXTENSION_BLOCKS)), normalization)
    unit = normalization ** 2
    result.update(
        initial_H2=leaf.mean(chains, lambda row: row["initial_k"]) / unit,
        immediate_width=leaf.mean(chains, lambda row: row["initial_wide"]) / unit,
        immediate_extra_bundles=leaf.mean(chains, lambda row: row["initial_extra"]),
        immediate_retention=leaf.mean(chains, lambda row: row["initial_retained"] / row["contacts"]),
        terminal_gain=leaf.mean(chains, lambda row: row["terminal_gain"]) / unit,
        terminal_extra_bundles=leaf.mean(chains, lambda row: row["terminal_extra"]),
        terminal_retention=leaf.mean(chains, lambda row: row["terminal_retained"] / row["terminal_contacts"]),
        initial_omitted_physical_bonds=leaf.mean(chains, lambda row: row["initial_physical_omitted"]),
        terminal_omitted_physical_bonds=leaf.mean(chains, lambda row: row["terminal_physical_omitted"]),
        terminal_geometric_omission_upper=leaf.mean(chains, lambda row: row["terminal_geometric_upper"]),
    )
    result["immediate_gain"] = result["immediate_width"] - result["initial_H2"]
    result["terminal_width"] = result["endpoint"] + result["terminal_gain"]
    result["terminal_width_minus_immediate_width"] = result["terminal_width"] - result["immediate_width"]
    result["terminal_width_minus_charge"] = result["terminal_width"] - result["charge"]
    result["immediate_width_minus_charge"] = result["immediate_width"] - result["charge"]
    return result


def summarize(collected, normalization):
    chains = [chain for chain, _ in collected]
    count = len(chains)
    center = statistics(chains, normalization)
    omitted = [statistics(chains[:i] + chains[i+1:], normalization) for i in range(count)]
    rows = [row for chain in chains for row in chain]
    return dict(
        chains=count, central=center,
        chain_se={key: sqrt(count - 1)*pstdev(item[key] for item in omitted) for key in center},
        max_initial_omitted_physical_bonds=max(row["initial_physical_omitted"] for row in rows),
        max_terminal_omitted_physical_bonds=max(row["terminal_most_omitted"] for row in rows),
        halves=[statistics([chain[:leaf.ARCHIVED_REPORTS//2] for chain in chains], normalization),
                statistics([chain[leaf.ARCHIVED_REPORTS//2:] for chain in chains], normalization)],
        records=[metadata for _, metadata in collected],
    )


def main():
    original_count = leaf.CHAINS
    chain_indices = [*range(original_count), *leaf.EXTENSION_CHAINS]
    with TemporaryDirectory(prefix="seam-port-endpoint-") as directory, ThreadPoolExecutor(8) as pool:
        temporary = Path(directory)
        executable = temporary / "sample"
        subprocess.run(["clang++", "-std=c++20", "-O3", HERE / "seam-port-endpoint.cpp", "-o", executable], check=True)
        subprocess.run([executable, "--verify"], check=True)
        collected = list(pool.map(lambda i: collect(i, executable, temporary), chain_indices))
    normalization = leaf.mean([chain for chain, _ in collected[:original_count]], lambda row: row["native_v"])
    result = dict(
        side=16, reports_per_chain=leaf.ARCHIVED_REPORTS, maximum_induced_width=7,
        terminal="Order peels leaves of the nonhub part of H2, preferring the smallest current filled degree of the native graph. Ties use mass then vertex ID, and the original H2 hubs go last. Keep all H2 bonds and greedily accept additional physical bundles in native rank order while the fixed order's induced width is at most 7. Exact four-source jet elimination retains the four original smooth windows.",
        policy="The original nested H2 policy starts at the leaf FK report, replays child coins and integrates both parent branches. Its initial report fingerprints, child realized and expected gains, reached atom count and parent gain match the archived rows exactly. Add the paired width-minus-H2 parent-terminal difference to the existing tower-law H2 estimator. The immediate alternative uses the bounded-width endpoint without running the child/parent policy.",
        charge="Reuse the four archived independent CFTP-initialized conditional blocks on each leaf report. Native cross-products and the fixed native variance-squared normalizer follow seam-leaf-charge-extension.json. The fixed width-7 rule is identical on all chains.",
        omissions="Check the initial quotient represents all 2304 nearest-neighbor physical bonds on the nine seam planes. In each subsequent branch the omitted physical bond count is the sum of original multiplicities of rejected terminal bundles. It cannot exceed 2304 minus the retained physical bond count. Multiply by beta to bound the magnitude of the omitted interaction at any spin configuration. The summary maximum is taken over both terminal parent branches.",
        original=summarize(collected[:original_count], normalization),
        extension=summarize(collected[original_count:], normalization),
        pooled=summarize(collected, normalization),
    )
    path = leaf.OUTPUT / "seam-port-endpoint.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for subgroup in ("original", "extension", "pooled"):
        panel = result[subgroup]
        print(subgroup)
        for key in ("endpoint", "immediate_width", "terminal_gain", "terminal_width", "charge",
                    "immediate_width_minus_charge", "terminal_width_minus_charge", "terminal_retention",
                    "initial_omitted_physical_bonds", "terminal_omitted_physical_bonds"):
            print(key, panel["central"][key], panel["chain_se"][key])


if __name__ == "__main__":
    main()

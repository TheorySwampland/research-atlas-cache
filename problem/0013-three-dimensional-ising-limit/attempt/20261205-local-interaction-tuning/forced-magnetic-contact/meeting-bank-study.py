# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Estimate current contacts from independent weighted-reservoir FK banks."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.stats import t


HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "critical-quartic-family"
FK_INCLUDE = HERE.parents[5] / "Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work"
DESIGN = {4: 384, 16: 1536}
REPLICATES, BLOCKS, SWEEPS, SHIFTS = 6, 64, 24, 16
HEADER = ["block1", "block2", "w1", "w2", "b0", "b1", "V1", "V2", "bridges"]


def source_digest(path):
    # meeting.cpp included ../20261205-critical-quartic-family/ before the reorganization; hash it as it was.
    data = path.read_bytes()
    if path.name == "meeting.cpp":
        data = data.replace(b'#include "../critical-quartic-family/', b'#include "../20261205-critical-quartic-family/', 1)
    return hashlib.sha256(data).hexdigest()


def build(args):
    sources = [
        HERE / "meeting-bank.cpp", HERE / "meeting.cpp", PREVIOUS / "running-seam.cpp",
        PREVIOUS / "four-window-mc.cpp", args.fk_include / "fk.hpp",
    ]
    fingerprint = {path.name: source_digest(path) for path in sources}
    manifest = args.raw / "build.json"
    if manifest.exists():
        if json.loads(manifest.read_text()) != fingerprint:
            raise ValueError(f"Sources differ from saved build in {args.raw}; use a fresh directory")
    else:
        manifest.write_text(json.dumps(fingerprint, indent=2) + "\n")
    binary = args.raw / "meeting-bank"
    if not binary.exists():
        subprocess.run(
            [args.compiler, "-std=c++17", "-O3", "-DNDEBUG", "-I", str(args.fk_include),
             str(HERE / "meeting-bank.cpp"), "-o", str(binary)],
            check=True,
        )
    return binary


def job_list(args, binary, side, beta, strengths):
    jobs = []
    for chain in range(REPLICATES):
        seed = 961501000 + 10000 * side + 10 * chain
        file = args.raw / f"seam-R{side}-r{chain}.csv"
        command = [
            str(binary), str(6 * side), str(side), str(beta), ",".join(map(str, strengths)),
            str(DESIGN[side]), str(BLOCKS), str(SWEEPS), str(SHIFTS),
            *(str(seed + j) for j in range(6)),
        ]
        jobs.append((file, command))
    return jobs


def weight_ess(weights):
    square_sum = np.square(weights).sum()
    return float(weights.sum() ** 2 / square_sum) if square_sum > 0 else 0.0


def read_chain(path):
    with path.open() as stream:
        if stream.readline().rstrip().split(",") != HEADER:
            raise ValueError(f"Unexpected header in {path}")
        rows = np.loadtxt(stream, delimiter=",", ndmin=2)
    if rows.shape != (BLOCKS * SHIFTS, len(HEADER)) or not np.isfinite(rows).all():
        raise ValueError(f"Invalid or incomplete CSV in {path}")
    i, j, w1, w2, b0, b1, v1, v2, bridges = rows.T
    indices = np.arange(BLOCKS)
    shift = np.arange(SHIFTS) * BLOCKS // SHIFTS
    if not np.array_equal(i, np.tile(indices, SHIFTS)):
        raise ValueError(f"First-bank pairing schedule differs in {path}")
    if not np.array_equal(j, ((indices[None, :] + shift[:, None]) % BLOCKS).ravel()):
        raise ValueError(f"Second-bank pairing schedule differs in {path}")
    i, j = i.astype(int), j.astype(int)
    for values, index in ((w1, i), (w2, j), (v1, i), (v2, j)):
        if not np.array_equal(values, values[:BLOCKS][index]):
            raise ValueError(f"Repeated block has inconsistent summaries in {path}")
    w = w1 * w2
    valid = (
        (w1 >= 0) & (w1 <= 1 + 1e-12) & (w2 >= 0) & (w2 <= 1 + 1e-12)
        & (v1 > 0) & (v1 <= 1 + 1e-12) & (v2 > 0) & (v2 <= 1 + 1e-12)
        & ((b0 == 0) | (b0 == 1)) & (b0 <= b1) & (b1 <= 1)
        & (bridges >= 0) & (bridges == np.floor(bridges))
        & ((w > 0) | ((b1 == 0) & (bridges == 0)))
        & ((b0 == 0) | (bridges == 0)) & ((b1 == b0) | (bridges > 0))
    )
    if not valid.all():
        raise ValueError(f"Invalid bank weight or bridge event in {path}")
    contribution = np.column_stack([w1, w2, w, w * b0, w * (b1 - b0), w * b1, (v1 + v2)/2])
    quality = {
        "positive_blocks_bank1": int(np.count_nonzero(w1[:BLOCKS])),
        "positive_blocks_bank2": int(np.count_nonzero(w2[:BLOCKS])),
        "nominal_block_weight_ess_bank1": weight_ess(w1[:BLOCKS]),
        "nominal_block_weight_ess_bank2": weight_ess(w2[:BLOCKS]),
        "positive_block_pairs": int(np.count_nonzero(w)),
        "odd_contact_block_pairs": int(np.count_nonzero(contribution[:, 3])),
        "bridge_increment_block_pairs": int(np.count_nonzero(contribution[:, 4])),
    }
    return contribution.mean(axis=0), quality


def run_chain(job):
    file, command = job
    metadata = file.with_suffix(".job.json")
    if metadata.exists():
        if json.loads(metadata.read_text()) != command:
            raise ValueError(f"Saved command differs at {metadata}")
    elif file.exists():
        raise ValueError(f"Missing command for {file}")
    else:
        metadata.write_text(json.dumps(command, indent=2) + "\n")
    if not file.exists():
        temporary = file.with_suffix(".partial")
        with temporary.open("w") as stream, file.with_suffix(".log").open("w") as log:
            subprocess.run(command, check=True, stdout=stream, stderr=log)
        temporary.replace(file)
    return read_chain(file)


def observables(chains, reference):
    c1, c2, w, q0, q_bridge, q1, v_seam = chains.mean(axis=0)
    v_original = reference.mean()
    return {
        "C1": c1, "C2": c2, "V_seam": v_seam, "V_original": v_original, "pair_weight": w,
        "p0": q0/w, "p_bridge": q_bridge/w, "p1": q1/w,
        "B0": 2*q0/v_original**2, "B_bridge": 2*q_bridge/v_original**2, "B1": 2*q1/v_original**2,
    }


def intervals(chains, reference):
    result = {}
    estimates = observables(chains, reference)
    paired = [observables(np.delete(chains, i, axis=0), reference) for i in range(len(chains))]
    archive = [observables(chains, np.delete(reference, i)) for i in range(len(reference))]
    degrees = np.array([len(paired) - 1, len(archive) - 1])
    for name, value in estimates.items():
        parts = degrees * [np.var([row[name] for row in group]) for group in (paired, archive)]
        variance = parts.sum()
        df = variance**2 / np.sum(parts**2 / degrees) if variance > 0 else np.inf
        se = float(np.sqrt(variance))
        width = float(t.ppf(0.975, df) * se)
        result[name] = {"estimate": float(value), "se": se, "ci95": [float(value)-width, float(value)+width]}
    return result


def write_summary(args, report):
    (args.raw / "summary.json").write_text(json.dumps(report, allow_nan=False, indent=2) + "\n")
    if args.output is None:
        return
    rows = []
    for case in report["radii"]:
        diagnostics = case["diagnostics"]
        row = {
            "R": case["R"], "L": 6 * case["R"], "model": "seam", "J": ";".join(map(str, case["strengths"])),
            "paired_bank_replicates": REPLICATES, "hard_variance_chains": len(case["reference_V"]),
            "burn_per_color": DESIGN[case["R"]], "blocks_per_bank": BLOCKS, "sweeps_per_block": SWEEPS,
            "shift_count": SHIFTS, "block_pairs_per_replicate": BLOCKS * SHIFTS,
        }
        for name in diagnostics[0]:
            row[f"mean_{name}"] = np.mean([item[name] for item in diagnostics])
        for name, estimate in case["statistics"].items():
            row[name] = estimate["estimate"]
            row[f"{name}_lo"], row[f"{name}_hi"] = estimate["ci95"]
        rows.append(row)
    with args.output.open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path, help="scratch directory for trajectories and their provenance")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--sizes", nargs="+", choices=DESIGN, type=int, default=(4, 16))
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=6)
    parser.add_argument("--fk-include", type=Path, default=FK_INCLUDE)
    parser.add_argument("--compiler", default="clang++")
    args = parser.parse_args()
    args.raw = args.raw.absolute()
    args.raw.mkdir(parents=True, exist_ok=True)
    binary = build(args)
    settings_path = PREVIOUS / "running-setting.json"
    reference_path = PREVIOUS / "running-estimate.json"
    settings = json.loads(settings_path.read_text())
    archive = json.loads(reference_path.read_text())
    report = {
        "settings": str(settings_path), "original_variance": str(reference_path),
        "weights": "Each pair uses the product of the independent blocks' source-weight means.",
        "uncertainty": "Pointwise 95% Student-t intervals with delete-one paired-bank and independent archived hard-chain variance terms.",
        "dependence": "Block pairings reuse the same two banks. Only distinct paired-bank replicates are treated as independent.",
        "radii": [],
    }
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for side in sorted(set(args.sizes)):
            settings_row = next(row for row in settings["scales"] if row["R"] == side)
            reference_row = next(row for row in archive["rows"] if row["R"] == side)
            strengths = settings_row["seam"]["bond_strengths"]
            reference = np.array([chain["mean"][0] for chain in reference_row["chain_VCW"]["reference"]])
            if len(reference) != settings_row["reference"]["chains"]:
                raise ValueError(f"Unexpected count of archived R={side} hard chains")
            jobs = job_list(args, binary, side, settings["beta"], strengths)
            chain_mean, quality = zip(*pool.map(run_chain, jobs))
            estimates = intervals(np.stack(chain_mean), reference)
            report["radii"].append({
                "R": side, "strengths": strengths, "reference_V": reference.tolist(),
                "reference_hard_ids": [item["file"] for item in reference_row["chain_VCW"]["reference"]],
                "chain_means": [row.tolist() for row in chain_mean], "diagnostics": list(quality),
                "statistics": estimates, "jobs": [{"raw": str(file), "command": cmd} for file, cmd in jobs],
            })
            write_summary(args, report)
            print(f"R={side} p0={estimates['p0']} p_bridge={estimates['p_bridge']} B0={estimates['B0']}", flush=True)


if __name__ == "__main__":
    main()

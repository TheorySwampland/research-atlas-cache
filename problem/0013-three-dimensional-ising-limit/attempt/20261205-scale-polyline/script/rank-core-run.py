# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Small L16 periodic trial with the complete original law in each width-four core."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-core"
OUTPUT = HERE.parent / "output" / "rank-core-result.json"
PILOT = runpy.run_path(str(HERE / "rank-quantile-large-run.py"))
FORMAT = "rank-core/1"
FIELDS = ("zero_w", "saturated_w", "median_w", "raw_d8", "raw_d16", "final_d16", "threshold8", "threshold16",
          "root_overlap_switch", "saturated_ever_off", "root_median_active", "median_first", "width_four_calls",
          "width_four_sweeps", "width_four_queries", "width_four_max_past", "interface_calls", "interface_max_past", "sparse_calls")
INDEX = {field: i for i, field in enumerate(FIELDS)}


def build():
    source = HERE / "rank-core.cpp"
    former = HERE / "rank-quantile-large.cpp"
    glue = HERE / "rank-glue.cpp"
    digest = sha256(source.read_bytes() + former.read_bytes() + glue.read_bytes()).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(exist_ok=True)
    binary = folder / "rank-core"
    if not binary.exists():
        predecessor = former.read_text()
        if predecessor.count("\nint main(") != 1:
            raise ValueError("could not isolate the previous sparse-rank implementation from its CLI")
        include = folder / "rank-core-quantile.inc"
        include.write_text(predecessor.rsplit("\nint main(", 1)[0] + "\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", str(HERE),
                        "-I", str(folder), str(source), "-o", str(pending)], check=True)
        pending.replace(binary)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def replica(binary, digest, mode, i, kept, burn):
    inputs = [f'{PILOT["FORMAT"]}:L16:torus:{i}:{role}' for role in range(4)]
    inputs += [f"{FORMAT}:L16:torus:{mode}:{i}:{role}" for role in ("calibrate", "produce")]
    seeds = [int.from_bytes(sha256(value.encode()).digest()[:8], "big") for value in inputs]
    name = f"{mode}-replica-{i:02d}-{kept}-{burn}-{digest}"
    path = RAW / f"{name}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as cache:
            row = cache["sample"]
            meta = json.loads(cache["metadata"].item())
    else:
        buffer = RAW / f"{name}.pending.bin"
        start = perf_counter()
        subprocess.run([str(a) for a in (binary, mode, *seeds, burn, kept, buffer)], check=True)
        seconds = perf_counter()-start
        row = np.fromfile(buffer, dtype="=f8").reshape(kept, len(FIELDS))
        meta = {"seeds": seeds, "burn": burn, "kept": kept, "mode": mode, "digest": digest, "wall_seconds": seconds}
        pending = RAW / f"{name}.pending.npz"
        np.savez_compressed(pending, sample=row, metadata=json.dumps(meta))
        pending.replace(path)
        buffer.replace(RAW / f"{name}.bin")
    if row.shape != (kept, len(FIELDS)) or not np.isfinite(row).all() or np.any(row < 0):
        raise ArithmeticError(f"invalid core data in {path}")
    if np.any(row[:, INDEX["threshold16"]] < 1) or np.any(row[:, INDEX["width_four_calls"]] < 64):
        raise ArithmeticError("calibration or full core draw missing")
    zero = row[:, INDEX["zero_w"]]
    if np.any((row[:, INDEX["saturated_ever_off"]] == 0) & (row[:, INDEX["saturated_w"]] != zero)):
        raise ArithmeticError("positive D did not accept the shared proposal")
    if np.any((row[:, INDEX["median_first"]] == 1) & (row[:, INDEX["median_w"]] != zero)):
        raise ArithmeticError("the first accepted median proposal differs from the zero arm")
    old = None
    old_file = PILOT["RAW"] / f"replica-{i:02d}.npz"
    if old_file.is_file():
        with np.load(old_file, allow_pickle=False) as saved:
            original_meta = json.loads(saved["metadata"].item())
            if original_meta["seeds"][:4] == seeds[:4] and original_meta["burn"] == burn and original_meta["kept"] >= kept:
                columns = [PILOT["INDEX"][field] for field in ("base_x", "saturated_x", "median_x")]
                old = saved["sample"][:kept, columns]
    return row, old, path, meta["wall_seconds"]


def estimates(rows, old, audit):
    means = np.stack([np.r_[row.mean(axis=0), (row[:, :3] > 0).mean(axis=0),
                            np.mean(row[:, INDEX["zero_w"]]*row[:, INDEX["root_median_active"]])] for row in rows])
    if old is not None:
        means = np.c_[means, np.stack([row.mean(axis=0) for row in old])]

    def statistic(data, reference):
        v = reference[7]
        c = reference[:6].mean()
        k_native = (3*c*c-reference[6])/v**2
        scale = 4/v**2

        def score(field):
            return data[INDEX[field]]

        weight = score("zero_w")
        marked_bit = data[len(FIELDS)+3]/weight if weight else np.nan
        result = {
            "native_V": v, "independent_native_K_over_V_squared": k_native,
            "zero_root_over_V_squared": score("zero_w")*scale,
            "saturated_root_over_V_squared": score("saturated_w")*scale,
            "median_root_over_V_squared": score("median_w")*scale,
            "paired_median_minus_zero_over_V_squared": (score("median_w")-score("zero_w"))*scale,
            "paired_median_minus_saturated_over_V_squared": (score("median_w")-score("saturated_w"))*scale,
            "unweighted_zero_root_positive_fraction": data[len(FIELDS)],
            "median_root_positive_fraction": data[len(FIELDS)+2],
            "witness_weighted_median_bit": marked_bit,
            "witness_weighted_minus_unweighted_median_bit": marked_bit-score("root_median_active"),
        }
        for field in ("raw_d8", "raw_d16", "final_d16", "threshold8", "threshold16", "root_overlap_switch",
                      "saturated_ever_off", "root_median_active", "median_first", "width_four_calls", "width_four_sweeps",
                      "width_four_queries", "interface_calls", "sparse_calls"):
            result[field] = score(field)
        if old is not None:
            for i, arm in enumerate(("zero", "saturated", "median")):
                previous = data[len(FIELDS)+4+i]
                result[f"matched_previous_{arm}_over_V_squared"] = previous*scale
                result[f"paired_full_core_minus_previous_{arm}_over_V_squared"] = (score(f"{arm}_w")-previous)*scale
        return result

    target = statistic(means.mean(axis=0), audit.mean(axis=0))
    variance = np.zeros(len(target))
    for group, other, swap in ((means, audit, False), (audit, means, True)):
        deleted = []
        for i in range(len(group)):
            value = np.delete(group, i, axis=0).mean(axis=0)
            fixed = other.mean(axis=0)
            deleted.append(list((statistic(fixed, value) if swap else statistic(value, fixed)).values()))
        deleted = np.array(deleted)
        variance += (len(group)-1)*np.mean((deleted-deleted.mean(axis=0))**2, axis=0)
    return {key: {"value": float(x) if np.isfinite(x) else None, "replica_se": float(s) if np.isfinite(s) else None}
            for (key, x), s in zip(target.items(), np.sqrt(variance))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("both", "root"), default="both")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--replicas", type=int, default=8)
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--burn", type=int, default=768)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    options = parser.parse_args()
    if options.replicas < 2 or options.kept < 1 or options.burn < 0:
        parser.error("require two replicas, positive keep, and nonnegative burn")
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    jobs = [None]*options.replicas
    with ThreadPoolExecutor(max_workers=options.workers) as worker:
        pending = {worker.submit(replica, binary, digest, options.mode, i, options.kept, options.burn): i
                   for i in range(options.replicas)}
        for job in as_completed(pending):
            i = pending[job]
            jobs[i] = job.result()
            print(f"L16 full-core replica {i:02d} ready", flush=True)
    rows, old, paths, seconds = zip(*jobs)
    matched = all(x is not None for x in old)
    audit = PILOT["BASE"]["independent_audit"]("torus", 16)
    data = np.concatenate(rows)
    report = {
        "format": FORMAT, "L": 16, "boundary": "torus", "beta": "0.221654626",
        "mode": options.mode, "replicas": options.replicas, "kept": options.kept, "burn": options.burn,
        "scope": "Each width-four child uses its complete original conditional FK law, sampled on all original internal width-four edges independently at fixed native amplitudes. The width-eight and width-sixteen crossing groups keep all physical eligible seam edges and local corner constraints. All four original windows are evaluated after the shared-site relation merge.",
        "calibration": "Three independent no-source proposals freeze max(1, median D) at each modified parent, at width sixteen and also at width eight in mode both. Production draws use fresh proposals and acceptance probability (1+1[D>=m])/2. Each root arm has the same frozen descendants; the shared production queue pairs the zero, near-saturated scalar, and median root evaluations.",
        "cftp": "The complete width-four free FK subgraph uses monotone heat-bath CFTP with actual rank increments. Every accepted core draw coalesced; any failed coalescence aborts the run. The original native amplitudes come from four independently seeded SW chains.",
        "one_sidedness": "For each independently frozen threshold, the discarded rank compensation exponent D-1[D>=m] is increasing under added edges. This gives one-sidedness in conditional expectation for the original nonnegative increasing four-window witness.",
        "comparison_to_previous": "The amplitude path prefix can be shared with rank-quantile-large. Its width-four children were themselves constructed from separately sampled smaller boxes with median caps. Cross-run differences compare different conditional laws with independent bond streams. Within-run root arms use identical descendants.",
        "same_amplitude_prefix_available": bool(matched), "source_digest": digest,
        "normalization": "Four times the original four-window witness in units of native variance squared. The whole-replica jackknife treats the independent native audit as a separate stratum.",
        "independent_native_audit_replicas": len(audit),
        "largest_width_four_cftp_horizon": int(data[:, INDEX["width_four_max_past"]].max()),
        "largest_interface_cftp_horizon": int(data[:, INDEX["interface_max_past"]].max()),
        "total_width_four_cftp_draws": int(data[:, INDEX["width_four_calls"]].sum()),
        "total_width_four_two_extrema_sweeps": int(data[:, INDEX["width_four_sweeps"]].sum()),
        "total_width_four_rank_queries": int(data[:, INDEX["width_four_queries"]].sum()),
        "total_interface_draws": int(data[:, INDEX["interface_calls"]].sum()),
        "observed_replica_wall_seconds": list(seconds), "raw": [str(p.relative_to(HERE.parent / "output")) for p in paths],
        "estimates": estimates(rows, old if matched else None, audit),
    }
    PILOT["BASE"]["save"](options.output, report)
    print(json.dumps(report["estimates"], indent=2), flush=True)


if __name__ == "__main__":
    main()

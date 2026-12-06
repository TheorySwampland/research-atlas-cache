#!/usr/bin/env python3
# /// script
# dependencies = ["numpy"]
# ///
"""Run or summarize the fixed signed rank experiment on the true L=4 torus."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import time

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "signed-rank-trial"
STEMS = ("signed-rank-trial.cpp", "signed-rank-trial.py", "rank-quantile.cpp", "rank-glue.cpp")
STREAM = ("spin1", "spin2", "spin3", "spin4", "calibration", "source", "fallback",
          "choice", "production-first", "production-plus", "production-minus")
COLUMNS = ("B", "source_attempts", "source_success", "J", "J0", "chosen_plus", "threshold",
           "first_trigger", "first_XI", "zero_X", "selected_X", "plus_X", "minus_X", "paired_gain_X",
           "direction_avg_gain_X", "fallback_control_gain_X", "first_rejected", "graph_changed",
           "witness_changed", "selected_proposals", "first_redundancy", "cftp_max_horizon", "interface_draws")
CHAINS, BURN, KEPT, WORKERS = 12, 512, 17_000, 2


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def make_plan():
    seeds = []
    for chain in range(CHAINS):
        seeds.append({name: int.from_bytes(hashlib.sha256(
            f"signed-rank-trial/formal-20261205/chain={chain}/{name}".encode()
        ).digest()[:8], "little") for name in STREAM})
    assert len(set(seed for chain in seeds for seed in chain.values())) == CHAINS*len(STREAM)
    return {"side": 4, "boundary": "torus", "beta": 0.221654626, "source_cap": 16,
            "threshold_proposals_per_root": 5, "chains": CHAINS, "burn": BURN, "kept": KEPT,
            "workers": WORKERS, "source_sha256": {stem: hashlib.sha256((HERE / stem).read_bytes()).hexdigest()
                                                   for stem in STEMS},
            "columns": list(COLUMNS), "seeds": seeds}


def sample(outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    plan_path = outdir / "signed-rank-trial-plan.json"
    if plan_path.exists():
        raise FileExistsError(f"sampling has already been frozen in {plan_path}")
    plan = make_plan()
    write_json(plan_path, plan)
    with tempfile.TemporaryDirectory(prefix="signed-rank-trial-") as tmp:
        temp = Path(tmp)
        quantile = (HERE / "rank-quantile.cpp").read_text()
        before, separator, _ = quantile.partition("\nint main(")
        if not separator:
            raise ValueError("cannot isolate the rank-quantile library from its side-8 CLI")
        (temp / "signed-rank-trial-quantile.inc").write_text(before + "\n")
        binary = temp / "signed-rank-trial"
        subprocess.run(["clang++", "-std=c++20", "-O3", "-DNDEBUG", "-I", temp, "-I", HERE,
                        HERE / "signed-rank-trial.cpp", "-o", binary], check=True)

        def run(index):
            seeds = plan["seeds"][index]
            raw = outdir / f"signed-rank-trial-{index:02}.raw"
            partial = raw.with_suffix(".partial")
            start = time.monotonic()
            subprocess.run([binary, str(BURN), str(KEPT), partial, *[str(seeds[key]) for key in STREAM]], check=True)
            partial.rename(raw)
            return {"chain": index, "seconds": time.monotonic() - start}

        start = time.monotonic()
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            timing = list(pool.map(run, range(CHAINS)))
        write_json(outdir / "signed-rank-trial-timing.json", {"wall_seconds": time.monotonic() - start, "chain": timing})


def chain_values(data):
    result = {name: float(value) for name, value in zip(COLUMNS, data.mean(axis=0), strict=True)}
    col = {name: data[:, i] for i, name in enumerate(COLUMNS)}
    if not np.all((col["B"] >= col["zero_X"]) & (col["B"] >= col["plus_X"]) & (col["B"] >= col["minus_X"])):
        raise ValueError("all-open bound violated")
    if not np.array_equal(col["selected_X"], np.where(col["chosen_plus"], col["plus_X"], col["minus_X"])):
        raise ValueError("selected witness disagrees with direction coin")
    if not np.array_equal(col["paired_gain_X"], col["selected_X"] - col["zero_X"]):
        raise ValueError("paired gain does not use the common first production proposal")
    if not np.all(col["source_attempts"] <= 16) or not np.all(col["witness_changed"] <= col["graph_changed"]):
        raise ValueError("source trial count or graph-change invariant failed")
    if not np.all(col["graph_changed"] <= col["first_rejected"]):
        raise ValueError("an accepted first proposal should never change the graph")
    if np.any((col["source_success"] == 0) & (col["J"] != col["J0"])):
        raise ValueError("source rejection must use the fresh no-source training bit")
    result["positive_B"] = float(np.mean(col["B"] > 0))
    result["positive_zero_X"] = float(np.mean(col["zero_X"] > 0))
    result["success_J"] = float(np.mean(col["source_success"]*col["J"]))
    result["success_J0"] = float(np.mean(col["source_success"]*col["J0"]))
    return result


def quantities(mean):
    stats = dict(mean)
    denom = mean["zero_X"]
    for gain in ("paired_gain", "direction_avg_gain", "fallback_control_gain"):
        stats[gain + "_relative"] = mean[gain + "_X"]/denom
    for phase in ("zero", "selected", "plus", "minus"):
        stats[phase + "_four_X_over_V_squared"] = 4*mean[phase + "_X"]
    stats["source_success_given_positive_B"] = mean["source_success"]/mean["positive_B"]
    stats["training_bit_enrichment_given_success"] = (mean["success_J"] - mean["success_J0"])/mean["source_success"]
    stats["zero_source_weighted_trigger"] = mean["first_XI"]/denom
    return stats


def summarize(outdir, output):
    plan = json.loads((outdir / "signed-rank-trial-plan.json").read_text())
    if tuple(plan["columns"]) != COLUMNS:
        raise ValueError("columns do not match the frozen plan")
    groups = []
    for idx in range(plan["chains"]):
        raw = np.fromfile(outdir / f"signed-rank-trial-{idx:02}.raw", dtype="<f8")
        data = raw.reshape((plan["kept"], len(COLUMNS)))
        if not np.all(np.isfinite(data)):
            raise ValueError("nonfinite raw readout")
        groups.append(chain_values(data))
    names = list(groups[0])
    values = np.asarray([[group[name] for name in names] for group in groups])
    total = values.sum(axis=0)
    count = len(values)
    full = quantities(dict(zip(names, total/count, strict=True)))
    leave = [quantities(dict(zip(names, (total - row)/(count - 1), strict=True))) for row in values]
    errors = {}
    for key in full:
        reps = np.array([row[key] for row in leave])
        errors[key] = float(np.sqrt((count - 1)*np.mean((reps - reps.mean())**2)))
    timing = json.loads((outdir / "signed-rank-trial-timing.json").read_text())
    write_json(output, {"plan": plan, "timing": timing,
                        "error": "whole independent chain-group delete-one jackknife",
                        "normalization": "L4 windows are single Ising spins, so native V=1 exactly. "
                                         "The rank-cap readout is 4 E[X]/V^2.",
                        "control": "Use independent no-source J0 also on training success. "
                                   "(J-J0)(X_plus-X_minus)/3 has the same expected gain. "
                                   "Separate continuation streams sample the two arms, sharing only the first zero-root graph.",
                        "metrics": {key: {"mean": full[key], "se": errors[key]} for key in full},
                        "chain_mean": groups})


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--outdir", type=Path, default=RAW)
    cli.add_argument("--output", type=Path, default=HERE.parent / "output" / "signed-rank-trial.json")
    cli.add_argument("--summarize-only", action="store_true")
    args = cli.parse_args()
    if not args.summarize_only:
        sample(args.outdir)
    summarize(args.outdir, args.output)

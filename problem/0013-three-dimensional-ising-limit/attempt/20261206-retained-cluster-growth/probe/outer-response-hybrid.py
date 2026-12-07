"""Apply the frozen geometry-only warm/cold choice to every L=256 graph."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
import json
from pathlib import Path
import multiprocessing
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
OUTER = runpy.run_path(str(HERE / "outer-response.py"))
SEPARATOR = OUTER["SEPARATOR"]
SIDE = 256
FRAMES = 32
WIDTH = 20
TABLE_MIB = 160
THRESHOLD = 2**-1.5
TABLE_BYTES = TABLE_MIB << 20
FROZEN_RULE = {
    "width_cap": WIDTH, "message_table_mib_cap": TABLE_MIB, "layout_order": [0, 1, 2],
    "warm": "maximum exact fixed-seed response", "fallback": "mean of the two shadow-wise maxima",
    "timeout": None,
}


def build(scratch):
    thermal, legacy = scratch / "bounded-outer", scratch / "fixed-shadow"
    limits = [f"-DOUTER_WIDTH_LIMIT={WIDTH}", f"-DOUTER_TABLE_LIMIT_MIB={TABLE_MIB}"]
    for binary, source, flags in ((thermal, "outer-response.cpp", limits), (legacy, "separator-spin.cpp", [])):
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        *flags, HERE / source, "-o", binary], check=True)
    OUTER["check_small"](thermal)
    return thermal, legacy


def add_hybrid(row):
    status = row["status"]
    if status == "exact":
        if row["width"] > WIDTH or row["table_bytes_bound"] > TABLE_BYTES:
            raise ValueError("an exact result bypassed the frozen layout cap")
    elif status == "width":
        if row["width"] <= WIDTH or row["response"]:
            raise ValueError("width fallback does not match the frozen geometry admission")
    elif status == "memory":
        if row["table_bytes_bound"] <= TABLE_BYTES or row["response"]:
            raise ValueError("memory fallback does not match the frozen geometry admission")
    else:
        raise ValueError(f"unpermitted fallback status {status}")
    shadow = mean(max(v) for v in row["old_responses"])
    picked = row["warm_max"] if status == "exact" else shadow
    row["shadow_baseline"] = shadow
    row["hybrid"] = picked
    row["gain"] = picked - shadow
    return row


def run_chain(thermal, legacy, chain, path):
    rows, residual = OUTER["run_chain"](thermal, legacy, SIDE, chain, path, FRAMES, None)
    for row in rows:
        add_hybrid(row)
    print(f"L=256 chain={chain}: {dict(Counter(row['status'] for row in rows))}", flush=True)
    return rows, residual


def summarize(chains, old_residuals, elapsed):
    count = Counter(row["status"] for chain in chains for row in chain)
    raw_for = ("shadow_baseline", "hybrid", "gain")
    summary = {key: [mean(row[key] for row in chain) for chain in chains] for key in raw_for}
    normalizers = [SIDE**2.25] * 4
    independent = [64 * SEPARATOR["full_native"](SIDE // 4, chain) for chain in range(4)]
    unit = SEPARATOR["estimate"]
    ratio = {key: unit(values, independent, paired=False) for key, values in summary.items()}
    exact = [row for chain in chains for row in chain if row["status"] == "exact"]
    fallback = [row for chain in chains for row in chain if row["status"] != "exact"]
    return {
        "side": SIDE, "frames_per_chain": FRAMES, "inner_graphs": sum(count.values()), "rule": FROZEN_RULE,
        "counts": dict(count), "counts_by_chain": [dict(Counter(row["status"] for row in chain)) for chain in chains],
        "raw_chain_means": summary, "free_denominator_chain_means": independent,
        "per_L9over4": {key: unit(values, normalizers, paired=True) for key, values in summary.items()},
        "per_64_free_grandchildren": ratio, "target": THRESHOLD,
        "excess_over_target": {"mean": ratio["hybrid"]["mean"] - THRESHOLD, "se": ratio["hybrid"]["se"]},
        "accepted_width_range": [min(row["width"] for row in exact), max(row["width"] for row in exact)] if exact else None,
        "accepted_max_table_bytes_bound": max((row["table_bytes_bound"] for row in exact), default=0),
        "accepted_layout_count": dict(Counter(row["order"] for row in exact)),
        "fallback_width_range": [min(row["width"] for row in fallback), max(row["width"] for row in fallback)]
        if fallback else None,
        "max_old_vector_check_error": max(old_residuals), "seconds": elapsed,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("worker count must be positive")
    print(f"Frozen L=256 geometry rule: {json.dumps(FROZEN_RULE)}", flush=True)
    started = monotonic()
    paths = OUTER["CORE"]["files"]()
    result = {}
    with TemporaryDirectory(prefix="outer-response-hybrid-") as temporary:
        thermal, legacy = build(Path(temporary))
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            pending = {pool.submit(run_chain, thermal, legacy, chain, paths[SIDE, chain]): chain for chain in range(4)}
            for future in as_completed(pending):
                result[pending[future]] = future.result()
    chains, residuals = zip(*(result[chain] for chain in range(4)), strict=True)
    report = summarize(chains, residuals, monotonic() - started)
    filename = HERE / "outer-response-hybrid-result.json"
    filename.write_text(json.dumps(report, indent=2) + "\n")
    with ((HERE / "outer-response-hybrid-rows.jsonl.gz").open("wb") as target,
          gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed):
        for rows in chains:
            for row in rows:
                compressed.write((json.dumps(row, separators=(",", ":")) + "\n").encode())
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()

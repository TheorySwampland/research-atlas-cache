"""Decompose the exact anchored mass deficit on the frozen full seam graphs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
from io import TextIOWrapper
from itertools import combinations
import json
import math
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
SEPARATOR = runpy.run_path(str(HERE / "separator-spin.py"))
VARIANT = "fused-all"
SIZES = (64, 128, 256)
FRAME_KEYS = ("side", "chain", "sample", "inner", "outer")
FIELDS = (
    "anchor", "response", "aligned", "connected_aligned", "disconnected", "thermal",
    "bridge", "cycle", "star_local", "star_aligned", "connected_star_aligned",
    "components", "connected_seeds", "connected_bridges", "connected_cycles",
    "largest_block", "width", "max_response_gap", "max_budget_gap",
)
COUNT_FIELDS = {"anchor", "components", "connected_seeds", "connected_bridges", "connected_cycles", "largest_block", "width"}
MASS_FIELDS = FIELDS[1:11] + ("total_deficit",)
LOSSES = ("disconnected", "bridge", "cycle", "star_local")


def measure(binary, rows):
    encoded = (SEPARATOR["encode"](row, 0, 0) for row in rows)
    answer = subprocess.run([binary], input="\n".join(encoded) + "\n", capture_output=True, text=True)
    if answer.returncode != 0:
        raise RuntimeError(f"block-loss solver failed: {answer.stderr.strip()}")
    values = []
    for line in answer.stdout.splitlines():
        row = {key: (int(x) if key in COUNT_FIELDS else float(x))
               for key, x in zip(FIELDS, line.split(), strict=True)}
        row["total_deficit"] = row["aligned"] - row["response"]
        if not math.isclose(sum(row[key] for key in LOSSES), row["total_deficit"], rel_tol=2e-9, abs_tol=1e-7):
            raise ValueError("disconnected and transmitted budgets do not close")
        values.append(row)
    if len(values) != len(rows):
        raise ValueError("unexpected number of anchored budget rows")
    return values


def check_small(binary):
    j = math.atanh(.5)
    path = {"w": [10., 2., 1., 4.], "edges": [(0, 1, j), (1, 2, j)], "old_anchors": [0]}
    star = {"w": [0., 0., 0.], "edges": [], "factors": [([(i, j) for i in range(3)], 1, 6.)], "old_anchors": [0]}
    got_path, got_star = measure(binary, [path, star])
    for key, expected in {"response": 11.25, "aligned": 17., "connected_aligned": 13.,
                          "disconnected": 4., "bridge": 1.75, "cycle": 0., "star_local": 0.}.items():
        if not math.isclose(got_path[key], expected, abs_tol=1e-12):
            raise ValueError(f"hand-computed bridge path check failed for {key}")
    for key, expected in {"response": 3., "bridge": 0., "cycle": 0., "star_local": 6 * math.tanh(3 * j)-3}.items():
        if not math.isclose(got_star[key], expected, abs_tol=1e-12):
            raise ValueError(f"hand-computed star check failed for {key}")


def check_primal(graph, budget):
    neighbors = [set() for _ in graph["w"]]
    edges = {(a, b) for a, b, _ in graph["edges"]}
    for links, _, _ in graph["factors"]:
        edges.update(combinations(sorted(i for i, _ in links), 2))
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)

    def reachable(start):
        seen, pending = {start}, [start]
        while pending:
            fresh = neighbors[pending.pop()] - seen
            seen.update(fresh)
            pending.extend(fresh)
        return seen

    component = reachable(budget["anchor"])
    missing = set(range(len(neighbors))) - component
    components = 1
    while missing:
        missing -= reachable(next(iter(missing)))
        components += 1
    bridges = 0
    for a, b in edges:
        if a not in component:
            continue
        neighbors[a].remove(b)
        neighbors[b].remove(a)
        bridges += b not in reachable(a)
        neighbors[a].add(b)
        neighbors[b].add(a)
    if (components, len(component), bridges) != (
        budget["components"], budget["connected_seeds"], budget["connected_bridges"]
    ):
        raise ValueError("independent component and bridge deletion check disagrees")

    marks = [(links[0][0], mass * math.tanh(sum(j for _, j in links))) for links, _, mass in graph["factors"]]
    full = math.fsum([*graph["w"], *(mass for _, mass in marks)])
    connected = math.fsum([*(graph["w"][a] for a in component), *(mass for a, mass in marks if a in component)])
    if not (math.isclose(full, budget["aligned"], rel_tol=1e-12)
            and math.isclose(connected, budget["connected_aligned"], rel_tol=1e-12)):
        raise ValueError("independent aligned mass check disagrees")


def run_chain(binary, side, chain, archived):
    start = monotonic()
    path = HERE / "seam-fusion-factors" / f"free-{side}-{chain}.jsonl.gz"
    with gzip.open(path, "rt") as source:
        rows = [row for line in source if (row := json.loads(line))["variant"] == VARIANT]
    key = {(row["side"], row["chain"], row["sample"], row["inner"], row["outer"]) for row in rows}
    expected = {(side, chain, sample, inner, outer) for sample in range(32) for inner in range(2) for outer in range(2)}
    if key != expected or len(rows) != len(expected):
        raise ValueError(f"the frozen shadow identities are incomplete in {path}")
    values = measure(binary, rows)
    for graph, budget in zip(rows, values, strict=True):
        check_primal(graph, budget)
    if not math.isclose(mean(row["response"] for row in values), archived, rel_tol=1e-11):
        raise ValueError(f"best anchored response does not match the archived chain mean at {side=} {chain=}")
    print(f"L={side} chain={chain}: {len(rows)} exact budgets, {monotonic() - start:.2f} s", flush=True)
    return [{**{k: inputs[k] for k in FRAME_KEYS}, **outputs} for inputs, outputs in zip(rows, values, strict=True)]


def estimate(chains, field, denominator=None):
    values = [item[field] for item in chains]
    divisor = [1.] * len(values) if denominator is None else [item[denominator] for item in chains]
    return SEPARATOR["estimate"](values, divisor, paired=True)


def summarize(chains, side):
    mean_fields = MASS_FIELDS + ("components", "connected_seeds", "connected_bridges", "connected_cycles", "largest_block", "width")
    reports = [{key: mean(row[key] for row in chain) for key in mean_fields} for chain in chains]
    rows = [row for chain in chains for row in chain]
    norm = side**2.25
    return {
        "graphs": len(rows), "raw_chain_means": reports,
        "per_L9over4": {key: SEPARATOR["estimate"]([report[key] for report in reports], [norm] * 4, paired=True)
                       for key in MASS_FIELDS},
        "fraction_of_all_deficit": {key: estimate(reports, key, "total_deficit") for key in LOSSES},
        "fraction_of_thermal_deficit": {key: estimate(reports, key, "thermal") for key in LOSSES[1:]},
        "aligned_mass_ratios": {
            "connected_over_total": estimate(reports, "connected_aligned", "aligned"),
            "response_over_connected": estimate(reports, "response", "connected_aligned"),
            "response_over_total": estimate(reports, "response", "aligned"),
            "star_aligned_over_total": estimate(reports, "star_aligned", "aligned"),
        },
        "mean_graph_statistics": {key: estimate(reports, key) for key in mean_fields if key not in MASS_FIELDS},
        "largest_block_size": max(row["largest_block"] for row in rows),
        "maximum_exact_width": max(row["width"] for row in rows),
        "max_response_check_residual": max(row["max_response_gap"] for row in rows),
        "max_budget_check_residual": max(row["max_budget_gap"] for row in rows),
    }


def write_rows(path, rows):
    with (path.open("wb") as target, gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed,
          TextIOWrapper(compressed, encoding="ascii", newline="") as text):
        writer = csv.DictWriter(text, fieldnames=(*FRAME_KEYS, *FIELDS, "total_deficit"), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=SIZES, default=SIZES)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    if args.workers < 1 or len(set(args.sides)) != len(args.sides):
        parser.error("use distinct sides and a positive worker count")
    start = monotonic()
    source = json.loads((HERE / "separator-spin-result.json").read_text())["sizes"]
    support = {}
    records = []
    with TemporaryDirectory(prefix="ising-block-loss-") as temporary:
        binary = Path(temporary) / "block-loss"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "block-loss.cpp", "-o", binary], check=True)
        check_small(binary)
        with ThreadPoolExecutor(args.workers) as pool:
            pending = {}
            for side in args.sides:
                ref = source[str(side)]["variants"][VARIANT]["chain_means"]
                pending[side] = [pool.submit(run_chain, binary, side, chain, ref[chain]["anchor"]) for chain in range(4)]
            for side in args.sides:
                chains = [job.result() for job in pending[side]]
                records.extend(row for chain in chains for row in chain)
                report = support[side] = summarize(chains, side)
                for key in ("per_L9over4", "fraction_of_all_deficit"):
                    print(f"L={side} {key}: {report[key]}", flush=True)
    payload = {"variant": VARIANT, "sizes": support, "seconds": monotonic() - start}
    (HERE / "block-loss-result.json").write_text(json.dumps(payload, indent=2) + "\n")
    write_rows(HERE / "block-loss-rows.csv.gz", records)


if __name__ == "__main__":
    main()

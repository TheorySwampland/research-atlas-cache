"""Keep thermal gate bundles only in the heaviest seed-attached region."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from itertools import islice
import json
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean, median
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
BOUNDARY = runpy.run_path(str(HERE / "two-boundary.py"))
GEO, OUTER, FACTORS = (BOUNDARY[key] for key in ("GEO", "OUTER", "FACTORS"))
FUSION, BASE, SEEDS = (BOUNDARY[key] for key in ("FUSION", "BASE", "SEEDS"))
SEPARATOR = OUTER["SEPARATOR"]
HOLDOUT_SIDE = 256
LIMITS = {"normal": (21, 384), "holdout": (20, 160)}


def build(directory, sides):
    binaries = {}
    groups = {"holdout" if side == HOLDOUT_SIDE else "normal" for side in sides}
    for group in sorted(groups):
        width, memory = LIMITS[group]
        binary = directory / group
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        f"-DOUTER_WIDTH_LIMIT={width}", f"-DOUTER_TABLE_LIMIT_MIB={memory}",
                        HERE / "outer-response.cpp", "-o", binary], check=True)
        OUTER["check_small"](binary)
        binaries[group] = binary
    return binaries


def solve(binary, models):
    result = subprocess.run([binary], input="".join(OUTER["encode"](model) for model in models),
                            capture_output=True, text=True, check=True)
    rows = []
    for line in result.stdout.splitlines():
        status, width, vertices, retained, order, storage, states, *values = line.split()
        if status not in ("exact", "width", "memory") or (len(values) != SEEDS if status == "exact" else values):
            raise ValueError("unexpected leading-region thermal result")
        rows.append({"status": status, "width": int(width), "vertices": int(vertices), "retained": int(retained),
                     "order": int(order), "table_bytes_bound": int(storage), "states_one_pass": int(states),
                     "response": list(map(float, values))})
    if len(rows) != len(models):
        raise ValueError("missing leading-region thermal response")
    return rows


def select_region(shadow, frozen):
    mass, arms, neighbors, edges = GEO["gate_graph"](shadow)
    regions, owner = GEO["partition"](neighbors, arms)
    leading = max((r for r, (_, border, _) in enumerate(regions) if border),
                  key=lambda r: (sum(mass[v] for v in regions[r][0]), -regions[r][0][0]))
    nodes, border, bundles = regions[leading]
    measured = (sum(mass[v] for v in nodes), len(nodes), list(border), SEEDS + nodes[0], bundles)
    previous = tuple(frozen[key] for key in ("gate_mass", "gates", "seed_ids", "lowest_gate", "bundles"))
    if measured != previous:
        raise ValueError(f"largest attached region changed: {measured=} {previous=}")
    local_edges = [(a, b, n) for a, b, n in edges if owner[a] == leading]
    if len(local_edges) != bundles:
        raise ValueError("a leading region lost one of its outer bundles")
    local = BOUNDARY["local_model"](sorted(nodes), border, local_edges, mass, arms)
    keep = [r != leading and bool(regions[r][1]) for r in owner]
    audit_keep = [bool(regions[r][1]) for r in owner]
    return mass, arms, edges, keep, audit_keep, (border, local)


def thermal_models(base, inner, shadow, ident, rep, frozen, audit):
    mass, arms, edges, keep, audit_keep, local = select_region(shadow, frozen)
    direct, stars = FACTORS["local_background"](inner, shadow, rep, None)
    labels = [FUSION["stable_gate"](parent, rank) for parent, groups in enumerate(shadow["gates"])
              for rank in range(len(groups))]
    folds = [0.] * SEEDS, [], [local]
    laws, audits = [], []
    for replica in range(2):
        mixed_stars = BOUNDARY["independent_stars"](stars, keep, mass, arms, edges, labels, ident, rep, replica)
        laws.append(BOUNDARY["assembled"](base, direct, mixed_stars, folds))
        if audit:
            old_stars = BOUNDARY["independent_stars"](stars, audit_keep, mass, arms, edges, labels, ident, rep, replica)
            audits.append(BOUNDARY["assembled"](base, direct, old_stars))
    return laws, audits


def geometry_record(frozen):
    return {key: frozen[key] for key in ("gate_mass", "gates", "seed_ids", "seed_count", "bundles",
            "cycle_bundles", "fraction_of_gate_mass", "fraction_of_attached_gate_mass")}


def run_chain(binary, side, chain, path, frames, geometry):
    start = monotonic()
    archive_name = "outer-response-hybrid-rows.jsonl.gz" if side == HOLDOUT_SIDE else "outer-response-expanded-rows.jsonl.gz"
    old = BOUNDARY["old_rows"](HERE / archive_name, side, chain, frames)
    output = []
    audits_reported = []
    with gzip.open(path, "rt") as complete, gzip.open(BASE["DATA"] / path.name, "rt") as original:
        for sample, (full_line, old_line) in enumerate(zip(islice(complete, frames), islice(original, frames), strict=True)):
            raw, inner = map(json.loads, (full_line, old_line))
            ident = side, chain, sample
            if any((row["side"], row["chain"], row["sample"]) != ident for row in (raw, inner)):
                raise ValueError("leading-region input records are unpaired")
            base = [m for parent in inner["parents"] for m in parent["masses"]]
            mass_anchor = max(range(SEEDS), key=base.__getitem__)
            for rep, shadow in enumerate(raw["shadows"]):
                prior = old[sample, rep]
                frozen = geometry[sample, rep]
                if side != HOLDOUT_SIDE and prior["status"] != "exact":
                    raise ValueError("missing prior full thermal anchor outside the holdout")
                if prior["status"] == "exact" and prior["bare_mass_anchor"] != mass_anchor:
                    raise ValueError("the original maximum-mass anchor changed")
                baseline = prior["old_responses"]
                row = {"side": side, "chain": chain, "sample": sample, "inner": rep,
                       "leading_geometry": geometry_record(frozen), "full_status": prior["status"],
                       "full_anchor": prior.get("warm_anchor"), "mass_anchor": mass_anchor,
                       "full_response": prior["response"], "old_responses": baseline}
                if prior["status"] != "exact":
                    row["responses"] = baseline
                    row["layouts"] = [{"status": "old_full_geometry"} for _ in baseline]
                else:
                    laws, audit = thermal_models(base, inner, shadow, ident, rep, frozen, not audits_reported)
                    rows = solve(binary, laws + audit)
                    if audit:
                        for candidate, reference in zip(rows[2:], baseline, strict=True):
                            if candidate["status"] != "exact":
                                raise ValueError("the old shadow audit failed")
                            audits_reported.append(OUTER["verify_responses"](candidate["response"], reference))
                    row["responses"] = [r.pop("response") or ref for r, ref in zip(rows[:2], baseline, strict=True)]
                    row["layouts"] = rows[:2]
                output.append(row)
            if (sample + 1) % 8 == 0 or sample + 1 == frames:
                statuses = Counter(law["status"] for row in output for law in row["layouts"])
                print(f"L={side} chain={chain} frame {sample + 1}/{frames} {dict(statuses)}", flush=True)
    if len(output) != 2 * frames:
        raise ValueError("leading-region prefix is incomplete")
    print(f"L={side} chain={chain}: {len(output)} paired graphs, {monotonic() - start:.1f}s", flush=True)
    return output, max(audits_reported, default=0.)


def anchor_stats(rows, side, key, include_full):
    counts = [sum(row["chain"] == chain for row in rows) for chain in range(4)]
    if min(counts) == 0:
        return {"inner_graphs_by_chain": counts}
    values = defaultdict(list)
    for chain in range(4):
        chain_values = defaultdict(list)
        for row in rows:
            if row["chain"] != chain:
                continue
            anchor = row[key]
            old = mean(response[anchor] for response in row["old_responses"])
            leading = mean(response[anchor] for response in row["responses"])
            for name, value in (("old", old), ("leading", leading), ("leading_increment", leading - old)):
                chain_values[name].append(value)
            if include_full:
                full = row["full_response"][anchor]
                chain_values["full"].append(full)
                chain_values["full_increment"].append(full - old)
                chain_values["remaining_increment"].append(full - leading)
        for name, chain_value in chain_values.items():
            values[name].append(mean(chain_value))
    estimate = SEPARATOR["estimate"]
    stats = {"inner_graphs_by_chain": counts, "raw_chain_means": dict(values),
             "per_L9over4": {name: estimate(value, [side**2.25] * 4, paired=True) for name, value in values.items()}}
    if side >= 128:
        denom = [64 * SEPARATOR["full_native"](side // 4, chain) for chain in range(4)]
        stats["per_64_free_grandchildren"] = {name: estimate(value, denom, paired=False) for name, value in values.items()}
    if include_full and mean(values["full_increment"]) > 0 and all(
        mean(values["full_increment"][:i] + values["full_increment"][i + 1:]) > 0 for i in range(4)
    ):
        stats["fraction_of_full_increment"] = estimate(
            values["leading_increment"], values["full_increment"], paired=True,
        )
    return stats


def summary(side, rows):
    available = [row for row in rows if row["full_status"] == "exact"]
    layouts = [layout for row in rows for layout in row["layouts"]]
    successful = [layout for layout in layouts if layout["status"] == "exact"]
    return {
        "inner_graphs": len(rows),
        "full_status_by_chain": [dict(Counter(r["full_status"] for r in rows if r["chain"] == chain)) for chain in range(4)],
        "leading_outer_status": dict(Counter(r["status"] for r in layouts)),
        "leading_outer_status_by_chain": [dict(Counter(law["status"] for row in rows if row["chain"] == chain
                                                       for law in row["layouts"])) for chain in range(4)],
        "leading_exact_width_max": max((r["width"] for r in successful), default=None),
        "leading_exact_table_bytes_max": max((r["table_bytes_bound"] for r in successful), default=None),
        "geometry": {key: median(row["leading_geometry"][key] for row in rows) for key in (
            "gate_mass", "seed_count", "fraction_of_gate_mass", "fraction_of_attached_gate_mass",
        )},
        "full_anchor": anchor_stats(available, side, "full_anchor", include_full=True),
        "mass_anchor_all": anchor_stats(rows, side, "mass_anchor", include_full=len(available) == len(rows)),
        "mass_anchor_full_matched": anchor_stats(available, side, "mass_anchor", include_full=True),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128, 256), default=(64, 128, 256))
    parser.add_argument("--frames", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--holdout-frames", type=int, choices=range(1, 9), default=8)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output", type=Path, default=HERE / "leading-region-result")
    args = parser.parse_args()
    paths = GEO["CORE"]["files"]()
    located = json.loads((HERE / "two-boundary-geometry.json").read_text())["largest_attached_per_graph"]
    geometry = defaultdict(dict)
    for row in located:
        key = row["side"], row["chain"]
        geometry[key][row["sample"], row["inner"]] = row
    start = monotonic()
    rows, residuals = [], []
    with TemporaryDirectory(prefix="leading-region-build-") as temporary:
        binaries = build(Path(temporary), args.sides)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            pending = [pool.submit(run_chain, binaries["holdout" if side == HOLDOUT_SIDE else "normal"],
                                   side, chain, paths[side, chain],
                                   args.holdout_frames if side == HOLDOUT_SIDE else args.frames,
                                   geometry[side, chain]) for side in args.sides for chain in range(4)]
            for job in as_completed(pending):
                chain_rows, residual = job.result()
                rows.extend(chain_rows)
                residuals.append(residual)
    rows.sort(key=lambda row: (row["side"], row["chain"], row["sample"], row["inner"]))
    payload = {"seconds": monotonic() - start, "solver_limits_width_mib": LIMITS,
               "max_old_vector_error": max(residuals),
               "per_size": {side: summary(side, [r for r in rows if r["side"] == side]) for side in args.sides}}
    args.output.with_suffix(".json").write_text(json.dumps(payload, indent=2) + "\n")
    with args.output.with_suffix(".jsonl.gz").open("wb") as stream:
        with gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as output:
            for row in rows:
                output.write((json.dumps(row, separators=(",", ":")) + "\n").encode())
    for side, stats in payload["per_size"].items():
        print(f"L={side} {json.dumps(stats)}")


if __name__ == "__main__":
    main()

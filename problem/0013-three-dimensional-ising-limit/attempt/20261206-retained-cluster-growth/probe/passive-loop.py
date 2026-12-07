"""Add independent thermal gate loops to the old paired backgrounds on the frozen fallbacks."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from itertools import product
import json
import math
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean, variance
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
WARM = runpy.run_path(str(HERE / "warm-partition.py"))
OUTER = WARM["OUTER"]
FACTORS = runpy.run_path(str(HERE / "seam-fusion-factors.py"))
FUSION = FACTORS["FUSION"]
SEPARATOR = WARM["SEPARATOR"]
BASE = FUSION["BASE"]
BETA = FUSION["BETA"]
SIDE, SEEDS, OLD_DRAWS = 256, FUSION["SEEDS"], 512
LOOP_STATS = ("bath_edges", "relevant_edges", "simple_blocks", "resolved_other_blocks", "skipped_blocks",
              "cyclic_edges", "skipped_edges", "maximum_solved_width")


def pure_draws(binary, size, edges, seed_gates, draws, seed):
    lines = [f"{size} {len(edges)} {len(seed_gates)} {draws} {seed}"]
    lines.extend(f"{a} {b} {j}" for a, b, j in edges)
    lines.append(" ".join(map(str, seed_gates)))
    result = subprocess.run([binary], input="\n".join(lines) + "\n", capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"pure-gate block solver failed: {result.stderr.strip()}")
    header, *sample_lines = result.stdout.splitlines()
    stats = dict(zip(LOOP_STATS, map(int, header.split()), strict=True))
    if len(sample_lines) != draws:
        raise ValueError("wrong number of even subgraphs")
    samples = []
    for text in sample_lines:
        count, *seen = map(int, text.split())
        if count != len(seen) or seen != sorted(set(seen)) or any(not 0 <= e < len(edges) for e in seen):
            raise ValueError("invalid even subgraph edge set")
        parity = set()
        for i in seen:
            a, b, _ = edges[i]
            parity ^= {a, b}
        if parity:
            raise ValueError("sampled high-temperature subgraph is not even")
        samples.append(seen)
    return samples, stats


def check_small(binary):
    edges = [(0, 1, .45), (0, 2, .49), (0, 3, .67), (1, 2, .72), (1, 3, .84)]
    k = len(edges)
    measure = {}
    t = [math.tanh(j) for _, _, j in edges]
    states = [tuple(i for i, value in enumerate(bits) if value) for bits in product((False, True), repeat=k)]
    for included in states:
        odd = set()
        for i in included:
            odd ^= set(edges[i][:2])
        if not odd:
            measure[included] = math.prod(t[i] for i in included)
    z = sum(measure.values())
    even = {key: weight / z for key, weight in measure.items()}
    fk, union = {}, Counter()
    for a in states:
        graph = BASE["Components"](4)
        for i in a:
            graph.join(*edges[i][:2])
        fk[a] = 2**len({graph.root(i) for i in range(4)}) * math.prod(math.expm1(2 * edges[i][2]) for i in a)
        p_b = math.prod(t[i] if i in a else 1 - t[i] for i in range(k))
        for h, weight in even.items():
            union[tuple(sorted(set(h) | set(a)))] += weight * p_b
    normalizer = sum(fk.values())
    if any(not math.isclose(union[a], density / normalizer, rel_tol=1e-12) for a, density in fk.items()):
        raise ValueError("small even-subgraph and FK union enumeration did not agree")
    draws = 16000
    samples, stats = pure_draws(binary, 4, edges, [0], draws, 27628059106824634)
    freq = Counter(map(tuple, samples))
    if stats["resolved_other_blocks"] != 1 or any(key not in even for key in freq):
        raise ValueError("small nonsimple block returned an invalid cycle sample")
    if any(abs(freq[key] / draws - prob) > 5 * math.sqrt(prob * (1 - prob) / draws) for key, prob in even.items()):
        raise ValueError("small nonsimple block cycle sampling disagrees with enumeration")


def geometry(original, full, capped, inner):
    labels, _ = FUSION["unpack"](original, full, capped)
    mass, gates, arms = [], [], defaultdict(Counter)
    for parent, groups in enumerate(full["gates"]):
        for size, contacts in groups:
            gate = len(mass)
            mass.append(size)
            for seed, n in enumerate(contacts):
                if n:
                    arms[gate][parent * FUSION["PORTS"] + seed] += n
    for a, b, n in full["outer"]:
        if b < SEEDS:
            continue
        if a < SEEDS:
            arms[b - SEEDS][a] += n
        else:
            gates.append((a - SEEDS, b - SEEDS, n))
    local = FACTORS["local_background"](original, full, inner, None)
    raw = [m for p in original["parents"] for m in p["masses"]]
    return labels, mass, gates, arms, raw, local


def baseline_groups(mass, gates, arms, labels, identity, inner, outer, local):
    components = BASE["Components"](len(mass))
    for a, b, n in gates:
        if FUSION["uniform"](labels[a + SEEDS], labels[b + SEEDS], identity, inner, outer) < math.tanh(BETA * n):
            components.join(a, b)
    roots = [components.root(i) for i in range(len(mass))]
    grouped = [0] * len(mass)
    for i, weight in enumerate(mass):
        grouped[roots[i]] += weight
    reports = defaultdict(Counter)
    for gate, contacts in arms.items():
        reports[roots[gate]].update(contacts)
    signatures = {i: tuple(sorted(contacts.items())) for i, contacts in reports.items()}
    stars = local.copy()
    for group, signature in signatures.items():
        FACTORS["add_star"](stars, signature, 1, grouped[group])
    return roots, grouped, reports, signatures, stars


def augmented_stars(base, ids, gates):
    roots, masses, reports, signatures, original = base
    # H only merges pre-existing B components. Components with no seed port
    # still offer their physical mass if the merge gives them a seed port.
    affected = sorted({roots[gate] for e in ids for gate in gates[e][:2] if roots[gates[e][0]] != roots[gates[e][1]]})
    renumber = {v: j for j, v in enumerate(affected)}
    parts = BASE["Components"](len(affected))
    for e in ids:
        a, b, _ = gates[e]
        u, v = roots[a], roots[b]
        if u != v:
            parts.join(renumber[u], renumber[v])
    groups = defaultdict(list)
    for j, v in enumerate(affected):
        groups[parts.root(j)].append(v)
    if not any(any(v in signatures for v in group) for group in groups.values()):
        return None, len(affected) - len(groups)
    updated = original.copy()
    for group in groups.values():
        ports = Counter()
        for v in group:
            if v in reports:
                sig = signatures[v]
                frequency, total = updated[sig]
                if frequency == 1:
                    del updated[sig]
                else:
                    updated[sig] = frequency - 1, total - masses[v]
                ports.update(reports[v])
        FACTORS["add_star"](updated, ports.items(), 1, sum(masses[v] for v in group))
    return updated, len(affected) - len(groups)


def terminal_row(raw, direct, stars):
    weights, edges, factors, base, edge_bonus = FACTORS["reduce"](raw, direct, stars)
    return {"w": weights, "base": base, "edges": edges, "edge_bonus": edge_bonus, "factors": factors,
            "old_anchors": [0]}


def decode_trial(values, draws):
    if len(values) != 72:
        return None
    best = max(values[1:65])
    excess, squared = values[-7:-5]
    return (best + excess / draws, max(0., squared - excess * excess / draws) / (draws * (draws - 1)))


def analyze_one(pure, thermal, original, full, capped, inner, identity, old, h_draws, seed_draws):
    start = monotonic()
    labels, mass, gates, arms, raw, (direct, local) = geometry(original, full, capped, inner)
    seed = WARM["seed_for"](f"passive-loop/even/1/{(identity,inner)}")
    samples, counts = pure_draws(pure, len(mass), [(a, b, BETA * n) for a, b, n in gates], sorted(arms), h_draws, seed)
    bases = [baseline_groups(mass, gates, arms, labels, identity, inner, outer, local) for outer in range(2)]
    baseline = [case["largest"] for case in old]
    baseline_var = [case["variance"] for case in old]

    inputs = [SEPARATOR["encode"](terminal_row(raw, direct, book[-1]), 0, 0) for book in bases]
    detail, indices = [], []
    for rep, ids in enumerate(samples):
        entry = {"h_edges": len(ids), "merges": [], "changed": [], "terminal_fallback": [],
                 "largest": list(baseline), "fresh_var": [0., 0.]}
        detail.append(entry)
        for outer in range(2):
            stars, merges = augmented_stars(bases[outer], ids, gates)
            entry["merges"].append(merges)
            if stars is None:
                continue
            key = WARM["seed_for"](f"passive-loop/residual/1/{(identity,inner,rep,outer)}")
            inputs.append(SEPARATOR["encode"](terminal_row(raw, direct, stars), seed_draws, key))
            indices.append((rep, outer))
    checked = SEPARATOR["solve"](thermal, inputs)
    largest_graph_check = 0.
    for ref, values in zip(old, checked[:2], strict=True):
        if len(values) != 72:
            raise ValueError("recreated old residual solver did not fit")
        largest_graph_check = max(largest_graph_check, OUTER["verify_responses"](values[1:65], ref["values"]))
    for (rep, outer), values in zip(indices, checked[2:], strict=True):
        got = decode_trial(values, seed_draws)
        if got is None:
            # A fixed width guard in the seed solver. The old B graph is the floor.
            detail[rep]["terminal_fallback"].append(outer)
            continue
        detail[rep]["largest"][outer], detail[rep]["fresh_var"][outer] = got
        detail[rep]["changed"].append(outer)
    for entry in detail:
        entry["increment"] = mean(a-b for a, b in zip(entry["largest"], baseline, strict=True))
    old_usage = [sum(outer in item["changed"] for item in detail) / h_draws for outer in range(2)]
    fresh_mc = sum(sum(item["fresh_var"]) for item in detail) / (4 * h_draws**2)
    blend_mc = variance([item["increment"] for item in detail]) / h_draws
    h_var = max(0., blend_mc - fresh_mc)
    delta_var = h_var + fresh_mc + sum(var * portion**2 for var, portion in zip(baseline_var, old_usage, strict=True)) / 4
    hybrid_var = h_var + fresh_mc + sum(var * (1 - portion)**2
                                       for var, portion in zip(baseline_var, old_usage, strict=True)) / 4
    return {
        **counts, "seconds": monotonic() - start, "old_check_abs_max": largest_graph_check,
        "legacy": mean(baseline), "increment": mean(item["increment"] for item in detail),
        "delta_var": delta_var, "current_var": hybrid_var, "h_var": h_var, "fresh_seed_var": fresh_mc,
        "pure_seed_fallbacks": sum(len(item["terminal_fallback"]) for item in detail), "draws": detail,
    }


def collect(pure, thermal, complete_dir, chain, reference, h_draws, seed_draws, pilot=False):
    start = monotonic()
    name = f"free-{SIDE}-{chain}.jsonl.gz"
    pending = {(row["sample"], row["inner"]): row for row in reference if row["chain"] == chain and row["status"] != "exact"}
    old = WARM["legacy_rows"](thermal, SIDE, chain, 32, OLD_DRAWS)
    rows = []
    with (gzip.open(complete_dir / name, "rt") as complete, gzip.open(BASE["DATA"] / name, "rt") as inner,
          gzip.open(FUSION["LEGACY"]["DATA"] / name, "rt") as capped):
        for frame in zip(complete, inner, capped, strict=True):
            full, original, cap = map(json.loads, frame)
            identity = tuple(original[k] for k in ("side", "chain", "sample"))
            if any(tuple(record[k] for k in ("side", "chain", "sample")) != identity for record in (full, cap)):
                raise ValueError("the full and cold reports do not align")
            sample = identity[-1]
            for i in range(2):
                key = (sample, i)
                if key not in pending:
                    continue
                previous = pending.pop(key)
                shadow = [old[sample, i, j] for j in range(2)]
                value = analyze_one(pure, thermal, original, full["shadows"][i], cap["shadows"][i], i, identity,
                                    shadow, h_draws, seed_draws)
                if not math.isclose(value["legacy"], previous["old_largest"], rel_tol=1e-12):
                    raise ValueError("recomputed legacy seed sampler differs from the outer-response baseline")
                rows.append({"side": SIDE, "chain": chain, "sample": sample, "inner": i, **value})
                if pilot:
                    return rows
            if not pending:
                break
    if pending:
        raise ValueError("some of the frozen fallbacks lacked a graph")
    print(f"L={SIDE} chain={chain}: {len(rows)} fallback geometries, {monotonic()-start:.1f}s", flush=True)
    return rows


def summary(rows, reference):
    changes = {(r["chain"], r["sample"], r["inner"]): r for r in rows}
    full = []
    for row in reference:
        i = (row["chain"], row["sample"], row["inner"])
        if (i in changes) != (row["status"] != "exact"):
            raise ValueError("updated cases do not match the frozen fallback mask")
        gain = changes[i]["increment"] if i in changes else 0.
        full.append({"chain": row["chain"], "previous": row["hybrid"], "old": row["old_largest"],
                     "revised": row["hybrid"] + gain, "increment": gain, "gain_old": row["hybrid"] + gain - row["old_largest"],
                     "revised_conditional_var": changes[i]["current_var"] if i in changes else row["hybrid_var"],
                     "increment_conditional_var": changes[i]["delta_var"] if i in changes else 0.})
    fields = ("old", "previous", "revised", "increment", "gain_old")
    chains = {field: [mean(row[field] for row in full if row["chain"] == c) for c in range(4)] for field in fields}
    denom = [64 * SEPARATOR["full_native"](64, chain) for chain in range(4)]
    per_ratio = {field: SEPARATOR["estimate"](values, denom, paired=False) for field, values in chains.items()}
    res = {
        "raw_chain_means": chains, "per_64_free_grandchildren": per_ratio,
        "target": 2**-1.5, "excess": {"mean": per_ratio["revised"]["mean"] - 2**-1.5, "se": per_ratio["revised"]["se"]},
        "thermal_preparation": {k: sum(row[k] for row in rows) for k in LOOP_STATS if k != "maximum_solved_width"},
        "max_solved_width": max(row["maximum_solved_width"] for row in rows),
        "max_old_graph_check_abs_error": max(row["old_check_abs_max"] for row in rows),
        "terminal_fallbacks": sum(row["pure_seed_fallbacks"] for row in rows),
        "conditional_mc": {
            kind: math.sqrt(sum(row[f"{kind}_conditional_var"] for row in full)) / len(full) / mean(denom)
            for kind in ("increment", "revised")
        },
        "mean_h_edges": mean(f["h_edges"] for row in rows for f in row["draws"]),
        "unchanged_evaluations": sum(2-len(f["changed"]) for row in rows for f in row["draws"]),
    }
    return res


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--h-draws", type=int, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--pilot", action="store_true")
    args = parser.parse_args()
    if args.workers < 1 or args.h_draws < 2:
        parser.error("use at least two H draws and one worker")
    reference = []
    with gzip.open(HERE / "warm-partition-rows.jsonl.gz", "rt") as source:
        for line in source:
            row = json.loads(line)
            if row["side"] == SIDE:
                reference.append(row)
    if len(reference) != 256 or sum(row["status"] != "exact" for row in reference) != 75:
        raise ValueError("frozen L256 warm/fallback full prefix must have 181/75 graphs")
    path = OUTER["CORE"]["files"]()[SIDE, 0].parent
    start = monotonic()
    all_rows = []
    with TemporaryDirectory(prefix="passive-loop-") as directory:
        pure, thermal = Path(directory) / "pure", Path(directory) / "thermal"
        for binary, source in ((pure, "passive-loop.cpp"), (thermal, "separator-spin.cpp")):
            subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", HERE / source,
                            "-o", binary], check=True)
        check_small(pure)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            jobs = [pool.submit(collect, pure, thermal, path, chain, reference,
                                args.h_draws, OLD_DRAWS, args.pilot) for chain in ([0] if args.pilot else range(4))]
            for job in as_completed(jobs):
                all_rows.extend(job.result())
    if args.pilot:
        print(json.dumps(all_rows, indent=2), flush=True)
        return
    all_rows.sort(key=lambda r: (r["chain"], r["sample"], r["inner"]))
    if len(all_rows) != 75:
        raise ValueError("the probe must include every chosen fallback")
    stats = summary(all_rows, reference)
    stats.update({"h_draws": args.h_draws, "thermal_seed_draws": OLD_DRAWS,
                  "warm_unchanged": 181, "fallback_geometries": 75, "seconds": monotonic() - start})
    (HERE / "passive-loop-result.json").write_text(json.dumps(stats, indent=2) + "\n")
    with ((HERE / "passive-loop-rows.jsonl.gz").open("wb") as target,
          gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed):
        for row in all_rows:
            compressed.write((json.dumps(row, separators=(",", ":")) + "\n").encode())
    print(json.dumps(stats, indent=2), flush=True)


if __name__ == "__main__":
    main()

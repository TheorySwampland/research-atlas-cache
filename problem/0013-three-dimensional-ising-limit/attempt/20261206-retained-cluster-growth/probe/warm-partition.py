"""Reveal thermal FK partitions on archived full outer-seam geometries."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from hashlib import sha256
from itertools import islice, product
import json
import math
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
OUTER = runpy.run_path(str(HERE / "outer-response.py"))
SEPARATOR = OUTER["SEPARATOR"]
BASE = OUTER["BASE"]
VARIANT = "fused-all"
SIZES = (64, 128, 256)
WARM_FIELDS = ("reachable", "retained", "retained_edges", "width", "table_bytes", "sampling_width", "prep_seconds",
               "sample_seconds", "excess", "excess_var", "anchor_sample", "anchor_sample_var", "direct_max", "direct_max_var")
INTEGERS = set(WARM_FIELDS[:6])


def seed_for(text):
    return int.from_bytes(sha256(text.encode()).digest()[:8], "big")


def solve_warm(binary, model, draws, seed, anchor, order):
    prefix = f"{draws} {seed} {anchor} {order} "
    run = subprocess.run([binary], input=prefix + OUTER["encode"](model), text=True, capture_output=True)
    if run.returncode:
        raise RuntimeError(f"warm FK partition solver failed: {run.stderr.strip()}")
    parts = run.stdout.split()
    if len(parts) != len(WARM_FIELDS) + model["seeds"]:
        raise ValueError("unexpected warm partition solver output")
    fields = {key: (int(value) if key in INTEGERS else float(value))
              for key, value in zip(WARM_FIELDS, parts[:len(WARM_FIELDS)], strict=True)}
    fields["response"] = [float(x) for x in parts[len(WARM_FIELDS):]]
    fields["largest"] = fields["response"][anchor] + fields["excess"]
    if fields["excess"] < 0 or fields["excess_var"] < 0 or fields["anchor_sample_var"] < 0:
        raise ValueError("invalid nonnegative warm partition quantity")
    return fields


def enumerate_small(model):
    # Expand the small compressed stars, then enumerate physical FK states directly.
    seeds = model["seeds"]
    masses = list(model["mass"])
    bonds = list(model["edges"])
    for arms, copies, mass in model["stars"]:
        for _ in range(copies):
            i = len(masses)
            masses.append(mass / copies)
            bonds.extend((j, i, strength, 0.) for j, strength in arms)
    n = len(masses)
    normalizer = total = 0.
    weights = [0.] * seeds
    for states in product((False, True), repeat=len(bonds)):
        parent = list(range(n))

        def root(i):
            while parent[i] != i:
                i = parent[i]
            return i

        bond_weight = 1.
        for (a, b, j, _), opened in zip(bonds, states, strict=True):
            if opened:
                bond_weight *= math.expm1(2 * j)
                parent[root(a)] = root(b)
        components = defaultdict(float)
        for i, mass in enumerate(masses):
            components[root(i)] += mass
        density = bond_weight * 2**len(components)
        normalizer += density
        total += density * max(components[root(i)] for i in range(seeds))
        for i in range(seeds):
            weights[i] += density * components[root(i)]
    return [value / normalizer for value in weights], total / normalizer


def check_small(binary):
    model = {"seeds": 3, "mass": [10., 9., 8., 25., 15., 11., 8.],
             "edges": [(0, 3, .2, 0.), (1, 3, .45, 0.), (1, 4, .8, 0.),
                       (2, 3, .5, 0.), (3, 5, .4, 0.), (5, 6, .7, 0.)],
             "stars": [([(0, .7), (1, .35), (2, .5)], 1, 9.5), ([(2, .6)], 2, 12.)]}
    want_response, want_largest = enumerate_small(model)
    anchor = max(range(model["seeds"]), key=want_response.__getitem__)
    c = solve_warm(binary, model, 20000, 18465404531346, anchor, 0)
    OUTER["verify_responses"](c["response"], want_response)
    if (c["retained"] != 4 or abs(c["largest"] - want_largest) > 5 * math.sqrt(c["excess_var"])
            or abs(c["anchor_sample"] - want_response[anchor]) > 5 * math.sqrt(c["anchor_sample_var"])):
        raise ValueError("small full FK enumeration does not match backward-plus-ES simulation")


def legacy_rows(binary, side, chain, frames, draws):
    name = f"free-{side}-{chain}.jsonl.gz"
    packed, identities = [], []
    with gzip.open(HERE / "seam-fusion-factors" / name, "rt") as source:
        for line in source:
            row = json.loads(line)
            if row["sample"] >= frames:
                break
            if row["variant"] != VARIANT:
                continue
            key = tuple(row[k] for k in ("side", "chain", "sample", "variant", "inner", "outer"))
            seed = seed_for(f"fk-separator/1/{key}")
            packed.append(SEPARATOR["encode"](row, draws, seed))
            identities.append((row["sample"], row["inner"], row["outer"]))
    solved = SEPARATOR["solve"](binary, packed)
    groups = {}
    for key, output in zip(identities, solved, strict=True):
        if len(output) != 72:
            raise ValueError("old exact-sampling output is incomplete")
        values = output[1:65]
        s, ss, sampled = output[-7:-4]
        groups[key] = {"values": values, "best": max(values), "largest": max(values) + s / draws,
                       "sampled_anchor": sampled / draws, "variance": max(0., ss - s*s/draws) / (draws * (draws - 1))}
    if set(groups) != set(product(range(frames), range(2), range(2))) or len(identities) != 4 * frames:
        raise ValueError("the old two-outer archive prefix is not complete")
    return groups


def read_warm_archive(side, chain, frames):
    filename = "outer-response-hybrid-rows.jsonl.gz" if side == 256 else "outer-response-expanded-rows.jsonl.gz"
    rows = {}
    with gzip.open(HERE / filename, "rt") as source:
        for line in source:
            row = json.loads(line)
            if (row["side"], row["chain"]) != (side, chain) or row["sample"] >= frames:
                continue
            rows[row["sample"], row["inner"]] = row
    if set(rows) != set(product(range(frames), range(2))):
        raise ValueError(f"the frozen warm admission map is incomplete at {side=} {chain=}")
    return rows


def verify_warm(answer, forecast):
    if answer["width"] != forecast["width"] or answer["table_bytes"] != forecast["table_bytes_bound"]:
        raise ValueError("geometry or frozen elimination order changed since exact anchor calculation")
    reference, estimate = forecast["response"], answer["response"]
    # Different scopes in the pendant-restricted elimination can change the
    # rounding of very large log partition values; the absolute errors are saved.
    if any(not math.isclose(a, b, rel_tol=3e-7, abs_tol=1e-5) for a, b in zip(reference, estimate, strict=True)):
        raise ValueError("unpeeled and peeled exact anchor responses disagree")
    return max(abs(a-b) for a, b in zip(reference, estimate, strict=True))


def collect(warm, cold, path, side, chain, frames, draws, old_draws):
    start = monotonic()
    old = legacy_rows(cold, side, chain, frames, old_draws)
    forecast = read_warm_archive(side, chain, frames)
    rows = []
    name = f"free-{side}-{chain}.jsonl.gz"
    with (gzip.open(path, "rt") as physical, gzip.open(BASE["DATA"] / name, "rt") as inner):
        for sample, (one, two) in enumerate(zip(islice(physical, frames), islice(inner, frames), strict=True)):
            complete, original = map(json.loads, (one, two))
            if any((r["side"], r["chain"], r["sample"]) != (side, chain, sample) for r in (complete, original)):
                raise ValueError(f"unaligned full outgoing geometry at {side=} {chain=} {sample=}")
            for rep, shadow in enumerate(complete["shadows"]):
                shape = forecast[(sample, rep)]
                shadows = [old[sample, rep, outer] for outer in range(2)]
                baseline = mean(row["largest"] for row in shadows)
                baseline_var = sum(row["variance"] for row in shadows) / 4
                row = {"side": side, "chain": chain, "sample": sample, "inner": rep, "status": shape["status"],
                       "old_fixed": mean(case["best"] for case in shadows), "old_largest": baseline, "old_var": baseline_var}
                if shape["status"] == "exact":
                    anchor = shape["warm_anchor"]
                    hash_id = seed_for(f"warm-partition/1/{(side,chain,sample,rep)}")
                    result = solve_warm(warm, OUTER["warm_model"](original, shadow, rep),
                                        draws, hash_id, anchor, shape["order"])
                    discrepancy = verify_warm(result, shape)
                    anchored = result.pop("response")[anchor]
                    row.update(result)
                    row.update({"anchor": anchor, "warm_fixed": anchored, "pair_exact_fixed": anchored - mean(
                        case["values"][anchor] for case in shadows),
                        "anchor_residual": result["anchor_sample"] - anchored,
                        "max_anchor_validation_error": discrepancy, "hybrid": result["largest"],
                        "hybrid_var": result["excess_var"], "delta_var": result["excess_var"] + baseline_var})
                else:
                    if side != 256 or shape["status"] not in ("width", "memory"):
                        raise ValueError("unfrozen fallback encountered")
                    row.update({"hybrid": baseline, "hybrid_var": baseline_var, "delta_var": 0.})
                row["delta"] = row["hybrid"] - baseline
                rows.append(row)
        if len(rows) != 2 * frames:
            raise ValueError("warm FK partition input prefix is incomplete")
    print(f"L={side} chain={chain}: {dict(Counter(row['status'] for row in rows))} in {monotonic()-start:.1f}s", flush=True)
    return rows


def summarize(side, rows):
    r = {"counts": dict(Counter(row["status"] for row in rows)), "raw_chain_means": {}}
    fields = ("old_fixed", "old_largest", "hybrid", "delta")
    estimate = SEPARATOR["estimate"]
    for key in fields:
        r["raw_chain_means"][key] = [mean(row[key] for row in rows if row["chain"] == c) for c in range(4)]
    norm = [side**2.25] * 4
    r["per_L9over4"] = {key: estimate(r["raw_chain_means"][key], norm, paired=True) for key in fields}
    if side >= 128:
        denominator = [64 * SEPARATOR["full_native"](side // 4, chain) for chain in range(4)]
        r["per_64_free_grandchildren"] = {
            key: estimate(r["raw_chain_means"][key], denominator, paired=False) for key in fields
        }
    accepted = [row for row in rows if row["status"] == "exact"]
    r["accepted_validation"] = {
        "max_anchor_deviation": max(row["max_anchor_validation_error"] for row in accepted),
        "mean_anchor_sampling_residual": mean(row["anchor_residual"] for row in accepted),
        "anchor_sampling_se": math.sqrt(sum(row["anchor_sample_var"] for row in accepted)) / len(accepted),
        "same_seed_warm_minus_shadow_mean": mean(row["pair_exact_fixed"] for row in accepted),
    }
    r["conditional_mc_se"] = {
        key: {"raw": math.sqrt(sum(row[variance] for row in rows)) / len(rows),
              "per_L9over4": math.sqrt(sum(row[variance] for row in rows)) / len(rows) / norm[0]}
        for key, variance in (("old_largest", "old_var"), ("hybrid", "hybrid_var"), ("delta", "delta_var"))
    }
    if side >= 128:
        for entry in r["conditional_mc_se"].values():
            entry["per_64_free_grandchildren"] = entry["raw"] / mean(denominator)
    r["retained_vertices_range"] = [min(row["retained"] for row in accepted), max(row["retained"] for row in accepted)]
    r["sampling_width_range"] = [min(row["sampling_width"] for row in accepted), max(row["sampling_width"] for row in accepted)]
    r["mean_prep_seconds"] = mean(row["prep_seconds"] for row in accepted)
    r["mean_sample_seconds"] = mean(row["sample_seconds"] for row in accepted)
    return r


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=SIZES, default=SIZES)
    parser.add_argument("--draws", type=int)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--pilot", action="store_true")
    args = parser.parse_args()
    if args.draws is None or args.draws < 2 or args.workers < 1 or len(set(args.sides)) != len(args.sides):
        parser.error("supply a fixed draw count of at least two and distinct sides")
    begin = monotonic()
    paths = OUTER["CORE"]["files"]()
    original = json.loads((HERE / "separator-spin-result.json").read_text())
    old_draws = original["draws_per_graph"]
    frames = 1 if args.pilot else 32
    chains = [0] if args.pilot else range(4)
    raw = defaultdict(list)
    summaries = {}
    with TemporaryDirectory(prefix="warm-partition-") as scratch:
        full, legacy = Path(scratch) / "warm", Path(scratch) / "cold"
        for binary, source in ((full, "warm-partition.cpp"), (legacy, "separator-spin.cpp")):
            subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", HERE / source,
                            "-o", binary], check=True)
        check_small(full)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            futures = [pool.submit(collect, full, legacy, paths[side, chain], side, chain, frames,
                                   args.draws, old_draws) for side in args.sides for chain in chains]
            for future in as_completed(futures):
                values = future.result()
                side = values[0]["side"]
                raw[side].extend(values)
                if not args.pilot and len(raw[side]) == 256:
                    r = summaries[side] = summarize(side, raw[side])
                    target = original["sizes"][str(side)]["variants"][VARIANT]["largest"]["per_L9over4"]
                    if any(not math.isclose(r["per_L9over4"]["old_largest"][k], target[k], rel_tol=1e-12)
                           for k in ("mean", "se")):
                        raise ValueError(f"legacy 512-draw benchmark was not reproduced at L={side}")
                    norm = "per_L9over4" if side == 64 else "per_64_free_grandchildren"
                    print(f"L={side}: {r[norm]} / {r['conditional_mc_se']}", flush=True)
    if args.pilot:
        for side in args.sides:
            for row in raw[side]:
                print(json.dumps(row, indent=2), flush=True)
        return
    output = {"warm_draws": args.draws, "old_draws": old_draws, "seconds": monotonic() - begin, "sizes": {}}
    for side in args.sides:
        rows = raw[side]
        rows.sort(key=lambda row: (row["chain"], row["sample"], row["inner"]))
        if len(rows) != 256 or (side == 256 and sum(row["status"] == "exact" for row in rows) != 181):
            raise ValueError("the frozen full-sample warm/fallback coverage changed")
        output["sizes"][side] = summaries[side]
    stem = "warm-partition" if set(args.sides) == set(SIZES) else "warm-partition-" + "-".join(map(str, args.sides))
    (HERE / f"{stem}-result.json").write_text(json.dumps(output, indent=2) + "\n")
    with ((HERE / f"{stem}-rows.jsonl.gz").open("wb") as target,
          gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as gzip_file):
        for side in args.sides:
            for row in raw[side]:
                gzip_file.write((json.dumps(row, separators=(",", ":")) + "\n").encode())


if __name__ == "__main__":
    main()

"""Pair the full heated physical-mass readout with the seam return rank."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from itertools import islice, product
import json
from math import ldexp, sqrt
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean, variance
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
REGION = runpy.run_path(str(HERE / "region-rank.py"))
WARM, OUTER = REGION["WARM"], REGION["OUTER"]
DRAWS, FRAMES, SIZES = (REGION[k] for k in ("DRAWS", "FRAMES", "SIZES"))
CAPS = (0, 2, 4, 6)
DRAW_FIELDS = ("rank", "mass", "winner_h_gate_mass", "fixed_anchor_mass")
IDENTITY_FIELDS = ("side", "chain", "sample", "inner")


def rows_by_identity(name):
    with gzip.open(HERE / name, "rt") as source:
        rows = [r for r in map(json.loads, source) if r["sample"] < FRAMES]
    result = {REGION["identity"](r): r for r in rows}
    if len(result) != len(rows):
        raise ValueError(f"duplicate geometry in {name}")
    return result


def draw_rows(binary, model, inside, ports, order, anchor, count, seed, pendant_seed, previous=None):
    head, body = OUTER["encode"](model).split("\n", 1)
    prefix = f"{count} {seed} {pendant_seed} {anchor} {order} {len(ports)} {len(inside)} {head}\n"
    prefix += " ".join(map(str, ports)) + "\n" + " ".join(map(str, inside)) + "\n"
    run = subprocess.run([binary], input=prefix + body, text=True, capture_output=True, check=False)
    if run.returncode:
        raise RuntimeError(f"physical rank sampler failed: {run.stderr.strip()}")
    header, *lines = run.stdout.splitlines()
    width, table, sampling_width, *response = header.split()
    nseed = model["seeds"]
    if len(response) != nseed or len(lines) != count:
        raise ValueError("physical rank sampler returned an incomplete result")
    result = {"width": int(width), "table_bytes": int(table), "sampling_width": int(sampling_width),
              "response": list(map(float, response))}
    draws = []
    rank_pos = REGION["DRAW_FIELDS"].index("rank")
    seed_pos = REGION["DRAW_FIELDS"].index("seed_largest")
    max_h = sum(model["mass"][v] for v in inside)
    for index, line in enumerate(lines):
        rank, mass, h_mass, fixed, *labels = line.split()
        rank, mass, h_mass, fixed = int(rank), float(mass), int(float(h_mass)), float(fixed)
        if len(labels) != 2 * nseed or not (0 <= rank < len(ports) and 0 <= h_mass <= min(mass, max_h)
                                            and 0 < fixed <= mass):
            raise ValueError("invalid split rank or physical mass")
        if previous is not None:
            fields, h, k = previous[index]
            if rank != fields[rank_pos] or list(map(int, labels)) != h + k or mass < fields[seed_pos]:
                raise ValueError("physical and seed-only FK realizations differ")
        draws.append((rank, mass, h_mass, fixed))
    return result, draws


def check_small(binary):
    # Region H includes a retained three-arm gate and a peeled one-arm gate.
    # Region K includes another peeled gate and both kinds of compressed stars.
    model = {"seeds": 3, "mass": [11, 9, 8, 7, 6, 5],
             "edges": [(0, 3, .32, 0.), (1, 3, .52, 0.), (2, 3, .71, 0.), (0, 1, .28, 0.),
                       (3, 4, .55, 0.), (1, 5, .21, 0.)],
             "stars": [([(1, .24)], 2, 7), ([(0, .25), (2, .68)], 1, 3.5)]}
    result, draws = draw_rows(binary, model, [3, 4], [0, 1, 2], 0, 0, 16384, 904118, 1073928)
    exact, largest = WARM["enumerate_small"](model)
    OUTER["verify_responses"](result["response"], exact)
    for col, target in ((1, largest), (3, exact[0])):
        values = [d[col] for d in draws]
        if abs(mean(values) - target) > 6 * sqrt(variance(values) / len(values)):
            raise ValueError("small complete physical mass failed the FK enumeration check")


def collect(binary, path, side, chain, previous, thermal, validation):
    output = []
    with (gzip.open(path, "rt") as physical, gzip.open(OUTER["BASE"]["DATA"] / path.name, "rt") as inside):
        for sample, (a, b) in enumerate(zip(islice(physical, FRAMES), islice(inside, FRAMES), strict=True)):
            complete, original = map(json.loads, (a, b))
            if any(tuple(r[k] for k in IDENTITY_FIELDS[:3]) != (side, chain, sample) for r in (complete, original)):
                raise ValueError("physical sample identity changed")
            for rep, shadow in enumerate(complete["shadows"]):
                ident = side, chain, sample, rep
                old = previous[ident]
                reference = thermal[ident]
                model, selected, ports = REGION["physical_region"](shadow, original, rep, old["geometry"])
                if ports != old["ports_by_seed_mass"] or model["mass"][:model["seeds"]] != old["seed_mass"]:
                    raise ValueError("frozen region changed")
                seed = old["rng"]
                pendant_seed = WARM["seed_for"](f"physical-rank-pendants/1/{ident}")
                anchor = reference["warm_anchor"]
                result, draws = draw_rows(binary, model, selected, ports, reference["order"], anchor,
                                          DRAWS, seed, pendant_seed, old["draws"])
                error = WARM["verify_warm"](result, reference)
                fixed = result.pop("response")[anchor]
                benchmark = validation[ident]
                if benchmark["status"] != "exact":
                    benchmark = None
                output.append({**dict(zip(IDENTITY_FIELDS, ident, strict=True)), "sampler": result,
                               "anchor": anchor, "anchor_exact": fixed, "anchor_max_error": error,
                               "m0": max(old["seed_mass"]),
                               "core_rng": seed, "pendant_rng": pendant_seed, "draws": draws,
                               "previous_warm": ({key: benchmark[key] for key in ("direct_max", "direct_max_var",
                                                   "largest", "excess_var")} if benchmark else None)})
    if len(output) != FRAMES * 2:
        raise ValueError("incomplete physical rank prefix")
    print(f"L={side} chain={chain}: {len(output)} complete physical geometries", flush=True)
    return output


def linear_var(values):
    return variance(values) / len(values)


def summarize(side, rows):
    scale = side**2.25
    chain_counts = [sum(r["chain"] == chain for r in rows) for chain in range(4)]
    if chain_counts != [FRAMES * 2] * 4:
        raise ValueError("physical rank summary requires the complete four-chain prefix")
    full = mean(mean(d[1] for d in row["draws"]) for row in rows)

    def estimate(numer, scale=1., denom=None, influence=None):
        def chain_means(fun):
            return [mean(fun(r) for r in rows if r["chain"] == i) for i in range(4)]
        numerator = chain_means(numer)
        denominator = chain_means(denom) if denom else [scale] * 4
        estimate = OUTER["SEPARATOR"]["estimate"](numerator, denominator, True)
        if influence:
            estimate["conditional_mc_se"] = sqrt(sum(linear_var(influence(r, estimate["mean"])) for r in rows)
                                                    ) / (len(rows) * mean(denominator))
        return estimate

    def column(row, idx):
        return [d[idx] for d in row["draws"]]

    def mass(row):
        return mean(column(row, 1))

    def audit(r):
        return [d[3] - r["anchor_exact"] for d in r["draws"]]

    checks = [r for r in rows if r["previous_warm"]]
    comparisons = [(mean(d[1] - d[3] for d in r["draws"]) + r["anchor_exact"],
                    linear_var([d[1] - d[3] for d in r["draws"]]),
                    r["previous_warm"]["largest"], r["previous_warm"]["excess_var"]) for r in checks]
    control_comparison = {"n": len(comparisons),
                          "difference": mean(a-c for a, _, c, _ in comparisons) / scale,
                          "conditional_mc_se": sqrt(sum(b+d for _, b, _, d in comparisons)) / (scale * len(comparisons))}
    results = {"graphs": len(rows), "draws": len(rows) * DRAWS,
               "physical_mass": estimate(mass, scale, influence=lambda r, _: column(r, 1)),
               "winner_h_gate_mass": estimate(lambda r: mean(column(r, 2)), scale,
                                                influence=lambda r, _: column(r, 2)),
               "anchor_residual": estimate(lambda r: mean(audit(r)), scale, influence=lambda r, _: audit(r)),
               "existing_warm_controlled_comparison": control_comparison,
               "max_anchor_error": max(r["anchor_max_error"] for r in rows), "caps": {}}
    for cap in CAPS:
        def weights(row):
            return [ldexp(1., -max(0, rank-cap)) for rank in column(row, 0)]

        def removed(row):
            return [(1-h)*y for h, y in zip(weights(row), column(row, 1), strict=True)]

        def contrast(row):
            h, y = weights(row), column(row, 1)
            return mean(y) - mean(w*m for w, m in zip(h, y, strict=True)) / mean(h)

        results["caps"][cap] = {
            "tail_probability": estimate(lambda r: mean(i > cap for i in column(r, 0))),
            "removed_per_L9over4": estimate(lambda r: mean(removed(r)), scale,
                                            influence=lambda r, _: removed(r)),
            "removed_fraction": estimate(lambda r: mean(removed(r)), denom=mass, influence=lambda r, b:
                                          [a-b*y for a, y in zip(removed(r), column(r, 1), strict=True)]),
            "self_normalized_contrast_fraction": estimate(contrast, denom=mass),
        }
    if full <= 0:
        raise ValueError("missing physical mass")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    previous = rows_by_identity("region-rank-rows.jsonl.gz")
    thermal = rows_by_identity("outer-response-rows.jsonl.gz")
    validation = rows_by_identity("warm-partition-rows.jsonl.gz")
    expected = set(product(SIZES, range(4), range(FRAMES), range(2)))
    if any(set(x) != expected for x in (previous, thermal, validation)):
        raise ValueError("input rows do not share the frozen geometry prefix")
    paths = OUTER["CORE"]["files"]()
    by_size = defaultdict(list)
    with TemporaryDirectory(prefix="physical-rank-") as scratch:
        tmp = Path(scratch)
        binary = tmp / "physical-rank"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "physical-rank.cpp", "-o", binary], check=True)
        check_small(binary)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            futures = [pool.submit(collect, binary, paths[side, chain], side, chain, previous, thermal, validation)
                       for side in SIZES for chain in range(4)]
            for future in as_completed(futures):
                rows = future.result()
                side = rows[0]["side"]
                by_size[side].extend(rows)
    all_rows = sorted((r for rows in by_size.values() for r in rows), key=REGION["identity"])
    if len(all_rows) != len(expected) or {REGION["identity"](r) for r in all_rows} != expected:
        raise ValueError("physical rank output has holes")
    with gzip.open(HERE / "physical-rank-rows.jsonl.gz", "wt", compresslevel=6) as out:
        for row in all_rows:
            out.write(json.dumps(row, separators=(",", ":")) + "\n")
    summary = {"draws_per_geometry": DRAWS, "frames_per_chain": FRAMES, "draw_fields": DRAW_FIELDS,
               "summary": {str(side): summarize(side, by_size[side]) for side in SIZES}}
    (HERE / "physical-rank-result.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()

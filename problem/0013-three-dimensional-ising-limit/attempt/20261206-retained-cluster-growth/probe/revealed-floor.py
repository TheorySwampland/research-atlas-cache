"""Reveal distinguishable gate masses under the archived independent outer law."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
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
LOOP = runpy.run_path(str(HERE / "passive-loop.py"))
WARM, OUTER, FACTORS, FUSION, BASE, BETA = (LOOP[key] for key in ("WARM", "OUTER", "FACTORS", "FUSION", "BASE", "BETA"))
SEPARATOR = WARM["SEPARATOR"]
SIDE, SEEDS, DRAWS = 128, FUSION["SEEDS"], 512
MEASURES = ("old", "revealed", "full", "mass_revelation", "thermal_law", "total")


def individual_model(seed_mass, direct, local, grouped, reports):
    edges = [(a, b, edge.strength / 2, 0.) for (a, b), edge in sorted(direct.items())]
    if any(edge.bonus for edge in direct.values()):
        raise ValueError("a physical seed edge already has a compressed mass mark")
    residual = [([(seed, BETA * n) for seed, n in arms], copies, mass)
                for arms, (copies, mass) in sorted(local.items())]
    groups = []
    profiles = defaultdict(list)
    for gate, counts in sorted(reports.items()):
        incidence = tuple(sorted(counts.items()))
        if not incidence:
            continue
        weight = grouped[gate]
        if weight <= 0:
            raise ValueError("a distinguishable gate group has no physical mass")
        profiles[incidence].append(weight)
        groups.append(([(seed, BETA * n) for seed, n in incidence], 1, weight))
    model = {"seeds": len(seed_mass), "mass": seed_mass, "edges": edges, "stars": residual + groups}
    return model, {
        "gate_groups": len(groups), "gate_mass": sum(star[2] for star in groups),
        "pendant_gates": sum(len(star[0]) == 1 for star in groups),
        "degree_two_gates": sum(len(star[0]) == 2 for star in groups),
        "gates_in_unequal_mass_profiles": sum(len(values) for values in profiles.values() if min(values) < max(values)),
    }


def exact_graph_check(seed_mass, direct, joined_stars, archived):
    w, edges, factors, base, bonus = FACTORS["reduce"](seed_mass, direct, joined_stars)
    error = 0.

    def check(a, b):
        nonlocal error
        error = max(error, abs(a - b))
        if not math.isclose(a, b, rel_tol=2e-12, abs_tol=2e-10):
            raise ValueError(f"the original B graph changed a numerical entry: {a} versus {b}")

    if seed_mass != archived["raw_seed_mass"]:
        raise ValueError("original seed masses changed")
    for x, y in zip(w, archived["w"], strict=True):
        check(x, y)
    for x, y in zip(base, archived["base"], strict=True):
        check(x, y)
    for x, y in zip(bonus, archived["edge_bonus"], strict=True):
        check(x, y)
    for (a, b, j), (u, v, k) in zip(edges, archived["edges"], strict=True):
        if (a, b) != (u, v):
            raise ValueError("replayed B changed a compressed seed pair")
        check(j, k)

    def profiles(stars):
        return sorted((tuple(tuple(arm) for arm in arms), copies, mass)
                      for arms, copies, mass in stars)

    for (a, c, m), (b, d, n) in zip(profiles(factors), profiles(archived["factors"]), strict=True):
        if c != d or tuple(seed for seed, _ in a) != tuple(seed for seed, _ in b):
            raise ValueError("replayed B changed a compressed star incidence or multiplicity")
        check(m, n)
        for (_, x), (_, y) in zip(a, b, strict=True):
            check(x, y)
    return error


def read_archive(path, chain, frames, keys, variant=False):
    result = {}
    with gzip.open(path, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            if (row["side"], row["chain"]) != (SIDE, chain) or row["sample"] >= frames:
                continue
            if variant and row["variant"] != "fused-all":
                continue
            identity = tuple(row[key] for key in keys)
            if identity in result:
                raise ValueError(f"duplicate archived row at {identity}")
            result[identity] = row
    expected = set(product(range(frames), *(range(2) for _ in keys[1:])))
    if set(result) != expected:
        raise ValueError(f"missing archived rows in {path.name}")
    return result


def check_revelation(binary):
    direct = {(0, 1): BASE["Edge"](2 * BETA)}
    seed_mass = [2, 6]
    local = {((0, 2),): (2, 10)}
    grouped = [3, 19, 5, 28]
    reports = {0: {0: 3, 1: 2}, 1: {0: 3, 1: 2}, 2: {1: 4}, 3: {1: 4}}
    model, diagnostic = individual_model(seed_mass, direct, local, grouped, reports)
    explicit = {"seeds": 2, "mass": seed_mass + grouped, "edges": [(0, 1, BETA, 0.)],
                "stars": [([(0, BETA * 2)], 2, 10)]}
    for j, arms in reports.items():
        explicit["edges"].extend((seed, 2 + j, BETA * n, 0.) for seed, n in arms.items())
    averaged = {**model, "stars": [*model["stars"][:1], ([(0, 3 * BETA), (1, 2 * BETA)], 2, 22),
                                  ([(1, 4 * BETA)], 2, 33)]}
    physical_response, physical_max = WARM["enumerate_small"](explicit)
    same_response, same_max = WARM["enumerate_small"](model)
    mean_response, mean_max = WARM["enumerate_small"](averaged)
    OUTER["verify_responses"](same_response, physical_response)
    OUTER["verify_responses"](mean_response, physical_response)
    if not (diagnostic["gates_in_unequal_mass_profiles"] == 4 and mean_max < same_max
            and math.isclose(same_max, physical_max, rel_tol=1e-12)):
        raise ValueError("equal-profile small model failed the individual-mass check")
    anchor = max(range(len(physical_response)), key=physical_response.__getitem__)
    estimate = WARM["solve_warm"](binary, model, 24000, 2736406518706754, anchor, 0)
    OUTER["verify_responses"](estimate["response"], physical_response)
    if abs(estimate["largest"] - physical_max) > 5 * math.sqrt(estimate["excess_var"]):
        raise ValueError("revealed small-model FK simulation differs from direct enumeration")
    return {"true_max": physical_max, "averaged_max": mean_max,
            "anchored_exact": physical_response[anchor], "simulated_max": estimate["largest"],
            "simulation_se": math.sqrt(estimate["excess_var"])}


def collect(warm, cold, path, chain, frames):
    start = monotonic()
    old = WARM["legacy_rows"](cold, SIDE, chain, frames, DRAWS)
    thermal = read_archive(HERE / "warm-partition-rows.jsonl.gz", chain, frames, ("sample", "inner"))
    archived = read_archive(HERE / "seam-fusion-factors" / path.name, chain, frames,
                            ("sample", "inner", "outer"), variant=True)
    rows = []
    with (gzip.open(path, "rt") as complete,
          gzip.open(BASE["DATA"] / path.name, "rt") as original,
          gzip.open(FUSION["LEGACY"]["DATA"] / path.name, "rt") as capped):
        for sample, lines in enumerate(zip(*(islice(source, frames) for source in (complete, original, capped)),
                                            strict=True)):
            full, source, cap = map(json.loads, lines)
            identity = SIDE, chain, sample
            if any((record["side"], record["chain"], record["sample"]) != identity
                   for record in (full, source, cap)):
                raise ValueError("unpaired complete, capped, or original geometry")
            for inner, (shadow, capped_shadow) in enumerate(zip(full["shadows"], cap["shadows"], strict=True)):
                labels, mass, gates, arms, seed_mass, (direct, local) = LOOP["geometry"](
                    source, shadow, capped_shadow, inner,
                )
                warm_row = thermal[sample, inner]
                if warm_row["status"] != "exact":
                    raise ValueError("the L128 full law is required on all matched rows")
                cases = []
                for outer in range(2):
                    key = sample, inner, outer
                    _, grouped, reports, _, compressed = LOOP["baseline_groups"](
                        mass, gates, arms, labels, identity, inner, outer, local,
                    )
                    graph_error = exact_graph_check(seed_mass, direct, compressed, archived[key])
                    model, diagnostics = individual_model(seed_mass, direct, local, grouped, reports)
                    baseline = old[key]
                    anchor = max(range(SEEDS), key=baseline["values"].__getitem__)
                    draw_seed = WARM["seed_for"](f"revealed-floor/fk/1/{(identity,inner,outer)}")
                    result = WARM["solve_warm"](warm, model, DRAWS, draw_seed, anchor, 0)
                    anchor_error = OUTER["verify_responses"](result["response"], baseline["values"])
                    if not math.isclose(result["response"][anchor], max(result["response"]), abs_tol=1e-8,
                                        rel_tol=1e-12):
                        raise ValueError("the revealed mass readout changed the exact best anchor")
                    cases.append({"outer": outer, "anchor": anchor, "exact_anchor": result["response"][anchor],
                                  "old_largest": baseline["largest"], "old_var": baseline["variance"],
                                  "revealed": result["largest"], "revealed_var": result["excess_var"],
                                  "width": result["sampling_width"], "drawn_anchor": result["anchor_sample"],
                                  "drawn_anchor_var": result["anchor_sample_var"], "anchor_error": anchor_error,
                                  "graph_error": graph_error, **diagnostics})
                original_old = mean(case["old_largest"] for case in cases)
                old_var = sum(case["old_var"] for case in cases) / 4
                if (not math.isclose(original_old, warm_row["old_largest"], rel_tol=1e-13)
                        or not math.isclose(old_var, warm_row["old_var"], rel_tol=1e-13, abs_tol=1e-10)):
                    raise ValueError("recreated original compressed readout did not match archived warm comparison")
                revealed = mean(case["revealed"] for case in cases)
                revealed_var = sum(case["revealed_var"] for case in cases) / 4
                full = warm_row["hybrid"]
                full_var = warm_row["hybrid_var"]
                rows.append({"side": SIDE, "chain": chain, "sample": sample, "inner": inner,
                             "old": original_old, "revealed": revealed, "full": full,
                             "mass_revelation": revealed - original_old, "thermal_law": full - revealed,
                             "total": full - original_old, "old_var": old_var, "revealed_var": revealed_var,
                             "full_var": full_var, "mass_revelation_var": old_var + revealed_var,
                             "thermal_law_var": full_var + revealed_var, "total_var": full_var + old_var,
                             "decomposition_covariance": -revealed_var, "outer": cases})
            if (sample + 1) % 8 == 0 or sample + 1 == frames:
                print(f"L={SIDE} chain={chain}: {sample + 1}/{frames} paired physical frames", flush=True)
    if len(rows) != 2 * frames:
        raise ValueError("L128 paired prefix was incomplete")
    print(f"L={SIDE} chain={chain}: done in {monotonic() - start:.1f}s", flush=True)
    return rows


def summarize(rows, frames, small):
    if {(r["chain"], r["sample"], r["inner"]) for r in rows} != set(product(range(4), range(frames), range(2))):
        raise ValueError("incomplete summary coverage")
    chains = {key: [mean(row[key] for row in rows if row["chain"] == chain) for chain in range(4)]
              for key in MEASURES}
    denominator = [64 * SEPARATOR["full_native"](32, chain) for chain in range(4)]
    geom_scale = [SIDE**2.25] * 4
    draw_se = {key: math.sqrt(sum(r[f"{key}_var"] for r in rows)) / len(rows) for key in MEASURES}
    exact = [case for row in rows for case in row["outer"]]
    sampled_residual = mean(row["drawn_anchor"] - row["exact_anchor"] for row in exact)
    sampled_se = math.sqrt(sum(row["drawn_anchor_var"] for row in exact)) / len(exact)
    cov = sum(r["decomposition_covariance"] for r in rows) / len(rows)**2
    if not math.isclose(draw_se["mass_revelation"]**2 + draw_se["thermal_law"]**2 + 2 * cov,
                        draw_se["total"]**2, rel_tol=1e-12):
        raise ValueError("conditionally shared revealed term failed the covariance audit")
    estimates = {kind: {key: SEPARATOR["estimate"](value, norm, paired=paired) for key, value in chains.items()}
                 for kind, norm, paired in (("per_L9over4", geom_scale, True),
                                            ("per_64_free_grandchildren", denominator, False))}
    if frames == 32:
        archive = json.loads((HERE / "warm-partition-result.json").read_text())["sizes"][str(SIDE)]
        for kind, pairs in estimates.items():
            for key, prior_key in (("old", "old_largest"), ("full", "hybrid"), ("total", "delta")):
                if any(not math.isclose(pairs[key][field], archive[kind][prior_key][field], rel_tol=1e-12)
                       for field in ("mean", "se")):
                    raise ValueError("matched full or old summary changed since warm-partition")
    fraction = SEPARATOR["estimate"](chains["mass_revelation"], chains["total"], paired=True)
    return {"side": SIDE, "frames_per_chain": frames, "inner_graphs": len(rows), "old_outer_graphs": len(exact),
            "draws_per_outer_graph": DRAWS, "small_exact_test": small, "raw_chain_means": chains,
            "free_denominator_chain_means": denominator, **estimates,
            "fraction_from_mass_revelation": fraction,
            "conditional_mc_se": {key: {"raw": se, "per_L9over4": se / geom_scale[0],
                                        "per_64_free_grandchildren": se / mean(denominator)}
                                  for key, se in draw_se.items()},
            "conditional_decomposition_covariance_raw": cov, "max_exact_anchor_error": max(r["anchor_error"] for r in exact),
            "max_old_graph_error": max(r["graph_error"] for r in exact), "max_sampling_width": max(r["width"] for r in exact),
            "anchor_sampling_mean_residual": sampled_residual, "anchor_sampling_conditional_se": sampled_se,
            "gate_group_counts": dict(sum((Counter({key: case[key] for key in (
                "gate_groups", "gate_mass", "pendant_gates", "degree_two_gates", "gates_in_unequal_mass_profiles",
            )}) for case in exact), Counter()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", type=int, choices=(1, 8, 32), default=32)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output", type=Path, default=HERE / "revealed-floor-result")
    args = parser.parse_args()
    start = monotonic()
    paths = OUTER["CORE"]["files"]()
    rows = []
    with TemporaryDirectory(prefix="revealed-floor-") as scratch:
        warm, cold = Path(scratch) / "warm", Path(scratch) / "cold"
        for binary, source in ((warm, "warm-partition.cpp"), (cold, "separator-spin.cpp")):
            subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                            HERE / source, "-o", binary], check=True)
        small = check_revelation(warm)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            jobs = [pool.submit(collect, warm, cold, paths[SIDE, chain], chain, args.frames) for chain in range(4)]
            for job in as_completed(jobs):
                rows.extend(job.result())
    rows.sort(key=lambda row: (row["chain"], row["sample"], row["inner"]))
    report = {**summarize(rows, args.frames, small), "seconds": monotonic() - start}
    args.output.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    with args.output.with_suffix(".jsonl.gz").open("wb") as stream:
        with gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as target:
            for row in rows:
                target.write((json.dumps(row, separators=(",", ":")) + "\n").encode())
    print(json.dumps(report))


if __name__ == "__main__":
    main()

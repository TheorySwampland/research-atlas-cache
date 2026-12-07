"""Align the frozen warm/old partition mixture on the consecutive free-cube scales."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import runpy
from statistics import mean, variance
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
ALIGNED = runpy.run_path(str(HERE / "aligned-growth.py"))
PARTITION = runpy.run_path(str(HERE / "warm-partition.py"))
SEPARATOR = PARTITION["SEPARATOR"]
TARGET = ALIGNED["TARGET"]
estimate = ALIGNED["estimate"]
ratios = ALIGNED["ratios"]
require = ALIGNED["require"]
SIDES = (64, 128, 256)
CHAINS = range(4)
FRAMES = range(32)
INNERS = range(2)


def close(seen, wanted, label):
    require(math.isclose(seen, wanted, rel_tol=3e-12, abs_tol=1e-10), f"{label}: {seen} != {wanted}")


def read_json(path):
    return json.loads(path.read_text())


def read_rows(path, sides):
    result = {}
    with gzip.open(path, "rt") as source:
        for row in map(json.loads, source):
            if row["side"] not in sides:
                continue
            key = tuple(row[field] for field in ("side", "chain", "sample", "inner"))
            require(key not in result, f"duplicate key {key} in {path}")
            result[key] = row
    require(set(result) == set(product(sides, CHAINS, FRAMES, INNERS)), f"incomplete keys in {path}")
    return result


def read_native_extra(side):
    report = read_json(ALIGNED["OLDER"] / "fk-parent-fraction-deep-result.json")
    require((report["format"], report["boundary"], report["beta"]) ==
            ("fk-parent-fraction-deep/1", "free", ALIGNED["BETA"]), "extra native metadata mismatch")
    panel, = (item for item in report["panels"] if item["L"] == side)
    rows = []
    for chain, metadata in zip(CHAINS, panel["chains"], strict=True):
        path = SEPARATOR["RAW"] / f"free-{side}-{chain}.csv"
        with path.open(newline="") as source:
            masses = [int(r["native_a1"]) for r in csv.DictReader(source)]
        require(metadata["L"] == side and metadata["replica"] == chain and len(masses) == metadata["kept"]
                and metadata["seed"] == ALIGNED["seed"](f"fk-parent-fraction-deep/1/{side}/{chain}"),
                f"invalid metadata in {path}")
        graphs = ALIGNED["native_prefix_matches"](side, chain, masses[:32]) if side == 128 else None
        rows.append({"metadata": metadata, "sha256": ALIGNED["digest"](path),
                     "native_full": mean(masses), "native_prefix": mean(masses[:32]), "all_arm_graphs": graphs})
    require(sum(r["metadata"]["kept"] for r in rows) == panel["n"], f"native sample count at L={side}")
    return rows


def read_loop_rows(path, warm):
    loops = {}
    with gzip.open(path, "rt") as source:
        for row in map(json.loads, source):
            key = tuple(row[field] for field in ("side", "chain", "sample", "inner"))
            require(key not in loops, f"duplicate loop key {key}")
            loops[key] = row
    expected = {key for key, row in warm.items() if key[0] == 256 and row["status"] != "exact"}
    require(set(loops) == expected and len(loops) == 75, "loop keys differ from the frozen 75 fallback graphs")
    return loops


def loop_moments(row, loop, old, h_draws, key):
    if loop is None:
        require(row["status"] == "exact", f"missing fallback replacement at {key}")
        return {"value": row["hybrid"], "variance": row["hybrid_var"],
                "cov_old": 0., "cov_warm": row["hybrid_var"], "gain_var": 0.}

    require(row["status"] != "exact" and len(loop["draws"]) == h_draws, f"changed H draw layout at {key}")
    close(loop["legacy"], row["old_largest"], f"loop legacy value {key}")
    baseline = [arm["largest"] for arm in old]
    old_vars = [arm["variance"] for arm in old]
    changed_count = [0, 0]
    fallback_count = 0
    changes, fresh_vars = [], []
    for h in loop["draws"]:
        changed, fallback = set(h["changed"]), set(h["terminal_fallback"])
        require(len(changed) == len(h["changed"]) and len(fallback) == len(h["terminal_fallback"])
                and changed.isdisjoint(fallback) and (changed | fallback) <= {0, 1},
                f"invalid H branches at {key}")
        fallback_count += len(fallback)
        for j in range(2):
            if j in changed:
                changed_count[j] += 1
                require(h["fresh_var"][j] >= 0, f"negative fresh variance at {key}")
            else:
                require(h["largest"][j] == baseline[j] and h["fresh_var"][j] == 0,
                        f"unchanged H branch did not reuse old 512 at {key}")
        change = mean(x-y for x, y in zip(h["largest"], baseline, strict=True))
        close(h["increment"], change, f"H paired increment {key}")
        changes.append(change)
        fresh_vars.append(sum(h["fresh_var"]))
    require(fallback_count == loop["pure_seed_fallbacks"], f"terminal fallback count mismatch at {key}")
    close(loop["increment"], mean(changes), f"nested H mean {key}")
    used_old = [1 - n / h_draws for n in changed_count]
    fresh = math.fsum(fresh_vars) / (4 * h_draws**2)
    h_var = max(0., variance(changes)/h_draws - fresh)
    close(loop["fresh_seed_var"], fresh, f"fresh residual MC {key}")
    close(loop["h_var"], h_var, f"paired H MC {key}")

    # For each old outer shadow, one common random estimate is reused in
    # every unchanged H branch. Its coefficient is the reuse fraction.
    covariance = math.fsum(p * v for p, v in zip(used_old, old_vars, strict=True)) / 4
    revised_var = h_var + fresh + math.fsum(p*p*v for p, v in zip(used_old, old_vars, strict=True)) / 4
    gain_var = h_var + fresh + math.fsum((1-p)**2*v for p, v in zip(used_old, old_vars, strict=True)) / 4
    close(loop["current_var"], revised_var, f"loop value MC {key}")
    close(loop["delta_var"], gain_var, f"loop gain MC {key}")
    close(gain_var, revised_var + row["old_var"] - 2*covariance, f"loop paired covariance {key}")
    return {"value": row["hybrid"] + loop["increment"], "variance": revised_var,
            "cov_old": covariance, "cov_warm": covariance, "gain_var": gain_var}


def audit_group(binary, side, chain, rows, shapes, report, merged, native, loops, h_draws):
    cases = [rows[side, chain, sample, inner] for sample, inner in product(FRAMES, INNERS)]
    old = PARTITION["legacy_rows"](binary, side, chain, len(FRAMES), 512)
    revisions = []
    for row in cases:
        sample, inner = row["sample"], row["inner"]
        key = side, chain, sample, inner
        shape = shapes[key]
        require(row["status"] == shape["status"], f"changed frozen admission at {key}")
        paired = [old[sample, inner, outer] for outer in range(2)]
        fixed_baseline = shape["shadow_baseline"] if "shadow_baseline" in shape else shape["old_shadow_max"]
        close(row["old_fixed"], fixed_baseline, f"frozen fixed baseline {key}")
        close(row["old_fixed"], mean(r["best"] for r in paired), f"old fixed {key}")
        close(row["old_largest"], mean(r["largest"] for r in paired), f"old postselected {key}")
        close(row["old_var"], sum(r["variance"] for r in paired) / 4, f"old conditional variance {key}")
        close(row["delta"], row["hybrid"] - row["old_largest"], f"paired difference {key}")
        if row["status"] == "exact":
            require(row["anchor"] == shape["warm_anchor"], f"changed warm anchor at {key}")
            require(math.isclose(row["warm_fixed"], shape["response"][row["anchor"]], rel_tol=3e-7, abs_tol=1e-5),
                    f"changed exact warm anchor response at {key}")
            close(row["hybrid"], row["warm_fixed"] + row["excess"], f"warm control variate {key}")
            close(row["hybrid_var"], row["excess_var"], f"warm variance {key}")
            close(row["delta_var"], row["hybrid_var"] + row["old_var"], f"independent warm MC {key}")
        else:
            require(side == 256 and row["status"] == "width" and row["hybrid"] == row["old_largest"]
                    and row["hybrid_var"] == row["old_var"] and row["delta"] == row["delta_var"] == 0,
                    f"fallback was not paired identically at {key}")
        revisions.append(loop_moments(row, loops.get(key), paired, h_draws, key))

    old_score = mean(r["old_largest"] for r in cases)
    new_score = mean(r["hybrid"] for r in cases)
    for name in ("old_fixed", "old_largest", "hybrid", "delta"):
        close(mean(r[name] for r in cases), report["raw_chain_means"][name][chain], f"warm summary L={side} {chain=} {name}")
    adjust = native["native_full"] - native["native_prefix"]
    previous = merged["variants"]["fused-all"]["chain_means"][chain]
    close(old_score, previous["largest"], f"separator baseline L={side} {chain=}")
    close(mean(r["old_fixed"] for r in cases), previous["anchor"], f"separator fixed baseline L={side} {chain=}")
    if "score_raw" in native:
        close(old_score, native["score_raw"], f"aligned raw baseline L={side} {chain=}")
        close(old_score + adjust, native["score_calibrated"], f"aligned calibrated baseline L={side} {chain=}")
    count = len(cases)
    variance = {key: math.fsum(r[field] for r in cases) / count**2 for key, field in (
        ("old", "old_var"), ("new", "hybrid_var"), ("gain", "delta_var"),
    )}
    variance["covariance"] = math.fsum(r["old_var"] for r in cases if r["status"] != "exact") / count**2
    close(variance["gain"], variance["old"] + variance["new"] - 2 * variance["covariance"],
          f"shared fallback variance L={side} {chain=}")
    close(variance["old"], previous["mc_var"], f"separator MC baseline L={side} {chain=}")
    revised_score = mean(r["value"] for r in revisions)
    loop_mc = {key: math.fsum(r[key] for r in revisions) / count**2
               for key in ("variance", "cov_old", "cov_warm", "gain_var")}
    close(loop_mc["gain_var"], loop_mc["variance"] + variance["new"] - 2*loop_mc["cov_warm"],
          f"loop joint chain variance L={side} {chain=}")
    return native | {
        "old_raw": old_score, "old_calibrated": old_score + adjust,
        "new_raw": new_score, "new_calibrated": new_score + adjust,
        "paired_gain": mean(r["delta"] for r in cases), "conditional_mc": variance,
        "loop_raw": revised_score, "loop_calibrated": revised_score + adjust, "loop_mc": loop_mc,
        "counts": dict(Counter(r["status"] for r in cases)),
    }


def validate_seeds(rows, loops):
    old, warm, even, residual = [], [], [], []
    for side, chain, sample, inner in sorted(rows):
        for outer in range(2):
            old.append(PARTITION["seed_for"](f"fk-separator/1/{(side, chain, sample, 'fused-all', inner, outer)}"))
        if rows[side, chain, sample, inner]["status"] == "exact":
            warm.append(PARTITION["seed_for"](f"warm-partition/1/{(side, chain, sample, inner)}"))
    for (side, chain, sample, inner), row in sorted(loops.items()):
        identity = side, chain, sample
        even.append(PARTITION["seed_for"](f"passive-loop/even/1/{(identity, inner)}"))
        for rep, h in enumerate(row["draws"]):
            for outer in sorted(h["changed"] + h["terminal_fallback"]):
                residual.append(PARTITION["seed_for"](f"passive-loop/residual/1/{(identity, inner, rep, outer)}"))
    all_seeds = old + warm + even + residual
    require(len(set(all_seeds)) == len(all_seeds), "conditional MC seed namespaces collide")
    return {name: {"keys": len(seeds), "digest": sha256(b"".join(s.to_bytes(8, "big") for s in seeds)).hexdigest()}
            for name, seeds in (("old", old), ("warm", warm), ("loop_h", even), ("loop_residual", residual))}


def pooled_mc(rows):
    count = len(rows)
    return {key: math.fsum(row["conditional_mc"][key] for row in rows) / count**2
            for key in ("old", "new", "gain", "covariance")}


def product_variance(x, y, vx, vy):
    return y*y*vx + x*x*vy + vx*vy


def product_mc(corpus, mode):
    m, n = (pooled_mc(corpus[side]) for side in (64, 256))
    old, new = (ratios(corpus, name + "_" + mode) for name in ("old", "new"))
    d1 = 64 * mean(row["largest"] for row in corpus[16])
    d2 = 64 * mean(row["native_full"] for row in corpus[64])
    v1, v2 = ({k: z / d**2 for k, z in w.items()} for w, d in ((m, d1), (n, d2)))
    v_old = product_variance(*old, v1["old"], v2["old"])
    v_new = product_variance(*new, v1["new"], v2["new"])
    x, y = old
    u, v = new
    covariance = x*u*v2["covariance"] + y*v*v1["covariance"] + v1["covariance"]*v2["covariance"]
    factor = TARGET**2
    return {"64": {key: math.sqrt(v1[key]) for key in ("old", "new", "gain")},
            "256": {key: math.sqrt(v2[key]) for key in ("old", "new", "gain")},
            "product_over_target": {"old": math.sqrt(v_old)/factor, "new": math.sqrt(v_new)/factor,
                                    "gain": math.sqrt(v_old + v_new - 2*covariance)/factor,
                                    "old_new_covariance": covariance/factor**2}}


def relay(corpus, previous):
    results = {}
    for mode in ("raw", "calibrated"):
        old, new = "old_" + mode, "new_" + mode
        o, n = (ALIGNED["relay_statistics"](corpus, key) for key in (old, new))
        for section, statistic in o.items():
            for field in ("mean", "se"):
                close(statistic[field], previous["results"][mode][section][field], f"old relay {mode=} {section=} {field=}")
        paired = {name: estimate(corpus, lambda rows, i=i: ratios(rows, new)[i] - ratios(rows, old)[i])
                  for i, name in enumerate(("16_to_64", "64_to_256"))}
        paired["product_over_target"] = estimate(
            corpus, lambda rows: (math.prod(ratios(rows, new)) - math.prod(ratios(rows, old))) / TARGET**2,
        )
        results[mode] = {"old": o, "new": n, "paired_gain": paired, "conditional_mc_se": product_mc(corpus, mode)}
    return results


METHOD_COLUMNS = {"old": "old", "warm": "new", "loop": "loop"}
PAIRS = (("warm", "old"), ("loop", "warm"), ("loop", "old"))


def pooled_loop(rows):
    return {key: math.fsum(r["loop_mc"][key] for r in rows) / len(rows)**2
            for key in ("variance", "cov_old", "cov_warm", "gain_var")}


def audit_loop_summary(corpus, saved, loops):
    require((saved["h_draws"], saved["thermal_seed_draws"], saved["warm_unchanged"], saved["fallback_geometries"])
            == (16, 512, 181, 75), "loop report protocol changed")
    require(saved["terminal_fallbacks"] == sum(r["pure_seed_fallbacks"] for r in loops.values())
            and saved["unchanged_evaluations"] == sum(2-len(h["changed"]) for r in loops.values() for h in r["draws"]),
            "loop report branch counts changed")
    for i, record in enumerate(corpus[256]):
        old, warm, loop = (record[key] for key in ("old_raw", "new_raw", "loop_raw"))
        for key, value in (("old", old), ("previous", warm), ("revised", loop),
                           ("increment", loop-warm), ("gain_old", loop-old)):
            close(value, saved["raw_chain_means"][key][i], f"loop stored chain {i} {key}")
    denominator = 64 * mean(r["native_full"] for r in corpus[64])
    mc = pooled_loop(corpus[256])
    for role, field in (("increment", "gain_var"), ("revised", "variance")):
        close(math.sqrt(mc[field]) / denominator, saved["conditional_mc"][role], f"loop MC summary {role}")


def loop_covariance(rows, denominator):
    ow, loop = pooled_mc(rows), pooled_loop(rows)
    scale = denominator**2
    variances = {key: value/scale for key, value in
                 (("old", ow["old"]), ("warm", ow["new"]), ("loop", loop["variance"]))}
    covariance = {pair: value/scale for pair, value in zip(
        PAIRS, (ow["covariance"], loop["cov_warm"], loop["cov_old"]), strict=True,
    )}
    return variances, covariance


def mc_errors(variances, covariances):
    errors = {key: math.sqrt(value) for key, value in variances.items()}
    for pair, covariance in covariances.items():
        high, low = pair
        errors[f"{high}_minus_{low}"] = math.sqrt(max(0., variances[high] + variances[low] - 2*covariance))
    return errors


def loop_product_mc(corpus, mode):
    d1 = 64 * mean(r["largest"] for r in corpus[16])
    d2 = 64 * mean(r["native_full"] for r in corpus[64])
    v1, c1 = loop_covariance(corpus[64], d1)
    v2, c2 = loop_covariance(corpus[256], d2)
    quotients = {name: ratios(corpus, col + "_" + mode) for name, col in METHOD_COLUMNS.items()}
    scale = TARGET**4
    pvar = {name: product_variance(x, y, v1[name], v2[name])/scale
            for name, (x, y) in quotients.items()}
    pcov = {}
    for high, low in PAIRS:
        x, y = quotients[high]
        u, v = quotients[low]
        pair = high, low
        pcov[pair] = (x*u*c2[pair] + y*v*c1[pair] + c1[pair]*c2[pair])/scale
    results = {"16_to_64": mc_errors(v1, c1), "64_to_256": mc_errors(v2, c2),
               "product_over_target": mc_errors(pvar, pcov),
               "product_covariances": {f"{a}_{b}": value for (a, b), value in pcov.items()}}
    # The warm and loop products share the first factor exactly. Check the
    # covariance calculation against the product of that factor and the paired difference.
    first, later = quotients["loop"]
    warm_later = quotients["warm"][1]
    later_var = pooled_loop(corpus[256])["gain_var"] / d2**2
    independent_check = product_variance(first, later-warm_later, v1["warm"], later_var)/scale
    close(results["product_over_target"]["loop_minus_warm"]**2, independent_check, "shared first factor MC")
    return results


def loop_relay(corpus, original):
    results = {}
    for mode in ("raw", "calibrated"):
        columns = {name: col + "_" + mode for name, col in METHOD_COLUMNS.items()}
        values = {name: ALIGNED["relay_statistics"](corpus, key) for name, key in columns.items()}
        for name, saved in (("old", "old"), ("warm", "new")):
            require(values[name] == original[mode][saved], f"{name} relay changed after loop assembly")
        paired = {}
        for high, low in PAIRS:
            a, b = columns[high], columns[low]
            individual = {name: estimate(corpus, lambda rows, i=i: ratios(rows, a)[i] - ratios(rows, b)[i])
                          for i, name in enumerate(("16_to_64", "64_to_256"))}
            individual["product_over_target"] = estimate(
                corpus, lambda rows: (math.prod(ratios(rows, a)) - math.prod(ratios(rows, b))) / TARGET**2,
            )
            paired[f"{high}_minus_{low}"] = individual
        conditional = loop_product_mc(corpus, mode)
        close(conditional["product_over_target"]["warm_minus_old"],
              original[mode]["conditional_mc_se"]["product_over_target"]["gain"], f"warm product MC {mode}")
        results[mode] = values | {"paired_gain": paired, "conditional_mc_se": conditional}
    return results


def middle_segment(corpus, separator):
    data = {32: corpus[32], 128: corpus[128]}
    denominator = 64 * mean(row["native_full"] for row in data[32])
    conditional = {key: math.sqrt(v) / denominator for key, v in pooled_mc(data[128]).items() if key != "covariance"}

    def value(rows, key):
        return mean(r[key] for r in rows[128]) / (64 * mean(r["native_full"] for r in rows[32]))

    results = {}
    legacy = separator["sizes"]["128"]["variants"]["fused-all"]
    for mode in ("raw", "calibrated"):
        old, new = "old_" + mode, "new_" + mode
        out = {"old": estimate(data, lambda rows: value(rows, old)),
               "new": estimate(data, lambda rows: value(rows, new)),
               "paired_gain": estimate(data, lambda rows: value(rows, new) - value(rows, old))}
        expected = legacy["largest" if mode == "raw" else "paired_native_calibrated"]["per_64_free_child"]
        for name in ("mean", "se"):
            close(out["old"][name], expected[name], f"L128 reference {mode=} {name=}")
        results[mode] = out
    return {"results": results, "conditional_mc_se": conditional}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "warm-aligned-result.json")
    args = parser.parse_args()
    aligned = read_json(HERE / "aligned-growth-result.json")
    separator = read_json(HERE / "separator-spin-result.json")
    warm = read_json(HERE / "warm-partition-result.json")
    require((warm["warm_draws"], warm["old_draws"], separator["draws_per_graph"]) == (512, 512, 512),
            "conditional draws are not the frozen 512")
    rows_path = HERE / "warm-partition-rows.jsonl.gz"
    rows = read_rows(rows_path, SIDES)
    shape_paths = (HERE / "outer-response-expanded-rows.jsonl.gz", HERE / "outer-response-hybrid-rows.jsonl.gz")
    shapes = read_rows(shape_paths[0], (64, 128)) | read_rows(shape_paths[1], (256,))
    loop_path = HERE / "passive-loop-rows.jsonl.gz"
    loop_report_path = HERE / "passive-loop-result.json"
    loops = read_loop_rows(loop_path, rows)
    loop_report = read_json(loop_report_path)
    require((loop_report["h_draws"], loop_report["thermal_seed_draws"]) == (16, 512), "changed loop draw counts")
    seeds = validate_seeds(rows, loops)
    corpus = {int(size): records for size, records in aligned["chain_data"].items()}
    corpus[32], corpus[128] = (read_native_extra(size) for size in (32, 128))
    with TemporaryDirectory(prefix="warm-aligned-") as temporary:
        binary = Path(temporary) / "separator-spin"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "separator-spin.cpp", "-o", binary], check=True)
        with ThreadPoolExecutor(max_workers=4) as workers:
            futures = {(s, c): workers.submit(audit_group, binary, s, c, rows, shapes, warm["sizes"][str(s)],
                                             separator["sizes"][str(s)], corpus[s][c], loops, loop_report["h_draws"])
                       for s, c in product(SIDES, CHAINS)}
            for side in SIDES:
                corpus[side] = [futures[side, c].result() for c in CHAINS]
                counts = sum((Counter(c["counts"]) for c in corpus[side]), Counter())
                want = {"exact": 181, "width": 75} if side == 256 else {"exact": 256}
                require(counts == warm["sizes"][str(side)]["counts"] == want, f"changed final counts at L={side}")
                print(f"L={side}: matched 256 paired rows, 512 old 512-draw graph reports, {dict(counts)}")

    audit_loop_summary(corpus, loop_report, loops)
    adjacent = {s: corpus[s] for s in (16, 64, 256)}
    consecutive = relay(adjacent, aligned)
    compact = {size: [{k: r[k] for k in r if k not in ("score_raw", "score_calibrated", "score_mc_var",
                "floor_anchor", "floor_anchor_calibrated", "restored_anchor", "restored_anchor_calibrated")}
                       for r in corpus[size]] for size in sorted(corpus)}
    result = {"warm_draws": warm["warm_draws"], "old_draws": warm["old_draws"],
              "loop_h_draws": loop_report["h_draws"], "target_each": TARGET,
              "input_sha256": {path.name: ALIGNED["digest"](path) for path in (rows_path, *shape_paths,
                               loop_path, loop_report_path,
                               HERE / "aligned-growth-result.json", HERE / "separator-spin-result.json", HERE / "warm-partition-result.json")},
              "seed_checks": seeds, "chain_data": compact,
              "consecutive": consecutive, "passive_loop": loop_relay(adjacent, consecutive),
              "32_to_128": middle_segment(corpus, separator)}
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for mode, report in result["consecutive"].items():
        print(mode, report["new"]["product_over_target"], "paired gain", report["paired_gain"]["product_over_target"],
              "conditional MC", report["conditional_mc_se"]["product_over_target"])
    for mode, report in result["passive_loop"].items():
        print(mode, "loop", report["loop"]["product_over_target"], "minus warm",
              report["paired_gain"]["loop_minus_warm"]["product_over_target"],
              "conditional MC", report["conditional_mc_se"]["product_over_target"])


if __name__ == "__main__":
    main()

# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Trace the fixed anchored endpoint at constant global magnetization variance."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from math import hypot, sqrt
from pathlib import Path
import runpy
import subprocess

import numpy as np

from block_reference import exact_reference


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "anchor-thermal"
BINARY = OUTPUT / "anchor-thermal-sampler"
FORMAT = "magnetic-anchor-thermal/1"
BETA = 0.221654626
QUARTIC = 0.15
KEYS = ("Z", "C", "F", "V", "K", "b_prime", "K_prime", "unadjusted_K_prime", "var_Z")


@dataclass(frozen=True)
class Draws:
    replicas: int
    burn: int
    kept: int
    bins: int = 8


def read(path):
    return json.loads(path.read_text())


def write(path, content):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(content, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def target(side):
    prior = read(HERE.parent / "output" / "block-reference.json")
    size = next(row for row in prior["size"] if row["L"] == side)
    design = next(row for row in size["design"] if row["u"] == QUARTIC)
    levels = [{key: row[key] for key in ("j", "d", "a", "u")} for row in design["levels"]]
    variance = size["native_training_block_second_moment"][-1]
    if not np.isclose(levels[-1]["d"] ** 2, variance, rtol=1e-14):
        raise ValueError("reference root and native training second moments differ")
    return levels, variance


def replica(action, draws, label, mode, index):
    seed = int.from_bytes(sha256(f"{FORMAT}:{action['L']}:{label}:{index}".encode()).digest()[:8], "big")
    header = [action[key] for key in ("L", "beta", "j", "t", "b", "native_training_variance")]
    header.extend((seed, draws.burn, draws.kept // draws.bins, draws.bins, index % 2, mode))
    inputs = [" ".join(map(str, header))]
    inputs.extend(" ".join(str(row[key]) for key in ("d", "a", "u")) for row in action["levels"])
    if action.get("slabs"):
        inputs.append("1")
    proc = subprocess.run([str(BINARY)], input="\n".join(inputs) + "\n", capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr)
    result = np.array([[float(item) for item in line.split()] for line in proc.stdout.splitlines()])
    if result.shape != (draws.bins, 11) or not np.isfinite(result).all():
        raise RuntimeError("invalid sampler moments")
    return result


def collect(executor, action, draws, label, mode):
    path = OUTPUT / f"anchor-thermal-L{action['L']}-{label}.json"
    configuration = {"format": FORMAT, "action": action, "draws": asdict(draws), "mode": mode}
    if path.exists():
        record = read(path)
        if any(record[key] != value for key, value in configuration.items()):
            raise ValueError(f"settings differ from {path}")
        return np.array(record["bins"])
    jobs = [executor.submit(replica, action, draws, label, mode, i) for i in range(draws.replicas)]
    bins = np.stack([job.result() for job in jobs])
    write(path, {**configuration, "bins": bins.tolist()})
    return bins


def response(m):
    z, z2, o, zo, c, f, v, co, fo, cz, fz = m
    var_z = z2 - z*z
    if var_z <= 0:
        raise ValueError("insufficient variance for the constrained directional derivative")
    b_prime = -(zo - o*z) / var_z
    native_direction = 6*c*(co - c*o) - (fo - f*o)
    z_direction = 6*c*(cz - c*z) - (fz - f*z)
    return np.array([z, c, f, v, 3*c*c-f, b_prime, native_direction+b_prime*z_direction,
                     native_direction, var_z])


def summary(stats, jackknife):
    values, errors = jackknife(stats, response)
    return {"value": dict(zip(KEYS, values.tolist())), "se": dict(zip(KEYS, errors.tolist()))}


def fit(executor, base, jt, draws, guess, fixed, jackknife, max_trials=10):
    trials = []
    b = guess
    for i in range(max_trials):
        action = {**base, "b": b}
        bins = collect(executor, action, draws, f"train-{jt}-{i}", 0)
        estimate = summary(bins, jackknife)
        mean, err = estimate["value"]["Z"], estimate["se"]["Z"]
        trial = {"b": b, "Z": mean, "se": err, "var_Z": estimate["value"]["var_Z"],
                 "b_prime": estimate["value"]["b_prime"]}
        trials.append(trial)
        if fixed or abs(mean - 1) <= max(.010, .80*err):
            break
        low = max((r for r in trials if r["Z"] < 1), key=lambda r: r["b"], default=None)
        high = min((r for r in trials if r["Z"] > 1), key=lambda r: r["b"], default=None)
        adjustment = (1 - mean) / trial["var_Z"]
        b = b + float(np.clip(adjustment, -18, 18))
        if low and high:
            width = high["b"] - low["b"]
            if width < 1e-4:
                break
            b = float(np.clip(b, low["b"] + .1*width, high["b"] - .1*width))
    best = min(trials, key=lambda row: abs(row["Z"] - 1))
    print(f"L{base['L']} {jt} b={best['b']:+.4f}, train Z={best['Z']:.4f} ± {best['se']:.3g} ({len(trials)} fits)",
          flush=True)
    return best, trials


def normalized(result, mean, error):
    v0 = result["V0"]["value"]
    value = mean / v0**2
    return {"value": value, "se": hypot(error/v0**2, 2*value*result["V0"]["se"]/v0)}


def compare_stage(result, stage, helpers):
    before, after = stage["before"], stage["after"]
    delta = after["value"]["K"] - before["value"]["K"]
    delta_se = hypot(after["se"]["K"], before["se"]["K"])
    stage["independent_delta_K"] = {"value": delta, "se": delta_se}
    stage["independent_delta_K_over_V0_squared"] = normalized(result, delta, delta_se)
    cost = {}
    for intervals in (4, 8):
        points = [{"value": {"derivative": r["holdout"]["value"]["K_prime"]},
                   "se": {"derivative": r["holdout"]["se"]["K_prime"]}}
                  for r in stage["rows"][::8//intervals]]
        integrals = helpers["interpolation_integrals"](points)
        signed = integrals["signed"]
        integrals["positive_stage_net"] = signed if signed["value"] > 0 else {"value": 0., "se": 0.}
        cost[str(intervals)] = integrals
    stage["transfer"] = cost


def finalize(result):
    if result["complete"]:
        after = result["stages"][-1]["after"]
        result["endpoint_audit"] = {key: {"exact": exact, "holdout": after["value"][key],
                                          "se": after["se"][key]} for key, exact in result["exact_endpoint"].items()}
    budget = {}
    for panels in ("4", "8"):
        budget[panels] = {}
        for kind in ("signed", "positive_stage_net", "positive"):
            terms = [stage["transfer"][panels][kind] for stage in result["stages"]]
            cost = sum(row["value"] for row in terms)
            se = sqrt(sum(row["se"]**2 for row in terms))
            budget[panels][kind] = {"cost": normalized(result, cost, se)}
            if result["complete"] or kind != "signed":
                budget[panels][kind]["endpoint_minus_cost"] = normalized(
                    result, result["exact_endpoint"]["K"] - cost, se)
    result["budget"] = budget


def annotate_starts(measured, helpers):
    start = [summary(measured[split::2], helpers["jackknife"]) for split in (0, 1)]
    return {key: {"value": start[1]["value"][key] - start[0]["value"][key],
                  "se": hypot(start[1]["se"][key], start[0]["se"][key])}
            for key in ("Z", "K", "K_prime")}


def run_side(side, executor, helpers, stages):
    levels, variance = target(side)
    depth = len(levels)
    if stages is None:
        stages = depth
    if not 1 <= stages <= depth:
        raise ValueError("stage count must be within the hierarchy")
    training = Draws(4, 768, 2048) if side == 8 else Draws(4, 1024, 1536)
    holdout = Draws(8, 1024, 4096) if side == 8 else Draws(6, 1536, 3072)
    boundary = Draws(10, 1536, 6144) if side == 8 else Draws(8, 2048, 4096)
    jackknife = helpers["jackknife"]
    exact = exact_reference(side, levels)
    exact_values = {**{key: exact[key] for key in ("F", "K")}, "C": exact["w2"]}
    result = {"format": FORMAT, "L": side, "beta": BETA, "u": QUARTIC, "levels": levels,
              "native_training_variance": variance, "exact_endpoint": exact_values,
              "training": asdict(training), "response_holdout": asdict(holdout),
              "boundary_holdout": asdict(boundary), "stages": []}

    def action(j, t, b):
        return {"L": side, "beta": BETA, "j": j, "t": t, "b": b,
                "native_training_variance": variance, "levels": levels[:j]}

    def get_boundary(j, t, b, label):
        stats = collect(executor, action(j, t, b), boundary, label, 1)
        return summary(stats, jackknife), stats

    before, native_draws = get_boundary(1, 0, 0, "boundary-0")
    v0 = before["value"]["V"]
    v0_se = before["se"]["V"]
    native_k, native_se = jackknife(native_draws, lambda a: (3*a[4]**2-a[5])/a[6]**2)
    result.update(V0={"value": v0, "se": v0_se},
                  native_K_over_V0_squared={"value": float(native_k), "se": float(native_se)})
    grid = np.linspace(0., 1., 9).tolist()

    result["exact_endpoint_K_over_V0_squared"] = normalized(result, exact["K"], 0)
    b = 0
    for j in range(1, stages + 1):
        rows = []
        for k, t in enumerate(grid):
            fixed = k == 0 or (j == depth and k == len(grid) - 1)
            if fixed:
                guess = 0 if j == depth and k > 0 else b
            else:
                guess = b + float(np.clip(best["b_prime"]/8, -12, 12))
            base = action(j, t, guess)
            label = f"j{j}-k{k}"
            best, trials = fit(executor, base, label, training, guess, fixed, jackknife)
            b = best["b"]
            measured = collect(executor, action(j, t, b), holdout, f"response-{label}", 1)
            heldout = summary(measured, jackknife)
            print(f"L{side} {label} holdout Z={heldout['value']['Z']:.4f} ± {heldout['se']['Z']:.3g}, "
                  f"K/V0²={heldout['value']['K']/v0**2:+.4f}, "
                  f"K'/V0²={heldout['value']['K_prime']/v0**2:+.4f}", flush=True)
            rows.append({"t": t, "b": b, "fixed_b": fixed, "training": trials,
                         "holdout": heldout, "aligned_minus_random": annotate_starts(measured, helpers)})
        after, _ = get_boundary(j, 1, b, f"boundary-{j}")
        stage = {"j": j, "rows": rows, "before": before, "after": after}
        compare_stage(result, stage, helpers)
        result["stages"].append(stage)
        signed = stage["transfer"]["8"]["signed"]
        print(f"L{side} j{j} stage signed transfer {normalized(result, signed['value'], signed['se'])}", flush=True)
        write(OUTPUT / f"anchor-thermal-L{side}-result.json", result)
        before = after
    result["complete"] = stages == depth
    finalize(result)
    write(OUTPUT / f"anchor-thermal-L{side}-result.json", result)
    return result


def audit_side(side, executor, helpers):
    result = read(OUTPUT / f"anchor-thermal-L{side}-result.json")
    stages = result["stages"]
    if not result["complete"]:
        raise ValueError("audit requires a completed pilot")
    jackknife = helpers["jackknife"]
    draws = Draws(12, 2048, 8192) if side == 8 else Draws(12, 3072, 6144)
    validation = Draws(12, 3072, 12288) if side == 8 else Draws(12, 4096, 8192)
    knots = {}
    for stage in stages:
        for k, row in enumerate(stage["rows"]):
            position = 8*(stage["j"] - 1) + k
            knots.setdefault(position, []).append((stage, row))
    result["audit"] = {"training_draws": asdict(draws), "validation_draws": asdict(validation),
                       "trigger": "any pilot knot with |E[Z]-1| > 2.5 replica SE",
                       "knots": []}

    def action(stage, row, b):
        j = stage["j"]
        return {"L": side, "beta": BETA, "j": j, "t": row["t"], "b": b,
                "native_training_variance": result["native_training_variance"], "levels": result["levels"][:j]}

    for position, group in knots.items():
        if position == 0 or position == 8*len(stages):
            continue
        if not any(abs(row["holdout"]["value"]["Z"]-1) > 2.5*row["holdout"]["se"]["Z"]
                   for _, row in group):
            continue
        stage, row = group[0]
        old = row["b"]
        best, trials = fit(executor, action(stage, row, old), f"audit-k{position}", draws,
                           old, False, jackknife, max_trials=4)
        b = best["b"]
        result["audit"]["knots"].append({"position": position, "pilot_b": old, "audit_b": b})
        for sj, rj in group:
            label = f"audit-response-j{sj['j']}-k{position}"
            measured = collect(executor, action(sj, rj, b), validation, label, 1)
            rj.update(b=b, training=trials, holdout=summary(measured, jackknife),
                      aligned_minus_random=annotate_starts(measured, helpers))
        if len(group) == 2:
            boundary = collect(executor, action(stage, row, b), validation, f"audit-boundary-{position}", 1)
            stage["after"] = group[1][0]["before"] = summary(boundary, jackknife)
    endpoint = stages[-1]["rows"][-1]
    anchored = collect(executor, action(stages[-1], endpoint, 0), validation, "audit-endpoint", 1)
    stages[-1]["after"] = summary(anchored, jackknife)
    for stage in stages:
        compare_stage(result, stage, helpers)
    finalize(result)
    write(OUTPUT / f"anchor-thermal-L{side}-audit.json", result)
    return result


def diagnose_slabs(executor, helpers):
    side = 16
    result = read(OUTPUT / f"anchor-thermal-L{side}-result.json")
    jackknife = helpers["jackknife"]
    draws = Draws(8, 3072, 8192)
    diagnostics = []
    for j, k in ((1, 8), (2, 4), (3, 4)):
        row = result["stages"][j - 1]["rows"][k]
        action = {"L": side, "beta": BETA, "j": j, "t": row["t"], "b": row["b"],
                  "native_training_variance": result["native_training_variance"],
                  "levels": result["levels"][:j], "slabs": True}
        bins = collect(executor, action, draws, f"slab-j{j}-k{k}", 1)
        report = {"j": j, "t": row["t"], "b": row["b"], "draws": asdict(draws),
                  "baseline": row["holdout"], "slabs": summary(bins, jackknife),
                  "aligned_minus_random": annotate_starts(bins, helpers),
                  "slab_replica_means_Z": bins[:, :, 0].mean(axis=1).tolist()}
        print(f"L16 slab j{j} t={row['t']}, replica Z={report['slab_replica_means_Z']}", flush=True)
        diagnostics.append(report)
        write(OUTPUT / "anchor-thermal-L16-slab-diagnostic.json", diagnostics)


def compact_report():
    unadjusted = {r["L"]: r for r in read(HERE.parent / "output" / "anchored-result.json")["size"]}
    sizes = []
    for side in (8, 16):
        pilot_path = OUTPUT / f"anchor-thermal-L{side}-result.json"
        audit_path = OUTPUT / f"anchor-thermal-L{side}-audit.json"
        source = audit_path if audit_path.exists() else pilot_path
        if not source.exists():
            continue
        result = read(source)
        if not result["complete"]:
            continue
        reference = unadjusted[side]
        scaled = (reference["V0"]["value"] / result["V0"]["value"])**2
        data = {key: result[key] for key in ("L", "levels", "native_training_variance", "V0",
                                            "native_K_over_V0_squared", "exact_endpoint_K_over_V0_squared",
                                            "budget", "endpoint_audit")}
        data["variance_audit"] = result.get("audit")
        data["status"] = "finite MC diagnostic" if side == 8 else "unresolved mixing, transfer costs provisional"
        data["unadjusted_first_stage_positive_net_same_V0_squared"] = (
            scaled * reference["stage"][0]["cost_over_V0_squared"]["doubled"]["positive_stage_net"]["value"])
        data["stages"] = []
        for stage in result["stages"]:
            stats = []
            for row in stage["rows"]:
                means, errors = row["holdout"]["value"], row["holdout"]["se"]
                stats.append({"t": row["t"], "b": row["b"], "Z": means["Z"], "Z_se": errors["Z"],
                              "b_prime": means["b_prime"], "b_prime_se": errors["b_prime"],
                              "K_over_V0_squared": normalized(result, means["K"], errors["K"]),
                              "K_prime_over_V0_squared": normalized(result, means["K_prime"], errors["K_prime"]),
                              "aligned_minus_random_Z": row["aligned_minus_random"]["Z"]})
            data["stages"].append({"j": stage["j"],
                                   "independent_delta_K_over_V0_squared": stage["independent_delta_K_over_V0_squared"],
                                   "cost_over_V0_squared": {panel: {key: normalized(result, value["value"], value["se"])
                                                                     for key, value in estimates.items()}
                                                            for panel, estimates in stage["transfer"].items()},
                                   "knots": stats})
        sizes.append(data)
    slabs = OUTPUT / "anchor-thermal-L16-slab-diagnostic.json"
    write(HERE.parent / "output" / "anchor-thermal-result.json", {"format": FORMAT, "size": sizes,
                                               "slab_diagnostics": read(slabs) if slabs.exists() else []})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(8, 16), nargs="+", default=[8, 16])
    parser.add_argument("--stages", type=int)
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--diagnose-slabs", action="store_true")
    parser.add_argument("--summarize", action="store_true")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    args = parser.parse_args()
    if args.summarize:
        compact_report()
        return
    OUTPUT.mkdir(parents=True, exist_ok=True)
    source = HERE / "anchor-thermal-sampler.cpp"
    if not BINARY.exists() or BINARY.stat().st_mtime < source.stat().st_mtime:
        subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
                        str(source), "-o", str(BINARY)], check=True)
    helpers = runpy.run_path(str(HERE / "path-run.py"))
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        if args.diagnose_slabs:
            diagnose_slabs(executor, helpers)
            return
        for side in sorted(set(args.side)):
            if args.audit:
                audit_side(side, executor, helpers)
            else:
                run_side(side, executor, helpers, args.stages)


if __name__ == "__main__":
    main()

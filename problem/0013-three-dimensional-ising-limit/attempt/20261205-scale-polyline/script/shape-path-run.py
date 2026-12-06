# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np

from block_reference import exact_reference


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "shape-path"
BASELINE = HERE.parent / "output" / "raw" / "path"
BASE = runpy.run_path(str(HERE / "path-run.py"))
FORMAT = "magnetic-dyadic-shape-path/1"
TI_NODES = (0, 1, 2, 3, 4)


def read(path):
    return json.loads(path.read_text())


def save(path, value):
    BASE["write_json"](path, value)


def sampler():
    source = HERE / "shape-path-sampler.cpp"
    version = sha256(source.read_bytes()).hexdigest()[:16]
    binary = RAW / f"shape-path-sampler-{version}"
    if not binary.exists():
        subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra",
                        "-Wpedantic", str(source), "-o", str(binary)], check=True)
    return binary


def first_shape():
    config = read(HERE.parent / "output" / "local-replacement.json")
    rows = {row["s"]: row for row in config["radial"]}
    offsets = np.arange(8)
    signs = 2 * ((np.arange(256)[:, None] >> offsets) & 1) - 1
    total = signs.sum(axis=1)
    axis = 1 - 2 * ((offsets[:, None] & (1 << np.arange(3))) != 0)
    shape_statistic = ((signs @ axis)**2).sum(axis=1) / 8
    lookup = np.array([rows[s]["gamma"] * d + rows[s]["v_shape"] - rows[s]["v_radial"]
                       for s, d in zip(total, shape_statistic)])
    np.testing.assert_allclose(lookup, lookup[::-1], atol=1e-13, rtol=0)
    lookup = (lookup + lookup[::-1]) / 2
    mass_error = 0.0
    mean_error = 0.0
    for s in rows:
        match = total == s
        weight = np.exp(lookup[match])
        mass_error = max(mass_error, abs(float(weight.mean()) - 1))
        mean_error = max(mean_error, float(np.max(np.abs(weight @ signs[match] / weight.sum() - s / 8))))
    if mass_error > 1e-13 or mean_error > 1e-13:
        raise ArithmeticError("first shape does not preserve isolated mass or site mean")
    return lookup, {"mass_relative_error_max": mass_error, "site_mean_error_max": mean_error}


def baseline(side, label):
    return read(BASELINE / f"path-L{side}-{label}.json")


def run_replica(binary, schedule, shape, stage, t, label, draws, mode, replica, baseline_seed, second):
    side = schedule["L"]
    seed_format = BASE["FORMAT"] if baseline_seed else FORMAT
    seed = int.from_bytes(sha256(f"{seed_format}:{side}:{label}:{replica}".encode()).digest()[:8], "big")
    header = (side, schedule["beta"], stage, t, seed, draws["burn"], draws["kept"] // draws["bins"],
              draws["bins"], replica % 2, mode)
    spec = [" ".join(map(str, header))]
    for row in schedule["levels"][:stage]:
        spec.append(" ".join(str(row[key]) for key in ("d", "a", "u")))
    spec.append(" ".join(map(str, shape)))
    if second is not None:
        spec.append(" ".join(map(str, second.ravel())))
    proc = subprocess.run([str(binary)], input="\n".join(spec) + "\n", capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(f"{label} replica {replica}: {proc.stderr.rstrip()}")
    result = np.array([[float(item) for item in line.split()] for line in proc.stdout.splitlines()])
    width = 130 if mode == 3 else side.bit_length() + 5
    if result.shape != (draws["bins"], width) or not np.all(np.isfinite(result)):
        raise ValueError(f"invalid {label} output for replica {replica}")
    return result


def sample(workers, binary, schedule, shape, stage, t, label, draws, mode, paired=False, second=None):
    side = schedule["L"]
    cache = RAW / f"L{side}-{label}.json"
    metadata = {
        "format": FORMAT, "L": side, "stage": stage, "t": t, "label": label, "draws": draws,
        "mode": mode, "paired_baseline_seed": paired,
        "schedule_sha256": sha256(json.dumps(schedule).encode()).hexdigest(),
        "shape_sha256": sha256(shape.tobytes()).hexdigest(),
    }
    if second is not None:
        metadata["second_shape_sha256"] = sha256(second.tobytes()).hexdigest()
    if cache.exists():
        saved = read(cache)
        if saved["metadata"] != metadata:
            raise ValueError(f"cached settings differ in {cache}")
        return np.array(saved["bins"])
    jobs = [workers.submit(run_replica, binary, schedule, shape, stage, t, label, draws, mode,
                           replica, paired, second)
            for replica in range(draws["replicas"])]
    values = np.stack([job.result() for job in jobs])
    save(cache, {"metadata": metadata, "bins": values.tolist()})
    return values


def estimate(array, side):
    depth = side.bit_length() - 1
    center, se = BASE["jackknife"](array, lambda means: BASE["observables"](means, depth))
    keys = ("C", "F", "V", "K", "derivative", "dC_dt", "dF_dt")
    return {
        key: {"value": float(center[i]), "se": float(se[i])}
        for i, key in enumerate(keys)
    }


def compare(a, b):
    return {
        key: {"value": a[key]["value"] - b[key]["value"], "se": float(np.hypot(a[key]["se"], b[key]["se"]))}
        for key in a
    }


def integration(rows):
    return BASE["interpolation_integrals"]([
        {"value": {"derivative": row["value"]}, "se": {"derivative": row["se"]}}
        for row in rows
    ])


def first_segment(workers, binary, schedule, shape):
    side = schedule["L"]
    depth = side.bit_length() - 1
    rows = []
    for k in TI_NODES:
        label = f"ti-1-{k}"
        before = baseline(side, label)
        radial_data = np.array(before["bins"])
        shaped_data = sample(workers, binary, schedule, shape, 1, before["t"], label,
                             before["draws"], 2, paired=k == 0)
        radial = estimate(radial_data, side)
        shaped = estimate(shaped_data, side)
        if k == 0:
            np.testing.assert_array_equal(radial_data[:, :, :depth + 3], shaped_data[:, :, :depth + 3])
            both = np.concatenate((radial_data, shaped_data), axis=-1)
            width = radial_data.shape[-1]

            def contrast(pooled):
                a = BASE["observables"](pooled[:width], depth)
                b = BASE["observables"](pooled[width:], depth)
                return b - a

            center, se = BASE["jackknife"](both, contrast)
            difference = {
                key: {"value": float(center[i]), "se": float(se[i])}
                for i, key in enumerate(shaped)
            }
        else:
            difference = compare(shaped, radial)
        rows.append({"t": before["t"], "radial": radial, "shape": shaped, "shape_minus_radial": difference})
        print(f"L{side} first t={before['t']}: K {radial['K']['value']:.6g} -> {shaped['K']['value']:.6g}; "
              f"K' {radial['derivative']['value']:.6g} -> {shaped['derivative']['value']:.6g}", flush=True)
    integrals = {
        kind: {str(n): integration([row[kind]["derivative"] for row in rows[::4 // n]])
               for n in (2, 4)}
        for kind in ("radial", "shape", "shape_minus_radial")
    }
    # Applying the positive part to the difference is not a comparison of positive variations.
    for item in integrals["shape_minus_radial"].values():
        del item["positive"]
    report = {"L": side, "nodes": rows, "integral_by_intervals": integrals}
    save(RAW / f"L{side}-first-segment.json", report)
    return report


def layer_two_training(workers, binary, schedule, shape):
    side = schedule["L"]
    settings = {"replicas": 6, "burn": 1024, "kept": 3072, "bins": 8}
    bins = sample(workers, binary, schedule, shape, 1, 1, "layer2-training-bins", settings, 3)
    totals = bins.sum(axis=(0, 1)).reshape(65, 2)
    counts = totals[:, 0].astype(int)
    expected = settings["replicas"] * settings["kept"] * (side // 4)**3
    if counts.sum() != expected:
        raise ArithmeticError("wrong number of training parents")
    mean_d = np.divide(totals[:, 1], counts, out=np.zeros(65), where=counts > 0)
    result = {"L": side, "counts": counts.tolist(), "mean_d": mean_d.tolist(), "draws": settings,
              "ordering": "signed S=-64,-62,...,64; x,y,z child axes",
              "model": "direct independent training after the complete first shaped replacement"}
    save(RAW / f"L{side}-layer2-training.json", result)


def endpoints(workers, binary, schedule, shape):
    side = schedule["L"]
    max_stage = side.bit_length() - 1
    rows = []
    for stage in range(1, max_stage + 1):
        label = f"holdout-{stage}"
        before = baseline(side, label)
        radial = estimate(np.array(before["bins"]), side)
        shape_data = sample(workers, binary, schedule, shape, stage, 1, label, before["draws"], 1)
        shaped = estimate(shape_data, side)
        for result in (radial, shaped):
            for key in ("derivative", "dC_dt", "dF_dt"):
                del result[key]
        rows.append({"j": stage, "radial": radial, "shape": shaped,
                     "shape_minus_radial": compare(shaped, radial)})
        print(f"L{side} heldout j={stage}: K {radial['K']['value']:.6g} -> {shaped['K']['value']:.6g}", flush=True)
    reference = exact_reference(side, schedule["levels"])
    exact = {"C": reference["w2"], "F": reference["F"], "K": reference["K"]}
    report = {"L": side, "endpoint": rows, "exact_final_common": exact}
    save(RAW / f"L{side}-endpoint.json", report)
    return report


def load_second_shape(side):
    fit = read(RAW / f"L{side}-layer2-fit.json")
    table = np.array([fit["lookup"][str(s)] for s in range(-64, 65, 2)])
    np.testing.assert_array_equal(table, table[::-1])
    return table


def fit_second_shape(side):
    output = RAW / f"L{side}-layer2-fit.json"
    if not output.exists():
        subprocess.run([
            "uv", "run", str(HERE / "layer2_shape.py"), "--side", str(side),
            "--training", str(RAW / f"L{side}-layer2-training.json"), "--output", str(output),
        ], check=True)
    return load_second_shape(side)


def both_shape_endpoints(workers, binary, schedule, shape, first, second):
    side = schedule["L"]
    rows = []
    for row in first["endpoint"]:
        stage = row["j"]
        if stage == 1:
            value = row["shape"]
            difference = {key: {"value": 0, "se": 0} for key in value}
        else:
            label = f"holdout-{stage}"
            before = baseline(side, label)
            data = sample(workers, binary, schedule, shape, stage, 1, f"shape2-{label}",
                          before["draws"], 1, second=second)
            value = estimate(data, side)
            for key in ("derivative", "dC_dt", "dF_dt"):
                del value[key]
            difference = compare(value, row["shape"])
        rows.append({
            "j": stage, "radial": row["radial"], "first_shape": row["shape"], "both_shapes": value,
            "both_minus_first_shape": difference,
            "both_minus_radial": compare(value, row["radial"]),
        })
        print(f"L{side} both-shape heldout j={stage}: K {value['K']['value']:.6g} "
              f"± {value['K']['se']:.2g}", flush=True)
    report = {"L": side, "endpoint": rows, "exact_final_common": first["exact_final_common"]}
    save(RAW / f"L{side}-both-shape-endpoint.json", report)
    return report


def later_segments(workers, binary, schedule, shape, second, intervals):
    side = schedule["L"]
    max_stage = side.bit_length() - 1
    rows = []
    for stage in range(2, max_stage + 1):
        observations = []
        for k in range(0, 5, 4 // intervals):
            label = f"ti-{stage}-{k}"
            before = baseline(side, label)
            shaped_data = sample(workers, binary, schedule, shape, stage, before["t"],
                                 label, before["draws"], 2)
            both_data = sample(workers, binary, schedule, shape, stage, before["t"],
                               f"shape2-{label}", before["draws"], 2, second=second)
            observations.append({
                "t": before["t"],
                "radial": estimate(np.array(before["bins"]), side),
                "first_shape": estimate(shaped_data, side),
                "both_shapes": estimate(both_data, side),
            })
        quadrature = {
            str(n): {kind: integration([node[kind]["derivative"] for node in observations[::intervals // n]])
                     for kind in ("radial", "first_shape", "both_shapes")}
            for n in range(2, intervals + 1, 2)
        }
        integrals = quadrature[str(intervals)]
        rows.append({"j": stage, "nodes": observations, "integral": integrals,
                     "integral_by_intervals": quadrature})
        values = [round(integral["positive"]["value"], 6) for integral in integrals.values()]
        print(f"L{side} j={stage} {intervals + 1}-node positive integrals radial/first/both: {values}",
              flush=True)
    save(RAW / f"L{side}-later-segment.json", {"L": side, "stages": rows})
    return rows


def summary(side):
    first = read(RAW / f"L{side}-first-segment.json")
    ends = read(RAW / f"L{side}-both-shape-endpoint.json")
    later = read(RAW / f"L{side}-later-segment.json")["stages"]
    fit = read(RAW / f"L{side}-layer2-fit.json")
    native = estimate(np.array(baseline(side, "holdout-0")["bins"]), side)
    kinds = ("radial", "first_shape", "both_shapes")
    by_segment = [
        {kind: first["integral_by_intervals"]["radial" if kind == "radial" else "shape"]["4"]
         for kind in kinds},
        *(stage["integral"] for stage in later),
    ]
    exact = ends["exact_final_common"]
    budget = {}
    for kind in kinds:
        positive = [stage[kind]["positive"] for stage in by_segment]
        signed = [stage[kind]["signed"] for stage in by_segment]
        v = native["V"]["value"]
        signed_sum = sum(item["value"] for item in signed)
        signed_error = np.linalg.norm([item["se"] for item in signed])
        positive_sum = sum(item["value"] for item in positive)
        positive_error = np.linalg.norm([item["se"] for item in positive])
        normalized = (exact["K"] - positive_sum) / v**2
        normalized_error = np.hypot(positive_error / v**2, 2 * normalized * native["V"]["se"] / v)
        endpoint = [native["K"], *(row[kind]["K"] for row in ends["endpoint"])]
        endpoint_delta = np.diff([row["value"] for row in endpoint])
        positive_stage = endpoint_delta > 0
        incidence = np.diff(np.array([False, *positive_stage, False], dtype=int))
        direct_positive_sum = np.sum(endpoint_delta[positive_stage])
        direct_positive_error = np.linalg.norm(incidence * [row["se"] for row in endpoint])
        budget[kind] = {
            "signed_total": {"value": signed_sum, "se": float(signed_error)},
            "positive_total": {"value": positive_sum, "se": float(positive_error)},
            "exact_minus_positive_over_native_V_squared": {
                "value": normalized, "se": float(normalized_error),
            },
            "direct_positive_endpoint_increments": {
                "value": float(direct_positive_sum), "se": float(direct_positive_error),
                "stages": (np.flatnonzero(positive_stage) + 1).tolist(),
            },
        }
    return {
        "L": side,
        "native": {key: native[key] for key in ("C", "F", "V", "K")},
        "exact_final_common": exact,
        "exact_layer_two_audit": fit["validation"],
        "stage_one": [
            {"t": node["t"], **{kind: {key: node[kind][key] for key in ("K", "derivative")}
                               for kind in ("radial", "shape", "shape_minus_radial")}}
            for node in first["nodes"]
        ],
        "heldout_K": [
            {"j": endpoint["j"], **{kind: endpoint[kind]["K"]
                                    for kind in (*kinds, "both_minus_first_shape", "both_minus_radial")}}
            for endpoint in ends["endpoint"]
        ],
        "both_shapes_final_direct": {key: ends["endpoint"][-1]["both_shapes"][key] for key in exact},
        "quadrature": by_segment,
        "quadrature_nodes": [len(first["nodes"]), *(len(stage["nodes"]) for stage in later)],
        "later_quadrature_comparison": [stage.get("integral_by_intervals", {}) for stage in later],
        "budget": budget,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(8,16), nargs="+", default=(8,16))
    parser.add_argument("--work", choices=("first", "train2", "endpoints", "both", "integrals",
                                           "summary", "all"),
                        default="all")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--intervals", type=int, choices=(2, 4), default=4)
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    sides = sorted(set(args.side))
    if args.work == "summary":
        save(HERE.parent / "output" / "shape-path-result.json", {
            "format": FORMAT,
            "first_shape": "fixed local-replacement.json; full isolated S weights preserved",
            "second_shape": "independent shaped stage-1 training; conditional centered dipole weight",
            "radial_schedule": "unaltered u=0.10 inherited parent-variance fit, same in all three branches",
            "quadrature": "composite Simpson with positive part of each quadratic panel; sampling SE only",
            "size": [summary(side) for side in sides],
        })
        return
    binary = sampler()
    shape, audit = first_shape()
    save(RAW / "first-shape-exact-audit.json", audit)
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        for side in sides:
            schedule = baseline(side, "schedule")
            if args.work in ("first", "all"):
                first_segment(workers, binary, schedule, shape)
            if args.work in ("train2", "all"):
                layer_two_training(workers, binary, schedule, shape)
            if args.work in ("endpoints", "all"):
                endpoints(workers, binary, schedule, shape)
            if args.work in ("both", "integrals", "all"):
                second = fit_second_shape(side)
            if args.work in ("both", "all"):
                first = read(RAW / f"L{side}-endpoint.json")
                both_shape_endpoints(workers, binary, schedule, shape, first, second)
            if args.work in ("integrals", "all"):
                later_segments(workers, binary, schedule, shape, second, args.intervals)


if __name__ == "__main__":
    main()

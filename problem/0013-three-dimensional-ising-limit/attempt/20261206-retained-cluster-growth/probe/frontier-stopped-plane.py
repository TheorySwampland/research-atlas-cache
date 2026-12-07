"""Price local window mass after zero, one, or two passive crossings of a fixed plane."""

import argparse
import csv
import gzip
import json
import math
import runpy
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
STAGES = ("0", "1", "2", "inf")
MODELS = ("native", "certified")
INTEGER = ("plane", "near_partition", "known_near", "realized_near", "open_crossings", "outlet_groups")
RESPONSES = ("direct_near",) + tuple(f"{model}_{r}" for model in MODELS for r in STAGES)
BLEND = "certified_independent_two"
READOUTS = tuple((f"{model}_{r}", model) for model in MODELS for r in STAGES) + ((BLEND, "certified"),)
BLEND_COEFFICIENTS = (0.40, 0.24, 0.36)
CAP = tuple(f"cap_mass_{r}" for r in STAGES[:-1])
CAP_ERROR = 1 - math.tanh(16 * math.atanh(.2))


def parse_plane(row, cols):
    if len(cols) != len(INTEGER) + len(RESPONSES) + len(CAP):
        raise ValueError("incomplete plane observer output")
    middle = len(INTEGER)
    end = middle + len(RESPONSES)
    row.update(zip(INTEGER, map(int, cols[:middle]), strict=True))
    row.update(zip(RESPONSES, map(float, cols[middle:end]), strict=True))
    row.update(zip(CAP, map(int, cols[end:]), strict=True))
    source_x = row["seed_leaf"] // 16
    where = (row["L"], row["chain"], row["sample"])
    if (
        row["plane"] != (1, 2, 2, 3)[source_x]
        or not 0 <= row["known_near"] <= row["m0"]
        or not 0 <= row["realized_near"] <= min(row["selected"] - row["m0"], row["near_partition"])
        or row["near_partition"] + row["m0"] > row["L"]**3
        or row["open_crossings"] < 0
        or not 0 <= row["outlet_groups"] <= row["exits"]
        or row["cap_mass_0"] != 0
        or not 0 <= row["cap_mass_1"] <= row["cap_mass_2"] <= row["near_partition"]
    ):
        raise ValueError(f"inconsistent plane geometry at {where}")
    tolerance = 1e-6
    previous = {model: row["direct_near"] for model in MODELS}
    for stage in STAGES:
        a, b = (row[f"{model}_{stage}"] for model in MODELS)
        if (
            not previous["native"] - tolerance <= a <= row["star_aux"] - row["m0"] + tolerance
            or not previous["certified"] - tolerance <= b <= a + tolerance
            or not all(map(math.isfinite, (a, b)))
        ):
            raise ValueError(f"inconsistent plane response at {where}, stage {stage}")
        previous = dict(native=a, certified=b)
    if not 0 <= row["direct_near"] <= row["direct_aux"] - row["m0"] + tolerance:
        raise ValueError(f"near direct response exceeds the full response at {where}")
    row[BLEND] = sum(w * row[f"certified_{r}"] for w, r in zip(BLEND_COEFFICIENTS, STAGES[:-1], strict=True))


def delete_chain_ratio(values, denominator):
    """Estimate a pooled ratio and drop each complete chain once."""
    a, b = sum(values.values()), sum(denominator.values())
    if b <= 0:
        return {"mean": None, "chain_se": None}
    drops = [(a - values[c]) / (b - denominator[c]) for c in CHAINS if b > denominator[c]]
    err = None
    if len(drops) == len(CHAINS):
        err = math.sqrt((len(CHAINS) - 1) / len(CHAINS) * sum((d - mean(drops))**2 for d in drops))
    return {"mean": a / b, "chain_se": err}


def plane_summary(rows):
    archives = RANK["read_chain_data"]()
    all_values = {}

    def normalized(groups, L, key, calibrated):
        values = all_values[L]
        numerator = mean(values[c]["m0"] + values[c][key] for c in groups[L])
        if calibrated:
            numerator += mean(archives[L][c]["native"] - archives[L][c]["prefix"] for c in groups[L])
        return numerator / (4**2.25 * mean(archives[L//4][c]["native"] for c in groups[L//4]))

    result = {}
    for L in SIZES:
        group = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        keys = ("m0", "selected", "known_near", "realized_near", "near_partition", "open_crossings", "outlet_groups")
        fields = keys + RESPONSES + CAP + (BLEND,)
        values = {c: {k: mean(r[k] for r in group[c]) for k in fields} for c in CHAINS}
        all_values[L] = values

        def chain_stat(key):
            return RANK["jackknife"]((L,), lambda g: mean(values[c][key] for c in g[L]))

        def delta(key, base):
            return {c: values[c][key] - (values[c][base] if base else 0) for c in CHAINS}

        levels = {}
        for key, model in READOUTS:
            levels[key] = {
                "mean_near": chain_stat(key),
                "near_share_of_inf": delete_chain_ratio(delta(key, None), delta(f"{model}_inf", None)),
                "near_share_of_native_inf": delete_chain_ratio(delta(key, None), delta("native_inf", None)),
                "excess_over_direct_share_of_inf": delete_chain_ratio(
                    delta(key, "direct_near"), delta(f"{model}_inf", "direct_near")
                ),
                "plane_gain_share_of_inf": delete_chain_ratio(
                    delta(key, f"{model}_0"), delta(f"{model}_inf", f"{model}_0")
                ),
                "with_m0_raw": RANK["jackknife"](
                    (L, L//4), lambda g: normalized(g, L, key, False)
                ),
                "with_m0_calibrated": RANK["jackknife"](
                    (L, L//4), lambda g: normalized(g, L, key, True)
                ),
            }
        result[L] = {
            "levels": levels,
            "mean_direct_near": chain_stat("direct_near"),
            "mean_realized_near": chain_stat("realized_near"),
            "realized_near_share": delete_chain_ratio(delta("realized_near", None), delta("selected", "m0")),
            "mean_known_near": chain_stat("known_near"),
            "mean_nontrivial_open_crossings": chain_stat("open_crossings"),
            "mean_saturated_near": {k: chain_stat(k) for k in CAP},
            "mean_max_cap_loss": {
                r: RANK["jackknife"]((L,), lambda g: CAP_ERROR * mean(values[c][f"cap_mass_{r}"] for c in g[L]))
                for r in STAGES[:-1]
            },
            "plane_gain_frames": {
                model: sum(r[f"{model}_inf"] > r[f"{model}_0"] + 1e-6 for g in group.values() for r in g)
                for model in MODELS
            },
            "stage_gain": {
                model: {
                    r: RANK["jackknife"](
                        (L,), lambda g: mean(values[c][f"{model}_{r}"] - values[c][f"{model}_0"] for c in g[L])
                    )
                    for r in STAGES[1:]
                }
                for model in MODELS
            },
            "chain_means": values,
        }
    aligned = {}
    if {64, 256} <= all_values.keys():
        for key, _ in READOUTS:
            aligned[key] = {
                mode: RANK["jackknife"](
                    (16, 64, 256), lambda g: normalized(g, 64, key, cal) * normalized(g, 256, key, cal)
                )
                for mode, cal in (("raw", False), ("calibrated", True))
            }
    return {
        "cap_pointwise_relative_error": CAP_ERROR,
        "blend_coefficients": BLEND_COEFFICIENTS,
        "sizes": result,
        "aligned_16_64_256_with_m0": aligned,
    }


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--plane",), parse_plane)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing plane observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-plane-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    result = plane_summary(rows)
    with gzip.open(HERE / "frontier-stopped-plane-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-plane-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Run paired recursive FK seam edits and measure their convex-sign response."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import math
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "fk-parent-prune"
FORMAT = "fk-parent-prune/1"
BETA = .221654626
SIZES = {32: (640, 2048), 64: (640, 1024), 128: (512, 512)}
ARMS = ("native", "B128", "B1024")
BUDGETS = (128, 1024)
LEVELS = ("lower", "root")
RANK_COUNT = 256
REPLICAS = 4


def metadata(side, replica):
    burn, kept = SIZES[side]
    seed_format = FORMAT.replace("-deep-pair/", "-deep/")
    seed = int.from_bytes(sha256(f"{seed_format}/{side}/{replica}".encode()).digest()[:8], "big")
    return {"L": side, "replica": replica, "burn": burn, "kept": kept, "seed": seed}


def raw_path(sample):
    return RAW / f"free-{sample['L']}-{sample['replica']}.csv"


def collect(binary, sample, fractional=False):
    destination = raw_path(sample)
    if not destination.exists():
        with TemporaryDirectory(prefix=f"{destination.stem}-", dir=RAW) as directory:
            temporary = Path(directory) / destination.name
            subprocess.run([binary, *(str(sample[key]) for key in ("L", "seed", "burn", "kept")),
                            temporary,*([fractional] if fractional else [])], check=True)
            temporary.replace(destination)


def load(sample):
    with raw_path(sample).open() as source:
        header = source.readline().strip().split(",")
        rows = np.loadtxt(source, delimiter=",", dtype=np.int64, ndmin=2)
    count_names = [f"native_{level}_open" for level in LEVELS] + [
        f"{arm}_{level}_{measure}" for arm in ARMS[1:] for level in LEVELS
        for measure in ("available", "selected", "open")]
    mass_names = [f"{arm}_{measure}" for arm in ARMS
                  for measure in ("second", *(f"a{j}" for j in range(1, RANK_COUNT + 1)))]
    if header != count_names + mass_names or rows.shape != (sample["kept"], len(header)):
        raise ValueError(f"invalid shape or schema in {raw_path(sample)}")
    edges = rows[:, :len(count_names)]
    data = rows[:, len(count_names):].reshape(len(rows), len(ARMS), RANK_COUNT + 1)
    seconds, ranks = data[:, :, 0], data[:, :, 1:]
    if (np.any(rows < 0) or np.any(ranks[:, :, :-1] < ranks[:, :, 1:])
            or np.any(ranks.sum(axis=2) > sample["L"]**3)
            or np.any(np.sum(ranks**2, axis=2) > seconds)
            or np.any(seconds[:, :1] < seconds[:, 1:])
            or np.any(ranks[:, :1].cumsum(axis=2) < ranks[:, 1:].cumsum(axis=2))):
        raise ValueError(f"invalid component refinement in {raw_path(sample)}")
    for i, budget in enumerate(BUDGETS):
        lower_parents=sum(8**j for j in range(1,int(math.log2(sample["L"]//8)))) if "deep" in FORMAT else 8
        for level, parents in enumerate((lower_parents, 1)):
            start = 2 + 6 * i + 3 * level
            available, selected, opened = edges[:, start:start + 3].T
            limit=(np.ceil(available*budget/100)+parents-1 if ARMS[1].startswith("P") else parents*budget)
            if ARMS[1]=="P90last2" and i==0 and level==0 and sample["L"]>32:
                limit=available
            if (np.any(selected > available) or np.any(selected > limit)
                    or np.any(opened > edges[:, level])):
                raise ValueError(f"invalid seam audit in {raw_path(sample)}")
    return edges, seconds, ranks


def sign_average(ranks, variances, unit, model):
    width, frequencies = model["WIDTH"], model["FREQUENCIES"]
    coefficient, series_tail = model["COEFF"], model["TAIL"]
    lookup = np.cos(np.arange(int(ranks.max()) + 1)[:, None] * frequencies / unit)
    top_variance = np.sum(ranks**2, axis=2) / unit**2
    residual = variances / unit**2 - top_variance
    residual = np.maximum(residual, 0)
    highest_residual_mass = ranks[:, :, -1] / unit
    size = 1 + (len(ranks) - 1) // 128
    cosines = np.concatenate([np.prod(lookup[chunk], axis=2) for chunk in np.array_split(ranks, size)])
    truncated = width / 2 - cosines @ coefficient - series_tail
    completed = width / 2 - (cosines * np.exp(-.5 * residual[:, :, None] * frequencies**2)) @ coefficient
    # A characteristic-function product changes by at most the sum of its factor errors.
    # For each omitted mass, |cos(t a) - exp(-(t a)^2/2)| <= (t a)^4/8.
    error_scale = coefficient @ (frequencies**4) / 8
    error = series_tail + error_scale * highest_residual_mass**2 * residual
    return truncated, completed, error, residual


def gaussian_contraction_limit(variance):
    """Largest raw negative fourth cumulant at this variance below N(0,1) in convex order."""
    if variance <= 2/math.pi:
        return 2*variance**2
    if variance >= 1:
        return 0.
    lo,hi=0.,12.
    for _ in range(55):
        a=(lo+hi)/2
        phi=math.exp(-a*a/2)/math.sqrt(2*math.pi)
        tail=math.erfc(a/math.sqrt(2))/2
        b=phi/tail
        v=1-2*(a*phi+tail-tail*b*b)
        if v<variance:
            lo=a
        else:
            hi=a
    m4=3-2*((a**3+3*a)*phi+3*tail-tail*b**4)
    return 3*variance**2-m4


def estimate(group, model):
    edges, variances, ranks = (np.concatenate(items) for items in zip(*group))
    unit = math.sqrt(variances[:, 0].mean())
    gaussian = math.sqrt(2 / math.pi * (1 + model["SMOOTH"]**2))
    truncated, completed, error, residual = sign_average(ranks, variances, unit, model)
    result = {"native_sd": unit, "gaussian_absolute": gaussian}
    for arm, label in enumerate(ARMS):
        v=variances[:,arm].mean()/unit**2
        # Conditional on the edited FK partition its signs are independent.
        # Every omitted rank is bounded by the smallest retained rank.
        top_fourth=2*np.mean(np.sum((ranks[:,arm,:]/unit)**4,axis=1))
        edited_lower=top_fourth-3*np.var(variances[:,arm]/unit**2)
        omitted_fourth=2*np.mean((ranks[:,arm,-1]/unit)**2*residual[:,arm])
        benchmark_shift=gaussian-math.sqrt(2/math.pi*(v+model["SMOOTH"]**2))
        values = {
            "variance_fraction": v,
            "native_k4_lower_from_edited_masses": top_fourth-3*np.var(variances[:,0]/unit**2),
            "edited_k4_lower_native_units": edited_lower,
            "edited_k4_upper_native_units": edited_lower+omitted_fourth,
            "edited_k4_lower_own_units": edited_lower/v**2,
            "edited_k4_upper_own_units": (edited_lower+omitted_fourth)/v**2,
            "gaussian_benchmark_shift": benchmark_shift,
            "absolute_gap_vs_edited_variance": (completed[:,arm]-error[:,arm]).mean()-gaussian+benchmark_shift,
            "mean_largest_mass_in_native_units": ranks[:, arm, 0].mean() / unit,
            "mean_largest_mass_ratio_to_paired_native": np.mean(ranks[:, arm, 0] / ranks[:, 0, 0]),
            "tail_variance_in_native_units": residual[:, arm].mean(),
            "top_256_gaussian_gap_lower": truncated[:, arm].mean() - gaussian,
            "wrapped_absolute_gaussian_gap": completed[:, arm].mean() - gaussian,
            "wrapped_absolute_gaussian_gap_lower": (completed[:, arm] - error[:, arm]).mean() - gaussian,
            "wrapped_absolute_error": error[:, arm].mean(),
            "wrapped_absolute_loss_against_native": (completed[:, 0] - completed[:, arm]).mean(),
        }
        if arm:
            native=result["native"]
            values["paired_own_k4_lower_difference"]=edited_lower/v**2-native["edited_k4_lower_own_units"]
            values["paired_shape_gap_difference"]=values["absolute_gap_vs_edited_variance"]-native["absolute_gap_vs_edited_variance"]
            limit=gaussian_contraction_limit(v)
            values["gaussian_contraction_k4_limit"]=limit
            values["edited_k4_margin_above_gaussian_contraction"]=edited_lower-limit
            for level, name in enumerate(LEVELS):
                start = 2 + 6 * (arm - 1) + 3 * level
                available, selected, opened = edges[:, start:start + 3].T
                values[f"{name}_open_bond_retention"] = opened.sum() / edges[:, level].sum()
                values[f"{name}_available_pairs"] = available.mean()
                values[f"{name}_selected_pairs"] = selected.mean()
        result[label] = values
    return result


def panel(side, model):
    samples = [metadata(side, replicate) for replicate in range(REPLICAS)]
    group = [load(sample) for sample in samples]
    central = estimate(group, model)
    leave_one_out = [estimate(group[:i] + group[i + 1:], model) for i in range(REPLICAS)]
    jackknife = math.sqrt(REPLICAS - 1)
    arms = {
        arm: {key: {"mean": float(value),
                    "chain_se": float(jackknife * np.std([entry[arm][key] for entry in leave_one_out]))}
              for key, value in central[arm].items()}
        for arm in ARMS
    }
    split = [estimate(subgroup, model) for subgroup in (group[:2], group[2:])]
    result = {
        "L": side, "n": sum(sample["kept"] for sample in samples), "chains": samples,
        "native_sd": central["native_sd"], "gaussian_absolute": central["gaussian_absolute"],
        "arms": arms,
        "two_chain_wrapped_absolute_gaps": [
            {arm: float(entry[arm]["wrapped_absolute_gaussian_gap"]) for arm in ARMS} for entry in split],
    }
    if ARMS[1]=="P90last2":
        measure="wrapped_absolute_gaussian_gap_lower"
        def extra_loss(x):
            return x["P90last2"][measure]-x["P90"][measure]
        result["loss_from_adding_fine_pruning"]={
            "mean":extra_loss(central),
            "chain_se":float(jackknife*np.std([extra_loss(x) for x in leave_one_out]))}
    if side==256:
        # A short pilot warrants checking time windows independently of the
        # split into independent chain replicas. Re-estimate the spin unit
        # in each half to keep both measurements comparable.
        time_halves=[]
        for split_index in range(2):
            half_group=[tuple(np.array_split(a,2)[split_index] for a in chain) for chain in group]
            half=estimate(half_group,model)
            time_halves.append({
                "native_sd":half["native_sd"],
                "P90_convex_gap_lower":half["P90"]["wrapped_absolute_gaussian_gap_lower"],
                "P90_paired_loss":half["P90"]["wrapped_absolute_loss_against_native"]})
        result["time_half_diagnostics"]=time_halves
        result["native_variance_by_chain"]=[float(np.mean(chain[1][:,0])) for chain in group]
    return result


def main():
    global ARMS,BUDGETS,RAW,FORMAT,SIZES
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=[*SIZES, 256], default=list(SIZES))
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--summarize-only", action="store_true")
    parser.add_argument("--fraction",action="store_true")
    parser.add_argument("--confirm",action="store_true",help="longer independent fixed-fraction check")
    parser.add_argument("--deep",action="store_true",help="start at fixed side 8, compare 75 and 90 percent per parent")
    parser.add_argument("--matched-depth", action="store_true", help="compare 90 percent only at the last two joins to 90 percent at every join")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if 256 in args.sides and not (args.fraction and args.deep):
        parser.error("side 256 is available for --fraction --deep")
    if args.fraction:
        ARMS=("native","P50","P75")
        BUDGETS=(50,75)
        RAW=OUTPUT/"raw"/"fk-parent-fraction"
        FORMAT="fk-parent-fraction/1"
    if args.confirm:
        if not args.fraction:
            parser.error("--confirm requires --fraction")
        SIZES={32:(1024,8192),64:(1024,4096),128:(1024,1024)}
        RAW=OUTPUT/"raw"/"fk-parent-fraction-confirm"
        FORMAT="fk-parent-fraction-confirm/1"
    if args.deep:
        if args.confirm or not args.fraction:
            parser.error("--deep requires --fraction and has its own ensemble")
        ARMS=("native","P75","P90");BUDGETS=(75,90)
        SIZES={**SIZES,256:(384,96)}
        RAW=OUTPUT/"raw"/"fk-parent-fraction-deep"
        FORMAT="fk-parent-fraction-deep/1"
    if args.matched_depth:
        if not args.deep:
            parser.error("--matched-depth requires --fraction --deep")
        ARMS=("native","P90last2","P90");BUDGETS=(90,90)
        RAW=OUTPUT/"raw"/"fk-parent-fraction-deep-pair"
        FORMAT="fk-parent-fraction-deep-pair/1"
    if args.output is None:
        args.output=OUTPUT/(FORMAT.split("/")[0]+"-result.json")
    if not args.summarize_only:
        RAW.mkdir(parents=True, exist_ok=True)
        samples = [metadata(side, i) for side in args.sides for i in range(REPLICAS)]
        with TemporaryDirectory(prefix="sampler-", dir=RAW) as directory:
            binary = Path(directory) / "sampler"
            subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                            HERE / "fk-parent-prune.cpp", "-o", binary], check=True)
            with ThreadPoolExecutor(args.workers) as pool:
                mode="--deep-fraction" if args.deep else ("--fraction" if args.fraction else "")
                if args.matched_depth: mode="--matched-depth"
                list(pool.map(lambda sample: collect(binary, sample,mode), samples))
    model = runpy.run_path(str(HERE / "cluster-absolute.py"))
    result = {
        "format": FORMAT, "beta": BETA, "boundary": "free", "smallest_unchanged_cube": 8 if args.deep else "L/4",
        "budgets_per_parent": BUDGETS, "budget_unit":"percent of distinct contact pairs, rounded up" if args.fraction else "distinct contact pairs", "rank_count": RANK_COUNT,
        "smoothing": model["SMOOTH"], "triangle_half_period": model["WIDTH"],
        "rule": "Before revealing the parent seam, rank distinct pairs of present physical components "
                "by their two masses multiplied by tanh(beta times their physical contact count). "
                "Keep actual native open seam edges for the selected pairs and discard the rest from "
                "the edited graph. Only the completed lower edited graph enters the root ranking.",
        "normalization": "All arms and Gaussian use the original native full signed-sum variance. "
                         "Resampling errors delete whole paired chain replicas and recompute that variance.",
        "absolute": "Ranked signs are integrated by their characteristic functions and the smoothed "
                    "triangle series. A Gaussian with the observed tail variance completes the full "
                    "sum, with a deterministic characteristic-function remainder. The triangle is "
                    "pointwise bounded by absolute value.",
        "panels": [panel(side, model) for side in args.sides],
    }
    if args.matched_depth:
        result["arm_rules"] = {"P90last2":"leave finer joins uncut; keep 90% at the last two joins",
                               "P90":"keep 90% at every join"}
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

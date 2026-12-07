# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Measure a two-stage linear response to frozen window-facing neutral bits."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
SIGNED = runpy.run_path(str(HERE / "rank-window-path-run.py"))
RAW, OUTPUT = SIGNED["RAW"], SIGNED["OUTPUT"]
FORMAT = "rank-window-path-linear/1"
DEFAULT_KEPT = {8: 512, 16: 384, 32: 24}
MODES = ("window", "unmarked")
PRIOR_WINDOW_DIGEST = "b9b43a867bd709f3"
PRIOR_MATCHED_DIGESTS = ("991f60ca3dd1794e", "1eef6766ae378b9a")
GLOBAL_FIELDS = ("native_x", "start_x", "middle_x", "end_x", "actual_middle_x", "actual_end_x", "physical_proposals")
STEP_FIELDS = ("raw_p", "source_mass", "matched_mass", "start_x", "integrated_gain", "unequal_pair")
FIELDS = GLOBAL_FIELDS+tuple(f"step_{j}_{name}" for j in (1,2) for name in STEP_FIELDS)
IDX = {name: i for i,name in enumerate(FIELDS)}
SEED_ORDER = ("native_0", "native_1", "native_2", "native_3", "threshold", "production", "tournament")


def build():
    sources = ("rank-window-path-linear.cpp", "rank-window-path.cpp", "rank-quantile-large.cpp", "rank-glue.cpp")
    digest = sha256(b"".join((HERE / name).read_bytes() for name in sources)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(exist_ok=True, parents=True)
    binary = folder / "rank-window-path-linear"
    if not binary.exists():
        contracted = (HERE / sources[2]).read_text().split("class RankTree",1)[0]
        (folder / "rank-window-path-rank.inc").write_text(contracted+"}\n")
        environment = (HERE / sources[1]).read_text().split("\nint main(",1)[0]
        (folder / "rank-window-path-linear-env.inc").write_text(environment+"\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", str(HERE),
                        "-I", str(folder), str(HERE / sources[0]), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary, digest


def exact_check():
    p = [Fraction(1,5), Fraction(2,5)]
    base = {bits: np.prod([q if v else (1-q) for v,q in zip(bits,p)]) for bits in product((0,1), repeat=2)}
    distribution = base
    means = [distribution[1,1]]
    for stage in (0,1):
        selected = dict.fromkeys(base, Fraction(0))
        for first,second in product(base, repeat=2):
            probability = distribution[first]*distribution[second]
            q = Fraction(1,2)+Fraction(first[stage]-second[stage],4)
            selected[first] += probability*q
            selected[second] += probability*(1-q)
        for bits in base:
            if selected[bits] != distribution[bits]*(1+(bits[stage]-p[stage])/2):
                raise ArithmeticError("enumerated tournament law differs from linear tilt")
        distribution = selected
        means.append(distribution[1,1])
    if means[-1]/means[0] != Fraction(91,50):
        raise ArithmeticError("two-step rational witness identity failed")
    return {"witness": "product of two independent bits initially of probabilities 1/5 and 2/5",
            "initial_middle_end": [str(value) for value in means], "end_over_start": str(means[-1]/means[0])}


def chain(binary, side, mode, i, kept, burn):
    path = binary.parent / f"L{side}-linear-{mode}-{i:02d}-{burn}-{kept}.bin"
    previous = RAW / PRIOR_WINDOW_DIGEST / f"L{side}-linear-{i:02d}-{burn}-{kept}.bin"
    for digest in PRIOR_MATCHED_DIGESTS:
        prior_matched = RAW / digest / path.name
        if not path.exists() and prior_matched.exists():
            path = prior_matched
    if mode == "window" and previous.exists() and not path.exists():
        path = previous
    keys = [f"{FORMAT}:{side}:{i}:{role}" + (":unmarked" if mode == "unmarked" and role >= 4 else "")
            for role in range(len(SEED_ORDER))]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(a) for a in (binary,side,mode,burn,kept,pending,*seeds)], check=True)
        pending.replace(path)
    values = np.fromfile(path, dtype="=f8").reshape(kept,len(FIELDS))
    if not np.all(np.isfinite(values)) or not np.allclose(values[:,IDX["middle_x"]]-values[:,IDX["start_x"]],
                                                          values[:,IDX["step_1_integrated_gain"]], atol=1e-12, rtol=0):
        raise ValueError(f"linear path accounting invalid at {path}")
    if not np.allclose(values[:,IDX["end_x"]]-values[:,IDX["middle_x"]],
                       values[:,IDX["step_2_integrated_gain"]], atol=1e-12, rtol=0):
        raise ValueError(f"linear root accounting invalid at {path}")
    return values,{"path": str(path.relative_to(OUTPUT)), "seeds": seeds, "source_digest": path.parent.name}


def statistic(values, audit):
    factor = 4/audit[7]**2
    start = values[IDX["start_x"]]
    middle = values[IDX["middle_x"]]
    end = values[IDX["end_x"]]
    report = {f"{name}_K_over_V_squared": float(values[IDX[f"{name}_x"]]*factor)
              for name in ("native", "start", "middle", "end", "actual_middle", "actual_end")}
    report.update({"end_over_start": end/start, "end_minus_start_relative": (end-start)/start,
                   "end_minus_start_K_over_V_squared": (end-start)*factor,
                   "actual_end_minus_start_relative": (values[IDX["actual_end_x"]]-start)/start,
                   "actual_end_minus_start_K_over_V_squared": (values[IDX["actual_end_x"]]-start)*factor,
                   "physical_proposals_per_environment": values[IDX["physical_proposals"]]})
    for j, stage_start in ((1,start),(2,middle)):
        prefix = f"step_{j}_"
        m = {key: values[IDX[prefix+key]] for key in STEP_FIELDS}
        s, p = m["source_mass"]/stage_start, m["matched_mass"]/stage_start
        report.update({prefix+key: value for key,value in {
            "raw_p": m["raw_p"], "source_s": s, "witness_matched_p": p, "source_minus_matched_p": s-p,
            "gain_relative": m["integrated_gain"]/stage_start, "gain_K_over_V_squared": m["integrated_gain"]*factor,
            "unequal_pair": m["unequal_pair"],
        }.items()})
    return report


def comparison(means, audit):
    window, unmarked = (statistic(mode, audit) for mode in means)
    keys = ["end_minus_start_relative", "end_minus_start_K_over_V_squared", "actual_end_minus_start_relative",
            "native_K_over_V_squared"]
    keys += [f"step_{j}_{key}" for j in (1,2) for key in ("source_minus_matched_p", "gain_relative", "gain_K_over_V_squared")]
    return {key: window[key]-unmarked[key] for key in keys}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=DEFAULT_KEPT, action="append")
    parser.add_argument("--mode", choices=MODES, action="append")
    parser.add_argument("--replicas", type=int, default=8)
    parser.add_argument("--kept", type=int)
    parser.add_argument("--burn", type=int, default=768)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--output", type=Path, default=OUTPUT / "rank-window-path-linear-result.json")
    args = parser.parse_args()
    sides = args.side or (8,16)
    modes = args.mode or MODES
    if len(set(sides)) != len(sides) or len(set(modes)) != len(modes) or args.replicas < 2 or args.burn < 0 or args.workers < 1 or (args.kept is not None and args.kept < 1):
        parser.error("invalid run budget")
    binary,digest = build()
    jobs = {(side,mode):[None]*args.replicas for side in sides for mode in modes}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        pending = {pool.submit(chain,binary,side,mode,i,args.kept or DEFAULT_KEPT[side],args.burn): (side,mode,i)
                   for i in range(args.replicas) for side in sides for mode in modes}
        for task in as_completed(pending):
            side,mode,i = pending[task]
            jobs[side,mode][i] = task.result()
            print(f"L{side} {mode} linear replica {i:02d} complete",flush=True)
    cases = []
    for side in sides:
        audit,audit_paths = SIGNED["native_audit"](side)
        case = {"side": side, "stages": [side//2,side], "replicas": args.replicas,
                "kept": args.kept or DEFAULT_KEPT[side], "burn": args.burn, "native_audit_raw": audit_paths, "arms": {}}
        means = {}
        for mode in modes:
            samples,raw = zip(*jobs[side,mode])
            means[mode] = np.stack([row.mean(axis=0) for row in samples])
            support = {}
            for name in ("native_x", "start_x", "middle_x", "end_x"):
                weights = np.concatenate([row[:,IDX[name]] for row in samples])
                support[name] = {"positive": int(np.count_nonzero(weights)),
                                 "importance_weight_effective_size_before_chain_correction": float(weights.sum()**2/(weights@weights)),
                                 "maximum_fraction_of_total_weight": float(weights.max()/weights.sum())}
            case["arms"][mode] = {"raw": raw, "witness_support": support,
                                  "estimates": SIGNED["jackknife"](means[mode],audit,statistic),
                                  "per_chain": [statistic(row,audit.mean(axis=0)) for row in means[mode]]}
        if set(modes) == set(MODES):
            case["window_minus_unmarked"] = SIGNED["jackknife"](np.stack([means[mode] for mode in MODES],axis=1),audit,comparison)
        cases.append(case)
    report = {
        "format": FORMAT, "source_digest": digest, "beta": 0.221654626, "boundary": "periodic in all three axes",
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64", "columns": FIELDS, "seed_order": SEED_ORDER},
        "geometry": "Same original smooth tetrahedral magnets and projected ranks as rank-window-path-result.json. Main arm uses the window-facing crossing coordinates; the unmarked arm includes all crossing singleton coordinates at each scale.",
        "choice": "Use the independently positive pilot orientation at both stages. From two independent proposals of the actually reached law, if their fixed bits differ, choose the proposal with bit one with probability 3/4; ties are unbiased. The production density is exactly 1+(I-p)/2 relative to the reached law, with high/low odds (3-p)/(2-p) <= 2. At the second stage apply the same operation to two independent first-stage winners at fixed native spins, obtaining the genuine two-step law. Both thresholds are independently calibrated and frozen before the first edit.",
        "domination": "The two-stage starting weight is 2^(-I1-I2) relative to native compatible-color product bonds at fixed native replica spins. Each tilt multiplies by a normalized factor proportional to 2^(lambda I) with lambda in [0,1], so the residual penalty is increasing at both reached laws. This preserves the native upper bound for the same witness.",
        "estimation": "Integrating the tournament coins on the four-leaf production tree gives a lower-variance unbiased estimate of each actual model's witness. The integrated step gain is E[(X_A-X_B)(I_A-I_B)]/4 for independent A and B from the reached law. For the second step compute this from the two genuinely edited branches, integrating their two selection coins. Also record actual randomized production witnesses.",
        "independence": "The four native streams are shared between marked and unmarked arms, and auxiliary streams are distinct. No seed is shared with the exploratory and quadratic paths. The matched contrast deletes one paired native chain group and treats the independent audit as a separate stratum.",
        "witness_kernel": "At L=32, the current implementation can omit a neutral corner row when its unique color column is absent from all original windows. Iteratively pruning these rows preserves every original window-supported form. The first eight L=32 environments in each of two matched native chain groups returned bit-identical raw statistics before and after pruning. The archived binary for each case is recorded with its raw file.",
        "exact_check": exact_check(), "cases": cases,
    }
    pending = args.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(args.output)


if __name__ == "__main__":
    main()

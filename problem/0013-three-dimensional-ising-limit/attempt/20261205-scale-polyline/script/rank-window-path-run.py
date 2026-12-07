# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Run a two-edit signed four-window path with quenched original replica spins."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from functools import partial
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-window-path"
FORMAT = "rank-window-path/1"
PRIOR_CAPPED_DIGEST = "1cc6361e0048037d"
SIDES = {8: (12, 512), 16: (10, 384)}
MODES = ("window", "unmarked")
FIELDS = (
    "x", "next_x", "plus_x", "minus_x", "bit", "source_bit_mass", "matched_bit_mass", "control_gain",
    "rank", "next_rank", "threshold", "source_success", "j", "j0", "picked_plus", "independent_bit",
    "changed_proposal", "initial_rejection_index", "next_rejection_index", "witness_over_bound",
    "coin_integrated_control_gain", "matched_x", "direction_integrated_gain",
)
GLOBAL_FIELDS = ("native_x", "all_compatible_bound", "physical_proposals", "final_rejection_index")
COLUMNS = tuple(f"step_{j}_{name}" for j in (1, 2) for name in FIELDS) + GLOBAL_FIELDS
IDX = {name: i for i, name in enumerate(COLUMNS)}
SEED_ORDER = ("native_0", "native_1", "native_2", "native_3", "threshold", "source_and_fallback", "direction", "production")


def source_digest():
    names = ("rank-window-path.cpp", "rank-quantile-large.cpp", "rank-glue.cpp")
    return sha256(b"".join((HERE / name).read_bytes() for name in names)).hexdigest()[:16]


def build(digest):
    folder = RAW / digest
    folder.mkdir(exist_ok=True, parents=True)
    binary = folder / "rank-window-path"
    if not binary.exists():
        native = (HERE / "rank-quantile-large.cpp").read_text()
        include = folder / "rank-window-path-rank.inc"
        if native.count("class RankTree") != 1:
            raise ValueError("could not isolate the existing contracted rank class")
        include.write_text(native.split("class RankTree", 1)[0] + "}\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", str(HERE),
                        "-I", str(folder), str(HERE / "rank-window-path.cpp"), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary


def chain(binary, side, mode, replica, kept, burn, cap):
    path = binary.parent / f"L{side}-{mode}-{replica:02d}-{cap}-{burn}-{kept}.bin"
    previous = RAW / PRIOR_CAPPED_DIGEST / path.name
    if not path.exists() and previous.exists():
        path = previous
    keys = [f"{FORMAT}:{side}:{replica}:{role}:{mode if role >= 4 else 'native'}" for role in range(len(SEED_ORDER))]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(x) for x in (binary, side, mode, cap, burn, kept, pending, *seeds)], check=True)
        pending.replace(path)
    sample = np.fromfile(path, dtype="=f8").reshape(kept, len(COLUMNS))
    if not np.all(np.isfinite(sample)):
        raise ValueError(f"nonfinite run data {path}")
    if not np.array_equal(sample[:, IDX["step_1_next_x"]], sample[:, IDX["step_2_x"]]):
        raise ValueError(f"path disconnected at step 2 in {path}")
    for j in (1, 2):
        values = {key: sample[:, IDX[f"step_{j}_{key}"]] for key in FIELDS}
        selected = np.where(values["picked_plus"], values["plus_x"], values["minus_x"])
        if not np.array_equal(selected, values["next_x"]):
            raise ValueError(f"path failed to follow its selected arm in {path}")
        if any(np.any(values[key] < 0) or np.any(values[key] > sample[:, IDX["all_compatible_bound"]]+1e-12)
               for key in ("x", "next_x", "plus_x", "minus_x", "matched_x")):
            raise ValueError(f"invalid nonnegative witness in {path}")
        if np.any(values["source_bit_mass"] > values["matched_x"]) or np.any(values["matched_bit_mass"] > values["matched_x"]):
            raise ValueError(f"invalid four-window-weighted probabilities in {path}")
    return sample, {"path": str(path.relative_to(OUTPUT)), "seeds": seeds, "source_digest": path.parent.name}


def native_audit(side):
    audit = []
    folder = OUTPUT / "raw" / "overlap-domain" / "torus" / f"L{side}"
    paths = sorted(folder.glob("replica-*.npz"))
    for path in paths:
        with np.load(path, allow_pickle=False) as archive:
            meta = json.loads(archive["metadata"].item())
            if meta["beta"] != 0.221654626 or meta["L"] != side or meta["boundary"] != "torus":
                raise ValueError(f"unmatched normalization audit {path}")
            audit.append(archive["sample"][:, :8].mean(axis=0))
    if len(audit) < 8:
        raise ValueError("independent native normalization audit incomplete")
    return np.stack(audit), [str(p.relative_to(OUTPUT)) for p in paths]


def statistic(values, audit, source_cap=4):
    def col(name):
        return values[IDX[name]]

    variance = audit[7]
    factor = 4/variance**2
    native = 3*audit[:6].mean()**2-audit[6]
    start, middle, end = (col(key) for key in ("step_1_x", "step_2_x", "step_2_next_x"))
    report = {
        "original_window_variance": variance,
        "original_independent_spin_K_over_V_squared": native/variance**2,
        "original_ES_K_over_V_squared": col("native_x")*factor,
        "start_K_over_V_squared": start*factor,
        "middle_K_over_V_squared": middle*factor,
        "end_K_over_V_squared": end*factor,
        "end_minus_start_K_over_V_squared": (end-start)*factor,
        "end_over_start": end/start,
        "end_over_original_ES": end/col("native_x"),
        "source_control_end_minus_start_over_start": (col("step_1_coin_integrated_control_gain")+
                                                       col("step_2_coin_integrated_control_gain"))/start,
        "average_physical_proposals": col("physical_proposals"),
    }
    for j, x in enumerate((start, middle), start=1):
        prefix = f"step_{j}_"
        m = {name: col(prefix+name) for name in FIELDS}
        s = m["source_bit_mass"]/m["matched_x"]
        matched_p = m["matched_bit_mass"]/m["matched_x"]
        covariance = m["source_bit_mass"]-m["matched_bit_mass"]
        cauchy_denominator = m["matched_x"]*(col("all_compatible_bound")+(source_cap-1)*m["matched_x"])
        result = {
            "raw_p": (m["bit"]+m["independent_bit"])/2,
            "source_s": s,
            "witness_matched_p": matched_p,
            "source_minus_matched_p": s-matched_p,
            "mean_conditional_covariance": covariance,
            "plug_in_cauchy_lower_bound_on_relative_gain": (4*source_cap/9)*covariance**2/cauchy_denominator,
            "up_minus_proposal_relative": (m["plus_x"]-x)/x,
            "down_minus_proposal_relative": (m["minus_x"]-x)/x,
            "selected_gain_relative": (m["next_x"]-x)/x,
            "selected_gain_K_over_V_squared": (m["next_x"]-x)*factor,
            "direction_integrated_gain_relative": m["direction_integrated_gain"]/x,
            "source_control_gain_relative": m["control_gain"]/x,
            "source_control_coin_integrated_gain_relative": m["coin_integrated_control_gain"]/x,
            "source_success": m["source_success"],
            "mean_conditional_witness_over_all_compatible_bound": m["witness_over_bound"],
            "window_report_rank": m["rank"],
            "next_window_report_rank": m["next_rank"],
            "mean_threshold": m["threshold"],
            "selected_plus_fraction": m["picked_plus"],
            "changed_proposal_fraction": m["changed_proposal"],
        }
        report.update({prefix+name: value for name,value in result.items()})
    return report


def jackknife(means, audit, statistic_function):
    average, reference = means.mean(axis=0), audit.mean(axis=0)
    result = statistic_function(average, reference)
    variance = np.zeros(len(result))
    for group, main_group in ((means, True), (audit, False)):
        n = len(group)
        leave_one = (group.sum(axis=0)-group)/(n-1)
        deleted = [list(statistic_function(item, reference).values() if main_group else
                        statistic_function(average, item).values()) for item in leave_one]
        dispersion = np.asarray(deleted)
        variance += (n-1)*dispersion.var(axis=0)
    return {key: {"value": float(value), "replica_se": float(error)}
            for (key, value), error in zip(result.items(), np.sqrt(variance))}


def comparison(values, audit):
    window, unmarked = (statistic(mode, audit) for mode in values)
    fields = ("source_minus_matched_p", "source_control_coin_integrated_gain_relative", "selected_gain_relative")
    keys = ["end_minus_start_K_over_V_squared", "end_over_start"]
    keys += [f"step_{j}_{key}" for j in (1, 2) for key in fields]
    return {key: window[key]-unmarked[key] for key in keys}


def summarize(side, cases, options):
    audit, audit_paths = native_audit(side)
    means = []
    evaluate = partial(statistic, source_cap=options.source_cap)
    report = {"side": side, "stages": [side//2, side], "native_audit_raw": audit_paths, "arms": {}}
    for mode in MODES:
        jobs = cases[side, mode]
        raw, files = zip(*jobs)
        replicas = np.stack([row.mean(axis=0) for row in raw])
        means.append(replicas)
        counts = {}
        for name in ("step_1_x", "step_2_x", "step_2_next_x", "native_x"):
            samples = np.concatenate([r[:, IDX[name]] for r in raw])
            counts[name] = {"positive": int(np.count_nonzero(samples)),
                            "importance_weight_effective_size_before_chain_correction": float(samples.sum()**2/(samples@samples))}
        report["arms"][mode] = {
            "raw": files, "witness_counts": counts, "estimates": jackknife(replicas, audit, evaluate),
            "per_chain": [{key: float(value) for key,value in evaluate(row, audit.mean(axis=0)).items()}
                          for row in replicas],
        }
    report["window_minus_unmarked"] = jackknife(np.stack(means, axis=1), audit, comparison)
    report["run"] = {"replicas": len(means[0]), "kept": len(cases[side, MODES[0]][0][0]), "burn": options.burn,
                     "source_cap": options.source_cap}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=SIDES, action="append")
    parser.add_argument("--replicas", type=int)
    parser.add_argument("--kept", type=int)
    parser.add_argument("--burn", type=int, default=768)
    parser.add_argument("--source-cap", type=int, default=4)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT / "rank-window-path-result.json")
    options = parser.parse_args()
    sides = options.side or list(SIDES)
    if len(set(sides)) != len(sides):
        parser.error("side repeated")
    if min(options.source_cap, options.workers) < 1 or options.burn < 0 or (options.replicas is not None and options.replicas < 2) or (options.kept is not None and options.kept < 1):
        parser.error("invalid run budget")
    digest = source_digest()
    binary = build(digest)
    settings = {side: (options.replicas or SIDES[side][0], options.kept or SIDES[side][1]) for side in sides}
    jobs = {(side,mode): [None]*settings[side][0] for side in sides for mode in MODES}
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        tasks = {pool.submit(chain,binary,side,mode,i,settings[side][1],options.burn,options.source_cap): (side,mode,i)
                 for i in range(max(n for n,_ in settings.values())) for side in sides if i < settings[side][0]
                 for mode in MODES}
        for task in as_completed(tasks):
            side,mode,i = tasks[task]
            jobs[side,mode][i] = task.result()
            print(f"L{side} {mode} replica {i:02d} complete", flush=True)
    report = {
        "format": FORMAT, "source_digest": digest, "beta": 0.221654626, "boundary": "periodic in all three axes",
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64", "columns": COLUMNS, "seed_order": SEED_ORDER},
        "geometry": "The rank-glue.cpp Geometry uses the four original fixed tetrahedral smooth magnetic windows. An eligible singleton seam bond is marked when both tangent coordinates are within L/8 periodic distance of one original projected window center. The control marks all seam bonds. Bonds join at their first common dyadic parent, at widths L/2 and L; the marked singleton sets are disjoint.",
        "kernel_report": "On each level use the joint sum over parents of the projection rank of the neutral relation kernel onto the marked crossing singleton coordinates: open marked edges plus rank of all inherited spaces and crossing rows without the marked rows, minus rank with all of them. The root only needs each complete inherited parent row space, along with the physical root seam rows. The joint inherited distribution can couple the eight parent spaces. The code evaluates this exact representation using generating rows, without a quotient truncation.",
        "law": "Condition on four original replica spins, retain their native marginal, and use independent compatible-color Edwards-Sokal edges as the reference. At fixed environment and frozen thresholds the start removes one bit of rank compensation at each stage. Both thresholds are set by five independent original bond proposals, then frozen. At stage j the current physical law is reweighted by 2^I or 2^(-I), with no changes to already selected coefficients. The coefficient of I in the missing exponent becomes 0 or 2 at that stage, so all path omissions are increasing and bounded by four bits.",
        "training": "At stage j, conditional on the actually reached law, simulate up to source_cap accepted ordinary proposals with all-compatible witness acceptance X/B; use the first success or an independent ordinary fallback. Integrate the exact signed direction control over the source acceptance coins using all source_cap independent draws. Choose the upward production arm with probability (1+J)/3. Production uses a separate random stream, common exact rejection across arms, and a fresh matched proposal for the within-environment contrast.",
        "matched_bias": "Report s=E[X I]/E[X] and p_matched=E[X I_independent]/E[X] using the symmetric version of two independent proposals under the reached law. Their difference estimates the conditional s-p averaged over frozen environments and histories with weight x. The positive conditional signed gain uses the source success factor tau and cannot be estimated by squaring the pooled gap.",
        "cauchy_lower_bound": "At population inputs, for C=x(s-p), the relative gain for cap n is at least (4n/9)*(E C)^2/(E x*[E B+(n-1)E x]). It follows from tau >= n*x/[B+(n-1)*x], (1+p)(2-p) <= 9/4, and Cauchy-Schwarz over the reached history and native spins. The labeled finite-sample plug-in squares noise and is not a certified numerical lower bound.",
        "uncertainty": "Delete one whole independent chain group, including paired native-spin seeds between modes, and separately delete one independent native audit chain. Native spin variance V and the original independent spin K audit use the matching original overlap-domain files. Errors are standard errors, not rigorous inequalities.",
        "cases": [summarize(side,jobs,options) for side in sides],
    }
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()

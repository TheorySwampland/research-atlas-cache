# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare a source-guided width-16 layer with the same budget on saved native draws."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
PREVIOUS = runpy.run_path(str(HERE / "height-tube-return-run.py"))
OUTPUT = PREVIOUS["OUTPUT"]
ARCHIVE = PREVIOUS["ARCHIVE"] / "L32"
BASELINE = OUTPUT / "height-tube-return-result.json"
FORMAT = "height-tube-return-width16/1"
SIDE, KEPT = 32, PREVIOUS["RETAINED"]
ARMS, MODES = ("true", "decoded"), ("guided", "control")
OPPORTUNITY = ("proposed_direct_edges", "proposed_neutral_components", "guided_exact_probability")
EXTRA = (
    "available_edges", "selected_edges", "shared_selected_edges", "guided_open", "control_open", "shared_open",
    "guided_merges", "control_merges", "guided_joined", "control_joined", "guided_pi", "control_pi",
    "guided_neutral", "control_neutral", "guided_max", "control_max", *(f"parent_{i}_quota" for i in range(8)),
    *OPPORTUNITY,
)
STATS = ("joined", "pi", "neutral", "max")
BASE_FIELDS = PREVIOUS["COLUMNS"]
COLUMNS = (*BASE_FIELDS, *(f"{arm}_width16_{key}" for arm in ARMS for key in EXTRA))
IDX = {name: i for i,name in enumerate(COLUMNS)}
TERMINAL_CORRECTION = (
    "On a width-8-disjoint draw let b0 be the skipped terminal score, I the realized guided width-16 "
    "join, and b1 the realized guided terminal score. The corrected score is "
    "b0+(1-b0)*B16+(1-I)*(b1-b0), with value one on draws already connected at width 8. "
    "The first addition integrates the immediate join on the frozen width-8 graph. The second retains the "
    "paired later gain after width-16 failure to join. Since b1=1 on I=1 and B16 is the conditional "
    "mean of I, this has the same expectation as the guided terminal score. Both increments are "
    "nonnegative on every archived row. The correction uses the saved outcomes."
)


def seed(key):
    return int.from_bytes(sha256(key.encode()).digest()[:8],"big")


def verify_opened_edges(path, sample):
    with path.open() as trace:
        for draw, row in enumerate(sample):
            for label, arm in enumerate(ARMS):
                fields = list(map(int,trace.readline().split()))
                if len(fields) < 4 or fields[:2] != [draw,label]:
                    raise ValueError(f"missing opened-edge trace at {path}")
                n = fields[2]
                first, second = fields[3:3+n], fields[4+n:]
                if fields[3+n] != len(second):
                    raise ValueError(f"invalid opened-edge trace at {path}")
                for edges,mode in zip((first,second),MODES):
                    if (len(edges) != row[IDX[f"{arm}_width16_{mode}_open"]] or edges != sorted(set(edges))):
                        raise ValueError(f"opened-edge trace disagrees with width-16 counts at {path}")
                    for e in edges:
                        site,axis = divmod(e,3)
                        coord = (site//SIDE)%SIDE if axis == 1 else site%SIDE
                        neighbor = (coord+1)%SIDE
                        if (not 0 <= site < SIDE**3 or axis == 0 or coord//8 == neighbor//8
                                or coord//16 != neighbor//16):
                            raise ValueError(f"ineligible physical edge {e} in {path}")
                if len(set(first)&set(second)) != row[IDX[f"{arm}_width16_shared_open"]]:
                    raise ValueError(f"shared physical coins disagree with opened sets in {path}")
        if trace.readline():
            raise ValueError(f"unexpected trailing rows at {path}")


def replay(binary, archive, before):
    metadata = json.loads(archive.read_text())["metadata"]
    i = metadata["replica"]
    stem = binary.parent / f"L32-width16-replay-{i:02d}-n{KEPT}"
    raw,audit,edges = (stem.with_suffix(s) for s in (".bin",".audit",".edges"))
    fine = seed(f"height-tube-return/1:32:{i}:transverse")
    coin = seed(f"{FORMAT}:32:{i}:physical-coins")
    budget = seed(f"{FORMAT}:32:{i}:budget")
    if fine != before["independent_transverse_seed"] or metadata["seeds"] != before["archived_seeds"]:
        raise ValueError("the width-16 trial changed its archived fine geometry")
    if not all(path.is_file() for path in (raw,audit,edges)):
        a,b,c = (path.with_suffix(path.suffix+".pending") for path in (raw,audit,edges))
        args = (binary,SIDE,*metadata["seeds"],metadata["burn"],KEPT,metadata["kept"]//16,fine,a,b,coin,budget,c)
        subprocess.run([str(x) for x in args],check=True)
        a.replace(raw)
        b.replace(audit)
        c.replace(edges)
    sample = np.fromfile(raw,dtype="=f8").reshape(KEPT,len(COLUMNS))
    original = np.fromfile(OUTPUT/before["data"],dtype="=f8").reshape(KEPT,len(BASE_FIELDS))
    if (not np.isfinite(sample).all() or not np.array_equal(original,sample[:,:len(BASE_FIELDS)])
            or audit.read_bytes() != (OUTPUT/before["replay_audit"]).read_bytes()):
        raise ValueError(f"width-8 comparison changed after adding width 16 at {raw}")
    for arm in ARMS:
        cols = width16_columns(sample,arm)
        if (np.any(cols["selected_edges"] != sum(cols[f"parent_{i}_quota"] for i in range(8)))
                or np.any(cols["selected_edges"]>cols["available_edges"])
                or np.any(cols["shared_selected_edges"]>cols["selected_edges"])):
            raise ValueError(f"within-parent selection quotas failed at {raw}")
        joined = baseline_columns(sample,arm)["joined"]
        possible = (cols["proposed_direct_edges"]+cols["proposed_neutral_components"]) > 0
        exact = cols["guided_exact_probability"]
        if (np.any(exact < joined) or np.any(exact > 1)
                or not np.array_equal(exact > 0, (joined > 0) | possible)
                or np.any((cols["guided_joined"] > 0) & (exact == 0))):
            raise ValueError(f"invalid exact width-16 connection probability at {raw}")
        for mode in MODES:
            if (np.any(cols[f"{mode}_open"]>cols["selected_edges"])
                    or np.any(cols[f"{mode}_merges"]>cols[f"{mode}_open"])
                    or np.any(cols[f"{mode}_max"]>1)
                    or not np.array_equal(cols[f"{mode}_max"],np.maximum(cols[f"{mode}_pi"],cols[f"{mode}_neutral"]))):
                raise ValueError(f"invalid width-16 branch at {raw}")
            for measure in STATS:
                if np.any(cols[f"{mode}_{measure}"] < baseline_columns(sample,arm)[measure]-1e-13):
                    raise ValueError(f"expanding the arrived graph decreased a terminal certificate at {raw}")
    verify_opened_edges(edges,sample)
    return sample, {"same_width8_raw": before["data"], "archived_chain": before["archived_chain"],
                    "archived_seeds": metadata["seeds"], "same_transverse_seed": fine,
                    "width16_bond_seed": coin, "width16_equal_budget_seed": budget,
                    "data": str(raw.relative_to(OUTPUT)), "replay_audit": str(audit.relative_to(OUTPUT)),
                    "opened_physical_edges_by_draw_arm": str(edges.relative_to(OUTPUT))}


def width16_columns(sample, arm):
    return {key: sample[:,IDX[f"{arm}_width16_{key}"]] for key in EXTRA}


def baseline_columns(sample, arm):
    return {key: sample[:,IDX[f"{arm}_{field}"]] for key,field in
            zip(STATS,("joined_fine8","all_score","neutral_score","max_score"))}


def arm_weights(sample, arm):
    return sample[:,IDX["W"]] if arm == "true" else sample[:,IDX["W"]]*sample[:,IDX["q0"]]


def stratum_masks(sample, arm):
    A = sample[:,IDX[f"{arm}_A"]] > 0
    return {
        "all": sample[:,IDX["W"]] > 0,
        "A_disjoint_width8": A & (sample[:,IDX[f"{arm}_joined_fine8"]] == 0),
        "A_disjoint_odd": A & (sample[:,IDX[f"{arm}_joined_odd"]] == 0),
    }


def moments(sample):
    out = {"W": sample[:,IDX["W"]].mean()}
    for arm in ARMS:
        weight = arm_weights(sample,arm)
        base, after = baseline_columns(sample,arm), width16_columns(sample,arm)
        b0, I, b1 = base["max"], after["guided_joined"], after["guided_max"]
        immediate = (1-b0)*after["guided_exact_probability"]
        delayed = (1-I)*(b1-b0)
        corrected = b0+immediate+delayed
        if (np.any(immediate < 0) or np.any(delayed < 0)
                or np.any((I == 1) & (b1 != 1))
                or np.any((base["joined"] == 1) & (corrected != 1))):
            raise ValueError("an existing row failed the immediate-join correction identity")
        for domain, mask in stratum_masks(sample,arm).items():
            w = weight*mask
            prefix = f"{arm}_{domain}_"
            out[prefix+"denominator"] = w.mean()
            for measure in STATS:
                choices = {mode: after[f"{mode}_{measure}"] for mode in MODES}
                choices["skip"] = base[measure]
                out.update({prefix+f"{label}_{measure}": (w*score).mean() for label,score in choices.items()})
            for key in (*EXTRA[:8],*(f"parent_{i}_quota" for i in range(8))):
                out[prefix+key] = (w*after[key]).mean()
            for mode in MODES:
                out[prefix+f"{mode}_distinct_open"] = (w*(after[f"{mode}_open"]-after["shared_open"])).mean()
            direct = after["proposed_direct_edges"] > 0
            route = direct | (after["proposed_neutral_components"] > 0)
            out[prefix+"at_least_one_width16_route"] = (w*route).mean()
            out[prefix+"direct_width16_candidate"] = (w*direct).mean()
            out[prefix+"guided_exact_probability"] = (w*after["guided_exact_probability"]).mean()
            out[prefix+"guided_corrected_max"] = (w*corrected).mean()
            out[prefix+"guided_corrected_immediate"] = (w*immediate).mean()
            out[prefix+"guided_corrected_delayed"] = (w*delayed).mean()
    return out


def statistic(values, V):
    W = values["W"]
    norm = 2/V**2
    groups = {}
    for arm in ARMS:
        for domain in ("all","A_disjoint_width8","A_disjoint_odd"):
            group = f"{arm}_{domain}"
            def moment(name):
                return values[f"{group}_{name}"]

            den = moment("denominator")
            results = {"stratum_weight_fraction": den/W}
            exact = moment("guided_exact_probability")
            exact_gain = exact-moment("skip_joined")
            coin_minus_exact = moment("guided_joined")-exact
            results.update({
                "at_least_one_width16_route_conditional": moment("at_least_one_width16_route")/den,
                "direct_width16_candidate_conditional": moment("direct_width16_candidate")/den,
                "guided_B16_conditional": exact/den,
                "guided_B16_minus_skip_conditional": exact_gain/den,
                "guided_B16_minus_skip_native_weight_fraction": exact_gain/W,
                "guided_B16_minus_skip_mean_W_contribution": exact_gain,
                "guided_B16_minus_skip_K_over_V_squared": norm*exact_gain,
                "guided_coin_minus_B16_conditional": coin_minus_exact/den,
                "guided_coin_minus_B16_K_over_V_squared": norm*coin_minus_exact,
            })
            for label,raw in (
                ("guided_corrected_max",moment("guided_corrected_max")),
                ("guided_corrected_minus_skip_max",moment("guided_corrected_max")-moment("skip_max")),
                ("guided_corrected_minus_control_max",moment("guided_corrected_max")-moment("control_max")),
                ("guided_corrected_immediate",moment("guided_corrected_immediate")),
                ("guided_corrected_delayed",moment("guided_corrected_delayed")),
            ):
                results[label+"_conditional"] = raw/den
                results[label+"_native_weight_fraction"] = raw/W
                results[label+"_mean_W_contribution"] = raw
                results[label+"_K_over_V_squared"] = norm*raw
            for measure in STATS:
                for mode in ("skip",*MODES):
                    x = moment(f"{mode}_{measure}")
                    results[f"{mode}_{measure}_conditional"] = x/den
                    results[f"{mode}_{measure}_K_over_V_squared"] = norm*x
                for first,second in (("guided","skip"),("control","skip"),("guided","control")):
                    raw = moment(f"{first}_{measure}")-moment(f"{second}_{measure}")
                    key = f"{first}_minus_{second}_{measure}"
                    results[key+"_conditional"] = raw/den
                    results[key+"_native_weight_fraction"] = raw/W
                    results[key+"_mean_W_contribution"] = raw
                    results[key+"_K_over_V_squared"] = norm*raw
            for key in (*EXTRA[:8],*(f"parent_{i}_quota" for i in range(8)),
                        "guided_distinct_open","control_distinct_open"):
                results[key+"_conditional_mean"] = moment(key)/den
            groups[group] = results
    return groups


def summarize(samples):
    cov,_,refs,_ = PREVIOUS["REFERENCE"]["baseline"]("periodic",SIDE)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    rows, raw = zip(*samples)
    stats = [moments(s) for s in rows]
    names = list(stats[0])
    means = np.asarray([[row[key] for key in names] for row in stats])
    integrated,V = means.mean(axis=0),variance.mean()
    center = statistic(dict(zip(names,integrated)),V)
    schemes = [((means.sum(axis=0)-means)/(len(means)-1),True),
               ((variance.sum()-variance)/(len(variance)-1),False)]
    squared = {group: np.zeros(len(values)) for group,values in center.items()}
    for deletions,geometry in schemes:
        scored = [statistic(dict(zip(names,row)),V) if geometry else
                  statistic(dict(zip(names,integrated)),row) for row in deletions]
        for group,target in squared.items():
            target[:] += (len(deletions)-1)*np.asarray([tuple(scores[group].values()) for scores in scored]).var(axis=0)
    estimates = {
        group: {key: {"value": float(value), "chain_se": float(error)}
                for (key,value),error in zip(values.items(),np.sqrt(squared[group]))}
        for group,values in center.items()
    }
    data = np.concatenate(rows)
    denominators, trace_counts = {}, {}
    for arm in ARMS:
        w, after = arm_weights(data,arm), width16_columns(data,arm)
        denominators[arm] = {key: PREVIOUS["support"](w*mask) for key,mask in stratum_masks(data,arm).items()}
        trace_counts[arm] = {key: int(after[key].sum()) for key in EXTRA[:8]}
        for mode in MODES:
            trace_counts[arm][f"{mode}_newly_joined"] = int((after[f"{mode}_joined"]-baseline_columns(data,arm)["joined"]).sum())
        trace_counts[arm]["physical_bonds_open_in_either_branch_sum_over_draws"] = int(
            (after["guided_open"]+after["control_open"]-after["shared_open"]).sum())
    return {"raw": raw, "normalization_audit_raw": refs, "native_window_variance": float(V),
            "estimates": estimates, "exact_weight_denominators": denominators,
            "physical_edge_totals_and_newly_joined": trace_counts}


def audit_existing_width16(previous, samples):
    if "same_width16_before_exact_audit" in previous:
        return previous["same_width16_before_exact_audit"]
    columns = previous["raw_binary_layout"]["columns"]
    if len(columns) >= len(COLUMNS):
        return None
    offsets = [IDX[name] for name in columns]
    prior = []
    for (sample,after), before in zip(samples,previous["raw"],strict=True):
        data = np.fromfile(OUTPUT/before["data"],dtype="=f8").reshape(KEPT,len(columns))
        if not np.array_equal(sample[:,offsets],data):
            raise ValueError(f"opportunity calculation changed a saved width-16 observation at {before['data']}")
        for key in ("replay_audit","opened_physical_edges_by_draw_arm"):
            if (OUTPUT/before[key]).read_bytes() != (OUTPUT/after[key]).read_bytes():
                raise ValueError(f"opportunity calculation changed saved physical-edge replay at {before[key]}")
        prior.append(before["data"])
    return {"source_digest": previous["source_digest"], "unchanged_width16_raw_rows": prior,
            "all_prior_opened_edge_traces_match": True}


def write_report(path, report):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(path)


def recompute_existing_report(path):
    report = json.loads(path.read_text())
    if report["format"] != FORMAT or tuple(report["raw_binary_layout"]["columns"]) != COLUMNS:
        raise ValueError("the existing report must contain the recorded exact width-16 probability")
    samples = [
        (np.fromfile(OUTPUT/raw["data"],dtype="=f8").reshape(KEPT,len(COLUMNS)),raw)
        for raw in report["raw"]
    ]
    summary = summarize(samples)
    for group,old in report["estimates"].items():
        for name,entry in old.items():
            for metric,value in entry.items():
                if not np.isclose(summary["estimates"][group][name][metric],value,rtol=1e-12,atol=1e-15):
                    raise ValueError(f"postprocessing changed the saved estimate {group}/{name}")
    report.update(summary)
    report["terminal_immediate_coin_correction"] = TERMINAL_CORRECTION
    write_report(path,report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    parser.add_argument("--output",type=Path,default=OUTPUT/"height-tube-return-width16-result.json")
    parser.add_argument("--from-existing-rows", action="store_true",
                        help="recompute the report from its recorded raw files, with no replay")
    options = parser.parse_args()
    if options.output.resolve() == BASELINE.resolve():
        parser.error("the paired width16 result must preserve the original report")
    if options.from_existing_rows:
        recompute_existing_report(options.output)
        return
    old = json.loads(BASELINE.read_text())
    old_case = next(case for case in old["cases"] if case["L"] == SIDE)
    if tuple(old["raw_binary_layout"]["columns"]) != BASE_FIELDS:
        raise ValueError("archived width-8 report layout no longer matches")
    binary,digest = PREVIOUS["build"]()
    start = monotonic()
    observed = [None]*len(old_case["raw"])
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        tasks = {pool.submit(replay,binary,OUTPUT/entry["archived_chain"],entry): i
                 for i,entry in enumerate(old_case["raw"])}
        for task in as_completed(tasks):
            i = tasks[task]
            observed[i] = task.result()
            print(f"L32 width16 replay {i:02d} verified",flush=True)
    elapsed, workers = monotonic()-start, options.workers
    saved = binary.parent/"width16-execution-meta.json"
    if saved.is_file():
        info = json.loads(saved.read_text())
        elapsed, workers = info["wall_seconds"],info["workers"]
    result = {
        "format": FORMAT, "source_digest": digest, "L": SIDE, "retained_per_chain": KEPT,
        "beta": PREVIOUS["BETA"], "boundary": "periodic", "wall_seconds": elapsed, "workers": workers,
        "recorded_baseline_width8": BASELINE.name,
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64", "columns": COLUMNS},
        "selection": "Freeze both source components and all other components on the same reached width-8 graph. If sources still separate, each width-16 parent can examine only previously unprobed transverse bonds crossing its width-8 sub-blocks and the arrived components. The guided arm chooses all such bonds touching one of the two source components. The equal-budget control chooses an unbiased subset of the same size within that parent, including any guided bonds if selected.",
        "coupling": "The two width-16 arms use identical independent physical-edge Bernoulli coins of probability tanh(beta)^2, concealed from both choices. Contract only drawn-open bonds after the selection has been frozen. Transfer the exact reached components to the same axial terminal certificate max(pi,B) as in the skipped branch, with no additional transverse or axial draws. The decoder correction is identically the previously recorded q0.",
        "physical_edge_trace": "Each line is draw, arm identifier (0 true, 1 decoded), guided open count, sorted guided physical edge IDs, control open count, sorted control IDs. Edge IDs use the original native lattice convention 3*site+axis with axes x,y,z numbered 0,1,2.",
        "comparison": "All arms share the original archived draws. A_disjoint_width8 uses the original width-8 denominator. A_disjoint_odd is the earlier same-column and unjoined stratum. Conditional rates normalize within each named stratum. The normalized contribution is 2*E[W*score]/V^2, with the same q0 correction for decoded scores. Errors delete whole matched chains and independently delete the normalization-audit chains.",
        "exact_B16": "Every selected guided bond touches one of the two source components of the frozen width-8 graph. Hence no simple source-to-source path of length greater than two is needed to determine whether the guided width-16 layer succeeds. With the same independent p on these frozen bonds, compute the full conditional probability B16 as 1−(1−q_ST) product_C(1−q_SC*q_CT), and count direct and two-bond candidates before any coin is read. On a graph already joined at width 8 the probability is one and the incremental contribution is zero.",
        "terminal_immediate_coin_correction": TERMINAL_CORRECTION,
        **summarize(observed),
    }
    if options.output.is_file():
        previous = json.loads(options.output.read_text())
        audit = audit_existing_width16(previous,observed)
        if audit is not None:
            result["same_width16_before_exact_audit"] = audit
    write_report(options.output,result)


if __name__ == "__main__":
    main()

# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare fixed strong, middle and native rates on the same axial forest reports."""

import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
from hashlib import sha256
import json
from math import sqrt,tanh
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"height-neutral-tree"
TREE = runpy.run_path(str(HERE/"height-neutral-tree-run.py"))
FULL = OUTPUT/"height-neutral-tree-full-result.json"
NEUTRAL = OUTPUT/"height-neutral-port-result.json"
FORMAT = "height-neutral-tree-strong/1"
SIDE,KEPT = 32,512
BETA = .221654626
P = tanh(BETA)**2
HEAD = TREE["HEAD"]
FIELDS = ("P_strong","P_middle","P_native","delta_D","reachable","native_hit","short_loss","twice_loss",
          "mutable_frozen","mutable_after_fixed","mutable_touching_expanded_source","fixed_tried","fixed_open",
          "fixed_hit","path_length","tree_edges","rejected_edges")
COLUMNS = (*HEAD,*FIELDS)


def build(reference):
    source = HERE/"height-neutral-tree-strong.cpp"
    old = RAW/reference["source_digest"]
    names = ("height-neutral-tree-forest.inc","height-neutral-tree-input.inc","height-neutral-tree-replay.inc")
    includes = [(old/name).read_bytes() for name in names]
    digest = sha256(source.read_bytes()+b"".join(includes)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-neutral-tree-strong"
    if not binary.exists():
        for name,data in zip(names,includes):
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,index,previous,old,previous_columns,old_columns):
    meta = json.loads((OUTPUT/old["archived_chain"]).read_text())["metadata"]
    fine,neutral,legacy = (old[name] for name in ("shared_fine_coins","new_neutral_coins",
                                                "shared_previous_width16_transverse_coins"))
    stem = binary.parent/f"L32-strong-axial-replay-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,SIDE,*meta["seeds"],meta["burn"],KEPT,meta["kept"]//16,fine,neutral,legacy,
                previous["neutral_clock_seed"],a,b)
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    old_full = np.fromfile(OUTPUT/previous["data"],dtype="=f8").reshape(KEPT,len(previous_columns))
    old_neutral = np.fromfile(OUTPUT/old["data"],dtype="=f8").reshape(-1,len(old_columns))[:KEPT]
    if (not np.isfinite(sample).all() or not np.array_equal(sample[:,:len(HEAD)],old_full[:,:len(HEAD)])
            or audit.read_bytes() != (OUTPUT/previous["audit"]).read_bytes()):
        raise ValueError(f"the finite strong endpoint changed its native width-8 sample at {data}")
    col = {name: sample[:,i] for i,name in enumerate(COLUMNS)}
    col["archived_full_tree_native"] = old_full[:,previous_columns.index("corrected")]
    col["archived_full_neutral_native"] = old_neutral[:,old_columns.index("full_32_B")]
    if not np.array_equal(col["native_hit"],old_full[:,previous_columns.index("real")]):
        raise ValueError(f"the native strong-tree threshold differs from the archived original physical graph at {data}")
    strong,middle,native,delta = (col[name] for name in ("P_strong","P_middle","P_native","delta_D"))
    if (np.any(native<0) or np.any(native>middle) or np.any(middle>strong) or np.any(strong>1)
            or np.any(delta<0) or not np.allclose(native,strong*np.exp(-delta),rtol=1e-12,atol=1e-14)
            or np.any(col["mutable_after_fixed"]>col["mutable_frozen"])):
        raise ValueError(f"the three rates did not share the same frozen tree law at {data}")
    return col,{
        "data": str(data.relative_to(OUTPUT)),"replay_audit": str(audit.relative_to(OUTPUT)),
        "same_original_current_archive": old["archived_chain"],"native_threshold_full_tree_check": previous["data"],
        "native_ports_integrated_check": old["data"],"same_neutral_clock_seed": previous["neutral_clock_seed"],
    }


def moments(col):
    w = col["W"]
    result = {"W": w.mean()}
    for group,mask in TREE["domains"](col).items():
        weight = w*mask
        success_weight = weight*col["P_strong"]
        summary = {
            "denominator": weight.mean(),
            **{key: (weight*col[key]).mean() for key in (
                "P_strong","P_middle","P_native","archived_full_tree_native","archived_full_neutral_native",
                "native_hit","reachable","fixed_hit","mutable_frozen","mutable_after_fixed",
                "mutable_touching_expanded_source","fixed_open")},
            "low_loss": (success_weight*col["short_loss"]).mean(),
            "double_loss": (success_weight*col["twice_loss"]).mean(),
            "weighted_delta_D": (success_weight*col["delta_D"]).mean(),
        }
        result.update({group+"_"+key: value for key,value in summary.items()})
    return result


def statistic(row,V):
    W, scale = row["W"],2/V**2
    result = {"native_variance": {"V":V,"mean_W":W}}
    for group in ("all_native_weight","A_disjoint_width8","A_disjoint_width8_initial_B0",
                  "A_disjoint_width8_initial_B_positive"):
        def get(key):
            return row[group+"_"+key]

        den = get("denominator")
        group_result = {"stratum_weight_fraction": den/W}
        def put(name,value):
            group_result[name+"_conditional"] = value/den if den else np.nan
            group_result[name+"_native_weight_fraction"] = value/W
            group_result[name+"_K_over_V_squared"] = scale*value

        for label in ("P_strong","P_middle","P_native","archived_full_tree_native","archived_full_neutral_native",
                      "native_hit","reachable","fixed_hit","mutable_frozen","mutable_after_fixed",
                      "mutable_touching_expanded_source","fixed_open"):
            put(label,get(label))
        for first,second in (("P_strong","P_native"),("P_strong","P_middle"),("P_middle","P_native"),
                             ("P_native","archived_full_tree_native"),("P_native","archived_full_neutral_native"),
                             ("native_hit","P_native")):
            put(first+"_minus_"+second,get(first)-get(second))
        strong_mass = get("P_strong")
        for key,numerator in (
            ("P_native_over_P_strong_weighted_mean_ratio",get("P_native")),
            ("P_middle_over_P_strong_weighted_mean_ratio",get("P_middle")),
            ("delta_D_at_most_log_under_strong_success_weight",get("low_loss")),
            ("delta_D_at_most_twice_log_under_strong_success_weight",get("double_loss")),
            ("delta_D_mean_under_strong_success_weight",get("weighted_delta_D")),
        ):
            group_result[key] = numerator/strong_mass if strong_mass else np.nan
        result[group] = group_result
    return result


def summarize(jobs):
    cov,_,refs,_ = TREE["PREVIOUS"]["PREVIOUS"]["REFERENCE"]["baseline"]("periodic",SIDE)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    rows,raw = zip(*jobs)
    groups = [moments(row) for row in rows]
    names = list(groups[0])
    means = np.stack([tuple(item.values()) for item in groups])
    avg,V = means.mean(axis=0),variance.mean()
    point = statistic(dict(zip(names,avg)),V)
    square = {group: np.zeros(len(values)) for group,values in point.items()}
    for block,replayed in ((means,True),(variance,False)):
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        trial = [statistic(dict(zip(names,v)),V) if replayed else statistic(dict(zip(names,avg)),v) for v in deleted]
        for group,target in square.items():
            target[:] += (len(block)-1)*np.asarray([tuple(s[group].values()) for s in trial]).var(axis=0)
    estimates = {group: {
        name: {"value": float(value) if np.isfinite(value) else None,
               "chain_se": float(error) if np.isfinite(error) else None}
        for (name,value),error in zip(values.items(),np.sqrt(square[group]))
    } for group,values in point.items()}
    collated = {key: np.concatenate([row[key] for row in rows]) for key in rows[0]}
    support = TREE["PREVIOUS"]["PREVIOUS"]["support"]
    weights = {}
    for domain,mask in TREE["domains"](collated).items():
        w = collated["W"]*mask
        weights[domain] = {"original": support(w), "P_strong": support(w*collated["P_strong"]),
                           "P_native": support(w*collated["P_native"]),
                           "strong_success_with_delta_D_at_most_twice_log": support(
                               w*collated["P_strong"]*collated["twice_loss"])}
    return {"raw": raw,"normalization_audit_raw": refs,"estimates": estimates,"source_weight_and_ESS": weights,
            "verified_original_physical_threshold_rows": len(collated["W"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    parser.add_argument("--output",type=Path,default=OUTPUT/"height-neutral-tree-strong-result.json")
    args = parser.parse_args()
    full,neutral = (json.loads(path.read_text()) for path in (FULL,NEUTRAL))
    binary,digest = build(full)
    old_rows = next(case["raw"] for case in neutral["cases"] if case["L"]==SIDE)
    full_rows = full["cases"][0]["raw"]
    completed = [None]*8
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,i,f,n,full["raw_binary_layout"]["columns"],
                                  neutral["raw_binary_layout"]["columns"]): i for i,(f,n) in enumerate(zip(full_rows,old_rows,strict=True))}
        for task in as_completed(pending):
            i = pending[task]
            completed[i] = task.result()
            print(f"L32 strong axial replay {i:02d} verified",flush=True)
    elapsed,workers = monotonic()-start,args.workers
    timing = binary.parent/"execution-meta.json"
    if timing.is_file():
        cached = json.loads(timing.read_text())
        elapsed,workers = cached["wall_seconds"],cached["workers"]
    plus = 1-P/2
    report = {
        "format": FORMAT,"source_digest": digest,"L": SIDE,"beta": BETA,"boundary": "periodic",
        "archived_chains": len(completed),"retained_per_chain": KEPT,"workers": workers,"wall_seconds": elapsed,
        "fixed_rate": P,"adjustable_three_rates": {"strong": plus,"middle": sqrt(P*plus),"native": P},
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64","columns": COLUMNS},
        "frozen_adjustable_set": "After the unchanged width-4 and width-8 transverse exposures, only untested x-direction bonds with neither endpoint in the two arrived source components belong to E_*. Contract all other unexposed bonds with their native threshold bits. Keep E_* fixed during this contraction.",
        "exact_tree_rates": "On the resulting quotient carry the Kruskal forest for E_* through the width-eight, width-sixteen and width-thirty-two cohorts. Use the same uniform neutral clocks as in the full-key reference. On the final source tree path each factor is min(1,t/c_f), with c_f determined by final off-tree clocks. The three scores use exactly the same tree and caps. When the unmodified bonds have joined the sources, all three scores are one. If the mutable quotient has no source path all three scores are zero.",
        "native_check": "The p-threshold event on the strong-end experiment equals that of the archived full-key original graph on every replayed row. Its conditional probability P_native has the same expectation as the other native conditional scores, with paired finite-chain differences reported.",
        "loss_weights": "Report the ratio of E[W P_native] to E[W P_strong] within each named stratum. The delta-D tail uses weights W P_strong, so rows with no strong-route weight contribute zero. Delta D is minus the log of P_native/P_strong on the common final tree.",
        "error": "Standard errors delete the same complete archived chains across all three rates. For K/V^2 an independent original variance audit is also jackknifed.",
        **summarize(completed),
    }
    pending = args.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(args.output)


if __name__ == "__main__":
    main()

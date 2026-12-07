# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare neutral-component matching with all neutral updates on saved currents."""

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
OUTPUT = HERE.parent / "output"
PREVIOUS = runpy.run_path(str(HERE/"height-tube-return-run.py"))
BASELINE = OUTPUT/"height-tube-return-result.json"
RAW = OUTPUT/"raw"/"height-neutral-port"
FORMAT = "height-neutral-port/1"
KEPT = 1024
BETA = .221654626
ARMS = ("full","guided")
WIDTHS = (8,16,32)
HEAD = ("W","A","joined_odd","joined_fine4","joined_fine8","fine4_open_coins","fine8_open_coins",
        "direct_ports","left_ports","right_ports")
SNAPSHOT = ("B","hard","dual_port_components")
COUNTS = ("tested_edges","opened_edges","component_merges","positive_bundles","retained_bundles")
RECORD = (*SNAPSHOT,*COUNTS)
COLUMNS = (*HEAD,*(f"initial_{key}" for key in SNAPSHOT),
           *(f"{arm}_{width}_{key}" for arm in ARMS for width in WIDTHS for key in RECORD))
IDX = {name: i for i,name in enumerate(COLUMNS)}


def seed(key):
    return int.from_bytes(sha256(key.encode()).digest()[:8],"big")


def build(baseline):
    cpp, original = HERE/"height-neutral-port.cpp", HERE/"current-geometry-sampler.cpp"
    saved = OUTPUT/"raw"/"height-tube-return"/baseline["source_digest"]/"height-tube-return-replay.inc"
    digest = sha256(cpp.read_bytes()+original.read_bytes()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-neutral-port"
    if not binary.exists():
        (folder/"height-neutral-port-replay.inc").write_bytes(saved.read_bytes())
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic",
                        "-I",str(folder),str(cpp),"-o",str(pending)],check=True)
        pending.replace(binary)
    subprocess.run([binary,"--self-test"],check=True)
    return binary,digest


def replay(binary,side,index,old,old_columns):
    archive = OUTPUT/old["archived_chain"]
    metadata = json.loads(archive.read_text())["metadata"]
    fine = old["independent_transverse_seed"]
    neutral = seed(f"{FORMAT}:{side}:{index}:neutral")
    legacy = seed(f"height-tube-return-width16/1:32:{index}:physical-coins")
    stem = binary.parent/f"L{side}-replay-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        raw_p, audit_p = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,side,*metadata["seeds"],metadata["burn"],KEPT,metadata["kept"]//16,fine,neutral,legacy,raw_p,audit_p)
        subprocess.run([str(arg) for arg in args],check=True)
        raw_p.replace(data)
        audit_p.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    reference = np.fromfile(OUTPUT/old["data"],dtype="=f8").reshape(KEPT,len(old_columns))
    checked = ("W","true_A","true_joined_odd","true_joined_fine4","true_joined_fine8",
               "fine4_open_coins","fine8_open_coins")
    if (not np.array_equal(sample[:,:len(checked)],reference[:,[old_columns.index(k) for k in checked]])
            or audit.read_bytes() != (OUTPUT/old["replay_audit"]).read_bytes()):
        raise ValueError(f"width-8 graph replay differs from the saved fine layer at {data}")
    if not np.isfinite(sample).all() or np.any(sample < 0):
        raise ValueError(f"invalid neutral path record at {data}")
    original_b = sample[:,IDX["initial_B"]]
    original_hard = sample[:,IDX["initial_hard"]]
    if np.any((original_b > 0) != original_hard):
        raise ValueError("hard event and initial port support disagree")
    for arm in ARMS:
        before_b,before_hard = original_b,original_hard
        for width in (k for k in WIDTHS if k <= side):
            now,hard,opened,merges,tested = (sample[:,IDX[f"{arm}_{width}_{label}"]]
                                           for label in ("B","hard","opened_edges","component_merges","tested_edges"))
            if (np.any(now>1) or np.any(now+1e-14<before_b) or np.any(hard<before_hard)
                    or np.any((now>0)!=hard) or np.any(merges>opened) or np.any(opened>tested)):
                raise ValueError(f"invalid neutral-stage probabilities at {data}")
            before_b,before_hard = now,hard
    first,second = (sample[:,[IDX[f"{arm}_8_{key}"] for key in RECORD]] for arm in ARMS)
    if not np.array_equal(first,second):
        raise ValueError(f"width-8 full and guided paths must agree at {data}")
    for width in (k for k in WIDTHS if k <= side):
        full = sample[:,IDX[f"full_{width}_B"]]
        guided = sample[:,IDX[f"guided_{width}_B"]]
        if np.any(full+1e-14<guided):
            raise ValueError(f"same-coins neutral comparison violated at {data}")
    original = json.loads(archive.read_text())
    prior_bins = np.asarray(original["bins"])[:KEPT//(metadata["kept"]//16)]
    old_full = prior_bins[:,metadata["columns"].index("weighted_meet")].mean()
    return sample,old_full,{
        "archived_chain": old["archived_chain"], "earlier_width8_records": old["data"],
        "archived_seeds": metadata["seeds"], "shared_fine_coins": fine, "new_neutral_coins": neutral,
        "shared_previous_width16_transverse_coins": legacy if side == 32 else None,
        "data": str(data.relative_to(OUTPUT)), "archived_replay_audit": str(audit.relative_to(OUTPUT)),
    }


def domains(sample):
    disjoint = (sample[:,IDX["A"]] > 0) & (sample[:,IDX["joined_fine8"]] == 0)
    initial_zero = sample[:,IDX["initial_hard"]] == 0
    return {"all_native_weight": sample[:,IDX["W"]] > 0,
            "A_disjoint_width8": disjoint,
            "A_disjoint_width8_initial_B0": disjoint & initial_zero,
            "A_disjoint_width8_initial_B_positive": disjoint & ~initial_zero}


def moments(sample,old_full,side):
    W = sample[:,IDX["W"]]
    initial = sample[:,IDX["initial_B"]]
    initial_hard = sample[:,IDX["initial_hard"]]
    out = {"W": W.mean(),"archived_full": old_full}
    for domain,mask in domains(sample).items():
        w = W*mask
        prefix = domain+"_"
        out[prefix+"denominator"] = w.mean()
        out[prefix+"initial_B"] = (w*initial).mean()
        out[prefix+"initial_hard"] = (w*initial_hard).mean()
        for width in (k for k in WIDTHS if k <= side):
            full = sample[:,IDX[f"full_{width}_B"]]
            guided = sample[:,IDX[f"guided_{width}_B"]]
            out[prefix+f"path_gap_{width}"] = (w*np.maximum(full-guided,0)).mean()
        for arm in ARMS:
            previous,previous_hard = initial,initial_hard
            for width in (k for k in WIDTHS if k <= side):
                p = prefix+f"{arm}_{width}_"
                fields = {key: sample[:,IDX[f"{arm}_{width}_{key}"]] for key in RECORD}
                B,hard = fields["B"],fields["hard"]
                gain,total = B-previous,B-initial
                extras = {
                    "B_gain_this_width": gain,
                    "B_gain_since_initial": total,
                    "new_hard_this_width": hard-previous_hard,
                    "new_hard_since_initial": hard-initial_hard,
                    "B_gain_this_width_new_opportunity": gain*(previous_hard==0),
                    "B_gain_this_width_existing_opportunity": gain*(previous_hard>0),
                    "B_gain_since_initial_new_opportunity": total*(initial_hard==0),
                    "B_gain_since_initial_existing_opportunity": total*(initial_hard>0),
                }
                out.update({p+label: (w*value).mean() for label,value in (fields|extras).items()})
                previous,previous_hard = B,hard
    return out


def statistic(row,V,side):
    W, norm = row["W"],2/V**2
    result = {
        "normalization": {"V": V, "mean_native_weight": W, "archived_full_K_over_V_squared": norm*row["archived_full"]},
    }
    for domain in ("all_native_weight","A_disjoint_width8","A_disjoint_width8_initial_B0",
                   "A_disjoint_width8_initial_B_positive"):
        def get(key):
            return row[f"{domain}_{key}"]

        den = get("denominator")
        group = {"stratum_weight_fraction": den/W}
        def decompose(key,value):
            group[key+"_conditional"] = value/den if den else np.nan
            group[key+"_native_weight_fraction"] = value/W
            group[key+"_K_over_V_squared"] = norm*value

        decompose("initial_B",get("initial_B"))
        group["initial_hard_conditional"] = get("initial_hard")/den if den else np.nan
        for width in (k for k in WIDTHS if k <= side):
            decompose(f"path_gap_full_minus_guided_{width}",get(f"path_gap_{width}"))
        for arm in ARMS:
            for width in (k for k in WIDTHS if k <= side):
                stage = f"{arm}_{width}_"
                decompose(stage+"B",get(stage+"B"))
                for name in ("B_gain_this_width","B_gain_since_initial","B_gain_this_width_new_opportunity",
                             "B_gain_this_width_existing_opportunity","B_gain_since_initial_new_opportunity",
                             "B_gain_since_initial_existing_opportunity"):
                    decompose(stage+name,get(stage+name))
                for name in ("hard","new_hard_this_width","new_hard_since_initial","dual_port_components",*COUNTS):
                    group[stage+name+"_conditional"] = get(stage+name)/den if den else np.nan
        result[domain] = group
    return result


def summarize(side, jobs):
    data,archived,records = zip(*jobs)
    cov,_,refs,_ = PREVIOUS["REFERENCE"]["baseline"]("periodic",side)
    variances = np.trace(cov,axis1=1,axis2=2)/4
    stats = [moments(sample,native,side) for sample,native in zip(data,archived)]
    keys = list(stats[0])
    means = np.asarray([[item[key] for key in keys] for item in stats])
    avg, V = means.mean(axis=0),variances.mean()
    point = statistic(dict(zip(keys,avg)),V,side)
    deletion_sets = ((means,True),(variances,False))
    square = {key: np.zeros(len(values)) for key,values in point.items()}
    for block,geometry in deletion_sets:
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        individual = [statistic(dict(zip(keys,item)),V,side) if geometry else
                      statistic(dict(zip(keys,avg)),item,side) for item in deleted]
        for group,target in square.items():
            target[:] += (len(block)-1)*np.asarray([tuple(item[group].values()) for item in individual]).var(axis=0)
    estimates = {group: {
        key: {"value": float(v) if np.isfinite(v) else None,
              "chain_se": float(e) if np.isfinite(e) else None}
        for (key,v),e in zip(values.items(),np.sqrt(square[group]))
    } for group,values in point.items()}
    rows = np.concatenate(data)
    W = rows[:,IDX["W"]]
    supports = {key: PREVIOUS["support"](W*mask) for key,mask in domains(rows).items()}
    gaps = {}
    for width in (k for k in WIDTHS if k <= side):
        full = rows[:,IDX[f"full_{width}_B"]]
        guided = rows[:,IDX[f"guided_{width}_B"]]
        delta = full-guided
        gaps[width] = {"minimum_raw_pair_difference": float(delta.min()),
                       "roundoff_clips": int(np.count_nonzero(delta<0)),
                       "paired_gap_support": PREVIOUS["support"](W*np.maximum(delta,0))}
    return {"L": side,"raw": records,"normalization_audit_raw": refs,"estimates": estimates,
            "original_weight_and_ESS": supports,"paired_path_gap_audit": gaps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    parser.add_argument("--output", type=Path,default=OUTPUT/"height-neutral-port-result.json")
    options = parser.parse_args()
    baseline = json.loads(BASELINE.read_text())
    binary,digest = build(baseline)
    cases = {row["L"]: [None]*len(row["raw"]) for row in baseline["cases"]}
    start = monotonic()
    with ThreadPoolExecutor(max_workers=options.workers) as workers:
        pending = {workers.submit(replay,binary,case["L"],i,case["raw"][i],
                                  baseline["raw_binary_layout"]["columns"]): (case["L"],i)
                   for i in range(8) for case in baseline["cases"]}
        for task in as_completed(pending):
            L,i = pending[task]
            cases[L][i] = task.result()
            print(f"L{L} neutral-port archive {i:02d} verified",flush=True)
    wall,workers = monotonic()-start,options.workers
    meta = binary.parent/"execution-meta.json"
    if meta.is_file():
        recorded = json.loads(meta.read_text())
        wall,workers = recorded["wall_seconds"],recorded["workers"]
    report = {
        "format": FORMAT,"source_digest": digest,"beta": BETA,"boundary": "periodic",
        "retained_per_chain": KEPT,"independent_chains_per_size": 8,
        "wall_seconds": wall,"workers": workers,"original_width8_report": BASELINE.name,
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64","columns": COLUMNS},
        "port_law": "Freeze source components S and T after replaying the original transverse layers. All odd and previously tested transverse bonds retain their original status. Still-untested edges incident on S or T are reserved as ports and their coins are never used. A neutral component has independent access probabilities a=1-(1-p)^m_S and b=1-(1-p)^m_T. Compute the shared direct-bundle and two-port probability B=1-(1-q_ST) product_N(1-a_N b_N). The hard event asks whether the required original bonds exist, and each witnessed hard route carries at least p^2 under the physical port law.",
        "neutral_multiscale": "Assign each untested physical bond to the first dyadic spatial parent containing its endpoints, pooling widths up through eight at width eight. The root includes periodic wrap bonds. All-neutral samples all these neutral keys at native p. The guided arm samples the same complete width-eight cohort, then groups parallel keys within each parent on arrived neutral component pairs. The greedy disjoint matching sorts positive scores, with minimum physical edge as the tie breaker. Sorting the logarithm of q times d divided by the two old failure factors is equivalent to sorting the requested -log(1-ratio).",
        "same_coins": "Each processed key carries its native even-bond Bernoulli coin from a shared stream. The L32 width-16 transverse keys also reuse the previous per-key stream. Matching is decided before any candidate coin is inspected. The guided open graph is a subgraph of the full open graph on every row, so full B dominates guided B. A floating roundoff below 1e-14 is clipped only in the paired path error.",
        "exact_native_endpoint": "After every remaining neutral key has been processed by the all-neutral arm, B is the exact conditional probability of original source connection on the unexposed port bonds. Any successful path either uses a direct source pair bond or runs through one of the fully contracted neutral components.",
        "normalization_and_error": "Use the saved original four-window pair mass W, with K normalized as 2 E[W score]/V^2. Conditional summaries use the exact indicated magnetic weight. Delete whole matched current-chain groups, and independently delete the original variance audit chains. The historic full-current reading is taken only from saved bins.",
        "cases": [summarize(side,cases[side]) for side in (16,32)],
    }
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()

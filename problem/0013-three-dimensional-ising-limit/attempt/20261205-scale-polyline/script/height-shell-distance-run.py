# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure physical enhanced-bond distances on the two archived L32 shells."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import expm1, log1p
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"height-shell-distance"
SHELL = runpy.run_path(str(HERE/"height-neutral-shell-run.py"))
SIDE, KEPT, P = (SHELL[key] for key in ("SIDE","KEPT","P"))
U = -expm1(log1p(-P)/2)
STRONG = .99
B = (P-U)/(STRONG-U)
FORMAT = "height-shell-distance/1"
HEAD = SHELL["COLUMNS"]
FIELDS = ("u_hit","inner_hit","outer_hit","strong_hit","split_native_hit","D","shortest_path_return",
          "best_bundle_return","all_up_to_two_return","best_certificate_return")
COLUMNS = (*HEAD,*FIELDS)
GROUPS = ("all_native_weight","outside_shells_still_disjoint","outside_shells_and_u_still_disjoint")
RETURN = FIELDS[-4:]
CUTOFFS = (1,2,3,4,8,16)


def hooked_shell():
    code,separator,_ = (HERE/"height-neutral-shell.cpp").read_text().partition("\nint main(")
    if not separator:
        raise ValueError("cannot isolate the archived shell observer")

    def insert(before,after):
        nonlocal code
        if code.count(before) != 1:
            raise ValueError(f"shell observer insertion point is ambiguous: {before}")
        code = code.replace(before,after)

    insert("class Probe {", "using ClockObserver = void (*)(void*,const Components&,int,int,"
           "const std::vector<neutral_tree::EdgeClock>&,const std::vector<int>&);\n\nclass Probe {")
    insert("    Row row{};", "    void set_clock_observer(ClockObserver observe,void* context) "
           "{ clocks = observe; clock_context = context; }\n\n    Row row{};")
    insert("private:\n    const Graph& g;", "private:\n    ClockObserver clocks = nullptr;\n"
           "    void* clock_context = nullptr;\n    const Graph& g;")
    insert("        forest.finalize();", "        if (clocks) clocks(clock_context,fixed,U,V,forest.edges,shell_of);\n"
           "        forest.finalize();")
    return code.encode()


def build(reference):
    source = HERE/"height-shell-distance.cpp"
    old = OUTPUT/"raw"/"height-neutral-shell"/reference["source_digest"]
    names = ("height-neutral-tree-forest.inc","height-neutral-tree-input.inc","height-neutral-tree-replay.inc",
             "height-shell-distance-input.inc")
    includes = [(old/name).read_bytes() for name in names[:-1]]+[hooked_shell()]
    digest = sha256(source.read_bytes()+b"".join(includes)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-shell-distance"
    if not binary.exists():
        for name,data in zip(names,includes,strict=True):
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,index,old):
    meta = json.loads((OUTPUT/old["same_original_chain_and_seeds"]).read_text())["metadata"]
    seeds = tuple(old[key] for key in ("archive_fine_coin_seed","archive_neutral_coin_seed",
                                      "archive_width16_coin_seed","shell_clock_seed"))
    stem = binary.parent/f"L32-shell-distance-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,*meta["seeds"],meta["burn"],KEPT,meta["kept"]//16,*seeds,a,b)
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    reference = np.fromfile(OUTPUT/old["data"],dtype="=f8").reshape(KEPT,len(HEAD))
    if (not np.isfinite(sample).all() or not np.array_equal(sample[:,:len(HEAD)],reference)
            or audit.read_bytes()!=(OUTPUT/old["audit"]).read_bytes()):
        raise ValueError(f"the archived shell reports were not reconstructed identically at {data}")
    row = dict(zip(COLUMNS,sample.T))
    d,success = row["D"],row["strong_hit"]>0
    if (not np.array_equal(row["split_native_hit"],row["native_hit"])
            or not np.array_equal(d==0,row["u_hit"]>0) or not np.array_equal(d>=0,success)
            or np.any(d!=np.floor(d)) or np.any(row["u_hit"]>row["split_native_hit"])
            or np.any(row["split_native_hit"]>success) or np.any(row["inner_hit"]>success)
            or np.any(row["outer_hit"]>success) or np.any(row["best_certificate_return"]>success)
            or np.any((row["all_up_to_two_return"]>0)!=(success&(d<=2)))):
        raise ValueError(f"shell distance, physical threshold, or short-route identity failed at {data}")
    return row,{
        "data": str(data.relative_to(OUTPUT)),"audit": str(audit.relative_to(OUTPUT)),
        "same_original_shell_clock_and_reference": old["data"], "source_chain": old["same_original_chain_and_seeds"],
        "shell_clock_seed": old["shell_clock_seed"],
    }


def domains(row):
    valid = row["W"]>0
    outside = valid&(row["outside_hit"]==0)
    return dict(zip(GROUPS,(valid,outside,outside&(row["u_hit"]==0))))


def observables(row):
    d = row["D"]
    success = row["strong_hit"]>0
    inner,outer = row["inner_hit"]>0,row["outer_hit"]>0
    return {
        **{name: row[name] for name in ("u_hit","inner_hit","outer_hit","strong_hit","split_native_hit","strong",*RETURN)},
        "both_alone_hit": inner&outer,"only_joint_enhancement_hits": success&~inner&~outer,
        "strong_hit_after_u_failure": success&(d>0),"strong_indicator_minus_archived_probability": row["strong_hit"]-row["strong"],
        "best_bundle_minus_one_shortest": row["best_bundle_return"]-row["shortest_path_return"],
        "best_certificate_minus_best_path": row["best_certificate_return"]-row["best_bundle_return"],
        **{f"D_at_most_{n}": success&(d<=n) for n in CUTOFFS},
        **{f"shortest_witness_at_most_{n}": row["shortest_path_return"]*(success&(d<=n)) for n in CUTOFFS},
    }


def moments(row,max_d):
    w = row["W"]
    values = observables(row)
    result = {"W": w.mean()}
    for group,mask in domains(row).items():
        weight = w*mask
        histogram = np.bincount(row["D"].astype(int)+1,weights=weight,minlength=max_d+2)/len(w)
        result[group+"_denominator"] = weight.mean()
        result.update({f"{group}_{key}": (weight*value).mean() for key,value in values.items()})
        result.update({f"{group}_hist_{d}": histogram[d+1] for d in range(-1,max_d+1)})
    return result


def statistics(row,V,max_d,score_names):
    W = row["W"]
    result = {"normalization": {"V":V,"mean_W":W}}
    for group in GROUPS:
        def get(key):
            return row[group+"_"+key]

        den,hit = get("denominator"),get("strong_hit")
        stats = {"stratum_weight_fraction": den/W}

        def score(key,value):
            stats[key+"_conditional"] = value/den if den else np.nan
            stats[key+"_K_over_V_squared"] = 2*value/V**2

        for key in score_names:
            score(key,get(key))
        for key in (*RETURN,*(f"D_at_most_{d}" for d in CUTOFFS)):
            stats[key+"_over_strong_weight"] = get(key)/hit if hit else np.nan
        histogram = np.maximum(0,[get(f"hist_{d}") for d in range(-1,max_d+1)])
        cumulative = np.cumsum(histogram[1:])
        for d in range(-1,max_d+1):
            score(f"D_{d}" if d>=0 else "D_no_route",histogram[d+1])
            if d>=0:
                stats[f"D_{d}_over_strong_weight"] = histogram[d+1]/hit if hit else np.nan
        for q in (.1,.25,.5,.75,.9,.95,.99):
            stats[f"D_q{int(q*100)}_given_strong"] = np.searchsorted(cumulative,q*cumulative[-1]) if hit else np.nan
        result[group] = stats
    return result


def summarize(jobs):
    archive = SHELL["ARCHIVE"]
    cov,_,refs,_ = archive["REFERENCE"]["baseline"]("periodic",SIDE)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    rows,raw = zip(*jobs)
    max_d = int(max(row["D"].max() for row in rows))
    score_names = tuple(observables(rows[0]))
    blocks = [moments(row,max_d) for row in rows]
    names = list(blocks[0])
    means = np.array([tuple(block.values()) for block in blocks])
    avg,V = means.mean(axis=0),variance.mean()

    def estimate(moments,native_variance):
        return statistics(dict(zip(names,moments)),native_variance,max_d,score_names)

    point = estimate(avg,V)
    square = {group: np.zeros(len(values)) for group,values in point.items()}
    for block,replayed in ((means,True),(variance,False)):
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        trial = [estimate(v,V) if replayed else estimate(avg,v) for v in deleted]
        for group,errors in square.items():
            errors += (len(block)-1)*np.array([tuple(row[group].values()) for row in trial]).var(axis=0)
    estimates = {group: {
        key: {"value": float(value) if np.isfinite(value) else None,
              "chain_se": float(error) if np.isfinite(error) else None}
        for (key,value),error in zip(values.items(),np.sqrt(square[group]))
    } for group,values in point.items()}
    collated = {key: np.concatenate([row[key] for row in rows]) for key in COLUMNS}
    weights = {}
    for group,mask in domains(collated).items():
        weight = collated["W"]*mask
        fields = ("strong_hit","split_native_hit",*RETURN)
        weights[group] = {"original": archive["support"](weight),
                          **{key: archive["support"](weight*collated[key]) for key in fields}}
    return {"raw": raw,"normalization_audit_raw": refs,"estimates": estimates,"source_weight_and_ESS": weights,
            "verified_same_shell_report_and_native_threshold_rows": len(collated["W"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    old = json.loads((OUTPUT/"height-neutral-shell-result.json").read_text())
    binary,digest = build(old)
    start = monotonic()
    jobs = [None]*len(old["raw"])
    with ThreadPoolExecutor(max_workers=args.workers) as worker:
        pending = {worker.submit(replay,binary,i,row): i for i,row in enumerate(old["raw"])}
        for task in as_completed(pending):
            i = pending[task]
            jobs[i] = task.result()
            print(f"L32 physical shell distance {i:02d} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds": monotonic()-start,"workers": args.workers})+"\n")
    results = {
        "format": FORMAT,"source_digest": digest,"L": SIDE,"beta": old["beta"],"boundary": old["boundary"],
        "archived_chains": len(jobs),"retained_per_chain": KEPT,**json.loads(timing.read_text()),
        "shells_in_order": old["shells_in_order"],"reference": "height-neutral-shell-result.json",
        "rates": {"native":P,"u":U,"strong":STRONG,"strong_non_u_retention_at_native":B},
        "coupling": "Replay the identical previous uniform clock of every frozen neutral shell key, including its original p coin. Hold all off-shell and original shell ports fixed at the same native bits. First contract every shell key with clock below u on both shells, then add inner and finally outer keys with clocks in [u,strong). Condition on the three categories (below u, in [u,strong), above strong), under which every strong non-u key retains independently with probability b. The measured p event also uses the clock threshold p and is identical to the archived native event on every row.",
        "distance_and_certificates": "D counts the fewest strong non-u edges between the source components in the u-quotient. D=-1 denotes no path. The chosen shortest physical witness retains with probability b^D. Bundle parallel strong keys between the same quotient components; a bundle of size m retains with probability 1-(1-b)^m. The best bundle path maximizes the product of those probabilities. The all-up-to-two certificate is the exact union of the direct bundle event and the disjoint edge-bundle events via a single third component. These certificates give lower bounds on the return probability; their maximum is selected using only the strong/u shell graph. At D=0 all certificates are one.",
        "shell_channels": "Inner and outer alone each keep the common u-base on both shells and strengthen only the indicated shell. Both alone hit is the intersection; only joint enhancement hits means neither single shell is sufficient but the union of both is.",
        "normalization": "K_over_V_squared always means 2 E[W score]/V^2, with W from all rows and the mask inserted in the numerator. Distance quantiles use W conditional on a strong route in the stated stratum.",
        "error": "Whole-chain matched delete-one jackknife; for K/V^2 also jackknife the independent native variance audit.",
        "raw_binary_layout": {"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS},
        **summarize(jobs),
    }
    dest = OUTPUT/"height-shell-distance-result.json"
    pending_dest = dest.with_suffix(".pending")
    pending_dest.write_text(json.dumps(results,indent=2,allow_nan=False)+"\n")
    pending_dest.replace(dest)


if __name__ == "__main__":
    main()

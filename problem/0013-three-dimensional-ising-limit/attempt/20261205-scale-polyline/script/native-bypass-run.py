# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure cut and odd-bridge certificates on archived periodic source currents."""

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
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"native-bypass"
ARCHIVE = runpy.run_path(str(HERE/"current-geometry-run.py"))
FORMAT = "native-bypass/1"
SIZES = (8,16,32)
KEPT = 512
BETA = ARCHIVE["BETA"]
HEAD = ("W","odd_root_meet","odd_roots_meet_outside_windows","odd_roots_meet_at_sampled_end",
        "odd_roots_meet_only_at_sampled_ends","odd_roots_have_contact_in_windows","odd_union","full_union")
DIRECTIONS = ("delete_12","delete_34","trimmed_delete_12","trimmed_delete_34")
ARMS = {"full":DIRECTIONS[:2],"trimmed":DIRECTIONS[2:]}
FIELDS = ("endpoint_deleted","deletion_disconnects","bridges","rank","certificate","actual")
COLUMNS = (*HEAD,*(f"{arm}_{name}" for arm in DIRECTIONS for name in FIELDS))


def build():
    source = HERE/"native-bypass.cpp"
    current = (HERE/"current-geometry-sampler.cpp").read_text()
    # Post-sampling observer reads only existing FK and odd graphs, before any
    # of the archival path, sprinkling and auditing logic runs.
    hooks = {
        "    Sample read(std::ostream* snapshot, int draw, int quota) {":
            "    using Observer = void (*)(void*,const Sources&,const Sources&,const FKChain&,const FKChain&,"
            "const std::vector<int>&,const std::vector<int>&);\n"
            "    Sample read(std::ostream* snapshot, int draw, int quota, Observer observer=nullptr, void* context=nullptr) {",
        "        parity1.shortest_path(one.first, one.second);":
            "        if (observer) observer(context,one,two,first,second,parity1.odd,parity2.odd);\n"
            "        parity1.shortest_path(one.first, one.second);",
    }
    for before,after in hooks.items():
        if current.count(before)!=1:
            raise ValueError(f"current observer insertion is ambiguous: {before}")
        current = current.replace(before,after)
    current,sep,_ = current.partition("\nint main(")
    if not sep:
        raise ValueError("cannot isolate the current-geometry sampling library")
    digest = sha256(source.read_bytes()+current.encode()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass"
    if not binary.exists():
        (folder/"native-bypass-replay.inc").write_text(current+"\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    subprocess.run([binary,"--self-test"],check=True)
    return binary,digest


def replay(binary,side,index):
    old_kept = ARCHIVE["DRAWS"][side]
    ref = ARCHIVE["RAW"]/"periodic"/f"L{side}"/f"current-geometry-{old_kept}-replica-{index:02d}.json"
    reference = json.loads(ref.read_text())
    meta = reference["metadata"]
    expect = {"format":ARCHIVE["FORMAT"],"boundary":"periodic","L":side,"beta":BETA,"replica":index,"kept":old_kept,
              "columns":list(ARCHIVE["COLUMNS"])}
    if any(meta[k]!=value for k,value in expect.items()):
        raise ValueError(f"incompatible archive for {ref}")
    bin_size = old_kept//16
    stem = binary.parent/f"L{side}-bypass-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,side,*meta["seeds"],meta["burn"],KEPT,bin_size,a,b)
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    old_bins = np.asarray(reference["bins"])[:KEPT//bin_size]
    new_bins = np.loadtxt(audit,ndmin=2)
    if not np.array_equal(old_bins,new_bins) or not np.isfinite(sample).all():
        raise ValueError(f"archive native p-coin/weight reproduction differs at {audit}: {np.max(abs(old_bins-new_bins))}")
    return dict(zip(COLUMNS,sample.T)),{
        "data":str(data.relative_to(OUTPUT)),"complete_native_audit":str(audit.relative_to(OUTPUT)),
        "matched_original_native_reference":str(ref.relative_to(OUTPUT)),"seeds":meta["seeds"],"burn":meta["burn"],
        "matched_16_column_bins":int(new_bins.shape[0]),
    }


def observables(row):
    out = {name:row[name] for name in HEAD if name!="W"}
    for arm in DIRECTIONS:
        d = {name:row[f"{arm}_{name}"] for name in FIELDS}
        cut = d["deletion_disconnects"]
        values = dict(d)
        values.update({"deletion_disconnects_without_endpoint":cut-d["endpoint_deleted"],
                       "certificate_without_endpoint":d["certificate"]-d["endpoint_deleted"],
                       "certificate_from_bridges":d["certificate"]*(1-cut),
                       "all_bridges_odd_check_difference":d["actual"]-d["certificate"],
                       "survives_deletion":1-cut,
                       **{f"rank_{r}":d["rank"]==r for r in range(3)},"rank_ge_3":d["rank"]>=3})
        out.update({f"{arm}_{k}":v for k,v in values.items()})
    for label,(a,b) in ARMS.items():
        for name in values:
            out[f"{label}_mean_{name}"] = .5*out[f"{a}_{name}"]+.5*out[f"{b}_{name}"]
        ranks = sum(out[f"{label}_mean_rank_{r}"] for r in ("0","1","2","ge_3"))
        if not np.array_equal(ranks,out[f"{label}_mean_survives_deletion"]):
            raise ValueError(f"rank bins do not partition the intact-FK rows in {label}")
    return out


def moments(row):
    W = row["W"]
    return {"mean_W": W.mean(),**{k:(W*v).mean() for k,v in observables(row).items()}}


def statistics(row,V):
    mean = row["mean_W"]
    scale = 2/V**2
    result = {"mean_W":mean,"V":V}
    for name,value in row.items():
        if name=="mean_W":
            continue
        if name.endswith("_rank"):
            continue
        result[name+"_fraction_of_native_weight"] = value/mean
        if name in HEAD or name.endswith(("_certificate","_actual","_disconnects","_without_endpoint",
                                          "_certificate_from_bridges","_all_bridges_odd_check_difference")):
            result[name+"_K_over_V_squared"] = scale*value
    for variant in (*DIRECTIONS,*(f"{key}_mean" for key in ARMS)):
        survived = row[variant+"_survives_deletion"]
        for rank in ("0","1","2","ge_3"):
            result[f"{variant}_rank_{rank}_given_survives_deletion"] = row[f"{variant}_rank_{rank}"]/survived
        main = row[variant+"_certificate"]
        result[variant+"_certificate_fraction_of_odd_root_intersection"] = main/row["odd_root_meet"]
        result[variant+"_certificate_fraction_of_full_union"] = main/row["full_union"]
        result[variant+"_endpoint_fraction_of_certificate"] = row[variant+"_endpoint_deleted"]/main
        if variant.startswith("trimmed"):
            result[variant+"_certificate_fraction_of_outside_window_root_intersection"] = main/row["odd_roots_meet_outside_windows"]
    result["trimmed_minus_full_certificate_K_over_V_squared"] = scale*(row["trimmed_mean_certificate"]-row["full_mean_certificate"])
    result["odd_roots_only_at_ends_fraction_of_odd_root_intersection"] = row["odd_roots_meet_only_at_sampled_ends"]/row["odd_root_meet"]
    return result


def support(w):
    sum_w,square = w.sum(),w@w
    return {"positive_draws":int(np.count_nonzero(w)),"weight_sum":float(sum_w),"weight_square_sum":float(square),
            "ESS_before_chain_correction":float(sum_w**2/square) if square else 0.0}


def summarize(side,jobs):
    covariance,_,refs,_ = ARCHIVE["baseline"]("periodic",side)
    variance = np.trace(covariance,axis1=1,axis2=2)/4
    rows,raw = zip(*jobs)
    blocks = [moments(row) for row in rows]
    names = list(blocks[0]); means = np.array([tuple(item.values()) for item in blocks])
    avg,V = means.mean(axis=0),variance.mean()
    point = statistics(dict(zip(names,avg)),V)
    error = np.zeros(len(point))
    for block,replay_group in ((means,True),(variance,False)):
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        trial = [statistics(dict(zip(names,v)),V) if replay_group else statistics(dict(zip(names,avg)),v) for v in deleted]
        error += (len(block)-1)*np.array([tuple(x.values()) for x in trial]).var(axis=0)
    estimate = {key:{"value":float(value),"chain_se":float(err)} for (key,value),err in zip(point.items(),np.sqrt(error),strict=True)}
    combined = {key:np.concatenate([row[key] for row in rows]) for key in COLUMNS}
    W = combined["W"]
    scores = observables(combined)
    weights = {"native":support(W), **{key:support(W*scores[key]) for key in
                ("odd_root_meet","odd_roots_meet_outside_windows","odd_roots_meet_at_sampled_end","full_union",
                 "full_mean_certificate","full_mean_deletion_disconnects","full_mean_certificate_from_bridges",
                 "trimmed_mean_certificate","trimmed_mean_certificate_from_bridges")}}
    return {"L":side,"chains":len(rows),"retained_per_chain":KEPT,"raw":raw,"normalization_archives":refs,
            "estimates":estimate,"source_weight_and_ESS":weights}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    binary,digest = build()
    start = monotonic()
    variants = {side:[None]*8 for side in SIZES}
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,side,i):(side,i) for side in SIZES for i in range(8)}
        for task in as_completed(pending):
            side,i = pending[task]
            variants[side][i] = task.result()
            print(f"L{side} bypass replay {i:02d} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    report = {"format":FORMAT,"boundary":"periodic","beta":BETA,"source_digest":digest,**json.loads(timing.read_text()),
              "certificate":"Use the entire sampled odd source component S in one current. Delete its vertices from the other current's full original source-conditioned FK graph F=tree+non_tree. If the other two exact window endpoints disconnect, give z=1. On an F-S connection collect bridges on the source-to-target DFS path just when low[child]>entry[parent]. Return to original F, remove J, then restore J to count the component deficit and hence r. Score z=1-2^(-r). The actual draw uses the true odd bits only after J and r are determined to check the certified subset.",
              "endpoint_and_window_diagnostic":"Endpoint-deleted refers to either opposite sampled source endpoint in S. Sampled-end contact is genuine odd source-root contact at any of the four sampled sites. The trimmed arm removes only S sites outside the union of the four exact positive bump supports. It retains every vertex in those supports in F and can certify only actual root intersection outside them.",
              "normalization":"All magnetic probabilities are conditioned using W=A12*A34. Normalize scores by 2 E[W score]/V^2 with independent native V. full_mean and trimmed_mean average the two fixed directional scores before weighting. Ratios to actual intersection and differences use paired complete-chain deletions.",
              "archival_check":"An observer leaves original RNG state untouched. Preserve the historical full native tanh(beta)^2 sprinkling and check every 16-column block mean in the first 512 draws against the existing periodic archive.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS,
                                   "rank_sentinel":"-1 when F-S disconnects, no rank then"},
              "cases":[summarize(side,variants[side]) for side in SIZES]}
    dest = OUTPUT/"native-bypass-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

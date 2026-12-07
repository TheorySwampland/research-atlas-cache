# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Calibrate the actual zero-field variance lost at frozen first-blue reports."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
FK = runpy.run_path(str(HERE/"native-bypass-repeat-fk-run.py"))
LAYER = FK["LAYER"]
SIZES,KEPT,GROUPS,SHIFTS = (LAYER[k] for k in ("SIZES","KEPT","GROUPS","SHIFTS"))
RAW = OUTPUT/"raw"/"native-bypass-repeat-physical"
FORMAT = "native-bypass-repeat-physical/1"
REPORTS,WARM,SWEEPS = 16,128,128
MODELS = ("H","full_root","stopped_ball_without_neighborhood","full_root_without_neighborhood")
HEAD = ("shift","draw","trial","first_cut_key",*(f"{name}_isolated_vertices" for name in MODELS[1:]),
        *(f"{name}_deleted_edges" for name in MODELS[1:]))
COLUMNS = (*HEAD,*(f"{start}_{half}_{name}_V" for start in ("hot","cold") for half in ("first","second") for name in MODELS))


def seed(*values):
    return int.from_bytes(sha256(":".join(map(str,(FORMAT,*values))).encode()).digest()[:8],"big")


def build(layer):
    source = HERE/"native-bypass-repeat-physical.cpp"
    old = OUTPUT/"raw"/"native-bypass-repeat-layer"/layer["source_digest"]
    layer_library,separator,_ = (HERE/"native-bypass-repeat-layer.cpp").read_text().partition("\nint main(")
    if not separator:
        raise ValueError("cannot isolate the archived red stopping routine")
    files = {name:(old/name).read_bytes() for name in ("native-bypass-replay.inc","native-bypass-repeat-wide-lib.inc")}
    files["native-bypass-repeat-layer-lib.inc"] = (layer_library+"\n").encode()
    digest = sha256(source.read_bytes()+b"".join(files.values())+(HERE/"native-bypass-repeat.cpp").read_bytes()).hexdigest()[:16]
    directory = RAW/digest
    directory.mkdir(parents=True,exist_ok=True)
    binary = directory/"native-bypass-repeat-physical"
    if not binary.exists():
        for name,content in files.items():
            (directory/name).write_bytes(content)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(directory),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def select(side,reference):
    group = reference["group"]
    sample = np.fromfile(OUTPUT/reference["data"],dtype="=f8").reshape(len(SHIFTS)*KEPT,len(LAYER["COLUMNS"]))
    keys = sample[:,2:].reshape(-1,8,len(LAYER["FIELDS"]))[:,:,0].astype(int)
    w = sample[:,0]*sample[:,1]
    probability = (w[:,None]*(keys<(side//2+1)*side**3)).ravel()
    mass = probability.sum()
    probability /= mass
    choice_seed = seed(side,*group,"weighted-report-draw")
    chosen = np.random.default_rng(choice_seed).choice(probability.size,size=REPORTS,replace=True,p=probability)
    plan = []
    for j,index in enumerate(chosen):
        row,trial = divmod(int(index),8)
        shift,draw = divmod(row,KEPT)
        plan.append({"shift":SHIFTS[shift],"draw":draw,"trial":trial,"first_cut_key":int(keys[row,trial]),
                     "probability_within_group":float(probability[index]),
                     "hot_seed":seed(side,*group,j,"hot-SW"),"cold_seed":seed(side,*group,j,"cold-SW")})
    return plan,float(mass/8),choice_seed


def replay(binary,side,reference,exact,burn):
    a,b = reference["group"]
    stem = binary.parent/f"L{side}-physical-loss-{a:02d}-{b:02d}-r{REPORTS}"
    data = stem.with_suffix(".bin")
    suffix = ("-a.audit","-b.audit","-a-own.bin","-b-own.bin")
    audit = [stem.with_name(stem.name+x) for x in suffix]
    old_audit = [OUTPUT/p for p in reference["verified_source_audits"]]
    plan,mass,choice_seed = select(side,reference)
    path_plan = stem.with_suffix(".plan")
    plan_keys = (*HEAD[:4],"hot_seed","cold_seed")
    plan_text = f"{REPORTS} {WARM} {SWEEPS}\n"+"".join(" ".join(str(row[k]) for k in plan_keys)+"\n" for row in plan)
    if path_plan.exists() and path_plan.read_text()!=plan_text:
        raise ValueError(f"weighted selection differs from the frozen plan {path_plan}")
    path_plan.write_text(plan_text)
    if not all(p.is_file() for p in (data,*audit)):
        partial = stem.with_name(stem.name+"-pending")
        pending = partial.with_suffix(".bin")
        bins = len(old_audit[0].read_bytes().splitlines())
        if not bins or bins!=len(old_audit[1].read_bytes().splitlines()) or KEPT%bins:
            raise ValueError("archived audit bins have changed")
        args = (binary,side,*reference["native_seeds"],*reference["wide_endpoint_parity_seeds"],burn,burn,
                KEPT,KEPT//bins,pending,partial,path_plan)
        subprocess.run([str(x) for x in args],check=True)
        for name,path in zip(suffix,audit,strict=True):
            partial.with_name(partial.name+name).replace(path)
        pending.replace(data)
    for current,previous in zip(audit,old_audit,strict=True):
        if current.read_bytes()!=previous.read_bytes():
            raise ValueError(f"wide-window original replay changed {current}")
    rows = np.fromfile(data,dtype="=f8").reshape(REPORTS,len(COLUMNS))
    expected = np.array([[row[k] for k in HEAD[:4]] for row in plan])
    measured = rows[:,len(HEAD):].reshape(REPORTS,2,2,len(MODELS))
    if (not np.isfinite(rows).all() or not np.array_equal(rows[:,:4],expected) or np.any(measured<=0)
            or np.any(measured>16+1e-10) or np.any(rows[:,5]>rows[:,6]) or np.any(rows[:,6]>rows[:,4])
            or np.any(rows[:,8]>rows[:,9]) or np.any(rows[:,9]>rows[:,7])):
        raise ValueError(f"incorrect physical Hamiltonian mask or source report in {data}")
    for i in range(1,len(MODELS)):
        empty = rows[:,6+i]==0
        if not np.array_equal(measured[empty,:,:,i],measured[empty,:,:,0]):
            raise ValueError(f"an unchanged no-cut Hamiltonian separated under the shared SW coins in {data}")
    fk_data = np.fromfile(OUTPUT/exact["data"],dtype="=f8").reshape(KEPT*len(SHIFTS),len(FK["COLUMNS"]))
    w,score = FK["score_rows"](fk_data)
    if not np.isclose(w@score["first"],mass,rtol=1e-14,atol=0):
        raise ValueError("first-cut report law changed from the full archive")
    exact_num = w@score["exact_full_root"]
    return rows,mass,exact_num,{
        "group":reference["group"],"data":str(data.relative_to(OUTPUT)),"frozen_plan":str(path_plan.relative_to(OUTPUT)),
        "reproduced_source_audits":[str(x.relative_to(OUTPUT)) for x in audit],"selection_seed":choice_seed,
        "selected_reports_with_probabilities":plan,"first_hit_group_magnetic_mass":mass,
        "source_layer":reference["data"],"matched_full_root_exact_reference":exact["data"],
    }


def calculate(averages,weights,old_exact):
    value = np.einsum("a,abcd->bcd",weights/weights.sum(),averages)
    exact = old_exact.sum()/weights.sum()
    avg = value.mean(axis=(0,1))
    hot,cold = value.mean(axis=1)
    early,late = value.mean(axis=0)

    def loss(values):
        return 1-values[1:]/values[0]

    estimate = {name:{"V":avg[i],"cold_minus_hot_V":cold[i]-hot[i],"second_half_minus_first_half_V":late[i]-early[i]}
                for i,name in enumerate(MODELS)}
    for j,name in enumerate(MODELS[1:]):
        estimate[name].update({"absolute_paired_V_loss":avg[0]-avg[j+1],"normalized_loss":loss(avg)[j],
                               "cold_minus_hot_normalized_loss":(loss(cold)-loss(hot))[j],
                               "second_half_minus_first_half_normalized_loss":(loss(late)-loss(early))[j]})
    estimate["full_root"].update({"same_archive_exact_full_root_loss":exact,
                                  "measured_minus_exact_full_root_loss":loss(avg)[0]-exact})
    estimate["comparisons"] = {"full_without_neighborhood_minus_stopped_without_neighborhood":loss(avg)[2]-loss(avg)[1],
                               "full_root_minus_full_without_neighborhood":loss(avg)[0]-loss(avg)[2]}
    return estimate


def summarize(side,jobs):
    rows,weights,exact,raw = zip(*jobs)
    data = np.stack(rows)
    averages = data[:,:,len(HEAD):].reshape(len(GROUPS),REPORTS,2,2,len(MODELS)).mean(axis=1)
    weights,exact = np.asarray(weights),np.asarray(exact)
    center = calculate(averages,weights,exact)
    deleted = [calculate(averages[keep],weights[keep],exact[keep]) for keep in (np.arange(len(weights))!=i for i in range(len(weights)))]
    report = {}
    for name,fields in center.items():
        alternatives = np.array([tuple(x[name].values()) for x in deleted])
        error = np.sqrt((len(GROUPS)-1)*alternatives.var(axis=0))
        report[name] = {key:{"value":float(value),"group_se":float(se)}
                        for (key,value),se in zip(fields.items(),error,strict=True)}
    cov,_,refs,_ = LAYER["WIDE"]["PEEL"]["OLD"]["ARCHIVE"]["baseline"]("periodic",side)
    h = cov.sum(axis=(1,2))
    old_se = h.std(ddof=1)/sqrt(len(h))
    geometry = np.einsum("a,ab->b",weights/weights.sum(),data[:,:,4:len(HEAD)].mean(axis=1))
    return {"L":side,"estimates":report,"original_wide_variance_audit":{"mean":float(h.mean()),"SE":float(old_se),"raw":refs,
             "measured_minus_old":float(center["H"]["V"]-h.mean()),
             "combined_SE":float(np.hypot(old_se,report["H"]["V"]["group_se"]))},
            "mean_removed_geometry":dict(zip(HEAD[4:],geometry.tolist())),"reports_total":REPORTS*len(GROUPS),
            "reports_sampled_with_replacement_by_group":[{"group":r["group"],"distinct_slots":len({
                 tuple(item[k] for k in HEAD[:3]) for item in r["selected_reports_with_probabilities"]})} for r in raw],
            "raw":raw}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    layer,fk,wide = (json.loads((OUTPUT/f).read_text()) for f in (
        "native-bypass-repeat-layer-result.json","native-bypass-repeat-fk-result.json","native-bypass-repeat-wide-result.json"))
    binary,digest = build(layer)
    layered = {case["L"]:case["raw"] for case in layer["cases"]}
    previous = {case["L"]:case["raw"] for case in fk["cases"]}
    results = {side:[None]*len(GROUPS) for side in SIZES}
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        jobs = {workers.submit(replay,binary,side,row,prior,wide["burn_per_native_chain"]):(side,i)
                for side in SIZES for i,(row,prior) in enumerate(zip(layered[side],previous[side],strict=True))}
        for task in as_completed(jobs):
            side,i = jobs[task]
            results[side][i] = task.result()
            print(f"L{side} actual SW variance group {GROUPS[i]} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    report = {"format":FORMAT,"source_digest":digest,"boundary":"periodic","beta":layer["beta"],
              **json.loads(timing.read_text()),"source_layers":"native-bypass-repeat-layer-result.json",
              "paired_exact_reference":"native-bypass-repeat-fk-result.json","reports_per_independent_group":REPORTS,
              "thermalization_per_start_sweeps":WARM,"retained_per_start_sweeps":SWEEPS,"retained_bin_sweeps":SWEEPS//2,
              "report_law":"Within each of the four independent archived groups, draw with replacement from the same time/role slots, conditional on an archived finite first-blue odd cut. Probability is proportional to W_a W_b in that group. Selection never uses second-blue parity or the second cut. Use group masses of the original first-cut law to mix the separate conditional Hamiltonian estimates.",
              "hamiltonians":"For each frozen report keep all vertices and remove exactly the nearest-neighbor interactions touching S, its stopped ball outside the L/16 contact neighborhood, or the whole S outside that neighborhood. Contact uses the first-blue marked component in the first-cut ball. SW uses identical physical bond uniforms and cluster-root site colors across the original host and the three altered hosts. Each marginal uses its original Ising coupling on the surviving bonds. Isolated spins remain in Y and still receive independent FK cluster signs.",
              "thermometry":"Run independent random-spin and aligned-spin initial states for every report. Read the conditional FK sum of squares of Y cluster masses and average the two retained halves in each start. Report both between-start and before-after changes. Normalize the mean paired variance difference by the pooled measured original host variance. The independent old original-host spin audit and the full-root exact archived read are calibration checks.",
              "errors":"Finite Monte Carlo estimates with paired delete-one errors across the four original independent groups; this is not a rigorous confidence lower bound. Within-report SW uses fresh seeds, separate from all native draws.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS},
              "cases":[summarize(side,results[side]) for side in SIZES]}
    dest = OUTPUT/"native-bypass-repeat-physical-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

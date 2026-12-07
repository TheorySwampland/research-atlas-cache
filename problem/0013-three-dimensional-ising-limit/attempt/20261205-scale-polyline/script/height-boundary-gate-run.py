# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay nested surface gates on the original L32 four-window native graphs."""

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
RAW = OUTPUT/"raw"/"height-boundary-gate"
CORE = runpy.run_path(str(HERE/"height-core-spacing-run.py"))
SHELL = CORE["SHELL"]
SIDE, KEPT = (SHELL[name] for name in ("SIDE","KEPT"))
FORMAT = "height-boundary-gate/1"
WIDTHS = (7,6)
DOSES = (0,.25,.5,1,2,4,8)
REPLICAS = 3
DIAGNOSTICS = ("hit","first_root_touches","second_root_touches","neighboring_hubs_connected")
PREFIX = ("end_mask","deep_end_mask","pair_exterior_mask","solid_hit","augmented_hit")
COLUMNS = ("W","native_hit",*(f"b{b}_{field}" for b in WIDTHS for field in (
    *PREFIX,*(f"r{rep}_l{level}_{name}" for rep in range(REPLICAS) for level in range(len(DOSES)) for name in DIAGNOSTICS))))
GEOMETRY_SEED = SHELL["TREE"]["seed"](f"{FORMAT}:L32:geometry")


def build(reference):
    source = HERE/"height-boundary-gate.cpp"
    previous = OUTPUT/"raw"/"height-core-spacing"/reference["source_digest"]
    files = ("height-neutral-tree-forest.inc","height-neutral-tree-input.inc","height-neutral-tree-replay.inc",
             "height-core-spacing-input.inc")
    include = [(previous/name).read_bytes() for name in files]
    digest = sha256(source.read_bytes()+b"".join(include)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-boundary-gate"
    if not binary.exists():
        for name,data in zip(files,include,strict=True):
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def geometry(binary,previous):
    profile = subprocess.check_output([str(binary),"--geometry",str(GEOMETRY_SEED)],text=True)
    selected = {b:[] for b in WIDTHS}
    for line in profile.splitlines():
        b,x,y,z,i,j,k = map(int,line.split())
        selected[b].append({"cell_origin":[x,y,z],"small_core_origin":[i,j,k]})
    chosen = previous["geometry"]["d8_offset0"]["selected_cells"]
    if any(len(cells)!=chosen for cells in selected.values()):
        raise ValueError("gate geometry changed the selected cell count")
    result = {}
    for b,cells in selected.items():
        g = 8-b
        result[f"b{b}"] = {"d":8,"b":b,"g":g,"offset":[0,0,0],"small_width":2,"cells":cells,
                          "candidate_gate_sites_per_cell":b**3-(b-2)**3,
                          "small_core_physical_welded_keys":12*chosen,
                          "solid_core_physical_welded_keys":3*(b-1)*b*b*chosen,
                          "t_doses":DOSES,"rates":[min(1,t*sqrt(g)/8) for t in DOSES[:-1]]+[1.0]}
    return result


def replay(binary,index,old,solid_ref):
    meta = json.loads((OUTPUT/old["same_original_chain_and_seeds"]).read_text())["metadata"]
    seeds = tuple(old[key] for key in ("archive_fine_coin_seed","archive_neutral_coin_seed",
                                      "archive_width16_coin_seed","shell_clock_seed"))
    gate_seed = SHELL["TREE"]["seed"](f"{FORMAT}:L32:gate-clock:{index}")
    stem = binary.parent/f"L32-gates-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,*meta["seeds"],meta["burn"],KEPT,meta["kept"]//16,*seeds,GEOMETRY_SEED,gate_seed,a,b)
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    ref = np.fromfile(OUTPUT/solid_ref["data"],dtype="=f8").reshape(KEPT,len(CORE["COLUMNS"]))
    col = dict(zip(COLUMNS,sample.T))
    if (not np.isfinite(sample).all() or audit.read_bytes()!=(OUTPUT/old["audit"]).read_bytes()
            or any(not np.array_equal(col[name],ref[:,CORE["COLUMNS"].index(name)]) for name in ("W","native_hit"))):
        raise ValueError(f"gates changed the original graph in {data}")
    for b in WIDTHS:
        key=f"b{b}"
        hits = np.array([[col[f"{key}_r{i}_l{j}_hit"] for j in range(len(DOSES))] for i in range(REPLICAS)])
        solid = col[key+"_solid_hit"]
        full = hits[:,-1]
        exterior_roots = col[key+"_pair_exterior_mask"]==3
        if (not np.array_equal(solid,ref[:,CORE["COLUMNS"].index(f"d8_offset0_b{b}_hit")])
                or np.any(col[key+"_augmented_hit"]!=solid) or np.any(hits[:,1:]<hits[:,:-1])
                or np.any(hits[:,0]<col["native_hit"]) or np.any(hits[:,0]!=hits[:1,0])
                or np.any(full>solid) or np.any(full!=full[:1]) or np.any(full[:,exterior_roots]!=solid[exterior_roots])):
            raise ValueError(f"native, nested gate, exterior or solid comparison failed for {key} in {data}")
    return col,{"data":str(data.relative_to(OUTPUT)),"audit":str(audit.relative_to(OUTPUT)),"gate_clock_seed":gate_seed,
                "geometry_seed":GEOMETRY_SEED,"same_original_shell_coin_graph":old["data"],
                "same_solid_core_replay":solid_ref["data"]}


def domains(row,b):
    native_miss = (row["W"]>0)&(row["native_hit"]==0)
    return {"all_weight":row["W"]>0,"native_unjoined":native_miss,
            "native_unjoined_all_four_ends_outside":native_miss&(row[f"b{b}_end_mask"]==0)}


def scores(row,b):
    prefix = f"b{b}"
    measure = {name: np.array([[row[f"{prefix}_r{i}_l{j}_{name}"] for j in range(len(DOSES))]
                               for i in range(REPLICAS)]) for name in DIAGNOSTICS}
    result = {f"l{j}_{name}": arr.mean(axis=0)[j] for name,arr in measure.items() for j in range(len(DOSES))}
    result.update({f"l{j}_both_roots_touch_a_small_core": (measure["first_root_touches"][:,j]*
                  measure["second_root_touches"][:,j]).mean(axis=0) for j in range(len(DOSES))})
    result.update({"native_hit":row["native_hit"],"solid_hit":row[prefix+"_solid_hit"],
                   "augmented_hit":row[prefix+"_augmented_hit"],"filled_minus_full_gate":row[prefix+"_solid_hit"]-result["l6_hit"]})
    mask,deep = (row[prefix+"_"+name].astype(int) for name in ("end_mask","deep_end_mask"))
    result.update({"any_end_in_big_core":mask!=0,"any_end_strictly_inside_big_core":deep!=0,
                   "both_native_source_roots_reach_exterior":row[prefix+"_pair_exterior_mask"]==3,
                   **{f"original_end_{j+1}_in_big_core":(mask&(1<<j))!=0 for j in range(4)}})
    for j in range(len(DOSES)):
        result[f"l{j}_gain_over_native"] = result[f"l{j}_hit"]-result["native_hit"]
        result[f"l{j}_gain_over_small_no_gate"] = result[f"l{j}_hit"]-result["l0_hit"]
        if j:
            result[f"l{j}_gain_over_previous"] = result[f"l{j}_hit"]-result[f"l{j-1}_hit"]
    return result


def summarize(jobs):
    archive = SHELL["ARCHIVE"]
    cov,_,refs,_ = archive["REFERENCE"]["baseline"]("periodic",SIDE)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    rows,raw = zip(*jobs)
    result = {"raw":raw,"native_variance_audit":refs,"verified_original_rows":len(rows)*KEPT,
              "gate_replicates_per_native":REPLICAS,"estimates":{},"source_weight_and_ESS":{}}
    W = np.concatenate([row["W"] for row in rows])
    for b in WIDTHS:
        key = f"b{b}"
        summaries = [scores(row,b) for row in rows]
        result["estimates"][key] = {}
        result["source_weight_and_ESS"][key] = {}
        for group in domains(rows[0],b):
            weights = [row["W"]*domains(row,b)[group] for row in rows]
            fields = tuple(summaries[0])
            moments = np.array([[row["W"].mean(),weight.mean(),*((weight*score[name]).mean() for name in fields)]
                                for row,weight,score in zip(rows,weights,summaries,strict=True)])

            def estimate(raw,V):
                total,den,*values = raw
                est = {"stratum_weight_fraction":den/total}
                for name,value in zip(fields,values,strict=True):
                    est[name+"_conditional"] = value/den if den else np.nan
                    if name.endswith("_hit") or "_gain_" in name or name=="filled_minus_full_gate":
                        est[name+"_K_over_V_squared"] = 2*value/V**2
                return est

            avg,V = moments.mean(axis=0),variance.mean()
            point = estimate(avg,V)
            errors = np.zeros(len(point))
            for block,replayed in ((moments,True),(variance,False)):
                deleted = (block.sum(axis=0)-block)/(len(block)-1)
                trial = [estimate(x,V) if replayed else estimate(avg,x) for x in deleted]
                errors += (len(block)-1)*np.array([tuple(est.values()) for est in trial]).var(axis=0)
            result["estimates"][key][group] = {name:{"value":float(value) if np.isfinite(value) else None,
                                                    "chain_se":float(err) if np.isfinite(err) else None}
                                              for (name,value),err in zip(point.items(),np.sqrt(errors),strict=True)}
            weight = np.concatenate(weights)
            result["source_weight_and_ESS"][key][group] = {
                "weight":archive["support"](weight),"all_weight":archive["support"](W),
                **{f"l{j}_newly_connected": archive["support"](weight*np.concatenate(
                    [s[f"l{j}_gain_over_native"] for s in summaries])) for j in range(len(DOSES))},
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    shell,core = (json.loads((OUTPUT/name).read_text()) for name in ("height-neutral-shell-result.json","height-core-spacing-result.json"))
    binary,digest = build(core)
    design = geometry(binary,core)
    start = monotonic()
    jobs = [None]*len(shell["raw"])
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,i,s,c):i for i,(s,c) in enumerate(zip(shell["raw"],core["raw"],strict=True))}
        for task in as_completed(pending):
            i = pending[task]
            jobs[i] = task.result()
            print(f"L32 surface gate replay {i:02d} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    report = {"format":FORMAT,"source_digest":digest,"L":SIDE,"p":shell["fixed_rate"],"beta":shell["beta"],
              "boundary":shell["boundary"],"archived_chains":len(jobs),"retained_per_chain":KEPT,
              **json.loads(timing.read_text()),"geometry":design,"fixed_geometry_seed":GEOMETRY_SEED,
              "coupling":"Keep all original odd and native even bonds. Weld the width-two small core in each selected cell, then cumulatively attach eligible physical big-core surface sites by a uniform clock. Replicas use fresh independent site clocks on every native row. For each replica, the same site clock applies across doses and geometries where eligible. Geometry seeds are fixed independently of all original current and gate clocks.",
              "source_checks":"For each positive-weight row check equality of all exterior connectivity labels at unit gate rate and for the matching filled solid core. Check the original four-endpoint readout when both native source-pair components meet the exterior. Report interior endpoints in masks without altering production. In a separate explicitly augmented check attach each interior sampled endpoint at the unit gate rate; this also matches the solid core on every row.",
              "diagnostic":"Neighboring hubs connected is the fraction of predetermined face-neighboring selected cells whose small hubs are in the same actual physical-host component; indirect paths remain valid. Source-root touch means touching any selected small hub.",
              "normalization":"K_over_V_squared means 2 E[W score]/V^2 with the stratum mask in the numerator. Chain matching holds the same native rows and gate clocks across all doses. The three site-clock copies are averaged within each native row before whole-chain delete-one errors. Independently jackknife the archived native variance for K/V^2.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS,
                                   "mask_order":"(window1, window2, window3, window4) from low to high bit; pair exterior uses (12,34)"},
              **summarize(jobs)}
    path = OUTPUT/"height-boundary-gate-result.json"
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(path)


if __name__ == "__main__":
    main()

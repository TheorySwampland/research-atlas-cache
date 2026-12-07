# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay nested hard cores on the exact original L32 probability-p graph."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"height-core-spacing"
SHELL = runpy.run_path(str(HERE/"height-neutral-shell-run.py"))
SIDE, KEPT = (SHELL[key] for key in ("SIDE","KEPT"))
FORMAT = "height-core-spacing/1"
SCHEMES = ((4,0),(4,2),(8,0),(8,4))
ARM = (*(f"b{b}_hit" for b in range(1,9)),"shell_all_main","shell_all_face","selected_cells","face_keys")


def label(d,offset):
    return f"d{d}_offset{offset}"


COLUMNS = ("native_hit","W",*(f"{label(d,o)}_{item}" for d,o in SCHEMES for item in ARM))


def geometry(shell_range):
    sites = [point for point in product(*(range(lo,hi+1) for lo,hi in shell_range))
             if any(x in bounds for x,bounds in zip(point,shell_range))]
    schemes = {}
    for d,offset in SCHEMES:
        def cell(site):
            return tuple((x-offset)%SIDE//d for x in site)

        selected = {cell(point) for point in sites}
        per_side = SIDE//d
        incidences = sum(tuple((x+int(axis==j))%per_side for j,x in enumerate(c)) in selected
                         for c in selected for axis in range(3))
        schemes[label(d,offset)] = {
            "cell_width":d,"offset":[offset]*3,"selected_cells":len(selected),
            "inner_shell_sites":len(sites),"native_face_keys_between_selected_cells":d*d*incidences,
            "vertices_at_each_core_width":[len(selected)*b**3 for b in range(1,d+1)],
            "hard_physical_keys_by_width":[3*len(selected)*(b-1)*b*b for b in range(1,d+1)],
        }
    return schemes


def hooked_shell():
    code,sep,_ = (HERE/"height-neutral-shell.cpp").read_text().partition("\nint main(")
    if not sep:
        raise ValueError("cannot isolate the original shell replay")

    def replace(before,after):
        nonlocal code
        if code.count(before)!=1:
            raise ValueError(f"native-graph hook is ambiguous: {before}")
        code = code.replace(before,after)

    replace("class Probe {", "using NativeObserver = void (*)(void*,const Components&,const std::vector<std::uint8_t>&,"
            "const std::vector<int>&,const std::vector<int>&,int,int);\n\nclass Probe {")
    replace("    Row row{};", "    void set_native_observer(NativeObserver observe,void* context) "
            "{ native_observer = observe; native_context = context; }\n\n    Row row{};")
    replace("private:\n    const Graph& g;", "private:\n    NativeObserver native_observer = nullptr;\n"
            "    void* native_context = nullptr;\n    const Graph& g;")
    replace("        spray(new_edges,neutral_rng);", "        spray(new_edges,neutral_rng);\n"
            "        if (native_observer) native_observer(native_context,fixed,coin,odd1,odd2,src,dst);")
    return code.encode()


def build(reference):
    source = HERE/"height-core-spacing.cpp"
    old = OUTPUT/"raw"/"height-neutral-shell"/reference["source_digest"]
    names = ("height-neutral-tree-forest.inc","height-neutral-tree-input.inc","height-neutral-tree-replay.inc",
             "height-core-spacing-input.inc")
    includes = [(old/name).read_bytes() for name in names[:-1]]+[hooked_shell()]
    digest = sha256(source.read_bytes()+b"".join(includes)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-core-spacing"
    if not binary.exists():
        for name,data in zip(names,includes,strict=True):
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,index,old,geometries):
    meta = json.loads((OUTPUT/old["same_original_chain_and_seeds"]).read_text())["metadata"]
    seeds = tuple(old[key] for key in ("archive_fine_coin_seed","archive_neutral_coin_seed",
                                      "archive_width16_coin_seed","shell_clock_seed"))
    stem = binary.parent/f"L32-hard-cores-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,*meta["seeds"],meta["burn"],KEPT,meta["kept"]//16,*seeds,a,b)
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    reference = np.fromfile(OUTPUT/old["data"],dtype="=f8").reshape(KEPT,len(SHELL["COLUMNS"]))
    row = dict(zip(COLUMNS,sample.T))
    valid = row["W"]>0
    for key in ("W","native_hit"):
        if not np.array_equal(row[key],reference[:,SHELL["COLUMNS"].index(key)]):
            raise ValueError(f"the native {key} changed at {data}")
    if audit.read_bytes()!=(OUTPUT/old["audit"]).read_bytes() or not np.isfinite(sample).all():
        raise ValueError(f"the original current chain changed at {data}")
    for d,offset in SCHEMES:
        name = label(d,offset)
        info = geometries[name]
        hits = [row[f"{name}_b{b}_hit"] for b in range(1,d+1)]
        if (not np.array_equal(hits[0],row["native_hit"]) or any(np.any(x>y) for x,y in zip(hits,hits[1:]))
                or np.any(row[name+"_shell_all_face"]>row[name+"_shell_all_main"])
                or np.any(row[name+"_shell_all_main"]>hits[-1])
                or np.any(row[name+"_selected_cells"][valid]!=info["selected_cells"])
                or np.any(row[name+"_face_keys"][valid]!=info["native_face_keys_between_selected_cells"])):
            raise ValueError(f"core geometry or actual nested contractions are inconsistent for {name} at {data}")
    return row,{"data":str(data.relative_to(OUTPUT)),"audit":str(audit.relative_to(OUTPUT)),
                "reference_native_physical_graph":old["data"],"same_original_chain_and_seeds":old["same_original_chain_and_seeds"]}


def moments(row):
    W,native = row["W"],row["native_hit"]
    miss = W*(1-native)
    result = {"W": W.mean(), "native": (W*native).mean(), "native_unjoined": miss.mean()}
    for d,offset in SCHEMES:
        name = label(d,offset)
        for b in range(1,d+1):
            key = f"{name}_b{b}"
            hit = row[key+"_hit"]
            result[key+"_all"] = (W*hit).mean()
            result[key+"_new"] = (miss*hit).mean()
        for field in ("shell_all_main","shell_all_face"):
            key = name+"_"+field
            result[key+"_all"] = (W*row[key]).mean()
            result[key+"_new"] = (miss*row[key]).mean()
    return result


def statistics(row,V):
    scale = 2/V**2
    W,miss = row["W"],row["native_unjoined"]
    result = {"native": {"V":V,"mean_W":W,"native_unjoined_weight_fraction":miss/W,
                         "native_hit_conditional":row["native"]/W,"native_K_over_V_squared":scale*row["native"]}}
    for d,offset in SCHEMES:
        name = label(d,offset)
        arm = {}
        for b in range(1,d+1):
            key = f"{name}_b{b}"
            total,new = (row[key+suffix] for suffix in ("_all","_new"))
            arm[f"b{b}_all_K_over_V_squared"] = scale*total
            arm[f"b{b}_new_conditional_on_native_unjoined"] = new/miss
            arm[f"b{b}_new_K_over_V_squared"] = scale*new
            if b>1:
                arm[f"b{b}_increase_over_previous_width_K_over_V_squared"] = scale*(new-row[f"{name}_b{b-1}_new"])
        for field in ("shell_all_main","shell_all_face"):
            key = name+"_"+field
            arm[field+"_conditional_all"] = row[key+"_all"]/W
            arm[field+"_conditional_on_native_unjoined"] = row[key+"_new"]/miss
        result[name] = arm
    return result


def summarize(jobs):
    archive = SHELL["ARCHIVE"]
    cov,_,refs,_ = archive["REFERENCE"]["baseline"]("periodic",SIDE)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    rows,raw = zip(*jobs)
    blocks = [moments(row) for row in rows]
    names = list(blocks[0])
    means = np.array([tuple(block.values()) for block in blocks])
    avg,V = means.mean(axis=0),variance.mean()

    def estimate(moments,native_variance):
        return statistics(dict(zip(names,moments)),native_variance)

    point = estimate(avg,V)
    square = {group: np.zeros(len(values)) for group,values in point.items()}
    for block,replayed in ((means,True),(variance,False)):
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        trial = [estimate(v,V) if replayed else estimate(avg,v) for v in deleted]
        for group,errors in square.items():
            errors += (len(block)-1)*np.array([tuple(row[group].values()) for row in trial]).var(axis=0)
    estimates = {group: {key:{"value":float(value),"chain_se":float(error)}
                         for (key,value),error in zip(values.items(),np.sqrt(square[group]))}
                 for group,values in point.items()}
    W,native = (np.concatenate([row[key] for row in rows]) for key in ("W","native_hit"))
    miss = W*(1-native)
    weights = {"all_native_weight":archive["support"](W),"native_unjoined":archive["support"](miss)}
    for d,offset in SCHEMES:
        name = label(d,offset)
        weights[name] = {f"b{b}_rescued":archive["support"](miss*np.concatenate([row[f"{name}_b{b}_hit"] for row in rows]))
                         for b in range(1,d+1)}
    return {"raw":raw,"normalization_audit_raw":refs,"estimates":estimates,"source_weight_and_ESS":weights,
            "verified_native_physical_graph_rows":len(W)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    old = json.loads((OUTPUT/"height-neutral-shell-result.json").read_text())
    shell_range = old["shells_in_order"][0]["inclusive_coordinate_ranges"]
    geometries = geometry(shell_range)
    binary,digest = build(old)
    start = monotonic()
    jobs = [None]*len(old["raw"])
    with ThreadPoolExecutor(max_workers=args.workers) as worker:
        pending = {worker.submit(replay,binary,i,row,geometries): i for i,row in enumerate(old["raw"])}
        for task in as_completed(pending):
            i = pending[task]
            jobs[i] = task.result()
            print(f"L32 hard-core replay {i:02d} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    results = {
        "format":FORMAT,"L":SIDE,"beta":old["beta"],"boundary":old["boundary"],"p":old["fixed_rate"],
        "source_digest":digest,"archived_chains":len(jobs),"retained_per_chain":KEPT,**json.loads(timing.read_text()),
        "same_native_shell_reference":"height-neutral-shell-result.json","inner_shell_inclusive_ranges":shell_range,
        "geometry":geometries,
        "experiment": "Open every physical nearest-neighbor edge internal to each growing corner core in every fixed selected cell. Select cells with at least one site on the inner shell. Weld both neutral and source-port vertices. Retain every original odd edge and every physical archived p coin. Between distinct cells use the original bonds. An anchored core fills its cell at b=d, when the collection covers every inner-shell site.",
        "shell_connectivity": "At b=d test whether every selected cell lies in one component after hard filling, using the full physical host (shell_all_main) or only native nearest-neighbor contacts across faces between selected cells (shell_all_face). Geometric coverage is deterministic. Actual intercell joining depends on the archived odd and p bonds. Per row a fully joined shell implies the two original source paths are joined.",
        "raw_binary_layout": {"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS,
                              "unused_slots":"b>d hits recorded as zero and excluded from estimates"},
        "normalization":"K_over_V_squared is 2 E[W score]/V^2. For the paired increment the score is the hit on the welded graph minus the native hit on that same row.",
        "error":"Whole-chain matched delete-one jackknife. Independently jackknife the original variance audit for K/V^2.",
        **summarize(jobs),
    }
    dest = OUTPUT/"height-core-spacing-result.json"
    pending_dest = dest.with_suffix(".pending")
    pending_dest.write_text(json.dumps(results,indent=2,allow_nan=False)+"\n")
    pending_dest.replace(dest)


if __name__ == "__main__":
    main()

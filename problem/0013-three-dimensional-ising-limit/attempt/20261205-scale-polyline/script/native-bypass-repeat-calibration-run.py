# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Extend the frozen R16 L32 calibration using its preserved source and SW seeds."""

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
HOST = runpy.run_path(str(HERE/"native-bypass-repeat-host-run.py"))
PHYSICAL = HOST["PHYSICAL"]
R,L,KEPT,GROUPS,REPORTS = (HOST[k] for k in ("R","L","KEPT","GROUPS","REPORTS"))
WARM,RETAIN = 512,512
RAW = OUTPUT/"raw"/"native-bypass-repeat-calibration"
FORMAT = "native-bypass-repeat-calibration/1"


def libraries(host):
    old = OUTPUT/"raw"/"native-bypass-repeat-host"/host["source_digest"]
    names = ("native-bypass-replay.inc","native-bypass-repeat-wide-lib.inc","native-bypass-repeat-layer-lib.inc",
             "native-bypass-repeat-physical-lib.inc")
    includes = {name:(old/name).read_bytes() for name in names}
    shared,sep,_ = (HERE/"native-bypass-repeat-host.cpp").read_text().partition("\nint main(")
    if not sep:
        raise ValueError("cannot isolate the original fixed-host report library")
    includes["native-bypass-repeat-host-lib.inc"] = (shared+"\n").encode()
    return includes


def build(host):
    source = HERE/"native-bypass-repeat-calibration.cpp"
    includes = libraries(host)
    digest = sha256(source.read_bytes()+b"".join(includes.values())+(HERE/"native-bypass-repeat-calibration.hpp").read_bytes()
                    +(HERE/"native-bypass-repeat.cpp").read_bytes()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-calibration"
    if not binary.exists():
        for name,value in includes.items():
            (folder/name).write_bytes(value)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,ref,burn):
    a,b = ref["group"]
    stem = binary.parent/f"R{R}-L{L}-long-{a:02d}-{b:02d}"
    keys = ("native_mass","first_hit","physical_SW","reflection_FK")
    paths = {name:stem.with_name(stem.name+"-"+name+".bin") for name in keys}
    if not all(x.is_file() for x in paths.values()):
        pending = [p.with_suffix(".bin.pending") for p in paths.values()]
        args = (binary,L,*ref["native_SW_seeds"],*ref["new_shape_wide_endpoint_parity_seeds"],
                burn,REPORTS,WARM,RETAIN,*ref["fresh_seeds"],*pending)
        subprocess.run([str(x) for x in args],check=True)
        for source,target in zip(pending,paths.values(),strict=True):
            source.replace(target)
    for key in ("native_mass","first_hit"):
        if paths[key].read_bytes()!=(OUTPUT/ref[key]).read_bytes():
            raise ValueError(f"same frozen source replay changed {key}")
    old = np.fromfile(OUTPUT/ref["physical_SW"],dtype="=f8").reshape(REPORTS,len(HOST["PHYSICAL_COLUMNS"]))
    new = np.fromfile(paths["physical_SW"],dtype="=f8").reshape(old.shape)
    if not np.array_equal(old[:,:11],new[:,:11]) or not np.isfinite(new).all() or np.any(new[:,11:]<=0):
        raise ValueError("the extended report selection, masks, or initial plan changed")
    reflections = np.fromfile(paths["reflection_FK"],dtype="=f8").reshape(2,KEPT,2,4)
    own = np.fromfile(paths["native_mass"],dtype="=f8").reshape(2,KEPT,2)
    if not np.allclose(reflections[...,0],own,rtol=0,atol=1e-12) or np.any(reflections<0):
        raise ValueError("FK mass or reflection geometry calibration failed")
    trial = np.fromfile(paths["first_hit"],dtype="=f8").reshape(-1,len(HOST["SOURCE_COLUMNS"]))
    key,exact,_ = trial[:,2:].reshape(-1,8,3).transpose(2,0,1)
    w = trial[:,0]*trial[:,1]
    return (old[:,11:].reshape(REPORTS,2,2,4).mean(axis=0),new[:,11:].reshape(REPORTS,2,2,4).mean(axis=0),
            w@(key<(L//2+1)*L**3).mean(axis=1),w@exact.mean(axis=1),reflections.mean(axis=(0,1,2)),
            {"group":ref["group"],"default_and_extended_same_selected_rows":REPORTS,"original":ref["physical_SW"],
             **{name:str(path.relative_to(OUTPUT)) for name,path in paths.items()}})


def aggregate(jobs):
    old,new,weight,exact,reflection,raw = zip(*jobs)
    old,new,weight,exact,reflection = map(np.asarray,(old,new,weight,exact,reflection))

    def point(mask):
        before = PHYSICAL["calculate"](old[mask],weight[mask],exact[mask])
        after = PHYSICAL["calculate"](new[mask],weight[mask],exact[mask])
        r = reflection[mask].mean(axis=0)
        return {"extended":after,"paired_change":{
            k:{name:x-before[k][name] for name,x in values.items()} for k,values in after.items()},
            "reflection":{"V_H":r[0],**{f"{axis}_G_over_V":r[j+1]/r[0] for j,axis in enumerate("xyz")},
                          "sum_G_over_V":r[1:].sum()/r[0]}}

    def flat(value):
        for k,item in value.items():
            if isinstance(item,dict):
                yield from (((k,*name),x) for name,x in flat(item))
            else:
                yield (k,),item

    ids = np.arange(len(jobs))
    center = dict(flat(point(ids>=0)))
    delete = np.array([tuple(dict(flat(point(ids!=i))).values()) for i in ids])
    errors = np.sqrt((len(ids)-1)*delete.var(axis=0))
    result = {}
    for (keys,value),se in zip(center.items(),errors,strict=True):
        dest = result
        for k in keys[:-1]:
            dest = dest.setdefault(k,{})
        dest[keys[-1]] = {"value":float(value),"group_se":float(se)}
    return {**result,"raw":raw,"fixed_reflection_planes":[L//4,3*L//4],"minimum_axis_support_gap":L//2-12}


def main():
    host = json.loads((OUTPUT/"native-bypass-repeat-host-result.json").read_text())
    wide = json.loads((OUTPUT/"native-bypass-repeat-wide-result.json").read_text())
    binary,digest = build(host)
    start = monotonic()
    results = [None]*len(GROUPS)
    with ThreadPoolExecutor(max_workers=2) as pool:
        tasks = {pool.submit(replay,binary,row,wide["burn_per_native_chain"]):i for i,row in enumerate(host["L32"]["raw"])}
        for task in as_completed(tasks):
            i = tasks[task]
            results[i] = task.result()
            print(f"R16 L32 extended physical group {GROUPS[i]} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    report = {"format":FORMAT,"source_digest":digest,"R":R,"L":L,"m":1,"beta":host["beta"],
              **json.loads(timing.read_text()),"conditional_sampling":"Same 64 frozen R16/L32 reports, original source weights and original hot/cold SW seed streams. All recorded first hits, report identifiers, weights and deletion masks reproduced exactly. Advance through 512 warm sweeps and collect 512 additional sweeps per start.",
              "reflection":"Read original unconditioned ES clusters on every replayed native sweep. Opposed window covariance is the sum of the products of the Y and reflected Y masses within each cluster. Reflect about the two L/4 and 3L/4 integer planes perpendicular to the named axis. Reflect exactly one axis at a time. Divide by unmodified V_H using the same sweeps and pair all ratios by whole original group.",
              "long_SW_warm_sweeps":WARM,"long_SW_retained_sweeps":RETAIN,"reports":REPORTS*len(GROUPS),
              "reflection_raw_columns":["V_H","G_x","G_y","G_z"],"physical_raw_columns":HOST["PHYSICAL_COLUMNS"],
              "estimates":aggregate(results)}
    dest = OUTPUT/"native-bypass-repeat-calibration-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

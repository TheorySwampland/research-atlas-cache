# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read seam-clean odd components and fixed-order actual odd trails."""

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
CAL = runpy.run_path(str(HERE/"native-bypass-repeat-calibration-run.py"))
LAYER = CAL["PHYSICAL"]["FK"]["LAYER"]
FK = CAL["PHYSICAL"]["FK"]
RAW = CAL["RAW"]
SIZES,GROUPS,SHIFTS,KEPT = (LAYER[name] for name in ("SIZES","GROUPS","SHIFTS","KEPT"))
FORMAT = "native-bypass-repeat-calibration-clean/1"
FIELDS = ("first_original","two_root_eligible","two_root_fixed","two_root_average","separated_original",
          "three_root_eligible","three_root_fixed","three_root_average","two_trail_contact","two_trail_fixed","two_trail_average",
          "three_trail_contact","three_trail_fixed","three_trail_average","two_late_seam_contact","two_late_seam_fixed",
          "three_late_seam_contact","three_late_seam_fixed")
COLUMNS = ("wide_W_a","wide_W_b",*(f"trial_{j}_{field}" for j in range(8) for field in FIELDS))


def build(host):
    source = HERE/"native-bypass-repeat-calibration-clean.cpp"
    includes = CAL["libraries"](host)
    headers = b"".join((HERE/name).read_bytes() for name in ("native-bypass-repeat-calibration-clean.hpp",
              "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp"))
    digest = sha256(source.read_bytes()+b"".join(includes.values())+headers).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-calibration-clean"
    if not binary.exists():
        for name,value in includes.items():
            (folder/name).write_bytes(value)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,L,ref,exact,burn):
    a,b = ref["group"]
    stem = binary.parent/f"R16-L{L}-seams-{a:02d}-{b:02d}"
    if L==16:
        native = [ref["native_seeds"][i] for i in (0,1,3,4)]
        wide = ref["wide_endpoint_parity_seeds"]
        source = OUTPUT/ref["data"]
        width = len(LAYER["FIELDS"])
    else:
        native = ref["native_SW_seeds"]
        wide = ref["new_shape_wide_endpoint_parity_seeds"]
        source = OUTPUT/ref["first_hit"]
        width = 3
    own,data = stem.with_suffix(".own"),stem.with_suffix(".bin")
    if not own.exists() or not data.exists():
        o,d = own.with_suffix(".own.pending"),data.with_suffix(".bin.pending")
        args = (binary,L,*native,*wide,burn,source,o,d)
        subprocess.run([str(x) for x in args],check=True)
        o.replace(own)
        d.replace(data)
    out = np.fromfile(data,dtype="=f8").reshape(KEPT*len(SHIFTS),len(COLUMNS))
    old = np.fromfile(source,dtype="=f8").reshape(len(out),2+8*width)
    first = old[:,2:].reshape(-1,8,width)[...,0]<(L//2+1)*L**3
    event = out[:,2:].reshape(-1,8,len(FIELDS))
    if (not np.isfinite(out).all() or not np.array_equal(out[:,:2],old[:,:2]) or not np.array_equal(first,event[...,0]>0)
            or np.any(event[...,4]>first)):
        raise ValueError("seam replay changed a first-cut report or wide weight")
    if L==16:
        full = np.fromfile(OUTPUT/exact["data"],dtype="=f8").reshape(len(out),len(FK["COLUMNS"]))
        prior = full[:,2:].reshape(-1,8,len(FK["FIELDS"]))[...,FK["FIELDS"].index("full_root_without_neighborhood_odd")]
        if not np.array_equal(event[...,4],prior):
            raise ValueError("L16 did not reproduce the original full-red separated odd-graph event")
    else:
        if own.read_bytes()!=(OUTPUT/ref["native_mass"]).read_bytes():
            raise ValueError("fixed R16 window source masses changed on L32")
    return out[:,0]*out[:,1],event,{
        "group":ref["group"],"data":str(data.relative_to(OUTPUT)),"replayed_native_masses":str(own.relative_to(OUTPUT)),
        "original_first_hit_reference":str(source.relative_to(OUTPUT)),"separated_original_rowwise_reference":exact["data"] if L==16 else None,
    }


def summarize(jobs,variance=None):
    stats = np.array([np.concatenate(([w.sum()],w@events.mean(axis=1))) for w,events,_ in jobs])

    def estimate(mass,V):
        weigh = dict(zip(FIELDS,mass[1:]/mass[0],strict=True))
        for prefix,base in (("two_root","two_root_eligible"),("three_root","three_root_eligible"),
                            ("two_trail","two_trail_contact"),("three_trail","three_trail_contact"),
                            ("two_late_seam","two_late_seam_contact"),("three_late_seam","three_late_seam_contact")):
            for suffix in ("fixed","average"):
                field = f"{prefix}_{suffix}"
                if field in FIELDS:
                    weigh[field+"_clean_fraction"] = weigh[field]/weigh[base]
        for order,base in (("two","first_original"),("three","separated_original")):
            for seam in ("fixed","average"):
                key = f"{order}_root_{seam}"
                weigh[key+"_fraction_including_disallowed_diagonals"] = weigh[key]/weigh[base]
        if V is not None:
            weigh["V_H_same_R16_units"] = V
            weigh["two_fixed_trail_raw_fourth_quantity"] = 2*weigh["two_trail_fixed"]*V**2
            weigh["three_fixed_trail_raw_fourth_quantity"] = (6*np.sqrt(3)*weigh["three_trail_fixed"]/5)**(2/3)*V**2
        return weigh

    both = stats.sum(axis=0)
    kept = None if variance is None else np.asarray(variance)
    result = estimate(both,None if kept is None else kept.mean())
    deletions = np.array([tuple(estimate(both-x,None if kept is None else (kept.sum()-kept[i])/(len(kept)-1)).values())
                          for i,x in enumerate(stats)])
    error = np.sqrt((len(jobs)-1)*deletions.var(axis=0))
    estimates = {k:{"value":float(v),"group_se":float(se)} for (k,v),se in zip(result.items(),error,strict=True)}
    return {"estimates":estimates,"raw":[job[-1] for job in jobs],"paired_slots_per_group":len(jobs[0][0]),
            "role_trials_per_slot":jobs[0][1].shape[1]}


def main():
    host,layer,wide,fk = (json.loads((OUTPUT/(name+"-result.json")).read_text()) for name in
                          ("native-bypass-repeat-host","native-bypass-repeat-layer","native-bypass-repeat-wide","native-bypass-repeat-fk"))
    binary,digest = build(host)
    start = monotonic()
    ref = {16:next(c["raw"] for c in layer["cases"] if c["L"]==16),32:host["L32"]["raw"]}
    same = next(c["raw"] for c in fk["cases"] if c["L"]==16)
    sizes = {L:[None]*len(GROUPS) for L in SIZES}
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = {pool.submit(replay,binary,L,row,same[i],wide["burn_per_native_chain"]):(L,i)
                for L in SIZES for i,row in enumerate(ref[L])}
        for task in as_completed(jobs):
            L,i = jobs[task]
            sizes[L][i] = task.result()
            print(f"R16 L{L} seams group {i} verified",flush=True)
    timing = binary.parent/"clean-execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    own16 = next(c["raw"] for c in wide["cases"] if c["L"]==16)
    V = {
        16:[np.mean([np.fromfile(OUTPUT/p,dtype="=f8").reshape(KEPT,5)[:,1:3].mean() for p in row["wide_own_rows"]])
            for row in own16],
        32:[np.fromfile(OUTPUT/row["native_mass"],dtype="=f8").mean() for row in ref[32]],
    }
    result = {"format":FORMAT,"source_digest":digest,"R":16,"m":1,"boundary":"periodic","beta":wide["beta"],
              **json.loads(timing.read_text()),"groups":GROUPS,"shifts":SHIFTS,"retained_per_original_pair":KEPT,
              "seams":"Fixed seams lie between coordinate L-1 and 0 on each axis. For the average, place each seam uniformly among cuts outside the complete coordinate envelope of the four original supports. Average over those preassigned independent choices by multiplying the three unused fractions. Gates depend on actual traveled or component edges. No best seam is chosen per report.",
              "whole_root_event":"Use all odd edges of each marked source component. Two roots require a first-blue whole-real-odd cutoff. Three roots also require that the second blue has no true odd bypass after deleting S outside the unit neighborhood of all first-blue marked contacts within the first-red stopping ball. A record involving a coincident marked pair receives zero clean weight. Report both its original undropped event and its noncoincident eligible mass.",
              "canonical_trails":"Starting at the first source, scan physical neighbor order +x,-x,+y,-y,+z,-z, and traverse the first unused odd edge. Known even edges do not count toward seam use. Stop at the first visit to the other source. Use intersection of the actual red and first-blue trail sites, and for three also intersect the second-blue trail. The alternate fixed-seam score orders the three physical seams last at each vertex, determined in advance. Both options exclude coincident endpoints.",
              "normalization":"All unconditional masses are divided by the total original wide product-source weight. Clean fractions divide by the stated same-sample event mass. Errors use four original independent chain groups and match all outcomes and shifts.",
              "fourth_quantities":"Use the fixed-seam ordinary trail masses z2 and z3. Multiply 2 z2 and (6 sqrt(3) z3 / 5)^(2/3) by V_H^2 from the original unconditioned FK sweeps for the same R16 wide window. On every delete-one group replicate recompute both the weighted masses and V_H. Values and errors are finite Monte Carlo estimates of the inputs to the bounds.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS},
              "cases":[{"L":L,"legitimate_seams_each_axis":L-12,**summarize(sizes[L],V[L])} for L in SIZES]}
    dest = OUTPUT/"native-bypass-repeat-calibration-clean-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

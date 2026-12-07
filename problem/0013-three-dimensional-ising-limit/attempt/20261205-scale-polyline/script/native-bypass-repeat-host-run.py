# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Hold the R=16 four windows and restoration radius fixed on a larger torus."""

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
PHYSICAL = runpy.run_path(str(HERE/"native-bypass-repeat-physical-run.py"))
KEPT,GROUPS,SHIFTS,REPORTS,WARM,SWEEPS,MODELS = (PHYSICAL[k] for k in
    ("KEPT","GROUPS","SHIFTS","REPORTS","WARM","SWEEPS","MODELS"))
RAW = OUTPUT/"raw"/"native-bypass-repeat-host"
FORMAT = "native-bypass-repeat-host/1"
R,L,MARGIN = 16,32,1
SOURCE_COLUMNS = ("wide_W_a","wide_W_b",*(f"trial_{j}_{k}" for j in range(8) for k in
                                         ("first_cut_key","exact_full_root","physical_odd_upper")))
PHYSICAL_COLUMNS = (*PHYSICAL["HEAD"],"conditional_slot_sampling_probability",*PHYSICAL["COLUMNS"][len(PHYSICAL["HEAD"]):])


def seed(*items):
    return int.from_bytes(sha256(":".join(map(str,(FORMAT,*items))).encode()).digest()[:8],"big")


def build(layer,fk):
    source = HERE/"native-bypass-repeat-host.cpp"
    geometry = OUTPUT/"raw"/"native-bypass-repeat-layer"/layer["source_digest"]
    parity = OUTPUT/"raw"/"native-bypass-repeat-fk"/fk["source_digest"]
    layer_lib,found,_ = (HERE/"native-bypass-repeat-layer.cpp").read_text().partition("\nint main(")
    physical_lib,found2,_ = (HERE/"native-bypass-repeat-physical.cpp").read_text().partition("\nint main(")
    if not found or not found2:
        raise ValueError("cannot isolate the first-cut and physical SW kernels")
    include = {"native-bypass-replay.inc":(geometry/"native-bypass-replay.inc").read_bytes(),
               "native-bypass-repeat-wide-lib.inc":(parity/"native-bypass-repeat-wide-lib.inc").read_bytes(),
               "native-bypass-repeat-layer-lib.inc":(layer_lib+"\n").encode(),
               "native-bypass-repeat-physical-lib.inc":(physical_lib+"\n").encode()}
    digest = sha256(source.read_bytes()+b"".join(include.values())+(HERE/"native-bypass-repeat.cpp").read_bytes()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-host"
    if not binary.exists():
        for name,value in include.items():
            (folder/name).write_bytes(value)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,reference,burn):
    group = reference["group"]
    a,b = group
    archived = reference["native_seeds"]
    native = [archived[j] for j in (0,1,3,4)]
    wide = reference["wide_endpoint_parity_seeds"]
    fresh = [seed(R,L,*group,role) for role in ("union-sprinkle","selection","physical-SW")]
    if len(set((*native,*wide,*fresh)))!=11:
        raise ValueError("fixed-host stream roles repeat a seed")
    site = binary.parent/f"R{R}-L{L}-host-{a:02d}-{b:02d}-r{REPORTS}"
    paths = [site.with_name(site.name+"-"+kind+".bin") for kind in ("native","first-hit","physical")]
    if not all(x.is_file() for x in paths):
        temp = [x.with_suffix(".bin.pending") for x in paths]
        args = (binary,L,*native,*wide,burn,REPORTS,WARM,SWEEPS,*fresh,*temp)
        subprocess.run([str(arg) for arg in args],check=True)
        for p,q in zip(temp,paths,strict=True):
            p.replace(q)
    own = np.fromfile(paths[0],dtype="=f8").reshape(2,KEPT,2)
    source = np.fromfile(paths[1],dtype="=f8").reshape(len(SHIFTS),KEPT,len(SOURCE_COLUMNS))
    physical = np.fromfile(paths[2],dtype="=f8").reshape(REPORTS,len(PHYSICAL_COLUMNS))
    A = own.prod(axis=2)
    for j,shift in enumerate(SHIFTS):
        if not np.array_equal(source[j,:,:2],np.column_stack((A[0],A[1][(np.arange(KEPT)+shift)%KEPT]))):
            raise ValueError("source replay changed paired wide weights")
    weight = source[:,:,0]*source[:,:,1]
    trial = source[:,:,2:].reshape(len(SHIFTS),KEPT,8,3)
    radii = (trial[...,0]//L**3).astype(int)
    hit = radii<=L//2
    total = (weight[:,:,None]*hit).sum()
    if (not all(np.isfinite(x).all() for x in (own,source,physical)) or np.any(own<=0) or np.any(own>16+1e-12)
            or np.any(trial[...,1]>trial[...,2]) or np.any(trial[...,2]>hit) or np.any(physical[:,11:]<=0)):
        raise ValueError("invalid enlarged-host source or physical samples")
    for row in physical:
        shift,draw,role,key = map(int,row[:4])
        i = SHIFTS.index(shift)
        if (not hit[i,draw,role] or key!=trial[i,draw,role,0]
                or not np.isclose(row[10],weight[i,draw]/total,rtol=2e-12,atol=0)):
            raise ValueError("first-hit sampling weight or archived trial changed")
    v = physical[:,11:].reshape(REPORTS,2,2,len(MODELS))
    for i in range(1,len(MODELS)):
        empty = physical[:,6+i]==0
        if not np.array_equal(v[empty,:,:,i],v[empty,:,:,0]):
            raise ValueError("zero removed edges changed the coupled physical host")
    report = {"group":group,"same_host_archived_SW_reference":reference["wide_cross_trials"],
              "native_SW_seeds":native,"new_shape_wide_endpoint_parity_seeds":wide,"fresh_seeds":fresh,
              **{k:str(p.relative_to(OUTPUT)) for k,p in zip(("native_mass","first_hit","physical_SW"),paths,strict=True)}}
    return own,source,physical,report


def summarize(jobs):
    native,source,physical,raw = zip(*jobs)
    chronology,params,denominator_weights,exact_weights = [],[],[],[]
    for a,b,c in zip(native,source,physical,strict=True):
        keys,exact,upper = b[:,:,2:].reshape(len(SHIFTS),KEPT,8,3).transpose(3,0,1,2)
        radii = (keys//L**3).astype(int)
        hit = radii<=L//2
        w = b[:,:,0]*b[:,:,1]
        notes = [w.sum(),(w*hit.mean(axis=2)).sum(),(w*exact.mean(axis=2)).sum(),
                 (w*upper.mean(axis=2)).sum(),(w*(hit&(radii>R//2)).mean(axis=2)).sum(),a.mean()]
        for j in range(L//2+1):
            notes.append((w*(radii==j).mean(axis=2)).sum())
        chronology.append(notes)
        params.append(c[:,11:].reshape(REPORTS,2,2,len(MODELS)).mean(axis=0))
        denominator_weights.append((w*hit.mean(axis=2)).ravel())
        exact_weights.append((w*exact.mean(axis=2)).ravel())
    chronology,params = np.asarray(chronology),np.asarray(params)

    def point(cur,means):
        unc,q,exact,upper,late,_ = cur[:,:6].sum(axis=0)
        out = PHYSICAL["calculate"](means,cur[:,1],cur[:,2])
        out["source"] = {"q":q/unc,"physical_odd_upper":upper/q,"first_cut_past_fixed_R_over_2_given_first":late/q,
                         "exact_full_root":exact/q,"unweighted_E_FK_A_YY":cur[:,5].mean(),
                         "measured_H_minus_native_mass_V":out["H"]["V"]-cur[:,5].mean(),
                         **{f"first_cut_radius_{i}_given_first":value/q for i,value in enumerate(cur[:,6:].sum(axis=0))}}
        return out

    center = point(chronology,params)
    deleted = [point(chronology[keep],params[keep]) for keep in (np.arange(len(jobs))!=i for i in range(len(jobs)))]
    estimates = {}
    for arm,values in center.items():
        draws = np.array([tuple(t[arm].values()) for t in deleted])
        se = np.sqrt((len(jobs)-1)*draws.var(axis=0))
        estimates[arm] = {k:{"value":float(value),"group_se":float(error)}
                          for (k,value),error in zip(values.items(),se,strict=True)}
    support = PHYSICAL["FK"]["LAYER"]["WIDE"]["PEEL"]["OLD"]["support"]
    return {"estimates":estimates,"reports":len(jobs)*REPORTS,"raw":raw,
            "per_group_source_first_hit":(chronology[:,1]/chronology[:,0]).tolist(),
            "nominal_support_before_group_correction":{"first_hit":support(np.concatenate(denominator_weights)),
                                                       "exact_full_root":support(np.concatenate(exact_weights))},
            "distinct_selected_role_slots_by_group":[len(np.unique(x[:,:3],axis=0)) for x in physical],
            "mean_isolated_vertices_and_deleted_edges":dict(zip(PHYSICAL_COLUMNS[4:10],np.einsum("i,ij->j",
                chronology[:,1]/chronology[:,1].sum(),np.stack(physical)[:,:,4:10].mean(axis=1)).tolist())),
            "selected_probabilities":[x[:,10].tolist() for x in physical]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    wide,layer,fk,old = (json.loads((OUTPUT/(name+"-result.json")).read_text()) for name in
                         ("native-bypass-repeat-wide","native-bypass-repeat-layer","native-bypass-repeat-fk","native-bypass-repeat-physical"))
    binary,digest = build(layer,fk)
    host = next(c for c in wide["cases"] if c["L"]==L)
    groups = [None]*len(GROUPS)
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = {pool.submit(replay,binary,report,wide["burn_per_native_chain"]):i for i,report in enumerate(host["raw"])}
        for task in as_completed(jobs):
            i = jobs[task]
            groups[i] = task.result()
            print(f"R{R} L{L} enlarged-host group {GROUPS[i]} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    small = next(c for c in old["cases"] if c["L"]==R)
    small_wide = next(c for c in wide["cases"] if c["L"]==R)
    large = summarize(groups)
    old_seeds = {g["native_seeds"][j] for g in small_wide["raw"] for j in (0,1,3,4)}
    new_seeds = {seed for group in large["raw"] for seed in group["native_SW_seeds"]}
    if old_seeds & new_seeds:
        raise ValueError("cross-host independence audit found a shared SW seed")
    comparison = {}
    for name in ("full_root","stopped_ball_without_neighborhood","full_root_without_neighborhood","q","exact_full_root"):
        if name=="q":
            prior,current = small_wide["estimates"]["q_single_blue"],large["estimates"]["source"]["q"]
        elif name=="exact_full_root":
            prior,current = small["estimates"]["full_root"]["same_archive_exact_full_root_loss"],large["estimates"]["source"][name]
        else:
            prior,current = (c["estimates"][name]["normalized_loss"] for c in (small,large))
        comparison[name] = {"L16":prior,"L32":current,"L32_minus_L16":current["value"]-prior["value"],
                            "independent_host_SE":float(np.hypot(prior["group_se"],current["group_se"]))}
    result = {"format":FORMAT,"R":R,"host_L":L,"m":MARGIN,"boundary":"periodic","beta":wide["beta"],
              "source_digest":digest,**json.loads(timing.read_text()),"old_reference":"native-bypass-repeat-physical-result.json",
              "physical_report_plan":{"independent_chain_groups":GROUPS,"reports_per_group":REPORTS,"native_replay_sweeps":KEPT,
                                      "cyclic_shifts":SHIFTS,"warm_SW_each_start":WARM,"kept_SW_each_start":SWEEPS},
              "fixed_geometry":"The actual R=16 bump weights around corners 000,011,101,110 are copied site-for-site into the larger torus, shifted by (8,8,8). Physical window centers on each axis are 12 and 20. The exclusion neighborhood remains one lattice spacing. Red radii run about the first red source over the whole host, to L/2; the red and blue supports can extend throughout the torus.",
              "source_law":"Replay the original L32 Swendsen-Wang zero-field configurations from their geometry-independent native spin seeds, read the same R16 window Y for both endpoints, and regenerate wide odd graphs on those original FK draws. Neither the spin trajectories nor the Ising temperature is changed by the readout. Draw frozen first-hit reports with replacement proportional to wide product source weights and the first-blue cut only. Use a distinct physical SW seed stream. For the full-root exact calibration, use all red and second-blue odd edges with independent native even sprinkling. Coincident second-blue sources have zero physical loss.",
              "physical_variance":"On every frozen report simulate the unmodified host and three exact edge-deleted hosts with shared physical SW randomness. Leave all spins, including isolated moments, in Y. Compare paired ensemble-mean variance losses across the four independent groups within each host. Source trajectories for L16 and L32 are distinct and the cross-host errors add their group variances.",
              "larger_host_scope":"No L64 estimate was undertaken. The same fixed report and sweep count would multiply the site and bond workloads by about eight on L64. The two primary sizes are reported at the matching protocol without extrapolation.",
              "raw_layout":{"source":SOURCE_COLUMNS,"physical":PHYSICAL_COLUMNS,"native_natural_columns":["A_YY_0","A_YY_1"]},
              "comparison":comparison,"L32":large}
    dest = OUTPUT/"native-bypass-repeat-host-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

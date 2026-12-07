# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare three periodic hosts at fixed L/R using archived native SW seeds."""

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
RAW = OUTPUT/"raw/native-bypass-repeat-equiscale"
REFERENCE = runpy.run_path(str(HERE/"native-bypass-repeat-calibration-64-run.py"))
CLEAN = REFERENCE["CLEAN"]
FORMAT = "native-bypass-repeat-equiscale/1"
SIZES = (16,32,64)
GROUPS, BURN, KEPT = 4,1024,256
SHIFTS, ROLES, TRIAL_FIELDS = (REFERENCE[k] for k in ("SHIFTS","ROLES","TRIAL_FIELDS"))
HEAD = ("wide_product_weight", "mean_three_native_union_events")


def read_report(tag):
    return json.loads((OUTPUT/f"native-bypass-repeat-{tag}-result.json").read_text())


def build(old64):
    source = HERE/"native-bypass-repeat-equiscale.cpp"
    archived = OUTPUT/old64["raw"][0]["first_hits"]
    includes = {p.name:p.read_bytes() for p in sorted(archived.parent.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected the five frozen archived replay libraries")
    headers = ("native-bypass-repeat-calibration-clean.hpp", "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp")
    digest = sha256(source.read_bytes()+b"".join(includes.values())+
                    b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-equiscale"
    if not binary.exists():
        for name,data in includes.items():
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def seed(R,L,group,purpose):
    return int.from_bytes(sha256(f"{FORMAT}:R{R}:L{L}:{group}:{purpose}".encode()).digest()[:8],"big")


def replay(binary,L,group,sw):
    R=L//2
    margin=max(1,R//16)
    fresh={name:seed(R,L,group,name) for name in ("wide0","wide1","wide2","full root","unmodified union")}
    stem=binary.parent/f"R{R}-L{L}-group{group:02d}-n{KEPT}"
    paths={tag:stem.with_name(stem.name+f"-{tag}.bin") for tag in ("native_FK","source")}
    start=monotonic()
    if not all(p.exists() for p in paths.values()):
        pending=[p.with_suffix(".bin.pending") for p in paths.values()]
        args=(binary,L,R,margin,BURN,KEPT,*sw,*fresh.values(),*pending)
        subprocess.run([str(x) for x in args],check=True)
        for src,dest in zip(pending,paths.values(),strict=True):
            src.replace(dest)
    elapsed=monotonic()-start
    fk=np.fromfile(paths["native_FK"],dtype="=f8").reshape(3,KEPT,4)
    data=np.fromfile(paths["source"],dtype="=f8").reshape(len(SHIFTS),KEPT,len(HEAD)+len(ROLES)*len(TRIAL_FIELDS))
    j=np.arange(KEPT)
    w=data[...,0]
    for i,s in enumerate(SHIFTS):
        expected=fk[0,j,0]*fk[1,(j+s)%KEPT,0]*fk[2,(j+2*s)%KEPT,0]
        if not np.allclose(w[i],expected,atol=1e-13,rtol=2e-13):
            raise ValueError("wide product weight differs from three FK source masses")
    event=data[...,len(HEAD):].reshape(-1,len(ROLES),len(TRIAL_FIELDS))
    count=event.mean(axis=1)
    if (not np.isfinite(data).all() or not np.isfinite(fk).all() or (fk[...,0]<=0).any()
            or (data[...,1]<0).any() or (data[...,1]>1).any() or (event[...,1]>event[...,2]).any()
            or (event[...,2]>event[...,0]).any() or not np.array_equal(event[...,0],event[...,3])):
        raise ValueError("inconsistent source, native or physical measures")
    manifest={"group":group,"native_SW_seeds":sw,"fresh_seeds":fresh,"wall_seconds":elapsed,
              **{name:str(p.relative_to(OUTPUT)) for name,p in paths.items()}}
    return fk,w.ravel(),data[...,1].ravel(),event,manifest


def process(results):
    stats=[]
    seam_rows=[]
    for fk,w,full,trial,manifest in results:
        v=fk.mean(axis=(0,1))
        y=trial.mean(axis=1)
        stats.append([w.sum(),w@y[:,0],w@y[:,1],w@y[:,2],w@full,*v])
        seam_rows.append((w,trial[...,3:],manifest))
    stats=np.array(stats)

    def point(keep):
        w,q,u,u_upper,full=stats[keep,:5].sum(axis=0)
        v,*image=stats[keep,5:].mean(axis=0)
        return {"q_first_cut":q/w,"full_root_physical_loss_given_first":u/q,
                "full_root_odd_upper_given_first":u_upper/q,"full_native_union_probability":full/w,
                "K_H_over_V_H_squared":2*full/w,"K_H_raw_fourth_quantity":2*full/w*v*v,"V_H":v,
                **{f"reflection_{axis}_G_over_V":i/v for axis,i in zip("xyz",image,strict=True)},
                "reflection_sum_G_over_V":sum(image)/v}

    ids=np.arange(GROUPS)
    center=point(ids>=0)
    errors=np.sqrt((GROUPS-1)*np.array([list(point(ids!=i).values()) for i in ids]).var(axis=0))
    seams=CLEAN["summarize"](seam_rows,stats[:,5])["estimates"]
    seams.pop("V_H_same_R16_units")
    return {"estimates":{name:{"value":float(x),"group_se":float(err)}
                         for (name,x),err in zip(center.items(),errors,strict=True)},
            "seams":seams,"per_group_sums_and_means":stats.tolist(),
            "raw":[r[-1] for r in results]}


def paired_L64(old64,new):
    """Both reports share the same four groups of native L64 trajectories."""
    maps={"q_first_cut":"first_hit","full_root_physical_loss_given_first":"exact_full_root",
          "z2":"two_trail_fixed","z3":"three_trail_fixed","unseamed_two":"two_trail_contact",
          "unseamed_three":"three_trail_contact","full_root_clean_first":"two_root_fixed"}
    old_source=[]
    old_variance=[]
    for row in old64["raw"]:
        data=np.fromfile(OUTPUT/row["first_hits"],dtype="=f8").reshape(-1,1+len(ROLES)*len(TRIAL_FIELDS))
        old_source.append((data[:,0],data[:,1:].reshape(-1,len(ROLES),len(TRIAL_FIELDS))))
        old_variance.append(np.fromfile(OUTPUT/row["unconditioned_native_reflection"],dtype="=f8").reshape(-1,4)[:,0].mean())

    def summary(source,variance,keep):
        w=sum(source[i][0].sum() for i in keep)
        v=np.mean(np.array(variance)[keep])
        u={tag:sum(weights@event[...,TRIAL_FIELDS.index(field)].mean(axis=1)
                   for i in keep for weights,event in [source[i]])/w for tag,field in maps.items()}
        u["full_root_physical_loss_given_first"]/=u["q_first_cut"]
        return {**u,"V_H":v,"two_raw_fourth_quantity":2*u["z2"]*v*v,
                "three_raw_fourth_quantity":(6*np.sqrt(3)*u["z3"]/5)**(2/3)*v*v}

    fresh=[(r[1],r[3]) for r in new]
    v=[r[0][...,0].mean() for r in new]
    ids=np.arange(GROUPS)

    def differences(keep):
        prior=summary(old_source,old_variance,keep)
        later=summary(fresh,v,keep)
        return {k:later[k]-x for k,x in prior.items()}

    dif=differences(ids)
    errors=np.sqrt((GROUPS-1)*np.array([tuple(differences(ids[ids!=i]).values()) for i in ids]).var(axis=0))
    return {k:{"R32_minus_R16":float(x),"paired_group_se":float(err)}
            for (k,x),err in zip(dif.items(),errors,strict=True)}


def main():
    wide,host,old64,clean=(read_report(tag) for tag in ("wide","host","calibration-L64","calibration-clean"))
    binary,digest=build(old64)
    histories={16:[(r["native_seeds"][0],r["native_seeds"][1],r["native_seeds"][3])
                   for r in next(c["raw"] for c in wide["cases"] if c["L"]==16)],
               32:[r["native_SW_seeds"][:3] for r in host["L32"]["raw"]],
               64:[[r["seeds"][f"SW{i}"] for i in range(3)] for r in old64["raw"]]}
    assert len({s for groups in histories.values() for row in groups for s in row})==len(SIZES)*GROUPS*3
    results={L:[None]*GROUPS for L in SIZES}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,L,i,sw):(L,i) for L in SIZES for i,sw in enumerate(histories[L])}
        for job in as_completed(jobs):
            L,i=jobs[job]
            results[L][i]=job.result()
            print(f"R{L//2} L{L} group {i:02d} verified",flush=True)
    timing=binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    comparison=next(c["estimates"] for c in clean["cases"] if c["L"]==32)
    report={"format":FORMAT,"source_digest":digest,"beta":wide["beta"],"boundary":"periodic",
            **json.loads(timing.read_text()),"independent_groups":GROUPS,"burn_per_original_SW_chain":BURN,
            "retained_per_SW_chain":KEPT,"uncensored_native_sweeps_per_size":GROUPS*3*KEPT,"cyclic_shifts":SHIFTS,
            "source_law":"Geometrically center four radius-scaled windows Y in each periodic host. Replay three archived independent zero-field SW spin trajectories per group. Resample source endpoints, parity and auxiliary sprinkling with fresh seeds. Use the product of the three unconditioned FK window source masses; symmetrize six ordered choices. The four time alignments in a group are dependent; error deletes independent groups.",
            "seams":"Windows remain centered. Fixed seams between L-1 and 0. Canonical trail follows the first unused odd edge in fixed +x,-x,+y,-y,+z,-z order, stopping at the second source. Clean scores exclude coincident pairs. Unseamed contact uses the same diagonals and normalizer. The native full union reference has no diagonal exclusion and includes all parity loops plus independently opened even bonds.",
            "full_root":"First blue must have no odd path avoiding red odd root. Whenever the independent second pair is distinct, exact physical loss uses all red and second blue odd bonds plus a native-rate independent sprinkling and checks whether deleting the full red odd root cuts the second pair. First-blue coincident endpoints use its marked vertex. Divide by the original first-cut mass.",
            "fourth_quantity":"The raw two- and three-trail quantities are 2 z2 V_H^2 and (6 sqrt(3) z3 / 5)^(2/3) V_H^2. They are finite Monte Carlo estimates. Geometry changes the window's original units; ratios at fixed L are paired by the shared underlying SW trajectories, with distinct conditioned sources.",
            "raw_layout":{"unconditioned_FK":["V_H","G_x","G_y","G_z"],"source_head":HEAD,"source_per_role":TRIAL_FIELDS},
            "group_columns":["W","W_first","W_exact","W_odd_upper","W_native_union","V_H","G_x","G_y","G_z"],
            "cases":[{"R":L//2,"L":L,"L_over_R":2,"m":max(1,L//32),**process(results[L])} for L in SIZES],
            "prior_R16_H32":{"q_first_cut":comparison["first_original"],"V_H":comparison["V_H_same_R16_units"],
                             "z2":comparison["two_trail_fixed"],"z3":comparison["three_trail_fixed"],
                             "exact_full_root":host["comparison"]["exact_full_root"]["L32"]},
            "L64_same_SW_trajectory_differences_R32_vs_R16":paired_L64(old64,results[64])}
    destination=OUTPUT/"native-bypass-repeat-equiscale-result.json"
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()

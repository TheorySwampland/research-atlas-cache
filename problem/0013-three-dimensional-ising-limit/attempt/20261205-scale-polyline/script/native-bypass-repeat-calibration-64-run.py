# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""L64 fixed-window ES triples and a light coupled physical replay."""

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
CLEAN = runpy.run_path(str(HERE/"native-bypass-repeat-calibration-clean-run.py"))
RAW = CAL["RAW"]
FORMAT = "native-bypass-repeat-calibration-L64/1"
R,L,MARGIN = 16,64,1
GROUPS,BURN,KEPT,REPORTS,WARM,RETAIN = 4,1024,256,3,128,96
SHIFTS = (0,47,113,181)
ROLES = tuple((r,b) for r in range(3) for b in range(3) if r!=b)
TRIAL_FIELDS = ("first_hit","exact_full_root","odd_full_root_upper",*CLEAN["FIELDS"])
PHYSICAL_FIELDS = ("shift","draw","red","first_blue","first_key","isolated_sites","deleted_edges","selection_probability",
                   *(f"{start}_{half}_{m}" for start in ("hot","cold") for half in ("first","second") for m in ("H","deleted")))


def build(host):
    source = HERE/"native-bypass-repeat-calibration-64.cpp"
    include = CAL["libraries"](host)
    prefix,found,_ = (HERE/"native-bypass-repeat-physical.cpp").read_text().partition("\nint main(")
    if not found:
        raise ValueError("cannot isolate the two-model physical SW entry")
    include["native-bypass-repeat-physical-lib.inc"] = (prefix+"\n").encode()
    wide = include["native-bypass-repeat-wide-lib.inc"].decode()
    before = "    Record* destination = nullptr;"
    if wide.count(before)!=1:
        raise ValueError("the wide-window single-current hook is ambiguous")
    wide = wide.replace(before,
        "    double sample_one(const FKChain& chain,Odd& marked,std::vector<int>& untrimmed) {\n"
        "        const double total = draw(chain,0,marked);\n"
        "        untrimmed = parity.odd;\n"
        "        return total;\n    }\n\n"+before)
    include["native-bypass-repeat-wide-lib.inc"] = wide.encode()
    headers = b"".join((HERE/name).read_bytes() for name in ("native-bypass-repeat-calibration.hpp",
                       "native-bypass-repeat-calibration-clean.hpp","native-bypass-repeat.cpp"))
    digest = sha256(source.read_bytes()+b"".join(include.values())+headers).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-calibration-64"
    if not binary.exists():
        for name,data in include.items():
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def seed(group,role):
    return int.from_bytes(sha256(f"{FORMAT}:R16:L64:{group}:{role}".encode()).digest()[:8],"big")


def replay(binary,group):
    names = (*(f"SW{i}" for i in range(3)),*(f"wide{i}" for i in range(3)),"physical sprinkling","selection","SW calibration")
    seeds = [seed(group,role) for role in names]
    prefix = binary.parent/f"R16-L64-triple-{group:02d}-n{KEPT}"
    keys = ("unconditioned_native_reflection","first_hits","physical_SW")
    paths = {key:prefix.with_name(prefix.name+"-"+key+".bin") for key in keys}
    if not all(p.exists() for p in paths.values()):
        pending = [p.with_suffix(".bin.pending") for p in paths.values()]
        args = (binary,*seeds,BURN,KEPT,REPORTS,WARM,RETAIN,*pending)
        subprocess.run([str(arg) for arg in args],check=True)
        for source,dest in zip(pending,paths.values(),strict=True):
            source.replace(dest)
    native = np.fromfile(paths[keys[0]],dtype="=f8").reshape(3,KEPT,4)
    source = np.fromfile(paths[keys[1]],dtype="=f8").reshape(len(SHIFTS),KEPT,1+len(TRIAL_FIELDS)*len(ROLES))
    physical = np.fromfile(paths[keys[2]],dtype="=f8").reshape(REPORTS,len(PHYSICAL_FIELDS))
    w = source[:,:,0]
    trial = source[:,:,1:].reshape(len(SHIFTS),KEPT,len(ROLES),len(TRIAL_FIELDS))
    first,exact,upper = (trial[...,j] for j in range(3))
    mass = (w[:,:,None]*first).sum()
    if (not all(np.isfinite(x).all() for x in (native,source,physical)) or np.any(exact>upper) or np.any(upper>first)
            or not np.array_equal(first,trial[...,3]) or np.any(native[...,0]<=0) or np.any(native<0)
            or np.any(physical[:,8:]<=0)):
        raise ValueError("nonphysical L64 ES, cut or SW measurement")
    for i,s in enumerate(SHIFTS):
        j=np.arange(KEPT)
        expected=native[0,j,0]*native[1,(j+s)%KEPT,0]*native[2,(j+2*s)%KEPT,0]
        if not np.array_equal(w[i],expected):
            raise ValueError("L64 paired role slot has the wrong three-current weight")
    for row in physical:
        shift,draw,red,blue,key = map(int,row[:5])
        j = SHIFTS.index(shift)
        if (not first[j,draw,ROLES.index((red,blue))] or key>=(L//2+1)*L**3
                or not np.isclose(row[7],w[j,draw]/mass,rtol=2e-12,atol=0)):
            raise ValueError("physical report was not drawn from the fixed first-hit law")
    measured = physical[:,8:].reshape(REPORTS,2,2,2)
    empty = physical[:,6]==0
    if not np.array_equal(measured[empty,...,0],measured[empty,...,1]):
        raise ValueError("an empty physical deletion changed the coupled SW graph")
    return native,w,first,exact,upper,physical,trial[...,3:],{
        "group":group,"seeds":dict(zip(names,seeds,strict=True)),
        **{key:str(path.relative_to(OUTPUT)) for key,path in paths.items()},
        "frozen_slots_and_probabilities":physical[:,:8].tolist(),
    }


def summarize(results):
    values,weights,cut,exact,upper,phys,seams,raw = zip(*results)
    grouped = np.array([[w.sum(),(w*f.mean(axis=2)).sum(),(w*e.mean(axis=2)).sum(),(w*u.mean(axis=2)).sum()]
                        for w,f,e,u in zip(weights,cut,exact,upper,strict=True)])
    originals = np.array([v.mean(axis=(0,1)) for v in values])
    first_minus_second = np.array([v[:,KEPT//2:].mean(axis=(0,1))-v[:,:KEPT//2].mean(axis=(0,1)) for v in values])
    matrices = np.array([x[:,8:].reshape(REPORTS,2,2,2).mean(axis=0) for x in phys])

    def point(mask):
        weight,first,both,top = grouped[mask].sum(axis=0)
        n = originals[mask].mean(axis=0)
        t = np.einsum("g,ghbp->hbp",grouped[mask,1]/first,matrices[mask])
        v = t.mean(axis=(0,1))
        hot,cold = t.mean(axis=1)
        early,late = t.mean(axis=0)
        loss = lambda pair: 1-pair[1]/pair[0]
        return {"q_first_cut":first/weight,"exact_full_root_loss_given_first":both/first,"odd_upper_full_root_given_first":top/first,
                "V_H_unconditioned_FK":n[0],**{f"reflection_{axis}_G_over_V":n[i+1]/n[0] for i,axis in enumerate("xyz")},
                "reflection_sum_G_over_V":n[1:].sum()/n[0],"native_V_second_half_minus_first_half":first_minus_second[mask,0].mean(),
                "H_direct_SW_variance":v[0],"full_root_without_neighborhood_direct_SW_variance":v[1],
                "H_direct_SW_minus_unconditioned_FK":v[0]-n[0],"full_root_without_neighborhood_direct_loss":loss(v),
                "direct_loss_cold_minus_hot":loss(cold)-loss(hot),"direct_loss_second_half_minus_first_half":loss(late)-loss(early)}

    ids = np.arange(len(results))
    center = point(ids>=0)
    deletes = np.array([tuple(point(ids!=i).values()) for i in ids])
    error = np.sqrt((len(ids)-1)*deletes.var(axis=0))
    estimates = {key:{"value":float(value),"group_se":float(se)} for (key,value),se in zip(center.items(),error,strict=True)}
    support = CAL["HOST"]["PHYSICAL"]["FK"]["LAYER"]["WIDE"]["PEEL"]["OLD"]["support"]
    seam_summary = CLEAN["summarize"]([(w.ravel(),event.reshape(-1,len(ROLES),len(CLEAN["FIELDS"])),location)
                                      for w,event,location in zip(weights,seams,raw,strict=True)],originals[:,0])
    return {"estimates":estimates,"raw":raw,"seam_estimates":seam_summary["estimates"],
            "uncensored_native_FK_sweeps":3*KEPT*len(results),"direct_physical_reports":REPORTS*len(results),
            "per_group_q":(grouped[:,1]/grouped[:,0]).tolist(),"per_group_exact_full_root":(grouped[:,2]/grouped[:,1]).tolist(),
            "nominal_weight_support":{"first_cut":support(np.concatenate([(w*f.mean(axis=2)).ravel() for w,f in zip(weights,cut)])),
                                      "exact_full_root":support(np.concatenate([(w*e.mean(axis=2)).ravel() for w,e in zip(weights,exact)]))}}


def main():
    host = json.loads((OUTPUT/"native-bypass-repeat-host-result.json").read_text())
    binary,digest = build(host)
    start = monotonic()
    results = [None]*GROUPS
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs = {workers.submit(replay,binary,i):i for i in range(GROUPS)}
        for task in as_completed(jobs):
            i = jobs[task]
            results[i] = task.result()
            print(f"R16 L64 native ES triple and physical group {i:02d} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    measured = summarize(results)
    comparison = {}
    for name,old_name in (("q_first_cut","q"),("exact_full_root_loss_given_first","exact_full_root")):
        earlier = host["comparison"][old_name]["L32"]
        current = measured["estimates"][name]
        comparison[name] = {"L64_minus_L32":current["value"]-earlier["value"],
                            "independent_host_SE":float(np.hypot(current["group_se"],earlier["group_se"]))}
    report = {"format":FORMAT,"source_digest":digest,"R":R,"L":L,"m":MARGIN,"beta":host["beta"],"boundary":"periodic",
              **json.loads(timing.read_text()),"independent_ES_triples":GROUPS,"burn_per_SW_chain":BURN,"kept_per_SW_chain":KEPT,
              "cyclic_shifts":SHIFTS,"physical_reports_per_group":REPORTS,"physical_burn_per_start":WARM,
              "physical_retained_per_start":RETAIN,
              "sources":"Three independent original zero-field ES chains per group. Wide R16 weights are copied into the L64 torus with center (32,32,32). At each cyclic alignment use the product of the three wide source weights and average all six physical choices of red, first blue and second blue. Source coincidences in the first trial use its single marked vertex. All physical and exact second-blue coincidences score zero.",
              "full_root_exact":"Read the first odd path cutoff. Then use both complete original remaining parities (including unmarked loops) of red and the independent second blue and an independent tanh(beta)^2 sprinkling. Delete full red S and check disconnection of the distinct second pair. Divide by the first-hit probability.",
              "reflection":"For every unconditioned ES frame accumulate FK mass covariance between the original Y and Y reflected in one coordinate at a time. Use axis planes at positions 16 and 48. These put the reflected center half a period away, giving a minimum normal support gap of 20 sites. Ratios use the same underlying FK variance. Group errors delete one independent three-chain group.",
              "direct_variance":"Independently sample a few reports per group with replacement proportional to the first-hit law. Apply exact deletion of incident edges for S outside the unit neighborhood of the stopped first-blue contacts, leaving isolated sites in the wide window. Run only H and this modified Hamiltonian with shared physical coins. The separate hot/cold and half-block differences diagnose the finite physical replay.",
              "seams":"Using the same native triples, score the complete marked odd components and the fixed-neighbor real odd trails with the same unconditional normalizer and diagonal exclusions as the companion seam report. Compare the three fixed terminal seams and the uniform average of the 52 allowable seams at each axis.",
              "raw_layout":{"native":["V_H","G_x","G_y","G_z"],"source_weight_and_6_trials":{"head":"triple weight","trial":TRIAL_FIELDS},
                            "physical":PHYSICAL_FIELDS},"comparison":comparison,**measured}
    dest = OUTPUT/"native-bypass-repeat-calibration-L64-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

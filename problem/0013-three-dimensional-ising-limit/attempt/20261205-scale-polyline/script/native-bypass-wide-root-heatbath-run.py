# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Test a fixed red-local batch of genuine coupled FK heat baths under the archived wide-window law."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-bypass-wide-root-heatbath"
SOFT=OUTPUT/"native-bypass-repeat-soft-seam-result.json"
BASELINE=OUTPUT/"native-bypass-wide-root-fk-result.json"
NATIVE=OUTPUT/"native-bypass-four-tip-result.json"
DESTINATION=OUTPUT/"native-bypass-wide-root-heatbath-result.json"
FORMAT="native-bypass-wide-root-heatbath/1"
ROLES=tuple((a,b) for a in range(3) for b in range(3) if a!=b)
COLS=("first_cut","original_upper","initial_lower","early_upper","early_lower","final_upper","final_lower",
      "edges_in_batch","initial_loss_derivative_on_batch","initial_positive_gradient_edges","discordant_updates")
BASE=("source_mass0","source_mass1","source_mass2")
TIMEOUT=135
BATCH_LIMIT,CHECKPOINT=384,64


def build(native):
    source=HERE/"native-bypass-wide-root-heatbath.cpp"
    archive=(OUTPUT/native["cases"][0]["raw"][0]["chains"][0]["data"]).parent
    include={p.name:p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(include)!=5:
        raise ValueError("the archived FK and marked-root libraries are required")
    lib,separator,_=(HERE/"native-bypass-wide-root-fk.cpp").read_text().partition("\nint main(")
    if not separator:
        raise ValueError("the original wide FK replay library could not be isolated")
    include["native-bypass-wide-root-fk-lib.inc"]=(lib+"\n").encode()
    headers=("native-bypass-repeat-soft-seam.cpp","native-bypass-repeat-calibration-clean.hpp",
             "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(include.values())+
                  b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-wide-root-heatbath"
    if not binary.exists():
        for name,value in include.items():
            (folder/name).write_bytes(value)
        pending=binary.with_suffix(".pending")
        cmd=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",folder,"-I",HERE,source,"-o",pending)
        subprocess.run([str(x) for x in cmd],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,soft,L,reference,benchmark):
    i=reference["group"]
    kept=soft["retained_per_chain"]
    n=kept*len(soft["shifts"])
    native=np.fromfile(OUTPUT/reference["cross_sources"],dtype="=f8").reshape(n,-1)
    head=soft["raw_layout"]["cross_head"]
    fields=soft["raw_layout"]["per_ordered_role"]
    prior=native[:,len(head):].reshape(n,len(ROLES),len(fields))
    hard_fk=np.fromfile(OUTPUT/benchmark["blue_FK_losses"],dtype="=f8").reshape(n,3+len(ROLES)*5)[:,3:]
    hard_fk=hard_fk.reshape(n,len(ROLES),5)[...,2]
    seed=int.from_bytes(sha256(f"{FORMAT}:L{L}:group{i}:shared-edge-uniforms".encode()).digest()[:8],"big")
    old=[reference["seeds"][f"{tag}{j}"] for tag in ("SW","wide") for j in range(3)]
    output=binary.parent/f"R{L//2}-L{L}-group{i:02d}-n{kept}.bin"
    start=monotonic()
    if not output.exists():
        pending=output.with_suffix(".bin.pending")
        args=(binary,L,L//2,soft["burn_per_chain"],kept,*old,seed,pending)
        subprocess.run([str(x) for x in args],check=True,timeout=TIMEOUT)
        pending.replace(output)
    row=np.fromfile(output,dtype="=f8").reshape(n,len(BASE)+len(ROLES)*len(COLS))
    trials=row[:,len(BASE):].reshape(n,len(ROLES),len(COLS))
    first,u0,l0,u64,l64,uB,lB,k,grad,active,discordant=trials.transpose(2,0,1)
    m=native[:,:3]
    if (not np.allclose(m,row[:,:3],atol=2e-15,rtol=2e-14) or not np.array_equal(first,prior[...,0])
            or not np.allclose(u0-l0,hard_fk,atol=3e-12,rtol=3e-12)):
        raise ValueError("the archived source weights, first cut, or initial hard FK certificate did not reproduce")
    if (not np.isfinite(row).all() or np.any(l0>u0) or np.any(l64>u64) or np.any(lB>uB) or np.any(grad<0)
            or np.any(k>BATCH_LIMIT) or np.any(active>k) or np.any(discordant>k)):
        raise ValueError("actual coupled FK updates no longer preserve the original-to-deleted graph order")
    w=m.prod(axis=-1)
    m_blue=m[:,[3-a-b for a,b in ROLES]]
    r0,r64,rB=((a-b)/m_blue for a,b in ((u0,l0),(u64,l64),(uB,lB)))
    g=grad/m_blue
    single=np.divide(g,k,out=np.zeros_like(g),where=k>0)
    cols={"first":first,"initial":r0,"early":r64,"batch":rB,"exact":prior[...,1],"derivative":g,
          "one_edge_expectation":single,"upper_drift_early":(u64-u0)/m_blue,"upper_drift_batch":(uB-u0)/m_blue,
          "lower_mass_reduction_early":(l0-l64)/m_blue,"lower_mass_reduction_batch":(l0-lB)/m_blue,
          "edges":k,"active_gradient_edges":active,"discordant_updates":discordant}
    stats={name:float(w@value.mean(axis=1)) for name,value in cols.items()}
    stats["all"]=float(w.sum())
    support={}
    for kind,value in (("first",first),("batch",rB),("strict_positive_batch_addition",np.maximum(rB-r0,0)),
                       ("positive_derivative",g)):
        a=w[:,None]*value
        b=a.mean(axis=1)
        support[kind]=(int(np.count_nonzero(a)),int(np.count_nonzero(b)),float(b.sum()),float(b@b),float(b.max()))
    meta={"group":i,"old_SW_and_source_seeds":old,"old_soft_raw":reference["cross_sources"],
          "initial_hard_FK_reference":benchmark["blue_FK_losses"],"new_shared_uniform_seed":seed,
          "results":str(output.relative_to(OUTPUT)),"max_absolute_initial_Hard_FK_mass_error":float(np.max(np.abs(u0-l0-hard_fk))),
          "replay_or_cached_audit_seconds":monotonic()-start}
    return stats,support,meta


def summarize(groups):
    ids=np.arange(len(groups))

    def point(keep):
        r={name:sum(groups[i][0][name] for i in ids[keep]) for name in groups[0][0]}
        p=r["first"]
        return {"q_first":p/r["all"],"r_initial_hard_FK":r["initial"]/p,"r_after_first_64_or_batch_end":r["early"]/p,
                "r_after_full_batch":r["batch"]/p,"r_original_exact":r["exact"]/p,
                "r_after_first_64_original_upper":(r["initial"]+r["lower_mass_reduction_early"])/p,
                "r_after_full_batch_original_upper":(r["initial"]+r["lower_mass_reduction_batch"])/p,
                "matched_after_64_minus_initial":(r["early"]-r["initial"])/p,
                "matched_batch_minus_initial":(r["batch"]-r["initial"])/p,
                "matched_batch_minus_64":(r["batch"]-r["early"])/p,
                "matched_exact_minus_batch":(r["exact"]-r["batch"])/p,
                "upper_mass_drift_after_64":r["upper_drift_early"]/p,"upper_mass_drift_after_batch":r["upper_drift_batch"]/p,
                "lower_mass_reduction_after_64":r["lower_mass_reduction_early"]/p,
                "lower_mass_reduction_after_batch":r["lower_mass_reduction_batch"]/p,
                "initial_batch_unit_edge_clock_derivative":r["derivative"]/p,
                "exact_single_uniform_batch_edge_increment":r["one_edge_expectation"]/p,
                **{f"mean_{k}_given_first":r[k]/p for k in ("edges","active_gradient_edges","discordant_updates")}}

    current=point(ids>=0)
    deleted=np.array([list(point(ids!=i).values()) for i in ids])
    error=np.sqrt((len(ids)-1)*deleted.var(axis=0))
    estimates={k:{"value":float(x),"group_se":float(e)} for (k,x),e in zip(current.items(),error,strict=True)}
    support={}
    for key in groups[0][1]:
        counts=np.array([g[1][key] for g in groups])
        pos,slots,w,w2,_=counts.sum(axis=0)
        support[key]={"positive_roles":int(pos),"positive_time_slots":int(slots),
                      "nominal_time_slot_weight_ESS":float(w*w/w2) if w2>0 else None,
                      "largest_time_slot_share":float(counts[:,4].max()/w) if w>0 else None}
    return {"estimates":estimates,"support":support,"group_totals":[g[0] for g in groups],"raw":[g[2] for g in groups]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-L64",action="store_true",help="also replay the optional archived L64 groups")
    args=parser.parse_args()
    prior=json.loads(DESTINATION.read_text()) if DESTINATION.is_file() else {"cases":[]}
    keep_L64=args.include_L64 or any(c["L"]==64 for c in prior["cases"])
    sizes=(16,32,64) if keep_L64 else (16,32)
    previous=json.loads(BASELINE.read_text())
    native=json.loads(NATIVE.read_text())
    soft=json.loads(SOFT.read_text())
    if tuple(map(tuple,soft["raw_layout"]["roles"]))!=ROLES: raise ValueError("archived wide roles changed")
    refs={(c["L"],row["group"]):row for c in previous["cases"] for row in c["raw"]}
    binary,digest=build(native)
    groups={L:[None]*soft["independent_groups"] for L in sizes}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,soft,c["L"],r,refs[c["L"],r["group"]]):(c["L"],r["group"])
              for c in soft["cases"] if c["L"] in groups for r in c["raw"]}
        for task in as_completed(jobs):
            L,i=jobs[task]
            groups[L][i]=task.result()
            print(f"R{L//2} L{L} group {i:02d}: first hits and initial lower graph reproduced",flush=True)
            if all(row is not None for row in groups[L]):
                t=summarize(groups[L])["estimates"]
                print(f"R{L//2} L{L} "+" ".join(f"{s}={t[s]['value']:.7f}" for s in
                      ("r_initial_hard_FK","r_after_first_64_or_batch_end","r_after_full_batch","matched_batch_minus_initial",
                       "initial_batch_unit_edge_clock_derivative","exact_single_uniform_batch_edge_increment")),flush=True)
    report={"format":FORMAT,"source_digest":digest,"workers":2,"current_wall_seconds":monotonic()-start,
            "reference_same_first_cut":str(SOFT.relative_to(OUTPUT)),"reference_original_FK_cut":str(BASELINE.relative_to(OUTPUT)),
            "bulk_beta":soft["bulk_beta"],"boundary":soft["boundary"],"original_groups":soft["independent_groups"],
            "ranked_batch_limit":BATCH_LIMIT,"batch_prefix_checkpoint":CHECKPOINT,
            "selection":"Use the original weak-seam wide Y and three independent original SW streams, the actual red marked odd root S, and the unchanged first-blue cut. On the blue graph D delete every physical edge incident on S, leaving all sites. The batch consists of common physical edges with at least one endpoint neighboring S. Rank by the total number of red neighbors of their two endpoints, then by physical edge index, and take the first 384. The batch and its order do not inspect the independent third blue FK graph.",
            "coupling":"The independent third original FK frame includes all open forest and off-forest edges. Start the upper graph from this frame and the lower from its restriction to D. Freeze all edges outside the batch and contract their actual occupied components in each arm. At each true sequential update read the current endpoint connection in that arm with this edge temporarily omitted. Apply a common fresh uniform with thresholds p=1-exp(-2J_e) and t=tanh(J_e) for already connected and disconnected endpoints, respectively. This preserves exact subgraph order and the upper original equilibrium marginal. The lower remains above the physical equilibrium of D.",
            "derivative":"Before updating any batch edge, evaluate the initial conditional single-edge gain for each edge with that edge temporarily omitted. It is (p-t) times twice the product of the two lower Y masses when the upper endpoints connect and the lower endpoints separate. Sum over selected edges for the initial loss derivative when each chosen edge has a unit clock. Its arithmetic mean over the preselected edges gives the exact expected increment from one independently uniform edge update. The derivative sum is not a bound on a simultaneous or sequential pass.",
            "readout":"Use the same three original magnetic weights and original first-cut denominator. Compute Y×Y FK connection masses on the unfiltered third FK frame, dividing by its own original FK magnet mass before inserting the old triple product; that factor cancels algebraically. The updated paired difference is a lower certificate in expectation. The archived original upper can also be used as a common reference since the upper marginal is stationary. Report the upper drift and reduction of the lower separately. Delete each independent original group with both stage measurements kept paired.",
            "raw_layout":{"head":BASE,"each_ordered_role":COLS,"ordered_roles":ROLES,"shifts":soft["shifts"]},
            "cases":[{"R":L//2,"L":L,**summarize(rows)} for L,rows in groups.items()]}
    temp=DESTINATION.with_suffix(".pending")
    temp.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    temp.replace(DESTINATION)


if __name__=="__main__":
    main()

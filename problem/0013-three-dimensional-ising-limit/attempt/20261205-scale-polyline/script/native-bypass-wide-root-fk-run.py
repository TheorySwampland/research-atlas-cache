# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Use original wide-window first hits and independent third blue FK replays to certify half-strength loss."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-bypass-wide-root-fk"
REFERENCE=OUTPUT/"native-bypass-repeat-soft-seam-result.json"
NATIVE=OUTPUT/"native-bypass-four-tip-result.json"
SIZES=(16,32,64)
DESTINATION=OUTPUT/"native-bypass-wide-root-fk-result.json"
REPLAY_TIMEOUT_SECONDS=140
FORMAT="native-bypass-wide-root-fk/1"
ROLES=tuple((a,b) for a in range(3) for b in range(3) if a!=b)
COLS=("first_cut","half_loss_FK_mass","hard_loss_FK_mass","affected_original_open_edges","retained_affected_open_edges")
BASE=("source_mass0","source_mass1","source_mass2")


def build(native):
    source=HERE/"native-bypass-wide-root-fk.cpp"
    original=(OUTPUT/native["cases"][0]["raw"][0]["chains"][0]["data"]).parent
    includes={k.name:k.read_bytes() for k in sorted(original.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("missing the archived weak-seam blue FK library")
    headers=("native-bypass-repeat-soft-seam.cpp","native-bypass-repeat-calibration-clean.hpp",
             "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/k).read_bytes() for k in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-wide-root-fk"
    if not binary.exists():
        for key,value in includes.items():
            (folder/key).write_bytes(value)
        pending=binary.with_suffix(".pending")
        args=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",folder,"-I",HERE,source,"-o",pending)
        subprocess.run([str(x) for x in args],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,soft,L,reference,cached):
    group=reference["group"]
    kept=soft["retained_per_chain"]
    swaps=soft["shifts"]
    old_head=soft["raw_layout"]["cross_head"]
    old_trial=soft["raw_layout"]["per_ordered_role"]
    n=len(swaps)*kept
    old=np.fromfile(OUTPUT/reference["cross_sources"],dtype="=f8").reshape(n,-1)
    events=old[:,len(old_head):].reshape(n,len(ROLES),len(old_trial))
    seed=int.from_bytes(sha256(f"{FORMAT}:L{L}:group{group}:half".encode()).digest()[:8],"big")
    original=[reference["seeds"][f"{tag}{j}"] for tag in ("SW","wide") for j in range(3)]
    output=OUTPUT/cached if cached else binary.parent/f"R{L//2}-L{L}-group{group:02d}-n{kept}.bin"
    if cached and not output.is_file():
        raise FileNotFoundError(f"missing preserved archived replay {output}")
    start=monotonic()
    if not output.exists():
        pending=output.with_suffix(".bin.pending")
        args=(binary,L,L//2,soft["burn_per_chain"],kept,*original,seed,pending)
        subprocess.run([str(x) for x in args],check=True,timeout=REPLAY_TIMEOUT_SECONDS)
        pending.replace(output)
    row=np.fromfile(output,dtype="=f8").reshape(n,len(BASE)+len(ROLES)*len(COLS))
    m=old[:,:len(BASE)]
    trial=row[:,len(BASE):].reshape(n,len(ROLES),len(COLS))
    first,half,hard,deletions,restored=trial.transpose(2,0,1)
    weight_roundoff=float(np.max(np.abs(m-row[:,:len(BASE)])))
    if (not np.allclose(m,row[:,:len(BASE)],atol=2e-15,rtol=2e-14)
            or not np.array_equal(first,events[...,0])):
        raise ValueError("replayed source masses or the unchanged original first-hit reports do not match")
    m_blue=m[:,[3-a-b for a,b in ROLES]]
    if (not np.isfinite(row).all() or np.any(m_blue<=0) or np.any(half<0) or np.any(half>hard)
            or np.any(hard>m_blue+2e-13) or np.any(deletions<restored) or np.any(hard[first==0]>0)):
        raise ValueError("the saved same-root FK certificates are not nested probability masses")
    w=m.prod(axis=-1)
    support={}
    for name,test in (("first",first),("half",half/m_blue),("hard",hard/m_blue),("original_exact",events[...,1])):
        mass=w[:,None]*test
        slots=mass.mean(axis=1)
        support[name]={"positive_role_slots":int(np.count_nonzero(mass)),"positive_time_slots":int(np.count_nonzero(slots)),
                       "weight_at_slots":float(slots.sum()),"slot_squared_weight":float(slots@slots),
                       "max_slot_weight":float(slots.max())}
    values=np.array([w.sum(),w@first.mean(axis=1),w@(half/m_blue).mean(axis=1),w@(hard/m_blue).mean(axis=1),
                     w@events[...,1].mean(axis=1),w@deletions.mean(axis=1),w@restored.mean(axis=1)])
    meta={"group":group,"original_single_frames":reference["single_FK"],"archived_source_triples":reference["cross_sources"],
          "archived_SW_and_wide_seeds":original,"independent_half_coins_seed":seed,"blue_FK_losses":str(output.relative_to(OUTPUT)),
          "kernel_digest":output.parent.name,"reused_cache":bool(cached),
          "max_replayed_source_mass_roundoff":weight_roundoff,"current_replay_or_cached_audit_seconds":monotonic()-start}
    return values,support,meta


def summarize(groups):
    totals=np.array([x[0] for x in groups])
    idx=np.arange(len(groups))

    def point(keep):
        w,q,a,b,e,examined,restored=totals[keep].sum(axis=0)
        r=a/q
        return {"q_same_original_first":q/w,"r_half_FK_given_first":r,"r_hard_FK_given_first":b/q,
                "r_hard_exact_given_first":e/q,"d_Y_lower_from_half_FK":12*r*r/25,
                "half_minus_hard_FK":(a-b)/q,"half_minus_hard_exact":(a-e)/q,
                "mean_affected_open_edges_given_first":examined/q,"mean_retained_affected_open_edges_given_first":restored/q}

    center=point(idx>=0)
    leave=np.array([list(point(idx!=i).values()) for i in idx])
    se=np.sqrt((len(idx)-1)*leave.var(axis=0))
    estimates={k:{"value":float(x),"group_se":float(e)} for (k,x),e in zip(center.items(),se,strict=True)}
    support={}
    for key in groups[0][1]:
        parts=[g[1][key] for g in groups]
        w=sum(x["weight_at_slots"] for x in parts)
        w2=sum(x["slot_squared_weight"] for x in parts)
        support[key]={"positive_role_slots":sum(x["positive_role_slots"] for x in parts),
                      "positive_time_slots":sum(x["positive_time_slots"] for x in parts),
                      "nominal_slot_weight_ESS":w*w/w2 if w2>0 else None,
                      "largest_slot_share":max(x["max_slot_weight"] for x in parts)/w if w>0 else None}
    return {"estimates":estimates,"support":support,"group_totals":totals.tolist(),"raw":[r[2] for r in groups]}


def main():
    native=json.loads(NATIVE.read_text())
    soft=json.loads(REFERENCE.read_text())
    prior=json.loads(DESTINATION.read_text()) if DESTINATION.is_file() else {"cases":[]}
    cached={(c["L"],r["group"]):r["blue_FK_losses"] for c in prior["cases"] for r in c["raw"]}
    if tuple(map(tuple,soft["raw_layout"]["roles"]))!=ROLES:
        raise ValueError("wide-window ordered role layout changed")
    binary,digest=build(native)
    groups={L:[None]*soft["independent_groups"] for L in SIZES}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,soft,c["L"],r,cached.get((c["L"],r["group"]))):(c["L"],r["group"]) for c in soft["cases"]
              if c["L"] in SIZES for r in c["raw"]}
        for task in as_completed(jobs):
            L,i=jobs[task]
            groups[L][i]=task.result()
            print(f"R{L//2} L{L} group {i:02d}: unchanged first hits and full archived blue FK verified",flush=True)
            if all(row is not None for row in groups[L]):
                e=summarize(groups[L])["estimates"]
                print(f"R{L//2} L{L} "+" ".join(f"{x}={e[x]['value']:.6f}" for x in
                      ("r_half_FK_given_first","r_hard_FK_given_first","r_hard_exact_given_first","d_Y_lower_from_half_FK")),flush=True)
    times={L:[(OUTPUT/row[2]["blue_FK_losses"]).stat().st_mtime for row in rows] for L,rows in groups.items()}
    report={"format":FORMAT,"source_digest":digest,"workers":2,
            "raw_replay_output_span_seconds_by_size":{L:max(t)-min(t) for L,t in times.items()},
            "current_replay_or_cached_audit_seconds":monotonic()-start,"old_soft_seam_reference":str(REFERENCE.relative_to(OUTPUT)),
            "boundary":soft["boundary"],"bulk_beta":soft["bulk_beta"],"original_groups":soft["independent_groups"],
            "original_SW_burn":soft["burn_per_chain"],"original_SW_kept":soft["retained_per_chain"],
            "old_source_roles":ROLES,"old_cyclic_alignments":soft["shifts"],
            "conditioning":"Reproduce the original width-Y red odd source component and first blue odd cut, with the unchanged SW seeds, endpoint/parity seeds, six source roles and time alignments. In the original third independent stream reuse the full unmodified FK occupied graph, including tree and non-tree bonds. Integrate the variance-weighted connection over both copies of Y in that same FK frame. The first-cut event matches each archived row exactly. Use the original archived weights after checking the replayed masses up to floating-point roundoff.",
            "physical_masks":"Use all original physical bonds incident to the complete red marked odd component S, preserving every site and its diagonal susceptibility. At hard strength delete all affected occupied blue bonds. At half odd strength retain each affected occupied bond with independent probability (1+tanh(J_e))/(2+tanh(J_e)) and keep all others. Score the FK difference in the mass of blue Y×Y connectivity, divided by the original third-frame FK mass before applying the archived triple weight. Both scores are lower certificates for their respective physical loss.",
            "normalization":"Divide by the unchanged weighted first-cut mass. The archived exact full-strength read has its original third source endpoints; retain it as a matched reference. Group errors delete one of the four original independent groups including all shared source alignments. The estimate of a strict analytic lower bound 12 r^2/25 is a finite Monte Carlo plug-in, not a confidence bound.",
            "raw_layout":{"head":BASE,"each_ordered_role":COLS,"group_totals":["triple_weight","first_weight","half_FK_weight",
                          "hard_FK_weight","archived_exact_weight","weighted_affected_open","weighted_retained_affected_open"]},
            "cases":[{"R":L//2,"L":L,**summarize(rows)} for L,rows in groups.items()]}
    pending=DESTINATION.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(DESTINATION)


if __name__=="__main__":
    main()

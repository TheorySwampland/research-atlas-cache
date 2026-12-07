# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Probe complete two-current loss for a torus with scale-dependent weak seams."""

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
RAW=OUTPUT/"raw/native-bypass-repeat-soft-seam"
DESTINATION=OUTPUT/"native-bypass-repeat-soft-seam-result.json"
NATIVE_REFERENCE=OUTPUT/"native-bypass-repeat-equiscale-result.json"
FORMAT="native-bypass-repeat-soft-seam/1"
SIZES=(16,32,64)
GROUPS,BURN,KEPT=4,768,160
SHIFTS=(0,43,101)
PAIRS=((0,1),(0,2),(1,2))
ROLES=tuple((r,b) for r in range(3) for b in range(3) if r!=b)
HEAD=("FK_mass_0","FK_mass_1","FK_mass_2","native_union_01","native_union_02","native_union_12")
TRIAL=("first_cut","exact_full_root_loss","odd_full_root_upper","both_full_roots_clean_first","both_full_roots_clean_distinct_first")
SINGLE=("mass","actual_odd_root_uses_seam","coincident_sources")
STAT=("single_mass","single_seam","single_diagonal","pair_mass","pair_first","pair_clean_first","pair_clean_distinct_first",
      "pair_native_union","triple_mass","triple_first","triple_exact","triple_odd_upper","triple_clean_first",
      "per_group_V_soft","chronological_V_soft_second_half_minus_first","per_chain_single_count")


def build(reference):
    source=HERE/"native-bypass-repeat-soft-seam.cpp"
    archived=(OUTPUT/reference["raw"][0]["first_hits"]).parent
    includes={p.name:p.read_bytes() for p in sorted(archived.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected the archived common FK and current libraries")
    headers=("native-bypass-repeat-calibration-clean.hpp","native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-repeat-soft-seam"
    if not binary.exists():
        for name,data in includes.items():
            (folder/name).write_bytes(data)
        pending=binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    subprocess.run([str(binary),"--self-test"],check=True)
    return binary,digest


def seed(L,group,purpose):
    return int.from_bytes(sha256(f"{FORMAT}:R{L//2}:L{L}:{group}:{purpose}".encode()).digest()[:8],"big")


def replay(binary,L,group):
    fresh={name:seed(L,group,name) for name in ("SW0","SW1","SW2","wide0","wide1","wide2","unmodified_union","root_loss")}
    stem=binary.parent/f"R{L//2}-L{L}-group{group:02d}-burn{BURN}-n{KEPT}"
    paths={name:stem.with_name(stem.name+f"-{name}.bin") for name in ("single_FK","cross_sources")}
    start=monotonic()
    if not all(p.exists() for p in paths.values()):
        pending=[p.with_suffix(".bin.pending") for p in paths.values()]
        args=(binary,L,L//2,BURN,KEPT,*fresh.values(),*pending)
        subprocess.run([str(x) for x in args],check=True)
        for src,destination in zip(pending,paths.values(),strict=True):
            src.replace(destination)
    singles=np.fromfile(paths["single_FK"],dtype="=f8").reshape(3,KEPT,len(SINGLE))
    raw=np.fromfile(paths["cross_sources"],dtype="=f8").reshape(len(SHIFTS),KEPT,len(HEAD)+len(ROLES)*len(TRIAL))
    m=raw[...,:3]
    unions=raw[...,3:6]
    trials=raw[...,len(HEAD):].reshape(len(SHIFTS),KEPT,len(ROLES),len(TRIAL))
    first,exact,upper,clean,clean_distinct=trials.transpose(3,0,1,2)
    positions=np.arange(KEPT)
    for j,shift in enumerate(SHIFTS):
        rows=singles[np.arange(3)[:,None],(positions[None,:]+shift*np.arange(3)[:,None])%KEPT].transpose(1,0,2)
        if not np.array_equal(m[j],rows[...,0]):
            raise ValueError("wide trial weights do not match archived single currents")
        for i,(r,b) in enumerate(ROLES):
            a=3-r-b
            clean_witness=first[j,:,i]*(1-rows[:,r,1])*(1-rows[:,b,1])
            distinct_witness=clean_witness*(1-rows[:,r,2])*(1-rows[:,b,2])
            if (not np.array_equal(clean[j,:,i],clean_witness) or not np.array_equal(clean_distinct[j,:,i],distinct_witness)
                    or (exact[j,:,i]>1-rows[:,a,2]).any()
                    or (first[j,:,i]>unions[j,:,PAIRS.index(tuple(sorted((r,b))))]).any()):
                raise ValueError("inconsistent seam masks, coincident poles or full native union in the paired read")
    if (not np.isfinite(raw).all() or not np.isfinite(singles).all() or np.any(singles[...,0]<=0)
            or np.any(exact>upper) or np.any(upper>first) or np.any(clean_distinct>clean) or np.any(clean>first)):
        raise ValueError("invalid weak-seam source weights or cut events")
    weights=m[...,np.array(ROLES)].prod(axis=-1)
    triple=m.prod(axis=-1)
    union_weights=m[...,np.array(PAIRS)].prod(axis=-1)
    sw,s_seam,s_diag=(singles[...,0].sum(),(singles[...,0]*singles[...,1]).sum(),(singles[...,0]*singles[...,2]).sum())
    uw=union_weights*unions
    counts=np.array((sw,s_seam,s_diag,weights.sum(),(weights*first).sum(),(weights*clean).sum(),
        (weights*clean_distinct).sum(),2*uw.sum(),triple.sum(),(triple*first.mean(axis=-1)).sum(),
        (triple*exact.mean(axis=-1)).sum(),(triple*upper.mean(axis=-1)).sum(),(triple*clean.mean(axis=-1)).sum(),
        singles[...,0].mean(),singles[:,KEPT//2:,0].mean()-singles[:,:KEPT//2,0].mean(),KEPT))
    support={}
    for name,w in (("pair_source",weights.mean(axis=-1)),("pair_first_cut",(weights*first).mean(axis=-1)),
                   ("three_source",triple),("three_source_first_cut",triple*first.mean(axis=-1)),
                   ("three_source_physical",triple*exact.mean(axis=-1))):
        z=w.ravel()
        support[name]=[int(np.count_nonzero(z)),float(z.sum()),float(z@z)]
    manifest={"group":group,"seeds":fresh,"seconds":monotonic()-start,
              **{name:str(p.relative_to(OUTPUT)) for name,p in paths.items()}}
    return counts,support,manifest


def summarize(results):
    totals=np.array([r[0] for r in results])
    ids=np.arange(len(results))

    def point(keep):
        sw,s_seam,s_diag,w,q,clean,cleand,union,w3,q3,exact,upper,clean3,*_=totals[keep].sum(axis=0)
        V=totals[keep,STAT.index("per_group_V_soft")].mean()
        K=2*union/w
        return {"q_two_source":q/w,"q_three_source":q3/w3,"q_three_minus_two":q3/w3-q/w,
                "u_exact_full_root_given_first":exact/q3,"u_odd_upper_given_first":upper/q3,
                "unconditional_exact_first_and_full_root":exact/w3,"V_soft":V,"K_soft_over_V_soft_squared":K,
                "K_soft_raw_fourth_units":K*V**2,"single_real_odd_root_uses_seam":s_seam/sw,
                "single_coincident_source_probability":s_diag/sw,"both_clean_given_first_two_source":clean/q,
                "both_clean_distinct_given_first_two_source":cleand/q,"both_clean_given_first_three_source":clean3/q3,
                "unconditional_both_clean_and_first_two_source":clean/w,
                "V_soft_second_half_minus_first_half":totals[keep,STAT.index("chronological_V_soft_second_half_minus_first")].mean()}

    center=point(ids>=0)
    deletions=np.array([list(point(ids!=i).values()) for i in ids])
    se=np.sqrt((len(ids)-1)*deletions.var(axis=0))
    support={}
    for name in results[0][1]:
        pos,w,square=np.array([r[1][name] for r in results]).sum(axis=0)
        support[name]={"positive_slots":int(pos),"nominal_weight_ESS_before_group_correction":float(w*w/square)}
    return {"estimates":{k:{"value":float(v),"group_se":float(s)} for (k,v),s in zip(center.items(),se,strict=True)},
            "group_totals":totals.tolist(),"nominal_slot_support":support,"raw":[r[-1] for r in results]}


def clean_estimates(totals,pair_slots=None):
    ids=np.arange(len(totals))

    def point(keep):
        w,clean=totals[keep,:2].sum(axis=0)
        V=totals[keep,2].mean()
        normalized=2*clean/w
        result={"two_z2":normalized,"two_z2_V_squared":normalized*V**2}
        if pair_slots is not None:
            result["direct_two_weighted_event_mean"]=2*clean/(keep.sum()*pair_slots)
        return result

    center=point(ids>=0)
    replicates=np.array([list(point(ids!=i).values()) for i in ids])
    errors=np.sqrt((len(ids)-1)*replicates.var(axis=0))
    return {k:{"value":float(v),"group_se":float(e)} for (k,v),e in zip(center.items(),errors,strict=True)}


def clean_comparison(report):
    native=json.loads(NATIVE_REFERENCE.read_text())
    if report["bulk_beta"]!=native["beta"] or tuple(map(tuple,report["raw_layout"]["roles"]))!=ROLES:
        raise ValueError("clean first cut requires the same bulk coupling and ordered source roles")
    reference={row["L"]:row for row in native["cases"]}
    s_columns=report["raw_layout"]["group_totals"]
    pair_columns=[s_columns.index(name) for name in
                  ("pair_mass","pair_clean_distinct_first","per_group_V_soft")]
    s_kept=report["retained_per_chain"]
    n_kept=native["retained_per_SW_chain"]
    s_slots=len(report["shifts"])*s_kept
    n_slots=len(native["cyclic_shifts"])*n_kept
    n_head=len(native["raw_layout"]["source_head"])
    n_trial=native["raw_layout"]["source_per_role"]
    s_head=len(report["raw_layout"]["cross_head"])
    s_trial=report["raw_layout"]["per_ordered_role"]
    event=n_trial.index("two_root_fixed")
    distinct=s_trial.index("both_full_roots_clean_distinct_first")
    comparisons=[]
    for s in report["cases"]:
        n=reference[s["L"]]
        if n["R"]!=s["R"] or len(n["raw"])!=len(s["raw"]):
            raise ValueError("clean first cut must compare the same geometry with independent groups")
        s_seeds={seed for row in s["raw"] for seed in row["seeds"].values()}
        n_seeds={seed for row in n["raw"] for seed in (*row["native_SW_seeds"],*row["fresh_seeds"].values())}
        if s_seeds & n_seeds:
            raise ValueError("soft and native seed streams overlap")
        soft_pair=np.asarray(s["group_totals"])[:,pair_columns]
        original_pair,soft_triple,original_triple=[],[],[]
        for i,(sr,nr) in enumerate(zip(s["raw"],n["raw"],strict=True)):
            s_data=np.fromfile(OUTPUT/sr["cross_sources"],dtype="=f8").reshape(s_slots,-1)
            s_hits=s_data[:,s_head:].reshape(s_slots,len(ROLES),len(s_trial))[...,distinct]
            s_weights=s_data[:,:3]
            s_pair=s_weights[:,np.array(ROLES)].prod(axis=-1)
            if not np.allclose(soft_pair[i,:2],[s_pair.sum(),(s_pair*s_hits).sum()],rtol=2e-13):
                raise ValueError("frozen soft binary slots differ from the saved two-source totals")
            s_triple=s_weights.prod(axis=-1)
            soft_triple.append([s_triple.sum(),s_triple@s_hits.mean(axis=1),soft_pair[i,2]])

            fk=np.fromfile(OUTPUT/nr["native_FK"],dtype="=f8").reshape(3,n_kept,-1)
            n_data=np.fromfile(OUTPUT/nr["source"],dtype="=f8").reshape(n_slots,-1)
            n_hits=n_data[:,n_head:].reshape(n_slots,len(ROLES),len(n_trial))[...,event]
            k=np.arange(3)[:,None]
            t=np.arange(n_kept)[None,:]
            n_m=np.concatenate([fk[k,(t+shift*k)%n_kept,0].T for shift in native["cyclic_shifts"]])
            n_triple=n_data[:,0]
            if not np.allclose(n_m.prod(axis=-1),n_triple,atol=1e-13,rtol=2e-13):
                raise ValueError("archived source slots do not identify the original three factors")
            n_pair=n_m[:,np.array(ROLES)].prod(axis=-1)
            variance=fk[...,0].mean()
            original_pair.append([n_pair.sum(),(n_pair*n_hits).sum(),variance])
            original_triple.append([n_triple.sum(),n_triple@n_hits.mean(axis=1),variance])

        def compare(soft,original):
            return {"soft":soft,"original":original,"soft_minus_original":{
                key:{"value":item["value"]-original[key]["value"],
                     "independent_group_se":float(np.hypot(item["group_se"],original[key]["group_se"]))}
                for key,item in soft.items()}}

        pair=compare(clean_estimates(soft_pair,s_slots*len(ROLES)),
                     clean_estimates(np.asarray(original_pair),n_slots*len(ROLES)))
        triple=compare(clean_estimates(np.asarray(soft_triple)),clean_estimates(np.asarray(original_triple)))
        old=n["seams"]["two_root_fixed"]
        check=triple["original"]["two_z2"]
        if not np.allclose([check["value"],check["group_se"]],[2*old["value"],2*old["group_se"]],rtol=1e-12):
            raise ValueError("original three-weight read did not reproduce the archived two_root_fixed")
        comparisons.append({"R":s["R"],"L":s["L"],"two_source":pair,"three_source_archive_weight":triple})
    return {"native_reference":str(NATIVE_REFERENCE.relative_to(OUTPUT)),
            "event":"The first blue's entire marked odd component has no original odd path joining its endpoints after removing the entire red marked odd component. Both full components avoid all three fixed wrap seams. Both marked pairs have distinct endpoints. The denominator counts all source mass including the excluded diagonal events.",
            "normalization":"The main comparison weights each ordered red/blue role by the product of just those two wide source masses. Its event is the archived equiscale two_root_fixed. The legacy comparison uses the archived product with the independent unused third source mass in both ensembles. Re-estimate z2 and the unconditioned single-frame variance together on each within-ensemble group deletion. Soft and original SW and current seeds are independent, and difference errors are combined in quadrature. The direct raw diagnostic averages the unnormalized two-source hit weight per ordered role and compares it to the ratio-times-V-squared estimator.",
            "cases":comparisons}


def write_report(report):
    report["matched_clean_first_comparison"]=clean_comparison(report)
    pending=DESTINATION.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(DESTINATION)


def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--compare-existing",action="store_true",help="read only cached group results and update the clean first-cut comparison")
    if args.parse_args().compare_existing:
        write_report(json.loads(DESTINATION.read_text()))
        return
    reference=json.loads((OUTPUT/"native-bypass-repeat-calibration-L64-result.json").read_text())
    binary,digest=build(reference)
    grouped={L:[None]*GROUPS for L in SIZES}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,L,i):(L,i) for L in SIZES for i in range(GROUPS)}
        for job in as_completed(jobs):
            L,i=jobs[job]
            grouped[L][i]=job.result()
            print(f"R{L//2} L{L} soft-seam group {i:02d} verified",flush=True)
            if all(row is not None for row in grouped[L]):
                values=summarize(grouped[L])["estimates"]
                print(f"R{L//2} L{L} q={values['q_two_source']['value']:.6f} "
                      f"u_full={values['u_exact_full_root_given_first']['value']:.6f}",flush=True)
    timing=binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    report={"format":FORMAT,"source_digest":digest,"bulk_beta":reference["beta"],"boundary":"soft periodic seams",
            **json.loads(timing.read_text()),"independent_groups":GROUPS,"chains_per_group":3,"burn_per_chain":BURN,
            "retained_per_chain":KEPT,"unconditioned_FK_frames_per_size":3*GROUPS*KEPT,"shifts":SHIFTS,
            "law":"The three physical wrap seams use coupling L^(-3/4), not a multiplier of the bulk beta. Independent zero-field SW chains open equal-spin bonds with 1-exp(-2J_e). A fresh independent RNG draws both source endpoints from the FK wide-window square mass and then uniform parity with those sources. Variance is the unconditioned FK square mass using all retained frames.",
            "two_and_three_source":"Each alignment uses the three possible unordered independent source pairs for native switching in K and their six possible orderings for q and the first-hit clean-mask statistics. Repeating the physical full-root loss requires a separate second blue and hence divides the triple-product exact hit mass by the triple-product first-hit mass. Errors delete one independent original three-chain group, preserving all time alignments and shared role dependencies.",
            "physical":"Full-root variance loss given first cut reads the exact two-current union after deleting the entire red marked odd root, with an independent second blue. Use all odd edges of both currents (including unmarked loops) and sprinkle even positive occupation independently at tanh(J_e)^2. First blue coincident endpoints use the marked-site cut convention; samepoint second blue has zero physical loss. K is twice the paired, full native union connection probability, including diagonals. The seam mask of a marked odd root reads every actual odd edge even on a coincident-source odd loop. No partial root S outside a contact neighborhood is part of this probe.",
            "raw_layout":{"singles":SINGLE,"cross_head":HEAD,"per_ordered_role":TRIAL,"roles":ROLES,"group_totals":STAT},
            "cases":[{"R":L//2,"L":L,"seam_J":L**(-.75),"seam_FK_probability":float(-np.expm1(-2*L**(-.75))),
                      "seam_even_positive_probability":float(np.tanh(L**(-.75))**2),**summarize(grouped[L])} for L in SIZES]}
    write_report(report)


if __name__=="__main__":
    main()

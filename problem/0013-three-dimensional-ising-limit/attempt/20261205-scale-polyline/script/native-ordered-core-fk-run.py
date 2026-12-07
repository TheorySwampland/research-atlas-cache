# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Certify blue magnetic cuts using held-out original FK sweeps and the frozen red query masks."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-ordered-core-fk"
ARCHIVE=OUTPUT/"native-bypass-four-tip-result.json"
RED=OUTPUT/"native-ordered-core-result.json"
FORMAT="native-ordered-core-fk/1"
SIZES=(16,32)
HEAD=("G01","G02","G03","G12","G13","G23","open_tree_edges","open_non_tree_edges")
FIELDS=("blue_original_G","half_core4","hard_core4","hard_core8","hard_full_Q")


def build(native):
    source=HERE/"native-ordered-core-fk.cpp"
    archived=(OUTPUT/native["cases"][0]["raw"][0]["chains"][0]["data"]).parent
    includes={x.name:x.read_bytes() for x in sorted(archived.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("missing the archived original blue FK replay libraries")
    dependencies=("native-bypass-repeat-soft-seam.cpp","native-bypass-repeat-calibration-clean.hpp",
                  "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in dependencies)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-ordered-core-fk"
    if not binary.exists():
        for name,data in includes.items():
            (folder/name).write_bytes(data)
        pending=binary.with_suffix(".pending")
        args=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",folder,"-I",HERE,source,"-o",pending)
        subprocess.run([str(x) for x in args],check=True)
        pending.replace(binary)
    return binary,digest


def load_red(case,red):
    out=[]
    for row in case["raw"]:
        codes=np.fromfile(OUTPUT/row["query_bitfields"],dtype="=u4")
        measures=np.fromfile(OUTPUT/row["moments"],dtype="=f8").reshape(-1,len(red["physical_columns"]))
        planned=[]
        at=0
        for m in measures:
            n=int(codes[at])
            q=codes[at+1:at+n+1]
            at+=n+1
            if (n!=m[6] or (q&1).sum()!=m[7] or np.count_nonzero(q&2)!=m[8]
                    or np.count_nonzero(q&4)!=m[10] or np.any(((q&2)>0)&((q&4)==0))):
                raise ValueError("the frozen original Q or one of its nested physical masks changed")
            planned.append((int(m[2]),q))
        if at!=len(codes) or len(planned)!=3*red["reports_per_original_group_per_pairing"]:
            raise ValueError("unmatched frozen physical red query stream")
        out.append(planned)
    return out


def replay(binary,native,red,L,group,plans):
    i=group["group"]
    kept=native["retained_per_chain"]
    old=np.concatenate([np.fromfile(OUTPUT/ch["data"],dtype="=f8").reshape(kept,len(native["raw_columns"]))[:,:7]
                        for ch in group["chains"]])
    selected=[(j,plan) for j,plan in enumerate(plans) if j!=i]
    reports=[(j,k,partner,codes) for j,plan in selected for k,(partner,codes) in enumerate(plan)]
    raw=np.concatenate([np.array([len(reports)],dtype="=u4"),*(np.concatenate((np.array([partner,len(codes)],dtype="=u4"),codes))
                                                               for _,_,partner,codes in reports)])
    stem=binary.parent/f"R{L//2}-L{L}-blue-group{i:02d}-n{kept}"
    plan=stem.with_suffix(".plan")
    output=stem.with_suffix(".bin")
    if plan.exists() and plan.read_bytes()!=raw.tobytes():
        raise ValueError("the stored blue replay plan differs from the frozen red reports")
    if not plan.exists(): plan.write_bytes(raw.tobytes())
    seed=int.from_bytes(sha256(f"{FORMAT}:L{L}:heldout-blue{i}:half-strength".encode()).digest()[:8],"big")
    if not output.exists():
        pending=output.with_suffix(".bin.pending")
        args=(binary,L,L//2,native["burn_per_chain"],kept,*(row["SW"] for row in group["chains"]),seed,plan,pending)
        subprocess.run([str(x) for x in args],check=True)
        pending.replace(output)
    values=np.fromfile(output,dtype="=f8").reshape(len(old),len(HEAD)+len(reports)*len(FIELDS))
    read=values[:,len(HEAD):].reshape(len(old),len(reports),len(FIELDS))
    replay_error=float(np.max(np.abs(values[:,:6]-old[:,1:])))
    if (not np.allclose(values[:,:6],old[:,1:],atol=2e-15,rtol=2e-14)
            or not np.array_equal(values[:,:6]>0,old[:,1:]>0)):
        raise ValueError("blue SW replay did not reproduce each of the six original FK magnetic masses")
    if (not np.isfinite(read).all() or np.any(read<0) or np.any(np.diff(read[...,1:],axis=-1)<0)
            or np.any(read[...,4]>read[...,0]+3e-13)):
        raise ValueError("the physical FK cut certificates lost their per-report nesting or positivity")
    splits={}
    for j,_ in selected:
        index=[c for c,(r,_,_,_) in enumerate(reports) if r==j]
        pair=np.array([reports[x][2] for x in index])
        view=read[:,index]
        if not np.allclose(view[...,0],old[:,7-pair],atol=2e-15,rtol=2e-14):
            raise ValueError("blue certificate changed the unmodified complementary-window pair mass")
        splits[j]=view
    meta={"blue_group":i,"only_red_groups":[j for j,_ in selected],"blue_SW_seeds":[x["SW"] for x in group["chains"]],
          "half_strength_seed":seed,"blue_source_archive":[x["data"] for x in group["chains"]],
          "frozen_red_query_archives":[red["raw"][j]["query_bitfields"] for j,_ in selected],
          "ordered_red_slots":[[j,k,partner] for j,k,partner,_ in reports],
          "plan":str(plan.relative_to(OUTPUT)),"complete_blue_cut_scores":str(output.relative_to(OUTPUT)),
          "mean_tree_edges":float(values[:,6].mean()),"mean_non_tree_edges":float(values[:,7].mean()),
          "max_absolute_archived_FK_mass_roundoff":replay_error,
          "blue_replay_file_creation_span_seconds":output.stat().st_mtime-plan.stat().st_mtime}
    return old,splits,meta


def summarize(results,plans):
    n=len(results)
    ids=np.arange(n)
    native=np.array([r[0].mean(axis=0) for r in results])
    matrix=np.zeros((n,n,len(FIELDS)))
    weights=[]
    for r,one in enumerate(plans):
        partners=np.array([partner for partner,_ in one])
        counts=np.bincount(partners,minlength=4)
        weights.append(native[r,partners]/counts[partners])
    for b,(_,cross,_) in enumerate(results):
        for r,observed in cross.items():
            matrix[r,b]=weights[r]@observed.mean(axis=0)
            want=native[r,1:4]@native[b,[6,5,4]]
            if not np.isclose(matrix[r,b,0],want,rtol=4e-13,atol=1e-16):
                raise ValueError("independent red and blue original weights do not give the Wick normalization")

    def point(keep):
        h=keep.sum()
        row=matrix[np.ix_(keep,keep)].sum(axis=(0,1))/(h*(h-1))
        W=row[0]
        F=native[keep,0].mean()
        a={name:float(x/W) for name,x in zip(FIELDS[1:],row[1:],strict=True)}
        return {"W":W,"original_F":F,"K_over_W_independent_Wick":(W-F)/W,
                "unmodified_blue_over_W":row[0]/W,
                **{f"lower_{k}":x for k,x in a.items()},
                "lower_hard_Q_minus_core4":a["hard_full_Q"]-a["hard_core4"],
                "lower_hard_Q_minus_core8":a["hard_full_Q"]-a["hard_core8"],
                "lower_hard_core8_minus_core4":a["hard_core8"]-a["hard_core4"],
                "lower_hard_core4_minus_half_core4":a["hard_core4"]-a["half_core4"],
                "half_core4_given_hard_core4":a["half_core4"]/a["hard_core4"],
                "hard_core4_given_hard_full_Q":a["hard_core4"]/a["hard_full_Q"]}

    current=point(ids>=0)
    replica=np.array([list(point(ids!=i).values()) for i in ids])
    se=np.sqrt((n-1)*replica.var(axis=0))
    estimates={k:{"value":float(x),"group_se":float(e)} for (k,x),e in zip(current.items(),se,strict=True)}
    support={}
    for j,name in enumerate(FIELDS):
        pair_weights=[]
        blue_masses=[np.zeros(len(row[0])) for row in results]
        red_masses=[np.zeros(len(plan)) for plan in plans]
        for b,(_,cross,_) in enumerate(results):
            for r,observed in cross.items():
                q=observed[...,j]*weights[r][None,:]/len(observed)
                pair_weights.append(q.ravel())
                blue_masses[b]+=q.sum(axis=1)
                red_masses[r]+=q.sum(axis=0)
        descriptions={}
        for label,parts in (("reused_blue_red_pairs",pair_weights),("blue_original_frames",blue_masses),("red_fixed_reports",red_masses)):
            x=np.concatenate(parts)
            total=x.sum()
            descriptions[label]={"positive":int(np.count_nonzero(x)),"total":len(x),
                                 "nominal_marginal_weight_ESS":float(total**2/(x@x)) if total>0 else None,
                                 "largest_contribution_share":float(x.max()/total) if total>0 else None}
        for label,parts in (("blue_group_shares",blue_masses),("red_group_shares",red_masses)):
            sums=np.array([x.sum() for x in parts])
            descriptions[label]=(sums/sums.sum()).tolist() if sums.sum()>0 else None
        support[name]=descriptions
    return {"estimates":estimates,"independent_blue_repeat":independent_repeat(results,plans,native),
            "magnetic_support":support,"cross_group_unnormalized_contributions":matrix.tolist(),
            "raw":[r[-1] for r in results]}


def independent_repeat(results,plans,native):
    n=len(results)
    ids=np.arange(n)
    partners=[np.array([partner for partner,_ in plan]) for plan in plans]
    number=[np.bincount(x,minlength=4) for x in partners]
    blue={}
    for b,(_,cross,_) in enumerate(results):
        for r,read in cross.items():
            old_blue=native[b,7-partners[r]]
            if np.any(old_blue<=0):
                raise ValueError("the held-out blue group has no archived complementary-window mass")
            blue[r,b]=read[...,1:3].mean(axis=0)/old_blue[:,None]

    def point(keep):
        live=ids[keep]
        g=len(live)
        p=native[live,1:4]
        comp=native[live][:,[6,5,4]]
        channel_W=(p.sum(axis=0)*comp.sum(axis=0)-(p*comp).sum(axis=0))/(g*(g-1))
        total_red_channel=p.sum(axis=0)
        out=np.zeros(4)
        for r in live:
            partner=partners[r]
            w=channel_W[partner-1]/total_red_channel[partner-1]*native[r,partner]/number[r][partner]
            held=[b for b in live if b!=r]
            trial=np.array([blue[r,b] for b in held])
            first=trial[...,1]
            half=trial[...,0]
            distinct=len(held)*(len(held)-1)
            joint_half=(first.sum(axis=0)*half.sum(axis=0)-(first*half).sum(axis=0))/distinct
            joint_hard=(first.sum(axis=0)**2-(first**2).sum(axis=0))/distinct
            out+=np.array([w@first.mean(axis=0),w@half.mean(axis=0),w@joint_half,w@joint_hard])
        q,half,joint_half,joint_hard=out/channel_W.sum()
        return {"hard4_first":q,"half4_single":half,"hard4_first_and_independent_half4":joint_half,
                "hard4_first_and_independent_hard4":joint_hard,
                "independent_half4_given_hard4":joint_half/q,"independent_hard4_given_hard4":joint_hard/q}

    center=point(ids>=0)
    replicas=np.array([list(point(ids!=i).values()) for i in ids])
    se=np.sqrt((n-1)*replicas.var(axis=0))
    return {"estimates":{k:{"value":float(v),"group_se":float(e)} for (k,v),e in zip(center.items(),se,strict=True)},
            "blue_groups_per_red":{"all_groups":n-1,"delete_one_group":n-2}}


def main():
    native=json.loads(ARCHIVE.read_text())
    red=json.loads(RED.read_text())
    binary,digest=build(native)
    r_cases={case["L"]:case for case in red["cases"]}
    b_cases={case["L"]:case for case in native["cases"]}
    plans={L:load_red(r_cases[L],red) for L in SIZES}
    outputs={L:[None]*native["original_groups"] for L in SIZES}
    for L in SIZES:
        groups=b_cases[L]["raw"]
        seed_sets=[{row["SW"] for row in g["chains"]} for g in groups]
        if len(set.union(*seed_sets))!=sum(map(len,seed_sets)):
            raise ValueError("original blue and red SW group streams overlap")
        for i,row in enumerate(r_cases[L]["raw"]):
            if row["source_rows"]!=[c["data"] for c in groups[i]["chains"]]:
                raise ValueError("frozen red report group identities differ from their original seed audit")
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,native,r_cases[L],L,g,plans[L]):(L,g["group"])
              for L in SIZES for g in b_cases[L]["raw"]}
        for task in as_completed(jobs):
            L,i=jobs[task]
            outputs[L][i]=task.result()
            print(f"R{L//2} L{L} held-out blue group {i:02d}: complete FK and frozen masks verified",flush=True)
            if all(row is not None for row in outputs[L]):
                e=summarize(outputs[L],plans[L])["estimates"]
                print(f"R{L//2} L{L} "+" ".join(f"{x}={e[f'lower_{x}']['value']:.6f}" for x in FIELDS[1:]),flush=True)
    indices=[row[-1] for rows in outputs.values() for row in rows]
    replay_span=(max((OUTPUT/row["complete_blue_cut_scores"]).stat().st_mtime for row in indices)
                 -min((OUTPUT/row["plan"]).stat().st_mtime for row in indices))
    cases=[{"R":L//2,"L":L,**summarize(rows,plans[L])} for L,rows in outputs.items()]
    a,b=(case["estimates"]["lower_half_core4"] for case in cases)
    seeds=[{seed for row in case["raw"] for seed in (*row["blue_SW_seeds"],row["half_strength_seed"])} for case in cases]
    if seeds[0]&seeds[1]:
        raise ValueError("cross-width comparison requires independent archived SW streams and fresh thinning coins")
    cross_R={"R16_minus_R8_half_core4":float(b["value"]-a["value"]),
             "independent_group_se":float(np.hypot(a["group_se"],b["group_se"])),
             "independence":"All archived SW streams and half-strength coin seeds are distinct across the two sizes. Both use the same fixed window geometry rule and red query policy."}
    report={"format":FORMAT,"source_digest":digest,"workers":2,"blue_replay_file_creation_span_seconds":replay_span,
            "current_replay_or_cached_audit_seconds":monotonic()-start,
            "original_blue_reference":str(ARCHIVE.relative_to(OUTPUT)),"frozen_red_reference":str(RED.relative_to(OUTPUT)),
            "boundary":native["boundary"],"bulk_beta":native["bulk_beta"],"source_groups":native["original_groups"],
            "original_blue_chains_per_group":native["chains_per_group"],"original_blue_burn_per_chain":native["burn_per_chain"],
            "original_blue_kept_per_chain":native["retained_per_chain"],"red_reports_per_group_per_pairing":red["reports_per_original_group_per_pairing"],
            "blue_corroboration":"Every original soft-seam blue SW trajectory is replayed with its archived seed and no new sweeps. Both the FK forest and all other open edges are included in the original blue graph. For a frozen red query and complementary windows, measure loss of FK-connected endpoint weight from the original to each nested graph after specified physical open edges are removed. Monotone random-cluster conditioning on omitted edges being closed implies that this expected loss is a lower bound for the physical magnetic loss. Per-frame scores are nonnegative and nested, without independent modified-Hamiltonian thermalization.",
            "half_strength":"After computing the nested hard masks, independently retain each original FK-open core4 edge at probability (1+t)/(2+t), with t=tanh(J_e) at the original bulk or seam coupling of that edge. Leave other original open edges untouched. This is the cut lower bound for the half-strength odd-weight core4 model. Its coins are fresh and independent of the archived SW laws, red queries and other physical edge coins.",
            "independence":"Only cross two distinct independent original groups as red and blue. Reuse every held-out blue graph against all archived reports in the other three groups. Red reports are stratified by partner and drawn from the original red pair masses in their group. To estimate errors delete the same original group from the red and blue sides and recompute the two-colour products, normalization and differences. Nominal support and weight concentrations describe reuse and are not independent sample sizes.",
            "nested_rates":"The half-core4 over hard-core4 and hard-core4 over hard-full-Q ratios are magnetic-weighted conditional rates of nested FK cut certificates. Recalculate both numerator and denominator on each shared red-and-blue group deletion.",
            "independent_blue_repeat":"Use the same frozen red report and pairing in both trials. The two blue groups are different from each other and from the red group. Divide each group's average cut weight by its own unmodified complementary-window FK mass before multiplying the two trials. Thus the finite-sample blue ratios can be biased. Introduce the original pairing W_i only once and use the red source weight only in that pairing's conditional red-group mixture. Each leave-one re-estimates W_i and removes that group from both blue roles and from red, leaving two admissible blue groups per red group.",
            "raw_columns":{"preamble":HEAD,"per_red_report_in_plan_order":FIELDS,"cross_group_axes":["red","blue","field"]},
            "cross_R_half_core4":cross_R,"cases":cases}
    destination=OUTPUT/"native-ordered-core-fk-result.json"
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()

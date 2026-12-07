# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare fixed and adaptive shared-edge queries under the original four-window law."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-bypass-four-tip"
FORMAT="native-bypass-four-tip/1"
PAIRS=("01","02","03","12","13","23")
WICK=((0,5),(1,4),(2,3))
POLICIES=("fixed","closest")
BASE=("F",*(f"FK_G{p}" for p in PAIRS),"endpoint0","endpoint1","endpoint2","endpoint3",
      "original_all_four_odd","original_all_four_plus","original_odd_edge_count")
TERMINAL=("queries","odd_moves","meeting_site","meeting_label_a","meeting_label_b","terminal_odd","terminal_plus")
APPROACH=("queries","closest_pair_odd_connected","all_four_odd","all_four_plus","pair_in_same_dyadic_block")
SLOTS=("R_over_2","R_over_4","one")
ALL_FIELDS=(*BASE,*(f"{policy}_{field}" for policy in POLICIES for field in
                  (*TERMINAL,*(f"{radius}_{item}" for radius in SLOTS for item in APPROACH))))


def build(soft,archived):
    source=HERE/"native-bypass-four-tip.cpp"
    soft_source=HERE/"native-bypass-repeat-soft-seam.cpp"
    previous=(OUTPUT/archived["raw"][0]["first_hits"]).parent
    includes={p.name:p.read_bytes() for p in sorted(previous.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected five frozen native FK/current libraries")
    headers=("native-bypass-repeat-calibration-clean.hpp","native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+soft_source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-four-tip"
    if not binary.exists():
        for name,data in includes.items():
            (folder/name).write_bytes(data)
        pending=binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def seed(L,group,ch,purpose):
    return int.from_bytes(sha256(f"{FORMAT}:R{L//2}:L{L}:{group}:{ch}:{purpose}".encode()).digest()[:8],"big")


def run_group(binary,soft,L,reference):
    group=reference["group"]
    burn,kept=soft["burn_per_chain"],soft["retained_per_chain"]
    data,raw=[],[]
    start=monotonic()
    for i in range(3):
        sw=reference["seeds"][f"SW{i}"]
        fresh={role:seed(L,group,i,role) for role in ("four_endpoints","four_parity","independent_shared_sprinkle")}
        path=binary.parent/f"R{L//2}-L{L}-group{group:02d}-chain{i}-burn{burn}-n{kept}.bin"
        if not path.exists():
            pending=path.with_suffix(".bin.pending")
            args=(binary,L,L//2,burn,kept,sw,*fresh.values(),pending)
            subprocess.run([str(x) for x in args],check=True)
            pending.replace(path)
        rows=np.fromfile(path,dtype="=f8").reshape(kept,len(ALL_FIELDS))
        data.append(rows)
        raw.append({"chain":i,"SW":sw,"fresh_seeds":fresh,"data":str(path.relative_to(OUTPUT))})
    columns={key:value for key,value in zip(ALL_FIELDS,np.concatenate(data).T,strict=True)}
    reached=columns["F"]>0
    if not np.all(np.isfinite(np.asarray(data))) or not np.all(np.asarray(data)>=0):
        raise ValueError("invalid frame or route statistic")
    marks=np.array([columns[f"endpoint{i}"] for i in range(4)]).T[reached]
    if np.any(np.diff(np.sort(marks,axis=1),axis=1)==0) or np.any(marks>=L**3):
        raise ValueError("the four original windows produced invalid or coincident sites")
    if np.any(columns["original_all_four_odd"]>columns["original_all_four_plus"]):
        raise ValueError("sprinkle lost original odd supply")
    for policy in POLICIES:
        for arm in ("odd","plus"):
            path=[columns[f"original_all_four_{arm}"],*[columns[f"{policy}_{slot}_all_four_{arm}"] for slot in SLOTS],
                  columns[f"{policy}_terminal_{arm}"]]
            if np.any(np.diff(path,axis=0)>0):
                raise ValueError("a four-tip contact grew after retiring a shared edge")
        for slot in SLOTS:
            if np.any(columns[f"{policy}_{slot}_all_four_odd"]>columns[f"{policy}_{slot}_closest_pair_odd_connected"]):
                raise ValueError("a closest pair escaped an all-four odd component")
        clocks=[columns[f"{policy}_{slot}_queries"] for slot in SLOTS]+[columns[f"{policy}_queries"]]
        if np.any(np.diff(clocks,axis=0)<0) or np.any(columns[f"{policy}_terminal_odd"]>columns[f"{policy}_terminal_plus"]):
            raise ValueError("inconsistent approach chronology or terminal proof witness")
        if np.any(columns[f"{policy}_meeting_label_a"][reached]>=columns[f"{policy}_meeting_label_b"][reached]):
            raise ValueError("a positive-mass report lacks a valid first collision")
    terminals={key:columns[f"{key}_terminal_plus"] for key in POLICIES}
    if np.any(columns["fixed_meeting_label_a"][reached]!=0):
        raise ValueError("the fixed policy moved a label other than zero")
    q=columns["F"]
    masses={"four_source":q,"original_odd_supply":q*columns["original_all_four_odd"],
            "fixed_terminal_sprinkle":q*terminals["fixed"],"closest_terminal_sprinkle":q*terminals["closest"]}
    nominal={name:[int(np.count_nonzero(w)),float(w.sum()),float(w@w)] for name,w in masses.items()}
    manifest={"group":group,"weak_seam_generator_reference":reference["single_FK"],
              "wall_seconds":monotonic()-start,"chains":raw}
    return columns,nominal,manifest


def summarize(groups):
    ids=np.arange(len(groups))

    def ratio(a,b):
        return a/b if b>0 else np.nan

    def point(keep):
        parts=[groups[i][0] for i in ids[keep]]
        cols={name:np.concatenate([q[name] for q in parts]) for name in ALL_FIELDS}
        w=cols["F"]
        W=w.sum()
        F=w.mean()
        G=np.array([[r[f"FK_G{p}"].mean() for p in PAIRS] for r in parts])
        independent_Wick=sum(((G[:,i].sum()*G[:,j].sum())-G[:,i]@G[:,j])/(len(G)*(len(G)-1)) for i,j in WICK)
        Wick=sum(G[:,i].mean()*G[:,j].mean() for i,j in WICK)
        supply=cols["original_all_four_odd"]
        supplied=w@supply
        mean=lambda k:ratio(w@cols[k],W)
        values={"F":F,"independent_group_Wick":independent_Wick,"K_over_F":ratio(Wick-F,F),
                "independent_group_K_over_F":ratio(independent_Wick-F,F),
                "original_all_four_odd":mean("original_all_four_odd"),"original_all_four_plus":mean("original_all_four_plus")}
        for p in POLICIES:
            odd=cols[f"{p}_terminal_odd"]
            plus=cols[f"{p}_terminal_plus"]
            values.update({f"{p}_terminal_odd":mean(f"{p}_terminal_odd"),f"{p}_terminal_plus":mean(f"{p}_terminal_plus"),
                f"{p}_two_terminal_plus":2*mean(f"{p}_terminal_plus"),f"{p}_odd_given_original_odd":ratio(w@(supply*odd),supplied),
                f"{p}_plus_given_original_odd":ratio(w@(supply*plus),supplied),
                f"{p}_plus_given_original_odd_absent":ratio(w@((1-supply)*plus),W-supplied),
                f"{p}_increment_from_sprinkle":ratio(w@(plus-odd),W),f"{p}_queries":mean(f"{p}_queries"),
                f"{p}_odd_moves":mean(f"{p}_odd_moves"),
                f"{p}_wick_minus_certificate":ratio(independent_Wick-F,F)-2*mean(f"{p}_terminal_plus")})
            for slot in SLOTS:
                prefix=f"{p}_{slot}"
                for label in APPROACH:
                    values[f"{prefix}_{label}"]=mean(f"{prefix}_{label}")
                all_at=cols[f"{prefix}_all_four_odd"]
                plus_at=cols[f"{prefix}_all_four_plus"]
                values[f"{prefix}_odd_contact_at_terminal_given_this_all_odd"]=ratio(w@odd,w@all_at)
                values[f"{prefix}_plus_contact_at_terminal_given_this_all_plus"]=ratio(w@plus,w@plus_at)
        for k in ("terminal_odd","terminal_plus","two_terminal_plus","queries","odd_moves"):
            values[f"closest_minus_fixed_{k}"]=values[f"closest_{k}"]-values[f"fixed_{k}"]
        for slot in SLOTS:
            for k in ("closest_pair_odd_connected","all_four_odd","all_four_plus"):
                field=f"{slot}_{k}"
                values[f"closest_minus_fixed_{field}"]=values[f"closest_{field}"]-values[f"fixed_{field}"]
        return values

    center=point(ids>=0)
    sample=np.array([list(point(ids!=i).values()) for i in ids])
    errors=np.sqrt((len(ids)-1)*sample.var(axis=0))
    estimates={k:{"value":float(v) if np.isfinite(v) else None,"group_se":float(e) if np.isfinite(e) else None}
               for (k,v),e in zip(center.items(),errors,strict=True)}
    support={}
    for name in groups[0][1]:
        n,s,square=np.array([g[1][name] for g in groups]).sum(axis=0)
        support[name]={"positive_frames":int(n),"magnetic_weight":float(s),"nominal_FK_weight_ESS":float(s*s/square) if square else None}
    return {"estimates":estimates,"support":support,"raw":[g[2] for g in groups]}


def main():
    soft_file=OUTPUT/"native-bypass-repeat-soft-seam-result.json"
    soft=json.loads(soft_file.read_text())
    old=json.loads((OUTPUT/"native-bypass-repeat-calibration-L64-result.json").read_text())
    binary,digest=build(soft,old)
    outputs={L:[None]*soft["independent_groups"] for L in (16,32,64)}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(run_group,binary,soft,c["L"],r):(c["L"],r["group"]) for c in soft["cases"] for r in c["raw"]}
        for job in as_completed(jobs):
            L,i=jobs[job]
            outputs[L][i]=job.result()
            print(f"R{L//2} L{L} four-source group {i:02d} verified",flush=True)
            if all(row is not None for row in outputs[L]):
                p=summarize(outputs[L])["estimates"]
                print(f"R{L//2} L{L} F={p['F']['value']:.6g} original odd={p['original_all_four_odd']['value']:.5g} "
                      f"terminal plus fixed={p['fixed_terminal_plus']['value']:.5g} adaptive={p['closest_terminal_plus']['value']:.5g}",flush=True)
    timing=binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    report={"format":FORMAT,"source_digest":digest,"SW_reference":str(soft_file.relative_to(OUTPUT)),
            **json.loads(timing.read_text()),"bulk_beta":soft["bulk_beta"],"boundary":"periodic, three seams J_L=L^(-3/4)",
            "original_groups":soft["independent_groups"],"chains_per_group":3,"burn_per_chain":soft["burn_per_chain"],
            "retained_per_chain":soft["retained_per_chain"],
            "source":"Exactly one marked site is drawn in each of the four original distinct tetrahedral windows. On a zero-field SW FK frame, compatible assignments use one cluster for all four or two distinct clusters for one of the three pairings. Select among these by their exact four-window cluster mass. The resulting frame weight is the FK conditional F. Draw non-tree parity bits independently and solve the resulting four odd degree constraints on the same FK spanning forest; retain all odd loops. No other sourced current is drawn.",
            "policies":"Before each query, fixed always moves label zero in physical order +x,-x,+y,-y,+z,-z. Closest uses the lexicographically first label pair at minimum periodic l-infinity distance, chooses its member with fewer odd moves (lower label on ties), and tests unqueried incident bonds by the periodic distance after a potential move, ties in the same physical order. Each policy uses its single shared retired-edge mask across all labels. Readouts may inspect residual parity for measurement and never affect the policy.",
            "readout":"Both policies share each actual original odd graph and an independent physical bond sprinkle with probabilities tanh(J_e)^2, used only on the remaining edges. Positive-radius checkpoints are the first configurations with global minimum tip distance <=R/2, R/4, or 1. Record remaining connectivity of the nearest pair and of all four tips, and whether the nearest tips occupy the same fixed block of width twice the radius. At the first collision, measure whether the meeting site is in the remaining two-source component, first in odd edges and then with sprinkling. Twice the terminal sprinkled probability is a lower certificate in K/F. No independent vacuum current was simulated.",
            "error":"Use the original independent groups, keeping all measurements and both policies paired on deletion. FK pair measures from all frames calibrate Wick and K/F; the independent-group Wick product uses products only across distinct groups to remove same-chain covariance.",
            "raw_columns":ALL_FIELDS,"cases":[{"L":L,"R":L//2,"seam_J":L**(-.75),"radii":[L//4,L//8,1,0],
                                                       **summarize(outputs[L])} for L in outputs]}
    destination=OUTPUT/"native-bypass-four-tip-result.json"
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()

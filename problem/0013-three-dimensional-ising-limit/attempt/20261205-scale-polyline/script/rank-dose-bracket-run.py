# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Run free-local and wired cavity bounds on a common fixed edge order."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
DOSE = runpy.run_path(str(HERE / "rank-dose-run.py"))
PATH_RUN = DOSE["PATH_RUN"]
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-dose-bracket"
FORMAT = "rank-dose-bracket/1"
SETTINGS = {8: (8,640), 16: (10,320)}
MODELS = ("base", "square", "exact_local", "wired", "t_1.25", "native")
FIELDS = tuple(f"{key}_X" for key in MODELS)+tuple(f"{key}_open_edges" for key in MODELS)+(
    "eligible", "square_total_a", "exact_local_total_a", "wired_total_a", "all_order_wired_total_a",
    "square_positive_a", "exact_local_positive_a", "wired_positive_a", "wired_a_at_least_quarter",
)
SEED_ORDER = DOSE["SEED_ORDER"]


def build():
    names = ("rank-dose-bracket.cpp","rank-glue.cpp","rank-quantile-large.cpp","rank-window-path.cpp")
    digest = sha256(b"".join((HERE / name).read_bytes() for name in names)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder / "rank-dose-bracket"
    if not binary.exists():
        head = (HERE / names[2]).read_text().split("class RankTree",1)[0]+"}\n"
        body = (HERE / names[3]).read_text().split("// A corner row",1)[1].split("class Environment",1)[0]
        (folder / "rank-dose-bracket-rank.inc").write_text(head+"\nnamespace window_path {\n// A corner row"+body+"}\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(HERE),"-I",str(folder),
                        str(HERE / names[0]),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def fg_relation(edges, source):
    partition = Fraction(0)
    witness = Fraction(0)
    for mask in range(1 << len(edges)):
        pivot = {}
        weight = Fraction(1)
        for j,(row,fugacity) in enumerate(edges):
            if not mask >> j & 1:
                continue
            weight *= fugacity
            while row:
                lead = row.bit_length()
                if lead not in pivot:
                    pivot[lead] = row
                    weight /= 2
                    break
                row ^= pivot[lead]
        residual = source
        while residual and residual.bit_length() in pivot:
            residual ^= pivot[residual.bit_length()]
        partition += weight
        if residual == 0:
            witness += weight
    return witness/partition


def exact_check():
    left = (1,2,4,7)
    right = tuple(x<<3 for x in left)
    source = left[0]^right[0]
    direct = [(left[j]^right[j],Fraction(j,3)) for j in (1,2,3)]
    paths = [((left[0],64,128,right[0]),(Fraction(1,2),Fraction(3,4),Fraction(1))),
             ((left[0],256,512,right[0]),(Fraction(2),Fraction(3,2),Fraction(1,3)))]
    path_edges = []
    transmissivities = []
    for vertices,weights in paths:
        path_edges.extend((a^b,w) for a,b,w in zip(vertices,vertices[1:],weights))
        transmissivities.append(prod(w/(2+w) for w in weights))
    square = 1-prod(1-t for t in transmissivities)
    transmissivities.append(prod(w/(2+w) for _,w in direct))
    positive = prod(1+t for t in transmissivities)
    negative = prod(1-t for t in transmissivities)
    local = fg_relation(path_edges+direct,source)
    if local != (positive-negative)/(positive+negative):
        raise ArithmeticError("free theta with parallel colors does not match exact enumeration")
    wired_edges = [(row&63,w) for row,w in path_edges+direct]
    wired = fg_relation(wired_edges,source)
    total = Fraction(0)
    signed = Fraction(0)
    for states in range(64):
        weight = prod(1+w for row,w in wired_edges if (states&row).bit_count()%2 == 0)
        total += weight
        signed += weight if (states&source).bit_count()%2 == 0 else -weight
    if signed/total != wired or not square < local < wired:
        raise ArithmeticError("two-site wired cavity does not match exact enumeration")
    return {"fixture":"two corner endpoints, two monochrome three-edge detours, three direct parallel colors",
            "square":str(square),"exact_local":str(local),"wired":str(wired)}


def chain(binary, side, replica, burn, kept):
    path = binary.parent / f"L{side}-replica-{replica:02d}-{burn}-{kept}.bin"
    time_path = path.with_suffix(".seconds")
    seeds = [int.from_bytes(sha256(f"{FORMAT}:{side}:{replica}:{role}".encode()).digest()[:8],"big")
             for role in SEED_ORDER]
    if not path.exists():
        pending = path.with_suffix(".pending")
        start = monotonic()
        subprocess.run([str(a) for a in (binary,side,burn,kept,int(replica==0),pending,*seeds)],check=True)
        pending.replace(path)
        time_path.write_text(f"{monotonic()-start}\n")
    sample = np.fromfile(path,dtype="=f8").reshape(kept,len(FIELDS))
    if not np.all(np.isfinite(sample)) or np.any(sample < 0):
        raise ValueError(f"invalid cavity sample at {path}")
    if np.any(np.diff(sample[:,:4],axis=1)<-1e-12) or np.any(np.diff(sample[:,6:10],axis=1)<0):
        raise ValueError(f"paired endpoint left its edge or witness bracket at {path}")
    if np.any(np.diff(sample[:,13:17],axis=1)<-1e-10) or np.any(sample[:,16] > sample[:,12]):
        raise ValueError(f"headroom sums left their bracket at {path}")
    return sample,{"path":str(path.relative_to(OUTPUT)),"seeds":seeds,
                   "wall_seconds":float(time_path.read_text()) if time_path.exists() else None}


def statistic(mean, audit):
    factor = 4/audit[7]**2
    native_audit = (3*audit[:6].mean()**2-audit[6])/audit[7]**2
    ratio = DOSE["ratio"]
    eligible = mean[12]
    stats = {"original_window_variance":audit[7],"original_independent_native_K_over_V_squared":native_audit,
             "eligible_bonds":eligible,"same_order_wired_fraction_a_at_least_quarter":ratio(mean[20],eligible)}
    for i,key in enumerate(MODELS):
        x = mean[i]
        stats.update({key+"_K_over_V_squared":factor*x,key+"_open_fraction":ratio(mean[6+i],eligible),
                      key+"_fraction_of_matched_native":ratio(x,mean[5]),
                      key+"_fraction_of_independent_native_audit":ratio(factor*x,native_audit),
                      key+"_paired_gain_over_base_K_over_V_squared":factor*(x-mean[0])})
    for i,key in enumerate(("square","exact_local","wired","all_order_wired"),start=13):
        stats[key+"_mean_a"] = ratio(mean[i],eligible)
        if key != "all_order_wired":
            stats[key+"_positive_a_edge_fraction"] = ratio(mean[i+4],eligible)
    for i,j in ((1,0),(2,1),(3,2),(3,4),(3,5)):
        first,second = MODELS[i],MODELS[j]
        stats[f"{first}_minus_{second}_K_over_V_squared"] = factor*(mean[i]-mean[j])
        stats[f"{first}_relative_change_from_{second}"] = ratio(mean[i]-mean[j],mean[j])
    return stats


def summarize(side, runs, burn):
    audit,audit_paths = PATH_RUN["native_audit"](side)
    samples,metadata = zip(*runs)
    means = np.stack([a.mean(axis=0) for a in samples])
    pooled = np.concatenate(samples)
    weight_support = DOSE["weight_support"]
    concentration = {name:weight_support(pooled[:,i]) for i,name in enumerate(MODELS)}
    for i,j in ((1,0),(2,1),(3,2)):
        concentration[f"{MODELS[i]}_minus_{MODELS[j]}"] = weight_support(np.maximum(0,pooled[:,i]-pooled[:,j]))
    return {"side":side, "burn":burn, "kept":len(samples[0]), "replicas":len(samples), "raw":metadata,
            "native_audit_raw":audit_paths,"witness_support":concentration,
            "estimates":DOSE["finite_statistics"](PATH_RUN["jackknife"](means,audit,statistic)),
            "per_chain_estimates":[DOSE["finite_statistics"](statistic(row,audit.mean(axis=0))) for row in means]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side",type=int,choices=SETTINGS,action="append")
    parser.add_argument("--replicas",type=int)
    parser.add_argument("--kept",type=int)
    parser.add_argument("--burn",type=int,default=768)
    parser.add_argument("--workers",type=int,default=2)
    parser.add_argument("--output",type=Path,default=OUTPUT / "rank-dose-bracket-result.json")
    args = parser.parse_args()
    sides = args.side or list(SETTINGS)
    if len(set(sides)) != len(sides) or args.burn < 0 or args.workers < 1 or (args.replicas is not None and args.replicas < 2) or (args.kept is not None and args.kept < 1):
        parser.error("invalid run budget")
    fixture = exact_check()
    binary,digest = build()
    settings = {side:(args.replicas or SETTINGS[side][0],args.kept or SETTINGS[side][1]) for side in sides}
    jobs = {side:[None]*settings[side][0] for side in sides}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        pending = {pool.submit(chain,binary,side,i,args.burn,settings[side][1]):(side,i)
                   for i in range(max(n for n,_ in settings.values())) for side in sides if i < settings[side][0]}
        for task in as_completed(pending):
            side,i = pending[task]
            jobs[side][i] = task.result()
            print(f"L{side} cavity-bracket replica {i:02d} complete",flush=True)
    report = {
        "format":FORMAT,"source_digest":digest,"beta":0.221654626,"boundary":"periodic on all three axes",
        "fields":FIELDS,"seed_order":SEED_ORDER,"workers":args.workers,
        "ordered_cavity":"For each native amplitude field choose the same hash-priority algorithm as the dose sweep and freeze one order before opening any edge. The upper and lower laws share this order and all independent bond uniforms. The exact worst-prefix cavity law has headroom a_e=P(b_e in W(S) | all earlier edges and e closed) at each eligible e. Its independent odds (w_e/2)(1+a_e) are enclosed pointwise by the two observed bounds below.",
        "lower":"The square lower uses the independent union of later same-color three-edge square detours. The exact local lower keeps the same joint finite set of detours plus all eligible later parallel colors on the physical e endpoints. The monochrome detours reduce to series transmissivities product(tanh J). These paths meet only at the endpoints and combine by the parallel Ising relation. At two corner endpoints the product of the other three surviving parallel-color transmissivities is one further contribution, vanishing if a parallel edge is absent. Both lower laws are below the exact cavity comparison.",
        "upper":"For each e, delete e and all earlier bonds. Wire every vertex except its endpoints to the plus character. Direct later parallel colors remain interactions across the endpoints. All other future bonds incident on the endpoints become local fields. Enumerate the resulting at most 8 by 8 local signs for the exact two-site correlation, with corner product +1. This is an upper bound on the ordered cavity comparison by quotient monotonicity. No upper comparison to native four-window signal is asserted for this independent law. The all-order version reports headroom only.",
        "witness":"Four fixed original smooth windows with all source sites and 24 permutations of window-color assignments, using the exact pruned corner quotient. A common uniform per amplitude-eligible edge couples all independent models. Native compatible ES uses the same uniform with true w/(1+w) and retains only compatible colors. The 1.25 dose is an independent sensitivity comparator.",
        "pilot":"One disjoint 128-environment L8 pilot and one disjoint 64-environment L16 pilot completed in roughly 1.4 and 3.3 seconds. The frozen independent holdout uses 8x640 at L8 and 10x320 at L16 with two workers. The earlier independent dose data were never reused. L32 is omitted because the exact high-headroom witness was already costly in the dose pilot.",
        "precision":"Whole-chain jackknife with matched environments and uniforms across arms. A separate native FK audit supplies the original variance and independent cumulant reference. Witness weight effective size ignores temporal correlation and reveals concentration.",
        "exact_rational_fixture":fixture,"cases":[summarize(side,jobs[side],args.burn) for side in sides],
    }
    pending = args.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(args.output)


if __name__ == "__main__":
    main()

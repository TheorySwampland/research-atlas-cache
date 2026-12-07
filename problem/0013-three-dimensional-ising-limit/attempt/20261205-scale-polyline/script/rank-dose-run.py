# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Measure five nested independent-edge doses with the original four magnetic windows."""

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
PATH_RUN = runpy.run_path(str(HERE / "rank-window-path-run.py"))
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-dose"
FORMAT = "rank-dose/1"
DOSES = (1.0, 1.10, 1.25, 1.50, 2.0)
LABELS = tuple(f"t_{t:.2f}" for t in DOSES) + ("native", "certified")
NATIVE, CERTIFIED = len(DOSES), len(DOSES)+1
FIELDS = tuple(f"{label}_X" for label in LABELS) + tuple(f"{label}_open_edges" for label in LABELS) + ("eligible_edges", "certified_positive_headroom_edges", "certified_total_headroom")
SETTINGS = {8: (10, 768, 1), 16: (8, 384, 8), 32: (4, 32, 0)}
SEED_ORDER = ("native_0", "native_1", "native_2", "native_3", "bond_uniform", "deletion_order")


def build():
    source = HERE / "rank-dose.cpp"
    glue = HERE / "rank-glue.cpp"
    rank = HERE / "rank-quantile-large.cpp"
    witness = HERE / "rank-window-path.cpp"
    digest = sha256(b"".join(p.read_bytes() for p in (source,glue,rank,witness))).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-dose"
    if not binary.exists():
        head = rank.read_text().split("class RankTree",1)[0]+"}\n"
        body = witness.read_text().split("// A corner row",1)[1].split("class Environment",1)[0]
        (folder / "rank-dose-rank.inc").write_text(head+"\nnamespace window_path {\n// A corner row"+body+"}\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(HERE),"-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def chain(binary, side, replicate, burn, kept, stride):
    path = binary.parent / f"L{side}-replica-{replicate:02d}-{burn}-{kept}-{stride}.bin"
    seeds = [int.from_bytes(sha256(f"{FORMAT}:{side}:{replicate}:{role}".encode()).digest()[:8],"big")
             for role in SEED_ORDER]
    seconds = None
    if not path.exists():
        pending = path.with_suffix(".pending")
        start = monotonic()
        subprocess.run([str(a) for a in (binary,side,burn,kept,stride,int(side<32 and replicate==0),pending,*seeds)],check=True)
        seconds = monotonic()-start
        pending.replace(path)
    rows = np.fromfile(path,dtype="=f8").reshape(kept,len(FIELDS))
    dense = (np.arange(kept)%stride == 0) if stride else np.full(kept,False)
    observed_low = (0,1,2,NATIVE,CERTIFIED)
    if not np.all(np.isfinite(rows)) or np.any(rows[:,observed_low] < 0):
        raise ValueError(f"invalid raw data at {path}")
    if np.any(rows[:,CERTIFIED] < rows[:,0]-1e-12) or np.any(np.diff(rows[:,:3],axis=1) < -1e-12):
        raise ValueError(f"independent-edge coupling failed at {path}")
    if np.any(rows[~dense,3:5] != -1) or np.any(rows[dense,3:5] < 0):
        raise ValueError(f"dense witness schedule failed at {path}")
    if np.any(np.diff(rows[dense,:len(DOSES)],axis=1) < -1e-12) or np.any(rows[dense,NATIVE:CERTIFIED+1] > rows[dense,4,None]+1e-12):
        raise ValueError(f"dense coupling inequality failed at {path}")
    return rows,{"path":str(path.relative_to(OUTPUT)),"seeds":seeds,"wall_seconds":seconds}


def ratio(a,b):
    return a/b if b > 0 else np.nan


def paired_moments(rows):
    result = [*rows[:,-3:].mean(axis=0)]
    for j in range(len(LABELS)):
        selected = rows[rows[:,j] >= 0]
        if len(selected):
            previous = max(0,j-1) if j < len(DOSES) else 0
            cols = (j,0,NATIVE,previous,len(LABELS)+j)
            result.extend(selected[:,cols].mean(axis=0))
        else:
            result.extend([np.nan]*5)
    return np.array(result)


def statistic(mean, audit):
    scale = 4/audit[7]**2
    native_audit = 3*audit[:6].mean()**2-audit[6]
    eligible, positive_headroom, total_headroom = mean[:3]
    moments = mean[3:].reshape(len(LABELS),5)
    native_x = moments[NATIVE,0]
    result = {"native_window_variance":audit[7], "native_paired_ES_K_over_V_squared":native_x*scale,
              "native_independent_spin_K_over_V_squared":native_audit/audit[7]**2,
              "certified_mean_eligible_edge_count":eligible,
              "certified_mean_positive_headroom_edge_count":positive_headroom,
              "certified_fraction_with_positive_headroom":ratio(positive_headroom,eligible),
              "certified_mean_headroom":ratio(total_headroom,eligible)}
    for j in (*range(len(DOSES)),CERTIFIED):
        prefix = LABELS[j]+"_"
        x,base,matched_native,previous,open_edges = moments[j]
        stats = {"K_over_V_squared": x*scale, "fraction_of_native_ES": ratio(x,matched_native),
                 "fraction_of_independent_native_audit": ratio(4*x,native_audit),
                 "paired_delta_from_t_1_K_over_V_squared": (x-base)*scale,
                 "paired_relative_delta_from_t_1": ratio(x-base,base),
                 "paired_delta_from_previous_K_over_V_squared": (x-previous)*scale,
                 "fraction_of_eligible_edges_opened": ratio(open_edges,eligible)}
        result.update({prefix+name:value for name,value in stats.items()})
    return result


def finite_statistics(value):
    if isinstance(value,dict):
        return {key:finite_statistics(item) for key,item in value.items()}
    if isinstance(value,(float,np.floating)):
        return float(value) if np.isfinite(value) else None
    return value


def weight_support(weights):
    total = weights.sum()
    nonzero = np.count_nonzero(weights)
    return {"positive":int(nonzero), "weight_ESS_before_chain_correction":(float(total**2/(weights@weights)) if nonzero else 0),
            "maximum_fraction_of_total_weight":(float(weights.max()/total) if nonzero else None)}


def summarize(side, runs, burn, stride):
    audit,audit_paths = PATH_RUN["native_audit"](side)
    samples,raw = zip(*runs)
    means = np.stack([paired_moments(r) for r in samples])
    support = {}
    pooled = np.concatenate(samples)
    for j,label in enumerate(LABELS):
        selected = pooled[pooled[:,j]>=0]
        support[label] = {"measured":len(selected),**weight_support(selected[:,j])}
        if j != NATIVE:
            support[f"{label}_paired_delta_from_t_1"] = weight_support(np.maximum(0,selected[:,j]-selected[:,0]))
    return {"side":side,"burn":burn,"kept":len(samples[0]),"replicas":len(samples),"dense_stride":stride,"raw":raw,
            "independent_native_audit_raw":audit_paths,
            "estimates":finite_statistics(PATH_RUN["jackknife"](means,audit,statistic)),"witness_support":support,
            "per_chain_estimates":[finite_statistics(statistic(row,audit.mean(axis=0))) for row in means]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side",type=int,choices=SETTINGS,action="append")
    parser.add_argument("--replicas",type=int)
    parser.add_argument("--kept",type=int)
    parser.add_argument("--dense-stride",type=int)
    parser.add_argument("--burn",type=int,default=768)
    parser.add_argument("--workers",type=int,default=2)
    parser.add_argument("--output",type=Path,default=OUTPUT / "rank-dose-result.json")
    args = parser.parse_args()
    sides = args.side or list(SETTINGS)
    if len(set(sides)) != len(sides) or args.burn < 0 or args.workers < 1 or (args.dense_stride is not None and args.dense_stride < 0) or (args.replicas is not None and args.replicas < 2) or (args.kept is not None and args.kept < 1):
        parser.error("invalid run budget")
    binary,digest = build()
    settings = {side:(args.replicas or SETTINGS[side][0],args.kept or SETTINGS[side][1],
                      SETTINGS[side][2] if args.dense_stride is None else args.dense_stride) for side in sides}
    jobs = {side:[None]*settings[side][0] for side in sides}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        pending = {pool.submit(chain,binary,side,i,args.burn,settings[side][1],settings[side][2]):(side,i)
                   for i in range(max(n for n,_,_ in settings.values())) for side in sides if i < settings[side][0]}
        for task in as_completed(pending):
            side,i = pending[task]
            jobs[side][i] = task.result()
            print(f"L{side} dose replica {i:02d} complete",flush=True)
    report = {
        "format":FORMAT,"source_digest":digest,"beta":0.221654626,"boundary":"periodic in all three directions",
        "doses":DOSES,"raw_fields":FIELDS,"seed_order":SEED_ORDER,"workers":args.workers,
        "pilot": {"summary":"Disjoint pilot seeds measured speed and witness concentration. Full-dose sampling was inexpensive at L8. At L16 the 96-environment pilot took about 28 seconds and baseline witness weight ESS was 2.3. The original dense L32 pilot was stopped during its first 12-environment chain after roughly four minutes. These timings motivated keeping every small-dose reading, thinning dense doses at L16, and omitting the dense doses from the L32 pilot.",
                  "completed_raw":["raw/rank-dose/pilot/L8.bin","raw/rank-dose/pilot/L16.bin"],
                  "raw_layout":"Five dose witnesses, one native witness, their six opened-edge counts, then eligible-edge count. The exploratory version predates the certified endpoint."},
        "law":"At fixed native Hadamard amplitudes, every physical color bond with positive amplitude product is eligible, regardless of the signs. Its opening probability is t*w/(2+t*w), w=expm1(2*beta*r_i*r_j). Frozen t values share a uniform per edge. Native Edwards-Sokal uses the same t=2 uniforms and keeps only sign-compatible edges. Both the dose chain and the native subset at t=2 are checked pointwise by the exact increasing witness.",
        "witness":"The original four smooth tetrahedral windows, full corner quotient, all source sites and all 24 color-window assignments. Corner rows incident on a degree-one color coordinate absent from all source windows can be pruned exactly. At L8 and L16 each first chain checks the pruned and complete kernels on the first environment.",
        "certified_endpoint":"Before opening bonds, seed a physical color-edge deletion order. For each edge, take the union probability a_e for those three-bond same-color unit-square detours whose edges are all eligible and later. The four paths through an edge are disjoint in their bonds. Independently open e with odds (w_e/2)*(1+a_e) using the common uniform. Conditional suffix FK domination of the independent base law certifies the endpoint below the true fixed-amplitude law.",
        "dense_sampling":"For cost, t=1.50 and t=2.00 can be evaluated on a fixed systematic subcollection of the held-out environments, or omitted when its stride is zero. Every high-dose paired comparison uses the baseline and native values on that same subcollection. Lower doses and the certified comparison use all environments.",
        "precision":"Delete one whole independent chain group, shared across all doses and the paired native ES sample. Separate independent native FK audit for V and the original cumulant. Witness weight ESS measures concentration before a serial correlation adjustment. The 10%, 25%, and 50% doses test numerical sensitivity and assert no corresponding certified interaction budget.",
        "cases":[summarize(side,jobs[side],args.burn,settings[side][2]) for side in sides],
    }
    pending_output = args.output.with_suffix(".pending")
    pending_output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending_output.replace(args.output)


if __name__ == "__main__":
    main()

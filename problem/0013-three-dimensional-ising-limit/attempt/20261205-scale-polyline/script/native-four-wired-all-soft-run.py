# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the exterior FK sweep with fixed half-strength permissions at every layer."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import fcntl
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


control = import_module("native-four-wired-control-run")
sweep, replay, base, OUTPUT = control.sweep, control.replay, control.base, control.OUTPUT
DESTINATION = OUTPUT/"native-four-wired-all-soft-result.json"
BASELINE = OUTPUT/"native-four-wired-sweep-result.json"
BRANCH = OUTPUT/"native-four-wired-control-result.json"
MASKS = sweep.MASKS
FIELDS = tuple(f"{kind}_{mask}" for kind in ("ordinary", "all_soft") for mask in MASKS)


def build(frozen):
    baseline, baseline_digest = sweep.build(frozen)
    common, sep, _ = sweep.SOURCE.read_bytes().partition(b"\nint main(")
    if not sep:
        raise ValueError("could not find the sweep library boundary")
    flag = "-DNATIVE_FOUR_ALL_SOFT"
    digest = sha256(control.SOURCE.read_bytes()+common+baseline_digest.encode()+flag.encode()).hexdigest()[:16]
    folder = OUTPUT/"raw/native-four-wired-all-soft"/digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder/"native-four-wired-all-soft"
    if not binary.is_file():
        (folder/"native-four-wired-rollback.inc").write_bytes(common)
        pending = binary.with_suffix(".pending")
        cmd = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function", flag,
               "-I", folder, "-I", baseline.parent, "-I", frozen, "-I", base.SCRIPT, control.SOURCE, "-o", pending)
        subprocess.run(list(map(str,cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def plan_order(L, group, reports):
    rows = [np.random.default_rng(base.seed(L,group,f"all-soft-fallback-pair-{i}")).permutation(reports)+i*reports
            for i in range(3)]
    return np.array(rows).T.ravel()


def raw_path(binary, L, group):
    return binary.parent/f"R{L//2}-group{group:02d}.bin"


def width(L):
    return 8+4*(L.bit_length()-2)


def append_prefix(raw, part, row_bytes, plan, order):
    with raw.open("r+b") as cache:
        cached, extra = divmod(cache.seek(0,2),row_bytes)
        if extra:
            cache.truncate(cached*row_bytes)
        if not part.is_file():
            return
        content = part.read_bytes()
        complete = len(content)//row_bytes
        if complete:
            first = int(plan.read_text().splitlines()[1].split()[0])
            start = int(np.flatnonzero(order==first)[0])
            if start>cached:
                raise ValueError("the all-soft cache is missing rows before its saved prefix")
            # If interrupted just after the append, keep the existing rows only once.
            cache.seek(0,2)
            cache.write(content[(cached-start)*row_bytes:complete*row_bytes])
    part.write_bytes(b"")


def run_group(binary, L, archive, source, prior, count, timeout):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    raw = raw_path(binary,L,group)
    part = raw.with_suffix(".part")
    pending_plan = raw.with_suffix(".plan")
    row_bytes = 8*width(L)
    order = plan_order(L,group,reports)
    raw.touch(exist_ok=True)
    with raw.with_suffix(".lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        append_prefix(raw,part,row_bytes,pending_plan,order)
        have, remainder = divmod(raw.stat().st_size,row_bytes)
        if remainder or have>3*reports:
            raise ValueError("invalid cached all-soft file length")
        timed_out = False
        if have<count:
            frozen = (OUTPUT/prior["plan"]).read_text().splitlines()
            if int(frozen[0])!=3*reports or len(frozen)!=3*reports+1:
                raise ValueError("the original plan changed length")
            ordinals = order[have:count]
            pending_plan.write_text(f"{len(ordinals)}\n"+"\n".join(f"{i} {frozen[1+i]}" for i in ordinals)+"\n")
            cmd = (binary,L,archive["burn_per_chain"],archive["retained_per_chain"],*(c["SW"] for c in source["chains"]),
                   base.seed(L,group,"wired-sweep-common-coins"),pending_plan,part)
            try:
                subprocess.run(list(map(str,cmd)),check=True,timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
            else:
                if part.stat().st_size!=len(ordinals)*row_bytes:
                    raise ValueError("all-soft binary stopped before the final row")
            append_prefix(raw,part,row_bytes,pending_plan,order)
            have = raw.stat().st_size//row_bytes
        return {"group":group,"R":L//2,"rows_cached":have,"archive_rows":3*reports,"timed_out":timed_out,
                "elapsed_seconds":monotonic()-start,"raw":str(raw.relative_to(OUTPUT))}


def group_map(report):
    return {(c["L"],g["group"]):g for c in report["cases"] for g in c["groups"]}


def audit_group(binary, L, prior, used, hard, last_layer, phy, rew):
    group, reports = prior["group"], prior["reports_per_pair"]
    raw = raw_path(binary,L,group)
    ordinals = plan_order(L,group,reports)[:3*used].reshape(used,3).T
    batch = np.fromfile(raw,dtype="=f8",count=3*used*width(L)).reshape(used,3,-1).transpose(1,0,2)
    old = np.fromfile(OUTPUT/prior["raw"],dtype="=f8").reshape(3*reports,42)[ordinals]
    if not np.array_equal(batch[...,:8],old[...,:8]):
        raise ValueError("the original red or independent ordinary blue draw changed")
    levels = tuple(2**j for j in range(2,L.bit_length()))
    scans = batch[...,8:].reshape(3,used,len(levels),4)
    ordinary, modified = scans[...,:2],scans[...,2:]
    if (not np.isfinite(scans).all() or np.any(scans<0) or np.any(ordinary>modified+2e-13) or
            np.any(scans[...,1::2]>scans[...,::2]+2e-13)):
        raise ValueError("ordinary/all-soft dominance or endpoint nesting failed")
    gain = modified-ordinary
    sources = {f"all_soft_{layer}":gain[...,i,:] for i,layer in enumerate(levels)}

    def reference(row,ncols):
        data = np.fromfile(OUTPUT/row["raw"],dtype="=f8").reshape(3*reports,ncols)[ordinals]
        if not np.array_equal(data[...,:8],old[...,:8]):
            raise ValueError("a saved comparison used a different original report")
        return data

    if hard:
        rows = reference(hard,10+7*len(levels))[...,10:].reshape(3,used,len(levels),7)
        if not np.array_equal(ordinary,rows[...,:2]) or np.any(modified>rows[...,2:4]+2e-13):
            raise ValueError("the archived ordinary path or hard envelope changed")
        sources["hard_terminal"] = rows[...,-1,4:6]
        sources["hard_minus_all_soft"] = rows[...,-1,2:4]-modified[...,-1,:]
    if last_layer:
        rows = reference(last_layer,8+6*len(levels)+4)
        sources["last_layer_soft_terminal"] = rows[...,-2:]-ordinary[...,-1,:]
        sources["last_layer_soft_minus_all_soft"] = rows[...,-2:]-modified[...,-1,:]

    reweight_columns, reweight_group = rew
    physical_columns, physical_group = phy
    b = reference(reweight_group,len(reweight_columns))
    p = reference(physical_group,len(physical_columns))
    full = p[..., [physical_columns.index(f"{mask}_full") for mask in MASKS]]
    full_blue, cut_blue = (b[..., [reweight_columns.index(f"{kind}_{mask}") for mask in MASKS]] for kind in ("I_full","I_ext"))
    sources["archived_B"] = full-(full_blue-cut_blue)
    sources["B_minus_all_soft"] = sources["archived_B"]-gain[...,-1,:]
    means, variances, positive = {},{},{}
    for name,values in sources.items():
        centers = values.mean(axis=1)
        errors = (1-used/reports)*values.var(axis=1,ddof=1)/used if used<reports else np.zeros_like(centers)
        positive[name] = np.count_nonzero(values>2e-14,axis=(0,1)).tolist()
        for j,mask in enumerate(MASKS):
            means[f"{name}_{mask}"] = centers[:,j].tolist()
            variances[f"{name}_{mask}"] = errors[:,j].tolist()
    return {"group":group,"reports_per_pair":used,"original_reports_per_pair":reports,
            "raw":str(raw.relative_to(OUTPUT)),"plan":prior["plan"],"original_row_ordinals":ordinals.tolist(),
            "positive_reports":positive,"scores_by_pair":means,"recolor_variance_by_pair":variances}


def summarize(rows, prior):
    result = replay.summarize_with_archive(rows,prior)
    points, deleted = result["estimates"], result["leave_one_group_out"]
    W = points["W"]
    estimates = {}
    for name in rows[0]["scores_by_pair"]:
        key = f"{name}_over_W"
        estimates[name] = {"scaled":points[f"{name}_linear_K_lower_over_W"],
                           "ordinal_subsample_se":2*points[key]["conditional_recolor_se"]/3,
                           "paired_weighted_sum":replay.jackknife(points[key]["value"]*W["value"],(p[key]*p["W"] for p in deleted))}
    positive = {k:np.sum([g["positive_reports"][k] for g in rows],axis=0).tolist() for k in rows[0]["positive_reports"]}
    return {"R":prior["R"],"L":prior["L"],"W":W,"levels":[2**j for j in range(2,prior["L"].bit_length())],
            "reports_used":sum(3*g["reports_per_pair"] for g in rows),"estimates":estimates,"positive_reports":positive,
            "groups":rows,"leave_one_group_out":[{"W":p["W"],**{k:2*p[f"{k}_over_W"]/3 for k in estimates}} for p in deleted]}


def main(workers, sizes, timeout):
    paths = (base.ARCHIVE,base.DESTINATION,BASELINE,BRANCH,replay.DESTINATION,sweep.REWEIGHT)
    archive, saved, hard, held, physical, reweight = (json.loads(p.read_text()) for p in paths)
    hard_groups, held_groups, ph_groups, rew_groups = [group_map(p) for p in (hard,held,physical,reweight)]
    originals = {(c["L"],g["group"]):g for c in archive["cases"] for g in c["raw"]}
    prior = {c["L"]:c for c in saved["cases"] if c["R"] in sizes}
    if len(prior)!=len(set(sizes)) or any(len(c["raw"])!=4 for c in prior.values()):
        raise ValueError("expected four original groups at each requested size")
    frozen = (OUTPUT/saved["cases"][0]["raw"][0]["raw"]).parent
    binary,digest = build(frozen)
    completion,cases = {},{}
    start = monotonic()

    def save():
        with DESTINATION.with_suffix(".lock").open("a+b") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            previous = json.loads(DESTINATION.read_text()) if DESTINATION.is_file() else {}
            same = previous.get("source_digest")==digest
            merged = {c["L"]:c for c in previous["cases"]} if same else {}
            for L,c in cases.items():
                if L not in merged or merged[L]["reports_used"]<c["reports_used"]:
                    merged[L]=c
            status = {(2*r["R"],r["group"]):r for r in previous["group_cache"]} if same else {}
            for key,r in completion.items():
                if key not in status or status[key]["rows_cached"]<r["rows_cached"]:
                    status[key]=r
            report = {"format":"native-four-wired-all-soft/1","source_digest":digest,
                      "last_elapsed_seconds":monotonic()-start,"archives":[p.name for p in paths],
                      "raw_head":saved["raw_head"],"raw_level_fields":FIELDS,
                      "law":"Start both paths at the actual red D exterior. Once per fixed dyadic layer, run a full exterior heat-bath sweep in original edge order using the same coin per edge. Release actually open independent-blue incident edges within the current dyadic blocks. Use the hard rate for pure exterior connections in either path. At a disconnection in the modified exterior that is connected via the released permissions, use v/(v+sqrt(2)); at every other disconnection use tanh(J). Only the actual exterior edges count toward the passive-window readout.",
                      "target":"With each fixed release, the soft target is the geometric mean of the free and fully wired FK weights, v^|omega| 2^((k_free+k_wired)/2). The finite sequential sweep readouts measure the attained gain along the path.",
                      "selection":"The cache order interleaves independent uniform permutations of the original report ordinals in each of the three red pairings. The fallback, if needed after the bounded full R32 attempt, uses the first 24 reports per pairing from each original group. No source weight or FK state enters the permutation.",
                      "normalization":"Two thirds times the original weighted three-pairing sum divided by W. Use paired four-group delete-one errors, and report conditional finite-population error if a subset is needed.",
                      "group_cache":[status[k] for k in sorted(status)],"cases":[merged[L] for L in sorted(merged)]}
            pending = DESTINATION.with_suffix(".pending")
            pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
            pending.replace(DESTINATION)

    def finish(L,used):
        rows=[]
        for row in prior[L]["raw"]:
            key=L,row["group"]
            rows.append(audit_group(binary,L,row,used,hard_groups.get(key),held_groups.get(key),
                                    (physical["raw_columns"],ph_groups[key]),(reweight["raw_columns"],rew_groups[key])))
        cases[L]=summarize(rows,prior[L])
        save()
        result=cases[L]
        names=[*(f"all_soft_{k}" for k in result["levels"]),"archived_B","B_minus_all_soft",
               "hard_terminal","hard_minus_all_soft","last_layer_soft_terminal","last_layer_soft_minus_all_soft"]
        values={k:result["estimates"][f"{k}_distance_ge_2"]["scaled"] for k in names
                if f"{k}_distance_ge_2" in result["estimates"]}
        print(f"R{L//2} {result['reports_used']} reports, far "+" ".join(f"{k}={x['value']:.6f}±{x['group_se']:.6f}"
                                                                       for k,x in values.items()),flush=True)

    def record(L, group, row):
        completion[L,group]=row
        print(f"R{L//2} group {group} cached {row['rows_cached']}/{row['archive_rows']} rows in {row['elapsed_seconds']:.1f}s"
              + (" (time cap)" if row["timed_out"] else ""),flush=True)
        save()

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs={}
        for L in sorted(prior):
            for row in prior[L]["raw"]:
                key=L,row["group"]
                jobs[pool.submit(run_group,binary,L,archive,originals[key],row,3*row["reports_per_pair"],timeout)]=key
        for job in as_completed(jobs):
            L,g=jobs[job]
            record(L,g,job.result())
            if all((L,i) in completion and completion[L,i]["rows_cached"]==completion[L,i]["archive_rows"] for i in range(4)):
                finish(L,prior[L]["raw"][0]["reports_per_pair"])

    if 64 in prior and 64 not in cases:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            jobs={}
            for row in prior[64]["raw"]:
                key=64,row["group"]
                if completion[key]["rows_cached"]<72:
                    jobs[pool.submit(run_group,binary,64,archive,originals[key],row,72,min(timeout,240))]=key
            for job in as_completed(jobs):
                L,g=jobs[job]
                record(L,g,job.result())
        if all(completion[64,g]["rows_cached"]>=72 for g in range(4)):
            finish(64,24)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--size",type=int,nargs="+",choices=(8,16,32),default=(8,16,32))
    parser.add_argument("--timeout",type=int,default=640)
    args=parser.parse_args()
    main(args.workers,args.size,args.timeout)

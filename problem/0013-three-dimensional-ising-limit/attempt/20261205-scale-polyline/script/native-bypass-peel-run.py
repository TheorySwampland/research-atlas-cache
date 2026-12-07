# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Reveal original edge parity in stages and test whether an odd bypass remains."""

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
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"native-bypass-peel"
OLD = runpy.run_path(str(HERE/"native-bypass-run.py"))
FORMAT = "native-bypass-peel/1"
SIZES = (8,16,32)
KEPT = 512
LARGE_BURN,LARGE_CHAINS = 1024,4
HEAD = OLD["HEAD"]
DIRECTIONS = OLD["DIRECTIONS"]
REVEAL = (0,50,75,100)
COLUMNS = (*HEAD,"native_V",*(f"{arm}_reveal_{r}" for arm in DIRECTIONS for r in REVEAL),
           *(f"{arm}_cut_total" for arm in DIRECTIONS))


def build(previous):
    source = HERE/"native-bypass-peel.cpp"
    reuse = OUTPUT/"raw"/"native-bypass"/previous["source_digest"]/"native-bypass-replay.inc"
    current = reuse.read_text()
    signature = "    Sample read(std::ostream* snapshot, int draw, int quota, Observer observer=nullptr, void* context=nullptr) {"
    start = "        const auto one = first.sources(0, 1, rng);"
    sprinkle = "        if (p_union > 0) {"
    open_edge = "            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) {"
    joined = "        const bool meet = united.root(one.first) == united.root(two.first);"
    hooks = {
        signature:"    using NativeObserver = void (*)(void*,const FKChain&,const FKChain&);\n"
                  "    using TotalObserver = void (*)(void*,const Sources&,const Sources&,const std::vector<int>&,"
                  "const std::vector<int>&,const std::vector<int>&);\n"
                  "    Sample read(std::ostream* snapshot, int draw, int quota, Observer observer=nullptr, void* context=nullptr, "
                  "NativeObserver native_observer=nullptr,TotalObserver total_observer=nullptr) {",
        start:"        if (native_observer) native_observer(context,first,second);\n"+start,
        sprinkle:"        std::vector<int> original_sprayed;\n"+sprinkle,
        open_edge:open_edge+"\n                if (total_observer) original_sprayed.push_back(static_cast<int>(e));",
        joined:"        if (total_observer) total_observer(context,one,two,parity1.odd,parity2.odd,original_sprayed);\n"+joined,
    }
    for before,after in hooks.items():
        if current.count(before)!=1:
            raise ValueError(f"native replay hook is ambiguous: {before}")
        current = current.replace(before,after)
    digest = sha256(source.read_bytes()+current.encode()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-peel"
    if not binary.exists():
        (folder/"native-bypass-peel-replay.inc").write_text(current)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def seed(*items):
    return int.from_bytes(sha256(":".join(map(str,(FORMAT,*items))).encode()).digest()[:8],"big")


def replay(binary,side,index,previous):
    if previous is None:
        seeds = [seed("periodic",side,index,role) for role in ("FK-12","FK-34","current")]
        burn,bin_size = LARGE_BURN,KEPT//8
    else:
        seeds,burn = previous["seeds"],previous["burn"]
        bin_size = KEPT//previous["matched_16_column_bins"]
    mask = seed("periodic",side,index,"independent-edge-mask")
    if len(set((*seeds,mask)))!=4:
        raise ValueError("peel replay has non-distinct seed roles")
    stem = binary.parent/f"L{side}-peel-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,side,*seeds,mask,burn,KEPT,bin_size,a,b)
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    row = dict(zip(COLUMNS,sample.T))
    if not np.isfinite(sample).all():
        raise ValueError(f"nonfinite native peel result at {data}")
    for arm in DIRECTIONS:
        nested = np.asarray([row[f"{arm}_reveal_{x}"] for x in REVEAL])
        truth = row["odd_roots_meet_outside_windows" if arm.startswith("trimmed") else "odd_root_meet"]
        cut = row[arm+"_cut_total"]
        if (np.any(np.diff(nested,axis=0)<0) or np.any(nested[-1]>truth) or np.any(cut>nested[-1])
                or np.any(cut>row["full_union"])):
            raise ValueError(f"peel is not nested inside true odd-root intersection at {data}")
    manifest = {"data":str(data.relative_to(OUTPUT)),"audit":str(audit.relative_to(OUTPUT)),
                "native_seeds":seeds,"peel_mask_seed":mask,"burn":burn}
    if previous is None:
        if np.any(row["native_V"]<=0) or np.any(row["native_V"]>1+1e-12):
            raise ValueError(f"unphysical FK variance audit at {data}")
    else:
        old = np.fromfile(OUTPUT/previous["data"],dtype="=f8").reshape(KEPT,len(OLD["COLUMNS"]))
        if (not np.array_equal(sample[:,:len(HEAD)],old[:,:len(HEAD)]) or
                audit.read_bytes()!=(OUTPUT/previous["complete_native_audit"]).read_bytes()):
            raise ValueError(f"peel observer changed the old original p graph at {data}")
        for arm in DIRECTIONS:
            original_cut = old[:,OLD["COLUMNS"].index(f"{arm}_deletion_disconnects")]
            if not np.array_equal(row[f"{arm}_reveal_0"],original_cut):
                raise ValueError(f"no-reveal deletion disagrees with the native bypass archive at {data}")
        for name,directions in OLD["ARMS"].items():
            row[name+"_prior_bridge_certificate"] = np.mean([old[:,OLD["COLUMNS"].index(a+"_certificate")] for a in directions],axis=0)
        manifest["same_native_and_zero_reveal_reference"] = previous["data"]
    return row,manifest


def observables(row):
    meas = {name:row[name] for name in HEAD if name!="W"}
    meas.update({name:row[name] for name in COLUMNS if "_reveal_" in name or name.endswith("_cut_total")})
    for variant,(a,b) in OLD["ARMS"].items():
        truth = row["odd_root_meet" if variant=="full" else "odd_roots_meet_outside_windows"]
        for reveal in REVEAL:
            key = f"{variant}_mean_reveal_{reveal}"
            meas[key] = .5*(row[f"{a}_reveal_{reveal}"]+row[f"{b}_reveal_{reveal}"])
            meas[key+"_gap_to_true_odd_root_intersection"] = truth-meas[key]
            meas[key+"_gain_over_zero_reveal"] = meas[key]-meas[f"{variant}_mean_reveal_0"]
        key = f"{variant}_mean_cut_total"
        meas[key] = .5*(row[a+"_cut_total"]+row[b+"_cut_total"])
        meas[key+"_gap_to_true_odd_root_intersection"] = truth-meas[key]
        meas[key+"_gap_to_fully_revealed_odd_cut"] = meas[f"{variant}_mean_reveal_100"]-meas[key]
        prior = variant+"_prior_bridge_certificate"
        if prior in row:
            meas[prior] = row[prior]
            meas[f"{variant}_all_revealed_minus_prior_analytic_bridge"] = meas[f"{variant}_mean_reveal_100"]-row[prior]
    return meas


def moments(row):
    W = row["W"]
    return {"mean_W":W.mean(),"V_per_sweep":row["native_V"].mean(),
            **{key:(W*x).mean() for key,x in observables(row).items()}}


def statistics(row,V):
    W = row["mean_W"]
    est = {"mean_W":W,"V":V}
    for key,value in row.items():
        if key in ("mean_W","V_per_sweep"):
            continue
        est[key+"_fraction_of_native_weight"] = value/W
        est[key+"_K_over_V_squared"] = 2*value/V**2
    for variant in ("full","trimmed"):
        truth = row["odd_root_meet" if variant=="full" else "odd_roots_meet_outside_windows"]
        for reveal in REVEAL:
            key = f"{variant}_mean_reveal_{reveal}"
            est[key+"_fraction_of_true_odd_root_intersection"] = row[key]/truth
            est[key+"_fraction_of_full_native_union"] = row[key]/row["full_union"]
        key = f"{variant}_mean_cut_total"
        est[key+"_fraction_of_true_odd_root_intersection"] = row[key]/truth
        est[key+"_fraction_of_full_native_union"] = row[key]/row["full_union"]
    return est


def summarize(side,jobs):
    rows,raw = zip(*jobs)
    is_fresh = side==64
    if is_fresh:
        independent_V,refs = None,[]
    else:
        cov,_,refs,_ = OLD["ARCHIVE"]["baseline"]("periodic",side)
        independent_V = np.trace(cov,axis1=1,axis2=2)/4
    blocks = [moments(row) for row in rows]
    names = list(blocks[0]); values = np.array([tuple(item.values()) for item in blocks])
    avg = values.mean(axis=0)

    def calculate(means,V):
        data = dict(zip(names,means))
        return statistics(data,data["V_per_sweep"] if is_fresh else V)

    V = None if is_fresh else independent_V.mean()
    est = calculate(avg,V)
    source_deleted = (values.sum(axis=0)-values)/(len(values)-1)
    error = (len(values)-1)*np.array([tuple(calculate(v,V).values()) for v in source_deleted]).var(axis=0)
    if not is_fresh:
        normalization_deleted = (independent_V.sum()-independent_V)/(len(independent_V)-1)
        error += (len(independent_V)-1)*np.array([tuple(calculate(avg,v).values()) for v in normalization_deleted]).var(axis=0)
    result = {key:{"value":float(value),"chain_se":float(err)} for (key,value),err in zip(est.items(),np.sqrt(error),strict=True)}
    combined = {key:np.concatenate([row[key] for row in rows]) for key in rows[0]}
    W,readout = combined["W"],observables(combined)
    support = OLD["support"]
    ESS = {"native":support(W),**{key:support(W*readout[key]) for key in (
           "odd_root_meet","odd_roots_meet_outside_windows","full_mean_cut_total","trimmed_mean_cut_total",
           *(f"{a}_mean_reveal_{r}" for a in ("full","trimmed") for r in REVEAL))}}
    halves = []
    for row in rows:
        halves.append({"W":[float(x.mean()) for x in np.split(row["W"],2)],
                       "V_each_unweighted_sweep":[float(x.mean()) for x in np.split(row["native_V"],2)] if is_fresh else None})
    return {"L":side,"fresh_native_chains":is_fresh,"chains":len(rows),"retained_per_chain":KEPT,"raw":raw,
            "normalization_archives":refs,"source_weight_and_ESS":ESS,"estimates":result,"each_chain_half_means":halves}


def batch(binary,sizes,previous,workers):
    start = monotonic()
    finished = {side:[None]*(LARGE_CHAINS if side==64 else len(previous[side])) for side in sizes}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        tasks = {pool.submit(replay,binary,side,i,None if side==64 else previous[side][i]):(side,i)
                 for side in sizes for i in range(len(finished[side]))}
        for task in as_completed(tasks):
            side,i = tasks[task]
            finished[side][i] = task.result()
            print(f"L{side} peel {'native' if side==64 else 'archived'} chain {i:02d} verified",flush=True)
    return [summarize(side,finished[side]) for side in sizes],monotonic()-start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    parser.add_argument("--archive-only",action="store_true")
    args = parser.parse_args()
    old = json.loads((OUTPUT/"native-bypass-result.json").read_text())
    previous = {case["L"]:case["raw"] for case in old["cases"]}
    binary,digest = build(old)
    cases,elapsed = batch(binary,SIZES,previous,args.workers)
    report = {"format":FORMAT,"source_digest":digest,"boundary":"periodic","beta":OLD["BETA"],"workers":args.workers,
              "archived_case_wall_seconds":elapsed,"fresh_L64_status":"omitted" if args.archive_only else "running",
              "peel_stages":[{"revealed_fraction":r/100,"retained_FK_even_fraction":1-r/100} for r in REVEAL],
              "definition":"Delete the full source-connected odd component S of one current from the other current's graph. The vertex-trimmed version deletes only S outside all four positive window supports. Expose each whole-lattice edge by one uniformly random quarter bin independent of the sampled currents. Always keep every odd edge and retain FK-even edges in probabilities 1,1/2,1/4,0 with the same bins across stages; keep the mask fixed across deletions. Read whether the two original target endpoints have no path in the remaining graph. At full reveal this is the event that every actual source-to-source odd path meets S, not merely that two odd source roots share a vertex.",
              "cut_total":"Build the complete native union M from both original odd graphs and exactly the already-open p-sprinkling keys of the original sampler. Delete the same S (or its exterior restriction) and check for a target connection in M-S. Every total hit is checked to imply both a full-reveal odd cut and an original full union hit. Average the two directions within each row before computing errors.",
              "archive_audit":"The eight old chains per small host use exactly the former native seeds, odd reports and entire p sprinkling, and the 0% peel matches every saved bypass deletion flag. Fresh L64 uses four pre-fixed independent seed triplets and separate mask seeds.",
              "variance_and_error":"w=2E[W score]/V^2. The three archived sizes retain their previous independent V audit and use paired deletion of the original chain groups. L64 V is the average FK sum of squared cluster window masses, from both unconditional original SW frames on every retained draw including W=0; delete the same four chain pairs in both numerator and V. No weight W is used in the variance audit.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS},"cases":cases}
    dest = OUTPUT/"native-bypass-peel-result.json"

    def write():
        pending = dest.with_suffix(".pending")
        pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        pending.replace(dest)

    write()
    if not args.archive_only:
        large,elapsed = batch(binary,(64,),{},args.workers)
        report.update({"cases":cases+large,"fresh_L64_status":"complete","fresh_L64_wall_seconds":elapsed})
        write()


if __name__ == "__main__":
    main()

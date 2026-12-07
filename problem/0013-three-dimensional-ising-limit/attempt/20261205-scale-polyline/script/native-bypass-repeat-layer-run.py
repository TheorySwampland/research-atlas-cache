# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read nested first cuts on the unchanged wide-window blue trials."""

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
WIDE = runpy.run_path(str(HERE/"native-bypass-repeat-wide-run.py"))
SIZES,KEPT,GROUPS,SHIFTS = (WIDE[k] for k in ("SIZES","KEPT","GROUPS","SHIFTS"))
RAW = OUTPUT/"raw"/"native-bypass-repeat-layer"
FIELDS = ("first_cut_key","ball_fraction_of_red_root","site_prefix_fraction_of_red_root",
          "separated_cut_m0","separated_cut_m_L_over_16")
COLUMNS = ("wide_W_a","wide_W_b",*(f"red_{color}_{red}_blue_{blue}_{field}" for color in range(2)
                                  for red in "ab" for blue in "ab" for field in FIELDS))
FORMAT = "native-bypass-repeat-layer/1"


def build(wide):
    source = HERE/"native-bypass-repeat-layer.cpp"
    prior = OUTPUT/"raw"/"native-bypass-repeat"/wide["source_digest"]/"native-bypass-replay.inc"
    library,separator,_ = (HERE/"native-bypass-repeat-wide.cpp").read_text().partition("\nint main(")
    if not separator:
        raise ValueError("cannot isolate the wide-window replay library")
    contents = prior.read_bytes()
    digest = sha256(source.read_bytes()+library.encode()+contents+(HERE/"native-bypass-repeat.cpp").read_bytes()).hexdigest()[:16]
    directory = RAW/digest
    directory.mkdir(parents=True,exist_ok=True)
    binary = directory/"native-bypass-repeat-layer"
    if not binary.exists():
        (directory/"native-bypass-replay.inc").write_bytes(contents)
        (directory/"native-bypass-repeat-wide-lib.inc").write_text(library+"\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(directory),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,side,reference,burn):
    a,b = reference["group"]
    stem = binary.parent/f"L{side}-first-cut-{a:02d}-{b:02d}-n{KEPT}"
    data = stem.with_suffix(".bin")
    suffix = ("-a.audit","-b.audit","-a-own.bin","-b-own.bin")
    audits = [stem.with_name(stem.name+x) for x in suffix]
    prior = [OUTPUT/p for p in (*reference["original_sw_audit"],*reference["wide_own_rows"])]
    if not all(p.is_file() for p in (data,*audits)):
        pending = stem.with_name(stem.name+"-pending")
        output = pending.with_suffix(".bin")
        bins = len(prior[0].read_bytes().splitlines())
        if not bins or bins!=len(prior[1].read_bytes().splitlines()) or KEPT%bins:
            raise ValueError("the matched wide archive has incompatible audit bins")
        args = (binary,side,*reference["native_seeds"],*reference["wide_endpoint_parity_seeds"],burn,burn,KEPT,KEPT//bins,output,pending)
        subprocess.run([str(x) for x in args],check=True)
        for name,path in zip(suffix,audits,strict=True):
            pending.with_name(pending.name+name).replace(path)
        output.replace(data)
    for current,old in zip(audits,prior,strict=True):
        if current.read_bytes()!=old.read_bytes():
            raise ValueError(f"wide-native source audit changed at {current}")
    draws = np.fromfile(data,dtype="=f8").reshape(len(SHIFTS)*KEPT,len(COLUMNS))
    previous = np.fromfile(OUTPUT/reference["wide_cross_trials"],dtype="=f8").reshape(len(SHIFTS)*KEPT,len(WIDE["COLUMNS"]))
    events = draws[:,2:].reshape(-1,2,2,2,len(FIELDS))
    keys = events[...,0]
    infinity = (side//2+1)*side**3
    finite = keys<infinity
    radii = keys.astype(int)//side**3
    ordered = finite&finite[...,::-1]&(radii[...,::-1]<=radii)
    if (not np.isfinite(draws).all() or not np.array_equal(draws[:,:2],previous[:,:2])
            or not np.array_equal(finite.reshape(-1,8),previous[:,2:]>0)
            or np.any(keys<0) or np.any(keys>infinity) or np.any(keys!=np.floor(keys))
            or np.any(events[...,2]>events[...,1]) or np.any(events[...,1]>1)
            or np.any(events[...,2][finite]<=0) or np.any(events[...,1:][~finite]!=0)
            or np.any(events[...,3]>ordered) or np.any(events[...,4]>events[...,3])):
        raise ValueError(f"first-cut keys, separated certificates or wide denominators failed at {data}")
    return draws,{
        "group":reference["group"],"data":str(data.relative_to(OUTPUT)),"original_wide_reference":reference["wide_cross_trials"],
        "verified_source_audits":[str(x.relative_to(OUTPUT)) for x in audits],
        "native_seeds":reference["native_seeds"],"wide_endpoint_parity_seeds":reference["wide_endpoint_parity_seeds"],
    }


def moments(side,data):
    raw = data[:,2:].reshape(-1,2,2,2,len(FIELDS))
    keys,ball,site,separated0,separatedm = (raw[...,j] for j in range(len(FIELDS)))
    radius = keys.astype(int)//side**3
    finite = radius<=side//2
    both = finite&finite[...,::-1]
    tie = both&(radius==radius[...,::-1])
    same_site = both&(keys==keys[...,::-1])
    ordered = both&(radius[...,::-1]<=radius)
    ordered_site = both&(keys[...,::-1]<=keys)
    early = finite&(radius<=side//4)
    events = {"single":finite,"double":both,"ordered_radius":ordered,"ordered_site":ordered_site,
              "tie_radius":tie,"tie_site":same_site,"early_single_fixed_R":early,"early_double_fixed_R":early&early[...,::-1],
              "early_ordered_radius":early&ordered,"late_ordered_radius":~early&ordered,
              "early_ordered_site":early&ordered_site,"late_ordered_site":~early&ordered_site,
              "included_ball_fraction":ball,"included_site_prefix_fraction":site,"late_first_single":finite&~early,
              "late_first_both":both&~early,"separated_m0":separated0,"separated_m_L_over_16":separatedm}
    bins = {**{f"r{j}":radius==j for j in range(side//2+1)},
            **{f"eighth_{j}": (radius<=side//8) if j==1 else
               ((radius>(j-1)*side//8)&(radius<=j*side//8)) for j in range(1,5)}}
    for label,mask in bins.items():
        for name,value in (("single",finite),("both",both),("ordered_radius",ordered),
                           ("ordered_site",ordered_site),("radius_tie",tie),
                           ("separated_m0",separated0>0),("separated_m_L_over_16",separatedm>0)):
            events[f"{label}_{name}"] = mask&value
    w = data[:,0]*data[:,1]
    return {"total_weight":w.sum(),**{name:w@value.mean(axis=(1,2,3)) for name,value in events.items()}}


def estimate(data):
    den,q = data["total_weight"],data["single"]
    if q<=0:
        raise ValueError("no full-deletion single-blue hits in the paired estimate")
    return {"q_single_blue":q/den,"m2_both_blue":data["double"]/den,
            "rho_second_blue_given_first":data["double"]/q,
            "normalized_radius_tie_bonus_above_rho_over_two":.5*data["tie_radius"]/q,
            "normalized_radius_priority_gap":(data["ordered_radius"]-data["ordered_site"])/q,
            **{f"{name}_over_q":value/q for name,value in data.items() if name not in ("total_weight","single","double")}}


def summarize(side,jobs,reference):
    records,raw = zip(*jobs)
    columns = [moments(side,x) for x in records]
    names = tuple(columns[0])
    blocks = np.array([tuple(row.values()) for row in columns])
    combined = blocks.sum(axis=0)
    center = estimate(dict(zip(names,combined)))
    deleted = [estimate(dict(zip(names,combined-row))) for row in blocks]
    error = np.sqrt((len(blocks)-1)*np.array([tuple(row.values()) for row in deleted]).var(axis=0))
    stats = {name:{"value":float(value),"group_se":float(se)} for (name,value),se in zip(center.items(),error,strict=True)}
    base = reference["estimates"]
    fixed = ("q_single_blue","m2_both_blue","rho_second_blue_given_first")
    for name in fixed:
        if any(not np.isclose(stats[name][field],base[name][field],rtol=0,atol=2e-14) for field in ("value","group_se")):
            raise ValueError(f"the archived denominator {name} changed at L={side}")
    for order in ("radius","site"):
        if not np.isclose(center[f"ordered_{order}_over_q"],.5*(center["rho_second_blue_given_first"]+center[f"tie_{order}_over_q"])):
            raise ValueError(f"symmetrized {order} ordering does not reproduce the tie identity")
    return {"L":side,"old_wide_full_root_estimates":{name:base[name] for name in fixed},
            "pair_slot_nominal_ESS":reference["nominal_weight_support"],"estimates":stats,"raw":raw,
            "verified_trial_indicators":sum(len(x)*8 for x in records),"fixed_early_radius":side//4,
            "positive_separation":side//16,
            "per_group_raw_denominators":[{"chain_pair":g,"total_weight":float(x[0]),"q":float(x[1]/x[0])}
                                          for g,x in zip(GROUPS,blocks,strict=True)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    wide = json.loads((OUTPUT/"native-bypass-repeat-wide-result.json").read_text())
    binary,digest = build(wide)
    reference = {case["L"]:case for case in wide["cases"]}
    results = {side:[None]*len(GROUPS) for side in SIZES}
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        tasks = {workers.submit(replay,binary,side,row,wide["burn_per_native_chain"]):(side,i)
                 for side in SIZES for i,row in enumerate(reference[side]["raw"])}
        for task in as_completed(tasks):
            side,i = tasks[task]
            results[side][i] = task.result()
            print(f"L{side} first-cut group {GROUPS[i]} matched original wide trials",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    report = {"format":FORMAT,"source_digest":digest,"original_wide_reference":"native-bypass-repeat-wide-result.json",
              "boundary":"periodic","beta":wide["beta"],**json.loads(timing.read_text()),
              "groups":GROUPS,"cyclic_shifts":SHIFTS,"retained_per_native_chain_pair":KEPT,
              "nested_red_set":"All sites of the red odd source component within periodic l_infinity radius j about its first sampled endpoint. Read j=0,...,L/2. For the secondary tie-break order sites inside each radius by the fixed physical lexicographic site index. A coincident blue mark is a one-site path. Each red draw faces the same two independent blue draws and averages which blue is first.",
              "first_cut_algorithm":"Assign each red vertex lifetime radius*L^3+site_index and every other vertex infinite lifetime. Starting with blue edges avoiding the full red root, restore remaining blue edges in decreasing order of the minimum endpoint lifetime. The first reconnection gives the path bottleneck and hence the first ascending deletion that disconnects. Prespecified validation rows check neighboring keys by direct deletion. Every finite-versus-infinite flag and every source weight matches the previous wide result.",
              "separated_trials":"At the first-blue ball stopping radius, record A as all vertices of that blue marked odd component within the stopped red set. For the second blue, delete only the stopped red sites with periodic l_infinity distance strictly greater than m from A, for m=0 and m=L/16. The second blue is used only to read the connectivity after this choice. Symmetrize which blue goes first.",
              "normalization":"All _over_q quantities use the original unlimited full-red first-blue success q, including the both-blue fixed R=L/4 value. Bins use the first stopping radius in [0,L/8], (L/8,L/4], (L/4,3L/8], and (3L/8,L/2]. Both means two finite hits. Ordered means that the second hit occurs by the first radius or site. The included fractions concern red-root sites in the stopped deletion set conditional on a first-blue hit.",
              "error":"Paired delete-one jackknife over the same four disjoint native chain groups. Time shifts within each group reuse the original draws.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS,
                                   "infinite_key":"(L/2+1)*L^3 with remaining fields encoded as zero"},
              "cases":[summarize(side,results[side],reference[side]) for side in SIZES]}
    dest = OUTPUT/"native-bypass-repeat-layer-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

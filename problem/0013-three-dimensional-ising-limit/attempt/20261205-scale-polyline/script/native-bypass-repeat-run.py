# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Paired repeated blue trials for the two original source-pair laws."""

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
RAW = OUTPUT/"raw"/"native-bypass-repeat"
PEEL = runpy.run_path(str(HERE/"native-bypass-peel-run.py"))
SIZES = (16,32)
KEPT = 512
GROUPS = ((0,1),(2,3),(4,5),(6,7))
SHIFTS = (0,113,239,367)
ARMS = ("full","trimmed")
OWN = ("W","full_union",*(f"{d}_reveal_100" for d in PEEL["DIRECTIONS"]))
COLUMNS = ("W_a","W_b",*(f"red_{d}_{a}_blue_{b}_{arm}" for d in ("12","34")
                          for a in "ab" for b in "ab" for arm in ARMS))


def build(prior):
    source = HERE/"native-bypass-repeat.cpp"
    library = OUTPUT/"raw"/"native-bypass"/prior["source_digest"]/"native-bypass-replay.inc"
    digest = sha256(source.read_bytes()+library.read_bytes()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat"
    if not binary.exists():
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(library.parent),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,side,group,old,peel):
    a,b = group
    old_chain = [old[j] for j in group]
    peel_chain = [peel[j] for j in group]
    seeds = [s for chain in old_chain for s in chain["seeds"]]
    if len(set(seeds))!=6:
        raise ValueError("a cross-check group reuses a native seed")
    bin_size = KEPT//old_chain[0]["matched_16_column_bins"]
    stem = binary.parent/f"L{side}-repeat-{a:02d}-{b:02d}-n{KEPT}"
    result = stem.with_suffix(".bin")
    audits = [stem.with_name(stem.name+f"-{j}.audit") for j in "ab"]
    own = [stem.with_name(stem.name+f"-{j}-own.bin") for j in "ab"]
    if not all(p.is_file() for p in (result,*audits,*own)):
        pending = stem.with_name(stem.name+"-pending")
        result_pending = pending.with_suffix(".bin")
        args = (binary,side,*seeds,*(c["burn"] for c in old_chain),KEPT,bin_size,result_pending,pending)
        subprocess.run([str(arg) for arg in args],check=True)
        for letter,p,q in zip("ab",audits,own,strict=True):
            pending.with_name(pending.name+f"-{letter}.audit").replace(p)
            pending.with_name(pending.name+f"-{letter}-own.bin").replace(q)
        result_pending.replace(result)
    own_rows = []
    for reference,peel_file,audit,own_file in zip(old_chain,peel_chain,audits,own,strict=True):
        historic = np.fromfile(OUTPUT/peel_file["data"],dtype="=f8").reshape(KEPT,len(PEEL["COLUMNS"]))
        orig = np.fromfile(own_file,dtype="=f8").reshape(KEPT,len(OWN))
        if (audit.read_bytes()!=(OUTPUT/reference["complete_native_audit"]).read_bytes() or
                not np.array_equal(orig,historic[:,[PEEL["COLUMNS"].index(k) for k in OWN]])):
            raise ValueError(f"own-chain 100% odd-cut or native audit did not replay: {own_file}")
        own_rows.append(orig)
    rows = np.fromfile(result,dtype="=f8").reshape(len(SHIFTS),KEPT,len(COLUMNS))
    shots = rows[:,:,2:].reshape(len(SHIFTS),KEPT,2,2,2,2)  # color, red archive, blue archive, mask
    if not np.isfinite(rows).all() or np.any(shots[...,1]>shots[...,0]):
        raise ValueError(f"invalid cross-check scores at {result}")
    for j,shift in enumerate(SHIFTS):
        i_b = (np.arange(KEPT)+shift)%KEPT
        left,right = own_rows[0],own_rows[1][i_b]
        if not np.array_equal(rows[j,:,:2],np.column_stack((left[:,0],right[:,0]))):
            raise ValueError(f"pairing did not use the stated fixed time shifts at {result}")
        valid = (left[:,0]>0)&(right[:,0]>0)
        for k,individual in enumerate((left,right)):
            diagonal = shots[j,:, :, k,k,:].reshape(KEPT,4)
            if not np.array_equal(diagonal[valid],individual[valid][:,[2,4,3,5]]):
                raise ValueError(f"paired same-archive diagonal failed at {result}")
    return rows,{
        "cross_trial_rows":str(result.relative_to(OUTPUT)),"archives":list(group),"native_seeds":seeds,
        "audits":[str(p.relative_to(OUTPUT)) for p in audits],"verified_own_odd_probe":[str(p.relative_to(OUTPUT)) for p in own],
        "own_peel_reference":[p["data"] for p in peel_chain],
    }


def vector(weight,singles,doubles):
    numerators = (weight[:,None,None]*np.stack((singles,doubles),axis=2)).sum(axis=0)
    return np.concatenate(([weight.sum()],numerators.ravel()))


def point(raw):
    den = raw[0]
    q,m2 = raw[1:].reshape(len(ARMS),2).T/den
    out = {}
    for n,name in enumerate(ARMS):
        rho = m2[n]/q[n]
        out[name] = {"q_single_blue":q[n],"m2_both_blue":m2[n],"rho_second_blue_given_first":rho,
                     "rho_minus_q":rho-q[n],"m2_minus_q_squared":m2[n]-q[n]**2}
    return out


def summarize(side,jobs):
    rows,raw = zip(*jobs)
    weights,single,both = [],[],[]
    for group in rows:
        flat = group.reshape(-1,len(COLUMNS))
        score = flat[:,2:].reshape(-1,2,2,2,2)
        weights.append(flat[:,0]*flat[:,1])
        single.append(score.mean(axis=(1,2,3)))
        both.append((score[:,:,:,0,:]*score[:,:,:,1,:]).mean(axis=(1,2)))
    blocks = np.array([vector(*items) for items in zip(weights,single,both,strict=True)])
    combined = blocks.sum(axis=0)
    estimate = point(combined)
    deleted = [point(combined-block) for block in blocks]
    result = {}
    for name,values in estimate.items():
        alternatives = np.array([tuple(p[name].values()) for p in deleted])
        errors = np.sqrt((len(GROUPS)-1)*alternatives.var(axis=0))
        result[name] = {k:{"value":float(v),"group_se":float(se)}
                        for (k,v),se in zip(values.items(),errors,strict=True)}
    support = PEEL["OLD"]["support"]
    W = np.concatenate(weights)
    return {"L":side,"retained_per_chain":KEPT,"estimates":result,"raw":raw,
            "per_group_raw_mass_and_scores":[{"pair":g,"weight_sum":float(row[0]),"estimate":point(row)}
                                             for g,row in zip(GROUPS,blocks,strict=True)],
            "nominal_weight_diagnostics":{
                "all_cross_pair_slots":support(W),"four_group_weight_support":support(blocks[:,0]),
                **{f"{name}_first_blue_condition":support(W*np.concatenate(single)[:,j]) for j,name in enumerate(ARMS)},
                **{f"{name}_two_blue_hits":support(W*np.concatenate(both)[:,j]) for j,name in enumerate(ARMS)},
            }}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    prior,peel = (json.loads((OUTPUT/file).read_text()) for file in ("native-bypass-result.json","native-bypass-peel-result.json"))
    old = {entry["L"]:entry["raw"] for entry in prior["cases"]}
    newest = {entry["L"]:entry["raw"] for entry in peel["cases"]}
    binary,digest = build(prior)
    cases = {side:[None]*len(GROUPS) for side in SIZES}
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,side,group,old[side],newest[side]):(side,i)
                   for side in SIZES for i,group in enumerate(GROUPS)}
        for task in as_completed(pending):
            side,i = pending[task]
            cases[side][i] = task.result()
            print(f"L{side} repeat chain group {GROUPS[i]} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    report = {"format":"native-bypass-repeat/1","source_digest":digest,"boundary":"periodic","beta":prior["beta"],
              **json.loads(timing.read_text()),"original_color_pairs":[[1,2],[3,4]],"grouped_chain_indices":GROUPS,
              "frozen_shifts":SHIFTS,"native_replay":"Use the same first 512 draws of the original eight two-flow archives. Reproduce each archive's complete native audit, own four true odd-bypass indicators and weights. Within a pair of archive rows, the two opposite-color trials use different native seeds and the same fixed red source component. Keeping only the blue source-connected odd component does not change the bypass event.",
              "weight_and_estimates":"Each cross row has W_a W_b, including the fourth independent source weight. Average both red owners and both color orientations. q is the weighted single-blue probability, m2 the weighted simultaneous success for two independent blue graphs on the same fixed red component, and rho=m2/q. Only the four disjoint chain groups per L enter the matched delete-one SE. Time translations are fixed and dependent within a group; Kish ESS is only a diagnostic.",
              "trim":"In the trimmed mask, delete red odd-root sites only outside the union of the original four positive window supports.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","cut_row_columns":COLUMNS,
                                   "own_data_columns":OWN,"pair_slots":"For each frozen shift, rows in the first archive are matched cyclically to the second."},
              "cases":[summarize(side,cases[side]) for side in SIZES]}
    dest = OUTPUT/"native-bypass-repeat-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

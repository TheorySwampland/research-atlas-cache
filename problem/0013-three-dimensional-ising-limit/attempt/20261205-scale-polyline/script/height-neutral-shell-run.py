# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the four windows with two protected rectangular shells at fixed rates."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import tanh
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"height-neutral-shell"
TREE = runpy.run_path(str(HERE/"height-neutral-tree-run.py"))
ARCHIVE = TREE["PREVIOUS"]["PREVIOUS"]
SIDE, KEPT, BETA = 32, 512, .221654626
P = tanh(BETA)**2
FORMAT = "height-neutral-shell/1"
COLUMNS = ("W", "odd_hit", "outside_hit", "fixed_hit", "native_hit", "native", "weak", "strong", "hard",
           "inner_ports", "outer_ports", "inner_mutable", "outer_mutable", "tree_path_edges")
SCORES = ("outside_hit", "fixed_hit", "native_hit", "native", "weak", "strong", "hard")


def build(full):
    source = HERE/"height-neutral-shell.cpp"
    previous = OUTPUT/"raw"/"height-neutral-tree"/full["source_digest"]
    names = ("height-neutral-tree-forest.inc", "height-neutral-tree-input.inc", "height-neutral-tree-replay.inc")
    includes = [(previous/name).read_bytes() for name in names]
    digest = sha256(source.read_bytes()+b"".join(includes)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-neutral-shell"
    if not binary.exists():
        for name,data in zip(names,includes):
            (folder/name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,index,old,full,full_columns):
    meta = json.loads((OUTPUT/old["archived_chain"]).read_text())["metadata"]
    fine,neutral,legacy = (old[name] for name in ("shared_fine_coins","new_neutral_coins",
                                                "shared_previous_width16_transverse_coins"))
    clock = TREE["seed"](f"{FORMAT}:{SIDE}:{index}:clock")
    stem = binary.parent/f"L32-shell-replay-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        pending_data,pending_audit = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,*meta["seeds"],meta["burn"],KEPT,meta["kept"]//16,fine,neutral,legacy,clock,
                pending_data,pending_audit)
        subprocess.run([str(arg) for arg in args],check=True)
        pending_data.replace(data)
        pending_audit.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(COLUMNS))
    reference = np.fromfile(OUTPUT/full["data"],dtype="=f8").reshape(KEPT,len(full_columns))
    col = dict(zip(COLUMNS,sample.T))
    for shell_field,original_field in (("W","W"),("odd_hit","joined_odd"),("native_hit","real")):
        if not np.array_equal(col[shell_field],reference[:,full_columns.index(original_field)]):
            raise ValueError(f"shell {shell_field} differs from {original_field} in the archive at {data}")
    if audit.read_bytes() != (OUTPUT/full["audit"]).read_bytes() or not np.isfinite(sample).all():
        raise ValueError(f"the shell probe changed its original current draw at {data}")
    for order in (("odd_hit","outside_hit","fixed_hit","native","weak","strong","hard"),
                  ("fixed_hit","native_hit","hard")):
        if any(np.any(col[a]>col[b]) for a,b in zip(order,order[1:])):
            raise ValueError(f"shell rates or the fixed physical stages are not ordered at {data}")
    return col,{
        "data": str(data.relative_to(OUTPUT)),"audit": str(audit.relative_to(OUTPUT)),
        "same_original_chain_and_seeds": old["archived_chain"],"native_threshold_reference": full["data"],
        "archive_fine_coin_seed": fine,"archive_neutral_coin_seed": neutral,"archive_width16_coin_seed": legacy,
        "shell_clock_seed": clock,
    }


def domains(row):
    return {"all_native_weight": row["W"]>0,
            "outside_shells_still_disjoint": row["outside_hit"]==0,
            "after_shell_ports_still_disjoint": row["fixed_hit"]==0}


def moments(row):
    w = row["W"]
    result = {"W": w.mean()}
    for group,mask in domains(row).items():
        weight = w*mask
        result[group+"_denominator"] = weight.mean()
        for key in SCORES:
            result[group+"_"+key] = (weight*row[key]).mean()
    return result


def statistics(row,V):
    W = row["W"]
    result = {"normalization": {"V": V,"mean_W": W}}
    for group in ("all_native_weight","outside_shells_still_disjoint","after_shell_ports_still_disjoint"):
        def get(key):
            return row[group+"_"+key]

        den = get("denominator")
        stats = {"stratum_weight_fraction": den/W}

        def score(key,value):
            stats[key+"_conditional"] = value/den if den else np.nan
            stats[key+"_K_over_V_squared"] = 2*value/V**2

        for key in SCORES:
            score(key,get(key))
        for first,second in (("weak","native"),("strong","weak"),("strong","native"),("native","native_hit")):
            score(first+"_minus_"+second,get(first)-get(second))
        for key in ("weak","native"):
            stats[key+"_over_strong_weighted_mean_ratio"] = get(key)/get("strong") if get("strong") else np.nan
        result[group] = stats
    return result


def summarize(jobs):
    cov,_,refs,_ = ARCHIVE["REFERENCE"]["baseline"]("periodic",SIDE)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    rows,raw = zip(*jobs)
    blocks = [moments(row) for row in rows]
    names = list(blocks[0])
    means = np.array([tuple(block.values()) for block in blocks])
    avg,V = means.mean(axis=0),variance.mean()
    point = statistics(dict(zip(names,avg)),V)
    square = {group: np.zeros(len(values)) for group,values in point.items()}
    for block,replayed in ((means,True),(variance,False)):
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        trial = [statistics(dict(zip(names,v)),V) if replayed else statistics(dict(zip(names,avg)),v) for v in deleted]
        for group,errors in square.items():
            errors += (len(block)-1)*np.array([tuple(row[group].values()) for row in trial]).var(axis=0)
    estimates = {group: {
        key: {"value": float(value) if np.isfinite(value) else None,
              "chain_se": float(error) if np.isfinite(error) else None}
        for (key,value),error in zip(values.items(),np.sqrt(square[group]))
    } for group,values in point.items()}
    collated = {key: np.concatenate([row[key] for row in rows]) for key in COLUMNS}
    weights = {}
    for group,mask in domains(collated).items():
        weight = collated["W"]*mask
        weights[group] = {"original": ARCHIVE["support"](weight)}
        for name in ("native","weak","strong","hard","native_hit"):
            weights[group][name] = ARCHIVE["support"](weight*collated[name])
    return {"raw": raw,"normalization_audit_raw": refs,"estimates": estimates,
            "source_weight_and_ESS": weights,"verified_native_threshold_rows": len(collated["W"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    full,old = (json.loads((OUTPUT/name).read_text()) for name in
                ("height-neutral-tree-full-result.json","height-neutral-port-result.json"))
    full_rows,old_rows = [next(case["raw"] for case in data["cases"] if case["L"]==SIDE) for data in (full,old)]
    binary,digest = build(full)
    start = monotonic()
    jobs = [None]*len(full_rows)
    with ThreadPoolExecutor(max_workers=args.workers) as worker:
        pending = {worker.submit(replay,binary,i,n,f,full["raw_binary_layout"]["columns"]): i
                   for i,(n,f) in enumerate(zip(old_rows,full_rows,strict=True))}
        for task in as_completed(pending):
            i = pending[task]
            jobs[i] = task.result()
            print(f"L32 shell replay {i:02d} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds": monotonic()-start,"workers": args.workers})+"\n")
    results = {
        "format": FORMAT,"source_digest": digest,"L": SIDE,"beta": BETA,"boundary": "periodic",
        "archived_chains": len(jobs),"retained_per_chain": KEPT,**json.loads(timing.read_text()),
        "shells_in_order": [{"inclusive_coordinate_ranges": [[lo[d],hi[d]] for d in range(3)],"tangent_bonds": count}
                            for lo,hi,count in (((2,2,2),(30,14,30),5824),((1,1,1),(31,15,31),6960))],
        "windows_strictly_inside_both_shells_one_based": [1,3],"windows_outside_both_shells_one_based": [2,4],
        "fixed_rate": P,"shell_rates": {"native": P,"weak": P+.01,"strong": .99,"hard": 1},
        "weak_rate_scope": "Finite-size diagnostic. The comparison to the analytic delta threshold is unknown.",
        "setup": "Begin with the union of both archived odd graphs. Keep every shell tangent even bond sealed, including during the earlier width-4 and width-8 coin cohorts. Complete all off-shell bonds at their original archived bits; define the two source components there and freeze them. Complete shell bonds that touch either frozen source component at their original bits. After this contraction, use only the originally frozen neutral shell keys in the two-cohort MSF (inner, outer); do not redefine their membership. Both shells exclude periodic wraps and share no edges. All four magnet-window supports are checked against both shells.",
        "exact_tree_rates": "Use a fresh independent uniform inside the interval fixed by each existing native bit; this recovers its original uniform clock law. Tree path factors min(1,t/c_f) use the same cap report at all four rates; with no path give zero, with fixed connection give one. The native threshold event is verified both physically in this graph and against the archival indicator for the same physical bits.",
        "normalized_observable": "K_over_V_squared is 2 E[W P_t]/V^2. A stratum contribution includes its original magnetic weight fraction. Conditional and retention ratios use the same archived rows in numerator and denominator.",
        "error": "Whole-chain matched delete-one jackknife. In normalized K/V^2 quantities, also jackknife the independent native variance audit.",
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64","columns": COLUMNS},
        **summarize(jobs),
    }
    dest = OUTPUT/"height-neutral-shell-result.json"
    pending_dest = dest.with_suffix(".pending")
    pending_dest.write_text(json.dumps(results,indent=2,allow_nan=False)+"\n")
    pending_dest.replace(dest)


if __name__ == "__main__":
    main()

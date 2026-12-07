# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the same neutral graphs for capped-clock forest and full-tree measurements."""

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
RAW = OUTPUT/"raw"/"height-neutral-tree"
BASELINE = OUTPUT/"height-neutral-port-result.json"
PREVIOUS = runpy.run_path(str(HERE/"height-neutral-port-run.py"))
FORMAT = "height-neutral-tree/1"
FULL_FORMAT = "height-neutral-tree-full/1"
KEPT = 512
BETA = .221654626
HEAD = (*PREVIOUS["HEAD"],*(f"initial_{name}" for name in PREVIOUS["SNAPSHOT"]))
COMMON = ("hard","corrected","plain","real")
NEUTRAL_EXTRA = ("hard","mid","corrected","plain","real","neutral_edges","tree_edges","capped","effective_one","Z",
                 *(f"{width}_{field}" for width in (8,16,32) for field in ("incoming","carried","rejected")))
FULL_EXTRA = ("hard","D","corrected","plain","real","tree_path_edges","D_at_most_log","D_at_most_twice_log",
              "neutral_edges","port_edges","tree_edges","rejected","capped_on_route")


def seed(key):
    return int.from_bytes(sha256(key.encode()).digest()[:8],"big")


def build(baseline,full):
    full_cpp,tree,prior,native = (HERE/name for name in ("height-neutral-tree-full.cpp","height-neutral-tree.cpp",
                                                        "height-neutral-port.cpp","current-geometry-sampler.cpp"))
    sources = [full_cpp,tree,prior,native] if full else [tree,prior,native]
    digest = sha256(b"".join(source.read_bytes() for source in sources)).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/("height-neutral-tree-full" if full else "height-neutral-tree")
    if not binary.exists():
        saved = OUTPUT/"raw"/"height-neutral-port"/baseline["source_digest"]/"height-neutral-port-replay.inc"
        (folder/"height-neutral-tree-replay.inc").write_bytes(saved.read_bytes())
        code,cut,_ = prior.read_text().partition("\nint main(")
        if not cut:
            raise ValueError("cannot isolate the reached width-8 observer")
        code = code.replace("height-neutral-port-replay.inc","height-neutral-tree-replay.inc")

        def replace(before,after):
            nonlocal code
            if code.count(before) != 1:
                raise ValueError("native width-8 observer insertion point must be unique")
            code = code.replace(before,after,1)

        types = ",int,int" if full else ",int"
        args = "a,b" if full else "direct"
        replace("struct Candidate {",
                "using ArrivalObserver = void (*)(void*,NeutralGraph&,const std::array<RunStage,3>&,"
                "const std::vector<std::uint8_t>&"+types+");\n\nstruct Candidate {")
        replace("    Row row{};","    void set_arrival_observer(ArrivalObserver observe,void* context) "
                "{ on_arrival=observe; arrival_context=context; }\n\n    Row row{};")
        replace("private:\n    const Graph& g;",
                "private:\n    ArrivalObserver on_arrival = nullptr;\n    void* arrival_context = nullptr;\n    const Graph& g;")
        replace("        auto full = start;",
                "        if (on_arrival) { on_arrival(arrival_context,start,stages,coin,"+args+"); return; }\n"
                "        auto full = start;")
        (folder/"height-neutral-tree-input.inc").write_text(code+"\n")
        if full:
            forest,cut,_ = tree.read_text().partition("\nclass TreeMessages ")
            if not cut:
                raise ValueError("cannot isolate the shared forest and cap implementation")
            (folder/"height-neutral-tree-forest.inc").write_text(forest+"\n}\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-O3","-std=c++20","-Wall","-Wextra","-Wpedantic",
                        "-I",str(folder),str(sources[0]),"-o",str(pending)],check=True)
        pending.replace(binary)
    if not full:
        subprocess.run([binary,"--self-test"],check=True)
    return binary,digest


def replay(binary,side,index,old,full):
    archive = OUTPUT/old["archived_chain"]
    metadata = json.loads(archive.read_text())["metadata"]
    fine,neutral,legacy = (old["shared_fine_coins"],old["new_neutral_coins"],
                           old["shared_previous_width16_transverse_coins"] or 0)
    clock = seed(f"{FORMAT}:{side}:{index}:clock")
    port = seed(f"{FULL_FORMAT}:{side}:{index}:port-clock")
    label = f"L{side}-full-tree" if full else f"L{side}"
    stem = binary.parent/f"{label}-replay-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    bin_size = metadata["kept"]//16
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        seed_args = (fine,neutral,legacy,clock,port) if full else (fine,neutral,legacy,clock)
        args = (binary,side,*metadata["seeds"],metadata["burn"],KEPT,bin_size,*seed_args,a,b)
        subprocess.run([str(item) for item in args],check=True)
        a.replace(data)
        b.replace(audit)
    columns = (*HEAD,*(FULL_EXTRA if full else NEUTRAL_EXTRA))
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(columns))
    prior = np.fromfile(OUTPUT/old["data"],dtype="=f8").reshape(-1,len(PREVIOUS["COLUMNS"]))[:KEPT]
    ref_audit = np.loadtxt(OUTPUT/old["archived_replay_audit"],ndmin=2)[:KEPT//bin_size]
    if (not np.isfinite(sample).all() or not np.array_equal(sample[:,:len(HEAD)],prior[:,:len(HEAD)])
            or not np.array_equal(np.loadtxt(audit,ndmin=2),ref_audit)):
        raise ValueError(f"the tree run no longer has the archived width-8 sample at {data}")
    col = {key: sample[:,i] for i,key in enumerate(columns)}
    native = prior[:,PREVIOUS["IDX"][f"full_{side}_B"]]
    if np.any(col["corrected"]+1e-12<col["plain"]) or np.any(col["corrected"]>col["hard"]+1e-12):
        raise ValueError(f"soft tree violated its hard/plain envelope at {data}")
    if full:
        mask = col["hard"] > 0
        p = tanh(BETA)**2
        if (not np.allclose(col["corrected"][mask],np.exp(-col["D"][mask]),rtol=1e-13,atol=0)
                or not np.allclose(col["plain"][mask],np.exp(np.log(p)*col["tree_path_edges"][mask]),rtol=1e-13,atol=0)
                or np.any(col["real"]>col["hard"]) or np.any(col["corrected"][~mask]!=0)):
            raise ValueError(f"the full-source forest failed its unique-path formula at {data}")
    elif (not np.allclose(col["real"],native,rtol=0,atol=1e-12)
            or np.any(col["mid"]+1e-12<col["corrected"])
            or np.any(col["corrected"]+1e-12<(1-np.exp(-1))*col["Z"])
            or np.any(col["corrected"]>9*col["Z"]+1e-12)):
        raise ValueError(f"the neutral tree failed the archived threshold or symmetric Z comparison at {data}")
    return col,native,{
        "width8_and_native_neutral_reference": old["data"], "archived_current_chain": old["archived_chain"],
        "data": str(data.relative_to(OUTPUT)), "audit": str(audit.relative_to(OUTPUT)),
        "neutral_clock_seed": clock,"port_clock_seed": port if full else None,
    }


def domains(col):
    A = (col["A"]>0) & (col["joined_fine8"]==0)
    zero = col["initial_hard"]==0
    return {"all_native_weight": col["W"]>0, "A_disjoint_width8": A,
            "A_disjoint_width8_initial_B0": A&zero, "A_disjoint_width8_initial_B_positive": A&~zero}


def moments(col,native,full):
    W = col["W"]
    result = {"W": W.mean()}
    for domain,mask in domains(col).items():
        w = W*mask
        stats = {name: col[name] for name in COMMON}
        stats["archived_full_neutral"] = native
        stats["initial_B"] = col["initial_B"]
        for key in (("D_at_most_log","D_at_most_twice_log") if full else ("mid","Z")):
            stats[key] = col[key]
        info = {"denominator": w.mean(),**{key: (w*x).mean() for key,x in stats.items()}}
        for key in (("D","tree_path_edges") if full else ("neutral_edges","tree_edges","capped","effective_one")):
            info[key] = (w*col[key]*col["hard"]).mean()
        result.update({f"{domain}_{key}": value for key,value in info.items()})
    return result


def statistic(row,V,full):
    W,scale = row["W"],2/V**2
    output = {"normalization": {"V": V,"mean_native_weight": W}}
    for domain in ("all_native_weight","A_disjoint_width8","A_disjoint_width8_initial_B0",
                   "A_disjoint_width8_initial_B_positive"):
        def col(name):
            return row[f"{domain}_{name}"]

        den = col("denominator")
        group = {"stratum_weight_fraction": den/W}
        def store(name,value):
            group[name+"_conditional"] = value/den if den else np.nan
            group[name+"_native_weight_fraction"] = value/W
            group[name+"_K_over_V_squared"] = scale*value

        names = (*COMMON,"archived_full_neutral","initial_B")
        for name in (*names,*(("D_at_most_log","D_at_most_twice_log") if full else ("mid","Z"))):
            store(name,col(name))
        extra_pairs = () if full else (("hard","mid"),("mid","corrected"))
        for x,y in (("corrected","plain"),("corrected","archived_full_neutral"),("real","corrected"),
                    ("corrected","initial_B"),*extra_pairs):
            store(x+"_minus_"+y,col(x)-col(y))
        for key in (("D","tree_path_edges") if full else ("neutral_edges","tree_edges","capped","effective_one")):
            group[key+"_average_given_hard_connected"] = col(key)/col("hard") if col("hard") else np.nan
        output[domain] = group
    return output


def summarize(side, jobs, full):
    rows,native,refs = zip(*jobs)
    cov,_,audits,_ = PREVIOUS["PREVIOUS"]["REFERENCE"]["baseline"]("periodic",side)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    groups = [moments(col,old,full) for col,old in zip(rows,native)]
    keys = list(groups[0])
    means = np.stack([tuple(group.values()) for group in groups])
    avg,V = means.mean(axis=0),variance.mean()
    point = statistic(dict(zip(keys,avg)),V,full)
    square = {group: np.zeros(len(values)) for group,values in point.items()}
    for block,is_replay in ((means,True),(variance,False)):
        deleted = (block.sum(axis=0)-block)/(len(block)-1)
        trial = [statistic(dict(zip(keys,x)),V,full) if is_replay else statistic(dict(zip(keys,avg)),x,full)
                 for x in deleted]
        for group,target in square.items():
            target[:] += (len(block)-1)*np.asarray([tuple(result[group].values()) for result in trial]).var(axis=0)
    estimates = {group: {
        name: {"value": float(value) if np.isfinite(value) else None,
               "chain_se": float(error) if np.isfinite(error) else None}
        for (name,value),error in zip(values.items(),np.sqrt(square[group]))}
        for group,values in point.items()
    }
    all_rows = {key: np.concatenate([col[key] for col in rows]) for key in rows[0]}
    W = all_rows["W"]
    support = PREVIOUS["PREVIOUS"]["support"]
    supports = {}
    for name,mask in domains(all_rows).items():
        w = W*mask
        supports[name] = {key: support(w*all_rows[key]) for key in ("hard","corrected","plain","real")}
        supports[name]["denominator"] = support(w)
        supports[name]["corrected_minus_plain"] = support(w*np.maximum(0,all_rows["corrected"]-all_rows["plain"]))
    validation = {
        "minimum_corrected_minus_plain": float(np.min(all_rows["corrected"]-all_rows["plain"])),
        "matching_archived_width8_and_initial_port_rows": len(W),
    }
    if full:
        validation["same_clock_full_graph_vs_tree_threshold_checked_in_sampler"] = len(W)
    else:
        validation["maximum_absolute_archived_full_neutral_minus_real"] = float(
            np.max(np.abs(np.concatenate(native)-all_rows["real"])))
        validation["two_sided_Z_bound_verified_rows"] = len(W)
    return {"L": side,"raw": list(refs),"normalization_audit_raw": audits,"estimates": estimates,
            "source_weight_and_ESS": supports,"validation": validation}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="include the two source vertices and every reserved port key")
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    full = args.full
    output = args.output or OUTPUT/("height-neutral-tree-full-result.json" if full else "height-neutral-tree-result.json")
    baseline = json.loads(BASELINE.read_text())
    cases = [case for case in baseline["cases"] if not full or case["L"]==32]
    binary,digest = build(baseline,full)
    measured = {case["L"]: [None]*len(case["raw"]) for case in cases}
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        tasks = {pool.submit(replay,binary,case["L"],i,case["raw"][i],full):(case["L"],i)
                 for i in range(8) for case in cases}
        for task in as_completed(tasks):
            side,i = tasks[task]
            measured[side][i] = task.result()
            print(f"L{side} tree replay {i:02d} verified",flush=True)
    elapsed,workers = monotonic()-start,args.workers
    timing = binary.parent/"execution-meta.json"
    if timing.is_file():
        cached = json.loads(timing.read_text())
        elapsed,workers = cached["wall_seconds"],cached["workers"]
    report = {
        "format": FULL_FORMAT if full else FORMAT,"source_digest": digest,"beta": BETA,"boundary": "periodic",
        "retained_draws_per_archived_chain": KEPT,"independent_archived_chains_per_size": 8,
        "wall_seconds": elapsed,"workers": workers,"baseline_original_neutral_report": BASELINE.name,
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64","columns": (*HEAD,*(FULL_EXTRA if full else NEUTRAL_EXTRA))},
        "clock_and_replay": "Use the same saved original currents, width-4 and width-8 transverse reports, and neutral Bernoulli bits. Given each old independent bit, put a fresh independent uniform clock on [0,p) or [p,1) as appropriate. This gives independent uniform native clocks conditional on the reached graph and preserves the native threshold graph. The full companion uses the same neutral clock stream and a separate stream for the untouched port clocks.",
        "forest_conditioning": "At widths eight, sixteen and thirty-two as applicable, advance Kruskal on the previous carried forest and the newly assigned physical keys. Keep parallel bonds separate. In the final report forget the tree clocks and condition only on the final topology and the rejected clocks. For each tree edge the cap is the minimum rejected clock whose final tree path uses that edge, or one. The final conditional clocks are independent uniforms under their caps.",
        "response": ("Include S,T and every reserved physical bond when constructing the forest. The corrected score "
                     "is exp(-D), with D=sum log^+(cap/p) on its unique source-to-source tree path. Plain uses p to "
                     "the power of the same path length. If the source roots have already joined, D=0 and both scores "
                     "are one. If the full physical quotient has no path, the scores are zero and raw D is minus one."
                     if full else
                     "Use only the neutral edges in the forest. Keep the original independent port probabilities, "
                     "and combine no-mixed-color messages at soft edge rates min(1,p/cap), or plain p on the same tree. "
                     "Mid retains the original port probabilities and opens the whole neutral tree. Hard opens ports "
                     "as well. For Z, child messages are normalized by the child's no-hit mass before the parent-edge "
                     "soft opening. Independent local S and T ports enter as separate single-color messages."),
        "uncertainty": "Delete one complete archived chain per paired estimate, then independently delete an original variance audit chain for normalized results. W is the original paired-current source weight. ESS measures weight concentration before any serial-chain correction.",
        "cases": [summarize(case["L"],measured[case["L"]],full) for case in cases],
    }
    pending = output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(output)


if __name__ == "__main__":
    main()

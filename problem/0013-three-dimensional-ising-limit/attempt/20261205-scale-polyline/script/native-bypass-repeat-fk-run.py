# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure physical deletion on the exact archived wide-window stopping reports."""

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
LAYER = runpy.run_path(str(HERE/"native-bypass-repeat-layer-run.py"))
SIZES,KEPT,GROUPS,SHIFTS = (LAYER[key] for key in ("SIZES","KEPT","GROUPS","SHIFTS"))
RAW = OUTPUT/"raw"/"native-bypass-repeat-fk"
FORMAT = "native-bypass-repeat-fk/1"
MASKS = ("full_root","stopped_ball","stopped_ball_without_A","stopped_ball_without_neighborhood",
         "full_root_without_neighborhood")
FIELDS = ("first_odd_cut","second_diagonal","exact_full_root",*(f"{mask}_{variant}" for mask in MASKS for variant in ("odd","FK")))
COLUMNS = ("wide_W_a","wide_W_b",*(f"red_{color}_{red}_blue_{blue}_{field}" for color in range(2)
                                  for red in "ab" for blue in "ab" for field in FIELDS))


def build(layer):
    source = HERE/"native-bypass-repeat-fk.cpp"
    old = OUTPUT/"raw"/"native-bypass-repeat-layer"/layer["source_digest"]
    original = (old/"native-bypass-replay.inc").read_bytes()
    library = (old/"native-bypass-repeat-wide-lib.inc").read_text()
    hooks = {
        "    Record* destination = nullptr;":"    Record* destination = nullptr;\n"
                                            "    std::array<std::vector<int>,2>* full_parity_destination = nullptr;",
        "        parity.sample(chain.tree,chain.non_tree,ends.first,ends.second,coins);":
            "        parity.sample(chain.tree,chain.non_tree,ends.first,ends.second,coins);\n"
            "        if (full_parity_destination) (*full_parity_destination)[color] = parity.odd;",
    }
    for before,after in hooks.items():
        if library.count(before)!=1:
            raise ValueError(f"wide replay parity capture hook is ambiguous: {before}")
        library = library.replace(before,after)
    digest = sha256(source.read_bytes()+library.encode()+original+(HERE/"native-bypass-repeat.cpp").read_bytes()).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-fk"
    if not binary.exists():
        (folder/"native-bypass-replay.inc").write_bytes(original)
        (folder/"native-bypass-repeat-wide-lib.inc").write_text(library)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary,side,reference,burn):
    group = reference["group"]
    a,b = group
    stem = binary.parent/f"L{side}-fk-loss-{a:02d}-{b:02d}-n{KEPT}"
    data = stem.with_suffix(".bin")
    suffix = ("-a.audit","-b.audit","-a-own.bin","-b-own.bin")
    audit = [stem.with_name(stem.name+x) for x in suffix]
    old_audit = [OUTPUT/name for name in reference["verified_source_audits"]]
    archived = OUTPUT/reference["data"]
    coin = int.from_bytes(sha256(f"{FORMAT}:L{side}:{a}:{b}:independent-vacuum-sprinkle".encode()).digest()[:8],"big")
    seeds = (*reference["native_seeds"],*reference["wide_endpoint_parity_seeds"],coin)
    if len(set(seeds))!=len(seeds):
        raise ValueError("native, wide, and physical coin seeds must be distinct")
    if not all(p.is_file() for p in (data,*audit)):
        partial = stem.with_name(stem.name+"-pending")
        pending = partial.with_suffix(".bin")
        bins = len(old_audit[0].read_bytes().splitlines())
        if not bins or bins!=len(old_audit[1].read_bytes().splitlines()) or KEPT%bins:
            raise ValueError("archived audit bins have changed")
        args = (binary,side,*seeds[:-1],burn,burn,KEPT,KEPT//bins,pending,partial,archived,coin)
        subprocess.run([str(x) for x in args],check=True)
        for name,path in zip(suffix,audit,strict=True):
            partial.with_name(partial.name+name).replace(path)
        pending.replace(data)
    for current,previous in zip(audit,old_audit,strict=True):
        if current.read_bytes()!=previous.read_bytes():
            raise ValueError(f"wide-window original replay changed {current}")
    out = np.fromfile(data,dtype="=f8").reshape(len(SHIFTS)*KEPT,len(COLUMNS))
    old = np.fromfile(archived,dtype="=f8").reshape(len(SHIFTS)*KEPT,len(LAYER["COLUMNS"]))
    trial = out[:,2:].reshape(-1,2,2,2,len(FIELDS))>0
    layer = old[:,2:].reshape(-1,2,2,2,len(LAYER["FIELDS"]))
    radius = layer[...,0].astype(int)//side**3
    first = radius<=side//2
    both = first&first[...,::-1]
    expected = np.stack((both,both&(radius[...,::-1]<=radius),layer[...,3]>0,layer[...,4]>0),axis=-1)
    upper,fk = trial[...,3::2],trial[...,4::2]
    upper_without_diagonal = upper&~trial[...,1,None]
    if (not np.isfinite(out).all() or not np.array_equal(out[:,:2],old[:,:2]) or not np.array_equal(trial[...,0],first)
            or not np.array_equal(upper[...,:4],expected) or np.any(fk>upper_without_diagonal)
            or np.any(trial[...,2]>upper_without_diagonal[...,0]) or np.any(upper[...,-1]>upper[...,0])
            or np.any(upper[...,3]>upper[...,-1])):
        raise ValueError(f"physical cut nesting or archived odd mask failed at {data}")
    return out,{"group":group,"data":str(data.relative_to(OUTPUT)),"source_audits":[str(x.relative_to(OUTPUT)) for x in audit],
                "exact_full_root_sprinkling_seed":coin,"same_layer_reference":reference["data"],
                "native_seeds":reference["native_seeds"],"wide_endpoint_parity_seeds":reference["wide_endpoint_parity_seeds"]}


def score_rows(rows):
    record = rows[:,2:].reshape(-1,2,2,2,len(FIELDS))
    first,diagonal,exact = (record[...,j] for j in range(3))
    odd,fk = record[...,3::2],record[...,4::2]
    mean = lambda values: values.mean(axis=(1,2,3))
    return rows[:,0]*rows[:,1], {
        "first":mean(first),"first_second_diagonal":mean(first*diagonal),"exact_full_root":mean(exact),
        **{f"{mask}_{kind}":mean(values[...,i]) for i,mask in enumerate(MASKS) for kind,values in
           (("odd_archived",odd),("physical_upper",odd*(1-diagonal[...,None])),("FK_lower",fk))},
    }


def estimate(row):
    q = row["first"]
    exact = row["exact_full_root"]
    results = {"denominator":{
        "q_first_full_odd_cut":q/row["weight"],"second_diagonal_fraction_given_first":row["first_second_diagonal"]/q,
    },"exact_full_root":{
        "exact_magnetic_loss_over_q":exact/q,
        "exact_minus_FK_lower_over_q":(exact-row["full_root_FK_lower"])/q,
        "physical_upper_minus_exact_over_q":(row["full_root_physical_upper"]-exact)/q,
    }}
    for base in MASKS:
        lower,upper,raw_odd = (row[f"{base}_{kind}"] for kind in ("FK_lower","physical_upper","odd_archived"))
        results[base] = {"FK_lower_over_q":lower/q,"odd_physical_upper_over_q":upper/q,
                         "older_odd_cut_over_q":raw_odd/q,"physical_upper_minus_FK_lower_over_q":(upper-lower)/q,
                         "positive_resolution_fraction_FK_over_physical_odd":lower/upper,
                         "positive_resolution_fraction_FK_over_archived_odd":lower/raw_odd}
    return results


def summarize(side,jobs,reference):
    draws,raw = zip(*jobs)
    parsed = [score_rows(r) for r in draws]
    measures = [{"weight":w.sum(),**{name:w@score for name,score in event.items()}} for w,event in parsed]
    names = tuple(measures[0])
    blocks = np.array([tuple(x.values()) for x in measures])
    combined = blocks.sum(axis=0)
    center = estimate(dict(zip(names,combined)))
    deleted = [estimate(dict(zip(names,combined-row))) for row in blocks]
    answer = {}
    for name,fields in center.items():
        trials = np.array([tuple(custom[name].values()) for custom in deleted])
        se = np.sqrt((len(GROUPS)-1)*trials.var(axis=0))
        answer[name] = {key:{"value":float(value),"group_se":float(error)}
                        for (key,value),error in zip(fields.items(),se,strict=True)}
    orig = reference["estimates"]
    for actual,old in ((answer["denominator"]["q_first_full_odd_cut"],orig["q_single_blue"]),
                       *((answer[name]["older_odd_cut_over_q"],orig[label]) for name,label in
                         zip(MASKS,("rho_second_blue_given_first","ordered_radius_over_q","separated_m0_over_q",
                                    "separated_m_L_over_16_over_q")))):
        if any(not np.isclose(actual[k],old[k],rtol=0,atol=2e-14) for k in ("value","group_se")):
            raise ValueError(f"analytic aggregation changed the old histogram at L={side}")
    support = LAYER["WIDE"]["PEEL"]["OLD"]["support"]
    diagnostics = {name:support(np.concatenate([w*events[name] for w,events in parsed])) for name in
                   ("first","exact_full_root",*(f"{arm}_{kind}" for arm in MASKS for kind in ("FK_lower","physical_upper")))}
    return {"L":side,"separation":side//16,"verified_odd_trial_reports":sum(len(x)*8 for x in draws),
            "estimates":answer,"nominal_weight_support":diagnostics,"raw":raw}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    layer,wide = (json.loads((OUTPUT/f).read_text()) for f in ("native-bypass-repeat-layer-result.json","native-bypass-repeat-wide-result.json"))
    binary,digest = build(layer)
    reference = {case["L"]:case for case in layer["cases"]}
    results = {side:[None]*len(GROUPS) for side in SIZES}
    start = monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,side,row,wide["burn_per_native_chain"]):(side,i)
                   for side in SIZES for i,row in enumerate(reference[side]["raw"])}
        for job in as_completed(pending):
            side,i = pending[job]
            results[side][i] = job.result()
            print(f"L{side} stopped FK and physical loss group {GROUPS[i]} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    report = {"format":FORMAT,"source_digest":digest,"boundary":"periodic","beta":layer["beta"],
              "first_cut_archive":"native-bypass-repeat-layer-result.json",**json.loads(timing.read_text()),
              "native_groups":GROUPS,"cyclic_shifts":SHIFTS,"retained_per_chain":KEPT,
              "graphs":"Replay each original wide-window FK graph and the exact same weighted endpoint and odd sample. Collect both tree and non-tree FK keys of the original cluster containing the second blue endpoints. Check that each blue source-odd key belongs to the complete FK graph. Reuse the archived entire-radius first cut and A consisting of first-blue marked odd vertices inside the stopped red subset. None of the five deleted sets depends on the second blue graph.",
              "reported_bounds":"Condition on a first-blue unlimited odd cut, using the unchanged original P(first hit) as denominator. The FK certificate is failure to connect the same second endpoints on all FK-open keys after deleting the chosen set. The upper bound uses the second blue odd graph, deleting the same set. Assign physical score zero to coincident marks because deleting incident couplings retains isolated spins. Keep the previous unadjusted odd outcome for bytewise-source and rowwise score checks.",
              "exact_full_root":"For deletion of all red source-root vertices retain the complete parity of both red and second blue, including their unmarked odd cycles, and independently sprinkle every physical bond with probability tanh(beta)^2 by the native geometric-gap law. Test that the distinct second endpoints do not connect in this union after deleting the red root. This sampled physical loss is compared in paired errors with the FK lower and odd upper of the same full-root report. A coincident mark scores zero.",
              "positive_resolution":"Ratio of the magnetic FK cut mass to the physical odd upper mass for the same mask; also report the ratio using the previous odd convention that counts deleted coincident marks. Nominal Kish support uses paired time slots only as a weight diagnostic.",
              "errors":"Matched leave-one-group errors use the same four nonoverlapping chain groups, each with the same fixed time translations.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS},
              "cases":[summarize(side,results[side],reference[side]) for side in SIZES]}
    dest = OUTPUT/"native-bypass-repeat-fk-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

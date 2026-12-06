"""Four separated coarse windows with complementary folded FK connectivity."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import fmean, pstdev
import subprocess
import time

OUTPUT = Path(__file__).resolve().parent.parent / "output"
RAW = OUTPUT / "raw" / "seam-fold-window"
PROTOCOL = {32:(256,3),64:(256,3),128:(128,3),256:(64,1)}


def load(path):
    with path.open() as stream:
        return [{k:float(v) for k,v in row.items()} for row in csv.DictReader(stream)]


def collect(side,index,kept,axes,frozen,run,quadrants):
    seed=int.from_bytes(sha256(f"fold-clip/v1/{side}/{index}".encode()).digest()[:8],"big")
    name=f"{side}-{index}-{kept}-{axes}.csv"
    p=RAW/(("quadrants-" if quadrants else "")+name)
    if not p.exists():
        if not run:raise FileNotFoundError(p)
        subprocess.run([RAW/"sample",str(side),str(seed),str(kept),"ordered" if index%2 else "random",
                        str(axes),p,str(math.sqrt(frozen*side**5))]+(["--quadrants"] if quadrants else []),check=True)
    legacy=OUTPUT/"raw"/"seam-fold-clip"/name
    rows=load(p);old=load(legacy)
    if len(rows)!=len(old) or len(rows)!=axes*kept:raise ValueError(p)
    for new,prior in zip(rows,old):
        if any(new[k]!=prior[k] for k in ("report","axis","x","y","s2","d2")):raise ValueError(f"unmatched {p}")
        for shape in (("quadrants",) if quadrants else ("diagonal","adjacent")):
            for color in ("plus","minus"):
                a=new[f"{shape}_{color}_one"];b=new[f"{shape}_{color}_four"];q=new[f"{shape}_{color}_q"]
                if not (0<=a<=b<=1. and a<=q+1.e-12 and b<=16*q+1.e-12):raise ValueError(f"invalid mark probability {p}")
    provenance=dict(file=str(p.relative_to(OUTPUT)),seed=seed,sha256=sha256(p.read_bytes()).hexdigest(),
                    paired=str(legacy.relative_to(OUTPUT)),paired_sha256=sha256(legacy.read_bytes()).hexdigest())
    if quadrants:
        mark_file=OUTPUT/"raw"/"seam-fold-mark"/name
        marks=load(mark_file)
        if len(marks)!=len(rows):raise ValueError(mark_file)
        for row,mark in zip(rows,marks):
            if any(row[k]!=mark[k] for k in ("report","axis","x","y","s2","d2")):raise ValueError(mark_file)
            for color in ("plus","minus"):
                row[f"all_{color}_one"]=mark[f"{color}_one"]
                if row[f"quadrants_{color}_one"]>mark[f"{color}_one"]+1.e-10:raise ValueError("quadrant event exceeds untyped event")
        provenance.update(mark_file=str(mark_file.relative_to(OUTPUT)),mark_sha256=sha256(mark_file.read_bytes()).hexdigest())
    return rows,provenance


def paired_event(chains, plus, minus):
    margins = [
        (fmean(row[plus] for row in chain), fmean(row[minus] for row in chain))
        for chain in chains
    ]
    joint = fmean(fmean(row[plus] * row[minus] for row in chain) for chain in chains)
    independent = fmean(
        left * right
        for i, (left, _) in enumerate(margins)
        for j, (_, right) in enumerate(margins)
        if i != j
    )
    return {
        "plus": fmean(left for left, _ in margins),
        "minus": fmean(right for _, right in margins),
        "joint": joint,
        "independent": independent,
        "gap": independent - joint,
        "relative_gap": 1 - joint / independent,
    }


def stats(chains, frozen, quadrants):
    native = fmean(fmean(row["x"] for row in chain) for chain in chains)
    result = dict(native_unit=native, reference_ratio=frozen / native)
    shapes = ("quadrants",) if quadrants else ("diagonal", "adjacent")
    for shape in shapes:
        for metric, rate in (("q", None), ("one", 1), ("four", 4)):
            tag = f"{shape}_{metric}"
            out = paired_event(chains, f"{shape}_plus_{metric}", f"{shape}_minus_{metric}")
            if rate is not None:
                out["minus_response"] = out["gap"] / (1 - out["plus"])
            out["native_lower"] = out["gap"] * (frozen / native) ** 2 / (rate**4 if rate else 1)
            result.update({f"{tag}_{key}": value for key, value in out.items()})
    if quadrants:
        unrestricted = paired_event(chains, "all_plus_one", "all_minus_one")["gap"]
        selected = result["quadrants_one_gap"]
        result["unrestricted_one_gap"] = unrestricted
        result["quadrant_to_unrestricted_gap"] = selected / unrestricted
        result["gap_change_from_unrestricted"] = selected - unrestricted
    # The 24 assignments of one end to each disjoint window form disjoint
    # ordered quartets; four end orders per color assignment give 8 and 16.
    for metric in ("q","one","four"):
        if quadrants:
            result[f"{metric}_whole_box_lower"]=4*result[f"quadrants_{metric}_native_lower"]
        else:
            result[f"{metric}_whole_box_lower"]=(8*result[f"diagonal_{metric}_native_lower"]
                                                +16*result[f"adjacent_{metric}_native_lower"])
            result[f"{metric}_diagonal_lower"]=8*result[f"diagonal_{metric}_native_lower"]
    return result


def measure(side,workers,run,quadrants):
    kept,axes=PROTOCOL[side]
    cal=OUTPUT/f"seam-fold-clip-{side}-8-{kept}.json"
    frozen=json.loads(cal.read_text())["threshold_in_external_variance_units"]
    start=time.monotonic()
    with ThreadPoolExecutor(workers) as pool:
        data=list(pool.map(lambda i:collect(side,i,kept,axes,frozen,run,quadrants),range(8)))
    chains=[r[0] for r in data];central=stats(chains,frozen,quadrants)
    leaves=[stats(chains[:i]+chains[i+1:],frozen,quadrants) for i in range(len(chains))]
    err={k:math.sqrt(len(chains)-1)*pstdev(z[k] for z in leaves) for k in central}
    mid=kept*axes//2
    record=dict(side=side,kept=kept,axes=axes,burn=1024,stride=8,
                windows="full folded depth; y,z in [0,7L/16) or [9L/16,L); primary plus 00,11 and minus 01,10",
                secondary="plus 00,01 and minus 10,11",calibration=str(cal.relative_to(OUTPUT)),frozen=frozen,
                central=central,chain_se=err,halves=[stats([c[:mid] for c in chains],frozen,quadrants),stats([c[mid:] for c in chains],frozen,quadrants)],
                records=[d[1] for d in data])
    if quadrants:
        record.update(windows="four adjoining dyadic y,z quadrants, full depth; measure any two distinct quadrants per colour",secondary=None)
    label="quadrants-" if quadrants else ""
    primary="quadrants" if quadrants else "diagonal"
    (OUTPUT/f"seam-fold-window-{label}{side}-8-{kept}.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    print(side,[(m,central[f"{primary}_{m}_gap"],err[f"{primary}_{m}_gap"]) for m in ("q","one","four")],
          round(time.monotonic()-start,1),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sides",type=int,nargs="+",choices=tuple(PROTOCOL))
    parser.add_argument("--jobs",type=int,default=4)
    parser.add_argument("--collect",action="store_true")
    parser.add_argument("--quadrants",action="store_true")
    a=parser.parse_args()
    if a.jobs<1:parser.error("jobs must be positive")
    RAW.mkdir(parents=True,exist_ok=True)
    for side in a.sides:measure(side,a.jobs,a.collect,a.quadrants)

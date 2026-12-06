"""Conditional FK test of independence of reflection-even and reflection-odd Gaussian modes."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import math
import os
from pathlib import Path
from statistics import fmean, pstdev
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-grid-mode"


def calibration(side):
    if side in (128,256):
        path = OUTPUT / ("seam-hub-leg-128-8-144.json" if side==128 else "seam-hub-leg-256-4-64.json")
        data = json.loads(path.read_text())
        return math.sqrt(data["central"]["second"] * side**5), [str(path.relative_to(OUTPUT))]
    paths = sorted((OUTPUT / "raw" / "seam-grid-flow").glob(f"free-{side}-*-192.csv"))
    if len(paths) != 4:
        raise ValueError("expected four independent calibration chains")
    means = []
    for path in paths:
        with path.open() as f:
            rows = [float(r["native2"]) for r in csv.DictReader(f) if int(r["h"]) == 8 and int(r["level"]) == side]
        if len(rows)!=192:
            raise ValueError(path)
        means.append(fmean(rows))
    return math.sqrt(fmean(means)), [str(p.relative_to(OUTPUT)) for p in paths]


def samples(chains):
    def mean(k):
        return fmean(r[k] for r in chains)
    result = {}
    native_only = "mesh_s" not in chains[0]
    norm = fmean(a["native_v"]*b["native_v"] for i,a in enumerate(chains)
                 for j,b in enumerate(chains) if i!=j)
    for model in (("native",) if native_only else ("native", "mesh")):
        # Distinct original chains for the product of the two marginal means.
        cross = fmean(a[model+"_s"]*b[model+"_d"] for i,a in enumerate(chains)
                      for j,b in enumerate(chains) if i!=j)
        result[model+"_cov"] = mean(model+"_sd")-cross
        square_cross = fmean(a[model+"_v"]*b[model+"_odd2"] for i,a in enumerate(chains)
                             for j,b in enumerate(chains) if i!=j)
        result[model+"_negative_square_cov"] = (square_cross - mean(model+"_mixed4"))/norm
    if native_only:
        result["native_v"]=mean("native_v")
        return result
    result["negative_square_difference"] = result["native_negative_square_cov"] - result["mesh_negative_square_cov"]
    result["cov_difference"] = result["native_cov"]-result["mesh_cov"]
    mixed = fmean(a["native_v"]*(b["native_v"]-b["mesh_v"]) for i,a in enumerate(chains)
                  for j,b in enumerate(chains) if i!=j)
    result["square_cost"]=(6*mean("native_v_times_loss")+2*mixed)/norm
    result["square_returned_lower"]=result["mesh_negative_square_cov"]-result["square_cost"]
    result["native_v"] = mean("native_v")
    result["variance_loss"] = mean("native_v")-mean("mesh_v")
    # Averaging the two joint characteristic functions BEFORE Cauchy-Schwarz
    # costs (t^2+u^2)/2 times the squared-mass loss. The two means cost the same.
    result["transfer_cost"] = 5*result["variance_loss"]
    result["uncoupled_frequency_cost"] = 7*result["variance_loss"]
    result["negative_margin"] = -result["mesh_cov"]-result["transfer_cost"]
    result["positive_margin"] = result["mesh_cov"]-result["transfer_cost"]
    return result


def run(side,index,burn,kept,stride,unit,native_only):
    mode="native" if native_only else "paired"
    tag = "seam-grid-mode/native/v1" if native_only else "seam-grid-mode/v1"
    seed = int.from_bytes(hashlib.sha256(f"{tag}/{side}/{index}".encode()).digest()[:8], "big")
    path = RAW / f"{mode}-{side}-{index}-{burn}-{kept}-{stride}-{unit:.9f}.csv"
    if not path.exists():
        binary=RAW/("native" if native_only else "sample")
        start=["ordered" if index%2 else "random"] if native_only else []
        with TemporaryDirectory(prefix="mode-run-", dir=RAW) as tmp:
            partial = Path(tmp)/"record.csv"
            subprocess.run([binary, *map(str,(side,seed,burn,kept,stride,unit)),*start,partial],check=True)
            try:
                os.link(partial,path)
            except FileExistsError:
                if partial.read_bytes() != path.read_bytes():
                    raise RuntimeError(f"conflicting concurrent run for {path}")
    with path.open() as f:
        rows=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
    if not native_only:
        for row in rows:
            loss = row["native_v"] - row["mesh_v"]
            if loss < -1e-12 or abs(row["native_sd"]-row["mesh_sd"]) > 2.5*loss+1e-9:
                raise ValueError(f"conditional cosine transfer failed in {path}")
            row["native_v_times_loss"] = row["native_v"]*loss
    if len(rows)!=kept or any(not math.isfinite(v) for r in rows for v in r.values()):
        raise ValueError(path)
    def center(group):
        return {k:fmean(r[k] for r in group) for k in group[0]}
    record = dict(seed=seed, file=str(path.relative_to(OUTPUT)),
                  start="ordered" if native_only and index%2 else "random",
                  sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    return center(rows),center(rows[:kept//2]),center(rows[kept//2:]),record


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side",type=int,choices=(32,64,128,256),required=True)
    parser.add_argument("--chains",type=int,default=8)
    parser.add_argument("--kept",type=int,default=256)
    parser.add_argument("--burn",type=int,default=768)
    parser.add_argument("--stride",type=int,default=6)
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--native-only",action="store_true")
    args=parser.parse_args()
    if (args.side==256 and not args.native_only) or (args.native_only and args.side<128):
        parser.error("GPU native runs support 128 or 256, mesh CPU runs support 32, 64 or 128")
    if args.chains<3 or args.kept<2 or args.burn<0 or args.stride<1 or args.workers<1:
        parser.error("invalid run")
    RAW.mkdir(exist_ok=True,parents=True)
    unit,files=calibration(args.side)
    with ThreadPoolExecutor(args.workers) as pool:
        data=list(pool.map(lambda i:run(args.side,i,args.burn,args.kept,args.stride,unit,args.native_only),range(args.chains)))
    chains=[d[0] for d in data]
    central=samples(chains)
    leave=[samples(chains[:i]+chains[i+1:]) for i in range(len(chains))]
    se={k:math.sqrt(len(chains)-1)*pstdev(d[k] for d in leave) for k in central}
    result=dict(side=args.side,t=1,u=2,unit=unit,calibration_files=files,
                kept=args.kept,burn=args.burn,stride=args.stride,records=[d[3] for d in data],
                central=central,chain_se=se,halves=[samples([d[j] for d in data]) for j in (1,2)])
    result["native_only"]=args.native_only
    if not args.native_only:
        result.update(grid_spacing=8,leaf=8)
    label="native-" if args.native_only else ""
    out=OUTPUT/f"seam-grid-mode-{label}{args.side}-{args.chains}-{args.kept}.json"
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(args.side,[(k,round(v,7),round(se[k],7)) for k,v in central.items()],flush=True)


if __name__=="__main__":
    main()

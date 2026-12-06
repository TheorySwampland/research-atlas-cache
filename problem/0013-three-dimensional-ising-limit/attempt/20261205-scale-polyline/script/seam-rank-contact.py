"""Couple every central-seam prefix to its full native rank measurement."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean, pstdev
import subprocess

OUTPUT = Path(__file__).resolve().parent.parent / "output"
RAW = OUTPUT / "raw" / "seam-rank-contact"


def measure(side, count, kept, collect):
    baseline_file = OUTPUT / f"seam-replica-cut-ranks-{side}-8-512.json"
    baseline = json.loads(baseline_file.read_text())
    chains = []
    records = []
    for i in range(count):
        source = baseline["records"][i]
        file = RAW / f"{side}-{i}-{kept}.csv"
        if not file.exists():
            if not collect:
                raise FileNotFoundError(file)
            subprocess.run([RAW / "sample", str(side), *map(str, source["seeds"]), str(kept),
                            source["start"], str(baseline["frozen_unit"]), file], check=True)
        ref_path = OUTPUT / source["file"]
        if hashlib.sha256(ref_path.read_bytes()).hexdigest() != source["sha256"]:
            raise ValueError(f"native data changed at {ref_path}")
        with ref_path.open() as f:
            ref = list(csv.DictReader(f))[:kept]
        with file.open() as f:
            samples = list(csv.DictReader(f))
        if len(samples) != 13*kept or len(ref) != kept:
            raise ValueError(f"incomplete chain {file}")
        groups = {}
        for j, row in enumerate(samples):
            k = int(row["report"])
            if k != j//13 or max(abs(float(row[a])-float(ref[k][b]))
                                  for a,b in (("full1","largest"),("full2","second"))) > 2e-12:
                raise ValueError(f"unmatched rank replay {file} at {k}")
            budget = int(row["budget"])
            queried, pairs = int(row["queried"]), int(row["pairs"])
            if queried != (min(-budget,pairs) if budget<0 else (budget*pairs+63)//64):
                raise ValueError("invalid reveal count")
            row = {key:float(value) for key,value in row.items()}
            row["fraction"] = queried/pairs if pairs else 0.
            row["loss"] = row["full_score"] - row["lower"]
            groups.setdefault(budget, []).append(row)
        if len(groups)!=13 or any(len(v)!=kept for v in groups.values()):
            raise ValueError("missing budget")
        variance = fmean(float(r["variance"]) for r in ref)
        chains.append((groups,variance))
        records.append(dict(file=str(file.relative_to(OUTPUT)), sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
                            paired=str(ref_path.relative_to(OUTPUT)), paired_sha256=source["sha256"]))

    def summary(data):
        normalization = 16/(3*fmean(v for _,v in data)**2)
        answer = {}
        for budget in data[0][0]:
            out = {key:fmean(fmean(r[key] for r in g[budget]) for g,_ in data)
                   for key in ("pairs","queried","fraction","lo","hi","second","lower","full_score","loss")}
            for key in ("lower","full_score","loss"):
                out["native_"+key] = normalization*out[key]
            answer[budget] = out
        return answer

    central = summary(chains)
    leaves = [summary(chains[:i]+chains[i+1:]) for i in range(count)]
    se = {k:{key:math.sqrt(count-1)*pstdev(leaf[k][key] for leaf in leaves) for key in values}
          for k,values in central.items()}
    report = dict(side=side,kept=kept,chains=count,unit=baseline["frozen_unit"],
                  native_source=baseline_file.name,records=records,beta=0.221654626,burn=1024,stride=8,
                  priority="left mass x right mass x (1-exp(-4 beta k)), fixed before the first reveal",
                  budget="negative denotes absolute pair count, nonnegative denotes fraction /64",
                  central=central,chain_se=se)
    (OUTPUT / f"seam-rank-contact-{side}-{count}-{kept}.json").write_text(json.dumps(report,indent=2)+"\n")
    for k,c in central.items():
        print(side,k,round(c["fraction"],4),round(c["native_lower"],6),round(se[k]["native_lower"],6),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sides",type=int,nargs="+",choices=(16,32),default=(16,32))
    ap.add_argument("--chains",type=int,default=8,choices=range(3,9))
    ap.add_argument("--kept",type=int,default=256,choices=range(1,513))
    ap.add_argument("--collect",action="store_true")
    args=ap.parse_args()
    RAW.mkdir(exist_ok=True,parents=True)
    for side in args.sides:
        measure(side,args.chains,args.kept,args.collect)

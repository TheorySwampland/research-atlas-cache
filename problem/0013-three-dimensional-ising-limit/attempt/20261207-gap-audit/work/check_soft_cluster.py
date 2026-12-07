"""Estimate bounded one-cluster certificates and reproduce the untruncated sign test."""
import csv
import math
from pathlib import Path
import sys


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def estimate(rows):
    def total(col):
        return sum(float(row[col]) for row in rows)
    t2=4/float(rows[0]["pilot"])
    nw=total("W")
    shift=t2*(total("Wcross")/nw-total("G")/total("sweeps"))
    columns=("L","largest","heavy","hit","count","cap1","cap2","cap4","cap8")
    values=[total(col)/nw for col in columns]
    return [shift,*[value if col in ("hit","count") else value-shift
                    for col,value in zip(columns,values)]]


def summarize(rows):
    print("W shift all-net largest-net heavy-net hit count cap1-net cap2-net cap4-net cap8-net")
    for width in sorted({int(row["width"]) for row in rows}):
        group=[row for row in rows if int(row["width"])==width]
        n=len(group)
        if n<2: continue
        loo=[estimate(group[:i]+group[i+1:]) for i in range(n)]
        out=[]
        for v,col in zip(estimate(group),zip(*loo)):
            avg=sum(col)/n
            err=math.sqrt((n-1)/n*sum((x-avg)**2 for x in col))
            out.append(f"{v:.6f}({err:.6f})")
        print(width,*out)


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"output"/"soft-cluster-chain.tsv"
    rows=read(path)
    main_file=path.with_name("soft-cell-chain.tsv")
    if main_file.is_file():
        ref={(r["width"],r["chain"]):r for r in read(main_file) if float(r["dose"])==2}
        for r in rows:
            q=ref[r["width"],r["chain"]]
            for key,other in (("W","MX"),("G","G"),("Wcross","Wcross"),("L","Wloss")):
                assert math.isclose(float(r[key]),float(q[other]),rel_tol=2e-13), (r["width"],r["chain"],key)
    summarize(rows)

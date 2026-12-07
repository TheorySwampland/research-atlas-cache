"""Combine independent-chain thinning batches and retain the larger jackknife error."""
import csv
from pathlib import Path
from math import sqrt
from collections import defaultdict

def ratios(rows):
    totals=[sum(float(row[k]) for row in rows) for k in ("qx","split_light","split_heavy")]
    return [value/totals[0] for value in totals[1:]]

def jackknife(rows, labels):
    groups=sorted({labels(row) for row in rows})
    sample=[ratios([row for row in rows if labels(row)!=group]) for group in groups]
    n=len(sample)
    return [sqrt((n-1)/n*sum((x[j]-sum(y[j] for y in sample)/n)**2 for x in sample)) for j in range(2)]

def main():
    path=Path(__file__).resolve().parents[1]/"output"/"thinning-batch.tsv"
    widths=defaultdict(list)
    with path.open() as f:
        for row in csv.DictReader(f,delimiter="\t"):
            widths[int(row["W"])].append(row)
    for width,rows in sorted(widths.items()):
        blocks=jackknife(rows,lambda r:(r["chain"],r["batch"]))
        chains=jackknife(rows,lambda r:r["chain"])
        print(width,*[f"{a:.5f}({max(b,c):.5f})" for a,b,c in zip(ratios(rows),blocks,chains)])

if __name__=="__main__":
    main()

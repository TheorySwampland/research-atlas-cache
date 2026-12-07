"""Read numerator sums, then print raw-weight ratios and delete-one-whole-chain errors."""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

def main(path):
    with open(path, newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    data=defaultdict(list)
    for row in rows:data[int(row['width'])].append({k:float(v) for k,v in row.items()})
    for w,group in sorted(data.items()):
        def describe(field):
            total=sum(r[field] for r in group);weight=sum(r['weight'] for r in group)
            leave=[(total-r[field])/(weight-r['weight']) for r in group]
            mean=sum(leave)/len(leave)
            error=math.sqrt((len(leave)-1)/len(leave)*sum((v-mean)**2 for v in leave))
            return f'{total/weight:.5f}({error:.5f})'
        columns=[i for i in group[0] if i not in ('width','chain','warm','samples','weight','weight2')]
        print(w,' '.join(f'{c}={describe(c)}' for c in columns))
if __name__=='__main__':main(Path(sys.argv[1]))

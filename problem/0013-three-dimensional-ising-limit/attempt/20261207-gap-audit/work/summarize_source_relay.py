"""Ratios of original magnetic sums and paired delete-one-chain standard errors."""
import sys
from math import sqrt
from pathlib import Path
from statistics import mean

labels = ("complete", "compulsory", "direct_free", "one_relay", "more_relays", "free_bulk", "bulk", "detour_one", "detour_two")

def read(path):
    return [list(map(float, line.split())) for line in Path(path).read_text().splitlines()
            if line.strip() and not line.startswith("#")]

def ratios(rows):
    mass = sum(row[4] for row in rows)
    return [sum(row[i] for row in rows) / mass for i in range(5, 14)]

if __name__ == "__main__":
    rows = read(sys.argv[1])
    for width in sorted({int(r[0]) for r in rows}):
        group = [r for r in rows if r[0] == width]
        n = len(group)
        assert n > 1 and len({r[1] for r in group}) == n and len({r[3] for r in group}) == 1
        point = ratios(group)
        assert abs(point[0] - sum(point[1:5])) < 1e-12
        leave = [ratios(group[:i]+group[i+1:]) for i in range(n)]
        for label, value, estimates in zip(labels, point, zip(*leave)):
            error = sqrt((n-1)/n * sum((x-mean(estimates))**2 for x in estimates))
            print(f"{width}\t{label}\t{value:.6f}\t{error:.6f}")

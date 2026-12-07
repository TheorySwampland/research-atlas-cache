"""Compare one actual P75 root crossing against the free child's native tail."""

import csv
import gzip
import math
from pathlib import Path
from statistics import mean, stdev


HERE = Path(__file__).resolve().parent
RAW = HERE.parents[1] / "20261205-scale-polyline" / "output" / "raw" / "fk-parent-fraction-deep"


def native(side, chain, threshold):
    values = []
    with (RAW / f"free-{side}-{chain}.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        first = next(rows).index("native_a1")
        for row in rows:
            masses = [int(v) for v in row[first:first+256]]
            if masses[-1] >= threshold:
                raise ValueError("native archive does not cover the chosen threshold")
            values.append(sum(mass for mass in masses if mass >= threshold) / side**3)
    return mean(values)


def root(side, chain, field):
    with gzip.open(HERE / "data" / "fractional" / f"free-{side}-{chain}.csv.gz", "rt", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if int(row["width"]) == side]
    if len(rows) != 32:
        raise ValueError("wrong root prefix length")
    return tuple(mean(float(row[f"{field}_{key}"]) for row in rows) / side**3 for key in ("before", "lower"))


def value_se(xs):
    return mean(xs), stdev(xs) / math.sqrt(len(xs))


def table():
    for side in (64, 128):
        for field, m in (("cross_1p5", math.isqrt(side**3 - 1) + 1), ("cross_2", side**2)):
            roots = [root(side, c, field) for c in range(4)]
            inside, gain = zip(*roots)
            target = [native(side // 2, c, m) for c in range(4)]
            base, base_err = value_se(target)
            charged, err = value_se([a + b for a, b in roots])
            corrected, corrected_err = charged - base, math.hypot(err, base_err)
            print(f"L={side} m={m} inside={mean(inside):.7f} root={mean(gain):.7f} "
                  f"free_child={base:.7f} credit={corrected:.7f} +/- {corrected_err:.7f}")


if __name__ == "__main__":
    table()

"""Estimate free-cube moment and first-crossing increments from native exterior contacts."""

import argparse
import csv
import gzip
import math
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
EXTERIOR = runpy.run_path(str(HERE / "exterior.py"))
DATA = EXTERIOR["DATA"]
SIDES = (32, 64, 128)
CHAINS = range(4)
KEPT = 32


def summary(side):
    with gzip.open(DATA / f"charge-{side}.csv.gz", "rt", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expected = {(s, l, r, d) for s in range(KEPT) for l in CHAINS for r in CHAINS if l != r for d in range(3)}
    seen = set()
    counts = {}
    for row in rows:
        key = tuple(int(row[f]) for f in ("sample", "left_chain", "right_chain", "axis"))
        if key in seen or not (float(row["quarter"]) > 0 and 0 <= float(row["crossing"]) <= 2 * side**3):
            raise ValueError(f"invalid or duplicate pair record {key}")
        seen.add(key)
        cell = key[1:]
        counts[cell] = counts.get(cell, 0) + int(row["heavy_mass_product"])
    if seen != expected:
        raise ValueError("missing independent exterior pairs")
    with gzip.open(DATA / f"tile-{side}.csv.gz", "rt", newline="") as stream:
        archive = {}
        for row in csv.DictReader(stream):
            if row["graph"] == "native" and row["tile"] == "1":
                cell = tuple(int(row[f]) for f in ("left_chain", "right_chain", "axis"))
                archive[cell] = archive.get(cell, 0) + int(row["event"])
    if archive != counts:
        raise ValueError("aligned mass products differ from original exterior archive")
    for field in ("quarter", "crossing"):
        def estimate(group):
            return mean(float(r[field]) for r in rows if int(r["left_chain"]) in group
                        and int(r["right_chain"]) in group) / (2 * side**3)
        point = estimate(CHAINS)
        deleted = [estimate(set(CHAINS) - {c}) for c in CHAINS]
        stderr = math.sqrt(0.75 * sum((x - mean(deleted))**2 for x in deleted))
        print(f"child {side} {field} {point:.9f} +/- {stderr:.9f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summarize-only", action="store_true")
    args = parser.parse_args()
    if args.summarize_only:
        for side in SIDES:
            summary(side)
        return
    with TemporaryDirectory(prefix="ising-independent-face-") as dest, ThreadPoolExecutor(8) as workers:
        directory = Path(dest)
        binary = EXTERIOR["build"](directory)
        futures = {(side, c): workers.submit(EXTERIOR["capture"], binary, directory, side, c, KEPT)
                   for side in SIDES for c in CHAINS}
        for side in SIDES:
            traces = [futures[side, c].result()[0] for c in CHAINS]
            raw = directory / f"charge-{side}.csv"
            subprocess.run([binary, "charge", str(side), str(KEPT), raw, *traces], check=True)
            EXTERIOR["PREVIOUS"]["compress"](raw, DATA / f"{raw.name}.gz")
            summary(side)


if __name__ == "__main__":
    main()

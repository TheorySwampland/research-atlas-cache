"""Measure finite alternating balls on aligned exteriors of independent free FK boxes."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import json
import math
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
EXTERIOR = runpy.run_path(str(HERE / "exterior.py"))
RANK = runpy.run_path(str(HERE / "seed-bridge-rank.py"))
SIDES = (32, 64, 128)
CHAINS = tuple(range(4))
FRAMES = 32
FIELDS = ("side", "sample", "left", "right", "axis", "d0", "d1", "d2", "d3", "d4", "d5", "priced")
ARCHIVE = HERE / "free-face-ball-rows.csv.gz"


def summarize(rows):
    cases = {(s, i, l, r, a) for s in SIDES for i in range(FRAMES)
             for l in CHAINS for r in CHAINS if l != r for a in range(3)}
    keys = [tuple(int(row[k]) for k in FIELDS[:5]) for row in rows]
    if len(keys) != len(cases) or set(keys) != cases:
        raise ValueError("incomplete independent exterior trial set")
    data = {}
    for key, row in zip(keys, rows, strict=True):
        side, _, left, right, _ = key
        layers = [int(row[n]) for n in FIELDS[5:-1]]
        priced = float(row["priced"])
        if layers != sorted(layers) or not (1 <= layers[0] <= priced <= side**2 + 1e-8
                                               and layers[-1] <= side**2):
            raise ValueError(f"invalid crossing count at {key}")
        sample = data.setdefault((side, left, right), [])
        sample.append((*layers, priced))

    def metric(s, chains, j, read):
        return mean(read(v[j]) for left in chains for right in chains if left != right
                    for v in data[s, left, right])
    sizes, slopes = {}, {}
    for s in SIDES:
        sizes[s] = {}
        for j, name in enumerate(FIELDS[5:]):
            sizes[s][name] = {
                "mean": RANK["jackknife"]((s,), lambda g: metric(s, g[s], j, float)),
                "mean_log2": RANK["jackknife"]((s,), lambda g: metric(s, g[s], j, math.log2)),
                "fraction_face_power": RANK["jackknife"](
                    (s,), lambda g: metric(s, g[s], j, lambda x: x**3 >= s**4)
                ),
            }
    for lo, hi in ((32,64), (64,128), (32,128)):
        slopes[f"{lo}_to_{hi}"] = {
            name: RANK["jackknife"](
                (lo, hi), lambda g: (metric(hi, g[hi], j, math.log2) - metric(lo, g[lo], j, math.log2))
                                     / math.log2(hi / lo)
            ) for j, name in enumerate(FIELDS[5:])
        }
    return {"sizes": sizes, "finite_log_slopes": slopes}


def replay(jobs):
    rows = []
    with TemporaryDirectory(prefix="free-face-ball-") as tmp:
        directory = Path(tmp)
        binary = EXTERIOR["build"](directory)
        with ThreadPoolExecutor(jobs) as pool:
            work = {(side, c): pool.submit(EXTERIOR["capture"], binary, directory, side, c, FRAMES)
                    for side in reversed(SIDES) for c in CHAINS}
            for side in SIDES:
                traces = [work[side, c].result()[0] for c in CHAINS]
                raw = directory / f"ball-{side}.csv"
                subprocess.run([binary, "ball", str(side), str(FRAMES), raw, *traces], check=True)
                with raw.open(newline="") as f:
                    rows.extend(csv.DictReader(f))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--summarize", action="store_true")
    args = parser.parse_args()
    if args.summarize:
        with gzip.open(ARCHIVE, "rt") as f:
            print(json.dumps(summarize(list(csv.DictReader(f))), indent=2))
        return
    rows = replay(args.jobs)
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "free-face-ball-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

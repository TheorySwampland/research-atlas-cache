"""Replay the maximum central-plane trace and compare frame-uniform crossing witnesses."""

import argparse
import csv
import gzip
import json
import math
import runpy
from collections import Counter
from pathlib import Path
from statistics import mean, median
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS = STOPPED["SIZES"], STOPPED["CHAINS"]
jackknife = STOPPED["RANK"]["jackknife"]
ID = ("L", "chain", "sample")
COLUMNS = (*ID, "known", "tree", "native")
ARCHIVE = HERE / "face-maximum-rows.csv.gz"


def key(row):
    return tuple(int(row[name]) for name in ID)


def decode(columns, size):
    known, tree, native = int(columns[0]), float(columns[1]), int(columns[2])
    if not (1 <= known <= native <= size**2 and known - 1e-8 <= tree <= size**2 + 1e-8):
        raise ValueError("impossible maximum plane trace")
    return {"known": known, "tree": tree, "native": native}


def parse_extra(row, columns):
    if len(columns) != 3:
        raise ValueError("missing maximum plane trace")
    row.update(decode(columns, row["L"]))


def read_rows():
    with gzip.open(ARCHIVE, "rt") as stream:
        return [dict(zip(ID, key(r), strict=True)) | decode([r[n] for n in COLUMNS[3:]], int(r["L"]))
                for r in csv.DictReader(stream)]


def summarize(rows):
    records = {key(r): {name: r[name] for name in COLUMNS[3:]} |
               {"remote_trace": 0, "open": 0, "fixed_open": 0} for r in rows}
    frame_ids = {(L, c, i) for L in SIZES for c in CHAINS for i in range(STOPPED["FRAMES"])}
    if len(rows) != len(frame_ids) or records.keys() != frame_ids:
        raise ValueError("incomplete frame manifest")
    weights = Counter()
    with gzip.open(HERE / "frontier-stopped-face-hist-rows.csv.gz", "rt") as stream:
        for r in csv.DictReader(stream):
            k = key(r)
            trial = records[k]
            trace, opened = int(r["c"]), int(r["n"])
            if not 1 <= opened <= trace <= trial["native"]:
                raise ValueError(f"remote cluster larger than the native maximum at {k}")
            trial["remote_trace"] = max(trial["remote_trace"], trace)
            trial["open"] = max(trial["open"], opened)
            if int(r["axis"]) == 0 and int(r["direction"]) == 1:
                trial["fixed_open"] = max(trial["fixed_open"], opened)
            weights[k] += int(r["weight"])
    with gzip.open(HERE / "frontier-stopped-face-rows.csv.gz", "rt") as stream:
        check = {key(r): int(r["native"]) for r in csv.DictReader(stream)}
    if check.keys() != frame_ids or any(weights[k] != check[k] for k in frame_ids):
        raise ValueError("histogram disagrees with native frame weights")

    def values(L, chains, metric):
        return [records[L, c, i][metric] for c in chains for i in range(STOPPED["FRAMES"])]

    def log_size(L, chains, metric):
        return mean(math.log2(max(1., x)) for x in values(L, chains, metric))

    sizes, slopes = {}, {}
    for L in SIZES:
        s = L // 4
        sizes[L] = {}
        for metric in ("known", "tree", "native", "remote_trace", "open", "fixed_open"):
            sample = values(L, CHAINS, metric)
            # For integer observations the cubed comparison is exact, also at s=64.
            def count(chains, length=s):
                return sum(x**3 >= length**4 for x in values(L, chains, metric))
            sizes[L][metric] = {
                "mean": jackknife((L,), lambda g: mean(values(L, g[L], metric))),
                "median": median(sample),
                "mean_log2": jackknife((L,), lambda g: log_size(L, g[L], metric)),
                "count_4_over_3": count(CHAINS),
                "counts_by_chain": [count((c,)) for c in CHAINS],
                "count_full_side_4_over_3": count(CHAINS, L),
                "full_side_counts_by_chain": [count((c,), L) for c in CHAINS],
                "fraction_4_over_3": jackknife(
                    (L,), lambda g: count(g[L]) / (STOPPED["FRAMES"] * len(g[L]))
                ),
                "zeros": sample.count(0),
            }

    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        slopes[f"{lo // 4}_to_{hi // 4}"] = {
            m: jackknife(
                (lo, hi),
                lambda g: (log_size(hi, g[hi], m) - log_size(lo, g[lo], m)) / math.log2(hi / lo)
            ) for m in sizes[lo]
        }
    return {"sizes": sizes, "effective_log_slopes": slopes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--summarize", action="store_true", help="use the archived observations")
    args = parser.parse_args()
    if args.summarize:
        rows = read_rows()
    else:
        with TemporaryDirectory(prefix="face-maximum-") as temp:
            directory = Path(temp)
            rows = STOPPED["collect"](directory, args.jobs, STOPPED["build"](directory),
                                      ("--face-maximum",), parse_extra)
        STOPPED["verify_original"](rows)
    result = summarize(rows)
    if args.summarize:
        print(json.dumps(result, indent=2))
        return
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "face-maximum-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

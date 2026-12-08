"""Compare face concentration along frozen balls and the two native contractions."""

import argparse
import csv
import gzip
import json
import runpy
from collections import defaultdict
from pathlib import Path
from statistics import mean, median
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
THICK = runpy.run_path(str(HERE / "frontier-stopped-face-thick.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
SCALES = {64: (8,), 128: (8, 16), 256: (16,)}
IDENTITY = ("L", "s", "chain", "sample")
PARTITIONS = ("leaf", "known", "native", "known_far", "native_far")
STAGES = (*(f"potential_{i}" for i in range(4)), *(f"open_{i}" for i in range(4)), *PARTITIONS)
MEASURES = ("sites", "thick", "slice")
COLUMNS = (*IDENTITY, "r", "b", "stage", *MEASURES)
DIFFERENCES = {
    "from_open_ball": ("open_3", "open_0"),
    "to_known_from_open_ball": ("known", "open_3"),
    "to_native_from_known": ("native", "known"),
    "potential_over_open": ("potential_3", "open_3"),
    "to_native_from_known_far": ("native_far", "known_far"),
}


def parse_stages(row, cols):
    L, s = row["L"], row["s"]
    if len(cols) != len(SCALES[L]) * len(STAGES) * len(MEASURES):
        raise ValueError("incomplete face stage observer record")
    values = iter(map(int, cols))
    records = []
    for r in SCALES[L]:
        minimum = THICK["tile_min_mass"](r)
        b = L // r
        for stage in STAGES:
            sites, thick, slice_sites = (next(values) for _ in MEASURES)
            if (
                not 0 <= sites <= L**2 or not 0 <= thick <= b**2 or not minimum * thick <= sites
                or not 0 <= slice_sites <= min(s**2, sites) or sites > 16 * slice_sites
            ):
                raise ValueError(f"face stage exceeds physical area at {tuple(row[k] for k in IDENTITY)}")
            records.append(dict(r=r, b=b, stage=stage, sites=sites, thick=thick, slice=slice_sites))
    row["stages"] = records


def check_archives(frames):
    def key(row):
        return tuple(int(row[k]) for k in ("L", "chain", "sample"))

    def read(filename):
        with gzip.open(HERE / filename, "rt") as stream:
            return list(csv.DictReader(stream))

    maximum = {key(r): (int(r["known"]), int(r["native"])) for r in read("face-maximum-rows.csv.gz")}
    thick = {(key(r), int(r["r"])): int(r["tiles"]) for r in read("frontier-stopped-face-thick-rows.csv.gz")}
    answer = []
    for frame in frames:
        ident = key(frame)
        for row in frame["stages"]:
            stage = row["stage"]
            if stage in ("known", "native") and row["sites"] != maximum[ident][stage == "native"]:
                raise ValueError(f"face trace disagrees with the old maximum observer at {ident} {stage}")
            if stage == "native_far" and (
                row["sites"] != thick[ident, 1] or row["thick"] != thick[ident, row["r"]]
            ):
                raise ValueError(f"far face trace disagrees with the old thick observer at {ident}")
            answer.append({k: frame[k] for k in IDENTITY} | row)
    return answer


def summarize(rows):
    groups = defaultdict(dict)
    for row in rows:
        group = groups[row["L"], row["r"], row["stage"]]
        identity = row["chain"], row["sample"]
        if identity in group:
            raise ValueError("duplicate face stage row")
        group[identity] = row

    def pool(L, by_frame, read):
        by_chain = {c: [] for c in CHAINS}
        for (c, i), v in by_frame.items():
            by_chain[c].append(v)
        if any(len(v) != STOPPED["FRAMES"] for v in by_chain.values()):
            raise ValueError(f"incomplete stage archive at L={L}")
        return RANK["jackknife"]((L,), lambda g: read([v for c in g[L] for v in by_chain[c]]))

    def ratio_info(L, values, side):
        normalizer = side**(4 / 3)
        result = {"normalizer": normalizer, "mean_ratio": pool(L, values, lambda v: mean(v) / normalizer)}
        for k in (1, 2):
            hits = {identity: (k * value)**3 >= side**4 for identity, value in values.items()}
            result[k] = {
                "count": sum(hits.values()),
                "fraction": pool(L, hits, mean),
                "chain_counts": {c: sum(hit for (g, j), hit in hits.items() if g == c) for c in CHAINS},
            }
        return result

    answer = {}
    for L in SIZES:
        scales = {}
        for r in SCALES[L]:
            stages = {}
            sides = {"sites": {"L": L, "s": L // 4}, "thick": {"b": L // r}, "slice": {"s": L // 4}}
            for stage in STAGES:
                frames = groups[L, r, stage]
                metrics = {}
                for m in MEASURES:
                    values = {ident: row[m] for ident, row in frames.items()}
                    metrics[m] = {
                        "mean": pool(L, values, mean),
                        "median": pool(L, values, median),
                        "max": max(values.values()),
                        "thresholds": {name: ratio_info(L, values, side) for name, side in sides[m].items()},
                    }
                stages[stage] = metrics
            paired = {}
            for name, (end, start) in DIFFERENCES.items():
                upper, lower = groups[L, r, end], groups[L, r, start]
                paired[name] = {
                    m: pool(L, {k: upper[k][m] - lower[k][m] for k in upper}, mean) for m in MEASURES
                }
            scales[r] = {"b": L // r, "stages": stages, "paired_gain": paired}
        answer[L] = scales
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--replay-directory", type=Path, help="reuse existing face stage observer CSV")
    source.add_argument("--aggregate", type=Path, help="summarize a saved face stage aggregate")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            rows = [{k: (v if k == "stage" else int(v)) for k, v in row.items()} for row in csv.DictReader(stream)]
        print(json.dumps(summarize(rows), indent=2))
        return

    def collect(directory, binary=None):
        return STOPPED["collect"](directory, args.jobs, binary, ("--face-stages",), parse_stages)

    if args.replay_directory is not None:
        frames = collect(args.replay_directory)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-face-stages-") as temp:
            directory = Path(temp)
            frames = collect(directory, STOPPED["build"](directory))
    STOPPED["verify_original"](frames)
    rows = check_archives(frames)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-face-stages-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-face-stages-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

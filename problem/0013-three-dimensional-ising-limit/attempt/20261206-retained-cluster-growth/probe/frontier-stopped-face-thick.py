"""Count dense dyadic face tiles from the same native FK component."""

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
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
IDENTITY = ("L", "s", "chain", "sample")
MEASURES = ("tiles", "winner_face_mass", "fixed_tiles", "fixed_winner_face_mass")
COLUMNS = (*IDENTITY, "r", "b", "tile_min_mass", *MEASURES)


def tile_min_mass(r):
    return next(c for c in range(r, r**2 + 1) if c**4 >= r**5)


def parse_thick(row, cols):
    L = row["L"]
    width = len(MEASURES)
    if len(cols) != L.bit_length() * width:
        raise ValueError("incomplete thick tile observer record")
    levels = []
    for j in range(L.bit_length()):
        r = 1 << j
        b = L // r
        threshold = tile_min_mass(r)
        T, c, fixed, fixed_c = map(int, cols[j * width:(j + 1) * width])
        for tiles, m in ((T, c), (fixed, fixed_c)):
            if not 0 <= tiles <= b**2 or not threshold * tiles <= m <= L**2 or bool(tiles) != bool(m):
                raise ValueError(f"impossible tile record at {tuple(row[k] for k in IDENTITY)} r={r}")
        if (fixed, fixed_c) > (T, c):
            raise ValueError("fixed direction exceeds the six-direction maximum")
        levels.append(dict(zip(COLUMNS[len(IDENTITY):], (r, b, threshold, T, c, fixed, fixed_c), strict=True)))
    row["levels"] = levels


def check_archive(frames):
    def key(row):
        return tuple(int(row[k]) for k in IDENTITY)

    total = defaultdict(set)
    fixed = defaultdict(set)
    with gzip.open(HERE / "frontier-stopped-face-hist-rows.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            ident, c = key(row), int(row["c"])
            total[ident].add(c)
            if int(row["axis"]) == 0 and int(row["direction"]) == 1:
                fixed[ident].add(c)

    rows = []
    for frame in frames:
        ident = key(frame)
        maxima = (max(total[ident], default=0), max(fixed[ident], default=0))
        start, end = frame["levels"][0], frame["levels"][-1]
        for prefix, m, masses in zip(("", "fixed_"), maxima, (total[ident], fixed[ident]), strict=True):
            key_tiles, key_mass = prefix + "tiles", prefix + "winner_face_mass"
            if start[key_tiles] != m or start[key_mass] != m:
                raise ValueError(f"unit tile maximum disagrees with the old histogram at {ident}")
            hit = m >= end["tile_min_mass"]
            if end[key_tiles] != int(hit) or end[key_mass] != (m if hit else 0):
                raise ValueError(f"whole face disagrees with the old histogram at {ident}")
            if any(r[key_mass] and r[key_mass] not in masses for r in frame["levels"]):
                raise ValueError(f"winning face mass absent from the old histogram at {ident}")
        rows.extend({k: frame[k] for k in IDENTITY} | r for r in frame["levels"])
    return rows


def summarize(rows):
    by_scale = defaultdict(list)
    for row in rows:
        by_scale[row["L"], row["r"]].append(row)

    def scope(L, group, b, column):
        by_chain = {c: [r[column] for r in group if r["chain"] == c] for c in CHAINS}
        if any(len(v) != STOPPED["FRAMES"] for v in by_chain.values()):
            raise ValueError(f"incomplete thick tile archive at L={L}, b={b}")
        normalizer = b**(4 / 3)
        target = b**4

        def estimate(read):
            return RANK["jackknife"](
                (L,), lambda g: read([v for c in g[L] for v in by_chain[c]]),
            )

        def hits(values, factor):
            return sum((factor * T)**3 >= target for T in values)

        full = [v for c in CHAINS for v in by_chain[c]]
        return {
            "frames": len(full),
            "mean_ratio": estimate(lambda v: mean(v) / normalizer),
            "median_ratio": estimate(lambda v: median(v) / normalizer),
            "max_tiles": max(full),
            "hits": {
                factor: {
                    "count": hits(full, factor),
                    "fraction": estimate(lambda v: hits(v, factor) / len(v)),
                    "chain_counts": {c: hits(by_chain[c], factor) for c in CHAINS},
                }
                for factor in (1, 2)
            },
            "chain_mean_ratio": {c: mean(v) / normalizer for c, v in by_chain.items()},
        }

    result = {}
    for L in SIZES:
        scales = {}
        for j in range(L.bit_length()):
            r = 1 << j
            b = L // r
            group = by_scale[L, r]
            scales[r] = {
                "b": b,
                "tile_min_mass": tile_min_mass(r),
                "six_directions": scope(L, group, b, "tiles"),
                "fixed_x_positive": scope(L, group, b, "fixed_tiles"),
            }
        result[L] = scales
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--replay-directory", type=Path, help="reuse existing thick tile observer CSV")
    source.add_argument("--aggregate", type=Path, help="summarize a saved thick tile aggregate")
    args = parser.parse_args()

    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            rows = [{k: int(r[k]) for k in COLUMNS} for r in csv.DictReader(stream)]
        print(json.dumps(summarize(rows), indent=2))
        return

    def collect(directory, binary=None):
        return STOPPED["collect"](directory, args.jobs, binary, ("--face-thick",), parse_thick)

    if args.replay_directory is not None:
        frames = collect(args.replay_directory)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-face-thick-") as temp:
            directory = Path(temp)
            frames = collect(directory, STOPPED["build"](directory))
    STOPPED["verify_original"](frames)
    rows = check_archive(frames)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-face-thick-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-face-thick-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

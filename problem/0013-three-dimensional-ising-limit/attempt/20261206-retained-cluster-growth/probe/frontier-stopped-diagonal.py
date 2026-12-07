"""Attribute diagonal-window pair mass to native clusters on the archived frames."""

import argparse
import csv
import gzip
import json
import math
import runpy
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, FRAMES = (STOPPED[k] for k in ("SIZES", "CHAINS", "FRAMES"))
WINDOWS = ("center", "full", "distant")
CORNERS = (0, 3, 12, 15)
DISTANCES = ("distance_0", "distance_1", "distance_2", "distance_3", "distance_over_3")
FIELDS = (
    "total", "root", "seeded", "unseeded", "heaviest_cluster", "clusters",
    *DISTANCES, "root_sites_u", "root_sites_v", "known_sites_u", "known_sites_v",
)
IDENTITY = ("L", "s", "chain", "sample")
DERIVED = ("other_seeded", "known_root_product")
WEIGHTS = ("total", "root", "seeded", "unseeded", *DERIVED, "heaviest_cluster", *DISTANCES)


def leaf_distance(u, v):
    return sum(abs(u // step % 4 - v // step % 4) for step in (16, 4, 1))


CORNER_PAIRS = tuple((w, u, 63 - u) for u in CORNERS for w in ("center", "full"))
DISTANT_PAIRS = tuple(
    ("distant", u, v) for u, v in combinations(range(64), 2) if leaf_distance(u, v) >= 7
)


def parse_diagonal(row, cols):
    parse_windows(row, cols, CORNER_PAIRS + DISTANT_PAIRS)


def parse_windows(row, cols, layout):
    n = len(FIELDS)
    if len(cols) != len(layout) * n:
        raise ValueError("incomplete distant-window output")
    records = {}
    for index, (window, u, v) in enumerate(layout):
        r = dict(zip(FIELDS, map(int, cols[index*n:(index + 1)*n]), strict=True))
        side = row["s"] // 4 if window == "center" else row["s"]
        volume = side**3
        total, root = r["total"], r["root"]
        if (
            not 0 <= root <= r["seeded"] <= total <= volume**2
            or r["seeded"] + r["unseeded"] != total
            or any(r[k] < 0 for k in DISTANCES)
            or sum(r[k] for k in DISTANCES) != total
            or r["distance_0"] != root
            or not 0 <= r["clusters"] <= volume
            or (r["clusters"] > 0) != (total > 0)
            or not root <= r["heaviest_cluster"] <= total
            or r["heaviest_cluster"] * r["clusters"] < total
            or r["root_sites_u"] * r["root_sites_v"] != root
            or any(not 0 <= r[f"known_sites_{i}"] <= r[f"root_sites_{i}"] <= volume for i in ("u", "v"))
        ):
            identity = tuple(row[k] for k in IDENTITY)
            raise ValueError(f"inconsistent window pair at {identity}, leaves {u} and {v}")
        r["other_seeded"] = r["seeded"] - root
        r["known_root_product"] = r["known_sites_u"] * r["known_sites_v"]
        records[window, u, v] = {
            **{k: row[k] for k in IDENTITY}, "leaf_u": u, "leaf_v": v, "leaf_distance": leaf_distance(u, v),
            "window": window, "width": side, **r,
        }
    for u in CORNERS:
        v = 63 - u
        center, full = records["center", u, v], records["full", u, v]
        if any(center[k] > full[k] for k in FIELDS + DERIVED):
            raise ValueError("center window count exceeds full leaf")
        if (other := records.get(("distant", u, v))) and any(full[k] != other[k] for k in FIELDS):
            raise ValueError("distance-nine pair disagrees with the full diagonal leaf window")
    row["diagonal"] = list(records.values())


def by_chain_ratio(sums, numerator, denominator):
    """Use the same physical chain on both sides of a pooled ratio."""
    numer = sum(numerator(chain) for chain in sums.values())
    denom = sum(denominator(chain) for chain in sums.values())
    if denom == 0:
        return {"mean": None, "chain_se": None}
    drops = [
        (numer - numerator(chain)) / (denom - denominator(chain))
        for chain in sums.values()
        if denom > denominator(chain)
    ]
    if len(drops) < len(sums):
        return {"mean": numer / denom, "chain_se": None}
    variance = (len(sums) - 1) / len(sums) * sum((drop - mean(drops))**2 for drop in drops)
    return {"mean": numer / denom, "chain_se": math.sqrt(variance)}


def window_summary(rows):
    frame = defaultdict(int)
    chain = {c: defaultdict(int) for c in CHAINS}
    for r in rows:
        c = r["chain"]
        frame[c, r["sample"]] += r["total"]
        for key in WEIGHTS:
            chain[c][key] += r[key]
        chain[c]["site_pairs"] += r["width"]**6
    total = sum(frame.values())
    heaviest_chain = max(CHAINS, key=lambda c: chain[c]["total"])
    heaviest_frame = max(frame, key=frame.get)

    def weighted_share(numerator, denominator):
        return by_chain_ratio(chain, numerator, denominator)

    return {
        "weight": total,
        "nonzero_frames": sum(w > 0 for w in frame.values()),
        "nonzero_pairs": sum(r["total"] > 0 for r in rows),
        "heaviest_chain": {
            "chain": heaviest_chain,
            "weight": chain[heaviest_chain]["total"],
            "share": chain[heaviest_chain]["total"] / total,
        } if total else None,
        "heaviest_frame": {
            "chain": heaviest_frame[0], "sample": heaviest_frame[1],
            "weight": frame[heaviest_frame],
            "share": frame[heaviest_frame] / total,
        } if total else None,
        "connection_probability": weighted_share(lambda c: c["total"], lambda c: c["site_pairs"]),
        "shares": {
            k: weighted_share(lambda c: c[k], lambda c: c["total"]) for k in WEIGHTS if k != "total"
        },
        "distance_at_most": {
            k: weighted_share(lambda c: sum(c[d] for d in DISTANCES[:k+1]), lambda c: c["total"])
            for k in range(4)
        },
        "nonroot_distance_shares": {
            k: weighted_share(lambda c: c[k], lambda c: c["total"] - c["root"]) for k in DISTANCES[1:]
        },
        "chain_weights": {c: {k: chain[c][k] for k in WEIGHTS} for c in CHAINS},
    }


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--diagonal",), parse_diagonal)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing diagonal observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        frames = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-diagonal-") as temp:
            directory = Path(temp)
            frames = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](frames)
    rows = [r for frame in frames for r in frame["diagonal"]]
    result = {}
    for L in SIZES:
        groups = {w: [r for r in rows if (r["L"], r["window"]) == (L, w)] for w in WINDOWS}
        expected = {"center": len(CORNERS), "full": len(CORNERS), "distant": len(DISTANT_PAIRS)}
        if any(len(g) != len(CHAINS)*FRAMES*expected[w] for w, g in groups.items()):
            raise ValueError(f"missing diagonal pairs at L={L}")
        result[L] = {w: window_summary(g) for w, g in groups.items()}
        result[L]["by_leaf_distance"] = {
            d: window_summary([r for r in groups["distant"] if r["leaf_distance"] == d])
            for d in (7, 8, 9)
        }
    with gzip.open(HERE / "frontier-stopped-diagonal-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=IDENTITY + ("leaf_u", "leaf_v", "leaf_distance", "window", "width") + FIELDS + DERIVED
        )
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-diagonal-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

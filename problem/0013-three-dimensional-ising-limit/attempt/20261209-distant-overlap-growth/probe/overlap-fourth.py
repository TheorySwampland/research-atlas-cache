"""Exact fourth masses and leading square masses of full-host joint labels."""

import argparse
import csv
import gzip
import json
import math
import runpy
import sys
from array import array
from collections import Counter, defaultdict
from contextlib import ExitStack
from heapq import nlargest
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = runpy.run_path(str(HERE / "seed-opposite.py"))
SIDES, CHAINS, FRAMES = (SOURCE[k] for k in ("SIDES", "CHAINS", "FRAMES"))
ID = SOURCE["ID"][:-1]  # The full joint partition is independent of the axis.
RANKS = (1, 4, 16, 64)
FIELDS = (*ID, "S", "M4", *(f"top{k}" for k in RANKS))
ROWS = HERE / "overlap-fourth-row.csv.gz"
RESULT = HERE / "overlap-fourth-result.json"


def prior():
    groups = defaultdict(list)
    for r in SOURCE["load"](SOURCE["ROWS"]):
        groups[tuple(int(r[k]) for k in ID)].append(r)
    result = {}
    for key, rr in groups.items():
        if sorted(int(r["axis"]) for r in rr) != [0, 1, 2]:
            raise ValueError("missing archived axes")
        values = {int(r["S"]) for r in rr}
        if len(values) != 1:
            raise ValueError("full-host S differs across axes")
        result[key] = values.pop(), sum(int(r["T"]) for r in rr)
    return result


def masses(a, b):
    # Every integer in the following calculations is an arbitrary-precision
    # Python int, in particular the fourth powers and their sum.
    n = Counter(zip(a, b)).values()
    lead = nlargest(RANKS[-1], n)
    return {
        "S": sum(m * m for m in n),
        "M4": sum(m**4 for m in n),
        **{f"top{k}": sum(m * m for m in lead[:k]) for k in RANKS},
    }


def read_core(stream, L):
    saved, w = min(64, L // 2), L // 4
    label_count = saved**3
    stream.seek(4 * label_count, 1)  # skip the intervening cropped partition
    labels = array("I")
    if labels.itemsize != 4:
        raise ValueError("archive requires four-byte unsigned integer labels")
    labels.fromfile(stream, label_count)
    if sys.byteorder != "little":
        labels.byteswap()  # Native archives were produced on a little-endian Mac.
    if max(labels) >= L**3:
        raise ValueError("out-of-range archived full label")
    if saved == w:
        return labels
    core = array("I")
    offset = (saved - w) // 2
    for x in range(offset, offset + w):
        for y in range(offset, offset + w):
            start = (x * saved + y) * saved + offset
            core.extend(labels[start : start + w])
    return core


def replay(directory):
    rows = []
    for L in SIDES:
        expected_bytes = FRAMES * 2 * min(64, L // 2) ** 3 * 4
        with ExitStack() as stack:
            streams = {}
            for c in CHAINS:
                p = directory / f"labels-{L}-{c}.bin"
                if p.stat().st_size != expected_bytes:
                    raise ValueError(f"archive size differs: {p}")
                streams[c] = stack.enter_context(p.open("rb"))
            for i in range(FRAMES):
                labels = {c: read_core(streams[c], L) for c in CHAINS}
                for a, b in combinations(CHAINS, 2):
                    rows.append(
                        dict(zip(ID, (L, i, a, b, L // 4)))
                        | masses(labels[a], labels[b])
                    )
        print(f"Read exact full-host joint masses for {L=}", flush=True)
    return rows


def validate(rows, old):
    keys = {tuple(r[k] for k in ID) for r in rows}
    expected = {
        (L, f, a, b, L // 4)
        for L in SIDES
        for f in range(FRAMES)
        for a, b in combinations(CHAINS, 2)
    }
    if keys != expected or keys != set(old) or len(rows) != len(keys):
        raise ValueError("missing or duplicate frame-pair record")
    for r in rows:
        S, _ = old[tuple(r[k] for k in ID)]
        m4, tops = r["M4"], [r[f"top{k}"] for k in RANKS]
        if not (
            r["S"] == S
            and r["w"] ** 3 <= S <= r["w"] ** 6
            and tops == sorted(tops)
            and 0 < tops[0] <= tops[-1] <= S
            and 0 < tops[0] ** 2 <= m4 <= S**2
            and all(t * t <= k * m4 for t, k in zip(tops, RANKS))
        ):
            raise ValueError(f"full-host S or moment inequality fails: {r}")


def metrics(rows, old):
    mean = {
        k: sum(r[k] for r in rows) / len(rows)
        for k in ("S", "M4", *(f"top{k}" for k in RANKS))
    }
    T_P = sum(old[tuple(r[k] for k in ID)][1] for r in rows) / (3 * len(rows))
    K4 = math.sqrt(mean["M4"]) / mean["S"]
    return mean | {
        "K4": K4,
        "T_P_over_S": T_P / mean["S"],
        "K4_over_T_P_over_S": math.sqrt(mean["M4"]) / T_P,
        **{f"top{k}_over_S": mean[f"top{k}"] / mean["S"] for k in RANKS},
    }


def summary(rows, old):
    out = {}
    for L in SIDES:
        rr = [r for r in rows if r["L"] == L]
        point = metrics(rr, old)
        dropped = [
            metrics([r for r in rr if c not in (r["left"], r["right"])], old)
            for c in CHAINS
        ]
        out[L] = {
            k: {
                "mean": v,
                "chain_se": math.sqrt(
                    0.75
                    * sum((d[k] - sum(e[k] for e in dropped) / 4) ** 2 for d in dropped)
                ),
            }
            for k, v in point.items()
        }
    return out


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--labels", type=Path)
    mode.add_argument("--aggregate", type=Path)
    args = p.parse_args()
    # An all-equal joint group can already exceed 64 bits at the largest W.
    n = 64**3
    test = masses([0] * n, [0] * n)
    assert test["M4"] == n**4 > 2**64 and test["S"] == test["top64"] == n**2
    old = prior()
    if args.aggregate:
        with gzip.open(args.aggregate, "rt") as f:
            rows = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]
    else:
        rows = replay(args.labels)
    validate(rows, old)
    if not args.aggregate:
        with gzip.open(ROWS, "wt", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    RESULT.write_text(
        json.dumps({"frames": FRAMES, "sizes": summary(rows, old)}, indent=2) + "\n"
    )
    print(f"All {len(rows)} axis-independent S values match all three archived axes.")


if __name__ == "__main__":
    main()

"""Replay matching frozen FK scans and estimate source-seed to opposite-window weight."""

import argparse
import csv
import gzip
import hashlib
import json
import math
import runpy
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
OLD = HERE.parent.parent / "20261206-retained-cluster-growth" / "probe"
ROWS = HERE / "seed-opposite-row.csv.gz"
RESULT = HERE / "seed-opposite-result.json"
CHAINS = tuple(range(4))
FRAMES = 32
SIDES = (64, 128, 256)
ID = ("L", "sample", "left", "right", "w", "axis")
FIELDS = (
    "S",
    "H",
    "K2",
    "T0",
    "Tparent",
    "T",
    "Tmax",
    "Tseed",
    "Tpicked",
    "Tsum",
    "Toracle",
    "Tfixed",
    "Tfixed_complete",
    "nonseedmax",
    "fixed",
    *(f"{k}{i}" for i in range(4) for k in ("child", "x", "rep", "U", "V")),
)


THRESHOLDS = (1, 2, 8, 32)
GATE_FIELDS = (
    "Nall",
    *(f"{k}{m}" for m in THRESHOLDS for k in ("G", "Gfull", "N")),
    "Gfix8",
    "xfix8",
    "Vfix8",
    "repfix8",
)


def seed(L, c, i):
    return int.from_bytes(
        hashlib.sha256(f"bulk-overlap/es/v1/{L}/{c}/{i}".encode()).digest()[:8], "big"
    )


def load(path):
    with gzip.open(path, "rt") as stream:
        return [dict(r) for r in csv.DictReader(stream)]


def replay(spins, labels, directory):
    beta = "0.221654626"
    old = runpy.run_path(str(OLD / "bulk-overlap.py"))
    binary = directory / "seed-opposite"
    subprocess.run(
        [
            "c++",
            "-std=c++20",
            "-O3",
            "-Wall",
            "-Wextra",
            "-Wpedantic",
            HERE / "seed-opposite.cpp",
            "-o",
            binary,
        ],
        check=True,
    )

    def one(L):
        files = []
        for c in CHAINS:
            spin = spins / f"spin-{L}-{c}.bin"
            label = labels / f"labels-{L}-{c}.bin"
            old["ENERGY"]["verify_capture"](spins, L, c, FRAMES)
            if label.stat().st_size != FRAMES * 2 * min(64, L // 2) ** 3 * 4:
                raise ValueError(f"retained label length mismatch {L, c}")
            files.extend((spin, label))
        path = directory / f"scan-{L}.csv"
        seeds = "".join(f"{seed(L, c, i)}\n" for i in range(FRAMES) for c in CHAINS)
        subprocess.run(
            [binary, str(L), str(FRAMES), beta, path, *files],
            input=seeds,
            text=True,
            check=True,
        )
        with path.open() as stream:
            rows = [
                {"L": L} | {k: int(v) for k, v in r.items()}
                for r in csv.DictReader(stream)
            ]
        print(
            f"Audited and replayed {L=}: {len(rows)} frame-pair-axis rows", flush=True
        )
        return rows

    with ThreadPoolExecutor(max_workers=3) as pool:
        return [r for batch in pool.map(one, SIDES) for r in batch]


def validate(rows):
    joint = {
        tuple(int(r[k]) for k in ID) + (r["scope"],): r
        for r in load(OLD / "overlap-window-pair-rows.csv.gz")
    }
    collar = {
        tuple(int(r[k]) for k in ID[:-1]): r
        for r in load(OLD / "overlap-collar-rows.csv.gz")
    }
    expected = {
        (L, i, a, b, L // 4, d)
        for L in SIDES
        for i in range(FRAMES)
        for a, b in combinations(CHAINS, 2)
        for d in range(3)
    }
    identities = {tuple(r[k] for k in ID) for r in rows}
    if identities != expected or len(rows) != len(expected):
        raise ValueError("incomplete frame-pair-axis replay")
    for r in rows:
        key = tuple(r[k] for k in ID)
        w, axis = r["w"], r["axis"]
        full = joint[key + ("full",)]
        crop = joint[key + ("cropped",)]
        old = collar[key[:-1]]
        if not (
            r["S"] == int(full["square"])
            and r["T0"] == int(full["total"])
            and r["Tparent"] == int(crop["total"])
            and r["H"] == int(old["union_square"])
            and r["K2"] == int(old["union_max_square"])
        ):
            raise ValueError(f"old archived observables disagree {key}")
        seeds = [(r[f"x{i}"], r[f"rep{i}"], r[f"V{i}"], r[f"U{i}"]) for i in range(4)]
        if not all(
            0 < x <= source <= w**3 // 4 and 0 <= y <= w**3 // 4
            for x, _, y, source in seeds
        ):
            raise ValueError(f"invalid source or completion mass {key}")
        if [r[f"child{i}"] for i in range(4)] != [
            i for i in range(8) if not (i >> (2 - axis)) & 1
        ]:
            raise ValueError(f"wrong left child geometry {key}")
        for i, (x, p, y, source) in enumerate(seeds):
            coords = (p // (w * w), p // w % w, p % w)
            child = (
                4 * (coords[0] >= w // 2)
                + 2 * (coords[1] >= w // 2)
                + (coords[2] >= w // 2)
            )
            if coords[axis] >= w // 4 or child != r[f"child{i}"]:
                raise ValueError(
                    f"representative is not in its clipped child source window {key}"
                )
        fixed = min(range(4), key=lambda i: (-seeds[i][0], seeds[i][1]))
        scores = [x * y for x, _, y, _ in seeds]
        if not (
            r["fixed"] == fixed
            and r["Tfixed"] == scores[fixed]
            and r["Toracle"] == max(scores)
            and r["Tsum"] == sum(scores)
            and r["Tfixed_complete"] == seeds[fixed][2] * seeds[fixed][3]
            and r["Tfixed"]
            <= r["Toracle"]
            <= r["Tsum"]
            <= r["Tseed"]
            <= r["T"]
            <= r["T0"]
        ):
            raise ValueError(f"rank or directed budget mismatch {key}")
        if "G1" in r:
            if not (
                r["G1"] == r["T"]
                and r["Gfull1"] == r["T0"]
                and 0 <= r["Nall"] <= w**3 // 4
            ):
                raise ValueError(f"gate d>=1 does not preserve all far pairs {key}")
            for prefix in ("G", "Gfull", "N"):
                values = [r[f"{prefix}{t}"] for t in THRESHOLDS]
                if not all(x >= y >= 0 for x, y in zip(values, values[1:])):
                    raise ValueError(f"gate quantities do not refine {key}")
            if not (
                r["N1"] <= r["Nall"]
                and all(r[f"G{m}"] <= r[f"Gfull{m}"] for m in THRESHOLDS)
                and r["Gfix8"] == r["xfix8"] * r["Vfix8"] <= r["G8"]
                and 0 <= r["xfix8"] <= seeds[fixed][0]
                and 0 <= r["Vfix8"] <= w**3 // 4
                and (r["xfix8"] == 0) == (r["N8"] == 0) == (r["repfix8"] == -1)
            ):
                raise ValueError(f"invalid selected or summed gate weight {key}")
            if r["xfix8"]:
                p = r["repfix8"]
                coords = (p // (w * w), p // w % w, p % w)
                if not (0 <= p < w**3 and coords[axis] < w // 4):
                    raise ValueError(f"gate representative outside U {key}")


def measurements(entries):
    def mean(key):
        return math.fsum(r[key] for r in entries) / len(entries)

    metrics = {k: mean(k) for k in FIELDS[:14]}
    S = metrics["S"]
    farther = {
        k: metrics[k]
        for k in (
            "T0",
            "Tparent",
            "T",
            "Tmax",
            "Tseed",
            "Tpicked",
            "Tsum",
            "Toracle",
            "Tfixed",
            "Tfixed_complete",
        )
    }
    metrics.update({k + "_over_S": v / S for k, v in farther.items()})
    metrics.update({k + "_over_T0": v / metrics["T0"] for k, v in farther.items()})
    losses = {
        "outside_union": metrics["T0"] - metrics["T"],
        "unrepresented": metrics["T"] - metrics["Tseed"],
        "unretained_source": metrics["Tseed"] - metrics["Tsum"],
        "other_seed": metrics["Tsum"] - metrics["Toracle"],
        "rank_switch": metrics["Toracle"] - metrics["Tfixed"],
    }
    metrics.update({k + "_over_S": v / S for k, v in losses.items()})
    metrics.update({k + "_over_T0": v / metrics["T0"] for k, v in losses.items()})
    metrics["fixed_x"] = math.fsum(r[f"x{r['fixed']}"] for r in entries) / len(entries)
    metrics["fixed_V"] = math.fsum(r[f"V{r['fixed']}"] for r in entries) / len(entries)
    metrics["fixed_V_size_weighted"] = metrics["Tfixed"] / metrics["fixed_x"]
    metrics["fixed_positive"] = sum(r["Tfixed"] > 0 for r in entries) / len(entries)
    metrics["oracle_positive"] = sum(r["Toracle"] > 0 for r in entries) / len(entries)
    metrics["rank_switch_probability"] = sum(
        r["Toracle"] > r["Tfixed"] for r in entries
    ) / len(entries)
    metrics["fixed_miss_given_far"] = sum(
        r["T"] > 0 and r["Tfixed"] == 0 for r in entries
    ) / sum(r["T"] > 0 for r in entries)
    if not math.isclose(
        sum(losses.values()) + metrics["Tfixed"], metrics["T0"], abs_tol=1e-9
    ):
        raise ValueError("loss decomposition does not telescope")
    if "G1" in entries[0]:
        metrics.update({k: mean(k) for k in GATE_FIELDS if k != "repfix8"})
        for m in THRESHOLDS:
            for prefix, denominator in (("G", "T"), ("Gfull", "T0")):
                k = f"{prefix}{m}"
                metrics[k + "_over_S"] = metrics[k] / S
                metrics[k + f"_over_{denominator}"] = metrics[k] / metrics[denominator]
                metrics[f"loss_{k}_over_S"] = (metrics[denominator] - metrics[k]) / S
            metrics[f"N{m}_over_Nall"] = metrics[f"N{m}"] / metrics["Nall"]
            count, weight = f"N{m}", f"G{m}"
            uniform = math.fsum(
                row[weight] / row[count] for row in entries if row[count]
            ) / len(entries)
            metrics[f"uniform{m}_over_S"] = uniform / S
            metrics[f"uniform{m}_over_T"] = uniform / metrics["T"]
            metrics[f"effective_count{m}"] = (
                metrics[weight] / uniform if uniform else 0.0
            )
        metrics["Gfix8_over_S"] = metrics["Gfix8"] / S
        metrics["Gfix8_positive"] = sum(r["Gfix8"] > 0 for r in entries) / len(entries)
        metrics["Gfix8_minus_Tfixed_over_S"] = (
            metrics["Gfix8"] - metrics["Tfixed"]
        ) / S
        metrics["Gfix8_reselected"] = sum(
            r["repfix8"] != r[f"rep{r['fixed']}"] for r in entries
        ) / len(entries)
    return metrics


def summarize(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[r["L"]].append(r)
    out = {}
    for L in SIDES:
        entries = groups[L]
        central = measurements(entries)
        dropped = [
            measurements([r for r in entries if c not in (r["left"], r["right"])])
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
            for k, v in central.items()
        }
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--spins", type=Path)
    p.add_argument("--labels", type=Path)
    p.add_argument("--aggregate", type=Path)
    args = p.parse_args()
    if args.aggregate:
        rows = [{k: int(v) for k, v in r.items()} for r in load(args.aggregate)]
    else:
        if not (args.spins and args.labels):
            p.error("supply both --spins and --labels, or --aggregate")
        with TemporaryDirectory(prefix="replay-", dir=HERE) as temporary:
            rows = replay(args.spins, args.labels, Path(temporary))
    validate(rows)
    if not args.aggregate:
        if ROWS.exists():
            prior = {tuple(int(r[k]) for k in ID): r for r in load(ROWS)}
            if len(prior) != len(rows) or not all(
                all(
                    r[k] == int(prior[tuple(r[f] for f in ID)][k])
                    for k in (*ID, *FIELDS)
                )
                for r in rows
            ):
                raise ValueError("new replay changes an archived primary integer field")
            print("All previous primary integer fields agree exactly.")
        with gzip.open(ROWS, "wt", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=(*ID, *FIELDS, *GATE_FIELDS))
            writer.writeheader()
            writer.writerows(rows)
    RESULT.write_text(
        json.dumps(
            {"beta": 0.221654626, "frames": FRAMES, "sizes": summarize(rows)}, indent=2
        )
        + "\n"
    )
    print(f"Matched old S, T0, Tparent, H, K2 in {len(rows)} frame-pair-axis rows.")


if __name__ == "__main__":
    main()

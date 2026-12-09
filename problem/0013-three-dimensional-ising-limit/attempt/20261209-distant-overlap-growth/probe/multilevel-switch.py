"""Measure signed switching debits in one nested W=64 core on the largest frozen host."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SOURCE = runpy.run_path(str(HERE / "seed-opposite.py"))
OLD = SOURCE["OLD"]
CHAINS = SOURCE["CHAINS"]
L, W, FRAMES = 256, 64, SOURCE["FRAMES"]
ID = SOURCE["ID"]
FIELDS = (
    *ID,
    "x",
    "rep",
    "v",
    "sumZ",
    "sumLost",
    "paid_root",
    "Zroot",
    "inherited",
    *(f"{k}{i}" for i in range(3) for k in ("z", "lost", "paid", "kept")),
)
ROWS = HERE / "multilevel-switch-row.csv.gz"
RESULT = HERE / "multilevel-switch-result.json"


def build(directory):
    binary = directory / "multilevel-switch"
    subprocess.run(
        [
            "c++",
            "-std=c++20",
            "-O3",
            "-Wall",
            "-Wextra",
            "-Wpedantic",
            HERE / "multilevel-switch.cpp",
            "-o",
            binary,
        ],
        check=True,
    )
    return binary


def prior():
    return {
        tuple(int(r[k]) for k in ID): {k: int(v) for k, v in r.items()}
        for r in SOURCE["load"](SOURCE["ROWS"])
        if int(r["L"]) == L
    }


def replay(spins, labels, directory):
    old = runpy.run_path(str(OLD / "bulk-overlap.py"))
    binary = build(directory)
    files = []
    for c in CHAINS:
        old["ENERGY"]["verify_capture"](spins, L, c, FRAMES)
        files.extend((spins / f"spin-{L}-{c}.bin", labels / f"labels-{L}-{c}.bin"))
    seeds = "".join(
        f"{SOURCE['seed'](L, c, i)}\n" for i in range(FRAMES) for c in CHAINS
    )
    out = directory / "rows.csv"
    subprocess.run(
        [binary, str(L), str(FRAMES), "0.221654626", out, *files],
        input=seeds,
        text=True,
        check=True,
    )
    with out.open() as stream:
        return [
            {"L": L} | {k: int(v) for k, v in r.items()} for r in csv.DictReader(stream)
        ]


def validate(rows, original):
    expected = {
        (L, i, a, b, W, d)
        for i in range(FRAMES)
        for a, b in combinations(CHAINS, 2)
        for d in range(3)
    }
    ids = {tuple(r[k] for k in ID) for r in rows}
    if ids != expected or ids != set(original) or len(rows) != len(ids):
        raise ValueError("incomplete same-host hierarchy")
    for r in rows:
        old = original[tuple(r[k] for k in ID)]
        j = old["fixed"]
        if not (
            r["x"] == old[f"x{j}"]
            and r["rep"] == old[f"rep{j}"]
            and r["v"] == old[f"V{j}"]
            and r["Zroot"] == old["Tfixed"]
        ):
            raise ValueError(
                f"root selection or actual score differs from previous probe: {r}"
            )
        if not (
            r["sumZ"] == r["paid_root"] + r["sumLost"]
            and r["paid_root"] == r["Zroot"] + r["inherited"]
            and r["sumZ"] == sum(r[f"z{i}"] for i in range(3))
            and r["sumLost"] == r["lost0"] + r["lost1"]
            and r["z0"] == r["Zroot"] == r["x"] * r["v"]
            and r["paid0"] == r["paid_root"]
            and r["paid0"] == r["z0"] + r["paid1"] - r["lost0"]
            and r["paid1"] == r["z1"] + r["paid2"] - r["lost1"]
            and r["paid2"] == r["z2"]
            and 0 <= r["kept0"] <= 8
            and 0 <= r["kept1"] <= 64
            and r["lost2"] == r["kept2"] == 0
        ):
            raise ValueError(f"hierarchical debit identity fails: {r}")


def measure(rows, original):
    S = math.fsum(original[tuple(r[k] for k in ID)]["S"] for r in rows)
    keys = (
        "sumZ",
        "sumLost",
        "paid_root",
        "Zroot",
        "inherited",
        *(f"{k}{i}" for i in range(3) for k in ("z", "lost", "paid")),
    )
    result = {k + "_over_S": math.fsum(r[k] for r in rows) / S for k in keys}
    for i in range(3):
        result[f"net{i}_over_S"] = result[f"z{i}_over_S"] - result[f"lost{i}_over_S"]
    for k in ("kept0", "kept1"):
        result[k] = math.fsum(r[k] for r in rows) / len(rows)
    result["paid_over_sumZ"] = result["paid_root_over_S"] / result["sumZ_over_S"]
    result["lost_over_sumZ"] = result["sumLost_over_S"] / result["sumZ_over_S"]
    result["root_zero_inherited_positive"] = sum(
        r["Zroot"] == 0 and r["inherited"] > 0 for r in rows
    ) / len(rows)
    result["inherited_positive"] = sum(r["inherited"] > 0 for r in rows) / len(rows)
    return result


def summary(rows, original):
    point = measure(rows, original)
    dropped = [
        measure([r for r in rows if c not in (r["left"], r["right"])], original)
        for c in CHAINS
    ]
    return {
        k: {
            "mean": v,
            "chain_se": math.sqrt(
                0.75
                * sum((d[k] - sum(e[k] for e in dropped) / 4) ** 2 for d in dropped)
            ),
        }
        for k, v in point.items()
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--spins", type=Path)
    parser.add_argument("--labels", type=Path)
    parser.add_argument("--aggregate", type=Path)
    args = parser.parse_args()
    original = prior()
    if args.aggregate:
        rows = [
            {k: int(v) for k, v in r.items()} for r in SOURCE["load"](args.aggregate)
        ]
    else:
        if not args.spins or not args.labels:
            parser.error("supply both --spins and --labels, or --aggregate")
        with TemporaryDirectory(prefix="multilevel-", dir=HERE) as tmp:
            rows = replay(args.spins, args.labels, Path(tmp))
    validate(rows, original)
    if not args.aggregate:
        with gzip.open(ROWS, "wt", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    RESULT.write_text(
        json.dumps(
            {
                "L": L,
                "w": W,
                "frames": FRAMES,
                "sizes": (64, 32, 16),
                "metrics": summary(rows, original),
            },
            indent=2,
        )
        + "\n"
    )
    print(
        f"All {len(rows)} nested root records match the old seed and telescope exactly."
    )


if __name__ == "__main__":
    main()

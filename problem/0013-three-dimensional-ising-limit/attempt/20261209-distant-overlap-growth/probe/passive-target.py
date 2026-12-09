"""Read passive target multiplicities for the archived predictable overlap seed."""

import argparse
import csv
import gzip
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
SOURCE = runpy.run_path(str(HERE / "seed-opposite.py"))
OLD = SOURCE["OLD"]
ID = SOURCE["ID"]
SIDES, CHAINS, FRAMES = SOURCE["SIDES"], SOURCE["CHAINS"], SOURCE["FRAMES"]
ROWS = HERE / "passive-target-row.csv.gz"
RESULT = HERE / "passive-target-result.json"
INTEGER = ("x", "rep", "actual", "target", "target_sites", "d1sum", "d2sum")
REAL = ("lower", "upper")
FIELDS = (*ID, *INTEGER, *REAL)


def build(directory):
    source = (OLD / "overlap-collar.cpp").read_text()
    marker = "private:\n    std::vector<std::uint8_t> mask;"
    if source.count(marker) != 1:
        raise ValueError("old collar mask accessor site changed")
    source = source.replace(
        marker, "    const auto &open_mask() const { return mask; }\n\n" + marker
    )
    (directory / "passive-collar.hpp").write_text(source)
    binary = directory / "passive-target"
    subprocess.run(
        [
            "c++",
            "-std=c++20",
            "-O3",
            "-Wall",
            "-Wextra",
            "-Wpedantic",
            "-I",
            directory,
            "-I",
            OLD,
            HERE / "passive-target.cpp",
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
    }


def decode(rows, L=None):
    return [
        {k: L if k == "L" and L is not None else int(r[k]) for k in (*ID, *INTEGER)}
        | {k: float(r[k]) for k in REAL}
        for r in rows
    ]


def replay(spins, labels, directory, original):
    old = runpy.run_path(str(OLD / "bulk-overlap.py"))
    binary = build(directory)
    beta = "0.221654626"

    def one(L):
        files = []
        for c in CHAINS:
            old["ENERGY"]["verify_capture"](spins, L, c, FRAMES)
            files.extend((spins / f"spin-{L}-{c}.bin", labels / f"labels-{L}-{c}.bin"))
        commands = []
        for i in range(FRAMES):
            commands.extend(str(SOURCE["seed"](L, c, i)) for c in CHAINS)
            for d in range(3):
                for a, b in combinations(CHAINS, 2):
                    r = original[L, i, a, b, L // 4, d]
                    j = r["fixed"]
                    commands.append(f"{r[f'x{j}']} {r[f'rep{j}']} {r[f'V{j}']}")
        out = directory / f"passive-{L}.csv"
        subprocess.run(
            [binary, str(L), str(FRAMES), beta, beta, out, *files],
            input="\n".join(commands) + "\n",
            text=True,
            check=True,
        )
        with out.open() as f:
            rows = decode(csv.DictReader(f), L)
        print(f"Audited passive target replay at {L=}: {len(rows)} records", flush=True)
        return rows

    with ThreadPoolExecutor(max_workers=3) as pool:
        return [r for batch in pool.map(one, SIDES) for r in batch]


def validate(rows, original):
    ids = {tuple(r[k] for k in ID) for r in rows}
    if ids != set(original) or len(rows) != len(ids):
        raise ValueError("incomplete passive target records")
    for r in rows:
        old = original[tuple(r[k] for k in ID)]
        j = old["fixed"]
        if not (
            r["x"] == old[f"x{j}"]
            and r["rep"] == old[f"rep{j}"]
            and r["actual"] == old["Tfixed"]
            and r["target"] == r["x"] * r["target_sites"]
            and 0 <= r["actual"] <= r["target"] <= r["x"] * r["w"] ** 3 // 4
            and 0 <= r["lower"] <= r["upper"] + 1e-6
            and r["upper"] <= r["target"] + 1e-6
            and r["d1sum"] >= r["target_sites"]
            and r["d2sum"] >= r["target_sites"]
        ):
            raise ValueError(f"invalid passive target row: {r}")


def measurements(rows, original):
    result = {
        k: math.fsum(r[k] for r in rows) / len(rows)
        for k in (
            "actual",
            "target",
            "lower",
            "upper",
            "target_sites",
            "d1sum",
            "d2sum",
        )
    }
    S = math.fsum(original[tuple(r[k] for k in ID)]["S"] for r in rows) / len(rows)
    for k in ("actual", "target", "lower", "upper"):
        result[k + "_over_S"] = result[k] / S
    result["lower_minus_actual_over_S"] = (result["lower"] - result["actual"]) / S
    result["upper_minus_actual_over_S"] = (result["upper"] - result["actual"]) / S
    result["actual_over_target"] = result["actual"] / result["target"]
    result["lower_over_target"] = result["lower"] / result["target"]
    result["upper_over_target"] = result["upper"] / result["target"]
    result["target_positive"] = sum(r["target"] > 0 for r in rows) / len(rows)
    return result


def summary(rows, original):
    by_size = defaultdict(list)
    for r in rows:
        by_size[r["L"]].append(r)
    result = {}
    for L, rr in by_size.items():
        point = measurements(rr, original)
        dropped = [
            measurements([r for r in rr if c not in (r["left"], r["right"])], original)
            for c in CHAINS
        ]
        result[L] = {
            k: {
                "mean": x,
                "chain_se": math.sqrt(
                    0.75
                    * sum((d[k] - sum(e[k] for e in dropped) / 4) ** 2 for d in dropped)
                ),
            }
            for k, x in point.items()
        }
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--spins", type=Path)
    p.add_argument("--labels", type=Path)
    p.add_argument("--aggregate", type=Path)
    args = p.parse_args()
    original = prior()
    if args.aggregate:
        rows = decode(SOURCE["load"](args.aggregate))
    else:
        if not args.spins or not args.labels:
            p.error("supply both --spins and --labels, or --aggregate")
        with TemporaryDirectory(prefix="passive-", dir=HERE) as tmp:
            rows = replay(args.spins, args.labels, Path(tmp), original)
    validate(rows, original)
    if not args.aggregate:
        with gzip.open(ROWS, "wt", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    RESULT.write_text(
        json.dumps(
            {"beta": 0.221654626, "frames": FRAMES, "sizes": summary(rows, original)},
            indent=2,
        )
        + "\n"
    )
    print(
        f"All {len(rows)} passive target estimates match the archived actual response."
    )


if __name__ == "__main__":
    main()

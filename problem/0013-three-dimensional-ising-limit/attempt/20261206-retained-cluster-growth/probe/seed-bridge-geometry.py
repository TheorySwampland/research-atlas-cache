"""Two-temperature deterministic three-bundle bound on frozen native leaf geometries."""

import csv
import gzip
import json
import math
import runpy
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import islice
from pathlib import Path
from statistics import mean, stdev
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BRIDGE = runpy.run_path(str(HERE / "seed-bridge.py"))
MIRROR, REPLAY, FRAMES, SIZES = (BRIDGE[k] for k in ("MIRROR", "REPLAY", "FRAMES", "SIZES"))
IDENTITY = ("L", "chain", "sample", "axis", "left", "right")
INTEGER = (
    "sample",
    "axis",
    "left",
    "right",
    "mass_left",
    "mass_right",
    "host_left",
    "host_right",
    "mirror_changed_leaf",
    "direct_contacts",
    "length_three_paths",
)
FLOAT = tuple(f"{t}_{k}" for t in ("native", "aux") for k in ("ab", "ba", "bare", "C"))


def build(tmp):
    BRIDGE["native_header"](tmp)
    binary = tmp / "seed-bridge-geometry"
    subprocess.run(
        [
            "c++",
            "-std=c++20",
            "-O3",
            "-Wall",
            "-Wextra",
            "-Wpedantic",
            "-I",
            str(tmp),
            str(HERE / "seed-bridge-geometry.cpp"),
            "-o",
            str(binary),
        ],
        check=True,
    )
    return binary


def collect(binary, L, chain, previous):
    meta = REPLAY["sample_metadata"](L, chain)
    filename = f"free-{L}-{chain}"
    with gzip.open(HERE / "data" / "two-port" / (filename + ".jsonl.gz"), "rt") as f:
        leaves = list(map(json.loads, islice(f, FRAMES)))
    with open(REPLAY["OLD_DATA"] / (filename + ".csv")) as f:
        native = list(islice(csv.DictReader(f), FRAMES))
    contacts = [{(a, b): n for a, b, n in r["outer"]} for r in leaves]
    audit_keys = ["native_second"] + [f"native_a{i}" for i in range(1, 257)]
    cmd = [str(binary), str(L), str(meta["seed"]), str(meta["burn"]), str(FRAMES)]
    lines = subprocess.run(cmd, text=True, capture_output=True, check=True).stdout.splitlines()
    rows, audit, budgets = [], [], []
    for cols in csv.reader(lines):
        frame = int(cols[1])
        if cols[0] == "A":
            expected = [int(native[frame][k]) for k in audit_keys]
            record = leaves[frame]
            for q in range(64):
                p, i = MIRROR["slot"](q)
                expected.extend(record["parents"][p][k][i] for k in ("masses", "active_sites"))
            short = int(cols[2])
            largest = int(native[frame]["native_a1"])
            if short < max(r for r in expected[257::2]) or short > largest:
                raise ValueError("three-bundle ball outside seed/host range")
            budgets.append(
                dict(L=L, s=L // 4, chain=chain, sample=frame, short=short, largest=largest)
            )
            if list(map(int, cols[3:])) != expected or (
                record["side"],
                record["chain"],
                record["sample"],
            ) != (L, chain, frame):
                raise ValueError("frozen geometry identity changed")
            audit.append(frame)
        elif cols[0] == "P":
            n = len(INTEGER)
            r = dict(zip(INTEGER, map(int, cols[1 : n + 1]), strict=True))
            r.update(zip(FLOAT, map(float, cols[n + 1 :]), strict=True))
            r.update(L=L, s=L // 4, chain=chain)
            old = previous[tuple(r[k] for k in IDENTITY)]
            if any(old[k] != r[k] for k in ("mass_left", "mass_right", "host_left", "host_right")):
                raise ValueError("mirrored seed identity changed")
            ids = sorted(
                8 * p + i for p, i in (MIRROR["slot"](r["left"]), MIRROR["slot"](r["right"]))
            )
            if not r["mirror_changed_leaf"] and r["direct_contacts"] != contacts[frame].get(
                tuple(ids), 0
            ):
                raise ValueError("archived direct geometry changed")
            if (
                r["direct_contacts"] < old["direct_open"]
                or r["length_three_paths"] < old["three_bundles"]
                or (
                    not r["length_three_paths"]
                    and any(r[t + "_ab"] or r[t + "_ba"] for t in ("native", "aux"))
                )
            ):
                raise ValueError("three-bundle geometry disagrees with real paths")
            rows.append(r)
        else:
            raise ValueError("unknown geometry record")
    if audit != list(range(FRAMES)) or len(rows) != 48 * FRAMES:
        raise ValueError("incomplete frame prefix")
    return rows, budgets


def estimate(rows):
    def measurements(r, t):
        mass = (r["mass_left"] + r["mass_right"]) / 2
        base, C = r[t + "_bare"], r[t + "_C"]
        gain = C - base
        return (
            int(r["length_three_paths"] > 0),
            int(r["direct_contacts"] > 0),
            base,
            C,
            gain,
            mass * base,
            mass * C,
            mass * gain,
            mass * gain / r["s"] ** 2.25,
            (r["host_left"] == r["host_right"]) - C,
        )

    names = (
        "three_geometry",
        "direct_geometry",
        "bare",
        "C",
        "gain",
        "mass_bare",
        "mass_C",
        "mass_gain",
        "mass_gain_scaled",
        "same_minus_C",
    )
    result = {}
    for t in ("native", "aux"):
        by_chain = [
            tuple(map(mean, zip(*(measurements(r, t) for r in rows if r["chain"] == i))))
            for i in range(4)
        ]
        result[t] = {
            k: {"mean": mean(z), "chain_se": stdev(z) / 2}
            for k, z in zip(names, zip(*by_chain), strict=True)
        }
    return result


def ball_summary(rows, L):
    def compute(data):
        x = mean(r["short"] for r in data)
        y = mean(r["largest"] for r in data)
        return dict(
            short=x,
            largest=y,
            short_normalized=x / L**2.25,
            largest_normalized=y / L**2.25,
            paired_loss=(y - x) / L**2.25,
            proportion=x / y,
            frame_proportion=mean(r["short"] / r["largest"] for r in data),
        )

    total = compute(rows)
    deleted = [compute([r for r in rows if r["chain"] != i]) for i in range(4)]
    result = {
        k: {
            "mean": v,
            "chain_se": math.sqrt(
                0.75 * sum((d[k] - mean(a[k] for a in deleted)) ** 2 for d in deleted)
            ),
        }
        for k, v in total.items()
    }
    s = L // 4
    native = json.loads((HERE / "warm-aligned-result.json").read_text())["chain_data"][str(s)]
    key = "largest" if s == 16 else "native_full"
    targets = [r[key] / s**2.25 for r in native]
    value, err = mean(targets), stdev(targets) / 2
    result["target"] = {"mean": value, "chain_se": err}
    result["short_minus_target"] = {
        "mean": total["short_normalized"] - value,
        "chain_se": math.hypot(result["short_normalized"]["chain_se"], err),
    }
    return result


def main():
    with gzip.open(HERE / "seed-bridge-rows.csv.gz", "rt") as f:
        earlier = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]
    previous = {tuple(r[k] for k in IDENTITY): r for r in earlier}
    groups = {L: [] for L in SIZES}
    budgets = {L: [] for L in SIZES}
    with TemporaryDirectory(prefix="seed-bridge-geometry-") as temp:
        binary = build(Path(temp))
        with ThreadPoolExecutor(6) as pool:
            tasks = [
                pool.submit(collect, binary, L, c, previous)
                for L in (256, 64, 128)
                for c in range(4)
            ]
            for job in as_completed(tasks):
                rows, balls = job.result()
                L = rows[0]["L"]
                groups[L].extend(rows)
                budgets[L].extend(balls)
                if len(groups[L]) == 4 * FRAMES * 48:
                    z = estimate(groups[L])
                    print(
                        L,
                        ball_summary(budgets[L], L)["short_normalized"],
                        {
                            t: {
                                k: r[k]
                                for k in ("three_geometry", "bare", "C", "gain", "mass_gain")
                            }
                            for t, r in z.items()
                        },
                        flush=True,
                    )
    rows = sorted(
        (r for g in groups.values() for r in g), key=lambda r: tuple(r[k] for k in IDENTITY)
    )
    if {tuple(r[k] for k in IDENTITY) for r in rows} != previous.keys() or len(rows) != len(
        previous
    ):
        raise ValueError("unexpected geometry coverage")
    with gzip.open(HERE / "seed-bridge-geometry-rows.csv.gz", "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=("L", "s", "chain") + INTEGER + FLOAT)
        w.writeheader()
        w.writerows(rows)
    with gzip.open(HERE / "seed-bridge-geometry-budget.csv.gz", "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=("L", "s", "chain", "sample", "short", "largest"))
        w.writeheader()
        for L in SIZES:
            w.writerows(sorted(budgets[L], key=lambda r: (r["chain"], r["sample"])))
    result = {
        L: {
            "all": estimate(g),
            "central_tangential": estimate([r for r in g if MIRROR["center"](r)]),
            "short_ball": ball_summary(budgets[L], L),
        }
        for L, g in groups.items()
    }
    (HERE / "seed-bridge-geometry-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

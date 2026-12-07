"""Replay the archived prefixes and price mass at the three-step stopping report."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from concurrent.futures import ThreadPoolExecutor
from itertools import islice
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BRIDGE = runpy.run_path(str(HERE / "seed-bridge.py"))
RANK = runpy.run_path(str(HERE / "seed-bridge-rank.py"))
MIRROR, REPLAY, FRAMES, SIZES = (BRIDGE[k] for k in ("MIRROR", "REPLAY", "FRAMES", "SIZES"))
CHAINS = RANK["CHAINS"]
GAMMA = RANK["GAMMA"]
AUDIT = ("native_root_open", "native_second", *(f"native_a{i}" for i in range(1, 257)))
INTEGER = (
    "sample",
    "seed_leaf",
    "seed_site",
    "b",
    "m0",
    "selected",
    "queried",
    "queried_open",
    "queried_keys",
    "exits",
    "exit_keys",
    "passive_exits",
)
FLOAT = ("diagonal_aux", "direct_aux", "star_aux", "star_native")
METRICS = ("b", "m0", "diagonal_aux", "direct_aux", "star_aux", "star_native", "selected", "winner")
DIAGNOSTICS = (
    "queried",
    "queried_open",
    "queried_keys",
    "exits",
    "exit_keys",
    "passive_exits",
    "known_mass_increased",
    "selected_winner",
    "empty_exit",
    "native_residual",
    "thermal_cost",
    "passive_gain",
    "above_rank_bound",
)
PAIRED = ("native_residual", "thermal_cost", "passive_gain", "above_rank_bound")


def build(directory):
    BRIDGE["native_header"](directory)
    binary = directory / "frontier-stopped"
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
            HERE / "frontier-stopped.cpp",
            "-o",
            binary,
        ],
        check=True,
    )
    return binary


def replay(binary, directory, size, chain, flags=()):
    meta = REPLAY["sample_metadata"](size, chain)
    with (directory / f"free-{size}-{chain}.csv").open("w") as stream:
        subprocess.run(
            [binary, str(size), str(meta["seed"]), str(meta["burn"]), str(FRAMES), *flags],
            stdout=stream,
            check=True,
        )


def old_balls():
    with gzip.open(HERE / "seed-bridge-geometry-budget.csv.gz", "rt") as stream:
        return {
            (int(r["L"]), int(r["chain"]), int(r["sample"])): (int(r["short"]), int(r["largest"]))
            for r in csv.DictReader(stream)
        }


def verify_original(rows):
    keys = ("L", "chain", "sample")
    with gzip.open(HERE / "frontier-stopped-rows.csv.gz", "rt") as stream:
        old = {tuple(int(r[k]) for k in keys): r for r in csv.DictReader(stream)}
    for row in rows:
        identity = tuple(row[k] for k in keys)
        expected = old.pop(identity)
        for key, saved in expected.items():
            current = row[key]
            if isinstance(current, int):
                same = current == int(saved)
            else:
                same = math.isclose(current, float(saved), rel_tol=1e-13, abs_tol=1e-10)
            if not same:
                raise ValueError(f"previous stop row differs at {identity} for {key}")
    if old:
        raise ValueError("previous stop rows missing")


def read_prefix(directory, size, chain, balls, parse_extra=None):
    filename = f"free-{size}-{chain}"
    with (
        gzip.open(HERE / "data" / "two-port" / (filename + ".jsonl.gz"), "rt") as leaf_stream,
        (REPLAY["OLD_DATA"] / (filename + ".csv")).open() as native_stream,
        (directory / (filename + ".csv")).open() as replay_stream,
    ):
        leaves = list(map(json.loads, islice(leaf_stream, FRAMES)))
        native = list(islice(csv.DictReader(native_stream), FRAMES))
        raw_rows = list(csv.reader(replay_stream))
    if not len(raw_rows) == len(leaves) == len(native) == FRAMES:
        raise ValueError(f"incomplete replay at L={size} chain={chain}")

    rows = []
    int_count = len(INTEGER)
    float_end = int_count + len(FLOAT)
    audit_end = float_end + len(AUDIT) + 2 * 64
    for frame, (raw, leaf, old) in enumerate(zip(raw_rows, leaves, native, strict=True)):
        row = dict(zip(INTEGER, map(int, raw[:int_count]), strict=True))
        row.update(zip(FLOAT, map(float, raw[int_count:float_end]), strict=True))
        winner = int(old["native_a1"])
        expected = [int(old[k]) for k in AUDIT]
        sources = []
        for q in range(64):
            parent, i = MIRROR["slot"](q)
            parent_record = leaf["parents"][parent]
            sources.append(parent_record["active_sites"][i])
            expected.extend((parent_record["masses"][i], sources[-1]))
        where = f"L={size} chain={chain} frame={frame}"
        if (
            list(map(int, raw[float_end:audit_end])) != expected
            or (parse_extra is None and len(raw) != audit_end)
            or (leaf["side"], leaf["chain"], leaf["sample"]) != (size, chain, frame)
            or row["sample"] != frame
            or (row["b"], winner) != balls[size, chain, frame]
            or not 0 <= row["seed_leaf"] < 64
            or row["seed_site"] != sources[row["seed_leaf"]]
            or not row["b"] <= row["m0"] <= row["selected"] <= winner
        ):
            raise ValueError(f"frozen frame identity changed at {where}")

        if not (
            0 <= row["queried_open"] <= row["queried"] <= row["queried_keys"] <= 9 * size**2
            and 0
            <= row["passive_exits"]
            <= row["exits"]
            <= row["exit_keys"]
            <= 9 * size**2 - row["queried_keys"]
        ):
            raise ValueError(f"inconsistent query or exit counts at {where}")
        cold_bound = row["m0"] + GAMMA * (row["star_native"] - row["m0"])
        if row["star_aux"] < cold_bound - 1e-6:
            raise ValueError(f"star failed the paired temperature bound at {where}")
        row.update(L=size, s=size // 4, chain=chain, winner=winner)
        if parse_extra is not None:
            parse_extra(row, raw[audit_end:])
        rows.append(row)
    print(f"L={size} chain={chain} matched {len(rows)} native frames", flush=True)
    return rows


def summarize(rows, metrics=METRICS):
    archived = RANK["read_chain_data"]()
    data = {
        L: {c: {"native": saved["native"]} for c, saved in group.items()}
        for L, group in archived.items()
    }
    for L in SIZES:
        for c in CHAINS:
            group = [r for r in rows if (r["L"], r["chain"]) == (L, c)]
            chain = data[L][c]
            chain.update({key: mean(r[key] for r in group) for key in metrics + DIAGNOSTICS[:6]})
            prior = archived[L][c]
            if chain["b"] != prior["short"] or chain["winner"] != prior["prefix"]:
                raise ValueError(f"old rank table mismatch at L={L} chain={c}")
            chain.update(
                known_mass_increased=mean(r["m0"] > r["b"] for r in group),
                selected_winner=mean(r["selected"] == r["winner"] for r in group),
                empty_exit=mean(r["exits"] == 0 for r in group),
                native_residual=mean(r["star_native"] - r["selected"] for r in group),
                thermal_cost=mean(r["star_native"] - r["star_aux"] for r in group),
                passive_gain=mean(r["star_aux"] - r["direct_aux"] for r in group),
                above_rank_bound=chain["star_aux"] - prior["cool"],
            )

    def field(groups, L, key):
        return mean(data[L][c][key] for c in groups[L])

    def ratio(groups, L, key, calibrated):
        value = field(groups, L, key)
        if calibrated:
            value += field(groups, L, "native") - field(groups, L, "winner")
        return value / (4**2.25 * field(groups, L // 4, "native"))

    jackknife = RANK["jackknife"]
    result = {}
    for L in SIZES:
        result[L] = {
            "levels": {
                key: {
                    "raw": jackknife((L, L // 4), lambda g: ratio(g, L, key, False)),
                    "calibrated": jackknife((L, L // 4), lambda g: ratio(g, L, key, True)),
                    "winner_share": jackknife(
                        (L,), lambda g: field(g, L, key) / field(g, L, "winner")
                    ),
                }
                for key in metrics
            },
            "diagnostics": {
                key: jackknife((L,), lambda g: field(g, L, key)) for key in DIAGNOSTICS
            },
            "paired_mass_differences_per_threshold": {
                key: jackknife((L, L // 4), lambda g: ratio(g, L, key, False)) for key in PAIRED
            },
        }
    aligned = {
        key: {
            mode: jackknife(
                (16, 64, 256),
                lambda g: ratio(g, 64, key, calibrated) * ratio(g, 256, key, calibrated),
            )
            for mode, calibrated in (("raw", False), ("calibrated", True))
        }
        for key in metrics
    }
    return {"sizes": result, "aligned_16_64_256": aligned, "chain_means": data}


def collect(directory, jobs, binary=None, flags=(), parse_extra=None):
    balls = old_balls()
    if len(balls) != len(SIZES) * len(CHAINS) * FRAMES:
        raise ValueError("incomplete old three-step archive")

    def take(case):
        L, c = case
        if binary is not None:
            replay(binary, directory, L, c, flags)
        return read_prefix(directory, L, c, balls, parse_extra)

    with ThreadPoolExecutor(jobs) as pool:
        groups = pool.map(take, ((L, c) for L in (256, 64, 128) for c in CHAINS))
        return sorted(
            (r for group in groups for r in group), key=lambda r: (r["L"], r["chain"], r["sample"])
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing observer CSV output")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, build(directory))
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=("L", "s", "chain") + INTEGER + FLOAT + ("winner",)
        )
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

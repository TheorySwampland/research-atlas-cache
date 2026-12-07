"""Classify actual paths between frozen native rank-one mirror seeds."""

import csv
import gzip
import json
import math
import runpy
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import islice
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
MIRROR = runpy.run_path(str(HERE / "seed-mirror.py"))
REPLAY = MIRROR["REPLAY"]
FIELDS = (
    "sample",
    "axis",
    "left",
    "right",
    "mass_left",
    "mass_right",
    "host_left",
    "host_right",
    "direct_open",
    "N",
    "N_no_other_rank1",
    "three_bundles",
)
SIZES = (64, 128, 256)
FRAMES = MIRROR["FRAMES"]


def native_header(tmp):
    src = REPLAY["SOURCE"].read_text()
    for old, new in [
        (
            "    using WindowObserver =",
            """    std::function<void(Forest&)> bridge_freeze, bridge_finish;
    std::function<void(int,int,bool)> bridge_open;
    using WindowObserver =""",
        ),
        (
            "            const int level = jlevel+1==layers_.size();",
            """            const int level = jlevel+1==layers_.size();
            if (bridge_freeze && jlevel+2==layers_.size() && &edges==&layers_[jlevel].front())
                bridge_freeze(native_);""",
        ),
        (
            """                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);""",
            """                for (const auto& [a, b] : edges) {
                    if (!open(a, b)) continue;
                    if (bridge_open && jlevel+2>=layers_.size()) bridge_open(a,b,level);
                    native_.join(a,b);
                }""",
        ),
        (
            "        if(windows)windows(native_,edited_[1]);",
            """        if (bridge_finish) bridge_finish(native_);
        if(windows)windows(native_,edited_[1]);""",
        ),
    ]:
        if src.count(old) != 1:
            raise ValueError("native instrumentation site changed")
        src = src.replace(old, new)
    (tmp / "seed-bridge-native.hpp").write_text(src)


def build(tmp):
    native_header(tmp)
    binary = tmp / "seed-bridge"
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
            str(HERE / "seed-bridge.cpp"),
            "-o",
            str(binary),
        ],
        check=True,
    )
    return binary


def collect(binary, L, chain, pairs):
    meta = REPLAY["sample_metadata"](L, chain)
    file = f"free-{L}-{chain}"
    with (
        gzip.open(HERE / "data" / "two-port" / (file + ".jsonl.gz"), "rt") as f,
        open(REPLAY["OLD_DATA"] / (file + ".csv")) as g,
    ):
        leaf = list(map(json.loads, islice(f, FRAMES)))
        native = list(islice(csv.DictReader(g), FRAMES))
    keys = ["native_root_open", "native_second"] + [f"native_a{i}" for i in range(1, 257)]
    cmd = [str(binary), str(L), str(meta["seed"]), str(meta["burn"]), str(FRAMES)]
    output = subprocess.run(cmd, text=True, capture_output=True, check=True).stdout
    rows, audit = [], []
    for cols in csv.reader(output.splitlines()):
        values = list(map(int, cols[1:]))
        frame = values[0]
        if cols[0] == "A":
            r = leaf[frame]
            expected = [int(native[frame][k]) for k in keys]
            for q in range(64):
                p, i = MIRROR["slot"](q)
                expected.extend(r["parents"][p][k][i] for k in ("masses", "active_sites"))
            if values[1:] != expected or (r["side"], r["chain"], r["sample"]) != (L, chain, frame):
                raise ValueError("native frame identity differs")
            audit.append(frame)
        elif cols[0] == "P":
            r = dict(zip(FIELDS, values, strict=True))
            identity = (L, chain, frame, r["axis"], r["left"], r["right"])
            hosts = (r["host_left"], r["host_right"])
            if pairs[identity] != hosts or (hosts[0] == hosts[1]) != bool(
                r["direct_open"] or r["N"]
            ):
                raise ValueError("original mirror labels and relay paths disagree")
            rows.append(dict(L=L, s=L // 4, chain=chain, **r))
        else:
            raise ValueError("unknown bridge record")
    if audit != list(range(FRAMES)) or len(rows) != 48 * FRAMES:
        raise ValueError("missing frame or pair")
    return rows


def estimates(rows):
    def row_obs(r):
        direct = bool(r["direct_open"])
        n = r["N"]
        same = r["host_left"] == r["host_right"]
        return (
            same,
            direct,
            n > 0,
            n >= 2,
            n,
            direct and n > 0,
            direct and n >= 2,
            not direct and n > 0,
            direct and not n,
            r["N_no_other_rank1"] > 0,
            r["N_no_other_rank1"],
            bool(r["three_bundles"]),
            bool(direct or r["three_bundles"]),
        )

    names = (
        "same",
        "direct",
        "relay",
        "at_least_two",
        "mean_N",
        "direct_and_relay",
        "direct_and_two",
        "relay_only",
        "direct_only",
        "seed_free_relay",
        "mean_seed_free_N",
        "three",
        "at_most_three",
    )

    # Conditional coverage is computed after averaging pair counts over the original chains.
    def compute(group):
        obs = dict(zip(names, map(mean, zip(*map(row_obs, group))), strict=True))
        obs["short_coverage"] = obs["at_most_three"] / obs["same"]
        obs["multiple_given_relay"] = obs["at_least_two"] / obs["relay"]
        return obs

    total = compute(rows)
    drop = [compute([r for r in rows if r["chain"] != i]) for i in range(4)]
    return {
        k: {
            "mean": v,
            "chain_se": math.sqrt(0.75 * sum((d[k] - mean(x[k] for x in drop)) ** 2 for d in drop)),
        }
        for k, v in total.items()
    }


def main():
    pairs = {}
    with gzip.open(HERE / "seed-mirror-rows.csv.gz", "rt") as f:
        for r in csv.DictReader(f):
            key = tuple(int(r[k]) for k in ("L", "chain", "sample", "axis", "left", "right"))
            pairs[key] = int(r["host_left"]), int(r["host_right"])
    by_size = {L: [] for L in SIZES}
    with TemporaryDirectory(prefix="seed-bridge-") as temp:
        binary = build(Path(temp))
        with ThreadPoolExecutor(6) as pool:
            tasks = [
                pool.submit(collect, binary, L, c, pairs) for L in (256, 64, 128) for c in range(4)
            ]
            for t in as_completed(tasks):
                rows = t.result()
                L = rows[0]["L"]
                by_size[L].extend(rows)
                if len(by_size[L]) == 4 * FRAMES * 48:
                    stats = estimates(by_size[L])
                    print(
                        L,
                        {
                            k: stats[k]
                            for k in (
                                "relay",
                                "at_least_two",
                                "mean_N",
                                "direct_and_relay",
                                "short_coverage",
                            )
                        },
                        flush=True,
                    )
    rows = sorted(
        (r for g in by_size.values() for r in g),
        key=lambda r: tuple(r[k] for k in ("L", "chain", "sample", "axis", "left")),
    )
    checked = {tuple(r[k] for k in ("L", "chain", "sample", "axis", "left", "right")) for r in rows}
    if len(checked) != len(rows) or checked != pairs.keys():
        raise ValueError("incomplete paired replay")
    with gzip.open(HERE / "seed-bridge-rows.csv.gz", "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=("L", "s", "chain") + FIELDS)
        w.writeheader()
        w.writerows(rows)
    result = {
        L: {
            "all": estimates(g),
            "central_tangential": estimates([r for r in g if MIRROR["center"](r)]),
        }
        for L, g in by_size.items()
    }
    (HERE / "seed-bridge-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

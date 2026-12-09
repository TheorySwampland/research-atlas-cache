"""Read all-source one/three-passage middle-plane counts on the archived FK frames."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SOURCE = runpy.run_path(str(HERE / "seed-opposite.py"))
OLD = SOURCE["OLD"]
ID = SOURCE["ID"]
SIDES, CHAINS, FRAMES = (SOURCE[k] for k in ("SIDES", "CHAINS", "FRAMES"))
ROWS = HERE / "all-source-middle-row.csv.gz"
RESULT = HERE / "all-source-middle-result.json"
COUNTS = (
    "S",
    "T_P",
    "T1",
    "T3",
    "M1",
    "multi_one",
    "multi_both",
    "sep_one",
    "sep_both",
    "avoidP0",
    "avoidP1",
    "avoidP2",
    "avoidHhi0",
    "avoidHhi1",
    "avoidHhi2",
    "avoidHlo0",
    "avoidHlo1",
    "avoidHlo2",
    "avoidH0",
    "avoidH1",
    "avoidH2",
)
FIELDS = (*ID, *COUNTS)


def build(directory):
    source = (OLD / "overlap-collar.cpp").read_text()
    marker = "private:\n    std::vector<std::uint8_t> mask;"
    if source.count(marker) != 1:
        raise ValueError("original collar replay layout changed")
    source = source.replace(
        marker, "    const auto &open_mask() const { return mask; }\n\n" + marker
    )
    (directory / "passive-collar.hpp").write_text(source)
    binary = directory / "all-source-middle"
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
            HERE / "all-source-middle.cpp",
            "-o",
            binary,
        ],
        check=True,
    )
    return binary


def build_plane_exporter(directory):
    source = (OLD / "bulk-overlap.cpp").read_text()
    # Reuse the original sampler and its forest without the old command-line driver.
    sampler, boundary, _ = source.partition("\nvoid sample(")
    marker = "private:\n    int side_, area_, low_, high_;"
    if not boundary or sampler.count(marker) != 1:
        raise ValueError("original full-host sampler layout changed")
    sampler = sampler.replace(
        marker,
        "    std::uint32_t root_at(int x, int y, int z) {\n"
        "        return forest_.root(x*area_ + y*side_ + z);\n"
        "    }\n\n" + marker,
    )
    (directory / "middle-native.hpp").write_text(sampler + "\n} // namespace\n")
    binary = directory / "all-source-middle-plane"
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
            HERE / "all-source-middle-plane.cpp",
            "-o",
            binary,
        ],
        check=True,
    )
    return binary


def plane_path(directory, L, c):
    return directory / f"host-plane-{L}-{c}.bin"


def export_planes(spins, labels, directory, build_directory):
    """Audit exact native full-H IDs, then keep only the three seam planes."""
    L = 256
    old = runpy.run_path(str(OLD / "bulk-overlap.py"))
    binary = build_plane_exporter(build_directory)
    directory.mkdir(parents=True, exist_ok=True)

    def one(c):
        old["ENERGY"]["verify_capture"](spins, L, c, FRAMES)
        label = labels / f"labels-{L}-{c}.bin"
        if label.stat().st_size != FRAMES * 2 * min(64, L // 2) ** 3 * 4:
            raise ValueError("native archive label size differs")
        out = plane_path(directory, L, c)
        if out.exists():
            raise FileExistsError(
                f"refusing to overwrite pre-exported plane file: {out}"
            )
        subprocess.run(
            [
                binary,
                str(L),
                str(FRAMES),
                "0.221654626",
                spins / f"spin-{L}-{c}.bin",
                label,
                out,
            ],
            input="".join(f"{SOURCE['seed'](L, c, i)}\n" for i in range(FRAMES)),
            text=True,
            check=True,
        )
        if out.stat().st_size != FRAMES * 3 * (3 * L // 8) ** 2 * 4:
            raise ValueError("incomplete exact native planes")
        print(
            f"Byte-for-byte cropped/full array audit passed, exported H planes L={L} chain={c}",
            flush=True,
        )

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(one, CHAINS))


def prior():
    return {
        tuple(int(r[k]) for k in ID): {k: int(v) for k, v in r.items()}
        for r in SOURCE["load"](SOURCE["ROWS"])
    }


def decode(rows, L=None):
    return [
        {k: L if k == "L" and L is not None else int(r[k]) for k in FIELDS}
        for r in rows
    ]


def replay(spins, labels, directory, planes=None):
    old = runpy.run_path(str(OLD / "bulk-overlap.py"))
    binary = build(directory)
    if planes is None:
        planes = directory / "planes"
        export_planes(spins, labels, planes, directory)

    def one(L):
        files = []
        for c in CHAINS:
            old["ENERGY"]["verify_capture"](spins, L, c, FRAMES)
            files.extend((spins / f"spin-{L}-{c}.bin", labels / f"labels-{L}-{c}.bin"))
        if L == 256:
            for c in CHAINS:
                exported = plane_path(planes, L, c)
                if exported.stat().st_size != FRAMES * 3 * (3 * L // 8) ** 2 * 4:
                    raise ValueError("incorrect exported exact plane archive length")
                files.append(exported)
        seeds = "".join(
            f"{SOURCE['seed'](L, c, i)}\n" for i in range(FRAMES) for c in CHAINS
        )
        out = directory / f"middle-{L}.csv"
        subprocess.run(
            [binary, str(L), str(FRAMES), "0.221654626", out, *files],
            input=seeds,
            text=True,
            check=True,
        )
        with out.open() as stream:
            rows = decode(csv.DictReader(stream), L)
        print(f"Audited middle plane at {L=}: {len(rows)} records", flush=True)
        return rows

    with ThreadPoolExecutor(max_workers=3) as pool:
        return [r for batch in pool.map(one, SIDES) for r in batch]


def validate(rows, original):
    ids = {tuple(r[k] for k in ID) for r in rows}
    if ids != set(original) or len(rows) != len(ids):
        raise ValueError("incomplete middle-plane records")
    for r in rows:
        old = original[tuple(r[k] for k in ID)]
        if not (
            r["S"] == old["S"]
            and r["T_P"] == old["T"]
            and 0 <= r["sep_both"] <= r["multi_both"] <= r["multi_one"] <= r["T1"]
            and r["sep_both"] <= r["sep_one"] <= r["multi_one"]
            and r["T1"] <= r["M1"]
            and r["T1"] <= r["T3"] <= r["T_P"]
            and 0 <= r["avoidP2"] <= r["avoidP1"] <= r["avoidP0"] <= r["T_P"]
            and all(
                0
                <= r[f"avoidHlo{d}"]
                <= r[f"avoidH{d}"]
                <= r[f"avoidHhi{d}"]
                <= r[f"avoidP{d}"]
                and (r["w"] > 32 or r[f"avoidHlo{d}"] == r[f"avoidHhi{d}"])
                for d in range(3)
            )
            and all(
                r[f"avoidH{s}2"] <= r[f"avoidH{s}1"] <= r[f"avoidH{s}0"]
                for s in ("lo", "hi", "")
            )
        ):
            raise ValueError(
                f"archived all-source count or middle histogram fails: {r}"
            )


def measures(rows):
    q = {k: math.fsum(r[k] for r in rows) / len(rows) for k in COUNTS}
    for k in COUNTS[1:]:
        q[k + "_over_S"] = q[k] / q["S"]
        q[k + "_over_T_P"] = q[k] / q["T_P"]
    for k in ("multi_one", "multi_both", "sep_one", "sep_both", "M1"):
        q[k + "_over_T1"] = q[k] / q["T1"]
    for k, z in (("needs3", q["T3"] - q["T1"]), ("needs5", q["T_P"] - q["T3"])):
        q[k + "_over_S"] = z / q["S"]
        q[k + "_over_T_P"] = z / q["T_P"]
    return q


def summary(rows):
    sizes = defaultdict(list)
    for r in rows:
        sizes[r["L"]].append(r)
    result = {}
    for L, rr in sizes.items():
        point = measures(rr)
        dropped = [
            measures([r for r in rr if c not in (r["left"], r["right"])])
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
    p.add_argument(
        "--export-planes", type=Path, help="export audited L=256 H plane labels only"
    )
    p.add_argument(
        "--planes", type=Path, help="reuse previously exported audited H plane labels"
    )
    args = p.parse_args()
    if args.export_planes:
        if not args.spins or not args.labels or args.aggregate or args.planes:
            p.error(
                "--export-planes requires --spins and --labels and no other replay mode"
            )
        with TemporaryDirectory(prefix="middle-plane-build-", dir=HERE) as tmp:
            export_planes(args.spins, args.labels, args.export_planes, Path(tmp))
        return
    original = prior()
    if args.aggregate:
        rows = decode(SOURCE["load"](args.aggregate))
    else:
        if not args.spins or not args.labels:
            p.error("supply both --spins and --labels, or --aggregate")
        with TemporaryDirectory(prefix="middle-", dir=HERE) as tmp:
            rows = replay(args.spins, args.labels, Path(tmp), args.planes)
    validate(rows, original)
    if not args.aggregate:
        if ROWS.exists():
            archived = {tuple(int(r[k]) for k in ID): r for r in SOURCE["load"](ROWS)}
            if set(archived) != {tuple(r[k] for k in ID) for r in rows} or any(
                any(
                    r[k] != int(value)
                    for k, value in archived[tuple(r[f] for f in ID)].items()
                )
                for r in rows
            ):
                raise ValueError("a previously archived middle-plane count has changed")
        with gzip.open(ROWS, "wt", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    RESULT.write_text(
        json.dumps(
            {"beta": 0.221654626, "frames": FRAMES, "sizes": summary(rows)},
            indent=2,
        )
        + "\n"
    )
    print(
        f"All {len(rows)} complete P and original full H/S counts match the prior archive."
    )


if __name__ == "__main__":
    main()

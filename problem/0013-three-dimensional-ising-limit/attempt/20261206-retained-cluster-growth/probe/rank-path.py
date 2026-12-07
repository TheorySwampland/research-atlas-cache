"""Replay native free-cube prefixes and propagate a fixed component rank cap."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import itertools
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
COLLECTOR = runpy.run_path(str(HERE / "layer-probe.py"))
DATA = COLLECTOR["DATA"] / "rank-path"
RANKS = (1, 2, 4, 8)
REPLICAS = range(4)


def build(directory):
    source = COLLECTOR["SOURCE"].read_text()

    def replace(old, new):
        nonlocal source
        if source.count(old) != 1:
            raise ValueError(f"cannot locate original native sweep hook: {old}")
        source = source.replace(old, new, 1)

    replace("struct Matching {", '#include "rank-path.inc"\n\nstruct Matching {')
    replace(
        "    using WindowObserver =",
        """    void observe_ranks(RankObserver& observer) {
        rank_observer_ = &observer;
        sweep();
        rank_observer_ = nullptr;
    }

    using WindowObserver =""",
    )
    replace("    std::vector<double> contact_weight_;",
            "    std::vector<double> contact_weight_;\n    RankObserver* rank_observer_ = nullptr;")
    replace(
        "        for (std::size_t jlevel=0;jlevel<layers_.size();++jlevel) for(const auto& edges:layers_[jlevel]) {",
        """        if (rank_observer_) rank_observer_->finish_layer(native_, leaf_);
        for (std::size_t jlevel = 0; jlevel < layers_.size(); ++jlevel) {
            const int width = 2 * leaf_ << jlevel;
            if (rank_observer_) rank_observer_->begin_layer(width);
            int group = 0;
            for (const auto& edges : layers_[jlevel]) {""",
    )
    replace(
        """            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }
        }""",
        """            } else if (rank_observer_) {
                rank_observer_->begin_group(group, edges);
                for (const auto& [a, b] : edges) {
                    if (!open(a, b)) continue;
                    native_.join(a, b);
                    rank_observer_->open_edge(a, b);
                }
                rank_observer_->finish_group(group);
            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }
            ++group;
        }
        if (rank_observer_) rank_observer_->finish_layer(native_, width);
        }""",
    )
    (directory / "instrumented-rank-path.hpp").write_text(source)
    binary = directory / "rank-path"
    subprocess.run(
        ["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
         "-I", HERE, HERE / "rank-path.cpp", "-o", binary], check=True,
    )
    return binary


def starting_widths(side):
    return sorted({8, 16, side // 4, side // 2})


def verify(layer, graph, side, replica, kept):
    prior = COLLECTOR["OLD_DATA"] / f"free-{side}-{replica}.csv"
    bases = starting_widths(side)
    root_masses = {}
    with prior.open(newline="") as original, layer.open(newline="") as replay:
        expected = csv.DictReader(original)
        by_sample = itertools.groupby(csv.DictReader(replay), lambda row: int(row["sample"]))
        for sample, (found, rows) in enumerate(by_sample):
            if sample >= kept or found != sample:
                raise ValueError(f"unexpected frame {found} in L={side}, chain {replica}")
            original_row = next(expected)
            native = [int(original_row[f"native_a{j}"]) for j in range(1, 9)]
            native_second = int(original_row["native_second"])
            carried = {}
            seen = set()
            for row in rows:
                base, cap, width, offered, retained, largest, count, native_total, native_largest, second = (
                    int(row[key]) for key in (
                        "base", "cap", "width", "offered", "retained", "largest", "count", "native_total",
                        "native_largest", "native_second",
                    )
                )
                expected_offered = 0 if width == base else carried[base, cap, width // 2]
                boxes = (side // width)**3
                if (base not in bases or cap not in RANKS or width < base or width > side
                        or not 0 < largest <= retained <= min(side**3, cap * largest)
                        or not boxes <= count <= cap * boxes or offered != expected_offered
                        or (offered and retained > offered)):
                    raise ValueError(f"invalid carried masses in L={side}, chain {replica}: {row}")
                if width == side:
                    if (native_total, native_largest, second) != (sum(native[:cap]), native[0], native_second):
                        raise ValueError(f"native root differs from archive in L={side}, chain {replica}: {row}")
                    if retained > native_total or largest > native_largest:
                        raise ValueError(f"rank-capped masses exceed native root in L={side}, chain {replica}: {row}")
                    if cap == 1:
                        root_masses[sample, base] = offered, largest
                key = base, cap, width
                if key in seen:
                    raise ValueError(f"duplicate row {key} at {side=} {replica=} {sample=}")
                seen.add(key)
                carried[key] = retained
            want = {(base, cap, 1 << power) for base in bases for cap in RANKS
                    for power in range(base.bit_length() - 1, side.bit_length())}
            if seen != want:
                raise ValueError(f"incomplete dyadic path readings in L={side}, chain {replica}: {seen ^ want}")
    if len(root_masses) != kept * len(bases):
        raise ValueError(f"wrong number of samples in L={side}, chain {replica}")
    with graph.open(newline="") as replay:
        for row in csv.DictReader(replay):
            sample, base = int(row["sample"]), int(row["base"])
            masses = [int(row[f"m{i}"]) for i in range(8)]
            contacts = [int(row[f"n{i}{j}"]) for i, j in seam_pairs()]
            offered, largest = root_masses.pop((sample, base))
            if (sum(masses) != offered or min(masses) <= 0 or not max(masses) <= largest <= offered
                    or min(contacts) < 0 or max(contacts) > (side // 2)**2):
                raise ValueError(f"root graph masses or contacts disagree in L={side}, chain {replica}: {row}")
    if root_masses:
        raise ValueError(f"incomplete rank-one root data in L={side}, chain {replica}")


def seam_pairs():
    return tuple((i, j) for i in range(8) for j in range(i + 1, 8) if (i ^ j) in (1, 2, 4))


def pack(raw, destination):
    with raw.open("rb") as source, destination.open("wb") as target:
        with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed:
            shutil.copyfileobj(source, compressed)


def collect(binary, output, side, replica, kept):
    metadata = COLLECTOR["sample_metadata"](side, replica)
    with TemporaryDirectory(prefix=f"rank-path-{side}-{replica}-") as temporary:
        layer = Path(temporary) / f"free-{side}-{replica}.csv"
        graph = Path(temporary) / f"graph-{side}-{replica}.csv"
        subprocess.run([binary, str(side), str(metadata["seed"]), str(metadata["burn"]), str(kept), layer, graph],
                       check=True)
        verify(layer, graph, side, replica, kept)
        for raw in (layer, graph):
            destination = output / f"{raw.name}.gz"
            packed = Path(temporary) / destination.name
            pack(raw, packed)
            shutil.move(packed, destination)
    print(f"L={side}, chain {replica}: native second and top-K matched on {kept} frames", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=COLLECTOR["ALL_SIZES"], default=[32, 64, 128])
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--output", type=Path, default=DATA)
    args = parser.parse_args()
    if len(set(args.sides)) != len(args.sides) or not 0 < args.kept <= 32:
        parser.error("choose distinct sides and a positive prefix of at most 32")
    args.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="rank-path-build-") as temporary:
        binary = build(Path(temporary))
        with ThreadPoolExecutor(args.workers) as workers:
            jobs = [workers.submit(collect, binary, args.output, side, replica, args.kept)
                    for side in args.sides for replica in REPLICAS]
            for job in jobs:
                job.result()


if __name__ == "__main__":
    main()

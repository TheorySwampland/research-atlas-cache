"""Replay genuine free-cube exteriors, then compare opposite faces independently."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
PREVIOUS = runpy.run_path(str(HERE / "face-recombination.py"))
COLLECTOR = PREVIOUS["COLLECTOR"]
DATA = COLLECTOR["DATA"] / "exterior"
SIZES = COLLECTOR["SIZES"]
REPLICAS = 4
TILE_KEYS = ("left_chain", "right_chain", "axis", "graph", "tile", "left_mass_bin", "right_mass_bin")


def build(directory):
    header = directory / "instrumented-exterior.hpp"
    COLLECTOR["instrument"](header)
    source = header.read_text()
    observer = '#include "layer-observer.inc"'
    hook = "            if (layer_probe_) layer_probe_->finish_layer(edited_.front(), native_);"
    if source.count(observer) != 1 or source.count(hook) != 1:
        raise ValueError("cannot locate the final free-cube partition hook")
    source = source.replace(observer, observer + '\n#include "exterior-trace.inc"', 1)
    source = source.replace(hook, """
            if (layer_probe_) {
                layer_probe_->finish_layer(edited_.front(), native_);
                if (jlevel + 1 == layers_.size()) capture_exterior_trace(edited_.front(), native_);
            }""", 1)
    header.write_text(source)
    binary = directory / "exterior"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    "-I", HERE, HERE / "exterior.cpp", "-o", binary], check=True)
    return binary


def capture(binary, directory, side, replica, kept):
    metadata = COLLECTOR["sample_metadata"](side, replica) | {"kept": kept}
    stem = f"exterior-{side}-{replica}"
    trace = directory / f"{stem}.bin"
    audit = directory / f"{stem}.csv"
    subprocess.run([binary, "capture", *(str(metadata[key]) for key in ("side", "seed", "burn", "kept")),
                    trace, audit, str(metadata["shadow_seed"])], check=True)
    COLLECTOR["verify"](audit, metadata)
    if trace.stat().st_size != kept * 2 * 6 * side**2 * 8:
        raise ValueError(f"wrong face capture length in {trace}")
    with audit.open(newline="") as source:
        rows = [row for row in csv.DictReader(source) if int(row["width"]) == side]
    if len(rows) != kept:
        raise ValueError(f"wrong root audit length in {audit}")
    print(f"free l={side} chain {replica}: original native/P75 second and P75 counts checked on {kept} rows",
          flush=True)
    return trace, rows


def pack_tiles(source, target):
    cells = defaultdict(lambda: [0, 0.0, 0.0, 0.0])
    frame_mass = defaultdict(lambda: [0, 0, 0, 0])
    indices = {"1": 0, "2": 1, "4": 2, "8": 3}
    with source.open(newline="") as stream:
        for row in csv.DictReader(stream):
            key = tuple(row[field] for field in TILE_KEYS)
            event, first, second = int(row["event"]), float(row["w1"]), float(row["w2"])
            lower = first * first / second
            if not 0 < event <= first <= second or lower > event * (1 + 1e-12):
                raise ValueError(f"inconsistent tile moments in {source}: {row}")
            values = cells[key]
            values[0] += event
            values[1] += first
            values[2] += second
            values[3] += lower
            frame_mass[row["sample"], *key[:4]][indices[key[4]]] += event
    if any(a > b for values in frame_mass.values() for a, b in zip(values, values[1:])):
        raise ValueError(f"coarser tile occupancy lost an exact site pair in {source}")
    with target.open("w", newline="") as destination:
        writer = csv.writer(destination, lineterminator="\n")
        writer.writerow((*TILE_KEYS, "event", "w1", "w2", "framewise"))
        for key, values in sorted(cells.items()):
            writer.writerow((*key, *values))


def analyze(binary, directory, final, side, kept, captured):
    traces, archived = zip(*captured, strict=True)
    site_path = directory / f"site-{side}.csv"
    tile_rows = directory / f"tile-rows-{side}.csv"
    tile_path = directory / f"tile-{side}.csv"
    audit_path = directory / f"audit-{side}.csv"
    subprocess.run([binary, "analyze", str(side), str(kept), site_path, tile_rows, *traces], check=True)
    pack_tiles(tile_rows, tile_path)
    fields = ("chain", "sample", "native_second", "p75_second", "p75_root_candidates", "p75_root_selected",
              "p75_root_open_bonds")
    with audit_path.open("w", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for replica, rows in enumerate(archived):
            for row in rows:
                writer.writerow({
                    "chain": replica, "sample": row["sample"], "native_second": row["native_second"],
                    "p75_second": row["after"], "p75_root_candidates": row["available"],
                    "p75_root_selected": sum(int(row[f"selected_{name}"]) for name in COLLECTOR["BINS"]),
                    "p75_root_open_bonds": row["open_bonds"],
                })
    for path in (site_path, tile_path, audit_path):
        PREVIOUS["compress"](path, final / f"{path.name}.gz")
    print(f"free l={side}: all three aligned axes and both graphs written", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=SIZES, default=list(SIZES))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path, default=DATA)
    args = parser.parse_args()
    if not 0 < args.kept <= 32:
        parser.error("--kept must be a positive prefix of at most 32")
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct sides")
    args.output.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(prefix="retained-exterior-") as temporary:
        directory = Path(temporary)
        binary = build(directory)
        with ThreadPoolExecutor(args.workers) as workers:
            pending = {(side, replica): workers.submit(capture, binary, directory, side, replica, args.kept)
                       for side in args.sides for replica in range(REPLICAS)}
            for side in args.sides:
                matched = [pending[side, replica].result() for replica in range(REPLICAS)]
                analyze(binary, directory, args.output, side, args.kept, matched)


if __name__ == "__main__":
    main()

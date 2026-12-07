"""Replay matched root face traces and recombine opposite sides from independent chains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import math
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
COLLECTOR = runpy.run_path(str(HERE / "layer-probe.py"))
DATA = COLLECTOR["DATA"] / "face-recombination"
SIZES = COLLECTOR["SIZES"]
REPLICAS = 4
FACES = 12


def compile_probe(directory):
    header = directory / "instrumented-face-recombination.hpp"
    COLLECTOR["instrument"](header)
    source = header.read_text()
    marker = '#include "layer-observer.inc"'
    if source.count(marker) != 1:
        raise ValueError("cannot locate reached-child observer")
    header.write_text(source.replace(marker, '#include "face-recombination-observer.inc"', 1))
    observer = (HERE / "layer-observer.inc").read_text()
    marker = "        bundles_.assign(selected.size(), {});"
    if observer.count(marker) != 1:
        raise ValueError("cannot locate pre-seam reached-child snapshot")
    observer = '#include "face-recombination-trace.inc"\n' + observer.replace(
        marker,
        "        if (width_ == side_) record_root_face_trace(forest, edges, selected, side_, heavy_cutoff_);\n"
        + marker,
        1,
    )
    (directory / "face-recombination-observer.inc").write_text(observer)
    binary = directory / "face-recombination"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    "-I", HERE, HERE / "face-recombination.cpp", "-o", binary], check=True)
    return binary


def capture(binary, directory, side, replica, kept):
    metadata = COLLECTOR["sample_metadata"](side, replica) | {"kept": kept}
    stem = f"free-{side}-{replica}"
    trace = directory / f"{stem}.bin"
    audit = directory / f"{stem}.csv"
    subprocess.run([binary, "capture", *(str(metadata[k]) for k in ("side", "seed", "burn", "kept")),
                    trace, audit, str(metadata["shadow_seed"])], check=True)
    COLLECTOR["verify"](audit, metadata)
    if trace.stat().st_size != kept * FACES * (side // 2)**2 * 16:
        raise ValueError(f"unexpected size of {trace}")
    previous = COLLECTOR["DATA"] / "heavy-only" / f"{stem}.csv.gz"
    integer_fields = ("before", "actual_gain", "shadow_gain", "actual_heavy", "shadow_heavy",
                      "actual_heavy_only", "shadow_heavy_only", "heavy_path_mass_half")
    with gzip.open(previous, "rt", newline="") as old, audit.open(newline="") as now:
        archived = [row for row in csv.DictReader(old) if int(row["width"]) == side][:kept]
        replay = [row for row in csv.DictReader(now) if int(row["width"]) == side]
    if len(archived) != kept or len(replay) != kept:
        raise ValueError(f"incomplete root audit for {stem}")
    baselines = []
    for sample, (prior, current) in enumerate(zip(archived, replay, strict=True)):
        if int(prior["sample"]) != sample or int(current["sample"]) != sample:
            raise ValueError(f"root audit order mismatch for {stem}")
        if (any(current[k] != prior[k] for k in integer_fields)
            or not math.isclose(float(current["heavy_best_path"]), float(prior["heavy_best_path"]), rel_tol=1e-14)):
            raise ValueError(f"root audit mismatch for {stem}, sample {sample}")
        baselines.append({
            "sample": sample, "chain": replica, "hhalf_replay": int(current["heavy_path_mass_half"]) // 2,
            "hhalf_archive": int(prior["heavy_path_mass_half"]) // 2,
            "archive_faces": tuple(float(prior[f"face_{face}_direct"]) for face in range(FACES)),
        })
    print(f"L={side}, chain {replica}, verified {kept} original and Hhalf rows", flush=True)
    return trace, baselines


def compress(source, final):
    with source.open("rb") as raw, final.open("wb") as target:
        with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as zipped:
            shutil.copyfileobj(raw, zipped)


def check_face_archive(current, side, kept):
    previous = DATA / f"face-{side}.csv.gz"
    with gzip.open(previous, "rt", newline="") as archived, current.open(newline="") as replay:
        rows = (row for row in csv.DictReader(archived) if int(row["sample"]) < kept)
        for prior, now in zip(rows, csv.DictReader(replay), strict=True):
            if any(now[key] != value and not math.isclose(float(now[key]), float(value), rel_tol=1e-13)
                   for key, value in prior.items()):
                raise ValueError(f"face moment audit mismatches the archived row at L={side}: {now}")


def analyze(binary, directory, destination, side, kept, captures, moments=False):
    traces, baselines_by_chain = zip(*captures, strict=True)
    baseline = {(row["sample"], row["chain"]): row for group in baselines_by_chain for row in group}
    output = directory / f"face-{side}.csv"
    moment_output = directory / f"moment-{side}.csv"
    dot_output = directory / f"dot-{side}.csv"
    subprocess.run([binary, "analyze", str(side), str(kept), output, *traces,
                    *([moment_output, dot_output] if moments else [])], check=True)
    actual_count = 0
    with output.open(newline="") as source:
        for row in csv.DictReader(source):
            left, right, sample, face = (int(row[k]) for k in ("left_chain", "right_chain", "sample", "face"))
            if left == right:
                expected = baseline[sample, left]["archive_faces"][face]
                if not math.isclose(float(row["all_direct"]), expected, rel_tol=1e-10):
                    raise ValueError(f"face direct score differs from archive at {side=} {left=} {sample=} {face=}")
                actual_count += 1
    if actual_count != kept * REPLICAS * FACES:
        raise ValueError(f"incomplete actual faces at {side=}")
    if moments:
        check_face_archive(output, side, kept)
        compress(moment_output, destination / f"{moment_output.name}.gz")
        compress(dot_output, destination / f"{dot_output.name}.gz")
        print(f"L={side}, all prior face rows checked; binned moments and one-side dot written", flush=True)
        return
    baseline_output = directory / f"hhalf-{side}.csv"
    with baseline_output.open("w", newline="") as target:
        fields = ("sample", "chain", "hhalf_replay", "hhalf_archive")
        writer = csv.DictWriter(target, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(baseline[key] for key in sorted(baseline))
    compress(output, destination / f"{output.name}.gz")
    compress(baseline_output, destination / f"{baseline_output.name}.gz")
    print(f"L={side}, checked {actual_count} actual face scores; matched and recombined data written", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=SIZES, default=list(SIZES))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--moments", action="store_true",
                        help="preserve actual P75 and recombined moments by face and dyadic mass bin")
    args = parser.parse_args()
    if not 0 < args.kept <= 32:
        parser.error("--kept must be a positive prefix of the 32 previously audited samples")
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct sides")
    if args.output is None:
        args.output = DATA / "moment" if args.moments else DATA
    args.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="retained-face-recombination-") as temporary:
        directory = Path(temporary)
        binary = compile_probe(directory)
        with ThreadPoolExecutor(args.workers) as workers:
            pending = {(side, replica): workers.submit(capture, binary, directory, side, replica, args.kept)
                       for side in args.sides for replica in range(REPLICAS)}
            for side in args.sides:
                captures = [pending[side, replica].result() for replica in range(REPLICAS)]
                analyze(binary, directory, args.output, side, args.kept, captures, args.moments)


if __name__ == "__main__":
    main()

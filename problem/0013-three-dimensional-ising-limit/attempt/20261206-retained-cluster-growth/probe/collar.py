"""Measure translated P75 collars with independently drawn, aligned host faces."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import json
import math
from pathlib import Path
import runpy
import statistics
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
FACE = runpy.run_path(str(HERE / "face-recombination.py"))
LAYER = FACE["COLLECTOR"]
DATA = HERE / "data" / "collar"
CHAINS = tuple(range(FACE["REPLICAS"]))
METRICS = ("any", "three", "tile4", "direct", "pairs", "pairs_three")


def build(directory):
    source = LAYER["SOURCE"].read_text()
    marker = "    using WindowObserver ="
    if source.count(marker) != 1:
        raise ValueError("cannot find original sampler's class entry point")
    source = source.replace(marker, """    Forest& collar_partition(const std::vector<std::uint8_t>& mask) {
        auto& forest = edited_.front();
        forest.reset();
        for (int x = 0; x < side_; ++x)
            for (int y = 0; y < side_; ++y)
                for (int z = 0; z < side_; ++z) {
                    const int a = x * area_ + y * side_ + z;
                    if (internal_step_[x] && (mask[a] & 1)) forest.join(a, a + area_);
                    if (internal_step_[y] && (mask[a] & 2)) forest.join(a, a + side_);
                    if (internal_step_[z] && (mask[a] & 4)) forest.join(a, a + 1);
                }
        for (const auto& level : layers_)
            for (const auto& edges : level) {
                auto match = rank_pairs(forest, edges, 0);
                std::sort(match.ranked_pair.begin(), match.ranked_pair.end());
                for (std::size_t i = 0; i < edges.size(); ++i) {
                    const auto [a, b] = edges[i];
                    const int bit = b - a == area_ ? 1 : (b - a == side_ ? 2 : 4);
                    if ((mask[a] & bit) && std::binary_search(match.ranked_pair.begin(),
                                                              match.ranked_pair.end(), match.bond_pair[i]))
                        forest.join(a, b);
                }
            }
        return forest;
    }

    using WindowObserver =""")
    (directory / "instrumented-collar.hpp").write_text(source)
    binary = directory / "collar"
    subprocess.run([
        "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
        "-I", HERE, HERE / "collar.cpp", "-o", binary,
    ], check=True)
    return binary


def capture(binary, directory, side, replica, kept):
    info = LAYER["sample_metadata"](side, replica)
    stem = f"free-{side}-{replica}"
    trace, audit = directory / f"{stem}.bin", directory / f"{stem}.csv"
    subprocess.run([binary, "capture", str(side), str(info["seed"]), str(info["burn"]), str(kept), trace, audit], check=True)
    if trace.stat().st_size != kept * 4 * FACE["FACES"] * 2 * (side // 2)**2 * 8:
        raise ValueError(f"wrong trace length for L={side} chain={replica}")
    with audit.open(newline="") as generated, (LAYER["OLD_DATA"] / f"{stem}.csv").open(newline="") as prior:
        observed, expected = csv.reader(generated), csv.reader(prior)
        next(expected)
        for sample in range(kept):
            if next(observed) != next(expected):
                raise ValueError(f"original full archive mismatch for L={side} chain={replica} sample={sample}")
        if next(observed, None) is not None:
            raise ValueError(f"extra original audit rows at L={side} chain={replica}")
    print(f"L={side} chain={replica}: {kept} full native and P75/P90 archive rows matched", flush=True)
    return trace


def face_id(row):
    return tuple(int(row[key]) for key in ("sample", "left_chain", "right_chain", "face"))


def analyze(binary, directory, side, kept, traces):
    name = f"face-{side}.csv.gz"
    raw = directory / f"face-{side}.csv"
    subprocess.run([binary, "analyze", str(side), str(kept), raw, *traces], check=True)
    with gzip.open(FACE["DATA"] / name, "rt", newline="") as prior, raw.open(newline="") as result:
        archived = {face_id(row): row for row in csv.DictReader(prior) if int(row["sample"]) < kept}
        pairs = {"any": "ab_any", "three": "ab_three", "pairs": "pairs_any", "pairs_three": "pairs_three", "direct": "direct"}
        checked = 0
        for row in csv.DictReader(result):
            if int(row["depth"]) != side // 2:
                continue
            key = face_id(row)
            previous = archived.pop(key)
            if any(row[field] != previous[f"all_{old}"] for field, old in pairs.items() if field != "direct"):
                raise ValueError(f"internal control mass and counts differ at L={side} {key=}")
            if not math.isclose(float(row["direct"]), float(previous["all_direct"]), rel_tol=1e-12):
                raise ValueError(f"internal control direct score differs at L={side} {key=}")
            checked += 1
        if archived or checked != kept * len(CHAINS)**2 * FACE["FACES"]:
            raise ValueError(f"incomplete internal baseline for L={side}")
    FACE["compress"](raw, DATA / name)
    print(f"L={side}: {checked} internal control face rows matched", flush=True)


def frame_scores(side, kept):
    depths = {0, 4, 8, side // 2}
    sums = defaultdict(lambda: {metric: 0.0 for metric in METRICS})
    frames = defaultdict(set)
    with gzip.open(DATA / f"face-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            sample, left, right, face = face_id(row)
            if sample >= kept or left == right:
                continue
            depth = int(row["depth"])
            values = sums[sample, left, right, depth]
            for metric in METRICS:
                values[metric] += float(row[metric])
            frames[sample, left, right, depth].add(face)
    expected = {(i, a, b, d) for i in range(kept) for a in CHAINS for b in CHAINS if a != b for d in depths}
    if set(sums) != expected or any(faces != set(range(FACE["FACES"])) for faces in frames.values()):
        raise ValueError(f"incomplete product face data at L={side}")
    return sums


def average(scores, side, omit):
    selected = defaultdict(list)
    for (_, left, right, depth), scores_at_depth in scores.items():
        if omit in (left, right):
            continue
        for metric, value in scores_at_depth.items():
            norm = 1 if metric.startswith("pairs") else side**4.5
            selected[depth, metric].append(value / norm)
    return {key: statistics.mean(values) for key, values in selected.items()}


def uncertainty(value, delete):
    center = statistics.mean(delete)
    error = math.sqrt((len(delete) - 1) / len(delete) * sum((entry - center)**2 for entry in delete))
    return {"mean": value, "se": error}


def summarize(sides, kept):
    summary = {}
    for side in sorted(sides):
        totals = frame_scores(side, kept)
        depths = (0, 4, 8, side // 2)
        overall = average(totals, side, None)
        deletions = [average(totals, side, omitted) for omitted in CHAINS]
        summary[side] = {}
        for depth in depths:
            absolute, relative, gain = {}, {}, {}
            for metric in METRICS:
                key, interior, exterior = (depth, metric), (side // 2, metric), (0, metric)
                absolute[metric] = uncertainty(overall[key], [draw[key] for draw in deletions])
                relative[metric] = uncertainty(
                    overall[key] / overall[interior], [draw[key] / draw[interior] for draw in deletions]
                )
                gain[metric] = uncertainty(
                    overall[key] - overall[exterior], [draw[key] - draw[exterior] for draw in deletions]
                )
            summary[side][depth] = {"absolute": absolute, "fraction_of_interior": relative, "paired_gain_over_exterior": gain}
            for metric in ("any", "three", "tile4"):
                stat, ratio = absolute[metric], relative[metric]
                print(f"L={side} d={depth} {metric:6s} {stat['mean']:.5f} ± {stat['se']:.5f}; "
                      f"fraction {ratio['mean']:.5f} ± {ratio['se']:.5f}")
    payload = {"kept_per_chain": kept, "side": summary}
    (DATA / "summary.json").write_text(json.dumps(payload, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=LAYER["SIZES"], default=list(LAYER["SIZES"]))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--summarize-only", action="store_true")
    args = parser.parse_args()
    if not 0 < args.kept <= 32 or args.workers < 1 or len(set(args.sides)) != len(args.sides):
        parser.error("invalid prefix, worker count, or repeated side")
    if not args.summarize_only:
        DATA.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix="retained-collar-") as temporary:
            directory = Path(temporary)
            binary = build(directory)
            with ThreadPoolExecutor(args.workers) as workers:
                pending = {(side, replica): workers.submit(capture, binary, directory, side, replica, args.kept)
                           for side in args.sides for replica in CHAINS}
                for side in args.sides:
                    traces = [pending[side, replica].result() for replica in CHAINS]
                    analyze(binary, directory, side, args.kept, traces)
    summarize(args.sides, args.kept)


if __name__ == "__main__":
    main()

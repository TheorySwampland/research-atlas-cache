"""Measure the two-layer ball bridge on the original P75 free-box chains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import json
import math
from pathlib import Path
import runpy
import shutil
import statistics
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
LAYER_PROBE = runpy.run_path(str(HERE / "layer-probe.py"))
OLD_DATA = LAYER_PROBE["OLD_DATA"]
DATA = HERE / "data" / "ball-bridge"
SIDES = tuple(LAYER_PROBE["SIZES"])
RHO = 0.75
Q = 0.5
FACE_COUNT = 12
REPLAY_FIELDS = (
    "native_lower_open", "native_root_open", "native_second", "P75_second",
    *(f"P75_{level}_{key}" for level in ("lower", "root") for key in ("available", "selected", "open")),
)


def instrument(destination):
    source = LAYER_PROBE["SOURCE"].read_text()

    def replace(old, new, count=1):
        nonlocal source
        if source.count(old) != count:
            raise ValueError(f"unexpected instrumentation site {old!r}")
        source = source.replace(old, new)

    replace("struct Counters {", '#include "ball-bridge.inc"\n\nstruct Counters {')
    replace(
        "    using WindowObserver =",
        """    void observe_ball_bridge(BridgeProbe& bridge) {
        bridge_ = &bridge;
        sweep();
        bridge_ = nullptr;
    }

    using WindowObserver =""",
    )
    replace(
        "        const bool measure=out || static_cast<bool>(windows);",
        "        const bool measure=out || static_cast<bool>(windows) || bridge_;",
    )
    replace(
        "        if (measure)\n            for (auto& forest : edited_) forest = native_;",
        """        if (bridge_) edited_.front() = native_;
        else if (measure)
            for (auto& forest : edited_) forest = native_;""",
    )
    replace(
        "            if (measure) {",
        """            if (bridge_ && jlevel + 2 == layers_.size() && &edges == &layers_[jlevel].front()) {
                std::vector<Matching> child_matches;
                for (const auto& child : layers_[jlevel])
                    child_matches.push_back(rank_pairs(edited_.front(), child, 0));
                bridge_->observe(edited_.front(), child_matches, layers_.back().front(), contact_weight_);
            }
            if (bridge_ && level) bridge_->before_root(edited_.front());
            if (measure) {""",
    )
    replace("                if (jlevel==0) {", "                if (jlevel==0 || bridge_) {")
    replace(
        "        if(windows)windows(native_,edited_[1]);",
        """        if (bridge_)
            bridge_->finish(edited_.front(), native_, native_open, counters.front().available,
                            counters.front().selected, counters.front().open);
        if(windows)windows(native_,edited_[1]);""",
    )
    replace(
        "    std::vector<double> contact_weight_;",
        "    std::vector<double> contact_weight_;\n    BridgeProbe* bridge_ = nullptr;",
    )
    replace(
        "        const std::array choices{&small, &large};",
        "        const std::array choices{&small, &large};\n"
        "        const auto arm_count = bridge_ ? std::size_t{1} : budgets.size();",
    )
    replace(
        "        for (std::size_t arm = 0; arm < budgets.size(); ++arm) {",
        "        for (std::size_t arm = 0; arm < arm_count; ++arm) {",
        count=2,
    )
    destination.write_text(source)


def verify(raw, side, replica, kept):
    name = f"free-{side}-{replica}.csv"
    with (raw.open(newline="") as result,
          (OLD_DATA / name).open(newline="") as original,
          gzip.open(HERE / "data" / f"{name}.gz", "rt", newline="") as layer):
        replay = csv.DictReader(result)
        archived = csv.DictReader(original)
        upper_layers = (row for row in csv.DictReader(layer) if int(row["width"]) >= side // 2)
        for sample in range(kept):
            row, prior = next(replay), next(archived)
            penultimate, root = next(upper_layers), next(upper_layers)
            where = f"L={side} chain={replica} sample={sample}"
            if int(row["sample"]) != sample or any(row[key] != prior[key] for key in REPLAY_FIELDS):
                raise ValueError(f"original P75 or native replay mismatch at {where}")
            if (int(penultimate["width"]), int(root["width"])) != (side // 2, side):
                raise ValueError(f"unexpected archive widths at {where}")
            if (int(penultimate["sample"]), int(root["sample"])) != (sample, sample):
                raise ValueError(f"unexpected archive sample at {where}")
            if any(row[key] != root[key] for key in ("before", "actual_gain", "native_second")):
                raise ValueError(f"archived root mismatch at {where}")
            if row["prehistory"] != penultimate["before"] or row["P75_second"] != root["after"]:
                raise ValueError(f"archived square-sum mismatch at {where}")
            for face in range(FACE_COUNT):
                raw_score, weighted, sorted_score, single, single_all = (
                    float(row[f"face_{face}_{key}"])
                    for key in ("raw", "weighted", "sorted", "singleton", "singleton_all")
                )
                if not 0 <= RHO * Q**4 * raw_score <= weighted * (1 + 1e-12):
                    raise ValueError(f"weighted bridge below coarse bound at {where}, face {face}")
                if not weighted <= sorted_score * (1 + 1e-12):
                    raise ValueError(f"sorted bridge below weighted bridge at {where}, face {face}")
                if not sorted_score <= (1 + 1e-12) * RHO * raw_score or not 0 <= single <= single_all:
                    raise ValueError(f"upper face-score comparison failed at {where}, face {face}")
        if next(replay, None) is not None:
            raise ValueError(f"extra replay rows for L={side} chain={replica}")


def collect(binary, side, replica, kept):
    metadata = LAYER_PROBE["sample_metadata"](side, replica)
    name = f"free-{side}-{replica}.csv.gz"
    with TemporaryDirectory(prefix=f"ball-bridge-{side}-{replica}-") as temporary:
        directory = Path(temporary)
        raw, zipped = directory / "ball-bridge.csv", directory / name
        subprocess.run([
            binary, str(side), str(metadata["seed"]), str(metadata["burn"]), str(kept), raw,
        ], check=True)
        verify(raw, side, replica, kept)
        with raw.open("rb") as source, zipped.open("wb") as target:
            with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed:
                shutil.copyfileobj(source, compressed)
        shutil.move(zipped, DATA / name)
    print(f"L={side}, chain {replica}, n={kept}, native and P75 archive matched", flush=True)


def sample_values(row, norm):
    keys = ("raw", "weighted", "sorted", "singleton", "singleton_all")
    faces = [{key: float(row[f"face_{face}_{key}"]) for key in keys} for face in range(FACE_COUNT)]
    scores = {key: sum(face[key] for face in faces) for key in keys}
    scores.update(
        coarse=RHO * Q**4 * scores["raw"],
        face_max=sum(max(face["weighted"], face["singleton"]) for face in faces),
        face_max_all=sum(max(face["weighted"], face["singleton_all"]) for face in faces),
        sorted_face_max=sum(max(face["sorted"], face["singleton"]) for face in faces),
        sorted_face_max_all=sum(max(face["sorted"], face["singleton_all"]) for face in faces),
        actual=int(row["actual_gain"]),
        weighted_gain=scores["weighted"] - scores["singleton"],
        weighted_gain_all=scores["weighted"] - scores["singleton_all"],
        sorted_gain=scores["sorted"] - scores["weighted"],
        sorted_gain_all=scores["sorted"] - scores["singleton_all"],
    )
    scores["sorted_face_max_gain_all"] = scores["sorted_face_max_all"] - scores["singleton_all"]
    return {
        **{key: value / norm for key, value in scores.items()},
        "faces_improved": sum(face["weighted"] > (1 + 1e-12) * face["singleton"] for face in faces),
        "faces_improved_all": sum(face["weighted"] > (1 + 1e-12) * face["singleton_all"] for face in faces),
        "sorted_faces_improved_all": sum(face["sorted"] > (1 + 1e-12) * face["singleton_all"] for face in faces),
    }


def chain_jackknife(chains, key, denominator=None):
    def statistic(chosen):
        result = statistics.mean(chain[key] for chain in chosen)
        return result if denominator is None else result / statistics.mean(chain[denominator] for chain in chosen)

    full = statistic(chains)
    leave_one = [statistic(chains[:i] + chains[i + 1:]) for i in range(len(chains))]
    center = statistics.mean(leave_one)
    error = math.sqrt((len(chains) - 1) / len(chains) * sum((value - center)**2 for value in leave_one))
    return {"mean": full, "se": error}


def summarize(sides, replicas, kept):
    results = {}
    for side in sides:
        chains = []
        for replica in replicas:
            path = DATA / f"free-{side}-{replica}.csv.gz"
            with gzip.open(path, "rt", newline="") as source:
                values = [sample_values(row, side**4.5) for row in csv.DictReader(source) if int(row["sample"]) < kept]
            if len(values) != kept:
                raise ValueError(f"incomplete matched prefix in {path}")
            chains.append({key: statistics.mean(row[key] for row in values) for key in values[0]})
        results[side] = {
            "absolute": {key: chain_jackknife(chains, key) for key in chains[0]},
            "fraction_of_actual": {
                key: chain_jackknife(chains, key, "actual")
                for key in ("coarse", "weighted", "sorted", "singleton", "singleton_all",
                            "face_max", "face_max_all", "sorted_face_max", "sorted_face_max_all")
            },
            "relative_to_singleton": {
                key: chain_jackknife(chains, key, "singleton")
                for key in ("weighted", "sorted", "face_max", "sorted_face_max")
            },
            "relative_to_singleton_all": {
                key: chain_jackknife(chains, key, "singleton_all")
                for key in ("weighted", "sorted", "face_max_all", "sorted_face_max_all")
            },
            "chain_mean": dict(zip(replicas, chains)),
        }
    data = {"kept_per_chain": kept, "q": Q, "rho": RHO, "side": results}
    (DATA / "summary.json").write_text(json.dumps(data, indent=2) + "\n")
    for side, result in results.items():
        print(f"L={side}")
        for key, stat in result["absolute"].items():
            print(f"  {key:20s} {stat['mean']:.5f} ± {stat['se']:.5f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=SIDES, default=SIDES)
    parser.add_argument("--replicas", type=int, nargs="+", choices=range(4), default=list(range(4)))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--summarize-only", action="store_true")
    args = parser.parse_args()
    archived_prefix = min(LAYER_PROBE["SIZES"][side][1] for side in args.sides)
    if not 0 < args.kept <= archived_prefix or args.workers < 1:
        parser.error("invalid kept prefix or worker count")
    if len(set(args.replicas)) != len(args.replicas) or len(set(args.sides)) != len(args.sides):
        parser.error("sides and replicas must be distinct")
    if args.summarize_only and len(args.replicas) < 2:
        parser.error("chain errors require at least two distinct chains")
    if not args.summarize_only:
        DATA.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix="ball-bridge-build-") as temporary:
            directory = Path(temporary)
            instrument(directory / "instrumented-ball-bridge.hpp")
            binary = directory / "sampler"
            subprocess.run([
                "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                "-I", HERE, HERE / "ball-bridge.cpp", "-o", binary,
            ], check=True)
            samples = [(side, replica) for side in args.sides for replica in args.replicas]
            with ThreadPoolExecutor(args.workers) as workers:
                list(workers.map(lambda pair: collect(binary, *pair, args.kept), samples))
    if len(args.replicas) >= 2:
        summarize(args.sides, args.replicas, args.kept)


if __name__ == "__main__":
    main()

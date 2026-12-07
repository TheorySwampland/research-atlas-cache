"""Replay original P75 partitions and look back through successive independent joins."""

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
BRIDGE = runpy.run_path(str(HERE / "ball-bridge.py"))
LAYER = BRIDGE["LAYER_PROBE"]
DATA = HERE / "data" / "lookback"
FULL_REPLAY = (*BRIDGE["REPLAY_FIELDS"], *(f"{arm}_a{i}" for arm in ("native", "P75") for i in range(1, 257)))


def instrument(destination):
    source = LAYER["SOURCE"].read_text()

    def replace(old, new, count=1):
        nonlocal source
        if source.count(old) != count:
            raise ValueError(f"unexpected instrumentation site {old!r}")
        source = source.replace(old, new)

    replace("struct Counters {", '#include "lookback.inc"\n\nstruct Counters {')
    replace(
        "    using WindowObserver =",
        """    void observe_lookback(LookbackProbe& probe) {
        lookback_ = &probe;
        sweep();
        lookback_ = nullptr;
    }

    using WindowObserver =""",
    )
    replace(
        "        const bool measure=out || static_cast<bool>(windows);",
        "        const bool measure=out || static_cast<bool>(windows) || lookback_;",
    )
    replace(
        "        if (measure)\n            for (auto& forest : edited_) forest = native_;",
        """        if (lookback_) edited_.front() = native_;
        else if (measure)
            for (auto& forest : edited_) forest = native_;""",
    )
    replace(
        "            if (measure) {",
        """            if (lookback_ && &edges == &layers_[jlevel].front()) {
                auto rank = [this](Forest& forest, const std::vector<Bond>& seam) {
                    return rank_pairs(forest, seam, 0);
                };
                lookback_->observe(edited_.front(), jlevel, layers_, contact_weight_, rank);
            }
            if (measure) {""",
    )
    replace("                if (jlevel==0) {", "                if (jlevel==0 || lookback_) {")
    replace(
        "        if(windows)windows(native_,edited_[1]);",
        """        if (lookback_)
            lookback_->finish(edited_.front(), native_, native_open, counters.front().available,
                              counters.front().selected, counters.front().open);
        if(windows)windows(native_,edited_[1]);""",
    )
    replace(
        "    std::vector<double> contact_weight_;",
        "    std::vector<double> contact_weight_;\n    LookbackProbe* lookback_ = nullptr;",
    )
    replace(
        "        const std::array choices{&small, &large};",
        "        const std::array choices{&small, &large};\n"
        "        const auto arm_count = lookback_ ? std::size_t{1} : budgets.size();",
    )
    replace(
        "        for (std::size_t arm = 0; arm < budgets.size(); ++arm) {",
        "        for (std::size_t arm = 0; arm < arm_count; ++arm) {",
        count=2,
    )
    destination.write_text(source)


def verify_and_store(stats, replay, side, replica, kept, destination):
    filename = f"free-{side}-{replica}.csv"
    widths = LAYER["widths"](side)
    with (stats.open(newline="") as stat_file, replay.open(newline="") as replay_file,
          (LAYER["OLD_DATA"] / filename).open(newline="") as original,
          gzip.open(HERE / "data" / f"{filename}.gz", "rt", newline="") as layer_file,
          gzip.open(HERE / "data" / "heavy-only" / f"{filename}.gz", "rt", newline="") as heavy_file,
          destination.open("wb") as target,
          gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed):
        from io import TextIOWrapper

        stat_rows = csv.DictReader(stat_file)
        output = TextIOWrapper(compressed, encoding="ascii", newline="")
        writer = csv.DictWriter(output, fieldnames=[*stat_rows.fieldnames, "actual_gain"], lineterminator="\n")
        writer.writeheader()
        archive = csv.DictReader(original)
        replay_schema = [name for name in archive.fieldnames if name in FULL_REPLAY]
        if len(replay_schema) != len(FULL_REPLAY):
            raise ValueError("incomplete original replay schema")
        replay_rows = csv.reader(replay_file)
        layers = csv.DictReader(layer_file)
        h_row = (row for row in csv.DictReader(heavy_file) if int(row["width"]) == side)
        for sample in range(kept):
            where = f"L={side} chain={replica} sample={sample}"
            ref = next(archive)
            if next(replay_rows) != [ref[key] for key in replay_schema]:
                raise ValueError(f"full native or P75 archive mismatch at {where}")
            bases = {}
            actual = None
            for width in widths:
                row = next(layers)
                if int(row["sample"]) != sample or int(row["width"]) != width:
                    raise ValueError(f"invalid archived layer at {where}")
                bases[width] = int(row["before"])
                if side // width > 2:
                    extra = next(layers)
                    if int(extra["sample"]) != sample or int(extra["width"]) != width:
                        raise ValueError(f"invalid archived region at {where}")
                    bases[width] += int(extra["before"])
                if width == side:
                    actual = int(row["actual_gain"])
            previous_heavy = next(h_row)
            if int(previous_heavy["sample"]) != sample:
                raise ValueError(f"invalid heavy archive sample at {where}")
            for k, width in reversed(tuple(enumerate(widths[::-1]))):
                row = next(stat_rows)
                check_row(row, k, sample, width, bases[width], previous_heavy, ref, where)
                writer.writerow({**row, "actual_gain": actual})
        if next(stat_rows, None) is not None or next(replay_rows, None) is not None:
            raise ValueError(f"extra replay records for L={side} chain={replica}")
        output.flush()
        output.detach()


def check_row(row, k, sample, width, base, previous_heavy, ref, where):
    if (int(row["sample"]), int(row["k"]), int(row["b"]), int(row["base"])) != (sample, k, width // 2, base):
        raise ValueError(f"lookback start does not match original partition at {where}, k={k}")
    if not int(row["before"]) >= base:
        raise ValueError(f"auxiliary moment decreased at {where}, k={k}")
    if not 0 <= int(row["sim_open"]) <= int(row["sim_selected"]) <= int(row["sim_available"]):
        raise ValueError(f"auxiliary seam counts outside bounds at {where}, k={k}")
    if not 0 <= int(row["direct3_mass"]) <= int(row["all_half_mass_cross"]) <= int(row["all_half_mass"]):
        raise ValueError(f"cross-root threshold bounds failed at {where}, k={k}")
    if not 0.5 * int(row["all_half_mass_cross"]) <= (1 + 1e-12) * float(row["all_j_cross"]):
        raise ValueError(f"cross-root best path below half bound at {where}, k={k}")
    if not 0.5 * int(row["all_half_mass"]) <= (1 + 1e-12) * float(row["all_j"]):
        raise ValueError(f"all-pair best path below half bound at {where}, k={k}")
    if k != 0:
        return
    if row["before"] != row["base"] or row["available"] != ref["P75_root_available"]:
        raise ValueError(f"root graph does not match original at {where}")
    if row["selected_half_mass"] != previous_heavy["heavy_path_mass_half"] or not math.isclose(
        float(row["selected_j"]), float(previous_heavy["heavy_best_path"]), rel_tol=1e-10
    ):
        raise ValueError(f"selected root path score does not match heavy audit at {where}")
    if not int(row["selected_half_mass_cross"]) <= int(row["all_half_mass_cross"]):
        raise ValueError(f"selected root cross threshold exceeds all-edge threshold at {where}")
    if not float(row["selected_j_cross"]) <= (1 + 1e-12) * float(row["all_j_cross"]):
        raise ValueError(f"selected root cross best path exceeds all-edge score at {where}")


def collect(binary, side, replica, kept):
    metadata = LAYER["sample_metadata"](side, replica)
    auxiliary_seed = LAYER["seed"](f"retained-lookback/1/{side}/{replica}")
    with TemporaryDirectory(prefix=f"lookback-{side}-{replica}-") as temporary:
        directory = Path(temporary)
        stats, replay = directory / "score.csv", directory / "replay.csv"
        name = f"free-{side}-{replica}.csv.gz"
        zipped = directory / name
        subprocess.run([
            binary, str(side), str(metadata["seed"]), str(auxiliary_seed),
            str(metadata["burn"]), str(kept), stats, replay,
        ], check=True)
        verify_and_store(stats, replay, side, replica, kept, zipped)
        zipped.replace(DATA / name)
    print(f"L={side}, chain {replica}, n={kept}, archived ranks and seam counts matched", flush=True)


def sample_values(row, norm):
    readouts = ("base", "before", "all_j", "all_j_cross", "selected_j", "selected_j_cross", "actual_gain", "direct3_j")
    values = {key: float(row[key]) / norm for key in readouts}
    for arm in ("all", "selected"):
        for suffix in ("", "_cross"):
            values[f"{arm}_half{suffix}"] = 0.5 * int(row[f"{arm}_half_mass{suffix}"]) / norm
    values["direct3_half_cross"] = 0.5 * int(row["direct3_mass"]) / norm
    values["auxiliary_gain"] = values["before"] - values["base"]
    values["plus_cross_half"] = values["before"] + values["all_half_cross"]
    return values


def summarize(sides, replicas, kept):
    results = {}
    jackknife = BRIDGE["chain_jackknife"]
    for side in sides:
        chains = []
        for replica in replicas:
            depths = defaultdict(list)
            with gzip.open(DATA / f"free-{side}-{replica}.csv.gz", "rt", newline="") as source:
                for row in csv.DictReader(source):
                    if int(row["sample"]) < kept:
                        depths[int(row["k"])].append(sample_values(row, side**4.5))
            if set(depths) != set(range(len(LAYER["widths"](side)))) or any(len(rows) != kept for rows in depths.values()):
                raise ValueError(f"incomplete matched prefix L={side} chain={replica}")
            chains.append({
                k: {key: statistics.mean(row[key] for row in rows) for key in rows[0]} for k, rows in depths.items()
            })
        root_keys = ("all_j", "all_j_cross", "all_half", "all_half_cross")
        results[side] = {}
        for k in sorted(chains[0]):
            depth = [chain[k] for chain in chains]
            comparison = [{
                **chain[k], **{f"root_{key}": chain[0][key] for key in root_keys},
                **{f"root_selected_{key}": chain[0][key.replace("all_", "selected_")] for key in root_keys},
                **{f"delta_{key}": chain[k][key] - chain[0][key] for key in root_keys},
            } for chain in chains]
            results[side][k] = {
                "b": side >> (k + 1),
                "absolute": {key: jackknife(depth, key) for key in depth[0]},
                "fraction_of_k0_all": {key: jackknife(comparison, key, f"root_{key}") for key in root_keys},
                "fraction_of_k0_selected": {key: jackknife(comparison, key, f"root_selected_{key}") for key in root_keys},
                "paired_delta_of_k0_all": {key: jackknife(comparison, f"delta_{key}") for key in root_keys},
                "chain_mean": dict(zip(replicas, depth)),
            }
    data = {"kept_per_chain": kept, "auxiliary_draws_per_start": 1, "side": results}
    (DATA / "summary.json").write_text(json.dumps(data, indent=2) + "\n")
    for side, depths in results.items():
        for k, result in depths.items():
            print(f"L={side}, k={k}, b={result['b']}")
            for key in ("all_j_cross", "all_half_cross", "base", "before", "direct3_half_cross"):
                stat = result["absolute"][key]
                print(f"  {key:20s} {stat['mean']:.5f} ± {stat['se']:.5f}")
            for key, stat in result["fraction_of_k0_all"].items():
                print(f"  fraction of k=0, {key:15s} {stat['mean']:.5f} ± {stat['se']:.5f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=BRIDGE["SIDES"], default=BRIDGE["SIDES"])
    parser.add_argument("--replicas", type=int, nargs="+", choices=range(4), default=list(range(4)))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--summarize-only", action="store_true")
    args = parser.parse_args()
    if not 0 < args.kept <= LAYER["ARCHIVED_AUDIT_LENGTH"] or args.workers < 1:
        parser.error("invalid kept prefix or worker count")
    if len(set(args.replicas)) != len(args.replicas) or len(set(args.sides)) != len(args.sides):
        parser.error("sides and replicas must be distinct")
    if not args.summarize_only:
        DATA.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix="lookback-build-") as temporary:
            directory = Path(temporary)
            instrument(directory / "instrumented-lookback.hpp")
            binary = directory / "sampler"
            subprocess.run([
                "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                "-I", HERE, HERE / "lookback.cpp", "-o", binary,
            ], check=True)
            combinations = [(side, replica) for side in args.sides for replica in args.replicas]
            with ThreadPoolExecutor(args.workers) as workers:
                list(workers.map(lambda pair: collect(binary, *pair, args.kept), combinations))
    if len(args.replicas) >= 2:
        summarize(args.sides, args.replicas, args.kept)


if __name__ == "__main__":
    main()

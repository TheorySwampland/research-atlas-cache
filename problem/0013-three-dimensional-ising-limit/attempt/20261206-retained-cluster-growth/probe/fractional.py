"""Read fractional susceptibility increments and heavy-ball tails on the original P75 prefixes."""

import argparse
from collections import defaultdict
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
BRIDGE = runpy.run_path(str(HERE / "ball-bridge.py"))
LAYER = BRIDGE["LAYER_PROBE"]
DATA = HERE / "data" / "fractional"
REPLAY = (*BRIDGE["REPLAY_FIELDS"], *(f"{arm}_a{i}" for arm in ("native", "P75") for i in range(1, 257)))
TAILS = {"tail_1p5": 1.5, "tail_2": 2, "tail_1p5_small": 1.5, "tail_2_small": 2}
MOMENTS = ("before", "after", "delta", "lower")
CROSSING = {"cross_1p5": 1.5, "cross_2": 2}
CROSSING_FIELDS = tuple(f"{key}_{field}" for key in CROSSING for field in ("before", "delta", "lower"))


def build(directory):
    header = directory / "instrumented-fractional.hpp"
    LAYER["instrument"](header)
    source = header.read_text()

    def replace(old, new, count=1):
        nonlocal source
        if source.count(old) != count:
            raise ValueError(f"unexpected fractional instrumentation site {old!r}")
        source = source.replace(old, new)

    replace('#include "layer-observer.inc"', '#include "fractional.inc"')
    replace("LayerObserver", "FractionalProbe", count=2)
    replace("layer_probe_->finish_layer(edited_.front(), native_);", "layer_probe_->finish_layer();")
    replace(
        "        if(windows)windows(native_,edited_[1]);",
        """        if (layer_probe_)
            layer_probe_->finish(edited_.front(), native_, native_open, counters.front().available,
                                 counters.front().selected, counters.front().open);
        if(windows)windows(native_,edited_[1]);""",
    )
    replace("layer_probe_->begin_group(edited_.front(), small, selected.front(), contact_weight_, edges);",
            "layer_probe_->begin_group(edited_.front(), small, selected.front());")
    replace(
        """                const bool keep = layer_probe_ ? layer_probe_->observe_edge(j, edited_[arm], a, b)
                    : std::binary_search(selected[arm].begin(), selected[arm].end(), key);
                if (keep) {""",
        """                if (std::binary_search(selected[arm].begin(), selected[arm].end(), key)) {
                    if (layer_probe_) layer_probe_->observe_join(edited_[arm], a, b);""",
    )
    replace("        if (layer_probe_) layer_probe_->finish_group(edited_.front());\n", "")
    header.write_text(source)
    binary = directory / "fractional"
    subprocess.run([
        "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
        "-I", HERE, HERE / "fractional.cpp", "-o", binary,
    ], check=True)
    return binary


def archived_half(side, replica, kept):
    audit = "root-validation-256" if side == LAYER["VALIDATION_SIDE"] else "heavy-only"
    path = HERE / "data" / audit / f"free-{side}-{replica}.csv.gz"
    masses = defaultdict(int)
    with gzip.open(path, "rt", newline="") as source:
        for row in csv.DictReader(source):
            if int(row["sample"]) < kept and int(row["width"]) == side:
                key = (int(row["sample"]), int(row["width"]))
                masses[key] += int(row["heavy_path_mass_half"])
    return masses


def verify(stats, replay, side, replica, kept):
    archive = LAYER["OLD_DATA"] / f"free-{side}-{replica}.csv"
    half_mass = archived_half(side, replica, kept)
    widths = LAYER["widths"](side)
    with (stats.open(newline="") as result, replay.open(newline="") as generated,
          archive.open(newline="") as old):
        rows, new, old = csv.DictReader(result), csv.reader(generated), csv.DictReader(old)
        measure_crossing = all(key in rows.fieldnames for key in CROSSING_FIELDS)
        schema = [key for key in old.fieldnames if key in REPLAY]
        if len(schema) != len(REPLAY):
            raise ValueError("original replay schema missing endpoints or counters")
        for sample in range(kept):
            where = f"L={side} chain={replica} sample={sample}"
            prior = next(old)
            if next(new) != [prior[key] for key in schema]:
                raise ValueError(f"native or P75 full archive mismatch at {where}")
            previous = None
            previous_crossing = {}
            for width in widths:
                row = next(rows)
                if (int(row["sample"]), int(row["width"])) != (sample, width):
                    raise ValueError(f"unexpected layer at {where}, width={width}")
                before, after, delta, lower = (float(row[key]) for key in MOMENTS)
                if delta < 0 or lower < 0:
                    raise ValueError(f"negative fractional increment or lower bound at {where}, width={width}")
                if (previous is not None and previous != before) or not math.isclose(before + delta, after, rel_tol=1e-15):
                    raise ValueError(f"fractional moment did not telescope at {where}, width={width}")
                if (sample, width) in half_mass and int(row["heavy_path_mass_half"]) != half_mass.pop((sample, width)):
                    raise ValueError(f"heavy-ball pair mass failed archive check at {where}, width={width}")
                tail_1, tail_2, small_1, small_2 = (int(row[key]) for key in TAILS)
                if not (0 <= tail_2 <= tail_1 <= side**3 and 0 <= small_1 <= tail_1 and 0 <= small_2 <= tail_2):
                    raise ValueError(f"fractional tail masses outside bounds at {where}, width={width}")
                if measure_crossing:
                    for key in CROSSING:
                        start, growth = (int(row[f"{key}_{field}"]) for field in ("before", "delta"))
                        lower_crossing = float(row[f"{key}_lower"])
                        if not (0 <= start <= start + growth <= side**3 and 0 <= lower_crossing <= side**3 - start):
                            raise ValueError(f"crossing masses outside bounds at {where}, width={width}")
                        if key in previous_crossing and previous_crossing[key] != start:
                            raise ValueError(f"crossing masses failed to telescope at {where}, width={width}")
                        previous_crossing[key] = start + growth
                previous = after
            if measure_crossing:
                for key, exponent in CROSSING.items():
                    threshold = math.ceil(side**exponent)
                    if int(prior["P75_a256"]) < threshold:
                        masses = (int(prior[f"P75_a{i}"]) for i in range(1, 257))
                        if previous_crossing[key] != sum(mass for mass in masses if mass >= threshold):
                            raise ValueError(f"final crossing tail differs from complete archived ranks at {where}")
        if half_mass or next(rows, None) is not None or next(new, None) is not None:
            raise ValueError(f"extra fractional stats or archive checks at L={side} chain={replica}")


def collect(binary, side, replica, kept):
    metadata = LAYER["sample_metadata"](side, replica)
    name = f"free-{side}-{replica}.csv.gz"
    with TemporaryDirectory(prefix=f"fractional-{side}-{replica}-") as temporary:
        directory = Path(temporary)
        stats, replay, zipped = directory / "score.csv", directory / "replay.csv", directory / name
        subprocess.run([
            binary, str(side), str(metadata["seed"]), str(metadata["burn"]), str(kept), stats, replay,
        ], check=True)
        verify(stats, replay, side, replica, kept)
        with stats.open("rb") as source, zipped.open("wb") as output:
            with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as compressed:
                shutil.copyfileobj(source, compressed)
        shutil.move(zipped, DATA / name)
    print(f"L={side} chain={replica}: {kept} original ranks, second moments, seam counts and ball masses matched", flush=True)


def sample_values(row, side, width):
    values = {key: float(row[key]) / side**3 for key in (*MOMENTS, *TAILS, *CROSSING_FIELDS) if key in row}
    for key, exponent in TAILS.items():
        values[f"{key}_rescaled"] = values[key] * math.ceil(width**exponent)**.25
    values["nontrivial_balls_per_site"] = int(row["nontrivial_balls"]) / side**3
    return values


def summarize_size(side, kept):
    widths = LAYER["widths"](side)
    jackknife = BRIDGE["chain_jackknife"]
    chains, whole = [], []
    for replica in range(4):
        depth = defaultdict(list)
        path = DATA / f"free-{side}-{replica}.csv.gz"
        with gzip.open(path, "rt", newline="") as source:
            for row in csv.DictReader(source):
                if int(row["sample"]) < kept:
                    width = int(row["width"])
                    depth[width].append(sample_values(row, side, width))
        if set(depth) != set(widths) or any(len(rows) != kept for rows in depth.values()):
            raise ValueError(f"incomplete matched prefix in {path}")
        chain = {
            width: {key: statistics.mean(row[key] for row in rows) for key in rows[0]}
            for width, rows in depth.items()
        }
        chains.append(chain)
        whole.append({
            "y0": chain[widths[0]]["before"], "yfinal": chain[side]["after"],
            "delta": sum(chain[width]["delta"] for width in widths),
            "lower": sum(chain[width]["lower"] for width in widths),
        })
        for key in CROSSING:
            if f"{key}_before" not in chain[side]:
                continue
            base = chain[widths[0]][f"{key}_before"]
            root = chain[side]
            whole[-1].update({
                f"{key}_base": base,
                f"{key}_final": root[f"{key}_before"] + root[f"{key}_delta"],
                f"{key}_lower_plus_base": base + sum(chain[width][f"{key}_lower"] for width in widths),
            })
    aggregate = {key: jackknife(whole, key) for key in whole[0]}
    aggregate["share"] = jackknife(whole, "lower", "delta")
    for key in CROSSING:
        if f"{key}_final" in whole[0] and sum(chain[f"{key}_final"] > 0 for chain in whole) >= 2:
            aggregate[f"{key}_share"] = jackknife(whole, f"{key}_lower_plus_base", f"{key}_final")
    layers = {}
    for width in widths:
        at_width = [chain[width] for chain in chains]
        layers[width] = {key: jackknife(at_width, key) for key in at_width[0]}
        layers[width]["share"] = jackknife(at_width, "lower", "delta")
    return {"overall": aggregate, "layer": layers}


def summarize(sides, kept):
    results = {}
    for side in sorted(sides):
        summary = summarize_size(side, kept)
        payload = {"kept_per_chain": kept, "theta": .25, "q": .5, "side": side, **summary}
        (DATA / f"summary-{side}.json").write_text(json.dumps(payload, indent=2) + "\n")
        results[side] = summary
        print(f"L={side}")
        print("  overall", " ".join(f"{key}={stat['mean']:.6f}±{stat['se']:.6f}" for key, stat in summary["overall"].items()))
        for width, layer in summary["layer"].items():
            keys = ("delta", "lower", "share", *(f"{key}_rescaled" for key in TAILS))
            print(f"  w={width:3d}", " ".join(f"{key}={layer[key]['mean']:.6f}±{layer[key]['se']:.6f}" for key in keys))
            if "cross_1p5_before" in layer:
                print(f"       ", " ".join(f"{key}={layer[key]['mean']:.6f}±{layer[key]['se']:.6f}"
                                           for key in CROSSING_FIELDS))
    if set(sides) == set(LAYER["ALL_SIZES"]):
        payload = {"kept_per_chain": kept, "theta": .25, "q": .5, "side": results}
        (DATA / "summary.json").write_text(json.dumps(payload, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=LAYER["ALL_SIZES"], default=list(LAYER["ALL_SIZES"]))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--summarize-only", action="store_true")
    args = parser.parse_args()
    if not 0 < args.kept <= 32 or args.workers < 1 or len(set(args.sides)) != len(args.sides):
        parser.error("invalid prefix, worker count, or repeated side")
    if not args.summarize_only:
        DATA.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix="retained-fractional-") as temporary:
            binary = build(Path(temporary))
            jobs = [(side, replica) for side in args.sides for replica in range(4)]
            with ThreadPoolExecutor(args.workers) as workers:
                list(workers.map(lambda pair: collect(binary, *pair, args.kept), jobs))
    summarize(args.sides, args.kept)


if __name__ == "__main__":
    main()

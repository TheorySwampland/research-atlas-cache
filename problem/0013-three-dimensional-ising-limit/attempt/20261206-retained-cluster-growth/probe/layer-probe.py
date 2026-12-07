"""Replay the stored free-box P75 ensembles and instrument their merger layers."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import hashlib
import math
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OLDER = HERE.parents[1] / "20261205-scale-polyline"
SOURCE = OLDER / "script" / "fk-parent-prune.cpp"
OLD_DATA = OLDER / "output" / "raw" / "fk-parent-fraction-deep"
DATA = HERE / "data"
SIZES = {32: (640, 2048), 64: (640, 1024), 128: (512, 512)}
VALIDATION_SIDE = 256
ALL_SIZES = SIZES | {VALIDATION_SIDE: (384, 96)}
BINS = ("1", "2_3", "4_7", "8_15", "16_31", "32_plus")
HEAVY_PATH_NAMES = ("direct_hh", "zero_internal", "one_internal", "two_internal")
ARCHIVED_AUDIT_LENGTH = 32
HEAVY_FACE_NAMES = ("direct", "trace", "collision", "sharp_collision")
SEAM_PATCHES = 12
HEAVY_PATH_THRESHOLDS = {
    "half": 0.5, "exp_minus_1": math.exp(-1), "quarter": 0.25, "exp_minus_2": math.exp(-2),
    "eighth": 0.125, "sixteenth": 1 / 16, "thirty_second": 1 / 32, "sixty_fourth": 1 / 64,
}


def seed(text):
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big")


def sample_metadata(side, replica):
    burn, kept = ALL_SIZES[side]
    return {
        "side": side, "replica": replica, "burn": burn, "kept": kept,
        "seed": seed(f"fk-parent-fraction-deep/1/{side}/{replica}"),
        "shadow_seed": seed(f"retained-layer-shadow/1/{side}/{replica}"),
    }


def instrument(destination):
    source = SOURCE.read_text()

    def replace(old, new):
        nonlocal source
        if source.count(old) != 1:
            raise ValueError(f"cannot locate a unique instrumentation site: {old!r}")
        source = source.replace(old, new, 1)

    replace("struct Counters {", '#include "layer-observer.inc"\n\nstruct Counters {')
    replace(
        "    using WindowObserver =",
        """    void observe_layers(LayerObserver& observer) {
        layer_probe_ = &observer;
        sweep();
        layer_probe_ = nullptr;
    }

    using WindowObserver =""",
    )
    replace(
        "        const bool measure=out || static_cast<bool>(windows);",
        "        const bool measure=out || static_cast<bool>(windows) || layer_probe_;",
    )
    replace(
        "        if (measure)\n            for (auto& forest : edited_) forest = native_;",
        """        if (layer_probe_) {
            edited_.front() = native_;
            layer_probe_->begin_sample(native_);
        } else if (measure) {
            for (auto& forest : edited_) forest = native_;
        }""",
    )
    marker = "        for (std::size_t jlevel=0;jlevel<layers_.size();++jlevel) for(const auto& edges:layers_[jlevel]) {"
    replace(marker, """        for (std::size_t jlevel = 0; jlevel < layers_.size(); ++jlevel) {
            if (layer_probe_) layer_probe_->begin_layer(2 * leaf_ << jlevel);
            for (const auto& edges : layers_[jlevel]) {""")
    replace(
        "                if (jlevel==0) {",
        "                if (jlevel==0 || layer_probe_) {",
    )
    replace(
        "        if(windows)windows(native_,edited_[1]);",
        """            if (layer_probe_) layer_probe_->finish_layer(edited_.front(), native_);
        }

        if(windows)windows(native_,edited_[1]);""",
    )
    replace(
        "    std::vector<double> contact_weight_;",
        "    std::vector<double> contact_weight_;\n    LayerObserver* layer_probe_ = nullptr;",
    )
    loop = "        for (std::size_t arm = 0; arm < budgets.size(); ++arm) {"
    if source.count(loop) != 2:
        raise ValueError("expected both original arm loops")
    source = source.replace(loop, "        for (std::size_t arm = 0; arm < arm_count; ++arm) {")
    replace(
        "        const std::array choices{&small, &large};",
        "        const std::array choices{&small, &large};\n"
        "        const auto arm_count = layer_probe_ ? std::size_t{1} : budgets.size();",
    )
    replace(
        "        for (std::size_t j = 0; j < edges.size(); ++j) {",
        """        if (layer_probe_)
            layer_probe_->begin_group(edited_.front(), small, selected.front(), contact_weight_, edges);
        for (std::size_t j = 0; j < edges.size(); ++j) {""",
    )
    replace(
        "                if (std::binary_search(selected[arm].begin(), selected[arm].end(), key)) {",
        """                const bool keep = layer_probe_ ? layer_probe_->observe_edge(j, edited_[arm], a, b)
                    : std::binary_search(selected[arm].begin(), selected[arm].end(), key);
                if (keep) {""",
    )
    replace(
        "                    ++counters[arm].open[level];\n                }\n            }\n        }\n    }",
        """                    ++counters[arm].open[level];
                }
            }
        }
        if (layer_probe_) layer_probe_->finish_group(edited_.front());
    }""",
    )
    destination.write_text(source)


def widths(side):
    return tuple(2**i for i in range(4, side.bit_length()))


def verify(source, metadata):
    """Check all stored original second moments and seam counts, with layer telescoping."""
    side, replica, kept = (metadata[key] for key in ("side", "replica", "kept"))
    prior = OLD_DATA / f"free-{side}-{replica}.csv"
    supported_widths = widths(side)
    with source.open(newline="") as result, prior.open(newline="") as original:
        layer_reader = csv.DictReader(result)
        old_reader = csv.DictReader(original)
        first = next(layer_reader, None)
        for sample in range(kept):
            old = next(old_reader, None)
            if old is None:
                raise ValueError(f"not enough original samples at {side=} {replica=}")
            previous_after = None
            old_counts = {}
            for width in supported_widths:
                total_parents = (side // width)**3
                interior_parents = max(0, side // width - 2)**3
                regions = {"boundary": total_parents - interior_parents}
                if interior_parents:
                    regions = {"interior": interior_parents, **regions}
                counts = {key: 0 for key in ("before", "after", "available", "selected", "open")}
                for region, parents in regions.items():
                    row = first
                    first = next(layer_reader, None)
                    if row is None or (int(row["sample"]), int(row["width"]), row["region"], int(row["parents"])) != (
                        sample, width, region, parents
                    ):
                        raise ValueError(f"unexpected layer row: {row}")
                    before, after, gain = (int(row[key]) for key in ("before", "after", "actual_gain"))
                    if after != before + gain:
                        raise ValueError(f"inconsistent square-sum increment: {row}")
                    for key in ("before", "after", "available"):
                        counts[key] += int(row[key])
                    counts["open"] += int(row["open_bonds"])
                    counts["selected"] += sum(int(row[f"selected_{name}"]) for name in BINS)
                if previous_after is not None and counts["before"] != previous_after:
                    raise ValueError(f"inconsistent square sums between layers at {side=} {replica=} {sample=}")
                previous_after = counts["after"]
                recorded_level = "root" if width == side else "lower"
                for key in ("available", "selected", "open"):
                    original_key = f"P75_{recorded_level}_{key}"
                    old_counts[original_key] = old_counts.get(original_key, 0) + counts[key]
            if previous_after != int(old["P75_second"]) or int(row["native_second"]) != int(old["native_second"]):
                raise ValueError(f"mismatch versus the original square sums at {side=} {replica=} {sample=}")
            if any(value != int(old[key]) for key, value in old_counts.items()):
                raise ValueError(f"mismatch versus the original seam counts at {side=} {replica=} {sample=}")
        if first is not None:
            raise ValueError(f"extra layer rows at {side=} {replica=}")


def write_path_records(raw, concise, reference, metadata, heavy_only=False):
    shared = ("sample", "width", "region", "before", "actual_gain", "shadow_gain", "actual_heavy", "shadow_heavy")
    fields = (*shared, "parents",
              *(f"{arm}_{key}" for arm in ("actual", "shadow") for key in HEAVY_PATH_NAMES),
              *(f"{group}_hh_score_{key}" for group in ("candidate", "retained")
                for key in ("total", "largest", "sum_parent_largest")))
    if heavy_only:
        fields = (*shared, "parents", "actual_heavy_only", "shadow_heavy_only", "heavy_best_path",
                  *(f"heavy_path_mass_{name}" for name in HEAVY_PATH_THRESHOLDS),
                  *(f"face_{patch}_{key}" for patch in range(SEAM_PATCHES) for key in HEAVY_FACE_NAMES))
    verified = 0
    overlap = min(metadata["kept"], ARCHIVED_AUDIT_LENGTH)
    with (raw.open(newline="") as original, concise.open("w", newline="") as target,
          gzip.open(reference, "rt", newline="") as archived):
        prior = csv.DictReader(archived)
        writer = csv.DictWriter(target, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in csv.DictReader(original):
            if int(row["sample"]) < overlap:
                previous = next(prior, None)
                if previous is None or any(previous[key] != row[key] for key in shared):
                    raise ValueError(f"mismatch versus archived heavy audit in {reference}: {row}")
                if heavy_only:
                    face_direct = sum(float(row[f"face_{patch}_direct"]) for patch in range(SEAM_PATCHES))
                    ranked_direct = float(previous["candidate_hh_score_total"])
                    if not math.isclose(face_direct, ranked_direct, rel_tol=1e-10):
                        raise ValueError(f"face decomposition disagrees with ranked score in {reference}: {row}")
                    for arm in ("actual", "shadow"):
                        if not int(previous[f"{arm}_direct_hh"]) <= int(row[f"{arm}_heavy_only"]) <= int(row[f"{arm}_heavy"]):
                            raise ValueError(f"all-heavy path gain outside closure bounds in {reference}: {row}")
                verified += 1
            writer.writerow(row)
        per_sample = sum(1 + (metadata["side"] // width > 2) for width in widths(metadata["side"]))
        if verified != overlap * per_sample:
            raise ValueError(f"incomplete heavy audit comparison in {reference}: {verified}")
    return verified


def write_root_validation(raw, concise, metadata):
    fields = ("sample", "width", "before", "after", "native_second", "available", "open_bonds",
              "actual_gain", "shadow_gain", "actual_heavy", "shadow_heavy", "actual_heavy_only",
              "shadow_heavy_only", "heavy_best_path", "heavy_path_mass_half")
    side = metadata["side"]
    count = 0
    with raw.open(newline="") as source, concise.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in csv.DictReader(source):
            if int(row["width"]) != side:
                continue
            if int(row["sample"]) != count or row["region"] != "boundary" or int(row["parents"]) != 1:
                raise ValueError(f"unexpected validation root: {row}")
            if not 0 <= int(row["heavy_path_mass_half"]) / 2 <= (1 + 1e-12) * float(row["heavy_best_path"]):
                raise ValueError(f"invalid frozen threshold lower bound: {row}")
            writer.writerow(row)
            count += 1
    if count != metadata["kept"]:
        raise ValueError(f"unexpected validation root sample count: {count}")


def collect(binary, metadata, destination, verify_original, diagnostics=""):
    side, replica = (metadata[key] for key in ("side", "replica"))
    final = destination / f"free-{side}-{replica}.csv.gz"
    with TemporaryDirectory(prefix=f"retained-layer-{side}-{replica}-") as temporary:
        raw = Path(temporary) / "layer.csv"
        subprocess.run([
            binary, *(str(metadata[key]) for key in ("side", "seed", "burn", "kept")),
            raw, str(metadata["shadow_seed"]), *([diagnostics] if diagnostics else []),
        ], check=True)
        if verify_original:
            verify(raw, metadata)
        if diagnostics == "--omissions":
            concise = Path(temporary) / "omission.csv"
            fields = ("sample", "width", "region", "before", "largest_omitted_mass", "largest_omitted_score",
                      "omitted_direct_lower", "retained_direct_lower", "two_edge_upper", "tree_gain",
                      "actual_gain", "shadow_gain", "actual_heavy", "shadow_heavy")
            with raw.open(newline="") as original, concise.open("w", newline="") as target:
                writer = csv.DictWriter(target, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
                writer.writeheader()
                for row in csv.DictReader(original):
                    row["retained_direct_lower"] = sum(float(row[f"direct_lower_{name}"]) for name in BINS)
                    writer.writerow(row)
            raw = concise
        archived_count = None
        if diagnostics == "--heavy-paths":
            concise = Path(temporary) / "heavy-path.csv"
            archived_count = write_path_records(raw, concise, DATA / "omission" / final.name, metadata)
            raw = concise
        if diagnostics == "--heavy-only":
            concise = Path(temporary) / "heavy-only.csv"
            archived_count = write_path_records(raw, concise, DATA / "heavy-path" / final.name, metadata, heavy_only=True)
            raw = concise
        if diagnostics == "--validate-256":
            concise = Path(temporary) / "root-validation.csv"
            write_root_validation(raw, concise, metadata)
            raw = concise
        zipped = Path(temporary) / final.name
        with raw.open("rb") as source, zipped.open("wb") as target:
            with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed:
                shutil.copyfileobj(source, compressed)
        shutil.move(zipped, final)
    verification = f", archived heavy audit={archived_count} matching rows" if archived_count is not None else ""
    print(f"L={side}, chain {replica}, n={metadata['kept']}, "
          f"original match={'checked' if verify_original else 'skipped'}{verification}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=ALL_SIZES)
    parser.add_argument("--replicas", type=int, nargs="+", choices=range(4), default=list(range(4)))
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--kept", type=int, help="use a prefix of each chain")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--skip-original-check", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--omissions", action="store_const", const="--omissions", dest="diagnostics",
                      help="record omitted scores, path diagnostics, and heavy-endpoint gains")
    mode.add_argument("--heavy-paths", action="store_const", const="--heavy-paths", dest="diagnostics",
                      help="classify heavy-endpoint gains by the number of intermediate heavy terminals")
    mode.add_argument("--heavy-only", action="store_const", const="--heavy-only", dest="diagnostics",
                      help="delete light relays and measure best paths and heavy face scores")
    mode.add_argument("--validate-256", action="store_const", const="--validate-256", dest="diagnostics",
                      help="verify the frozen best-path and half-probability results on the original L256 chains")
    args = parser.parse_args()
    diagnostics = args.diagnostics or ""
    if diagnostics == "--validate-256":
        if args.sides not in (None, [VALIDATION_SIDE]) or args.skip_original_check:
            parser.error("--validate-256 uses only side 256 and requires the original archive check")
        args.sides = [VALIDATION_SIDE]
    elif args.sides is None:
        args.sides = list(SIZES)
    elif VALIDATION_SIDE in args.sides:
        parser.error("side 256 requires --validate-256")
    if args.output is None:
        args.output = DATA / {"--heavy-paths": "heavy-path", "--heavy-only": "heavy-only",
                              "--omissions": "omission", "--validate-256": "root-validation-256", "": ""}[diagnostics]
    if diagnostics in ("--heavy-paths", "--heavy-only") and args.kept is None:
        args.kept = ARCHIVED_AUDIT_LENGTH
    samples = [sample_metadata(side, replica) for side in args.sides for replica in args.replicas]
    if args.kept is not None:
        if any(not 0 < args.kept <= sample["kept"] for sample in samples):
            parser.error("--kept must be a positive prefix fitting all selected chains")
        for sample in samples:
            sample["kept"] = args.kept
    args.output.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(prefix="retained-layer-build-") as temporary:
        directory = Path(temporary)
        instrument(directory / "instrumented-fk-parent-prune.hpp")
        binary = directory / "sampler"
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
            "-I", HERE, HERE / "layer-probe.cpp", "-o", binary,
        ], check=True)
        with ThreadPoolExecutor(args.workers) as workers:
            list(workers.map(
                lambda sample: collect(binary, sample, args.output, not args.skip_original_check, diagnostics),
                samples,
            ))


if __name__ == "__main__":
    main()

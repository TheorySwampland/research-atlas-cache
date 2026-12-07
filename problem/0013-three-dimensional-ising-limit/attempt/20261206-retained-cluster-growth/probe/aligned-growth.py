"""Align two consecutive fourfold FK growth ratios using archived free cubes."""

import argparse
import ast
import csv
import gzip
from hashlib import file_digest, sha256
import io
from itertools import product
import json
import math
from pathlib import Path
from statistics import mean
import struct
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
OLDER = HERE.parents[1] / "20261205-scale-polyline" / "output"
BETA = 0.221654626
BETA_LOWER = math.atanh(1 / 5)
CHAINS = range(4)
TARGET = 2**(-3 / 2)
PREFIX = 32
RANK_LAYOUT = struct.Struct("<8i")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


def seed(label):
    return int.from_bytes(sha256(label.encode()).digest()[:8], "big")


def read_npy(archive, field):
    with archive.open(field + ".npy") as source:
        require(source.read(6) == b"\x93NUMPY", f"bad NPY magic for {field}")
        version = source.read(2)
        require(version in (b"\x01\x00", b"\x02\x00"), f"unexpected NPY version for {field}")
        header_length = int.from_bytes(source.read(2 if version[0] == 1 else 4), "little")
        header = ast.literal_eval(source.read(header_length).decode("latin-1"))
        require(header["fortran_order"] is False, f"unexpected NPY layout for {field}")
        return header, source.read()


def read_l16(replica):
    path = OLDER / "raw" / "split-seam" / f"total-16-{replica}.npz"
    with ZipFile(path) as archive:
        h, payload = read_npy(archive, "metadata")
        require(h["descr"].startswith("<U") and h["shape"] == () and len(payload) == 4 * int(h["descr"][2:]),
                f"unexpected metadata type in {path}")
        meta = json.loads(payload.decode("utf-32-le").rstrip("\0"))
        expected = {"format": "split-seam-total-orbit/1", "side": 16, "replica": replica,
                    "beta": BETA, "seed": seed(f"split-total-v1/16/{replica}"),
                    "burn": 1024, "kept": 8192, "boundary": "free"}
        require(meta == expected, f"metadata mismatch in {path}: {meta}")
        h, payload = read_npy(archive, "mass")
        require(h["descr"] == "<i4" and h["shape"] == (meta["kept"], 8)
                and len(payload) == RANK_LAYOUT.size * meta["kept"], f"unexpected mass layout in {path}")
    largest = []
    for row in RANK_LAYOUT.iter_unpack(payload):
        remainder, *ranked = map(abs, row)
        require(1 <= ranked[0] <= 16**3 and ranked == sorted(ranked, reverse=True)
                and remainder + sum(ranked) <= 16**3 and sum(row) % 2 == 0,
                f"invalid ranked physical mass vector in {path}")
        largest.append(ranked[0])
    half = len(largest) // 2
    records = {"metadata": meta, "sha256": digest(path), "largest": mean(largest),
               "first_half": mean(largest[:half]), "second_half": mean(largest[half:])}
    return records, largest


def write_l16(path, data):
    with path.open("wb") as raw, gzip.GzipFile(fileobj=raw, filename="", mtime=0, mode="wb") as zipped:
        with io.TextIOWrapper(zipped, encoding="utf-8", newline="") as target:
            writer = csv.writer(target, lineterminator="\n")
            writer.writerow(("chain", "sample", "native_largest"))
            for chain, values in enumerate(data):
                writer.writerows((chain, sample, value) for sample, value in enumerate(values))


def check_native_archive(side):
    tail = "-256" if side == 256 else ""
    report = json.loads((OLDER / f"fk-parent-fraction-deep{tail}-result.json").read_text())
    require((report["beta"], report["boundary"], report["format"]) ==
            (BETA, "free", "fk-parent-fraction-deep/1"), f"native host metadata mismatch at L={side}")
    panel, = (item for item in report["panels"] if item["L"] == side)
    burn, kept = (640, 1024) if side == 64 else (384, 96)
    require(panel["n"] == 4 * kept, f"native host sample count mismatch at L={side}")
    for i, chain in zip(CHAINS, panel["chains"], strict=True):
        actual = (chain["L"], chain["replica"], chain["burn"], chain["kept"], chain["seed"])
        expected = (side, i, burn, kept, seed(f"fk-parent-fraction-deep/1/{side}/{i}"))
        require(actual == expected, f"native archive metadata mismatch at side={side}, chain={i}")
    return panel["chains"]


def native_prefix_matches(side, chain, prefix):
    name = f"free-{side}-{chain}.jsonl.gz"
    sample_fields = ("side", "chain", "sample", "variant", "inner", "outer")
    fused_all = set()
    all_rows = set()
    with (gzip.open(HERE / "seam-fusion-graphs" / name, "rt") as graphs,
          gzip.open(HERE / "seam-fusion-factors" / name, "rt") as factors):
        for graph, factor in zip(graphs, factors, strict=True):
            capped, full = json.loads(graph), json.loads(factor)
            key = tuple(full[k] for k in sample_fields)
            require(key == tuple(capped[k] for k in sample_fields) and key not in all_rows
                    and key[:2] == (side, chain), f"terminal graph alignment failed at {key}")
            sample, variant, inner, outer = key[2:]
            require(0 <= sample < PREFIX and full["native_root_largest"] == prefix[sample],
                    f"terminal graph native control disagrees with physical archive at {key}")
            all_rows.add(key)
            if variant == "fused-all":
                fused_all.add((sample, inner, outer))
    require(fused_all == set(product(range(PREFIX), range(2), range(2))),
            f"missing all-arm conditional records at side={side}, chain={chain}")
    return len(fused_all)


def read_large(side, merged_results):
    records = []
    block = merged_results["sizes"][str(side)]
    all_arms = block["variants"]["fused-all"]
    for chain, meta, result in zip(CHAINS, check_native_archive(side), all_arms["chain_means"], strict=True):
        path = OLDER / "raw" / "fk-parent-fraction-deep" / f"free-{side}-{chain}.csv"
        with path.open(newline="") as stream:
            ranks = [int(row["native_a1"]) for row in csv.DictReader(stream)]
        require(len(ranks) == meta["kept"] and all(1 <= m <= side**3 for m in ranks),
                f"native ranks disagree with metadata in {path}")
        graphs = native_prefix_matches(side, chain, ranks[:PREFIX])
        raw, prefix, full = result["largest"], mean(ranks[:PREFIX]), mean(ranks)
        records.append({"metadata": meta, "sha256": digest(path), "native_prefix": prefix, "native_full": full,
                        "all_arm_graphs": graphs, "score_raw": raw, "score_mc_var": result["mc_var"],
                        "score_calibrated": full + (raw - prefix)})

    def check(field, reported):
        calculated = mean(r[field] for r in records) / side**(9 / 4)
        require(math.isclose(calculated, reported, rel_tol=2e-13), f"stored summary mismatch {side=} {field=}")

    check("native_prefix", block["native"]["per_L9over4"]["mean"])
    check("score_raw", all_arms["largest"]["per_L9over4"]["mean"])
    check("score_calibrated", all_arms["paired_native_calibrated"]["per_L9over4"]["mean"])
    return records


def jackknife_variance(replicates):
    center = mean(replicates)
    return (len(replicates) - 1) / len(replicates) * math.fsum((x - center)**2 for x in replicates)


def add_fixed_anchor_scores(corpus):
    inputs = {
        64: ("outer-response-expanded-rows.jsonl.gz", "old_shadow_max", "warm_max"),
        256: ("outer-response-hybrid-rows.jsonl.gz", "shadow_baseline", "hybrid"),
    }
    for side, (filename, floor_field, restored_field) in inputs.items():
        with gzip.open(HERE / filename, "rt") as source:
            rows = [row for row in map(json.loads, source) if row["side"] == side]
        keys = {(r["chain"], r["sample"], r["inner"]) for r in rows}
        require(len(keys) == len(rows) and keys == set(product(CHAINS, range(PREFIX), range(2))),
                f"incomplete matched fixed-anchor records for size {side}")
        for chain, native in enumerate(corpus[side]):
            frames = [r for r in rows if r["chain"] == chain]
            for name, field in (("floor_anchor", floor_field), ("restored_anchor", restored_field)):
                native[name] = mean(r[field] for r in frames)
                native[name + "_calibrated"] = native[name] + native["native_full"] - native["native_prefix"]


def estimate(chains, statistic):
    point = statistic(chains)
    components = {}
    for size, rows in chains.items():
        deleted = [statistic(chains | {size: rows[:i] + rows[i+1:]}) for i in range(len(rows))]
        components[size] = jackknife_variance(deleted)
    return {"mean": point, "se": math.sqrt(math.fsum(components.values())),
            "jackknife_variance_by_deleted_scale": components}


def average(chains, size, field):
    return mean(row[field] for row in chains[size])


def ratios(chains, numerator):
    early = average(chains, 64, numerator) / (64 * average(chains, 16, "largest"))
    late = average(chains, 256, numerator) / (64 * average(chains, 64, "native_full"))
    return early, late


def relay_statistics(chains, numerator):
    return {
        "16_to_64": estimate(chains, lambda rows: ratios(rows, numerator)[0]),
        "64_to_256": estimate(chains, lambda rows: ratios(rows, numerator)[1]),
        "product": estimate(chains, lambda rows: math.prod(ratios(rows, numerator))),
        "product_over_target": estimate(chains, lambda rows: math.prod(ratios(rows, numerator)) / TARGET**2),
        "geometric_mean": estimate(chains, lambda rows: math.sqrt(math.prod(ratios(rows, numerator)))),
    }


def summarize(corpus):
    results = {key: relay_statistics(corpus, column) for key, column in
               (("raw", "score_raw"), ("calibrated", "score_calibrated"), ("direct_native", "native_full"))}
    for suffix in ("", "_calibrated"):
        baseline = "floor_anchor" + suffix
        improved = "restored_anchor" + suffix
        results[baseline] = relay_statistics(corpus, baseline)
        results[improved] = relay_statistics(corpus, improved)
        def paired_gain(chains):
            old = math.prod(ratios(chains, baseline))
            new = math.prod(ratios(chains, improved))
            return (new - old) / TARGET**2
        results["anchor_product_gain" + suffix] = estimate(corpus, paired_gain)
    results["native_means"] = {
        size: estimate({size: corpus[size]}, lambda rows: average(rows, size, field))
        for size, field in ((16, "largest"), (64, "native_full"), (256, "native_full"))
    }
    shots = corpus[16]
    results["native_16_time_check"] = {
        key: estimate({16: shots}, lambda rows: average(rows, 16, field))
        for key, field in (("first_half", "first_half"), ("second_half", "second_half"))
    }
    results["native_16_time_check"]["second_minus_first"] = estimate(
        {16: shots}, lambda rows: average(rows, 16, "second_half") - average(rows, 16, "first_half"),
    )
    direct = average(corpus, 256, "native_full") / (64**2 * average(corpus, 16, "largest"))
    require(math.isclose(direct, results["direct_native"]["product"]["mean"]), "native intermediate did not cancel")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "aligned-growth-result.json")
    parser.add_argument("--raw16", type=Path, default=HERE / "aligned-growth-native-16.csv.gz")
    args = parser.parse_args()
    merged = json.loads((HERE / "separator-spin-result.json").read_text())
    require(merged["draws_per_graph"] == 512 and math.isclose(merged["beta_lower"], BETA_LOWER),
            "unexpected all-arm solver settings")
    records, l16 = zip(*(read_l16(chain) for chain in CHAINS), strict=True)
    corpus = {16: list(records), 64: read_large(64, merged), 256: read_large(256, merged)}
    add_fixed_anchor_scores(corpus)
    require(len({row["metadata"]["seed"] for group in corpus.values() for row in group}) == 12,
            "seeds overlap among the different scale archives")
    results = summarize(corpus)
    report = {"beta": BETA, "beta_auxiliary": BETA_LOWER, "target_each": TARGET, "target_product": TARGET**2,
              "conditional_draws_per_graph": merged["draws_per_graph"], "chain_data": corpus, "results": results}
    write_l16(args.raw16, l16)
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    for key in ("raw", "calibrated", "direct_native"):
        print(key, {field: (stats["mean"], stats["se"]) for field, stats in results[key].items()})
    print("native L16", results["native_means"][16], "halves", results["native_16_time_check"])


if __name__ == "__main__":
    main()

"""Value the one-star continuation of the archived three-step seed choice."""

import csv
import gzip
import json
import math
import runpy
from collections import defaultdict
from itertools import islice
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ORIGINAL = runpy.run_path(str(HERE / "layer-probe.py"))["OLD_DATA"]
BETA = 0.221654626
GAMMA = 0.2 / math.tanh(BETA)
CHAINS = tuple(range(4))
SIZES = (64, 128, 256)


def read_chain_data():
    results = {}
    with gzip.open(HERE / "aligned-growth-native-16.csv.gz", "rt") as stream:
        small = defaultdict(list)
        for row in csv.DictReader(stream):
            chain = int(row["chain"])
            assert len(small[chain]) == int(row["sample"])
            small[chain].append(int(row["native_largest"]))
        assert all(len(small[c]) == 8192 for c in CHAINS)
        results[16] = {c: {"native": mean(small[c])} for c in CHAINS}

    with gzip.open(HERE / "seed-bridge-geometry-budget.csv.gz", "rt") as stream:
        balls = {
            (int(r["L"]), int(r["chain"]), int(r["sample"])): (int(r["short"]), int(r["largest"]))
            for r in csv.DictReader(stream)
        }
    assert len(balls) == len(SIZES) * len(CHAINS) * 32
    for size in (32, *SIZES):
        results[size] = {}
        for c in CHAINS:
            with (ORIGINAL / f"free-{size}-{c}.csv").open() as stream:
                source = csv.reader(stream)
                names = next(source)
                ranks = [names.index(f"native_a{i}") for i in range(1, 257)]
                head = list(islice(source, 32))
                maxima = [int(r[ranks[0]]) for r in head]
                maxima.extend(int(r[ranks[0]]) for r in source)
            trial = results[size][c] = {"native": mean(maxima)}
            if size == 32:
                continue
            values = defaultdict(list)
            for frame, row in enumerate(head):
                b, winner = balls[size, c, frame]
                stored = [int(row[i]) for i in ranks]
                assert stored == sorted(stored, reverse=True) and b <= winner == stored[0]
                rounded = min(m for m in stored if m >= b) if b >= stored[-1] else b
                gain = GAMMA * (rounded - b)
                for name, value in dict(
                    short=b,
                    rounded=rounded,
                    cool=b + gain,
                    gain=gain,
                    definite_winner=(rounded == winner),
                    prefix=winner,
                ).items():
                    values[name].append(value)
            trial.update({k: mean(v) for k, v in values.items()})
    return results


def jackknife(sizes, read):
    groups = {s: list(CHAINS) for s in sizes}
    point = read(groups)
    variance = 0
    for size in sizes:
        drops = [read(groups | {size: [c for c in CHAINS if c != drop]}) for drop in CHAINS]
        variance += 0.75 * sum((v - mean(drops)) ** 2 for v in drops)
    return {"mean": point, "chain_se": math.sqrt(variance)}


def summaries(data):
    def field(groups, size, key):
        return mean(data[size][c][key] for c in groups[size])

    def ratio(groups, size, key, calibrate):
        numerator = field(groups, size, key)
        if calibrate:
            numerator += field(groups, size, "native") - field(groups, size, "prefix")
        return numerator / (4**2.25 * field(groups, size // 4, "native"))

    result = {}
    for size in SIZES:
        row = {}
        for key in ("short", "rounded", "cool"):
            for calibrated in (False, True):
                metric = key + ("_calibrated" if calibrated else "_raw")
                row[metric] = jackknife(
                    (size, size // 4), lambda g: ratio(g, size, key, calibrated)
                )
        row["priced_rank_gain_per_threshold"] = jackknife(
            (size, size // 4),
            lambda g: field(g, size, "gain") / (4**2.25 * field(g, size // 4, "native")),
        )
        row["definite_winner_frequency"] = jackknife(
            (size,), lambda g: field(g, size, "definite_winner")
        )
        row["short_share"] = jackknife(
            (size,), lambda g: field(g, size, "short") / field(g, size, "prefix")
        )
        row["cooled_share"] = jackknife(
            (size,), lambda g: field(g, size, "cool") / field(g, size, "prefix")
        )
        result[size] = row
    aligned = {}
    for key in ("short", "rounded", "cool"):
        for calibrated in (False, True):
            metric = key + ("_calibrated" if calibrated else "_raw")
            aligned[metric] = jackknife(
                (16, 64, 256),
                lambda g: ratio(g, 64, key, calibrated) * ratio(g, 256, key, calibrated),
            )
    return {"retention": GAMMA, "sizes": result, "aligned_16_64_256": aligned, "chain_means": data}


if __name__ == "__main__":
    print(json.dumps(summaries(read_chain_data()), indent=2))

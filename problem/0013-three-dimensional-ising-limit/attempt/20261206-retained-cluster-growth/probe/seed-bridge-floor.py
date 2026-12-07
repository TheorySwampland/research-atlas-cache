"""Price observed three-bundle paths using the original, already replayed leaf reports."""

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
MIRROR = runpy.run_path(str(HERE / "seed-mirror.py"))
BETA = 0.221654626


def identity(row):
    return tuple(int(row[k]) for k in ("L", "chain", "sample", "axis", "left", "right"))


def original_reports():
    with gzip.open(HERE / "seed-mirror-rows.csv.gz", "rt") as source:
        unambiguous = {identity(row): int(row["ties_right"]) == 1 for row in csv.DictReader(source)}
    outer = {}
    for size in MIRROR["SIZES"]:
        for chain in range(4):
            archive = HERE / "data" / "two-port" / f"free-{size}-{chain}.jsonl.gz"
            with gzip.open(archive, "rt") as source:
                for frame, line in enumerate(islice(source, MIRROR["FRAMES"])):
                    rec = json.loads(line)
                    assert (rec["side"], rec["chain"], rec["sample"]) == (size, chain, frame)
                    outer[size, chain, frame] = {(a, b): n for a, b, n in rec["outer"]}
    result = defaultdict(list)
    with gzip.open(HERE / "seed-bridge-rows.csv.gz", "rt") as source:
        for row in csv.DictReader(source):
            key = identity(row)
            size, chain, frame, axis, left, right = key
            slots = [MIRROR["slot"](x) for x in (left, right)]
            indices = tuple(sorted(8 * p + i for p, i in slots))
            contacts = outer[size, chain, frame].get(indices, 0) if unambiguous.pop(key) else None
            direct, three = int(row["direct_open"]), int(row["three_bundles"])
            assert contacts is None or contacts > 0 or direct == 0
            mass = (int(row["mass_left"]) + int(row["mass_right"])) / 2
            entry = (chain, contacts, direct, three, mass)
            result[size, "all"].append(entry)
            if MIRROR["center"]({"axis": axis, "left": left}):
                result[size, "central"].append(entry)
    assert not unambiguous
    return result


def price(rows, beta_lower):
    retention = math.tanh(beta_lower) / -math.expm1(-2 * BETA)
    data = []
    for chain, contacts, direct, three, mass in rows:
        if contacts is None:
            baseline = retention * direct
            gain = retention**3 * three * (1 - direct)
        else:
            baseline = math.tanh(beta_lower * contacts)
            gain = retention**3 * (1 - baseline) * three
        data.append((chain, baseline, gain, mass))

    def estimate(entries):
        baseline = mean(b for _, b, _, _ in entries)
        gain = mean(g for _, _, g, _ in entries)
        neighbor_share = sum(g * m for _, _, g, m in entries) / sum(m for _, _, _, m in entries)
        return dict(
            direct=baseline,
            increment=gain,
            total=baseline + gain,
            increment_neighbor_mass_share=neighbor_share,
        )

    central = estimate(data)
    drops = [estimate([r for r in data if r[0] != chain]) for chain in range(4)]
    return {
        k: {
            "mean": v,
            "chain_se": math.sqrt(
                0.75 * sum((d[k] - mean(e[k] for e in drops)) ** 2 for d in drops)
            ),
        }
        for k, v in central.items()
    }


if __name__ == "__main__":
    result = {}
    for (size, geometry), rows in original_reports().items():
        result.setdefault(size, {})[geometry] = {
            name: price(rows, b) for name, b in (("native", BETA), ("auxiliary", math.atanh(0.2)))
        }
    print(json.dumps(result, indent=2))

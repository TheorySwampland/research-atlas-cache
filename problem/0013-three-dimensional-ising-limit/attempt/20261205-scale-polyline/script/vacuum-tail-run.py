#!/usr/bin/env python3
"""Sample ordinary double-sourceless current clusters at frozen dyadic masses."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import hashlib
import json
import math
from pathlib import Path
import statistics
import subprocess
import tempfile


SCRIPT = Path(__file__).resolve().parent
THRESHOLDS = tuple(2**i for i in range(16))
BANDS = ((16, 128), (16, 256), (16, 512), (16, 1024))
PARITY_KEYS = ("odd_single_tail", "odd_union_tail")
BETA = 0.221654626
SEED_NAMESPACE = "vacuum-tail-20261206-v1"


def jackknife(rows, measure):
    width = len(rows[0])
    total = [math.fsum(row[j] for row in rows) for j in range(width)]
    estimate = measure(total)
    if estimate is None:
        return {"mean": None, "se": None}
    leave_one = [measure([a - b for a, b in zip(total, row)]) for row in rows]
    if len(rows) < 2 or any(x is None for x in leave_one):
        return {"mean": estimate, "se": None}
    center = statistics.fmean(leave_one)
    variance = (len(rows) - 1) / len(rows) * math.fsum((x - center)**2 for x in leave_one)
    return {"mean": estimate, "se": math.sqrt(variance)}


def ratio(numerator, denominator):
    return numerator / denominator if denominator > 0 else None


def seeds(side, boundary, chain):
    def one(stream):
        domain = f"{SEED_NAMESPACE}/{side}/{boundary}/{chain}/{stream}".encode()
        return int.from_bytes(hashlib.sha256(domain).digest()[:8], "big")
    return [one(stream) for stream in range(5)]


def sample_chain(executable, boundary, side, burn, kept, lag, audit_every, measure_parity, chain):
    rng_seeds = seeds(side, boundary, chain)
    cmd = [executable, side, boundary, BETA, *rng_seeds, burn, kept, lag, audit_every]
    if measure_parity:
        cmd.append("parity")
    result = subprocess.run([str(arg) for arg in cmd], text=True, capture_output=True, check=True)
    mass_count = len(THRESHOLDS)
    n_roots = side**3 if boundary == "periodic" else 8
    half_count = kept // 2
    radius_cut = max(1, side // 4)
    halves = [
        {"draws": 0, "center_tail": [0] * mass_count, "largest_tail": [0] * mass_count,
         "fixed_tail": [0] * mass_count, "fixed_tail_far": [0] * mass_count,
         "largest_mass_sum": 0, "largest_mass_max": 0,
         "audit_count": 0, "current_window_sum": 0, "fk_window_sum": 0,
         "current_mass_sum": 0, "fk_mass_sum": 0}
        for _ in range(2)
    ]
    if measure_parity:
        for record in halves:
            record.update({key: [0] * mass_count for key in PARITY_KEYS})
    for i, line in enumerate(result.stdout.splitlines()):
        mass, radius, largest, curr_window, fk_window, fk_mass, *count = map(int, line.split(","))
        tail, largest_tail = count[:mass_count], count[mass_count:2 * mass_count]
        if (len(largest_tail) != mass_count or tail[0] != n_roots or not mass <= largest <= side**3
                or any(a < b for a, b in zip(tail, tail[1:]))
                or any(a < b for a, b in zip(tail, largest_tail))):
            raise RuntimeError(f"invalid sampler row {i}")
        record = halves[i >= half_count]
        record["draws"] += 1
        record["largest_mass_sum"] += largest
        record["largest_mass_max"] = max(record["largest_mass_max"], largest)
        for j, n in enumerate(THRESHOLDS):
            record["center_tail"][j] += tail[j]
            record["largest_tail"][j] += largest_tail[j]
            record["fixed_tail"][j] += mass >= n
            record["fixed_tail_far"][j] += mass >= n and radius >= radius_cut
        if measure_parity:
            single, union = count[2 * mass_count:3 * mass_count], count[3 * mass_count:]
            if (len(single) != mass_count or len(union) != mass_count
                    or single[0] != n_roots or union[0] != n_roots
                    or any(not a <= b <= c for a, b, c in zip(single, union, tail))):
                raise RuntimeError(f"invalid parity nesting in sampler row {i}")
            for key, parity_tail in zip(PARITY_KEYS, (single, union)):
                for j, value in enumerate(parity_tail):
                    record[key][j] += value
        if curr_window != -1:
            record["audit_count"] += 1
            record["current_window_sum"] += curr_window
            record["fk_window_sum"] += fk_window
            record["current_mass_sum"] += mass
            record["fk_mass_sum"] += fk_mass
    if sum(part["draws"] for part in halves) != kept:
        raise RuntimeError(f"expected {kept} measurements")
    return {"id": chain, "seed": rng_seeds, "half": halves}


def summarize(boundary, side, burn, kept, lag, audit_every, chains):
    roots = side**3 if boundary == "periodic" else 8
    aggregate = [
        {key: ([a + b for a, b in zip(one[key], two[key])] if isinstance(one[key], list)
               else max(one[key], two[key]) if key == "largest_mass_max"
               else one[key] + two[key]) for key in one}
        for one, two in (chain["half"] for chain in chains)
    ]

    def estimate(keys, measure, source=aggregate):
        rows = [[row[key] if isinstance(key, str) else row[key[0]][key[1]] for key in keys]
                for row in source]
        return jackknife(rows, measure)

    def tail_estimate(keys, measure, source=aggregate):
        result = estimate(keys, measure, source)
        if result["mean"] == 0:
            # An empty observed tail supplies no chain-jackknife uncertainty.
            result["se"] = None
        return result

    early, late = [[chain["half"][i] for chain in chains] for i in range(2)]
    tail = []
    for j, n in enumerate(THRESHOLDS):
        c = ("center_tail", j)
        fixed = ("fixed_tail", j)
        row = {
            "n": n,
            "n_over_volume": n / side**3,
            "root_equivalent_count": sum(record["center_tail"][j] for record in aggregate) / roots,
            "probability": tail_estimate([c, "draws"], lambda x: ratio(x[0], x[1] * roots)),
            "fixed_root_probability": tail_estimate([fixed, "draws"], lambda x: ratio(*x)),
            "fraction_from_maximum_mass": estimate([("largest_tail", j), c], lambda x: ratio(*x)),
            "fixed_root_fraction_reaching_L_over_4": estimate(
                [("fixed_tail_far", j), fixed], lambda x: ratio(*x)),
        }
        if j > 0:
            row["prefix_geometric_mean"] = tail_estimate(
                [c, "draws"], lambda x: (x[0] / (x[1] * roots))**(1 / j))
        if j + 1 < len(THRESHOLDS):
            nc = ("center_tail", j + 1)
            row["theta"] = tail_estimate([nc, c], lambda x: ratio(*x))
            row["theta_first_half"] = tail_estimate([nc, c], lambda x: ratio(*x), early)
            row["theta_second_half"] = tail_estimate([nc, c], lambda x: ratio(*x), late)
        tail.append(row)

    def band_geometry(key):
        bands = []
        for lower, upper in BANDS:
            first, last = THRESHOLDS.index(lower), THRESHOLDS.index(upper)
            measure = lambda x: (x[1] / x[0])**(1 / (last - first)) if x[0] > 0 else None
            keys = [(key, first), (key, last)]
            bands.append({
                "lower": lower, "upper": upper, "geometric_mean": tail_estimate(keys, measure),
                "first_half": tail_estimate(keys, measure, early),
                "second_half": tail_estimate(keys, measure, late),
            })
        return bands

    def parity_summary(key):
        rows = []
        for j, n in enumerate(THRESHOLDS):
            column = (key, j)
            row = {
                "n": n, "root_equivalent_count": sum(c[key][j] for c in aggregate) / roots,
                "probability": tail_estimate([column, "draws"], lambda x: ratio(x[0], x[1] * roots)),
                "fraction_of_full": tail_estimate([column, ("center_tail", j)], lambda x: ratio(*x)),
            }
            if j + 1 < len(THRESHOLDS):
                row["theta"] = tail_estimate([(key, j + 1), column], lambda x: ratio(*x))
            rows.append(row)
        return {"tail": rows, "band": band_geometry(key)}

    audit = {}
    for volume in ("window", "mass"):
        current, fk = f"current_{volume}_sum", f"fk_{volume}_sum"
        audit[volume] = {
            "current": estimate([current, "audit_count"], lambda x: ratio(*x)),
            "fk_product": estimate([fk, "audit_count"], lambda x: ratio(*x)),
            "paired_difference": estimate([current, fk, "audit_count"],
                                          lambda x: ratio(x[0] - x[1], x[2])),
        }
    result = {
        "boundary": boundary, "side": side, "draws": kept * len(chains), "kept_per_chain": kept,
        "burn": burn, "lag": lag, "audit_every": audit_every, "chains": len(chains),
        "audit_draws": sum(record["audit_count"] for record in aggregate), "root_count_per_draw": roots,
        "largest_mass_mean": estimate(["largest_mass_sum", "draws"], lambda x: ratio(*x)),
        "largest_mass_max": max(record["largest_mass_max"] for record in aggregate),
        "switching_audit": audit, "tail": tail, "band": band_geometry("center_tail"), "chain": chains,
    }
    if PARITY_KEYS[0] in aggregate[0]:
        result["parity"] = {key: parity_summary(key) for key in PARITY_KEYS}
    return result


def frozen_run(kind):
    if kind in ("small", "small-parity"):
        return [("free", 2, 384, 4096, 1, 1, 8)]
    if kind == "free":
        return [("free", side, burn, kept, 1, 4, 8) for side, burn, kept in (
            (16, 256, 2048), (24, 256, 1280), (32, 256, 1024),
            (48, 384, 640), (64, 384, 512))]
    if kind in ("free-large", "free-parity-large"):
        return [("free", 96, 512, 448, 1, 4, 8)]
    if kind == "free-parity":
        return [("free", side, burn, kept, 1, 4, 8) for side, burn, kept in (
            (32, 256, 1024), (48, 384, 640), (64, 384, 512))]
    return [("periodic", side, burn, kept, 1, 4, 8) for side, burn, kept in (
        (16, 256, 1280), (32, 256, 768), (48, 384, 512), (64, 384, 384))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=(
        "small", "small-parity", "free", "free-large", "free-parity", "free-parity-large", "periodic",
    ))
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--sides", type=int, nargs="+")
    parser.add_argument("--summarize-existing", action="store_true")
    args = parser.parse_args()
    output = SCRIPT.parent / "output" / f"vacuum-tail-{args.kind}-result.json"

    def write(rows):
        rows = sorted(rows, key=lambda row: row["side"])
        report = {"beta": BETA, "seed_namespace": SEED_NAMESPACE, "thresholds": THRESHOLDS,
                  "size": rows}
        output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")

    if args.summarize_existing:
        rows = json.loads(output.read_text())["size"]
        write([
            summarize(row["boundary"], row["side"], row["burn"], row["kept_per_chain"],
                      row["lag"], row["audit_every"], row["chain"])
            for row in rows
        ])
        return

    rows = json.loads(output.read_text())["size"] if output.exists() and args.sides else []
    with tempfile.TemporaryDirectory(prefix="vacuum-tail-") as directory, ThreadPoolExecutor(
        max_workers=args.workers
    ) as pool:
        exe = Path(directory) / "vacuum-tail"
        subprocess.run([
            "c++", "-O3", "-std=c++17", str(SCRIPT / "vacuum-tail-sampler.cpp"), "-o", str(exe),
        ], check=True)
        for boundary, side, burn, kept, lag, audit_every, chains in frozen_run(args.kind):
            if args.sides and side not in args.sides:
                continue
            print(f"{boundary} L={side} running {chains} chains x {kept} draws", flush=True)
            measure_parity = "parity" in args.kind
            worker = partial(sample_chain, exe, boundary, side, burn, kept, lag, audit_every, measure_parity)
            records = list(pool.map(worker, range(chains)))
            row = summarize(boundary, side, burn, kept, lag, audit_every, records)
            rows = [r for r in rows if r["side"] != side] + [row]
            write(rows)
            print(f"{boundary} L={side} " + ", ".join(
                f"{r['n']}={r['theta']['mean']:.4f}±{r['theta']['se']:.4f}"
                for r in row["tail"] if r.get("theta", {}).get("se") is not None
                and r["theta"]["mean"] > 0), flush=True)


if __name__ == "__main__":
    main()

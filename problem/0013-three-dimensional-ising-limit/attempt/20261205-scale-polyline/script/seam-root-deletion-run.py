"""Run independent chains for the complete-current-root deletion pilot."""

from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
from hashlib import sha256
import io
import json
from math import fsum, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
FORMAT = "seam-root-deletion/1"
REPLICAS = 8
# Each row gives the native burn, root draws and residual FK sweeps per replica.
PLAN = {8: (1024, 2048, 12), 16: (1024, 1024, 12), 32: (8192, 128, 32)}
CROSS_PLAN = {32: (4096, 64, 32)}


def replica_seed(side, replica, cross_only=False):
    design = ":cross" if cross_only else ""
    return int.from_bytes(sha256(f"{FORMAT}:{side}{design}:{replica}".encode()).digest()[:8], "big")


def parse_replica(side, seed, text, cross_only=False):
    rows = [
        (float(row["A"]), float(row["G1"]), float(row["G2"]),
         int(row["root_size"]), int(row["same_site"]),
         int(row["horizon1"]), int(row["horizon2"]), int(row["same_window"]))
        for row in csv.DictReader(io.StringIO(text), delimiter="\t")
    ]
    plan = CROSS_PLAN if cross_only else PLAN
    if len(rows) != plan[side][1] or any(not 0 <= row[0] <= 1 or row[4] > row[7] for row in rows):
        raise ValueError(f"Invalid draws for L={side}, seed {seed}")
    if any(row[7] if cross_only else row[0] == 0 for row in rows):
        raise ValueError(f"Invalid pair mass or sampling window for L={side}, seed {seed}")
    return seed, text, rows


def run_replica(job):
    binary, side, replica, cross_only = job
    seed = replica_seed(side, replica, cross_only)
    burn, draws, sweeps = (CROSS_PLAN if cross_only else PLAN)[side]
    command = [binary, str(side), str(seed), str(burn), str(draws), str(sweeps)]
    if cross_only:
        command.append("different-window")
    text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    return parse_replica(side, seed, text, cross_only)


def estimate(rows, side, native):
    total_weight = fsum(a for a, *_ in rows)
    first, second = (
        fsum(row[0] * row[index] for row in rows) / total_weight / native
        for index in (1, 2)
    )
    cross = fsum(a * g1 * g2 for a, g1, g2, *_ in rows) / total_weight / native**2
    mean = 1 - (first + second) / 2
    square = 1 - first - second + cross
    return {
        "G_I_YY": native,
        "EX": mean,
        "EX2": square,
        "EX2_over_EX": square / mean,
        "EX_from_G1": 1 - first,
        "EX_from_G2": 1 - second,
        "weighted_root_volume_fraction": fsum(row[0] * row[3] for row in rows) / total_weight / side**3,
        "weighted_same_source_site_fraction": fsum(row[0] * row[4] for row in rows) / total_weight,
    }


def estimates(rows, side, cross_rows):
    total_weight = fsum(row[0] for row in rows)
    native = total_weight / len(rows)
    by_window = {0: [], 1: []}
    for row in rows:
        by_window[row[7]].append(row)
    report = {"all": estimate(rows, side, native)}
    for index, label in enumerate(("different_window", "same_window")):
        subset = by_window[index]
        report[label] = estimate(subset, side, native)
        report[label]["weighted_source_group_share"] = fsum(row[0] for row in subset) / total_weight
    if cross_rows:
        report["augmented_different_window"] = estimate(by_window[0] + cross_rows, side, native)
    return report


def report(side, replicas, cross_replicas=()):
    all_rows = [row for replica in replicas for row in replica[2]]
    cross_rows = [row for replica in cross_replicas for row in replica[2]]
    pooled = estimates(all_rows, side, cross_rows)
    omitted = [
        estimates(
            [row for j, (_, _, rows) in enumerate(replicas) if j != i for row in rows],
            side,
            [row for j, (_, _, rows) in enumerate(cross_replicas) if j != i for row in rows],
        )
        for i in range(len(replicas))
    ]
    result = {}
    for group, values in pooled.items():
        result[group] = {}
        for key, value in values.items():
            leave_out = [replica[group][key] for replica in omitted]
            center = fsum(leave_out) / len(leave_out)
            se = sqrt((len(leave_out) - 1) / len(leave_out) * fsum((x - center)**2 for x in leave_out))
            result[group][key] = {"value": value, "replica_jackknife_se": se}
    burn, _, sweeps = PLAN[side]
    details = {
        "side": side,
        "seeds": [replica[0] for replica in replicas],
        "draws": len(all_rows),
        "burn_sweeps_per_native_chain": burn,
        "residual_sweeps_per_draw_and_replica": sweeps,
        "max_CFTP_horizon_sweeps": max(max(row[5:7]) for row in all_rows),
        "either_CFTP_horizon_zero_draws": sum(min(row[5:7]) == 0 for row in all_rows),
        "estimate": result["all"],
        "conditioned_on_source_window": {
            "same_window": dict(draws=sum(row[7] for row in all_rows), estimate=result["same_window"]),
            "different_window": dict(draws=sum(1 - row[7] for row in all_rows), estimate=result["different_window"]),
        },
    }
    if cross_rows:
        cross_burn, _, cross_sweeps = CROSS_PLAN[side]
        details["augmented_different_window"] = {
            "seeds": [replica[0] for replica in cross_replicas],
            "extra_proposals": len(cross_rows),
            "extra_cross_window_roots": sum(row[0] > 0 for row in cross_rows),
            "burn_sweeps_per_native_chain": cross_burn,
            "residual_sweeps_per_draw_and_replica": cross_sweeps,
            "max_CFTP_horizon_sweeps": max(max(row[5:7]) for row in cross_rows),
            "estimate": result["augmented_different_window"],
        }
    return details


def write_results(replicas_by_side, cross_by_side):
    raw = OUTPUT / "seam-root-deletion-pilot.tsv.gz"
    with gzip.GzipFile(raw, "wb", mtime=0) as compressed:
        replicas = [replica for design in (replicas_by_side, cross_by_side)
                    for group in design.values() for replica in group]
        for i, (_, text, _) in enumerate(replicas):
            compressed.write((text if i == 0 else text.split("\n", 1)[1]).encode())
    summary = {
        "format": FORMAT,
        "beta": .221654626,
        "boundary": "free",
        "window": "sum of the four native current-geometry windows, divided by four",
        "root": "source component of the complete union support of one sourced and one vacuum current",
        "outer_weight": "FK sum of squared total-window cluster masses (A); in different-window sampling, the pair mass B of all ordered cross-window connected pairs occupies the same raw column",
        "residual": "two independent exact starts from monotone single-site Ising heat-bath coupling from the past, with deterministic lexicographic sweeps; FK cluster-mass measurements follow each exact start",
        "normalization": "G_I(Y,Y) estimated by the pooled all-root mean of A, shared across source groups and recomputed in each jackknife replicate",
        "results": [report(side, replicas, cross_by_side.get(side, ())) for side, replicas in replicas_by_side.items()],
    }
    (OUTPUT / "seam-root-deletion-pilot.json").write_text(json.dumps(summary, indent=2) + "\n")


def main():
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / "seam-root-deletion-probe")
        subprocess.run(
            ["clang++", "-O3", "-std=c++17", "-Wno-return-type",
             str(HERE / "seam-root-deletion-probe.cpp"), "-o", binary],
            check=True,
        )
        with ThreadPoolExecutor(max_workers=8) as pool:
            jobs = [(binary, side, index, False) for side in PLAN for index in range(REPLICAS)]
            replicas = list(pool.map(run_replica, jobs))
            cross_jobs = [(binary, side, index, True) for side in CROSS_PLAN for index in range(REPLICAS)]
            cross_replicas = list(pool.map(run_replica, cross_jobs))
    write_results({
        side: replicas[i * REPLICAS:(i + 1) * REPLICAS]
        for i, side in enumerate(PLAN)
    }, {
        side: cross_replicas[i * REPLICAS:(i + 1) * REPLICAS]
        for i, side in enumerate(CROSS_PLAN)
    })


if __name__ == "__main__":
    main()

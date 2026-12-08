"""Replay native replicas and measure the BLUE double-contact identity."""

import argparse
import csv
import gzip
import hashlib
import json
import runpy
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations, islice
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SEPARATED = runpy.run_path(str(HERE / "separated-return.py"))
BRIDGE = SEPARATED["BRIDGE"]
SIDES, CHAINS, FRAMES, RADII, AUDIT_FIELDS = (
    SEPARATED[name] for name in ("SIDES", "CHAINS", "FRAMES", "RADII", "AUDIT_FIELDS")
)
PAIRS = tuple(combinations(CHAINS, 2))
SCOPES = ("central", "full")
FIELDS = ("L", "sample", "left", "right", "scope", "r", "blue_seed", "unlike", "count")
CUBE_FIELDS = (
    "L", "sample", "left", "right", "w", "blue_seed", "unlike", "simultaneous", "far",
    "cross_children", "overlap_square", "within_overlap_square",
)


def build_capture(directory):
    BRIDGE["native_header"](directory)
    header = directory / "seed-bridge-native.hpp"
    source = header.read_text()
    marker = "    using WindowObserver ="
    if source.count(marker) != 1:
        raise ValueError("native spin accessor instrumentation site changed")
    source = source.replace(marker, "    const auto &overlap_spins() const { return spin_; }\n" + marker)
    header.write_text(source)
    binary = directory / "overlap-energy-capture"
    subprocess.run(
        ["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
         HERE / "overlap-energy-capture.cpp", "-o", binary], check=True,
    )
    return binary


def spin_path(directory, L, chain):
    return directory / f"spin-{L}-{chain}.bin"


def audit_path(directory, L, chain):
    return directory / f"audit-{L}-{chain}.csv"


def verify_capture(directory, L, chain, frames):
    path = spin_path(directory, L, chain)
    log = audit_path(directory, L, chain)
    prior = BRIDGE["REPLAY"]["OLD_DATA"] / f"free-{L}-{chain}.csv"
    with prior.open() as stream:
        expected = [tuple(int(row[key]) for key in AUDIT_FIELDS)
                    for row in islice(csv.DictReader(stream), frames)]
    with log.open() as stream:
        actual = [tuple(map(int, line.split(","))) for line in stream]
    if actual != expected or len(actual) != frames or path.stat().st_size != frames * L**3:
        raise ValueError(f"native replay mismatch for L={L}, chain={chain}")
    return {
        "L": L,
        "chain": chain,
        "frames": frames,
        "seed": BRIDGE["REPLAY"]["sample_metadata"](L, chain)["seed"],
        "burn": BRIDGE["REPLAY"]["sample_metadata"](L, chain)["burn"],
        "audit_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
    }


def capture(binary, directory, L, chain, frames):
    meta = BRIDGE["REPLAY"]["sample_metadata"](L, chain)
    destination = audit_path(directory, L, chain)
    pending = destination.with_suffix(".pending")
    with pending.open("w") as log:
        subprocess.run([binary, str(L), str(meta["seed"]), str(meta["burn"]), str(frames),
                        spin_path(directory, L, chain)], stdout=log, check=True)
    pending.replace(destination)
    result = verify_capture(directory, L, chain, frames)
    print(f"Audited L={L}, chain={chain}, frames={frames}", flush=True)
    return result


def build_analyzer(directory):
    binary = directory / "overlap-energy-measure"
    subprocess.run(
        ["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
         HERE / "overlap-energy.cpp", "-o", binary], check=True,
    )
    return binary


def blue_seed(L, sample, left, right):
    domain = f"overlap-energy/blue/v1/{L}/{sample}/{left}/{right}"
    return int.from_bytes(hashlib.sha256(domain.encode()).digest()[:8], "big")


def pair_path(directory, L, left, right, cube=False):
    kind = "cube" if cube else "blue"
    return directory / f"{kind}-{L}-{left}-{right}.csv"


def measure(binary, directory, L, left, right, frames):
    seeds = "".join(f"{blue_seed(L, sample, left, right)}\n" for sample in range(frames))
    destination = pair_path(directory, L, left, right)
    pending = destination.with_suffix(".pending")
    cube = pair_path(directory, L, left, right, cube=True)
    cube_pending = cube.with_suffix(".pending")
    with pending.open("w") as stream:
        subprocess.run(
            [binary, str(L), str(frames), spin_path(directory, L, left), spin_path(directory, L, right),
             cube_pending, str(int((left, right) == PAIRS[0])), *map(str, RADII[L])],
            stdout=stream, input=seeds, text=True, check=True,
        )
    cube_pending.replace(cube)
    pending.replace(destination)
    print(f"Measured L={L}, pair={left},{right}, frames={frames}", flush=True)


def read_pair(directory, L, left, right, cube=False):
    with pair_path(directory, L, left, right, cube=cube).open() as stream:
        return [
            {"L": L, "left": left, "right": right}
            | {key: value if key == "scope" else int(value) for key, value in row.items()}
            for row in csv.DictReader(stream)
        ]


def read_archive(path):
    with gzip.open(path, "rt", newline="") as stream:
        return [
            {key: value if key == "scope" else int(value) for key, value in row.items()}
            for row in csv.DictReader(stream)
        ]


def summarize(rows, sides=SIDES, frames=FRAMES):
    identity_fields = FIELDS[:6]
    expected = {
        (L, sample, left, right, scope, r)
        for L in sides for sample in range(frames) for left, right in PAIRS
        for scope in SCOPES for r in RADII[L]
    }
    if len(rows) != len(expected) or {tuple(row[k] for k in identity_fields) for row in rows} != expected:
        raise ValueError("incomplete or duplicate frame/pair/shell archive")

    observations = {}
    totals, positive_pairs, unlike_counts = Counter(), Counter(), {}
    positive_indices = defaultdict(set)
    for row in rows:
        L, sample, left, right, scope, r = (row[k] for k in identity_fields)
        sites, available = SEPARATED["geometry"](L, "inner", r)
        count, unlike = row["count"], row["unlike"]
        if not (0 <= count <= min(available, unlike * (unlike - 1)) and count % 2 == 0
                and 0 <= unlike <= sites and row["blue_seed"] == blue_seed(L, sample, left, right)):
            raise ValueError(f"invalid count or seed for {(L, sample, left, right, scope, r)}")
        if unlike_counts.setdefault((L, sample, left, right), unlike) != unlike:
            raise ValueError("unlike count depends on scope or radius")
        observations[L, sample, left, right, scope, r] = count
        totals[L, scope, r, left, right] += count
        if count:
            positive_pairs[L, scope, r, left, right] += 1
            positive_indices[L, scope, r].add(sample)

    for (L, sample, left, right, scope, r), count in observations.items():
        if scope == "central" and count > observations[L, sample, left, right, "full", r]:
            raise ValueError("central BLUE graph has more returns than its extension")

    def selected(groups, L):
        return tuple(combinations(groups[L], 2))

    def value(groups, L, scope, r):
        pairs = selected(groups, L)
        available = SEPARATED["geometry"](L, "inner", r)[1]
        count = sum(totals[L, scope, r, left, right] for left, right in pairs)
        return 2 * r**3 * count / (available * frames * len(pairs))

    def delete_one(L, scope, r):
        return {drop: value({L: [c for c in CHAINS if c != drop]}, L, scope, r) for drop in CHAINS}

    jackknife = SEPARATED["RANK"]["jackknife"]

    def describe(L, scope, r):
        sites, available = SEPARATED["geometry"](L, "inner", r)
        return {
            "available_ordered_pairs_per_replica_pair_frame": available,
            "seam_bonds_per_replica_pair_frame": sites,
            "count": sum(totals[L, scope, r, left, right] for left, right in PAIRS),
            "positive_replica_pair_frames": sum(positive_pairs[L, scope, r, left, right] for left, right in PAIRS),
            "positive_native_frame_indices": len(positive_indices[L, scope, r]),
            "pair": {
                f"{left}-{right}": {
                    "count": totals[L, scope, r, left, right],
                    "positive_frames": positive_pairs[L, scope, r, left, right],
                }
                for left, right in PAIRS
            },
            "r_cubed_covariance": {
                **jackknife((L,), lambda groups: value(groups, L, scope, r)),
                "delete_one_chain": delete_one(L, scope, r),
            },
        }

    def contrast(before, after):
        a, r0 = before
        b, r1 = after
        widths = (a,) if a == b else (a, b)
        return {
            scope: jackknife(widths, lambda groups: value(groups, b, scope, r1) - value(groups, a, scope, r0))
            for scope in SCOPES
        }

    def contrast_report(steps):
        return {
            f"{a // 4}_{r0}_to_{b // 4}_{r1}": contrast((a, r0), (b, r1))
            for (a, r0), (b, r1) in steps
        }

    square_root = tuple((L, r) for L, r in SEPARATED["CORE"] if L in sides)
    fixed = tuple((256, r) for r in RADII[256]) if 256 in sides else ()
    return {
        "beta": 0.221654626,
        "frames_per_original_chain": frames,
        "chains_per_size": len(CHAINS),
        "replica_pair_frames_per_size": frames * len(PAIRS),
        "summary": {
            L: {scope: {r: describe(L, scope, r) for r in RADII[L]} for scope in SCOPES}
            for L in sides
        },
        "full_minus_central": {
            L: {r: jackknife((L,), lambda groups: value(groups, L, "full", r) - value(groups, L, "central", r))
                for r in RADII[L]}
            for L in sides
        },
        "square_root_contrasts": contrast_report(combinations(square_root, 2)),
        "fixed_ell_64_contrasts": contrast_report(combinations(fixed, 2)),
    }


def cube_widths(L):
    return tuple(w for w in (8, 16, 32, 64) if w <= L // 2)


def summarize_cubes(rows, sides=SIDES, frames=FRAMES):
    identity = CUBE_FIELDS[:5]
    expected = {
        (L, sample, left, right, w)
        for L in sides for sample in range(frames) for left, right in PAIRS for w in cube_widths(L)
    }
    if len(rows) != len(expected) or {tuple(row[k] for k in identity) for row in rows} != expected:
        raise ValueError("incomplete or duplicate frame/pair/cube archive")
    totals, positive = Counter(), Counter()
    metrics = {
        "variance_density": ("simultaneous", 2),
        "far_variance_density": ("far", 4),
        "cross_children_variance_density": ("cross_children", 2),
        "overlap_second_moment_density": ("overlap_square", 1),
        "child_overlap_second_moment_density": ("within_overlap_square", 1),
    }
    for row in rows:
        L, sample, left, right, w = (row[k] for k in identity)
        unlike, simultaneous, far, cross_children, overlap_square, within_overlap_square = (
            row[key] for key in CUBE_FIELDS[6:]
        )
        if not (0 <= unlike <= 3 * w**2 * (w - 1) and 0 <= simultaneous <= unlike**2
                and 0 <= 2 * far <= cross_children <= simultaneous - unlike and cross_children % 2 == 0
                and 0 <= overlap_square <= 8 * within_overlap_square <= w**6 and within_overlap_square % 4 == 0
                and row["blue_seed"] == blue_seed(L, sample, left, right)):
            raise ValueError(f"invalid cube count or seed for {(L, sample, left, right, w)}")
        overlap = isqrt(overlap_square)
        if overlap**2 != overlap_square or (overlap - w**3) % 2:
            raise ValueError(f"invalid overlap square for {(L, sample, left, right, w)}")
        for key, _ in metrics.values():
            totals[L, w, left, right, key] += row[key]
            positive[L, w, left, right, key] += row[key] > 0

    jackknife = SEPARATED["RANK"]["jackknife"]

    def value(groups, L, w, key, factor):
        pairs = tuple(combinations(groups[L], 2))
        count = sum(totals[L, w, left, right, key] for left, right in pairs)
        return factor * count / (len(pairs) * frames * w**3)

    def overlap_denominator(groups, L, w):
        overlap = value(groups, L, w, "overlap_square", 1)
        if not overlap:
            raise ValueError(f"zero mean squared overlap for L={L}, w={w}, chains={groups[L]}")
        return overlap

    def heat_ratio(groups, L, w):
        return value(groups, L, w, "cross_children", 2) / overlap_denominator(groups, L, w)

    def overlap_share(groups, L, w):
        return 1 - value(groups, L, w, "within_overlap_square", 1) / overlap_denominator(groups, L, w)

    ratios = {
        "cross_children_over_overlap": heat_ratio,
        "cross_children_overlap_share": overlap_share,
    }

    def estimate(L, read):
        return {
            **jackknife((L,), read),
            "delete_one_chain": {drop: read({L: [c for c in CHAINS if c != drop]}) for drop in CHAINS},
        }

    def describe(L, w):
        counts = {
            metric: {
                "count": sum(totals[L, w, left, right, key] for left, right in PAIRS),
                "positive_replica_pair_frames": sum(positive[L, w, left, right, key] for left, right in PAIRS),
                **estimate(L, lambda groups: value(groups, L, w, key, factor)),
            }
            for metric, (key, factor) in metrics.items()
        }
        return counts | {
            metric: estimate(L, lambda groups: ratio(groups, L, w))
            for metric, ratio in ratios.items()
        }

    def doubling(L, w):
        changes = {
            metric: jackknife(
                (L,), lambda groups: value(groups, L, 2*w, key, factor) - value(groups, L, w, key, factor)
            )
            for metric, (key, factor) in metrics.items()
        }
        return changes | {
            metric: estimate(L, lambda groups: ratio(groups, L, 2*w) - ratio(groups, L, w))
            for metric, ratio in ratios.items()
        }

    return {
        "summary": {L: {w: describe(L, w) for w in cube_widths(L)} for L in sides},
        "doubling_contrasts": {L: {f"{w}_to_{2*w}": doubling(L, w) for w in cube_widths(L)[:-1]} for L in sides},
    }


def write_archive(name, fields, rows):
    with gzip.open(HERE / name, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def collect(directory):
    cases = [(L, c) for L in SIDES for c in CHAINS]
    audits = [verify_capture(directory, L, c, FRAMES) for L, c in cases]
    rows = [row for L in SIDES for pair in PAIRS for row in read_pair(directory, L, *pair)]
    cubes = [row for L in SIDES for pair in PAIRS for row in read_pair(directory, L, *pair, cube=True)]
    report = summarize(rows)
    report["centered_cubes_full_blue"] = summarize_cubes(cubes)
    report["audit"] = {
        "native_fields": ["native_root_open", "native_second", "native_a1 through native_a256"],
        "original_native_integers_verified_per_frame": len(AUDIT_FIELDS),
        "native_frame_checks": len(cases) * FRAMES,
        "direct_coordinate_shell_checks": len(SIDES) * len(SCOPES),
        "chains": audits,
    }
    write_archive("overlap-energy-rows.csv.gz", FIELDS, rows)
    write_archive("overlap-energy-cube-rows.csv.gz", CUBE_FIELDS, cubes)
    (HERE / "overlap-energy-result.json").write_text(json.dumps(report, indent=2) + "\n")


def run(directory, jobs):
    capture_binary = build_capture(directory)
    analyzer = build_analyzer(directory)
    with ThreadPoolExecutor(jobs) as pool:
        cases = [(L, c) for L in reversed(SIDES) for c in CHAINS]
        list(pool.map(lambda case: capture(capture_binary, directory, *case, FRAMES), cases))
        tasks = [(L, *pair) for L in reversed(SIDES) for pair in PAIRS]
        list(pool.map(lambda task: measure(analyzer, directory, *task, FRAMES), tasks))
    collect(directory)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=8)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--collect-dir", type=Path, help="collect completed temporary analysis and validate native replay")
    source.add_argument("--aggregate", type=Path, help="recompute planar summaries from the final CSV.GZ archive")
    source.add_argument("--aggregate-cube", type=Path, help="recompute cube summaries from the final CSV.GZ archive")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if args.aggregate is not None:
        print(json.dumps(summarize(read_archive(args.aggregate)), indent=2))
    elif args.aggregate_cube is not None:
        print(json.dumps(summarize_cubes(read_archive(args.aggregate_cube)), indent=2))
    elif args.collect_dir is not None:
        collect(args.collect_dir)
    else:
        with TemporaryDirectory(prefix="overlap-energy-") as temp:
            run(Path(temp), args.jobs)


if __name__ == "__main__":
    main()

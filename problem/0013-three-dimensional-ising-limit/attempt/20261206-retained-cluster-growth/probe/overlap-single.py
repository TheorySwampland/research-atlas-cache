"""Predict joint FK overlap moments from mass histograms of single frozen replicas."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from array import array
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from itertools import combinations
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BRIDGE = runpy.run_path(str(HERE / "overlap-bridge.py"))
BULK = BRIDGE["BULK"]
SIDES, CHAINS, FRAMES, PAIRS, SCOPES, RANK = (BULK[k] for k in ("SIDES", "CHAINS", "FRAMES", "PAIRS", "SCOPES", "RANK"))
WIDTHS = BULK["widths"]
RANKS = ("all", "top1", "top4")
THETA, D = 0.75, 0.875
IDENTITY = ("L", "sample", "chain", "w", "scope")
COUNTS = ("clusters", "mass", "largest", "top4_mass", "square", "within")
MOMENTS = tuple(f"{name}_{rank}" for name in ("h", "moment") for rank in RANKS)
FIELDS = (*IDENTITY, *COUNTS, *MOMENTS)
ARCHIVE = HERE / "overlap-single-rows.csv.gz"


def decode(raw, L=None, chain=None):
    if L is not None:
        raw = raw | {"L": L, "chain": chain}
    ints = ("L", "sample", "chain", "w", *COUNTS)
    return {"scope": raw["scope"]} | {k: int(raw[k]) for k in ints} | {k: float(raw[k]) for k in MOMENTS}


def key(row):
    return tuple(row[k] for k in IDENTITY)


def label_path(directory, L, chain):
    path = directory / f"labels-{L}-{chain}.bin"
    if path.stat().st_size != FRAMES * 2 * max(WIDTHS(L))**3 * 4:
        raise ValueError(f"incomplete ES label archive at L={L}, chain={chain}")
    return path


def replay(labels, directory, jobs):
    binary = directory / "overlap-single"
    subprocess.run(
        ["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", HERE / "overlap-single.cpp", "-o", binary],
        check=True,
    )

    def measure(case):
        L, chain = case
        output = subprocess.check_output([binary, str(L), str(FRAMES), label_path(labels, L, chain)], text=True)
        return [decode(row, L, chain) for row in csv.DictReader(output.splitlines())]

    with ThreadPoolExecutor(jobs) as pool:
        return [row for group in pool.map(measure, ((L, c) for L in SIDES for c in CHAINS)) for row in group]


def direct_count(labels, side, w):
    low, mid, high = (side - w)//2, side//2, (side + w)//2
    bands = ((low, mid), (mid, high))
    children = []
    for x0, x1 in bands:
        for y0, y1 in bands:
            for z0, z1 in bands:
                child = Counter()
                for x in range(x0, x1):
                    for y in range(y0, y1):
                        base = (x * side + y) * side
                        child.update(labels[base + z0:base + z1])
                children.append(child)
    masses = Counter()
    for child in children:
        masses.update(child)
    within = Counter()
    for child in children:
        within.update({k: n*n for k, n in child.items()})
    ranked = sorted(masses, key=lambda k: (-masses[k], k))
    result = {
        "clusters": len(masses), "mass": sum(masses.values()), "largest": masses[ranked[0]],
        "top4_mass": sum(masses[k] for k in ranked[:4]), "square": sum(n*n for n in masses.values()),
        "within": sum(within.values()),
    }
    for name, keys in zip(RANKS, (ranked, ranked[:1], ranked[:4])):
        result[f"h_{name}"] = math.fsum((masses[k]**2 - within[k]) * masses[k]**(-.125) for k in keys) / w**3
        result[f"moment_{name}"] = math.fsum(masses[k]**1.75 for k in keys) / w**3
    return result


def audit_labels(labels, rows):
    observations = {key(r): r for r in rows}
    checks = 0
    for L in SIDES:
        side = max(WIDTHS(L))
        for chain, sample in ((0, 0), (3, 17)):
            with label_path(labels, L, chain).open("rb") as stream:
                stream.seek(sample * len(SCOPES) * side**3 * 4)
                for scope in SCOPES:
                    partition = array("I")
                    partition.fromfile(stream, side**3)
                    for w in WIDTHS(L):
                        ident = L, sample, chain, w, scope
                        expected = direct_count(partition, side, w)
                        actual = observations[ident]
                        if any(actual[k] != expected[k] for k in COUNTS) or any(
                            not math.isclose(actual[k], expected[k], rel_tol=2e-12, abs_tol=2e-13) for k in MOMENTS
                        ):
                            raise ValueError(f"direct one-replica histogram differs at {ident}")
                        checks += 1
    return checks


def summaries(rows):
    expected = {
        (L, sample, chain, w, scope)
        for L in SIDES for sample in range(FRAMES) for chain in CHAINS for w in WIDTHS(L) for scope in SCOPES
    }
    singles = {key(row): row for row in rows}
    if len(rows) != len(expected) or set(singles) != expected:
        raise ValueError("missing or duplicate single-copy frame/window rows")
    one = defaultdict(list)
    for (L, sample, chain, w, scope), row in singles.items():
        V = w**3
        m, sq, within = (row[k] for k in ("mass", "square", "within"))
        if not (m == V and 1 <= row["clusters"] <= V and 1 <= row["largest"] <= row["top4_mass"] <= V
                and V <= within <= sq <= V**2 and (sq - within) % 2 == 0
                and 0 <= row["h_top1"] <= row["h_top4"] * (1+1e-12)
                and row["h_top4"] <= row["h_all"] * (1+1e-12) <= (sq - within)/V * (1+2e-12)
                and math.isclose(row["largest"]**1.75 / V, row["moment_top1"], rel_tol=2e-12)):
            raise ValueError(f"invalid single-copy counts at {key(row)}")
        if not (row["moment_top1"] <= row["moment_top4"] * (1+1e-12)
                and row["moment_top4"] <= row["moment_all"] * (1+1e-12) <= sq/V * (1+2e-12)
                and row["moment_all"] >= 1-1e-12):
            raise ValueError(f"invalid single-copy moments at {key(row)}")
        if scope == "full":
            crop = singles[L, sample, chain, w, "cropped"]
            if (crop["clusters"] < row["clusters"] or any(crop[k] > row[k] for k in ("square", "within", "largest"))
                or crop["square"]-crop["within"] > sq-within or crop["moment_all"] > row["moment_all"]*(1+2e-12)):
                raise ValueError(f"completing the crop split a single-copy cluster at {key(row)}")
        one[L,w,scope,chain].append(row)
    one_means = {k: {name: mean(r[name] for r in group) for name in ("largest", *MOMENTS)} for k, group in one.items()}

    two = defaultdict(list)
    actual = {tuple(r[k] for k in BULK["IDENTITY"]): r for r in BULK["read_archive"](BULK["ARCHIVE"])}
    bridges = BRIDGE["read_archive"](BRIDGE["ARCHIVE"])
    BRIDGE["audit_previous"](bridges)
    expected_pairs = {
        (L, sample, a, b, w, scope) for L in SIDES for sample in range(FRAMES)
        for a, b in PAIRS for w in WIDTHS(L) for scope in SCOPES
    }
    if len(bridges) != len(expected_pairs) or {BRIDGE["key"](r) for r in bridges} != expected_pairs:
        raise ValueError("missing or duplicate previous pair/window rows")
    for bridge in bridges:
        L, sample, left, right, w, scope = BRIDGE["key"](bridge)
        r = actual[L,sample,left,right,w]
        moment = r[f"{scope}_fractional"]
        square, within, cross = (r[f"{scope}_{k}"] for k in ("square", "within", "cross"))
        for chain in (left, right):
            single = singles[L,sample,chain,w,scope]
            if not (square <= single["square"] and within <= single["within"]
                    and cross <= single["square"]-single["within"] and moment <= single["moment_all"]*w**3*(1+2e-12)):
                raise ValueError(f"joint cluster does not refine single partition at {(L,sample,chain,w,scope)}")
        two[L,w,scope,left,right].append((bridge["gain"]/w**3, moment/w**3, square))
    pair_means = {k: tuple(mean(x) for x in zip(*group)) for k, group in two.items()}

    @cache
    def values(L, w, scope, chains):
        pairs = tuple(combinations(chains, 2))
        g, M, _ = (mean(component) for component in zip(*(pair_means[L,w,scope,a,b] for a,b in pairs)))
        full_square = mean(pair_means[L,w,"full",a,b][2] for a,b in pairs)
        if min(g, M) <= 0:
            raise ValueError(f"reference moment is zero at {(L,w,scope,chains)}")

        def single_moments(name):
            chain_means = {c: one_means[L,w,scope,c][name] for c in chains}
            return mean(chain_means.values()), mean(chain_means[a] * chain_means[b] for a, b in pairs)

        largest, largest_product = single_moments("largest")
        concentration = largest_product / (w**3 * math.sqrt(full_square))
        result = {
            "actual_g": g, "actual_M": M, "largest_single_mass": largest,
            "largest_single_mass_over_w9_4": largest / w**2.25,
            "full_joint_second_moment": full_square,
            "largest_overlap_C": concentration, "largest_overlap_A_floor": concentration**2,
        }
        for rank in RANKS:
            for name, coefficient, actual_moment in (("h", THETA/(D*w**3), g), ("moment", w**(-3*THETA), M)):
                k = f"{name}_{rank}"
                avg, product = single_moments(k)
                estimate = coefficient * product
                stat = "g" if name == "h" else "M"
                result[k] = avg
                result[f"lower_{stat}_{rank}"] = estimate
                result[f"fraction_{stat}_{rank}"] = estimate / actual_moment
        for stat in ("g", "M"):
            for rank in RANKS[1:]:
                result[f"retained_{stat}_{rank}"] = result[f"lower_{stat}_{rank}"] / result[f"lower_{stat}_all"]
        return result

    def read(groups, L, w, scope, metric):
        return values(L, w, scope, tuple(groups[L]))[metric]

    def estimate(L, w, scope, metric):
        scorer = lambda g: read(g, L, w, scope, metric)
        return RANK["jackknife"]((L,), scorer) | {
            "delete_one_chain": {c: scorer({L: [x for x in CHAINS if x != c]}) for c in CHAINS}
        }

    def slope(start, stop, scope, metric, null=None):
        L,w = start
        K,v = stop
        hosts = (L,) if L == K else (L,K)
        def scorer(groups):
            a = read(groups, L, w, scope, metric)
            b = read(groups, K, v, scope, metric)
            return math.log(b/a)/math.log(v/w)
        for groups in ({L: CHAINS, K: CHAINS}, *({L: CHAINS, K: CHAINS, host: [c for c in CHAINS if c != drop]}
                                                for host in hosts for drop in CHAINS)):
            if min(read(groups, L, w, scope, metric), read(groups, K, v, scope, metric)) <= 0:
                return None
        point = RANK["jackknife"](hosts, scorer)
        return point if null is None else point | {"null": null, "minus_null": point["mean"] - null}

    growth_metrics = {"actual_g": -.375, "actual_M": 0.,
                      **{f"lower_g_{rank}": -.375 for rank in RANKS}, **{f"lower_M_{rank}": 0. for rank in RANKS},
                      **{f"fraction_{stat}_{rank}": None for stat in ("g", "M") for rank in RANKS}}

    def growth(start, stop):
        return {scope: {k: slope(start, stop, scope, k, null) for k, null in growth_metrics.items()}
                for scope in SCOPES}

    fixed_growth = {}
    for L in SIDES:
        widths = WIDTHS(L)
        steps = (*zip(widths[:-1], widths[1:]), (widths[0], widths[-1]))
        fixed_growth[L] = {f"{w}_to_{v}": growth((L,w), (L,v)) for w, v in steps}

    return {
        "theta": THETA, "d": D, "frames_per_chain": FRAMES, "chains_per_size": len(CHAINS),
        "joint_pair_rows_validated": len(bridges),
        "sizes": {
            L: {
                scope: {
                    w: {k: estimate(L, w, scope, k) for k in values(L, w, scope, tuple(CHAINS))}
                    for w in WIDTHS(L)
                }
                for scope in SCOPES
            }
            for L in SIDES
        },
        "fixed_host_growth_exponents": fixed_growth,
        "matched_host_growth_exponents": {
            f"{L}_{w}_to_{K}_{v}": growth((L,w), (K,v))
            for (L,w), (K,v) in combinations(((64,16), (128,32), (256,64)), 2)
        },
    }


def write(rows, exact_checks):
    report = summaries(rows)
    report["direct_single_copy_histograms_verified"] = exact_checks
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "overlap-single-result.json").write_text(json.dumps(report, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=8)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--labels", type=Path, help="read the frozen original-temperature ES labels")
    source.add_argument("--aggregate", type=Path, help="recompute statistics from the single-copy CSV.GZ archive")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt", newline="") as stream:
            rows = [decode(row) for row in csv.DictReader(stream)]
        print(json.dumps(summaries(rows), indent=2))
    else:
        with TemporaryDirectory(prefix="overlap-single-") as tmp:
            rows = replay(args.labels, Path(tmp), args.jobs)
        write(rows, audit_labels(args.labels, rows))


if __name__ == "__main__":
    main()

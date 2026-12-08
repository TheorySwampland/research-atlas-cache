"""Localize the exclusive contact mass in archived native face traces."""

import argparse
from array import array
import csv
import gzip
import json
import math
import runpy
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PAIR = runpy.run_path(str(HERE / "native-face-pair.py"))
SIDES, FRAMES, CHAINS, RANK = (PAIR[k] for k in ("SIDES", "FRAMES", "CHAINS", "RANK"))
ARCHIVE = HERE / "contact-geometry-rows.csv.gz"
IDENTITY = ("L", "sample", "chain")
CAPS = (0, 1, 2, 4, 8)
DIAMETERS = ("exclusive", *(f"diam_le{r}" for r in CAPS), "diam_large", "n_le4", "n_le16", "diam_large_n_le4")
SINGLE = (
    "single_far", "single_left", "single_right", "single_arms", "single_both", "single_opposite_first",
    "single_opposite_either", "single_both_opposite",
)
SHELLS = tuple(f"shell{j}" for j in range(6))
ARM_SHELLS = tuple(f"arm_shell{j}" for j in range(6))
SCALE_BANDS = {"single": ("scale_one", None), "at_most_four": ("scale_four", None),
               "five_to_sixteen": ("scale_sixteen", "scale_four"),
               "over_sixteen": ("scale_all", "scale_sixteen"), "all": ("scale_all", None)}
ENDPOINT_DENOMINATORS = {
    **{k: "diam_le0" for k in (*SINGLE, *SHELLS, *ARM_SHELLS)},
    "d2_far": "diam_le2",
    "far_n_le4": "n_le4",
    "far_n_le16": "n_le16",
    "far_all": "exclusive",
    "scale_one": "diam_le0",
    "scale_four": "n_le4",
    "scale_sixteen": "n_le16",
    "scale_all": "exclusive",
}
ENDPOINTS = tuple(ENDPOINT_DENOMINATORS)
METRICS = (*DIAMETERS, *ENDPOINTS)
FIELDS = (*IDENTITY, *METRICS, "overlap_hist")


def read_rows(stream):
    return [{k: int(r[k]) for k in (*IDENTITY, *METRICS)} | {"overlap_hist": r["overlap_hist"]}
            for r in csv.DictReader(stream)]


def shell_geometry(L):
    side = L // 4
    radius = math.floor(math.sqrt(side) + 0.5)
    offsets = range(1 - 2 * radius, 2 * radius)
    pairs = sum((side - abs(i)) * (side - abs(j)) for i in offsets for j in offsets
                if max(abs(i), abs(j)) >= radius)
    return radius, pairs / side**2


def build(directory, stem):
    binary = directory / stem
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    HERE / f"{stem}.cpp", "-o", binary], check=True)
    return binary


def audit_scale_frame(path, row):
    side = row["L"] // 4
    radius, _ = shell_geometry(row["L"])
    area = side**2
    samples = array("I")
    with path.open("rb") as stream:
        samples.fromfile(stream, 24 * area)
    coordinates = [divmod(k, side) for k in range(area)]
    counts = Counter()
    for slot in range(12):
        start = 2 * slot * area
        left = samples[start:start+area]
        right = samples[start+area:start+2*area]
        right_members = defaultdict(list)
        overlap = defaultdict(Counter)
        for site, (a, b) in enumerate(zip(left, right)):
            right_members[b].append(site)
            overlap[a][b] += 1
        for u, a in enumerate(left):
            ui, uj = coordinates[u]
            for b, n in overlap[a].items():
                if b == right[u]:
                    continue
                for v in right_members[b]:
                    vi, vj = coordinates[v]
                    if left[v] != a and radius <= max(abs(ui-vi), abs(uj-vj)) < 2*radius:
                        counts[n] += 1
    for name, cap in (("scale_one", 1), ("scale_four", 4), ("scale_sixteen", 16), ("scale_all", area)):
        if sum(v for n, v in counts.items() if n <= cap) != row[name]:
            raise ValueError(f"endpoint-first shell count differs at L={row['L']} in {name}")


def read_traces(directory, traces, jobs):
    binary = build(directory, "contact-geometry")

    def analyze(L):
        paths = [traces / f"inner-{L}-{c}.bin" for c in CHAINS]
        if any(p.stat().st_size != FRAMES * 24 * (L // 4)**2 * 4 for p in paths):
            raise ValueError(f"invalid native label length at L={L}")
        destination = directory / f"contact-{L}.csv"
        subprocess.run([binary, str(L), str(FRAMES), destination, *paths], check=True)
        with destination.open() as stream:
            rows = read_rows(stream)
        for c in (0, 1):
            row = next(r for r in rows if r["sample"] == 0 and r["chain"] == c)
            audit_scale_frame(paths[c], row)
        return rows

    with ThreadPoolExecutor(jobs) as pool:
        return [r for group in pool.map(analyze, SIDES) for r in group]


def recover_traces(directory, jobs):
    PAIR["BRIDGE"]["native_header"](directory)
    binary = build(directory, "native-face-pair")
    trials = [(L, c) for L in reversed(SIDES) for c in CHAINS]
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(lambda job: PAIR["capture"](binary, directory, *job), trials))


def key(row):
    return tuple(int(row[k]) for k in IDENTITY)


def check_previous(rows):
    with gzip.open(HERE / "contact-return-rows.csv.gz", "rt") as stream:
        saved = {key(r): r for r in csv.DictReader(stream)}
    for r in rows:
        ident = key(r)
        old = saved.pop(ident)
        for actual, reference in (("exclusive", "exclusive"), ("diam_le0", "exclusive_cap_1"),
                                  ("n_le4", "exclusive_cap_4"), ("n_le16", "exclusive_cap_16")):
            if r[actual] != int(old[reference]):
                raise ValueError(f"historic contact sum differs at {ident} in {actual}")
    if saved:
        raise ValueError("some historic contact rows are missing")


def summarize(rows):
    identities = {key(r) for r in rows}
    expected = {(L, i, c) for L in SIDES for i in range(FRAMES) for c in CHAINS}
    if len(rows) != len(expected) or identities != expected:
        raise ValueError("missing or duplicated frame")
    by_chain = {(L, c): Counter() for L in SIDES for c in CHAINS}
    histograms = {(L, c): Counter() for L in SIDES for c in CHAINS}
    for r in rows:
        L, _, c = key(r)
        diameters = [r[f"diam_le{j}"] for j in CAPS]
        far_shell = (L // 16).bit_length() - 1
        long_arm_shell = (L // 32).bit_length() - 1
        radius, _ = shell_geometry(L)
        overlap = Counter(dict(tuple(map(int, item.split(":"))) for item in r["overlap_hist"].split(";") if item))
        if not (
            0 <= min(r[k] for k in METRICS)
            and diameters == sorted(diameters)
            and diameters[-1] <= r["exclusive"]
            and r["diam_large"] + r[f"diam_le{L//32}"] == r["exclusive"]
            and r["diam_large_n_le4"] <= min(r["diam_large"], r["n_le4"])
            and diameters[0] <= r["n_le4"] <= r["n_le16"] <= r["exclusive"]
            and all(r[k] <= r[denominator] for k, denominator in ENDPOINT_DENOMINATORS.items())
            and r["single_arms"] <= min(r["single_left"], r["single_right"])
            and r["single_both"] <= min(r["single_far"], r["single_arms"])
            and r["single_opposite_first"] <= r["single_opposite_either"]
            and r["single_both_opposite"] <= min(r["single_both"], r["single_opposite_either"])
            and r["single_far"] <= r["d2_far"] <= r["diam_le2"]
            and r["single_far"] <= r["far_n_le4"] <= r["far_n_le16"] <= r["far_all"]
            and r["d2_far"] <= r["far_all"]
            and r["scale_one"] <= r["scale_four"] <= r["scale_sixteen"] <= r["scale_all"]
            and (radius.bit_count() != 1 or r["scale_one"] == r[f"shell{radius.bit_length()-1}"])
            and sum(r[k] for k in SHELLS) == diameters[0]
            and sum(r[k] for k in SHELLS[far_shell:]) == r["single_far"]
            and sum(r[k] for k in ARM_SHELLS) == diameters[0]
            and sum(r[k] for k in ARM_SHELLS[long_arm_shell:]) == r["single_arms"]
            and sum(overlap.values()) == r["exclusive"]
            and all(1 <= n <= (L // 4)**2 and w > 0 for n, w in overlap.items())
            and overlap[1] == diameters[0]
            and all(sum(w for n, w in overlap.items() if n <= cap) == r[f"n_le{cap}"] for cap in (4, 16))
        ):
            raise ValueError(f"impossible geometry count at {key(r)}")
        by_chain[L, c].update({k: r[k] for k in METRICS})
        histograms[L, c].update(overlap)

    def total(L, chains, name):
        return sum(by_chain[L, c][name] for c in chains)

    def read(L, chains, name):
        return total(L, chains, name) / (len(chains) * FRAMES * 12 * (L // 4)**2)

    def share(L, chains, name, denominator):
        return total(L, chains, name) / total(L, chains, denominator)

    geometry = {L: shell_geometry(L) for L in SIDES}

    def scaled_probability(L, chains, band):
        radius, pairs = geometry[L]
        upper, lower = SCALE_BANDS[band]
        mass = read(L, chains, upper)
        if lower is not None:
            mass -= read(L, chains, lower)
        return mass * radius**1.5 / pairs

    def overlap_statistics(L, chains):
        groups = sum((histograms[L, c] for c in chains), Counter())
        weight = sum(groups.values())
        running = 0
        for n, w in sorted(groups.items()):
            running += w
            if 2*running >= weight:
                return {"mean": sum(k*v for k, v in groups.items())/weight, "median": n}
        raise ValueError("empty weighted overlap histogram")

    sizes = {}
    for L in SIDES:
        radius, pairs = geometry[L]
        sizes[L] = {
            "mesoscopic_shell": {
                "radius": radius, "available_pairs_per_root": pairs,
                "scaled_probability_per_pair": {
                    band: RANK["jackknife"]((L,), lambda g: scaled_probability(L, g[L], band))
                    for band in SCALE_BANDS
                },
            },
            "mean_counts": {name: RANK["jackknife"]((L,), lambda g: read(L, g[L], name)) for name in METRICS},
            "diameter_share": {name: RANK["jackknife"]((L,), lambda g: share(L, g[L], name, "exclusive"))
                               for name in DIAMETERS[1:]},
            "endpoint_share": {name: RANK["jackknife"](
                (L,), lambda g: share(L, g[L], name, denominator))
                for name, denominator in ENDPOINT_DENOMINATORS.items()},
            "overlap_counts": {name: RANK["jackknife"]((L,), lambda g: overlap_statistics(L, g[L])[name])
                               for name in ("mean", "median")},
        }
    slopes = {}
    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        def present(name):
            return all(total(L, [c for c in CHAINS if c != drop], name) for L in (lo, hi) for drop in CHAINS)

        slopes[f"{lo//4}_to_{hi//4}"] = {
            name: RANK["jackknife"](
                (lo, hi), lambda g: math.log(read(hi, g[hi], name)/read(lo, g[lo], name))/math.log(hi/lo))
            if present(name) else None
            for name in METRICS
        }
    lo, hi = min(SIDES), max(SIDES)
    contrast = {
        band: {
            "difference": RANK["jackknife"]((lo, hi), lambda g:
                scaled_probability(hi, g[hi], band) - scaled_probability(lo, g[lo], band)),
            "exponent_in_radius": RANK["jackknife"]((lo, hi), lambda g:
                math.log(scaled_probability(hi, g[hi], band) / scaled_probability(lo, g[lo], band))
                / math.log(geometry[hi][0] / geometry[lo][0])),
        } for band in SCALE_BANDS
    }
    return {"sizes": sizes, "effective_exponents": slopes, "mesoscopic_scaled_contrast": contrast}


def write_archive(rows):
    check_previous(rows)
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "contact-geometry-result.json").write_text(json.dumps(result, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--traces", type=Path, help="read verified native label snapshots")
    source.add_argument("--aggregate", type=Path, help="summarize a frame archive")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            rows = read_rows(stream)
        check_previous(rows)
        print(json.dumps(summarize(rows), indent=2))
        return
    with TemporaryDirectory(prefix="contact-geometry-") as temp:
        directory = Path(temp)
        traces = args.traces
        if traces is None:
            recover_traces(directory, args.jobs)
            traces = directory
        rows = read_traces(directory, traces, args.jobs)
    write_archive(rows)


if __name__ == "__main__":
    main()

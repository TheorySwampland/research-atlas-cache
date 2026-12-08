"""Resolve native exclusive shell mass by contact multiplicity and diameter."""

import argparse
import csv
import gzip
import json
import runpy
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
GEOMETRY = runpy.run_path(str(HERE / "contact-geometry.py"))
SIDES, CHAINS, FRAMES, RANK = (GEOMETRY[k] for k in ("SIDES", "CHAINS", "FRAMES", "RANK"))
ARCHIVE = HERE / "contact-packet-rows.csv.gz"
RADII = {64: (4, 6, 8), 128: (4, 6, 8), 256: (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32)}
CORE = ((64, 4), (128, 6), (256, 8))
IDENTITY = ("L", "sample", "chain", "r")
BANDS = ("all", "single", "small", "large")
SECTORS = ("mid", "diam_le2", "diam_le4", "diam_le8", "diam_gt4", "diam_ge_half", "diam_gt4_ge_half")
FILTERS = ("", "_arms", "_block", "_block_arms")
PACKETS = ("two_long", "mid_cover4", "mid_cover2")
MEASURES = (*BANDS, *(name + suffix for name in SECTORS for suffix in FILTERS), *PACKETS)
FIELDS = (*IDENTITY, *MEASURES)


def read_rows(stream):
    return [{k: int(row[k]) for k in FIELDS} for row in csv.DictReader(stream)]


def replay(directory, traces, jobs):
    binary = GEOMETRY["build"](directory, "contact-packet")

    def analyze(L):
        paths = [traces / f"inner-{L}-{c}.bin" for c in CHAINS]
        if any(p.stat().st_size != FRAMES * 24 * (L//4)**2 * 4 for p in paths):
            raise ValueError(f"invalid native label length at L={L}")
        output = directory / f"packet-{L}.csv"
        subprocess.run([binary, str(L), str(FRAMES), output, *paths, *map(str, RADII[L])], check=True)
        with output.open() as stream:
            return read_rows(stream)

    with ThreadPoolExecutor(jobs) as pool:
        return [r for group in pool.map(analyze, SIDES) for r in group]


def ordered_pairs(side, r):
    offsets = range(1 - min(side, 2*r), min(side, 2*r))
    return sum((side - abs(i)) * (side - abs(j)) for i in offsets for j in offsets
               if max(abs(i), abs(j)) >= r)


@cache
def shell_geometry(L, r):
    ell = L // 4
    all_sites = ordered_pairs(ell, r)
    blocks = (ell // (2*r))**2
    same_block = blocks * ordered_pairs(2*r, r)
    return all_sites, same_block


def check_previous(rows):
    old_archive = HERE / "contact-geometry-rows.csv.gz"
    with gzip.open(old_archive, "rt") as stream:
        old = {(int(r["L"]), int(r["sample"]), int(r["chain"])): r for r in csv.DictReader(stream)}
    for r in rows:
        L, i, c, radius = (r[k] for k in IDENTITY)
        if (L, radius) not in CORE:
            continue
        reference = old.pop((L, i, c))
        want = {"all": int(reference["scale_all"]), "single": int(reference["scale_one"]),
                "small": int(reference["scale_four"]),
                "mid": int(reference["scale_sixteen"])-int(reference["scale_four"]),
                "large": int(reference["scale_all"])-int(reference["scale_sixteen"])}
        if any(r[k] != v for k, v in want.items()):
            raise ValueError(f"historic square-root shell differs at {(L, i, c)}")
    if old:
        raise ValueError("historic geometric frames not reproduced")
    for L, radius in CORE:
        _, old_d = GEOMETRY["shell_geometry"](L)
        if shell_geometry(L, radius)[0] / (L // 4)**2 != old_d:
            raise ValueError("historic geometry denominator differs")


def summarize(rows):
    expected = {(L, i, c, r) for L in SIDES for r in RADII[L] for i in range(FRAMES) for c in CHAINS}
    if len(rows) != len(expected) or {(r["L"], r["sample"], r["chain"], r["r"]) for r in rows} != expected:
        raise ValueError("missing or repeated frame-shell rows")
    totals = {(L, r, c): Counter() for L in SIDES for r in RADII[L] for c in CHAINS}
    for row in rows:
        L, sample, c, r = (row[k] for k in IDENTITY)
        all_sites, same_block = shell_geometry(L, r)
        if not (0 <= row["single"] <= row["small"] and row["all"] <= 12*all_sites
                and row["small"] + row["mid"] + row["large"] == row["all"]):
            raise ValueError(f"invalid multiplicity partition at {(L, sample, c, r)}")
        if not (0 <= row["two_long"] <= row["small"] - row["single"]
                and 0 <= row["mid_cover2"] <= row["mid_cover4"] <= row["diam_ge_half"]):
            raise ValueError(f"invalid diameter packet count at {(L, sample, c, r)}")
        for suffix in FILTERS:
            if not (row["diam_le4" + suffix] + row["diam_gt4" + suffix] == row["mid" + suffix]
                    and 0 <= row["diam_le2" + suffix] <= row["diam_le4" + suffix] <= row["diam_le8" + suffix]
                    <= row["mid" + suffix] and row["diam_ge_half" + suffix] <= row["mid" + suffix]
                    and row["diam_gt4_ge_half" + suffix] <= min(row["diam_ge_half" + suffix], row["diam_gt4" + suffix])):
                raise ValueError(f"invalid overlap diameter partition at {(L, sample, c, r, suffix)}")
        for name in SECTORS:
            full, arms, block, both = (row[name + suffix] for suffix in FILTERS)
            if not (0 <= both <= min(arms, block) <= max(arms, block) <= full
                    and block <= 12*same_block
                    and (L != 8*r or (block == full and both == arms))
                    and (r > 4 or (arms == full and both == block))):
                raise ValueError(f"invalid arm or block count at {(L, sample, c, r, name)}")
        totals[L, r, c].update({k: row[k] for k in MEASURES})

    @cache
    def summed(L, r, chosen, metric):
        return sum(totals[L, r, c][metric] for c in chosen)

    def scaled(L, r, chosen, metric, restrict=False):
        pair_counts = shell_geometry(L, r)
        return r**1.5 * summed(L, r, tuple(chosen), metric) / (len(chosen)*FRAMES*12*pair_counts[restrict])

    def ratio(L, r, chosen, num, den):
        return summed(L, r, tuple(chosen), num) / summed(L, r, tuple(chosen), den)

    def ratios(L, r):
        pairs = {k: "mid" for k in SECTORS[1:]}
        for k in SECTORS:
            pairs.update({k + suffix: k for suffix in FILTERS[1:]})
        drops = [tuple(c for c in CHAINS if c != lost) for lost in CHAINS]
        return {num: RANK["jackknife"]((L,), lambda g: ratio(L, r, g[L], num, den))
                for num, den in pairs.items() if all(summed(L, r, group, den) > 0 for group in drops)}

    def describe(L, r):
        all_sites, same_block = shell_geometry(L, r)
        ell = L // 4
        return {
            "available_pairs_per_root": all_sites / ell**2,
            "same_block_pairs_per_root": same_block / ell**2,
            "scaled": {m: RANK["jackknife"]((L,), lambda g: scaled(L, r, g[L], m)) for m in MEASURES},
            "block_scaled": {k: RANK["jackknife"]((L,), lambda g: scaled(L, r, g[L], k, restrict=True))
                             for k in MEASURES if k.endswith(("_block", "_block_arms"))},
            "shares": ratios(L, r),
        }

    def contrasts(settings):
        result = {}
        for (a, r0), (b, r1) in settings:
            sizes = (a,) if a == b else (a, b)
            for restrict, name in ((False, "scaled"), (True, "block_scaled")):
                measures = MEASURES if not restrict else [k for k in MEASURES if k.endswith(("_block", "_block_arms"))]
                key = f"{a//4}_{r0}_to_{b//4}_{r1}"
                result.setdefault(key, {})[name] = {
                    m: RANK["jackknife"](
                        sizes, lambda g: scaled(b, r1, g[b], m, restrict) - scaled(a, r0, g[a], m, restrict))
                    for m in measures
                }
        return result

    fixed = [(256, r) for r in (4, 6, 8, 12, 16)]
    fixed_changes = list(zip(fixed[:-1], fixed[1:])) + [((256, 4), (256, 8)), ((256, 4), (256, 16)),
                                                        ((256, 8), (256, 16))]
    same_radius = [((a, r), (b, r)) for a, b in ((64, 128), (128, 256), (64, 256)) for r in (4, 6, 8)]
    return {
        "sizes": {L: {r: describe(L, r) for r in RADII[L]} for L in SIDES},
        "square_root_contrasts": contrasts([(CORE[0], CORE[1]), (CORE[1], CORE[2]), (CORE[0], CORE[2])]),
        "fixed_parent_contrasts": contrasts(fixed_changes),
        "fixed_radius_contrasts": contrasts(same_radius),
    }


def write(rows):
    check_previous(rows)
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "contact-packet-result.json").write_text(json.dumps(result, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=3)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--traces", type=Path, help="read verified native labels")
    source.add_argument("--aggregate", type=Path, help="summarize an archived frame-shell table")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            rows = read_rows(stream)
        check_previous(rows)
        print(json.dumps(summarize(rows), indent=2))
        return
    with TemporaryDirectory(prefix="contact-packet-") as tmp:
        directory = Path(tmp)
        traces = args.traces or directory
        if args.traces is None:
            GEOMETRY["recover_traces"](directory, args.jobs)
        rows = replay(directory, traces, args.jobs)
    write(rows)


if __name__ == "__main__":
    main()

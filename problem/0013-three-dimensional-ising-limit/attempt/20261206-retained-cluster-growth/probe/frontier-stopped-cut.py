"""Price zero-step near-leaf attachment after removing selected passive interfaces."""

import argparse
import csv
import gzip
import json
import math
import runpy
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
CUTS = ("central_x", "all_x", "all_xy")
CAPS = (1, 2, 4, 8)
BINS = ("0", "1", "ge2")
PRICE = ("direct", "unweighted", "certified")
GAIN = tuple(f"gain_{k}" for k in BINS)
WEIGHTED = tuple(f"weighted_gain_{k}" for k in BINS)
COUNTS = tuple(f"gain_groups_{k}" for k in BINS) + ("max_gain_rank",)
READOUTS = CUTS + tuple(f"cap_{n}" for n in CAPS)
IDENTITY = ("L", "chain", "sample")
TOLERANCE = 1e-6


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-10, abs_tol=TOLERANCE)


def parse_cut(row, cols):
    tail = iter(cols)
    for cut in CUTS:
        amounts = {k: float(next(tail)) for k in PRICE + GAIN + WEIGHTED}
        counts = {k: int(next(tail)) for k in COUNTS}
        direct, unweighted, certified = (amounts[k] for k in PRICE)
        if (
            not 0 <= direct <= certified + TOLERANCE <= unweighted + 2*TOLERANCE
            or any(not math.isfinite(v) for v in amounts.values())
            or any(v < 0 for v in counts.values())
            or not close(sum(amounts[k] for k in GAIN), unweighted - direct)
            or not close(sum(amounts[k] for k in WEIGHTED), certified - direct)
            or not close(amounts["gain_0"], amounts["weighted_gain_0"])
            or not close(.5 * amounts["gain_1"], amounts["weighted_gain_1"])
            or not 0 <= amounts["weighted_gain_ge2"] <= .25*amounts["gain_ge2"] + TOLERANCE
        ):
            where = tuple(row[k] for k in IDENTITY)
            raise ValueError(f"inconsistent interface price at {where} for {cut}")
        row.update({f"{cut}_{k}": v for k, v in (amounts | counts).items()})
        if cut != "central_x":
            continue
        previous = {k: 0 for k in PRICE}
        for n in CAPS:
            values = {k: float(next(tail)) for k in PRICE}
            if (
                not values["direct"] <= values["certified"] + TOLERANCE
                <= values["unweighted"] + 2*TOLERANCE
                or any(not math.isfinite(values[k]) or values[k] < previous[k] - TOLERANCE
                       or values[k] > amounts[k] + TOLERANCE for k in PRICE)
            ):
                raise ValueError(f"nonmonotone arm cap {n} on the selected interface")
            row.update({f"cap_{n}_{k}": v for k, v in values.items()})
            previous = values

    if next(tail, None) is not None:
        raise ValueError("unexpected cut observer record length")
    direct = row["central_x_direct"]
    if any(not close(direct, row[f"{c}_direct"]) for c in CUTS):
        raise ValueError("direct baseline changed when deleting passive edges")
    if not (
        row["all_xy_unweighted"] <= row["all_x_unweighted"] + TOLERANCE
        <= row["central_x_unweighted"] + 2*TOLERANCE
    ):
        raise ValueError("unweighted response grew on a stricter mask")


def check_plane(rows):
    with gzip.open(HERE / "frontier-stopped-plane-rows.csv.gz", "rt") as stream:
        plane = {tuple(int(r[k]) for k in IDENTITY): r for r in csv.DictReader(stream)}
    for row in rows:
        identity = tuple(row[k] for k in IDENTITY)
        old = plane[identity]
        if (
            not close(row["central_x_direct"], float(old["direct_near"]))
            or not close(row["central_x_unweighted"], float(old["native_0"]))
        ):
            raise ValueError(f"the raw single-plane cut differs from the previous zero-step result at {identity}")


def ratio(numerators, denominators):
    a, b = sum(numerators.values()), sum(denominators.values())
    if b <= TOLERANCE:
        return {"mean": None, "chain_se": None}
    drops = [
        (a - numerators[c]) / (b - denominators[c]) for c in CHAINS
        if b - denominators[c] > TOLERANCE
    ]
    error = None
    if len(drops) == len(CHAINS):
        error = math.sqrt((len(CHAINS) - 1)/len(CHAINS) * sum((x - mean(drops))**2 for x in drops))
    return {"mean": a/b, "chain_se": error}


def summarize(rows):
    archived = RANK["read_chain_data"]()
    values_by_size = {}
    sizes = {}
    for L in SIZES:
        by_chain = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        fields = (
            ("m0",)
            + tuple(f"{m}_{k}" for m in READOUTS for k in PRICE)
            + tuple(f"{m}_{k}" for m in CUTS for k in GAIN + WEIGHTED + COUNTS)
        )
        values = {c: {k: mean(r[k] for r in by_chain[c]) for k in fields} for c in CHAINS}
        values_by_size[L] = values

        def estimate(key):
            return RANK["jackknife"]((L,), lambda g: mean(values[c][key] for c in g[L]))

        def delta(key, base=None):
            return {c: values[c][key] - (values[c][base] if base else 0) for c in CHAINS}

        sizes[L] = {}
        for cut in READOUTS:
            direct, unweighted, certified = (f"{cut}_{k}" for k in PRICE)
            row = {
                "mass": {k: estimate(f"{cut}_{k}") for k in PRICE},
                "share_of_unweighted": ratio(delta(certified), delta(unweighted)),
                "share_of_unweighted_gain": ratio(delta(certified, direct), delta(unweighted, direct)),
            }
            if cut in CUTS:
                row["gain_by_rank"] = {
                    k: {
                        "mass": estimate(f"{cut}_gain_{k}"),
                        "share": ratio(delta(f"{cut}_gain_{k}"), delta(unweighted, direct)),
                        "weighted_mass": estimate(f"{cut}_weighted_gain_{k}"),
                        "weighted_share_of_unweighted_gain": ratio(
                            delta(f"{cut}_weighted_gain_{k}"), delta(unweighted, direct)
                        ),
                        "mean_group_count": estimate(f"{cut}_gain_groups_{k}"),
                    }
                    for k in BINS
                }
                row["max_gain_rank"] = max(r[f"{cut}_max_gain_rank"] for g in by_chain.values() for r in g)
            sizes[L][cut] = row

    def growth(groups, L, cut, calibrated):
        values = values_by_size[L]
        numer = mean(values[c]["m0"] + values[c][f"{cut}_certified"] for c in groups[L])
        if calibrated:
            numer += mean(archived[L][c]["native"] - archived[L][c]["prefix"] for c in groups[L])
        return numer / (4**2.25 * mean(archived[L//4][c]["native"] for c in groups[L//4]))

    aligned = {}
    modes = (("raw", False), ("calibrated", True))
    for cut in READOUTS:
        for L in SIZES:
            sizes[L][cut]["with_m0"] = {
                name: RANK["jackknife"]((L, L//4), lambda g: growth(g, L, cut, mode))
                for name, mode in modes
            }
        if {64, 256} <= values_by_size.keys():
            aligned[cut] = {
                name: RANK["jackknife"](
                    (16, 64, 256), lambda g: growth(g, 64, cut, mode)*growth(g, 256, cut, mode)
                )
                for name, mode in modes
            }
    return {"sizes": sizes, "aligned_16_64_256": aligned, "chain_means": values_by_size}


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--cut",), parse_cut)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing cut observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-cut-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    check_plane(rows)
    result = summarize(rows)
    with gzip.open(HERE/"frontier-stopped-cut-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"frontier-stopped-cut-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

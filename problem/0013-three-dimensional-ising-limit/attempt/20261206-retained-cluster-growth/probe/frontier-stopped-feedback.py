"""Price projection and zero-field feedback bounds on the archived stopped prefixes."""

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
IDENTITY = ("L", "chain", "sample")
METRICS = ("projection_reweighted", "free_star_reweighted")
EXTRA = METRICS + ("upper_sq",)
GROUP_FIELDS = ("exits_in_component", "components", "gain", "reweighted_gain", "projection_sq_gain")
GROUP_VALUE = GROUP_FIELDS[1:]


def parse_feedback(row, cols):
    where = f"L={row['L']} chain={row['chain']} frame={row['sample']}"
    row.update(zip(EXTRA, map(float, cols[: len(EXTRA)]), strict=True))
    components = []
    tail = iter(cols[len(EXTRA) :])
    for k, count, gain, weighted, projection in zip(tail, tail, tail, tail, tail, strict=True):
        values = (int(k), int(count), float(gain), float(weighted), float(projection))
        entry = dict(zip(GROUP_FIELDS, values, strict=True))
        components.append(entry)

    def total(key):
        return math.fsum(e[key] for e in components)

    def same(a, b):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-7)

    raw = row["star_aux"] - row["direct_aux"]
    weighted = row["free_star_reweighted"] - row["direct_aux"]
    diagonal_sq = (row["diagonal_aux"] - row["m0"]) ** 2
    projection_sq = diagonal_sq + total("projection_sq_gain")
    ordered_counts = sorted({e["exits_in_component"] for e in components})
    if (
        [e["exits_in_component"] for e in components] != ordered_counts
        or any(
            e["exits_in_component"] <= 0
            or e["components"] <= 0
            or not -1e-8 <= e["reweighted_gain"] <= e["gain"] + 1e-8
            or e["projection_sq_gain"] < -1e-8
            or (e["exits_in_component"] == 1 and not same(e["gain"], e["reweighted_gain"]))
            for e in components
        )
        or total("components") != row["passive_exits"]
        or sum(e["exits_in_component"] * e["components"] for e in components) != row["exits"]
        or not same(raw, total("gain"))
        or not same(weighted, total("reweighted_gain"))
        or not same(row["projection_reweighted"], row["m0"] + math.sqrt(projection_sq))
        or projection_sq - row["upper_sq"] > max(1e-6, 1e-9 * projection_sq)
        or any(not math.isfinite(row[key]) for key in EXTRA)
    ):
        raise ValueError(f"inconsistent feedback readout at {where}")
    row["feedback_groups"] = components
    row["single_gain_fraction"] = (
        sum(e["gain"] for e in components if e["exits_in_component"] == 1) / raw
        if raw > 1e-8
        else None
    )


def verify_original(rows):
    with gzip.open(HERE / "frontier-stopped-rows.csv.gz", "rt") as stream:
        old = {tuple(int(r[k]) for k in IDENTITY): r for r in csv.DictReader(stream)}
    for row in rows:
        identity = tuple(row[k] for k in IDENTITY)
        expected = old.pop(identity)
        for key, saved in expected.items():
            current = row[key]
            if isinstance(current, int):
                same = current == int(saved)
            else:
                same = math.isclose(current, float(saved), rel_tol=1e-13, abs_tol=1e-10)
            if not same:
                raise ValueError(f"previous stop row differs at {identity} for {key}")
    if old:
        raise ValueError("previous stop rows missing")


def feedback_summary(rows, base):
    def diagnostic(r):
        return {
            "m0": r["m0"],
            "projection_gain": r["projection_reweighted"] - r["diagonal_aux"],
            "free_gain": r["free_star_reweighted"] - r["direct_aux"],
            "original_gain": r["star_aux"] - r["direct_aux"],
            "upper_sq": r["upper_sq"],
        }

    result = {}
    for L in SIZES:
        by_chain = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        data = {}
        for c, group in by_chain.items():
            values = [diagnostic(r) for r in group]
            data[c] = {key: mean(r[key] for r in values) for key in values[0]}
        components = {
            c: [e for r in group for e in r["feedback_groups"]] for c, group in by_chain.items()
        }

        def threshold(g):
            return 4**2.25 * mean(base["chain_means"][L // 4][c]["native"] for c in g[L // 4])

        def measure(key, power):
            return RANK["jackknife"](
                (L, L // 4), lambda g: mean(data[c][key] for c in g[L]) / threshold(g) ** power
            )

        def by_multiplicity(predicate):
            count = {
                c: {
                    k: math.fsum(e[k] for e in group if predicate(e["exits_in_component"]))
                    / len(by_chain[c])
                    for k in GROUP_VALUE
                }
                for c, group in components.items()
            }

            def value(g, key):
                return mean(count[c][key] for c in g[L])

            def normalized(key, power):
                return RANK["jackknife"](
                    (L, L // 4), lambda g: value(g, key) / threshold(g) ** power
                )

            return {
                "components": RANK["jackknife"]((L,), lambda g: value(g, "components")),
                "gain": normalized("gain", 1),
                "reweighted_gain": normalized("reweighted_gain", 1),
                "projection_sq_gain": normalized("projection_sq_gain", 2),
                "share_of_original_gain": RANK["jackknife"](
                    (L,), lambda g: value(g, "gain") / mean(data[c]["original_gain"] for c in g[L])
                ),
                "reweighted_share_of_original_gain": RANK["jackknife"](
                    (L,),
                    lambda g: (
                        value(g, "reweighted_gain") / mean(data[c]["original_gain"] for c in g[L])
                    ),
                ),
            }

        multiplicities = sorted({e["exits_in_component"] for g in components.values() for e in g})
        result[L] = {
            "paired_projection_gain": measure("projection_gain", 1),
            "paired_free_gain": measure("free_gain", 1),
            "original_passive_gain": measure("original_gain", 1),
            "upper_sq_per_threshold_sq": measure("upper_sq", 2),
            "upper_mean_per_threshold": RANK["jackknife"](
                (L, L // 4),
                lambda g: (
                    (
                        mean(data[c]["m0"] for c in g[L])
                        + math.sqrt(mean(data[c]["upper_sq"] for c in g[L]))
                    )
                    / threshold(g)
                ),
            ),
            "reweighted_share_of_original_gain": RANK["jackknife"](
                (L,),
                lambda g: (
                    mean(data[c]["free_gain"] for c in g[L])
                    / mean(data[c]["original_gain"] for c in g[L])
                ),
            ),
            "by_exit_count": {k: by_multiplicity(lambda n: n == k) for k in multiplicities},
            "four_or_more_exits": by_multiplicity(lambda n: n >= 4),
        }
    return result


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--feedback",), parse_feedback)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument(
        "--replay-directory", type=Path, help="reuse existing feedback observer CSV"
    )
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-feedback-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    verify_original(rows)
    result = STOPPED["summarize"](rows, STOPPED["METRICS"] + METRICS)
    result["feedback"] = feedback_summary(rows, result)
    with gzip.open(HERE / "frontier-stopped-feedback-rows.csv.gz", "wt", newline="") as stream:
        fields = tuple(k for k in rows[0] if k != "feedback_groups")
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    with gzip.open(
        HERE / "frontier-stopped-feedback-components.csv.gz", "wt", newline=""
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=IDENTITY + GROUP_FIELDS)
        writer.writeheader()
        for row in rows:
            identity = {k: row[k] for k in IDENTITY}
            writer.writerows(identity | e for e in row["feedback_groups"])
    (HERE / "frontier-stopped-feedback-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

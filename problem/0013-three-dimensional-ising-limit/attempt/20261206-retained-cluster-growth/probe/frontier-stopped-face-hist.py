"""Price finite marking budgets from weighted native central-face crossing histograms."""

import argparse
import csv
import gzip
import json
import math
import runpy
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
IDENTITY = ("L", "s", "chain", "sample")
COLUMNS = (*IDENTITY, "axis", "direction", "n", "c", "weight", "axis_open")


def parse_histogram(row, cols):
    if len(cols) < 3 or (len(cols) - 3) % 4:
        raise ValueError("incomplete face histogram record")
    area, slab = row["L"]**2, row["L"]**2*row["s"]
    all_open = tuple(map(int, cols[:3]))
    if any(not 0 <= n <= area for n in all_open):
        raise ValueError("raw center-plane crossing count exceeds its physical capacity")
    bins = []
    previous = None
    tail = iter(map(int, cols[3:]))
    for face, n, c, w in zip(tail, tail, tail, tail, strict=True):
        key = (face, n, c)
        if (
            not 0 <= face < 6 or not 1 <= n <= min(c, all_open[face//2])
            or c > area or not 0 < w <= c*slab or w % c
            or (previous is not None and previous >= key)
        ):
            raise ValueError(f"invalid face histogram bin at {tuple(row[k] for k in IDENTITY)}")
        bins.append((face, n, c, w))
        previous = key
    row["all_center_open"] = all_open
    row["bins"] = bins


def validate_and_flatten(frames):
    key = lambda row: tuple(int(row[k]) for k in IDENTITY)
    with gzip.open(HERE / "frontier-stopped-face-rows.csv.gz", "rt") as stream:
        totals = {key(row): int(row["native"]) for row in csv.DictReader(stream)}
    original_path = STOPPED["REPLAY"]["OLD_DATA"]
    center = {}
    for L in SIZES:
        for c in CHAINS:
            with (original_path / f"free-{L}-{c}.csv").open() as stream:
                for i, row in enumerate(csv.DictReader(stream)):
                    if i >= STOPPED["FRAMES"]:
                        break
                    center[L, L//4, c, i] = int(row["native_root_open"])

    output = []
    for frame in frames:
        k = key(frame)
        opens = frame["all_center_open"]
        if sum(opens) != center[k] or sum(w for _, _, _, w in frame["bins"]) != totals[k]:
            raise ValueError(f"native mass or native open bond mismatch at {k}")
        for face, n, c, w in frame["bins"]:
            entry = dict(zip(IDENTITY, k, strict=True))
            entry.update(axis=face//2, direction=1 if face%2==0 else -1, n=n, c=c, weight=w,
                         axis_open=opens[face//2])
            output.append(entry)
    return output


@cache
def hit_probability(population, crossing, budget):
    if not 0 <= crossing <= population or not 0 <= budget <= population:
        raise ValueError("marking budget or crossing count outside the physical plane")
    if not crossing or not budget:
        return 0.
    if population - crossing < budget:
        return 1.
    # By symmetry the miss probability tests the smaller of the two sets.
    short, long = sorted((crossing, budget))
    log_miss = math.fsum(math.log1p(-long/(population-j)) for j in range(short))
    return -math.expm1(log_miss)


def quantile(hist, q):
    threshold = q*sum(hist.values())
    cumulative = 0
    for n, w in sorted(hist.items()):
        cumulative += w
        if cumulative >= threshold:
            return n
    raise ValueError("no weighted crossing counts")


def summarize(rows, extra_budgets=()):
    hist = defaultdict(Counter)
    frame = defaultdict(Counter)
    for row in rows:
        hist[row["L"], row["chain"]][row["n"]] += row["weight"]
        frame[row["L"]][row["chain"], row["sample"]] += row["weight"]

    @cache
    def pool(L, chains):
        result = Counter()
        for c in chains:
            result.update(hist[L,c])
        if not result:
            raise ValueError(f"empty face-window weight at L={L}")
        return result

    @cache
    def capture(L, chains, budget):
        by_n = pool(L, chains)
        return math.fsum(w*hit_probability(L**2, n, budget) for n,w in by_n.items()) / sum(by_n.values())

    def weighted_mean_n(L, chains):
        by_n = pool(L, chains)
        return sum(n*w for n,w in by_n.items()) / sum(by_n.values())

    @cache
    def half_budget(L, chains):
        low, high = 0, L**2
        while high - low > 1:
            k = (low + high)//2
            if capture(L, chains, k) >= .5:
                high = k
            else:
                low = k
        a, b = capture(L, chains, low), capture(L, chains, high)
        return low + (.5-a)/(b-a)

    result = {}
    for L in SIZES:
        s = L // 4
        def estimate(read):
            return RANK["jackknife"]((L,), lambda g: read(tuple(g[L])))

        budgets = {}
        for exponent in (.5, 2/3, .75):
            k = math.ceil(s**exponent)
            budgets[str(exponent)] = {"r": k, **estimate(lambda groups: capture(L, groups, k))}
        extra = {}
        for requested in extra_budgets:
            k = min(requested, L**2)
            extra[str(requested)] = {"r": k, **estimate(lambda groups: capture(L, groups, k))}
        full_hist = pool(L, CHAINS)
        all_weight = sum(full_hist.values())
        mode_n = max(sorted(full_hist), key=full_hist.get)
        max_frame = max(frame[L], key=frame[L].get)
        chain_weight = {c: sum(hist[L,c].values()) for c in CHAINS}
        max_chain = max(chain_weight, key=chain_weight.get)
        result[L] = {
            "s": s,
            "total_pair_weight": all_weight,
            "half_budget": estimate(lambda groups: half_budget(L, groups)),
            "fixed_exponent_hit": budgets,
            "extra_fixed_budgets": extra,
            "weighted_mean_n": estimate(lambda groups: weighted_mean_n(L, groups)),
            "weighted_median_n": estimate(lambda groups: quantile(pool(L, groups), .5)),
            "weighted_quantiles_n": {q: quantile(full_hist, q) for q in (.25, .5, .75)},
            "modal_n": {"n": mode_n, "share": full_hist[mode_n]/all_weight},
            "heaviest_frame": {
                "chain": max_frame[0], "sample": max_frame[1],
                "weight_share": frame[L][max_frame]/all_weight,
            },
            "heaviest_chain": {"chain": max_chain, "weight_share": chain_weight[max_chain]/all_weight},
        }

    slopes, crossing_slopes = {}, {}
    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        if lo not in result or hi not in result:
            continue
        def exponent(groups):
            return math.log(half_budget(hi, tuple(groups[hi])) / half_budget(lo, tuple(groups[lo]))) / math.log(hi/lo)
        slopes[f"{lo//4}_to_{hi//4}"] = RANK["jackknife"]((lo,hi), exponent)
        crossing_slopes[f"{lo//4}_to_{hi//4}"] = RANK["jackknife"](
            (lo,hi), lambda groups: math.log(weighted_mean_n(hi,tuple(groups[hi])) /
                                            weighted_mean_n(lo,tuple(groups[lo]))) / math.log(hi/lo)
        )
    return {"sizes": result, "effective_budget_exponent": slopes, "effective_mean_crossing_exponent": crossing_slopes}


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--face-hist",), parse_histogram)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument("--replay-directory", type=Path, help="reuse existing histogram observer CSV")
    inputs.add_argument("--histogram", type=Path, help="read the already compressed sufficient statistics")
    parser.add_argument("--budget", type=int, action="append", default=[], help="evaluate a fixed budget at each width")
    args = parser.parse_args()
    if any(k < 0 for k in args.budget):
        parser.error("budgets must be nonnegative")

    if args.histogram is not None:
        with gzip.open(args.histogram, "rt") as stream:
            rows = [{k: int(r[k]) for k in COLUMNS} for r in csv.DictReader(stream)]
        print(json.dumps(summarize(rows, args.budget), indent=2))
        return

    if args.replay_directory is not None:
        frames = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-face-hist-") as temp:
            directory = Path(temp)
            frames = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](frames)
    rows = validate_and_flatten(frames)
    result = summarize(rows, args.budget)
    with gzip.open(HERE / "frontier-stopped-face-hist-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-face-hist-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

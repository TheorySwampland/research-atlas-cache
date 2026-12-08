"""Pool independent contact means with native overlap-collision moments."""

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
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
MARKED = runpy.run_path(str(HERE / "marked-native-face.py"))
SIDES, FRAMES, CHAINS, RANK, SLOTS, PAIR = (MARKED[k] for k in ("SIDES", "FRAMES", "CHAINS", "RANK", "SLOTS", "PAIR"))
GAMMAS = ("0", "half", "1")
EVENTS = (0, 1, 2)
HORIZON = 7
INTS = ("L", "s", "sample", "left", "right", "H", "cut")
MOMENTS = ("P", "Y", "F0", "R0", "Fhalf", "Rhalf", "F1", "R1")
DYADIC = tuple(i for j in range(HORIZON) for i in (f"Fd{j}", f"Rd{j}"))
POWERS = {"0": 0., "half": .5, "7_12": 7/12, "1": 1.}
UNCONDITIONAL = tuple(k for suffix in POWERS for k in ("Aun" + suffix, "Yun" + suffix))
FAR = ("farP", "farYhalf", "farY7_12", "farY1")
FIELDS = (*INTS, "chi", "marked_one", *MOMENTS, *DYADIC, *UNCONDITIONAL, *FAR)
ALL_MOMENTS = (*MOMENTS, *DYADIC, *UNCONDITIONAL, *FAR)
ARCHIVE = HERE / "native-face-collision-rows.csv.gz"


def cutoff(s, H):
    if H < 2:
        return (1, s)[H]
    return next(a for a in range(s, s*s + 1) if a**4 >= s**5)


def read_rows(stream):
    return [{k: (int(r[k]) if k in INTS else float(r[k])) for k in FIELDS} for r in csv.DictReader(stream)]


def direct_moments(left, right, cut, depth):
    a, b = Counter(left), Counter(right)
    side = math.isqrt(len(left))
    low, high = Counter(left[:len(left)//4]), Counter(right[3*len(right)//4:])
    if side % 4:
        raise ValueError("quarter-face ruler requires side divisible by four")
    left_clusters = {u for u, weight in a.items() if weight >= cut}
    weights = {k: [] for k in ALL_MOMENTS}
    captured, far = Counter(), Counter()
    weights["P"].extend(a[u] for u in left_clusters)
    for (u, v), n in Counter(zip(left, right, strict=True)).items():
        captured[u] += b[v]
        far[u] += high[v]
        if u not in left_clusters:
            continue
        weights["Y"].append(a[u] * b[v])
        for gamma, name in zip((0., .5, 1.), GAMMAS, strict=True):
            weights["F" + name].append(a[u] * n * b[v]**gamma)
            weights["R" + name].append(a[u] * n**2 * b[v]**(2*gamma - 1))
        for j in range(depth + 1):
            if b[v] >= 1 << j:
                weights[f"Fd{j}"].append(a[u] * n)
                weights[f"Rd{j}"].append(a[u] * n**2)
    for u, weight in a.items():
        for suffix, theta in POWERS.items():
            weights["Aun" + suffix].append(weight * weight**theta)
            weights["Yun" + suffix].append(weight * captured[u]**theta)
            if suffix == "0":
                weights["farP"].append(4 * low[u] * (far[u] > 0))
            else:
                weights["farY" + suffix].append(4 * low[u] * far[u]**theta)
    return {k: math.fsum(v) for k, v in weights.items()}


def audit_labels(rows, traces, L):
    area = (L // 4)**2
    samples = []
    for path in traces:
        record = array("I")
        with path.open("rb") as stream:
            record.fromfile(stream, 2 * SLOTS * area)
        samples.append(record)
    for row in rows:
        if row["sample"] or (row["left"], row["right"]) not in ((0, 0), (0, 1), (1, 0)):
            continue
        a, b = samples[row["left"]], samples[row["right"]]
        per_slot = [direct_moments(a[2*j*area:(2*j + 1)*area], b[(2*j + 1)*area:(2*j + 2)*area],
                                   row["cut"], row["s"].bit_length() - 1) for j in range(SLOTS)]
        for k in ALL_MOMENTS:
            x = math.fsum(v[k] for v in per_slot) / (SLOTS * area)
            if not math.isclose(row[k], x, abs_tol=1e-12, rel_tol=1e-12):
                raise ValueError(f"direct overlap count disagrees at {(L, row['left'], row['right'], row['H'], k)}")


def verify_marked(rows):
    def key(r):
        return tuple(r[k] for k in ("L", "sample", "left", "right"))

    with gzip.open(MARKED["ARCHIVE"], "rt") as stream:
        expected = {key(r): (r["Z"], r["N"]) for r in MARKED["read_rows"](stream) if r["k"] == 1}
    for r in rows:
        for actual, old in zip((r["chi"], r["marked_one"]), expected[key(r)], strict=True):
            if not math.isclose(actual, old, abs_tol=1e-12, rel_tol=1e-12):
                raise ValueError(f"unfiltered overlap differs from the marked audit at {key(r)}")


def replay(directory, jobs, reuse=False):
    if not reuse:
        PAIR["BRIDGE"]["native_header"](directory)
        capture = MARKED["build"](directory, "native-face-pair")
    with ThreadPoolExecutor(jobs) as workers:
        pending = {} if reuse else {
            (L, c): workers.submit(PAIR["capture"], capture, directory, L, c)
            for L in reversed(SIDES) for c in CHAINS
        }
        analyzer = MARKED["build"](directory, "native-face-collision")
        results = []
        for L in SIDES:
            traces = [directory / f"inner-{L}-{c}.bin" if reuse else pending[L, c].result() for c in CHAINS]
            if any(f.stat().st_size != FRAMES * 2 * SLOTS * (L // 4)**2 * 4 for f in traces):
                raise ValueError(f"wrong native snapshot size at L={L}")
            dest = directory / f"collision-{L}.csv"
            subprocess.run([analyzer, str(L), str(FRAMES), dest, *traces], check=True)
            with dest.open() as stream:
                rows = read_rows(stream)
            audit_labels(rows, traces, L)
            results.extend(rows)
    return results


def summarize(rows):
    seen, left, marginal, pairs = set(), {}, {}, defaultdict(list)
    for r in rows:
        L, s, sample, l, c, H, cut = (r[k] for k in INTS)
        ident = L, sample, l, c, H
        if ident in seen or s != L // 4 or H not in EVENTS or cut != cutoff(s, H):
            raise ValueError(f"duplicate or invalid overlap row at {ident}")
        seen.add(ident)
        if not (0 <= r["P"] <= 1 + 1e-12
                and r["P"] * cut <= r["F0"] * (1 + 1e-12)
                and r["F0"] <= r["Y"] * (1 + 1e-12)
                and r["Y"] <= s*s*r["P"]*(1 + 1e-12)
                and r["F0"] == r["Fd0"] and r["Rhalf"] == r["Rd0"]):
            raise ValueError(f"face response is outside its physical bounds at {ident}")
        for g in GAMMAS:
            if r["F" + g]**2 > r["Y"] * r["R" + g] * (1 + 1e-12):
                raise ValueError(f"conditional face response violates Cauchy at {ident}")
        source = (r["P"], r["F0"])
        if left.setdefault((L, sample, l, H), source) != source:
            raise ValueError(f"source mass depends on the right parent at {ident}")
        unconditional = tuple(r[k] for k in (*UNCONDITIONAL, *FAR))
        if marginal.setdefault((L, sample, l, c), unconditional) != unconditional:
            raise ValueError(f"unconditional moments depend on the selected cut at {ident}")
        if not (math.isclose(r["Aun0"], 1., rel_tol=1e-13) and math.isclose(r["Yun0"], 1., rel_tol=1e-13)
                and r["Aun1"] == r["chi"] and 0 <= r["farP"] <= 1 + 1e-12
                and r["farY1"] <= r["farP"] * s*s/4 * (1 + 1e-12)):
            raise ValueError(f"invalid unconditional or distant-window mass at {ident}")
        if H == 0 and (r["P"] != r["Aun0"] or r["Y"] != r["Yun1"] or r["F0"] != r["chi"]):
            raise ValueError(f"unrestricted collision moments fail the root-average identity at {ident}")
        pairs[L, H, l, c].append(r)
    if seen != {(L, i, l, c, H) for L in SIDES for i in range(FRAMES) for l in CHAINS for c in CHAINS for H in EVENTS}:
        raise ValueError("incomplete overlap archive")
    pair_sums = {key: {m: math.fsum(r[m] for r in rows) for m in ALL_MOMENTS} for key, rows in pairs.items()}

    @cache
    def pool(L, H, chosen, native):
        blocks = [pair_sums[L, H, l, c] for l in chosen for c in chosen if (l == c) == native]
        return {m: math.fsum(r[m] for r in blocks) / (FRAMES * len(blocks)) for m in ALL_MOMENTS}

    def assess_levels(L, H):
        retained, zero_collision = [], []
        chosen_lists = [tuple(CHAINS), *(tuple(c for c in CHAINS if c != drop) for drop in CHAINS)]
        for j in range((L // 4).bit_length()):
            absent = any(pool(L, H, cs, True)[f"Rd{j}"] == 0 < pool(L, H, cs, False)[f"Fd{j}"]
                         for cs in chosen_lists)
            (zero_collision if absent else retained).append(j)
        return tuple(retained), zero_collision

    truncation = {(L, H): assess_levels(L, H) for L in SIDES for H in EVENTS}

    def cauchy(f, p, r):
        if r > 0:
            return f*f / (p * r)
        if f == 0:
            return 0.
        raise ValueError("nonzero contact moment has no collision denominator")

    @cache
    def read(L, H, chosen):
        native, spliced = (pool(L, H, chosen, mode) for mode in (True, False))
        p = native["P"]
        if not 0 < p <= 1 + 1e-12 or not math.isclose(p, spliced["P"], rel_tol=1e-13):
            raise ValueError("zero or unmatched source event probability")
        if not math.isclose(native["F0"], spliced["F0"], rel_tol=1e-13):
            raise ValueError("gamma zero changed under re-pairing")
        entropy = max(0., -math.log(p))
        cost = math.sqrt(math.log(2) + entropy)
        result = {
            "P": p, "KL": entropy, "native_Y": native["Y"]/p, "spliced_Y": spliced["Y"]/p,
            "native_repeat_per_contact": native["Rhalf"]/native["F0"],
            "spliced_repeat_per_contact": spliced["Rhalf"]/spliced["F0"],
        }
        for g in GAMMAS:
            u = cauchy(spliced["F" + g], p, native["R" + g])
            all_native = cauchy(native["F" + g], p, native["R" + g])
            if all_native > result["native_Y"] * (1 + 1e-12):
                raise ValueError("all-native Cauchy quotient exceeds its sample response")
            result.update({f"U{g}": u, f"paid_U{g}": u/cost, f"native_Cauchy{g}": all_native})
        weights = [(j, 1 if j == 0 else 1 << (j-1)) for j in truncation[L, H][0]]
        dyadic = math.fsum(v * cauchy(spliced[f"Fd{j}"], p, native[f"Rd{j}"]) for j, v in weights)
        dyadic_native = math.fsum(v * cauchy(native[f"Fd{j}"], p, native[f"Rd{j}"]) for j, v in weights)
        if dyadic_native > result["native_Y"] * (1 + 1e-12):
            raise ValueError("layered native Cauchy quotient exceeds its sample response")
        return result | {"Udyadic": dyadic, "paid_Udyadic": dyadic/cost, "native_Cauchydyadic": dyadic_native}

    def metric(g, L, H, key):
        return read(L, H, tuple(g[L]))[key]

    sizes = {}
    for L in SIDES:
        cut_results = {}
        for H in EVENTS:
            retained, absent = truncation[L, H]
            cut_results[H] = {
                "cut": cutoff(L//4, H), "dyadic_levels": retained, "omitted_dyadic_levels": absent,
                "estimates": {m: RANK["jackknife"]((L,), lambda g: metric(g, L, H, m))
                              for m in read(L, H, tuple(CHAINS))},
                "unnormalized": {
                    mode: {m: RANK["jackknife"]((L,), lambda g: pool(L, H, tuple(g[L]), mode == "native")[m])
                           for m in (*MOMENTS, *(f"{x}d{j}" for j in retained for x in ("F", "R")))}
                    for mode in ("native", "spliced")
                },
            }
        sizes[L] = cut_results
    exponents = {}
    metrics = ("P", "native_Y", "spliced_Y",
               *(q + gamma for gamma in (*GAMMAS, "dyadic") for q in ("U", "paid_U", "native_Cauchy")))
    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        exponents[f"{lo//4}_to_{hi//4}"] = {
            H: {
                m: RANK["jackknife"]((lo, hi), lambda g: math.log(metric(g, hi, H, m)/metric(g, lo, H, m))/math.log(hi/lo))
                for m in metrics
            } for H in EVENTS
        }
    def marginal_value(g, L, mode, m):
        return pool(L, 0, tuple(g[L]), mode == "native")[m]

    def describe_marginal(L, mode):
        return {
            "moments": {m: RANK["jackknife"]((L,), lambda g: marginal_value(g, L, mode, m))
                        for m in (*UNCONDITIONAL, *FAR)},
            "one_hop_added": {
                suffix: RANK["jackknife"](
                    (L,), lambda g: marginal_value(g, L, mode, "Yun" + suffix) - marginal_value(g, L, mode, "Aun" + suffix))
                for suffix in POWERS
            },
        }

    marginals = {L: {mode: describe_marginal(L, mode) for mode in ("native", "spliced")} for L in SIDES}
    marginal_growth = {}
    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        marginal_growth[f"{lo//4}_to_{hi//4}"] = {
            mode: {
                m: {
                    "exponent": RANK["jackknife"](
                        (lo, hi), lambda g: math.log(marginal_value(g, hi, mode, m)/marginal_value(g, lo, mode, m))
                        / math.log(hi/lo)),
                    "difference": RANK["jackknife"](
                        (lo, hi), lambda g: marginal_value(g, hi, mode, m) - marginal_value(g, lo, mode, m)),
                } for m in (*UNCONDITIONAL, *FAR)
            } for mode in ("native", "spliced")
        }
    return {"sizes": sizes, "effective_exponents": exponents, "marginals": marginals, "marginal_growth": marginal_growth}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--snapshots", type=Path, help="read prior verified binary label snapshots")
    source.add_argument("--aggregate", type=Path, help="summarize an archived overlap table")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            print(json.dumps(summarize(read_rows(stream)), indent=2))
        return
    if args.snapshots is not None:
        rows = replay(args.snapshots, args.jobs, reuse=True)
    else:
        with TemporaryDirectory(prefix="native-face-collision-") as temp:
            rows = replay(Path(temp), args.jobs)
    verify_marked(rows)
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "native-face-collision-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

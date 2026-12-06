"""One-pin and positive two-pin bounds on the critical root report."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
from importlib import import_module
import json
import math
from pathlib import Path
from statistics import fmean
import subprocess

BASE = import_module("seam-forest-increment")
OUTPUT = BASE.OUTPUT
RAW = OUTPUT / "raw" / "seam-pin-endpoint"
OLD = OUTPUT / "raw" / "seam-hub-leg"
OLD_COUNTS = {64: 192, 128: 144, 256: 64}
OLD_FIELDS = ["v0", "k0", "v2", "k2", "f0", "f2", "t16"]


def read_and_run(side, index, kept, collect):
    token = f"two-hub-leg/v1/{side}/{index}".encode()
    seed = int.from_bytes(hashlib.sha256(token).digest()[:8], "big")
    start = "ordered" if index % 2 else "random"
    path = RAW / f"{side}-{index}-{kept}.csv"
    if collect and not path.exists():
        subprocess.run([RAW / "sample", str(side), str(seed), "1024", str(kept), "8",
                        start, path, "--pins"], check=True)

    def load(p):
        with p.open() as stream:
            return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]

    rows = load(path)
    if len(rows) != kept:
        raise ValueError(f"incomplete chain: {path}")
    if any(not math.isfinite(v) for row in rows for v in row.values()):
        raise ValueError(f"nonfinite chain: {path}")
    reference = OLD / f"{side}-{index}-{OLD_COUNTS[side]}.csv"
    nmatched = 0
    if reference.exists():
        historical = load(reference)
        nmatched = min(len(rows), len(historical))
        if any(abs(row[k]-other[k]) > 1.e-11 * (1 + abs(row[k]))
               for row, other in zip(rows, historical) for k in OLD_FIELDS):
            raise ValueError(f"historical coupling mismatch: {path}")
    for row in rows:
        decorate(row)
    return rows, dict(path=str(path.relative_to(OUTPUT)), seed=seed, start=start,
                      historical_rows_paired=nmatched, sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def decorate(r):
    a, b, q, p, c = (r[k] for k in ("a", "b", "q2_1", "q2_2", "c"))
    u, v = q-a-b*c, p-b-a*c
    # GKS expansion of Cov(F^2, sigma_i sigma_j), dropping its bulk-bulk part.
    covariance_floor = 2*(a*b*(1-c*c) + a*(v-u*c) + b*(u-v*c))
    one_pin = 2 * max(q, p)**4
    corr = 1-covariance_floor/(2*q*p) if q*p > 0 else 1.

    def positive_schur(x, y):
        lower = 2*max(x, y)**2
        if x*y > 0 and -1 < corr < min(x/y, y/x):
            lower = 2*(x*x + y*y - 2*corr*x*y)/(1-corr*corr)
        return lower

    bare_two = positive_schur(q*q, p*p)
    # With one root pinned positive, GHS gives an extra nonnegative contribution
    # from all ordered triples in which the other root occurs at least twice.
    def rooted_leg(first, second, other_weight):
        if first <= 0:
            return 0.
        extra = 6*other_weight**2*c*(second-c*first) - 4*other_weight**3*c*(1-c*c)
        return first**2 + max(0., extra)/(2*first)

    two_pin = positive_schur(rooted_leg(q,p,b), rooted_leg(p,q,a))
    leg = r["k0"] + r["f2"] - r["f0"]
    r.update(one=one_pin, two_bare=bare_two, two=two_pin, heavy=2*q**4, forest_pin=2*max(r["q0_1"], r["q0_2"])**4,
             leg=leg, maximum=max(two_pin, leg), eta4=max(q, p)**4/r["v2"]**2,
             pin_second=max(q, p)**2, residual=r["t16"]-max(q, p)**2)
    if max(two_pin, leg) > r["k2"] + 1.e-8*(1 + r["k2"]):
        raise ValueError("pointwise fourth upper check")


def estimate(chains):
    rows = [row for chain in chains for row in chain]
    second = fmean(row["t16"] for row in rows)
    unit = second**2
    fee = 3*BASE.cross_chain_covariance([[(r["t16"], r["t16"]) for r in c] for c in chains])/unit
    fee_floor = max(0., 3*(2*BASE.cross_chain_covariance([[(r["t16"], r["v2"]) for r in c] for c in chains])
                             - BASE.cross_chain_covariance([[(r["v2"], r["v2"]) for r in c] for c in chains]))/unit)
    stats = {f"{k}_lower": fmean(r[k] for r in rows)/unit-fee
             for k in ("forest_pin", "heavy", "one", "two_bare", "two", "leg", "maximum", "k2")}
    def cov(x, y):
        return BASE.cross_chain_covariance([[(r[x], r[y]) for r in chain] for chain in chains])/unit

    avg_fourth = fmean(r["one"] for r in rows)/unit
    stats["signed_amplitude_fourth"] = avg_fourth - 3*cov("pin_second", "pin_second")
    stats["pin_second"] = fmean(r["pin_second"] for r in rows)/second
    stats["residual_charge"] = 3*cov("residual", "residual")
    stats["mixed_charge"] = 6*cov("pin_second", "residual")
    stats.update(one_upper=stats["one_lower"]+fee-fee_floor,
                 two_upper=stats["two_lower"]+fee-fee_floor,
                 two_over_one=stats["two_lower"]-stats["one_lower"],
                 envelope_over_leg=stats["maximum_lower"]-stats["leg_lower"],
                 missing_from_full=stats["k2_lower"]-stats["one_lower"],
                 two_missing=stats["k2_lower"]-stats["two_lower"],
                 fraction_one_beats_leg=fmean(r["one"] > r["leg"] for r in rows),
                 mean_pin_fraction_fourth=fmean(r["eta4"] for r in rows),
                 fee=fee, second=second)
    return stats


def study(side, chains, kept, jobs, collect):
    RAW.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(jobs) as pool:
        data = list(pool.map(lambda i: read_and_run(side, i, kept, collect), range(chains)))
    groups, records = zip(*data)
    result = dict(side=side, kept=kept, stride=8, burn=1024, beta=.221654626, records=records,
                  **BASE.jackknife(list(groups), estimate))
    result["halves"] = [estimate([c[:kept//2] for c in groups]), estimate([c[kept//2:] for c in groups])]
    if side == 256:
        historical = OUTPUT / "raw" / "metal-seam"
        anchors = [historical / f"{arm}-256-{i}-64.csv"
                   for arm, n in (("area", 4), ("confirm", 8)) for i in range(n)]
        ref = import_module("seam-hub-budget").panel(anchors, 2, 3)
        result["independent_anchor"] = {"files": ref["files"]}
        for label, omit in (("one_pin", "missing_from_full"), ("two_pin", "two_missing")):
            result["independent_anchor"][label] = {
                "central": ref["central"]["after_lower2"] - result["central"][omit],
                "chain_se": math.hypot(ref["chain_se"]["after_lower2"], result["chain_se"][omit])
            }
    path = OUTPUT / f"seam-pin-endpoint-{side}-{chains}-{kept}.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(side, {k: (round(result["central"][k],4), round(result["chain_se"][k],4))
                 for k in ("one_lower","two_lower","leg_lower","maximum_lower","envelope_over_leg")}, flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, required=True, choices=tuple(OLD_COUNTS))
    parser.add_argument("--chains", type=int, default=4)
    parser.add_argument("--kept", type=int, default=64)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--collect", action="store_true")
    args = parser.parse_args()
    if args.chains < 3 or args.kept < 2 or args.jobs < 1:
        parser.error("need three independent chains, two samples per chain and one worker")
    study(args.side, args.chains, args.kept, args.jobs, args.collect)

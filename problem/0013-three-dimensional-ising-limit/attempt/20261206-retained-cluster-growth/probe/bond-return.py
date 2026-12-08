"""Estimate the full two-bond covariance from independent FK chains on the same host."""

import argparse
import csv
import gzip
from collections import Counter
from functools import cache
from itertools import combinations
import json
import math
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

import numpy as np

HERE = Path(__file__).resolve().parent
SEP = runpy.run_path(str(HERE / "separated-return.py"))
SIZES, CHAINS, FRAMES, RADII, SCOPES, RANK = (SEP[k] for k in ("SIDES", "CHAINS", "FRAMES", "RADII", "SCOPES", "RANK"))
RESULT = HERE / "bond-return-result.json"


def windows(field, L, scope):
    if scope == "full":
        return field
    s = L // 4
    return (field[:, s:3*s, s:3*s].reshape(3, 2, s, 2, s)
            .transpose(0, 1, 3, 2, 4).reshape(12, s, s))


def square_sum(prefix, distance):
    size = prefix.shape[1] - 1
    positions = np.arange(size)
    lo = np.maximum(0, positions - distance)
    hi = np.minimum(size, positions + distance + 1)
    return (prefix[:, hi[:, None], hi] - prefix[:, lo[:, None], hi]
            - prefix[:, hi[:, None], lo] + prefix[:, lo[:, None], lo])


def shell_products(first, second, radii):
    # Zero padding allows a clipped square around every first site without periodic wrapping.
    prefix = np.pad(second, ((0, 0), (1, 0), (1, 0))).cumsum(1, dtype=np.int64).cumsum(2)
    return [int(np.sum(first * (square_sum(prefix, 2*r-1) - square_sum(prefix, r-1)))) for r in radii]


def separated_rows():
    with gzip.open(SEP["ARCHIVE"], "rt") as stream:
        return {(int(v["L"]), int(v["chain"]), int(v["sample"]), v["scope"], int(v["r"])):
                (int(v["distinct_sites"]), int(v["all"])) for v in csv.DictReader(stream)}


@cache
def offset_weights(side, r):
    weights = Counter()
    for dx in range(1-2*r, 2*r):
        for dy in range(1-2*r, 2*r):
            if r <= max(abs(dx), abs(dy)) < 2*r:
                weights[dx*dx + dy*dy] += (side-abs(dx))*(side-abs(dy))
    return weights


def power_prediction(side, r, p):
    weights = offset_weights(side, r)
    return r**3 * sum(w * sq**(-p/2) for sq, w in weights.items()) / sum(weights.values())


def collect_size(directory, L, reference):
    summed, by_frame, rows = {}, {}, []
    for c in CHAINS:
        path = SEP["verify_trace"](directory, None, L, c)
        labels = np.memmap(path, dtype=np.uint32, mode="r", shape=(FRAMES, 2, 3, 2, L, L))
        for scope in SCOPES:
            raw = np.zeros(len(RADII[L]), dtype=np.int64)
            mean_sum = None
            by_frame[c, scope] = []
            for t in range(FRAMES):
                native = labels[t, 1]
                match = windows(native[:, 0] == native[:, 1], L, scope)
                by_frame[c, scope].append(match)
                independent_audit = reference[L, c, t, scope, RADII[L][0]][0]
                if match.size - int(match.sum()) != independent_audit:
                    raise ValueError(f"face or wing mismatch at {(L, c, t, scope)}")
                if mean_sum is None:
                    mean_sum = np.zeros(match.shape, dtype=np.int64)
                mean_sum += match
                raw += shell_products(match, match, RADII[L])
            summed[c, scope] = mean_sum
            for r, count in zip(RADII[L], raw):
                direct = sum(reference[L, c, t, scope, r][1] for t in range(FRAMES))
                rows.append({"L": L, "scope": scope, "r": r, "a": c, "b": c,
                             "product": int(count), "separated": direct})
    for a, b in combinations(CHAINS, 2):
        for scope in SCOPES:
            products = shell_products(summed[a, scope], summed[b, scope], RADII[L])
            matched = np.zeros(len(RADII[L]), dtype=np.int64)
            for left, right in zip(by_frame[a, scope], by_frame[b, scope]):
                matched += shell_products(left, right, RADII[L])
            for r, count, sync in zip(RADII[L], products, matched):
                rows.append({"L": L, "scope": scope, "r": r, "a": a, "b": b,
                             "product": count, "same_frame_product": int(sync)})
    return rows


def summarize(rows):
    table = {(v["L"], v["scope"], v["r"], v["a"], v["b"]): v for v in rows}
    expected = {(L, scope, r, a, b) for L in SIZES for scope in SCOPES for r in RADII[L]
                for a in CHAINS for b in CHAINS if b >= a}
    if len(table) != len(rows) or set(table) != expected:
        raise ValueError("incomplete independent-chain products")
    blue = Counter()
    with gzip.open(HERE / "overlap-energy-rows.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            if row["scope"] == "full":
                blue[int(row["L"]), int(row["r"]), int(row["left"]), int(row["right"])] += int(row["count"])

    def blue_read(L, r, chosen):
        chains = list(combinations(chosen, 2))
        count = sum(blue[L, r, a, b] for a, b in chains)
        return 2 * r**3 * count / (len(chains)*FRAMES*SEP["geometry"](L, "inner", r)[1])

    L = 256
    def prediction_ratio(p):
        return power_prediction(L//4, 16, p) / power_prediction(L//4, 4, p)

    def shell_power(groups):
        observed = blue_read(L, 16, groups[L]) / blue_read(L, 4, groups[L])
        lo, hi = 0., 6.
        if not prediction_ratio(hi) < observed < prediction_ratio(lo):
            raise ValueError("archive ratio outside the range of the two-shell fit")
        for step in range(50):
            mid = (lo+hi)/2
            if prediction_ratio(mid) > observed:
                lo = mid
            else:
                hi = mid
        return 3 - (lo+hi)/2

    calibration = {"effective_3_minus_p": RANK["jackknife"]((L,), shell_power)}
    for p in (3., 2*1.41262528):
        ratio = prediction_ratio(p)
        calibration[str(p)] = {"ratio": ratio, "residual": RANK["jackknife"]((L,), lambda g:
            blue_read(L, 16, g[L]) - ratio*blue_read(L, 4, g[L]))}

    def read(L, scope, r, chosen, portion):
        chosen = tuple(chosen)
        pairs = SEP["geometry"](L, scope, r)[1]
        diag = [table[L, scope, r, c, c] for c in chosen]
        cross = [table[L, scope, r, a, b] for a, b in combinations(chosen, 2)]
        native = sum(v["product"] for v in diag)/len(diag)
        connected_cov = native - sum(v["product"] for v in cross)/(len(cross)*FRAMES)
        sync_cov = native - sum(v["same_frame_product"] for v in cross)/len(cross)
        separated = sum(v["separated"] for v in diag)/len(diag)
        values = {"separated": separated, "conditional_means": connected_cov,
                  "full": connected_cov + separated, "full_same_frame": sync_cov + separated}
        return values[portion] * r**3/(pairs*FRAMES)
    parts = ("separated", "conditional_means", "full", "full_same_frame")
    def single(L, scope, r):
        return {p: RANK["jackknife"]((L,), lambda g: read(L, scope, r, g[L], p)) for p in parts}
    def difference(L, r, M, s, scope):
        sizes = (L,) if L == M else (L, M)
        return {p: RANK["jackknife"](sizes, lambda g: read(M, scope, s, g[M], p) - read(L, scope, r, g[L], p))
                for p in parts}
    scales = {"cross_host_4_to_8": (64, 4, 256, 8), "fixed_4_to_8": (256, 4, 256, 8),
              "fixed_8_to_16": (256, 8, 256, 16), "fixed_4_to_16": (256, 4, 256, 16)}
    return {
        "values": {scope: {str(L): {str(r): single(L, scope, r) for r in RADII[L]}
                           for L in SIZES} for scope in SCOPES},
        "differences": {scope: {name: difference(*params, scope) for name, params in scales.items()}
                        for scope in SCOPES},
        "inner_minus_blue": {str(L): {str(r): RANK["jackknife"]((L,), lambda g:
            read(L, "inner", r, g[L], "full") - blue_read(L, r, g[L])) for r in RADII[L]} for L in SIZES},
        "full_blue_two_shell_calibration": calibration,
    }


def check_kernel():
    for size in (3, 5):
        first = np.arange(size**2).reshape(1, size, size) % 3
        second = (np.arange(size**2).reshape(1, size, size) + 3) % 7
        radii = tuple(range(1, size))
        direct = [sum(int(first[0, i, j]*second[0, ii, jj]) for i, j in np.ndindex(size, size)
                      for ii, jj in np.ndindex(size, size) if r <= max(abs(i-ii), abs(j-jj)) < 2*r)
                  for r in radii]
        assert shell_products(first, second, radii) == direct


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--labels", type=Path, help="reuse the audited separated-return label directory")
    source.add_argument("--summarize", action="store_true", help="recompute the stored estimates from integer counts")
    args = parser.parse_args()
    check_kernel()
    if args.summarize:
        previous = json.loads(RESULT.read_text())
        if summarize(previous["chain_counts"]) != previous["summary"]:
            raise ValueError("archived statistics differ from their integer chain counts")
        print("Full covariance statistics reproduced.")
        return
    reference = separated_rows()
    with TemporaryDirectory(prefix="bond-return-") as temp:
        directory = args.labels or Path(temp)
        binary = None if args.labels else SEP["build"](directory)
        rows = []
        for L in SIZES:
            if binary is not None:
                for c in CHAINS:
                    SEP["capture"](binary, directory, L, c)
            rows.extend(collect_size(directory, L, reference))
    RESULT.write_text(json.dumps({"chain_counts": rows, "summary": summarize(rows)}, indent=2) + "\n")


if __name__ == "__main__":
    main()

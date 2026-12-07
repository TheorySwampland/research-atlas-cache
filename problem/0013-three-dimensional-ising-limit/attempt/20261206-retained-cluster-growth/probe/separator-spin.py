"""Exact fixed-seed responses and FK partition sampling on the two-layer terminal graph."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
RAW = HERE.parents[1] / "20261205-scale-polyline" / "output" / "raw" / "fk-parent-fraction-deep"
VARIANTS = ("no-fusion32", "fused32", "fused-all")


def encode(row, draws, seed, queries=False):
    n = len(row["w"])
    base = row.get("base", row["w"])
    edges = row["edges"]
    bonus = row.get("edge_bonus", [0.] * len(edges))
    factors = row.get("factors", [])
    old = sum(1 << i for i in row["old_anchors"])
    tokens = [n, len(edges), len(factors), draws, seed, old, int(queries), *base]
    for (a, b, j), d in zip(edges, bonus, strict=True):
        tokens.extend((a, b, j, d))
    for arms, copies, mass in factors:
        tokens.extend((len(arms), copies, mass))
        for i, j in arms:
            tokens.extend((i, j))
    return " ".join(map(str, tokens))


def solve(binary, inputs):
    text = "\n".join(inputs) + "\n"
    result = subprocess.run([binary], input=text, text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    if len(lines) != len(inputs):
        raise ValueError("missing terminal graph result")
    return [[float(x) for x in row.split()] for row in lines]


def load_rows(path):
    with gzip.open(path, "rt") as source:
        return list(map(json.loads, source))


def evaluate_chain(binary, side, chain, draws):
    name = f"free-{side}-{chain}.jsonl.gz"
    groups, widths = defaultdict(list), defaultdict(Counter)
    keys = ("side", "chain", "sample", "variant", "inner", "outer")
    capped = load_rows(HERE / "seam-fusion-graphs" / name)
    full = load_rows(HERE / "seam-fusion-factors" / name)
    inputs = []
    native = {}
    seen = set()
    for cap, report in zip(capped, full, strict=True):
        key = tuple(report[k] for k in keys)
        if key in seen or tuple(cap[k] for k in keys) != key or key[:2] != (side, chain):
            raise ValueError("unmatched or duplicate terminal graph")
        seen.add(key)
        seed = int.from_bytes(hashlib.sha256(f"fk-separator/1/{key}".encode()).digest()[:8], "big")
        inputs.extend((encode(cap, 0, seed), encode(report, draws, seed, queries=True)))
        sample = report["sample"]
        if native.setdefault(sample, report["native_root_largest"]) != report["native_root_largest"]:
            raise ValueError("native control differs between shadows")
    expected = {(side, chain, s, var, inner, outer) for s in range(32) for var in VARIANTS
                for inner in range(2) for outer in ([None] if var == "no-fusion32" else range(2))}
    if seen != expected:
        raise ValueError("incomplete shadow or variant set")
    lines = solve(binary, inputs)
    for i, row in enumerate(full):
        cap, uncon = lines[2*i:2*i+2]
        if len(cap) != 72 or len(uncon) != 72:
            raise ValueError(f"width exceeds configured exact solver bound: {cap[0]=}, {uncon[0]=}")
        var = row["variant"]
        widths[var, "two"][int(cap[0])] += 1
        widths[var, "full"][int(uncon[0])] += 1
        r_cap, r = cap[1:65], uncon[1:65]
        if any(a < b - 1e-6 for a, b in zip(r, r_cap, strict=True)):
            raise ValueError("restoring spokes reduced a fixed-seed response")
        best = max(r)
        old = max(r[v] for v in row["old_anchors"])
        s, ss, sampled, sold, inc2, one, two = uncon[-7:]
        if s < 0 or sold < 0 or inc2 < 0 or one + 1e-7 < best or two + 1e-7 < one:
            raise ValueError("negative conditional excess")
        value = {"two_anchor": max(r_cap), "anchor": best, "old_anchor": old,
                 "largest": best + s / draws, "old_largest": old + sold / draws,
                 "one_bond": one, "two_bonds": two, "largest_sq": best**2 + inc2/draws,
                 "anchor_residual": sampled / draws - best,
                 "mc_var": max(0., ss - s*s/draws) / (draws * (draws-1))}
        groups[var, row["sample"]].append(value)
    out = {}
    for var in VARIANTS:
        frames = [groups[var, k] for k in range(32)]
        obs = {key: mean(mean(v[key] for v in frame) for frame in frames) for key in frames[0][0]}
        obs["mc_var"] = sum(sum(v["mc_var"] for v in f)/len(f)**2 for f in frames)/len(frames)**2
        out[var] = obs
    return out, widths, mean(native.values()), mean(v*v for v in native.values())


def full_native(side, chain, power=1):
    with (RAW / f"free-{side}-{chain}.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        idx = next(rows).index("native_a1")
        return mean(int(r[idx])**power for r in rows)


def jack(values):
    avg = mean(values)
    return (len(values)-1) / len(values) * sum((x-avg)**2 for x in values)


def estimate(values, denom, paired):
    deleted_num = [mean(values[:i]+values[i+1:]) for i in range(4)]
    deleted_den = [mean(denom[:i]+denom[i+1:]) for i in range(4)]
    d = mean(denom)
    if paired:
        var = jack([x/y for x,y in zip(deleted_num, deleted_den, strict=True)])
    else:
        var = jack([x/d for x in deleted_num]) + jack([mean(values)/y for y in deleted_den])
    return {"mean": mean(values)/d, "se": math.sqrt(var)}


def quadratic_ratio(values, denominator):
    value, d = mean(values), mean(denominator)
    nums, dens = ([mean(v[:i]+v[i+1:]) for i in range(4)] for v in (values,denominator))
    point = math.sqrt(value/d) / 64
    se = math.sqrt(jack([math.sqrt(x/d)/64 for x in nums]) + jack([math.sqrt(value/y)/64 for y in dens]))
    return {"mean": point, "se": se}


def summarize(side, cases):
    native = [r[2] for r in cases]
    all_native = [full_native(side, i) for i in range(4)]
    reference = [64*full_native(side//4, i) for i in range(4)] if side >= 128 else None
    square_ref = [full_native(side//4,i,2) for i in range(4)] if reference else None
    nrm = [side**2.25] * 4
    def estimates(x):
        d = {"per_L9over4": estimate(x,nrm,True), "per_native": estimate(x,native,True)}
        if reference:
            d["per_64_free_child"] = estimate(x,reference,False)
        return d
    final = {"native": estimates(native), "variants": {}, "target": 2**-1.5}
    for var in VARIANTS:
        raw = [r[0][var] for r in cases]
        obs = {k: estimates([v[k] for v in raw]) for k in raw[0] if k not in ("mc_var","largest_sq")}
        se = math.sqrt(sum(v["mc_var"] for v in raw)) / 4
        obs["conditional_mc_se_normalized"] = se / nrm[0]
        if reference:
            obs["conditional_mc_se_ratio"] = se / mean(reference)
            obs["quadratic_ratio"] = quadratic_ratio([r["largest_sq"] for r in raw], square_ref)
            obs["native_quadratic_ratio"] = quadratic_ratio([r[3] for r in cases], square_ref)
        obs["passive_lobes_gain"] = estimates([v["anchor"]-v["two_anchor"] for v in raw])
        obs["revealed_partition_gain"] = estimates([v["largest"]-v["anchor"] for v in raw])
        obs["one_bond_gain"] = estimates([v["one_bond"]-v["anchor"] for v in raw])
        obs["two_bond_gain"] = estimates([v["two_bonds"]-v["anchor"] for v in raw])
        obs["paired_native_calibrated"] = estimates([f+v["largest"]-p for f,v,p in
                                                    zip(all_native,raw,native,strict=True)])
        obs["width_hist"] = {tag: dict(sum((r[1][var,tag] for r in cases),Counter())) for tag in ("two","full")}
        obs["chain_means"] = raw
        final["variants"][var] = obs
    return final


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draws", type=int, default=512)
    parser.add_argument("--sides", type=int, nargs="+", choices=(64,128,256), default=[64,128,256])
    parser.add_argument("--output", type=Path, default=HERE / "separator-spin-result.json")
    args = parser.parse_args()
    if args.draws < 2:
        parser.error("at least two conditional draws required")
    with TemporaryDirectory(prefix="ising-spin-separator-") as temp:
        binary = Path(temp) / "separator-spin"
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                        HERE/"separator-spin.cpp","-o",binary],check=True)
        result = {"draws_per_graph": args.draws, "beta_lower": math.atanh(.2), "sizes": {}}
        with ThreadPoolExecutor(max_workers=4) as pool:
            for side in args.sides:
                jobs = [pool.submit(evaluate_chain,binary,side,i,args.draws) for i in range(4)]
                report = summarize(side,[f.result() for f in jobs])
                result["sizes"][side] = report
                key = "per_64_free_child" if side >= 128 else "per_L9over4"
                for var, v in report["variants"].items():
                    print(side,var,[(k,v[k][key]) for k in ("two_anchor","anchor","two_bonds","largest")],
                          "width",v["width_hist"],flush=True)
        args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__ == "__main__":
    main()

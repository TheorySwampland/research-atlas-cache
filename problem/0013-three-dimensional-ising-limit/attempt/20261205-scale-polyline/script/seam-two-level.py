"""Two successive seam modifications, with normalization fixed by the original box."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
from statistics import fmean
import subprocess

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-two-level"
MODES = ("native", "sparse", "cut")
REPLICAS, BURN, KEPT, STRIDE = 8, 1024, 384, 6


def collect(job):
    side, mode, chain = job
    seed = int.from_bytes(hashlib.sha256(f"seam-two-level/v1/{side}/{mode}/{chain}".encode()).digest()[:8], "big")
    path = RAW / f"{mode}-{side}-{chain}-{KEPT}.csv"
    if not path.exists():
        partial = path.with_suffix(".partial")
        subprocess.run([str(RAW / "sample"), str(side), mode, str(seed), str(BURN), str(KEPT),
                        str(STRIDE), str(partial)], check=True)
        partial.replace(path)
    return path, seed


def summarize(path, side):
    with path.open() as stream:
        grouped = {}
        for row in csv.DictReader(stream):
            grouped.setdefault(int(row["budget"]), []).append({k: float(v) for k, v in row.items()})
    if set(grouped) != {side**2 // x for x in (128, 32, 8)} or any(len(g) != KEPT for g in grouped.values()):
        raise ValueError(f"missing reports in {path}")
    for budget, rows in grouped.items():
        if any(row["k2"] + 1e-9 < row["k0"] or row["k4"] + 1e-9 < row["k2"] for row in rows):
            raise ValueError(f"forest nesting in {path}")
        grouped[budget] = {k: fmean(row[k] for row in rows) for k in rows[0]}
        grouped[budget]["t16_squared"] = fmean(row["t16"]**2 for row in rows)
    return grouped


def cross_product(values):
    return fmean(x * y for i, x in enumerate(values) for j, y in enumerate(values) if i != j)


def estimates(data, budget):
    native = [r[budget] for r in data["native"]]
    # The common scale is Var_native(F). Each chain internally used the same L^(5/2).
    denom = fmean(r["outer2"] for r in native)**2
    metrics = {}
    for mode, group in data.items():
        rows = [r[budget] for r in group]
        def mean(key):
            return fmean(r[key] for r in rows)
        true_fourth = 3 * cross_product([r["outer2"] for r in rows]) - mean("outer4")
        cost = 3 * (mean("t16_squared") - cross_product([r["t16"] for r in rows]))
        metrics[mode] = dict(outer_fourth=true_fourth / denom, variance_ratio=mean("outer2") / denom**0.5,
                             vertices=mean("quotient_vertices"), edges=mean("quotient_edges"),
                             removed=mean("removed"), cost=cost / denom)
        for h in (0, 2, 4):
            metrics[mode][f"lower{h}"] = (mean(f"k{h}") - cost) / denom
    for mode in ("sparse", "cut"):
        for key in ("lower4", "outer_fourth", "vertices", "edges"):
            metrics[mode][f"delta_{key}"] = metrics[mode][key] - metrics["native"][key]
    return metrics


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    subprocess.run(["c++", "-std=c++20", "-O3", str(HERE / "seam-two-level.cpp"), "-o", str(RAW / "sample")], check=True)
    subprocess.run([str(RAW / "sample"), "--verify"], check=True)
    result = dict(burn=BURN, kept=KEPT, stride=STRIDE, replicas=REPLICAS, panels=[], sources=[])
    for side in (16, 32):
        jobs = [(side, mode, i) for i in range(REPLICAS) for mode in MODES]
        data = {mode: [] for mode in MODES}
        with ThreadPoolExecutor(4) as pool:
            for (_, mode, i), (path, seed) in zip(jobs, pool.map(collect, jobs)):
                data[mode].append(summarize(path, side))
                result["sources"].append(dict(L=side, mode=mode, replica=i, seed=seed,
                                              path=str(path.relative_to(OUTPUT))))
        for budget in (side**2 // 128, side**2 // 32, side**2 // 8):
            central = estimates(data, budget)
            variance = {mode: {k: 0.0 for k in values} for mode, values in central.items()}
            for arm, group in data.items():
                # Independent seed groups for the three Hamiltonians.
                vals = [estimates(dict(data, **{arm: group[:i] + group[i + 1:]}), budget) for i in range(len(group))]
                for mode, points in variance.items():
                    for k in points:
                        mean = fmean(v[mode][k] for v in vals)
                        variance[mode][k] += (len(group)-1) * fmean((v[mode][k]-mean)**2 for v in vals)
            se = {mode: {k: x**0.5 for k, x in v.items()} for mode, v in variance.items()}
            result["panels"].append(dict(L=side, budget=budget, central=central, chain_se=se))
        (OUTPUT / "seam-two-level.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
        print(f"L={side} complete", flush=True)


if __name__ == "__main__":
    main()

"""Conditional two-colour cavity bridge on all internal sites of a half-box."""
import argparse
from array import array
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean, pstdev
import subprocess
import time

OUTPUT = Path(__file__).resolve().parent.parent / "output"
RAW = OUTPUT / "raw" / "seam-fold-cavity"
FIELDS = ("weight", "weighted_mass", "weighted_hit", "raw_mass", "weighted_mass_sq", "weighted_star", "weighted_star_sq")


def chain(side, index, kept):
    tag = f"fold-cavity/v1/{side}/{index}"
    seed = int.from_bytes(hashlib.sha256(tag.encode()).digest()[:8], "big")
    path = RAW / f"star-{side}-{index}-{kept}.csv"
    if not path.exists():
        subprocess.run([RAW / "star", str(side), str(seed), str(kept),
                        "ordered" if index % 2 else "random", path], check=True)
    data = {k: array("d") for k in FIELDS}
    sites = array("i")
    variance = None
    with path.open() as stream:
        for row in csv.DictReader(stream):
            sites.append(int(row["site"]))
            v = float(row["native_variance"])
            if variance is not None and v != variance:
                raise ValueError("per-chain normalization varies within file")
            variance = v
            for k in FIELDS:
                value = float(row[k])
                if not math.isfinite(value) or value < 0:
                    raise ValueError(f"invalid {k}")
                data[k].append(value)
    if len(sites) != (side//2-2)*(side-2)**2:
        raise ValueError("unexpected number of interior sites")
    data.update(sites=sites, variance=variance)
    return data, dict(file=str(path.relative_to(OUTPUT)), seed=seed,
                      sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def estimate(chains):
    n = len(chains[0]["sites"])
    variance = fmean(c["variance"] for c in chains)
    avg_mass = avg_hit = avg_raw = 0.
    # A fixed random x must see its own partition-function normalizer.
    # Use disjoint chain pairs for the site-specific squared mass statistic.
    squared = star_sum = star_squared = mass_second = star_second = 0.
    k = len(chains)
    for i in range(n):
        ws = [c["weight"][i] for c in chains]
        ms = [c["weighted_mass"][i] for c in chains]
        norm = sum(ws)
        avg_mass += sum(ms)/norm
        avg_hit += sum(c["weighted_hit"][i] for c in chains)/norm
        avg_raw += fmean(c["raw_mass"][i] for c in chains)
        means = [x/w for x,w in zip(ms,ws)]
        squared += (sum(means)**2-sum(x*x for x in means))/(k*(k-1))
        stars = [c["weighted_star"][i] for c in chains]
        star_sum += sum(stars)/norm
        star_means = [x/w for x,w in zip(stars,ws)]
        star_squared += (sum(star_means)**2 - sum(x*x for x in star_means))/(k*(k-1))
        mass_second += sum(c["weighted_mass_sq"][i] for c in chains)/norm
        star_second += sum(c["weighted_star_sq"][i] for c in chains)/norm
    mu = avg_mass/n
    return dict(sites=n, native_variance=variance, hit_probability=avg_hit/n,
                mean_four_mass_root=mu, raw_mean_four_mass_root=avg_raw/n,
                average_site_score=n*(mu/variance)**2,
                separate_site_score=squared/variance**2,
                same_exterior_mass_second=mass_second/variance**2,
                average_star_score=(star_sum/variance)**2/n,
                separate_star_score=star_squared/variance**2,
                same_exterior_star_second=star_second/variance**2)


def study(side, count, kept, jobs):
    begin = time.monotonic()
    with ThreadPoolExecutor(jobs) as pool:
        results = list(pool.map(lambda i: chain(side, i, kept), range(count)))
    chains, records = zip(*results)
    if any(c["sites"] != chains[0]["sites"] for c in chains):
        raise ValueError("mismatched site order")
    central = estimate(chains)
    leaves = [estimate(chains[:i]+chains[i+1:]) for i in range(count)]
    errors = {k: math.sqrt(count-1)*pstdev(g[k] for g in leaves) for k in central}
    summary = dict(L=side, burn=1024, kept=kept, stride=8, chains=count,
                   elapsed_seconds=time.monotonic()-begin, beta=.221654626,
                   magnetic_unit="native whole-box second moment",
                   records=records, central=central, chain_se=errors)
    out = OUTPUT / f"seam-fold-cavity-star-{side}-{count}-{kept}.json"
    out.write_text(json.dumps(summary, indent=2, allow_nan=False)+"\n")
    print(side, {k: (central[k], errors[k]) for k in ("hit_probability", "mean_four_mass_root",
                "average_site_score", "separate_site_score", "average_star_score", "same_exterior_mass_second")}, flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sides", nargs="+", type=int)
    p.add_argument("--kept", type=int, default=192)
    p.add_argument("--chains", type=int, default=6)
    p.add_argument("--jobs", type=int, default=3)
    a = p.parse_args()
    if a.chains < 3 or a.kept < 2 or a.jobs < 1:
        p.error("need three chains and two samples or more")
    for side in a.sides:
        study(side, a.chains, a.kept, a.jobs)

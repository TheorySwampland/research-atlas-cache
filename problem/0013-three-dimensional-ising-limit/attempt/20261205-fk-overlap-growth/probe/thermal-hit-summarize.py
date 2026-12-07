import argparse
import csv
import math
from collections import defaultdict
from statistics import pstdev


def total(rows):
    return {key: math.fsum(row[key] for row in rows) for key in rows[0]}


def ratio(numerator, denominator):
    return numerator / denominator if denominator else math.nan


def estimate(sums, side):
    window_pair_sizes = (2, 1) if side == 0 else ((side // 4) ** 6,) * 2
    weight = sums["weight"]
    hit = sums["hit"]
    sites = sums["sites"]
    core = sums["core_hit"]
    core_sites = sums["core_sites"]
    g01 = sums["mass0"] / sums["scans0"] / window_pair_sizes[0]
    g23 = sums["mass1"] / sums["scans1"] / window_pair_sizes[1]
    physical = sums["connected"] / weight
    return {
        "G01": g01,
        "G23": g23,
        "physical": physical,
        "K": 2 * g01 * g23 * physical,
        "P(source_only_hit)": sums["possible"] / weight,
        "P(M>0)": hit / weight,
        "EM": sites / weight,
        "E[M|M>0]": ratio(sites, hit),
        "P(M>0)/physical": ratio(hit, sums["connected"]),
        "(EM)^2/EM^2": ratio(sites**2, weight * sums["sites_squared"]),
        "P(M_core>0)": core / weight,
        "E M_core": core_sites / weight,
        "E[M_core|M_core>0]": ratio(core_sites, core),
        "P(M_core>0)/physical": ratio(core, sums["connected"]),
        "(E M_core)^2/E M_core^2": ratio(
            core_sites**2, weight * sums["core_squared"]
        ),
        "P(common_edge)": sums["edge_hit"] / weight,
        "E common edges": sums["edges"] / weight,
    }


def jackknife(sums, groups, side):
    deleted = [
        estimate({key: sums[key] - group[key] for key in sums}, side) for group in groups
    ]
    scale = math.sqrt(len(deleted) - 1)
    result = {}
    for key in deleted[0]:
        values = [row[key] for row in deleted]
        result[key] = scale * pstdev(values) if all(map(math.isfinite, values)) else math.nan
    return result


def report(side, groups):
    blocks = [block for chain in groups.values() for block in chain]
    chains = [total(chain) for chain in groups.values()]
    if len(chains) < 2 or len({chain["trials"] for chain in chains}) != 1:
        raise ValueError("use equally long independent chains for the jackknife")
    if len({block["trials"] for block in blocks}) != 1:
        raise ValueError("use equally long blocks for the jackknife")
    sums = total(chains)
    if not (
        0 <= sums["core_hit"] <= sums["hit"] <= sums["possible"] <= sums["connected"] <= sums["weight"]
        and 0 <= sums["core_raw"] <= sums["hit_raw"] <= sums["possible_raw"] <= sums["connected_raw"] <= sums["trials"]
        and sums["edge_hit"] <= sums["hit"] <= sums["sites"] <= sums["sites_squared"]
    ):
        raise ValueError("inconsistent encounter statistics")
    result = estimate(sums, side)
    chain_error = jackknife(sums, chains, side)
    block_error = jackknife(sums, blocks, side)
    basis = (
        f"L={side} chains={len(chains)} blocks={len(blocks)} trials={sums['trials']:.0f} "
        f"FK scans={sums['scans0']:.0f},{sums['scans1']:.0f} "
        f"physical={sums['connected_raw']:.0f} source_only={sums['possible_raw']:.0f} "
        f"hit={sums['hit_raw']:.0f} core_hit={sums['core_raw']:.0f} "
        f"Kish={sums['weight']**2/sums['weight_squared']:.0f}"
    )
    print(basis)
    for key, value in result.items():
        print(
            f"{key:26} {value:.8g}  chain_se={chain_error[key]:.4g}  "
            f"block_se={block_error[key]:.4g}"
        )
    return result, chain_error, block_error


def read(paths):
    by_side = defaultdict(lambda: defaultdict(list))
    for path in paths:
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                by_side[int(row["L"])][(int(row["seed"]), int(row["chain"]))].append(
                    {key: float(value) for key, value in row.items()
                     if key not in {"L", "seed", "chain", "block"}}
                )
    return by_side


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="+")
    for side, groups in sorted(read(parser.parse_args().csv).items()):
        report(side, groups)


if __name__ == "__main__":
    main()

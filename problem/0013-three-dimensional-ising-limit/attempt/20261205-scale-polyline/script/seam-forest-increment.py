"""Compare the same parent seam before and after a batch of contact queries."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import fmean, pstdev, pvariance

OUTPUT = Path(__file__).resolve().parent.parent / "output"
STAGES = (8, 32, 128, 512)


def read_chain(path):
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    starts = [i for i, row in enumerate(rows) if int(row["stage"]) == STAGES[0]]
    if not starts or starts[0] != 0:
        raise ValueError(f"missing first stage in {path}")
    draws = [rows[left:right] for left, right in zip(starts, starts[1:] + [len(rows)])]
    stages = tuple(int(row["stage"]) for row in draws[0])
    if stages not in (STAGES[:3], STAGES) or any(tuple(int(row["stage"]) for row in draw) != stages for draw in draws):
        raise ValueError(f"missing or misordered stages in {path}")
    for row in rows:
        for key in ("t4", "t16", "k4", "v4"):
            if not math.isfinite(float(row[key])):
                raise ValueError(f"nonfinite {key} in {path}")
    return draws


def paired_statistics(chains, before, after):
    """Preserve the pooled statistic used on the original 32, 64 and 128 panels."""
    draws = [draw for chain in chains for draw in chain]
    unit = fmean(float(row["t16"]) for draw in draws for row in draw[:3])
    gain = fmean(float(d[after]["k4"]) - float(d[before]["k4"]) for d in draws) / unit**2
    charge = 3 * pvariance(float(d[after]["t16"]) - float(d[before]["v4"]) for d in draws) / unit**2
    return {"fourth_gain": gain, "charge_upper": charge, "net_lower": gain - charge}


def cross_chain_covariance(chains):
    """Use distinct outer chains to estimate the product of population means."""
    product = fmean(fmean(x * y for x, y in chain) for chain in chains)
    means = [(fmean(x for x, _ in chain), fmean(y for _, y in chain)) for chain in chains]
    mixed = fmean(x * y for i, (x, _) in enumerate(means)
                  for j, (_, y) in enumerate(means) if i != j)
    return product - mixed


def report_statistics(chains, before, after):
    stats = paired_statistics(chains, before, after)
    draws = [draw for chain in chains for draw in chain]
    unit = fmean(float(row["t16"]) for draw in draws for row in draw[:3])
    stats["variance_in_input_units"] = unit
    k = fmean(float(draw[after]["k4"]) for draw in draws) / unit**2
    stats["terminal_conditional_fourth"] = k
    def observables(draw):
        coarse, fine = draw[before], draw[after]
        t0, t1 = float(coarse["t16"]), float(fine["t16"])
        g0, g1 = float(coarse["v4"]), float(fine["v4"])
        early = float(fine["t4"])
        late = (16 * t1 - 4 * early) / 12
        return dict(coarse=t0, fine=t1, coarse_forest=g0, fine_forest=g1,
                    first=early, last=late, first_residual=early - g0, last_residual=late - g0,
                    fine_residual=t1 - g0, coarse_residual=t0 - g0,
                    forest_change=g1 - g0, observed_change=t1 - t0)

    samples = [[observables(draw) for draw in chain] for chain in chains]

    def cov(left, right=None):
        right = right or left
        return cross_chain_covariance([[(row[left], row[right]) for row in chain] for chain in samples])

    # The current forest variance predicts the true conditional second moment.
    cost_floor = 2 * cov("fine", "fine_forest") - cov("fine_forest")
    factor = 3 / unit**2
    stats["terminal_upper"] = k - factor * max(0.0, cost_floor)
    for label, signal, whole, first, last in (
            ("terminal", k, "fine", "first", "last"),
            ("increment", stats["fourth_gain"], "fine_residual", "first_residual", "last_residual")):
        for mode, cost in (("variance", cov(whole)), ("lagged", cov(first, last))):
            stats[f"{label}_{mode}_charge"] = factor * cost
            stats[f"{label}_{mode}_lower"] = signal - factor * cost

    # Bound Var(v_t-g_s) below using g_t-g_s and Var(v_s-g_s) above using t_s-g_s.
    cost_floor = 2 * cov("fine_residual", "forest_change") - cov("forest_change") - cov("coarse_residual")
    stats["increment_upper"] = stats["fourth_gain"] - factor * max(0.0, cost_floor)
    earlier_lower = k - stats["fourth_gain"] - factor * cov("coarse")
    stats["terminal_lower_difference"] = stats["terminal_variance_lower"] - earlier_lower
    stats["endpoint_implied_upper"] = stats["terminal_upper"] - earlier_lower
    stats["bound_order_excess"] = stats["increment_variance_lower"] - stats["endpoint_implied_upper"]
    stats["martingale_null_covariance"] = cov("observed_change", "coarse_forest") / unit**2
    return stats


def jackknife(chains, calculate):
    central = calculate(chains)
    leave_one_out = [calculate(chains[:i] + chains[i + 1:]) for i in range(len(chains))]
    errors = {k: math.sqrt(len(chains) - 1) * pstdev(row[k] for row in leave_one_out)
              for k in central}
    return {"central": central, "chain_se": errors}


def analyze(side, paths, extended):
    chains = [read_chain(path) for path in paths]
    if len(chains) < 3 or len({len(chain) for chain in chains}) != 1 or len(chains[0]) < 2:
        raise ValueError("need at least three equally long, independent chains")
    files = [str(path.resolve().relative_to(OUTPUT)) for path in paths]
    panels = []
    comparisons = [(0, 1), (1, 2), (0, 2)]
    if all(len(chain[0]) == len(STAGES) for chain in chains):
        comparisons.extend([(2, 3), (1, 3)])
    for s, t in comparisons:
        statistic = report_statistics if extended else paired_statistics
        def calculate(group):
            return statistic(group, s, t)
        panel = dict(L=side, before=STAGES[s], after=STAGES[t], files=files,
                     **jackknife(chains, calculate))
        if extended:
            mid = len(chains[0]) // 2
            panel["reports_per_chain"] = len(chains[0])
            panel["halves"] = [calculate([chain[:mid] for chain in chains]),
                               calculate([chain[mid:] for chain in chains])]
            panel["chain_variances"] = [
                fmean(float(row["t16"]) for draw in chain for row in draw[:3]) for chain in chains
            ]
        panels.append(panel)
    return panels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int)
    parser.add_argument("--chains", nargs="+", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.chains or args.side:
        if not (args.side and args.chains and args.output):
            parser.error("a new panel needs --side, --chains and --output")
        if len({p.resolve() for p in args.chains}) != len(args.chains):
            parser.error("duplicate input chain")
        panels = analyze(args.side, args.chains, extended=True)
    else:
        panels = []
        for side in (32, 64, 128):
            paths = [OUTPUT / "raw" / "seam-forest" / f"reveal-{side}-{i}-256.csv" for i in range(4)]
            panels.extend(analyze(side, paths, extended=False))
    outfile = args.output or OUTPUT / "seam-forest-increment.json"
    outfile.write_text(json.dumps(panels, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

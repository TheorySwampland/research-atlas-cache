"""Compare port-based and squared-rate certificates for one chord of the soft forest."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from math import isfinite, sqrt
from pathlib import Path
from statistics import fmean, median, pstdev
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BURN = 1024
STRIDE = 3
CHAINS = 4


def collect(executable, temporary, side, index, kept):
    seed = int.from_bytes(sha256(f"seam-forest/reveal/v1/{side}/{index}".encode()).digest()[:8], "big")
    raw = temporary / f"{side}-{index}.csv"
    subprocess.run([executable, str(side), str(seed), str(BURN), str(kept), str(STRIDE), raw], check=True)
    with raw.open() as stream:
        rows = [{key: float(value) for key, value in row.items()} for row in csv.DictReader(stream)]
    if len(rows) != kept or any(not all(map(isfinite, row.values())) for row in rows):
        raise ValueError(f"invalid port probe records, side {side}, chain {index}")
    return rows, dict(seed=seed, sha256=sha256(raw.read_bytes()).hexdigest())


def conducting(row):
    return row["n"] > 0 and min(row[f"r{i}"] for i in range(4)) >= 0


def quantities(row):
    p, k_minus, k_plus = (row[key] for key in ("p", "k_minus", "k_plus"))
    alignment = p * (1 - p) * k_plus
    native = (1 - p) * k_minus + p * k_plus
    squared = k_minus + p * p * (k_plus - k_minus)
    orientation = native - alignment * row["epsilon"]
    symmetric = native - alignment * row["eta"]
    paid = max(orientation, symmetric)
    root_cost = 2 * p * (1 - p) * row["h_product"] * row["eta"]
    root_paid = native - root_cost
    root_best = max(squared, root_paid)
    return dict(
        contact_correlation=row["c"], fk_open_rate=p, multiplicity=row["n"],
        A=row["a"], C=row["C"], K_plus=k_plus, exact_bond_gain=row["k_bond"] - k_minus,
        exact_fk_charge=p * (1 - p) * row["C"], maximum_open_term_charge=alignment,
        native_gain=native - k_minus, squared_gain=squared - k_minus,
        orientation_gain=orientation - k_minus, symmetric_gain=symmetric - k_minus,
        paid_gain=paid - k_minus, best_gain=max(squared, paid) - k_minus,
        native_to_paid=native - paid, squared_to_paid=paid - squared,
        paid_below_exact=row["k_bond"] - paid,
        root_product_charge=root_cost, root_product_gain=root_paid - k_minus,
        root_product_minus_squared=root_paid - squared,
        root_product_best_gain=root_best - k_minus,
        root_product_best_improvement=root_best - squared,
        root_product_charge_below_true=max(0., p*(1-p)*row["C"] - root_cost),
        squared_rate=p*p,
        optimal_rate=(p*p + p*(1-p)*row["a"]/(row["a"]+row["C"]))
        if row["a"]+row["C"] > 1e-14 else p*p,
    )


def ratio(numerator, denominator):
    return numerator / denominator if denominator > 0 else None


def aggregate(rows, unit):
    if not rows:
        return {}
    data = [quantities(row) for row in rows]
    means = {key: fmean(row[key] for row in data) for key in data[0]}
    unchanged = ("contact_correlation", "fk_open_rate", "multiplicity", "squared_rate", "optimal_rate")
    result = {key: value if key in unchanged else value / unit for key, value in means.items()}
    result.update(
        C_over_A=ratio(means["C"], means["A"]),
        C_over_K_plus=ratio(means["C"], means["K_plus"]),
        native_to_paid_over_native_gain=ratio(means["native_to_paid"], means["native_gain"]),
        paid_over_squared_gain=ratio(means["paid_gain"], means["squared_gain"]),
        paid_over_exact_bond_gain=ratio(means["paid_gain"], means["exact_bond_gain"]),
        paid_improved_share=fmean(row["squared_to_paid"] > 1e-10 * unit for row in data),
        native_paid_fraction_of_maximum_open_term_charge=ratio(
            means["native_to_paid"], means["maximum_open_term_charge"]),
        median_epsilon=median(row["epsilon"] for row in rows),
        root_product_improved_share=fmean(row["root_product_minus_squared"] > 1e-10 * unit for row in data),
        root_product_best_fraction_of_exact_gain=ratio(means["root_product_best_gain"], means["exact_bond_gain"]),
        root_product_best_fraction_of_recoverable_gain=ratio(
            means["root_product_best_improvement"], means["exact_bond_gain"] - means["squared_gain"]),
        largest_root_product_charge_shortfall=max(row["root_product_charge_below_true"] for row in data) / unit,
        median_eta=median(row["eta"] for row in rows),
    )
    return result


def panel(side, kept, executable, temporary, pool):
    collected = list(pool.map(lambda i: collect(executable, temporary, side, i, kept), range(CHAINS)))
    chains = [chain for chain, _ in collected]
    rows = [row for chain in chains for row in chain]
    unit = fmean(row["native_v"] for row in rows)**2
    selectors = dict(
        all_nonbridges=lambda row: row["n"] > 0,
        conducting=conducting,
        conducting_with_positive_gain=lambda row: conducting(row)
        and row["k_bond"] - row["k_minus"] > 1e-10 * unit,
    )
    panels = {}
    for subset, select in selectors.items():
        selected = [row for row in rows if select(row)]
        center = aggregate(selected, unit)
        delete_chain = []
        for index in range(CHAINS):
            retained = [row for j, chain in enumerate(chains) if index != j for row in chain]
            delete_chain.append(aggregate([row for row in retained if select(row)],
                                         fmean(row["native_v"] for row in retained)**2))
        errors = {}
        for key in center:
            deleted_values = [item.get(key) for item in delete_chain]
            errors[key] = sqrt(CHAINS - 1)*pstdev(deleted_values) if None not in deleted_values else None
        panels[subset] = dict(reports=len(selected), mean=center, delete_chain_se=errors)
    return dict(side=side, sampled_reports=len(rows), native_variance=unit**0.5,
                subsets=panels, chains=[record for _, record in collected])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(16, 32), default=(16, 32))
    parser.add_argument("--kept", type=int, default=32)
    args = parser.parse_args()
    if args.kept < 2:
        parser.error("keep at least two reports per chain")
    with TemporaryDirectory(prefix="seam-port-probe-") as directory, ThreadPoolExecutor(CHAINS) as pool:
        temporary = Path(directory)
        executable = temporary / "sample"
        subprocess.run(["clang++", "-std=c++20", "-O3", HERE / "seam-port-probe.cpp", "-o", executable], check=True)
        subprocess.run([executable, "--verify"], check=True)
        result = dict(
            beta=0.221654626, boundary="free", burn=BURN, stride=STRIDE, kept_per_chain=args.kept,
            original_windows="The four smooth normalized tetrahedral windows of seam-cycle-probe.cpp.",
            report="Native FK child quotient, followed by the existing three native reveal batches with cumulative budgets L²/128, L²/32, L²/8.",
            model="H is the soft two-hub forest of the terminal native conditional quotient Q. Add only the first omitted contact e in the quotient's multiplicity/mass/ID ordering. The probe's exact moment graphs are H, H+e, and H with e contracted. The contact is a nonbridge in H+e. Its FK rate belongs to H+e. No rates or charges for full Q are inferred.",
            certificate="Native is (1−p)K_minus+pK_plus. Squared is K_minus+p²(K_plus−K_minus). Paid subtracts p(1−p)K_plus times the smaller of the orientation or symmetric port costs from Native. Best takes the larger of Paid and Squared.",
            port_cost="Orientation uses (1−c)² times the smaller sum of the three smallest r_i or the three smallest 1−r_i, capped at one. Symmetric uses (1−c²)² times the probability of exactly two successes in four independent Bernoulli(r_i) draws. Set both costs to one if a leg falls below the conducting threshold. Clip computed r_i to [0,1] for roundoff after checking the excess is at most 5e−6.",
            root_product_comparison="The sharper cap replaces eta K_plus by 2 eta times the product of the four contracted port correlations. Root-product best takes the greater of the resulting additive native-p bound and the squared bound. Its recovery fraction divides the improvement over squared by the exact H+e gain over squared.",
            subsets="Conducting requires a_i+b_i>1e−9 for every window and 1−c>1e−12. Positive gain additionally requires K(H+e)−K(H) greater than 1e−10 times the variance-squared unit.",
            unit="Square of the mean native individual window variance estimated with four native conditional sweeps per report. Ratio fields use ratios of sums on the indicated subset. Rates, contact correlation, multiplicity, and shares are dimensionless.",
            panels=[panel(side, args.kept, executable, temporary, pool) for side in args.side],
        )
    output = HERE.parent / "output" / "seam-port-probe.json"
    output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for entry in result["panels"]:
        data = entry["subsets"]["conducting_with_positive_gain"]
        print(entry["side"], data["reports"], {key: data["mean"].get(key) for key in (
            "C_over_A", "root_product_charge", "root_product_best_improvement",
            "root_product_best_fraction_of_recoverable_gain", "root_product_improved_share")})


if __name__ == "__main__":
    main()

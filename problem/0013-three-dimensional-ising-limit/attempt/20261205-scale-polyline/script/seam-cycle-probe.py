"""Paired native-seam cactus probe of the original smooth free-box four windows."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from math import isfinite, sqrt
from pathlib import Path
from statistics import fmean, pstdev
import subprocess

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-cycle-probe"
BURN = 1024
STRIDE = 3
CHAINS = 4
PAIRS = [("01", "23"), ("02", "13"), ("03", "12")]


def collect(side, index, kept, executable, nested):
    seed = int.from_bytes(sha256(f"seam-forest/reveal/v1/{side}/{index}".encode()).digest()[:8], "big")
    prefix = "nested-" if nested else ""
    path = RAW / f"{prefix}{side}-{index}-{kept}.csv"
    if executable:
        temp = path.with_suffix(".partial")
        command = [executable, str(side), str(seed), str(BURN), str(kept), str(STRIDE), temp]
        subprocess.run(command + (["--nested"] if nested else []), check=True)
        temp.replace(path)
    with path.open() as stream:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]
    if len(rows) != kept or any(not all(map(isfinite, row.values())) for row in rows):
        raise ValueError(f"invalid native report record {path}")
    return rows, dict(file=str(path.relative_to(OUTPUT)), seed=seed, sha256=sha256(path.read_bytes()).hexdigest())


def chain_statistics(chains):
    def mean(value):
        return fmean(fmean(map(value, chain)) for chain in chains)

    def mean_product(left, right):
        x = [fmean(map(left, chain)) for chain in chains]
        y = [fmean(map(right, chain)) for chain in chains]
        return fmean(a * b for i, a in enumerate(x) for j, b in enumerate(y) if i != j)

    def covariance(left, right):
        return mean(lambda row: left(row) * right(row)) - mean_product(left, right)

    return mean, mean_product, covariance


def col(name):
    return lambda row: row[name]


def report_charge_bounds(native, predictor, covariance, block_observable=None):
    lower = upper = 0.
    for x, y in PAIRS:
        h_x, h_y = predictor(x), predictor(y)
        t_x, t_y = native(x), native(y)
        bounds = []
        for sign in (1, -1):
            def predict(row): return h_x(row) + sign * h_y(row)
            def observed(row): return t_x(row) + sign * t_y(row)
            # Total variance gives the upper bound. The report-measurable forest
            # predictor supplies the lower bound by nonnegative residual variance.
            if block_observable:
                early = block_observable(0, x, y, sign)
                late = block_observable(1, x, y, sign)
                bound_hi = covariance(early, late)
            else:
                bound_hi = covariance(observed, observed)
            bound_lo = max(0., 2 * covariance(observed, predict) - covariance(predict, predict))
            bounds.append((bound_lo, bound_hi))
        # Polarize the two real variances. Mixed lagged covariance alone has no signed error.
        lower += (bounds[0][0] - bounds[1][1]) / 4
        upper += (bounds[0][1] - bounds[1][0]) / 4
    return lower, upper


def panel(chains):
    mean, mean_product, covariance = chain_statistics(chains)

    def native(name):
        return lambda row: (row[f"q0_{name}"] + row[f"q1_{name}"] + row[f"q2_{name}"]) / 3

    def mixed(model, left, right):
        return col(f"{model}_g{left}"), col(f"{model}_g{right}")

    variance = mean(native("v"))
    unit = variance ** 2
    outcome = dict(native_individual_variance=variance)
    for key in ("vertices", "contacts", "forest_contacts", "chords", "physical_bonds"):
        outcome[f"mean_{key}"] = mean(col(key))
    outcome["mean_omitted_contacts"] = outcome["mean_contacts"] - outcome["mean_forest_contacts"]
    for key in ("first_gain", "quadratic_lower"):
        outcome[key] = mean(col(key)) / unit
    outcome["exact_paired_gain"] = mean(lambda row: row["cactus_k"] - row["forest_k"]) / unit
    outcome["quadratic_share"] = outcome["quadratic_lower"] / outcome["exact_paired_gain"]
    outcome["share_reports_with_gain_above_1e-10"] = mean(
        lambda row: row["cactus_k"] - row["forest_k"] > 1e-10 * unit
    )
    outcome["native_unconditional_k"] = (sum(mean_product(native(f"g{x}"), native(f"g{y}"))
                                             for x, y in PAIRS) - mean(native("m4"))) / unit
    for model in ("forest", "cactus"):
        k = mean(col(f"{model}_k")) / unit
        charge = sum(covariance(*mixed(model, x, y)) for x, y in PAIRS) / unit
        outcome[f"{model}_conditional_k"] = k
        outcome[f"{model}_mixture_charge"] = charge
        outcome[f"{model}_mixture_k"] = k - charge
    outcome["edited_mixture_gain"] = outcome["cactus_mixture_k"] - outcome["forest_mixture_k"]

    lower, upper = report_charge_bounds(lambda p: native(f"g{p}"), lambda p: col(f"cactus_g{p}"), covariance)
    lagged = 0.
    for x, y in PAIRS:
        early_x, early_y = mixed("q0", x, y)
        late_x, late_y = mixed("q2", x, y)
        lagged += (covariance(early_x, late_y) + covariance(early_y, late_x)) / 2
    outcome["native_charge_lower_estimate"] = lower / unit
    outcome["native_charge_upper_estimate"] = upper / unit
    outcome["native_charge_lagged_estimate"] = lagged / unit
    for model in ("forest", "cactus"):
        k = outcome[f"{model}_conditional_k"]
        outcome[f"{model}_native_net_lower_estimate"] = k - upper / unit
        outcome[f"{model}_native_net_upper_estimate"] = k - lower / unit
        outcome[f"{model}_native_net_lagged_estimate"] = k - lagged / unit
    outcome["quadratic_only_native_net_lower_estimate"] = (
        outcome["forest_native_net_lower_estimate"] + outcome["quadratic_lower"]
    )
    outcome["initial_forest_conditional_k"] = mean(col("initial_k")) / unit
    outcome["squared_rule_forest_conditional_k"] = mean(col("squared_k")) / unit
    outcome["squared_rule_gain_over_initial"] = mean(lambda row: row["squared_k"] - row["initial_k"]) / unit
    outcome["native_query_gain_over_initial"] = mean(lambda row: row["forest_k"] - row["initial_k"]) / unit
    outcome["squared_rule_minus_native_query"] = mean(lambda row: row["squared_k"] - row["forest_k"]) / unit
    for size in ("weak", "strong"):
        trials = mean(col(f"{size}_trials"))
        outcome[f"squared_rule_{size}_trials"] = trials
        outcome[f"squared_rule_{size}_contract_rate"] = mean(col(f"{size}_contract")) / trials
    outcome["lookahead_gain_over_initial"] = mean(col("lookahead_gain")) / unit
    outcome["lookahead_selected_share"] = mean(lambda row: row["lookahead_rank"] > 0)
    outcome["lookahead_selected_mean_multiplicity"] = (
        mean(col("lookahead_multiplicity")) / outcome["lookahead_selected_share"]
        if outcome["lookahead_selected_share"] else 0.
    )
    for rank in range(1,5):
        outcome[f"lookahead_rank_{rank}_share"] = mean(lambda row: row["lookahead_rank"] == rank)
    return outcome


def nested_panel(chains):
    mean, _, covariance = chain_statistics(chains)
    native_variance = mean(lambda row: row["native_v"])
    unit = native_variance**2
    out = dict(native_individual_variance=native_variance)
    for key in ("initial_k", "child_expected_gain", "child_realized_gain", "parent_gain", "parent_only_gain"):
        out[key] = mean(lambda row: row[key]) / unit
    for key in ("child_trials", "child_contracts", "initial_atoms", "arrived_atoms"):
        out[key] = mean(lambda row: row[key])
    out["parent_selected_share"] = mean(lambda row: row["parent_rank"] > 0)
    out["parent_only_selected_share"] = mean(lambda row: row["parent_only_rank"] > 0)
    out["nested_expected_gain"] = mean(lambda row: row["child_expected_gain"] + row["parent_gain"]) / unit
    out["nested_realized_gain"] = mean(lambda row: row["child_realized_gain"] + row["parent_gain"]) / unit
    out["parent_response_to_child_edits"] = mean(lambda row: row["parent_gain"] - row["parent_only_gain"]) / unit
    out["nested_gain_over_parent_only"] = mean(
        lambda row: row["child_expected_gain"] + row["parent_gain"] - row["parent_only_gain"]
    ) / unit
    out["nested_conditional_k"] = out["initial_k"] + out["nested_expected_gain"]
    def native(p):
        return lambda row: (row[f"native0_g{p}"] + row[f"native1_g{p}"]) / 2

    def predictor(p):
        return col(f"initial_g{p}")

    def blocks(b, x, y, sign):
        return lambda row: row[f"native{b}_g{x}"] + sign * row[f"native{b}_g{y}"]

    lower, upper = report_charge_bounds(native, predictor, covariance)
    # Spectral positivity of the FK Swendsen-Wang kernel applies to one observable
    # across the two time blocks; their conditional covariance is nonnegative.
    _, lagged_upper = report_charge_bounds(native, predictor, covariance, blocks)
    out["native_charge_lower_estimate"] = lower / unit
    out["native_charge_upper_estimate"] = upper / unit
    out["native_charge_lagged_upper_estimate"] = lagged_upper / unit
    out["initial_native_net_lower_estimate"] = out["initial_k"] - upper / unit
    out["parent_only_native_net_lower_estimate"] = out["initial_k"] + out["parent_only_gain"] - upper / unit
    out["nested_native_net_lower_estimate"] = out["nested_conditional_k"] - upper / unit
    out["nested_native_net_lagged_lower_estimate"] = out["nested_conditional_k"] - lagged_upper / unit
    out["nested_native_net_upper_estimate"] = out["nested_conditional_k"] - lower / unit
    return out


def summarize(side, kept, executable, nested=False):
    with ThreadPoolExecutor(CHAINS) as pool:
        data = list(pool.map(lambda i: collect(side, i, kept, executable, nested), range(CHAINS)))
    chains = [chain for chain, _ in data]
    statistic = nested_panel if nested else panel
    center = statistic(chains)
    delete_one = [statistic(chains[:i] + chains[i+1:]) for i in range(CHAINS)]
    stages = [side // 4, side // 2, side] if nested else [side**2 // f for f in (128, 32, 8)]
    return dict(side=side, stages=stages,
                central=center, chain_se={key: sqrt(CHAINS-1)*pstdev(x[key] for x in delete_one) for key in center},
                halves=[statistic([chain[:kept//2] for chain in chains]), statistic([chain[kept//2:] for chain in chains])],
                records=[record for _, record in data])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect", action="store_true")
    parser.add_argument("--nested", action="store_true")
    parser.add_argument("--kept", type=int, default=128)
    parser.add_argument("--sides", type=int, nargs="+", choices=[16,32])
    args = parser.parse_args()
    if args.kept < 2:
        parser.error("need at least two draws per chain")
    executable = None
    if args.collect:
        RAW.mkdir(parents=True, exist_ok=True)
        executable = RAW / "sample"
        subprocess.run(["c++", "-std=c++20", "-O3", HERE / "seam-cycle-probe.cpp", "-o", executable], check=True)
        subprocess.run([executable, "--verify"], check=True)
    sides = args.sides or ([16] if args.nested else [16,32])
    result = dict(beta=.221654626, boundary="free", burn=BURN, kept=args.kept, chains=CHAINS,
                  stride=STRIDE, native_conditional_sweeps=32 if args.nested else 48,
                  windows="Normalized product exp(1-1/(1-(6d/L)^2)) for each axial distance d<L/6; centered at L/4+L/2 times the axial bits of octants 000,011,101,110",
                  unit="square of the mean native individual window variance",
                  panels=[summarize(side, args.kept, executable, args.nested) for side in sides])
    if args.nested:
        result.update(
            initial_report="Reveal FK bonds only inside the 64 grandchild cubes of side L/4 in the equilibrium native free cube. Both seam layers are unrevealed and keep all original physical couplings in the conditional quotient.",
            child_policy="Process the eight top-child cubes in fixed octant order. Within each, shortlist the two highest current mass-product times tanh(beta*n) contact bundles on that child's internal seams. Choose at most one contact using the gain in exact coin-averaged whole-quotient two-hub-forest four-point with a skip option. Sample the selected tanh^2 coin, transport original masses, and merge physical contacts on the reached quotient.",
            parent_policy="On the reached graph score the four strongest current contacts between top children with the same criterion. Integrate the selected parent coin exactly. The parent-only control applies this step to the initial whole quotient.",
            estimator="Add the exact conditional expected lower-layer gains at states visited on one independently sampled child trajectory to the final expected parent gain. The sum estimates the policy's expected increase in the conditional certificate. The realized child gain provides a noisier check.",
            native_charge="All arms share the covariance charge of the original grandchild report. Polarize native conditional pair variances, upper-bound them by total variance of the 32-step FK means, and lower-bound them by projection on the exact initial forest. Separately report a lagged population upper bound using the early/late covariance of the same polarizing observable. Use distinct chains for products of means. The net interval estimates population bound endpoints, with sampling uncertainty.",
        )
        path = OUTPUT / "seam-cycle-probe-nested.json"
        path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
        for p in result["panels"]:
            print(p["side"], {key: (p["central"][key], p["chain_se"][key]) for key in
                  ("child_expected_gain", "parent_gain", "parent_only_gain", "nested_expected_gain",
                   "native_charge_upper_estimate", "nested_native_net_lower_estimate", "nested_native_net_lagged_lower_estimate")})
        return
    result.update(
                  chords="On the same terminal report as the original two-hub forest, greedily keep each omitted physical contact bundle in existing coupling/mass/ID order if its forest path shares no tree edge with earlier kept chords",
                  squared_rule="An independent branch of the same raw child reports uses the same three budgets and re-ranks its current contacts at each batch. Each chosen physical bundle contracts with independent probability tanh(beta*n)^2 and is otherwise deleted. Weak means n=1 and strong means n>=2. Its comparisons are conditional four-point gains over the initial two-hub forest, with its own added coins included in the conditional average.",
                  lookahead="On the initial child report, shortlist the four largest physical contact scores m_i*m_j*tanh(beta*n). For each candidate rebuild the two-hub forest in both the deletion and contraction branches and average their conditional four-points with exact coin weights. Keep the largest gain over the initial forest, including a zero-gain skip. Gains below 1e-16 in raw fourth-moment units are treated as numerical zero.",
                  notes="The quadratic lower is sequential. The native net includes the common native report charge, while the edited mixture includes each edited graph's own report charge. Native net bracket endpoints estimate population bounds by polarization and total variance and have sampling errors. The mixed-lag estimate has no general error sign.")
    path = OUTPUT / "seam-cycle-probe.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for p in result["panels"]:
        print(p["side"], {key: (p["central"][key], p["chain_se"][key]) for key in
              ("mean_chords", "exact_paired_gain", "quadratic_lower", "cactus_native_net_lower_estimate",
               "squared_rule_gain_over_initial", "native_query_gain_over_initial", "lookahead_gain_over_initial")})


if __name__ == "__main__":
    main()

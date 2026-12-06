"""Split a paired change in contact budget by the number of forest hubs."""
from importlib import import_module
import json
from statistics import fmean

seam = import_module("seam-forest-increment")
HUBS = (0, 2, 4)
RAW = seam.OUTPUT / "raw"


def statistics(chains, before, after):
    draws = [d for chain in chains for d in chain]
    variance = fmean(float(row["t16"]) for d in draws for row in d[:3])
    unit = variance**2
    result = {}
    for idx, label in ((before, "before"), (after, "after")):
        endpoints = [[float(d[idx]["t16"]) for d in chain] for chain in chains]
        pairs = [[(x, x) for x in values] for values in endpoints]
        fee = 3 * seam.cross_chain_covariance(pairs) / unit
        predictions = [[float(d[idx]["v4"]) for d in chain] for chain in chains]
        cross = seam.cross_chain_covariance([list(zip(t, v)) for t, v in zip(endpoints, predictions)])
        var = seam.cross_chain_covariance([[(v, v) for v in group] for group in predictions])
        fee_floor = 3 * max(0., 2 * cross - var) / unit
        result[f"{label}_fee_upper"] = fee
        for hubs in HUBS:
            k = fmean(float(d[idx][f"k{hubs}"]) for d in draws) / unit
            result[f"{label}_k{hubs}"] = k
            result[f"{label}_lower{hubs}"] = k - fee
            result[f"{label}_upper{hubs}"] = k - fee_floor
        for fewer, more in zip(HUBS, HUBS[1:]):
            result[f"{label}_extra{more}"] = result[f"{label}_k{more}"] - result[f"{label}_k{fewer}"]
        # Keep the two largest hubs only when the plain forest has kurtosis at most two.
        # This event is known from that forest alone, before making the choice.
        marked = [d[idx] for d in draws if float(d[idx]["k0"]) >= float(d[idx]["v0"])**2]
        retained = sum(float(row["k2"]) - float(row["k0"]) for row in marked) / (len(draws) * unit)
        result[f"{label}_marked_probability"] = len(marked) / len(draws)
        result[f"{label}_marked_extra2"] = retained
        result[f"{label}_marked_lower"] = result[f"{label}_lower0"] + retained

    # The earlier four-hub second moment is measurable under the earlier report.
    # This single bound on the change in the true variance works for all three forests.
    residuals = [[float(d[after]["t16"]) - float(d[before]["v4"]) for d in chain] for chain in chains]
    fee_delta = 3 * seam.cross_chain_covariance([[(r, r) for r in group] for group in residuals]) / unit
    result["increment_fee_upper"] = fee_delta
    for hubs in HUBS:
        k_delta = result[f"after_k{hubs}"] - result[f"before_k{hubs}"]
        result[f"gain_k{hubs}"] = k_delta
        result[f"increment_lower{hubs}"] = k_delta - fee_delta
        result[f"endpoint_change{hubs}"] = result[f"after_lower{hubs}"] - result[f"before_lower{hubs}"]
    for hubs in HUBS[1:]:
        result[f"change_extra{hubs}"] = result[f"after_extra{hubs}"] - result[f"before_extra{hubs}"]
    return result


def panel(paths, start, end):
    chains = [seam.read_chain(p) for p in paths]
    if not chains or len(set(map(len, chains))) != 1:
        raise ValueError("expected complete equally sized chains")
    return dict(before=seam.STAGES[start], after=seam.STAGES[end],
                files=[str(p.relative_to(seam.OUTPUT)) for p in paths],
                reports_per_chain=len(chains[0]),
                **seam.jackknife(chains, lambda cs: statistics(cs, start, end)))


def main():
    cpu = RAW / "seam-forest"
    gpu = RAW / "metal-seam"
    first = [gpu / f"reveal-256-{i}-64.csv" for i in range(4)]
    pilot = [gpu / f"area-256-{i}-64.csv" for i in range(4)]
    confirm = [gpu / f"confirm-256-{i}-64.csv" for i in range(8)]
    result = {f"L{L}_matched_area": panel([cpu / f"reveal-{L}-{i}-256.csv" for i in range(4)],
                                          start, end)
              for L, start, end in ((64, 0, 1), (128, 1, 2))}
    for name, chains in (("initial", pilot), ("confirm", confirm), ("pooled", pilot + confirm)):
        result[f"L256_area_{name}"] = panel(chains, 2, 3)
    result["L256_fixed_pooled"] = panel(first + pilot + confirm, 1, 2)
    (seam.OUTPUT / "seam-hub-budget.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

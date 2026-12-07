"""Read site-weighted cluster tails from the full archived free-box rank chains."""

import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
RAW = HERE.parents[1] / "20261205-scale-polyline" / "output" / "raw" / "fk-parent-fraction-deep"
SAMPLES_PER_CHAIN = {32: 2048, 64: 1024, 128: 512, 256: 96}
ARMS = ("native", "P75")
THETA = 0.25


def read_chain(side, chain):
    low = math.isqrt(side**3 - 1) + 1
    high = side**2
    thresholds = sorted({low, high} | ({4096, 8192, 16384} if side >= 128 else set()))
    total = {arm: {m: 0 for m in thresholds} for arm in ARMS}
    shell = dict.fromkeys(ARMS, 0.0)
    rank_256_max = dict.fromkeys(ARMS, 0)
    samples = 0
    with (RAW / f"free-{side}-{chain}.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        header = next(rows)
        starts = {arm: header.index(f"{arm}_a1") for arm in ARMS}
        seconds = {arm: header.index(f"{arm}_second") for arm in ARMS}
        for arm, start in starts.items():
            assert header[start:start + 256] == [f"{arm}_a{i}" for i in range(1, 257)]
        for row in rows:
            samples += 1
            for arm, start in starts.items():
                masses = [int(v) for v in row[start:start + 256]]
                if masses[-1] >= min(thresholds):
                    raise ValueError(f"rank cutoff could hide qualifying masses at {side=} {chain=} {samples=}")
                if any(a < b for a, b in zip(masses, masses[1:])) or masses[-1] < 0:
                    raise ValueError("cluster ranks out of order")
                if sum(masses) > side**3 or sum(a*a for a in masses) > int(row[seconds[arm]]):
                    raise ValueError("rank mass or second moment exceeds its full volume")
                rank_256_max[arm] = max(rank_256_max[arm], masses[-1])
                for m in thresholds:
                    total[arm][m] += sum(a for a in masses if a >= m)
                shell[arm] += sum(a**(1 + THETA) for a in masses if low <= a < high)
    if samples != SAMPLES_PER_CHAIN[side]:
        raise ValueError(f"unexpected length for {side=} {chain=}")
    result = {}
    for arm in ARMS:
        fraction = {m: v / (samples * side**3) for m, v in total[arm].items()}
        values = {f"tail_{m}": p for m, p in fraction.items()}
        values.update({
            "low_tail": fraction[low],
            "high_tail": fraction[high],
            "low_rescaled_quarter": low**THETA * fraction[low],
            "high_rescaled_quarter": high**THETA * fraction[high],
            "quarter_moment_in_band": shell[arm] / (samples * side**3),
        })
        result[arm] = {"max_rank_256": rank_256_max[arm], "means": values}
    return {"chain": chain, "samples": samples, "arms": result}


def estimates(chains, side, arm):
    records = [c["arms"][arm]["means"] for c in chains]
    low = math.isqrt(side**3 - 1) + 1
    high = side**2

    def evaluate(rows):
        values = {k: mean(row[k] for row in rows) for k in rows[0]}
        values["within_box_band_slope"] = math.log(values["low_tail"] / values["high_tail"]) / math.log(high / low)
        if side >= 128:
            values["fixed_mass_slope_4096_to_16384"] = math.log(values["tail_4096"] / values["tail_16384"]) / math.log(4)
        return values

    full = evaluate(records)
    dropped = [evaluate(records[:i] + records[i+1:]) for i in range(len(records))]
    output = {}
    for key, value in full.items():
        replicas = [row[key] for row in dropped]
        stderr = math.sqrt(0.75 * sum((x - mean(replicas))**2 for x in replicas))
        output[key] = {"mean": value, "chain_se": stderr}
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "mass-tail-result.json")
    args = parser.parse_args()
    result = {"format": "retained-site-mass-tail/1", "beta": 0.221654626, "theta": THETA, "hosts": []}
    for side in SAMPLES_PER_CHAIN:
        chains = [read_chain(side, chain) for chain in range(4)]
        result["hosts"].append({
            "side": side, "low": math.isqrt(side**3 - 1) + 1, "high": side**2,
            "samples": sum(chain["samples"] for chain in chains), "chains": chains,
            "pooled": {arm: estimates(chains, side, arm) for arm in ARMS},
        })
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

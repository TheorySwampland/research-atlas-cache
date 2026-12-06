"""Resolve the initial log tail derivative into dyadic layers without resampling."""

import argparse
import csv
import json
from math import fsum, sqrt
from pathlib import Path


OUTPUT = Path(__file__).resolve().parent.parent / "output"
SIDE = 32
THRESHOLD = 32


def read_chain(path, parents, anchors, threshold_index):
    sums = [0.] * len(parents)
    event_sums = [0.] * len(parents)
    event = 0.
    count = 0
    with (OUTPUT / path).open(newline="") as stream:
        for count, row in enumerate(csv.reader(stream), start=1):
            f = int(row[2 * len(parents) + threshold_index]) / anchors
            event += f
            for j, n in enumerate(parents):
                i = int(row[2 * j + 1]) / n
                sums[j] += i
                event_sums[j] += f * i
    return count, event, sums, event_sums


def evaluate(chains, num_layers):
    count = sum(c[0] for c in chains)
    event = fsum(c[1] for c in chains)
    mean = [fsum(c[2][j] for c in chains) / count for j in range(num_layers)]
    conditional = [fsum(c[3][j] for c in chains) / event for j in range(num_layers)]
    influence = [a - b for a, b in zip(conditional, mean)]
    return mean, conditional, influence, fsum(influence)


def jackknife(samples):
    count = len(samples)
    average = fsum(samples) / count
    return sqrt((count - 1) / count * fsum((x - average)**2 for x in samples))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, nargs="+", help="existing vacuum-scale reports")
    args = parser.parse_args()

    result = {}
    for path in args.report:
        data = json.loads(path.read_text())
        boundary = data.get("boundary", "periodic")
        report = data["extent"][str(SIDE)]
        parents = report["parents_per_layer"]
        anchors = SIDE**3 if boundary == "periodic" else 8
        threshold_index = data["thresholds"].index(THRESHOLD)
        chains = [read_chain(c["raw"], parents, anchors, threshold_index) for c in report["chains"]]
        mean, conditional, influence, total = evaluate(chains, len(parents))
        leave_one_out = [evaluate(chains[:j] + chains[j+1:], len(parents))
                         for j in range(len(chains))]
        row = {
            "reference": path.name,
            "layer": {str(2**(j+1)): {
                "unconditional": mean[j], "given_event": conditional[j],
                "log_probability_derivative": influence[j],
                "stderr": jackknife([r[2][j] for r in leave_one_out]),
            } for j in range(len(parents))},
            "total_derivative": total,
            "total_stderr": jackknife([r[3] for r in leave_one_out]),
        }
        result[boundary] = row
    output = OUTPUT / "vacuum-scale-influence32.json"
    output.write_text(json.dumps({"side": SIDE, "threshold": THRESHOLD,
                                  "uncertainty": "paired delete-one-chain jackknife",
                                  "boundary": result}, indent=2) + "\n")
    print(output)


if __name__ == "__main__":
    main()

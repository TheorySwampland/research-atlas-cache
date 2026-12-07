"""Summarize magnetic weights and four-point masses for split total-odd components."""

from math import sqrt
from pathlib import Path
import sys

WIDTHS = (16, 24, 32, 48)
CHAINS = range(8)
RADII = (1, 2, 4)
GROUPS = ("all", "separated8", "separated4")
CHAIN_METADATA_FIELDS = 4

RAW_MEASURES = ["H", "H2", "C", "T", "X"]
SUMMARY_MEASURES = [
    "Q_sep", "Q_C_and_sep", "sep_given_C", "sep_given_T", "sep_given_X",
    "qC_given_sep", "qT_given_sep", "qX_given_sep",
]
for radius in RADII:
    for name in ("R", "inner", "RX", "innerX", "RC", "innerC"):
        RAW_MEASURES.append(f"{name}{radius}")
    for name in (
        "native_R", "native_inner", "connected_R", "connected_inner",
        "readout_R", "readout_inner", "X_inner_fraction",
    ):
        SUMMARY_MEASURES.append(f"{name}{radius}")


def load(path):
    return [
        list(map(float, line.split()))
        for line in path.read_text().splitlines()
        if line and not line.startswith("#")
    ]


def estimates(rows, group_index):
    """Form ratios after pooling the chain totals, with the indicated magnetic denominator."""
    start = CHAIN_METADATA_FIELDS + len(RAW_MEASURES) * group_index
    totals = [sum(row[start + i] for row in rows) for i in range(len(RAW_MEASURES))]
    weight, _, connected, together, across = totals[:5]

    all_group = [sum(row[CHAIN_METADATA_FIELDS + i] for row in rows) for i in range(5)]
    all_weight, _, all_connected, all_together, all_across = all_group
    values = [
        weight / all_weight,
        connected / all_weight,
        connected / all_connected,
        together / all_together,
        across / all_across,
        connected / weight,
        together / weight,
        across / weight,
    ]

    for radius_index in range(len(RADII)):
        offset = 5 + 6 * radius_index
        near, inner, near_across, inner_across, near_connected, inner_connected = totals[offset:offset + 6]
        values.extend([
            near / all_weight,
            inner / all_weight,
            near_connected / all_weight,
            inner_connected / all_weight,
            1.5 * near_across / all_weight,
            1.5 * inner_across / all_weight,
            inner_across / max(1e-100, across),
        ])
    return values


def combine_chains(raw_dir, chain_path):
    columns = [f"{group}_{measure}" for group in GROUPS for measure in RAW_MEASURES]
    header = "# W id warm sweeps " + " ".join(columns)
    chain_rows = [
        (raw_dir / f"{width}-{chain}").read_text()
        for width in WIDTHS
        for chain in CHAINS
    ]
    chain_path.write_text(header + "\n" + "".join(chain_rows))


def summarize(chain_path, summary_path):
    rows = load(chain_path)
    output = ["# W group measure estimate chain_delete_one_se"]
    for width in WIDTHS:
        width_rows = [row for row in rows if row[0] == width]
        assert [row[1] for row in width_rows] == list(CHAINS)
        for group_index, group_name in enumerate(GROUPS):
            point = estimates(width_rows, group_index)
            leave_one_out = [
                estimates(width_rows[:i] + width_rows[i + 1:], group_index)
                for i in CHAINS
            ]
            for field, measure in enumerate(SUMMARY_MEASURES):
                sample = [estimate[field] for estimate in leave_one_out]
                mean = sum(sample) / len(sample)
                squared_deviations = sum((value - mean) ** 2 for value in sample)
                error = sqrt((len(sample) - 1) / len(sample) * squared_deviations)
                output.append(f"{width} {group_name} {measure} {point[field]:.10f} {error:.10f}")
    summary_path.write_text("\n".join(output) + "\n")


if __name__ == "__main__":
    output_dir = Path(sys.argv[1])
    chain_path = output_dir / "marked-distance-chain.tsv"
    if len(sys.argv) > 2:
        combine_chains(Path(sys.argv[2]), chain_path)
    summarize(chain_path, output_dir / "marked-distance-summary.tsv")

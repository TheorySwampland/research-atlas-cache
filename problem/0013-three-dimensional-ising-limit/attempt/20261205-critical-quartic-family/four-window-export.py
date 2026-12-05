# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib"]
# ///
"""Bundle analysis outputs, tabulate finite-size estimates, and draw the main free-box comparison."""

import argparse
import csv
import gzip
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    book = {}
    for name in ("main", "joint", "radial", "repeat", "hyper"):
        book[name] = json.loads((args.input_dir / f"{name}.json").read_text())
    packed = json.dumps(book, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()
    (args.output_dir / "four-window-statistics.json.gz").write_bytes(gzip.compress(packed, mtime=0))

    joint = {(c["L"], c["R"]): c for c in book["joint"]["cases"]}
    rows = []

    def add(bc, size, r, model, estimate, change=None, ess=None, gain=None, status="measured"):
        interval = estimate.get("ci95") or [None, None]
        diff = change or {}
        diff_interval = diff.get("ci95") or [None, None]
        rows.append(dict(bc=bc, L=size, R=r, model=model, D=estimate["estimate"], se=estimate.get("se"),
                         lo95=interval[0], hi95=interval[1], delta=diff.get("estimate"),
                         delta_se=diff.get("se"), delta_lo95=diff_interval[0], delta_hi95=diff_interval[1],
                         weight_ess_fraction=ess, star_gain_per_site=gain, status=status))

    for c in book["main"]["cases"]:
        bc, size, r = c["bc"], c["L"], c["R"]
        paths = c["paths"]
        add(bc, size, r, "original", paths["disjoint"]["estimates"]["d0_fk"])
        for name, path in paths.items():
            e = path["estimates"]
            d, delta = e["d_modified"], e["delta"]
            ess = path["diagnostics"]["weight_ess_fraction"]
            if name == "disjoint" and bc == "f" and (size, r) in joint:
                case = joint[size, r]
                if case["main_matching"]["status"] != "exact":
                    raise ValueError("unmatched auxiliary FK records")
                d = case["estimates"]["d_modified_rb"]
                delta = case["estimates"]["delta_rb"]
            add(bc, size, r, name, d, delta, ess, e["star_gain_per_site"]["estimate"],
                "reweighted" if path["diagnostics"]["finite_h_overlap_ok"] else "low_overlap")

    for key in ("radial", "repeat", "hyper"):
        for c in book[key]["cases"]:
            e = c["estimates"]
            if "d_radial_calibrated" in e:
                add(c["bc"], c["L"], c["R"], key + "_direct", e["d_radial_calibrated"],
                    e["delta_radial_minus_hard"], c["calibration"]["weight_ess_fraction"],
                    status=c["resampling"]["status"] if "resampling" in c else c["calibration"]["status"])
    with (args.output_dir / "four-window-estimate.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    font_path = Path("/System/Library/Fonts/Hiragino Sans GB.ttc")
    chinese = font_path.is_file()
    font = FontProperties(fname=str(font_path)) if chinese else FontProperties()
    fig, ax = plt.subplots(figsize=(6.4, 3.7), layout="constrained")
    curves = [(6, 0.0, "#194369", "o"), (4, -0.24, "#ae6326", "v"),
              (8, 0.24, "#377c66", "^")]
    for aspect, offset, color, marker in curves:
        group = [row for row in rows if row["bc"] == "f" and row["L"] == aspect*row["R"]
                 and row["model"] == "original" and row["lo95"] is not None]
        ax.errorbar([v["R"] + offset for v in group], [v["D"] for v in group],
                    yerr=[v["D"] - v["lo95"] for v in group],
                    fmt=marker, capsize=3.5, color=color, label=f"L = {aspect}R")
    ax.axhline(0, color="#555555", linewidth=0.8)
    ax.set_xticks([4, 8, 12, 16])
    ax.set_xlabel("窗口边长 R" if chinese else "Window side R", fontproperties=font)
    ax.set_ylabel("归一化连通四点 D" if chinese else "Normalized connected four-point D", fontproperties=font)
    ax.set_title("原三维 Ising · 自由盒" if chinese else "Original 3D Ising, free boundaries",
                 fontproperties=font)
    ax.legend(prop=font, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", linewidth=0.6, alpha=0.22)
    fig.savefig(args.output_dir / "four-window-size.png", dpi=165)
    plt.close(fig)


if __name__ == "__main__":
    main()

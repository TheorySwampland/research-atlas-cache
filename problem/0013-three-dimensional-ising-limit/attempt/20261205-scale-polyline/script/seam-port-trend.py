"""Plot the matched-window direct source intersections from the source Gibbs chains."""

import json
import math
import subprocess
from pathlib import Path


OUTPUT = Path(__file__).resolve().parent.parent / "output"


def main():
    report = json.loads((OUTPUT / "seam-port-source-chain-trend.json").read_text())
    if not report["complete"]:
        raise SystemExit("The finite-size runs are still in progress.")
    rows = [r for r in report["estimates"] if r["pairing"] == "straight"]
    common = set.intersection(*(
        {r["side"] for r in rows if r["condition"] == mode}
        for mode in ("full_beta", "tuned")
    ))
    sides = sorted(common)
    if len(sides) < 2:
        raise ValueError("At least two shared sizes are required.")
    left, right, top, bottom = 92, 785, 76, 358
    span = math.log(sides[-1] / sides[0])

    def x_pos(side):
        return left + (right - left) * math.log(side / sides[0]) / span

    def y_pos(p):
        return bottom - (bottom - top) * p / .20

    graphic = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="840" height="445" viewBox="0 0 840 445">',
        '<rect width="840" height="445" fill="white"/>',
        '<g font-family="Hiragino Sans GB,Arial,sans-serif" fill="#222a31">',
        '<text x="44" y="38" font-size="23">两枚物理源分量的直接相遇率</text>',
    ]
    for percent in (0, 5, 10, 15, 20):
        y = y_pos(percent / 100)
        graphic += [
            f'<line x1="{left}" x2="{right}" y1="{y}" y2="{y}" stroke="#d9dee2"/>',
            f'<text x="{left-14}" y="{y+5}" font-size="15" text-anchor="end">{percent}%</text>',
        ]
    for side in sides:
        graphic.append(f'<text x="{x_pos(side):.1f}" y="384" font-size="15" text-anchor="middle">{side}</text>')
    graphic += [
        '<text x="440" y="411" font-size="16" text-anchor="middle">自由盒边长 L</text>',
        '<text x="44" y="434" font-size="13" fill="#53616e">相同宏观窗，直配源。有源 Gibbs 链，误差线为一标准误。</text>',
    ]
    for mode, title, color, label_x in (
        ("full_beta", "原强度", "#195884", 550),
        ("tuned", "调弱接面", "#b4532d", 666),
    ):
        series = sorted((r for r in rows if r["condition"] == mode and r["side"] in common),
                        key=lambda r: r["side"])
        if len(series) != len(sides):
            raise ValueError(f"Ambiguous size rows for {mode}")
        graphic += [
            f'<line x1="{label_x}" x2="{label_x+24}" y1="34" y2="34" stroke="{color}" stroke-width="3"/>',
            f'<text x="{label_x+32}" y="39" font-size="15">{title}</text>',
        ]
        coords = " ".join(f'{x_pos(r["side"]):.1f},{y_pos(r["direct_mean"]):.1f}' for r in series)
        graphic.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="2"/>')
        for row in series:
            x, mean, se = x_pos(row["side"]), row["direct_mean"], row["direct_se"]
            y, low, high = y_pos(mean), y_pos(mean - se), y_pos(mean + se)
            graphic.append(f'<path d="M{x:.1f},{low:.1f}V{high:.1f} M{x-5:.1f},{low:.1f}h10 M{x-5:.1f},{high:.1f}h10" fill="none" stroke="{color}" stroke-width="2"/>')
            if mode == "full_beta":
                graphic.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')
            else:
                graphic.append(f'<rect x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" fill="{color}"/>')
    graphic.append("</g></svg>")
    svg = OUTPUT / "seam-port-direct-trend.svg"
    svg.write_text("\n".join(graphic))
    subprocess.run(["rsvg-convert", "-w", "1260", "-o", str(svg.with_suffix(".png")), str(svg)], check=True)


if __name__ == "__main__":
    main()

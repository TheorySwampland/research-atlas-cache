"""Summarize all-heavy connectivity, best paths, and the face minorants."""

import argparse
import json
import math
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
PRIOR = runpy.run_path(str(HERE / "heavy-path-summary.py"))
COLLECTOR = PRIOR["COLLECTOR"]
DATA = COLLECTOR["DATA"] / "heavy-only"
FACE_NAMES = COLLECTOR["HEAVY_FACE_NAMES"]
PATCHES = range(COLLECTOR["SEAM_PATCHES"])
THRESHOLDS = COLLECTOR["HEAVY_PATH_THRESHOLDS"]


def face_metrics(fields, scale):
    metrics = {key + "_scaled": fields[key] / scale for key in FACE_NAMES}
    direct = fields["direct"]
    for key in FACE_NAMES:
        if key != "direct":
            metrics[f"{key}_over_direct"] = fields[key] / direct if direct else None
    return metrics


def estimate_level(chains, side, width):
    summarize_chains = PRIOR["BASE"]["summarize_chains"]

    def estimate(fields):
        volume = fields["parents"] * width**3
        scale = volume * width**1.5
        metrics = {}
        for arm in ("actual", "shadow"):
            kept = fields[f"{arm}_heavy_only"]
            full = fields[f"{arm}_heavy"]
            metrics[f"{arm}_heavy_only_over_full"] = kept / full if full else None
            metrics[f"{arm}_heavy_only_per_site"] = kept / volume
            metrics[f"{arm}_heavy_only_scaled"] = kept / scale
            metrics[f"{arm}_full_heavy_scaled"] = full / scale
        if width == side:
            best = fields["heavy_best_path"]
            shadow = fields["shadow_heavy_only"]
            metrics["heavy_best_path_scaled"] = best / scale
            metrics["heavy_best_path_per_site"] = best / volume
            metrics["heavy_best_path_over_shadow_heavy_only"] = best / shadow if shadow else None
        face_totals = {key: sum(fields[f"face_{patch}_{key}"] for patch in PATCHES) for key in FACE_NAMES}
        metrics |= {"all_faces_" + key: value for key, value in face_metrics(face_totals, scale).items()}
        return metrics

    def estimate_patch(fields, patch):
        scale = fields["parents"] * width**4.5
        face = {key: fields[f"face_{patch}_{key}"] for key in FACE_NAMES}
        return face_metrics(face, scale)

    def estimate_threshold(fields, name):
        scale = fields["parents"] * width**4.5
        twice_mass = fields[f"heavy_path_mass_{name}"]
        lower = THRESHOLDS[name] * twice_mass
        integrated = fields["heavy_best_path"]
        return {
            "pair_mass_ab_scaled": twice_mass / (2 * scale),
            "probability_times_twice_mass_scaled": lower / scale,
            "lower_over_integrated": lower / integrated if integrated else None,
        }

    result = {
        "width": width,
        "minimum_heavy_mass": math.isqrt(width) + 1,
        "metrics": summarize_chains(chains, estimate),
        "faces": [{"patch": patch, "normal": "xyz"[patch // 4], "other_axes_child_bits": [patch // 2 % 2, patch % 2],
                   "metrics": summarize_chains(chains, lambda fields: estimate_patch(fields, patch))}
                  for patch in PATCHES],
    }
    if width == side:
        result["best_path_thresholds"] = [
            {"name": name, "probability": probability,
             "metrics": summarize_chains(chains, lambda fields: estimate_threshold(fields, name))}
            for name, probability in THRESHOLDS.items()
        ]
    return result


def summarize(data, sides, replicas):
    panels = []
    for side in sides:
        samples, records, _ = zip(*(PRIOR["load"](data / f"free-{side}-{replica}.csv.gz", side,
                                                    lambda key: key.startswith("face_") or key == "heavy_best_path")
                                    for replica in replicas), strict=True)
        if len(set(samples)) != 1:
            raise ValueError(f"unequal sample prefixes for L={side}")
        panels.append({
            "side": side, "samples": sum(samples),
            "levels": [estimate_level([chain[width] for chain in records], side, width)
                       for width in COLLECTOR["widths"](side)],
            "chains": [COLLECTOR["sample_metadata"](side, replica) | {"kept": kept}
                       for replica, kept in zip(replicas, samples, strict=True)],
        })
    return {
        "format": "retained-fk-heavy-only/1",
        "beta": 0.221654626,
        "geodesics": "Use selected heavy-only bundles before seam draws. Measured at the root of each host.",
        "normalization": "Divide layer totals by number of parents times parent width^4.5.",
        "chain_se": "Delete one complete chain and recompute all ratios.",
        "panels": panels,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=COLLECTOR["SIZES"], default=list(COLLECTOR["SIZES"]))
    parser.add_argument("--replicas", type=int, nargs="+", choices=range(4), default=list(range(4)))
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=HERE / "heavy-only-result.json")
    args = parser.parse_args()
    if len(args.replicas) < 2 or len(set(args.replicas)) != len(args.replicas):
        parser.error("provide at least two distinct replicas")
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct sides")
    result = summarize(args.data, sorted(args.sides), args.replicas)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

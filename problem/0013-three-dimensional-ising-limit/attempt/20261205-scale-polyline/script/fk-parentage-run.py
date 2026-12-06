# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Trace native FK clusters to their octant components and audit a frozen seam gate."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
import json
import math
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "fk-parentage"
UNIT_SOURCE = OUTPUT / "seam-tree-confirm-result.json"
SCORE_SOURCE = OUTPUT / "fk-contact-frozen-result.json"
FORMAT = "fk-parentage/1"
PRODUCT_FORMAT = "fk-parentage-product/1"
BETA = .221654626
THRESHOLD = .12
SIZES = {32: (768, 4096), 64: (768, 2048), 128: (512, 512)}
REPLICAS = tuple(range(4))
FACE_CHILDREN = ((0, 4), (1, 5), (2, 6), (3, 7), (0, 2), (1, 3),
                 (4, 6), (5, 7), (0, 1), (2, 3), (4, 5), (6, 7))


def sample_metadata(side, replica, unit, product=False):
    burn, kept = SIZES[side]
    label = PRODUCT_FORMAT if product else FORMAT
    seed = int.from_bytes(sha256(f"{label}/{side}/{replica}".encode()).digest()[:8], "big")
    return {"format": label, "L": side, "replica": replica, "seed": seed, "burn": burn,
            "kept": kept, "unit": unit, "gate_mass": math.ceil(THRESHOLD * unit)}


def sample_path(side, replica, product=False):
    prefix = "product" if product else "free"
    return RAW / f"{prefix}-{side}-{replica}.csv"


def collect(binary, metadata):
    product = metadata["format"] == PRODUCT_FORMAT
    path = sample_path(metadata["L"], metadata["replica"], product)
    if not path.exists():
        with TemporaryDirectory(prefix=f"{path.stem}-", dir=RAW) as directory:
            temporary = Path(directory) / path.name
            command = [binary, *(str(metadata[key]) for key in
                                 ("L", "seed", "burn", "kept", "gate_mass")), temporary]
            if product:
                command.append("product")
            subprocess.run(command, check=True)
            temporary.replace(path)


def load(side, replica, metadata):
    with sample_path(side, replica).open() as source:
        header = source.readline().strip().split(",")
        data = np.loadtxt(source, delimiter=",", dtype=np.int64, ndmin=2)
    if data.shape != (metadata["kept"], 50) or header[17:] != [f"a{i}" for i in range(1, 34)]:
        raise ValueError(f"invalid parentage record for L={side} replica={replica}")
    recorded = {name: data[:, i] for i, name in enumerate(header[:17])}
    masses = data[:, 17:]
    gate = metadata["gate_mass"]
    child1, child2 = recorded["child1"], recorded["child2"]
    parent = masses[:, 0]
    elementary_checks = (
        np.all(masses >= 0)
        and np.all(masses[:, :-1] >= masses[:, 1:])
        and np.all(masses.sum(axis=1) <= side**3)
        and np.all(np.sum(masses**2, axis=1) <= recorded["variance_sample"])
        and np.all((child1 >= child2) & (child1 + child2 <= parent))
        and np.all((child2 == 0) == (recorded["parts"] == 1))
        and np.all((child2 == 0) == (recorded["octant2"] == -1))
        and np.all((child2 > 0) | (child1 == parent))
        and np.all(recorded["eligible_bonds"] <= 3 * side**2)
        and np.all(recorded["eligible_bonds"] >= recorded["equal_bonds"])
        and np.all(recorded["equal_bonds"] >= recorded["open_bonds"])
        and np.all(recorded["open_bonds"] >= recorded["open_in_winner"])
        and np.all(recorded["eligible_in_winner"] >= recorded["open_in_winner"])
        and np.all(recorded["largest_touch"] >= recorded["largest_open"])
        and np.all((recorded["eligible_bonds"] > 0) == (recorded["strongest_contact"] >= gate))
        and np.all((recorded["equal_bonds"] > 0) == (recorded["strongest_equal_contact"] >= gate))
        and np.all((recorded["open_bonds"] > 0) == (recorded["strongest_open_contact"] >= gate))
    )
    if not elementary_checks:
        raise ValueError(f"inconsistent parentage record for L={side} replica={replica}")
    return recorded, masses


def rank_score(score, a, params):
    active = a[:, :32]
    squared = active**2
    fourth = squared**2
    weights = -np.expm1(-8 * active)
    return score(((weights * squared).sum(axis=1), ((3 * weights**2 - weights) * fourth).sum(axis=1),
                  squared.sum(axis=1), fourth.sum(axis=1), a[:, 32]), params)


def feature_table(data, masses, unit, score, params):
    a = masses / unit
    child1, child2 = data["child1"], data["child2"]
    same_octant = data["octant1"] == data["octant2"]
    substantial_pair = child2 >= THRESHOLD * unit
    contact = data["eligible_bonds"] > 0
    opening = data["open_bonds"] > 0
    direct_chance = -np.expm1(-2 * BETA * data["equal_bonds"])
    finite_energy_bound = -np.expm1(np.log1p(-math.tanh(BETA)) * data["eligible_bonds"])
    return {
        "a1": a[:, 0],
        "a2": a[:, 1],
        "a1_in_target_bracket": (a[:, 0] >= 1) & (a[:, 0] < 1.5),
        "a1_at_least_1": a[:, 0] >= 1,
        "psi": rank_score(score, a, params),
        "variance_sample": data["variance_sample"],
        "winner_part_count": data["parts"],
        "winner_largest_child_U": child1 / unit,
        "winner_second_child_U": child2 / unit,
        "winner_largest_child_fraction": child1 / masses[:, 0],
        "winner_second_child_fraction": child2 / masses[:, 0],
        "winner_has_multiple_parts": child2 > 0,
        "winner_two_substantial": substantial_pair,
        "winner_two_substantial_same_octant": substantial_pair & same_octant,
        "winner_two_substantial_distinct_octants": substantial_pair & ~same_octant,
        "winner_two_adjacent": data["largest_touch"] > 0,
        "winner_two_directly_joined": data["largest_open"] > 0,
        "winner_two_substantial_directly_joined": substantial_pair & (data["largest_open"] > 0),
        "prospective_contact": contact,
        "prospective_contact_equal_spin": data["equal_bonds"] > 0,
        "prospective_bond_count": data["eligible_bonds"],
        "realized_opening": opening,
        "realized_eligible_pair_in_winner": data["eligible_in_winner"] > 0,
        "realized_direct_opening_in_winner": data["open_in_winner"] > 0,
        "maximum_contact_min_mass_U": data["strongest_contact"] / unit,
        "maximum_open_contact_min_mass_U": data["strongest_open_contact"] / unit,
        "opening_probability_given_full_spin": direct_chance,
        "realized_minus_spin_conditional_probability": opening - direct_chance,
        "opening_probability_interior_lower_bound": finite_energy_bound,
    }


def summarize(group, mask):
    selections = [mask(features) for features in group]
    counts = np.array([np.count_nonzero(selection) for selection in selections])
    count = int(counts.sum())
    result = {"n": count, "n_by_replica": counts.tolist()}
    if not count:
        return result
    for key, exemplar in group[0].items():
        sums = np.array([features[key][selection].sum() for features, selection in zip(group, selections)])
        total = sums.sum()
        value = {"mean": float(total / count), "chain_se": None}
        if len(group) > 1 and np.all(count > counts):
            leave_one_out = (total - sums) / (count - counts)
            value["chain_se"] = float(np.std(leave_one_out) * math.sqrt(len(group) - 1))
        if exemplar.dtype == bool:
            value["count"] = int(total)
        result[key] = value
    return result


def panel(side, unit, score, params):
    metadata = [sample_metadata(side, replica, unit) for replica in REPLICAS]
    raw = [load(side, meta["replica"], meta) for meta in metadata]
    groups = [feature_table(data, masses, unit, score, params) for data, masses in raw]
    pooled_unit = math.sqrt(np.concatenate([f["variance_sample"] for f in groups]).mean())
    pooled = summarize(groups, lambda g: np.ones(g["a1"].size, dtype=bool))
    pooled["psi_at_estimated_native_unit"] = float(np.concatenate(
        [rank_score(score, masses / pooled_unit, params) for _, masses in raw]).mean())
    masks = {
        "a1_lt_1": lambda g: g["a1"] < 1,
        "a1_from_1_to_1.5": lambda g: (g["a1"] >= 1) & (g["a1"] < 1.5),
        "a1_ge_1.5": lambda g: g["a1"] >= 1.5,
        "a1_outside_target": lambda g: (g["a1"] < 1) | (g["a1"] >= 1.5),
        "prospective_contact": lambda g: g["prospective_contact"],
        "no_prospective_contact": lambda g: ~g["prospective_contact"],
    }
    summary = {name: summarize(groups, mask) for name, mask in masks.items()}
    replication = {}
    for label, split in (("replicas_0_1", groups[:2]), ("held_out_replicas_2_3", groups[2:])):
        replication[label] = {name: summarize(split, masks[name]) for name in
                              ("a1_lt_1", "a1_from_1_to_1.5", "prospective_contact")}
    return {"L": side, "frozen_unit": unit, "new_native_unit": pooled_unit, "chains": metadata,
            "all_records": pooled, "strata": summary, "replication": replication}


def load_product(metadata):
    side, replica = metadata["L"], metadata["replica"]
    with sample_path(side, replica, product=True).open() as source:
        header = source.readline().strip().split(",")
        data = np.loadtxt(source, delimiter=",", dtype=np.int64, ndmin=2)
    if (header != [f"face{i}" for i in range(len(FACE_CHILDREN))]
            or data.shape != (metadata["kept"], len(FACE_CHILDREN))
            or np.any(data < 0) or np.any(data > (side // 2)**2)):
        raise ValueError(f"invalid independent-child record for L={side} replica={replica}")
    return data


def product_estimate(rows):
    bonds = rows.sum(axis=1)
    active = rows > 0
    faces = active.sum(axis=1)
    mean_bonds, mean_square_bonds = bonds.mean(), (bonds**2).mean()
    mean_faces, mean_square_faces = faces.mean(), (faces**2).mean()
    one_face = active.mean()
    adjacent_pairs = [(i, j) for i, j in combinations(range(len(FACE_CHILDREN)), 2)
                      if set(FACE_CHILDREN[i]).intersection(FACE_CHILDREN[j])]
    left, right = np.array(adjacent_pairs).T
    adjacent_pair = np.mean(active[:, left] & active[:, right])
    symmetry_second = 12 * one_face + 48 * adjacent_pair + 84 * one_face**2
    native_lower = -np.expm1(np.log1p(-math.tanh(BETA)) * bonds)
    return {
        "gate_probability": np.mean(faces > 0),
        "bond_first_moment": mean_bonds,
        "bond_second_moment": mean_square_bonds,
        "bond_pz": mean_bonds**2 / mean_square_bonds if mean_square_bonds else 0.,
        "face_first_moment": mean_faces,
        "face_second_moment": mean_square_faces,
        "face_pz": mean_faces**2 / mean_square_faces if mean_square_faces else 0.,
        "one_face_probability": one_face,
        "adjacent_face_pair_probability": adjacent_pair,
        "face_second_moment_from_symmetry": symmetry_second,
        "face_pz_from_symmetry": mean_faces**2 / symmetry_second if symmetry_second else 0.,
        "four_disjoint_faces_lower_bound": -np.expm1(4 * np.log1p(-one_face)) if one_face < 1 else 1.,
        "native_any_opening_lower_bound": native_lower.mean(),
    }


def product_summary(group):
    rows = np.concatenate(group)
    estimates = product_estimate(rows)
    leave_one_out = [product_estimate(np.concatenate(group[:i] + group[i + 1:]))
                     for i in range(len(group))]
    estimates_and_errors = {
        key: {"mean": float(value),
              "chain_se": float(np.std([entry[key] for entry in leave_one_out]) * math.sqrt(len(group) - 1))}
        for key, value in estimates.items()
    }
    return {"n": len(rows), "gate_count": int(np.count_nonzero(rows.any(axis=1))),
            "gate_count_by_replica": [int(np.count_nonzero(x.any(axis=1))) for x in group],
            "face_gate_counts": np.count_nonzero(rows, axis=0).tolist(),
            "face_bond_counts": rows.sum(axis=0).tolist(),
            "estimate": estimates_and_errors}


def product_panel(side, unit):
    metadata = [sample_metadata(side, replica, unit, product=True) for replica in REPLICAS]
    group = [load_product(meta) for meta in metadata]
    return {"L": side, "frozen_unit": unit, "chains": metadata, "all_records": product_summary(group),
            "replicas_0_1": product_summary(group[:2]), "held_out_replicas_2_3": product_summary(group[2:])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=SIZES, default=list(SIZES))
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--summarize-only", action="store_true")
    parser.add_argument("--product", action="store_true", help="evolve eight independent free child cubes")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    unit_records = json.loads(UNIT_SOURCE.read_text())["records"]
    units = {r["L"]: math.sqrt(r["native"]["variance_total_spins"]) for r in unit_records}
    if not args.summarize_only:
        RAW.mkdir(parents=True, exist_ok=True)
        jobs = [sample_metadata(side, replica, units[side], args.product)
                for side in args.sides for replica in REPLICAS]
        with TemporaryDirectory(prefix="sampler-", dir=RAW) as directory:
            binary = Path(directory) / "sampler"
            subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                            HERE / "fk-parentage.cpp", "-o", binary], check=True)
            with ThreadPoolExecutor(args.workers) as pool:
                list(pool.map(lambda meta: collect(binary, meta), jobs))
    if args.product:
        result = {
            "format": PRODUCT_FORMAT,
            "beta": BETA,
            "boundary": "eight independent free child cubes; seam bonds absent in every update",
            "unit_source": UNIT_SOURCE.name,
            "face_children": FACE_CHILDREN,
            "gate": "At least one nearest-neighbor seam edge has endpoints in distinct child "
                    "components each of mass at least 0.12 times the independent native parent SD.",
            "error": "Delete a whole independent chain with external units held fixed. Moment "
                     "ratios and native-opening bounds are population inequalities with estimates here.",
            "records": [product_panel(side, units[side]) for side in args.sides],
        }
        path = args.output or OUTPUT / "fk-parentage-product-result.json"
        path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
        return

    params = json.loads(SCORE_SOURCE.read_text())["parameters"]
    score = runpy.run_path(str(HERE / "fk-contact-frozen.py"))["score"]
    records = [panel(side, units[side], score, params) for side in args.sides]
    result = {
        "format": FORMAT,
        "beta": BETA,
        "boundary": "free",
        "unit_source": UNIT_SOURCE.name,
        "score_source": SCORE_SOURCE.name,
        "gate": "Before drawing the root seam bonds, a nearest-neighbor seam edge has endpoints "
                "in child components each of mass at least 0.12 times the independent native SD.",
        "opening": "At least one eligible seam edge opens. The same-spin prediction is exact "
                   "conditional on the full spin configuration and internal bonds. The finite-energy "
                   "bound only needs internal bonds. Both calibrate openings in prospective strata.",
        "error": "Delete a whole independent chain, with the external units and score held fixed. "
                 "The split into the first and last two chains is descriptive replication.",
        "records": records,
    }
    path = args.output or OUTPUT / "fk-parentage-result.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

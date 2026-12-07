"""Aggregate witness moments inside fixed faces and bins before squaring."""

import argparse
from collections import defaultdict
import csv
from dataclasses import dataclass
import gzip
import json
import math
from pathlib import Path
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
PRIOR = runpy.run_path(str(HERE / "face-recombination-summary.py"))
DATA = PRIOR["DATA"] / "moment"
KINDS = {"triple": "ab_three", "star": "ab_star"}


@dataclass
class Moments:
    mass: int = 0
    first: float = 0
    second: float = 0
    frame_lower: float = 0

    def add(self, other):
        self.mass += other.mass
        self.first += other.first
        self.second += other.second
        self.frame_lower += other.frame_lower

    def lower(self):
        return self.first**2 / self.second if self.second else 0


def load(data, prior_data, side):
    old_faces, baseline, kept = PRIOR["load"](prior_data, side)
    cells = defaultdict(Moments)
    by_frame = defaultdict(Moments)
    present = set()
    fields = ("sample", "left_chain", "right_chain", "face", "small_mass_bin", "large_mass_bin")
    with gzip.open(data / f"moment-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            key = tuple(int(row[name]) for name in fields)
            sample, left, right, face, small, large = key
            if key in present or not 0 <= sample < kept or not 0 <= small <= large:
                raise ValueError(f"invalid bin row at L={side}: {key}")
            present.add(key)
            for kind, mass_field in KINDS.items():
                mass = int(row[mass_field])
                first, second = (float(row[f"{kind}_w{j}"]) for j in (1, 2))
                observation = Moments(mass, first, second)
                observation.frame_lower = observation.lower()
                if not mass <= first <= second or observation.frame_lower > (1 + 1e-12) * mass:
                    raise ValueError(f"invalid witness moments at L={side}: {key}, {kind}")
                cells[left, right, face, small, large, kind].add(observation)
                by_frame[sample, left, right, face, kind].add(observation)

    dot = defaultdict(lambda: [0, 0.0])
    dots_seen = set()
    with gzip.open(data / f"dot-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            sample, left, right, face = (int(row[name]) for name in fields[:4])
            key = (sample, left, right, face)
            mass = int(row["ab_star"])
            score = float(row["normalized_dot"])
            if key in dots_seen or not 0 <= score <= mass * (1 + 1e-12):
                raise ValueError(f"invalid local dot at L={side}: {key}")
            dots_seen.add(key)
            if mass != by_frame[*key, "star"].mass:
                raise ValueError(f"local dot used unequal support at L={side}: {key}")
            dot[left, right, face][0] += mass
            dot[left, right, face][1] += score
    replicas, faces = range(PRIOR["REPLICAS"]), range(PRIOR["FACES"])
    expected = {(sample, a, b, face) for sample in range(kept) for a in replicas for b in replicas for face in faces}
    if dots_seen != expected:
        raise ValueError(f"incomplete local dot at L={side}")

    old_comparison = defaultdict(Moments)
    for (_, left, right, face, kind), observed in by_frame.items():
        old_comparison[left, right, face, kind].add(observed)
    for (left, right, face), prior in old_faces.items():
        arm = "retained" if left == right else "all"
        triple = old_comparison[left, right, face, "triple"]
        star = old_comparison[left, right, face, "star"]
        if (triple.mass != prior[f"{arm}_ab_three"] or star.mass != prior[f"{arm}_ab_star"]
            or not math.isclose(triple.first, prior[f"{arm}_triple_w1"], rel_tol=1e-12)
            or not math.isclose(triple.second, prior[f"{arm}_triple_w2"], rel_tol=1e-12)
            or not math.isclose(triple.frame_lower, prior[f"{arm}_collision_binned"], rel_tol=1e-12)):
            raise ValueError(f"binned moments disagree with prior face records: L={side}, {left=}, {right=}, {face=}")
    return cells, by_frame, dot, baseline, kept


def ratio(a, b):
    return a / b if b else None


def measure(records, side, pairs, faces):
    cells, by_frame, dot, _, kept = records
    count = kept * len(pairs)
    pairs, faces = set(pairs), set(faces)
    scale = count * side**4.5
    result = {}
    for kind in KINDS:
        bins = defaultdict(Moments)
        face_groups = defaultdict(Moments)
        for (left, right, face, small, large, name), cell in cells.items():
            if name == kind and face in faces and (left, right) in pairs:
                bins[face, small, large].add(cell)
                face_groups[face].add(cell)
        total = Moments()
        for cell in bins.values():
            total.add(cell)
        binned = sum(cell.lower() for cell in bins.values())
        face_lower = sum(cell.lower() for cell in face_groups.values())
        second_by_frame = defaultdict(float)
        for (sample, left, right, face, name), frame in by_frame.items():
            if name == kind and face in faces and (left, right) in pairs:
                second_by_frame[sample, left, right] += frame.second
        result[kind] = {
            "exact_mass_scaled": total.mass / scale,
            "framewise_binned_scaled": total.frame_lower / scale,
            "aggregate_first_face_scaled": face_lower / scale,
            "aggregate_first_binned_scaled": binned / scale,
            "framewise_binned_share_of_exact": ratio(total.frame_lower, total.mass),
            "aggregate_first_face_share_of_exact": ratio(face_lower, total.mass),
            "aggregate_first_binned_share_of_exact": ratio(binned, total.mass),
            "aggregate_first_binned_share_of_framewise": ratio(binned, total.frame_lower),
            "average_first_moment": total.first / count,
            "average_second_moment": total.second / count,
            "largest_frame_share_of_second_moment": ratio(max(second_by_frame.values(), default=0), total.second),
            "largest_face_bin_share_of_second_moment": ratio(max((cell.second for cell in bins.values()), default=0),
                                                            total.second),
        }
    local_mass, local_dot = (sum(dot[a, b, face][key] for a, b in pairs for face in faces) for key in range(2))
    result["one_side_dot"] = {
        "scaled": local_dot / scale,
        "share_of_exact_star": ratio(local_dot, local_mass),
    }
    return result


def estimate(records, side, chains, faces):
    pairs = {"actual": [(a, a) for a in chains], "mixed": [(a, b) for a in chains for b in chains if a != b]}
    result = {name: measure(records, side, group, faces) for name, group in pairs.items()}
    _, _, _, baseline, kept = records
    scaled_hhalf = sum(baseline[a]["hhalf_replay"] for a in chains) / (kept * len(chains) * side**4.5)
    for group in result.values():
        for kind in KINDS:
            group[kind]["aggregate_first_binned_share_of_actual_hhalf"] = ratio(
                group[kind]["aggregate_first_binned_scaled"], scaled_hhalf)
    result["mixed_over_actual"] = {
        kind: {"aggregate_first_binned_scaled_ratio": ratio(result["mixed"][kind]["aggregate_first_binned_scaled"],
                                                          result["actual"][kind]["aggregate_first_binned_scaled"])}
        for kind in KINDS
    } | {"one_side_dot": {"scaled_ratio": ratio(result["mixed"]["one_side_dot"]["scaled"],
                                               result["actual"]["one_side_dot"]["scaled"])}}
    return result


def jackknife(records, side, faces):
    chains = tuple(range(PRIOR["REPLICAS"]))
    central = estimate(records, side, chains, faces)
    dropped = [estimate(records, side, tuple(chain for chain in chains if chain != omit), faces) for omit in chains]
    result = {}
    for arm, by_kind in central.items():
        result[arm] = {}
        for kind, fields in by_kind.items():
            result[arm][kind] = {}
            for key, value in fields.items():
                variants = [entry[arm][kind][key] for entry in dropped]
                error = None
                if value is not None and all(variant is not None for variant in variants):
                    center = mean(variants)
                    error = math.sqrt((len(chains) - 1) / len(chains) * sum((v - center)**2 for v in variants))
                result[arm][kind][key] = {"mean": value, "chain_se": error}
    return result, dropped


def summarize(data, previous, sides):
    panels = []
    for side in sorted(sides):
        records = load(data, previous, side)
        faces = tuple(range(PRIOR["FACES"]))
        chains = tuple(range(PRIOR["REPLICAS"]))
        root, dropped = jackknife(records, side, faces)
        panels.append({
            "side": side, "samples_per_chain": records[-1],
            "root": root,
            "omit_original_chain": dropped,
            "actual_by_original_chain": [measure(records, side, [(a, a)], faces) for a in chains],
            "faces": [{"face": face, "metrics": jackknife(records, side, [face])[0]} for face in faces],
        })
    return {
        "format": "retained-fk-face-moment/1",
        "moment": {"triple": "C(n,3)", "star": "number of shared oriented local L-triplets"},
        "pooling": "Calculate mean W1 and mean W2 over the selected ensemble per physical face and dyadic mass pair, then square and divide, then sum.",
        "mixed": "All ordered distinct original chains at each sample; delete each original chain on both sides.",
        "panels": panels,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=PRIOR["SIZES"], default=list(PRIOR["SIZES"]))
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--previous", type=Path, default=PRIOR["DATA"])
    parser.add_argument("--output", type=Path, default=HERE / "face-recombination-moment-result.json")
    args = parser.parse_args()
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct sides")
    result = summarize(args.data, args.previous, args.sides)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

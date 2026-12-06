# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "overlap-domain"
FORMAT = "native-overlap-domain/1"
BETA = 0.221654626
SIDES = (8, 16, 32)
BOUNDARIES = ("free", "torus")
PAIR_NAMES = ("12|34", "13|24", "14|23")
PAIR_LABELS = ("12", "13", "14", "23", "24", "34")
MULTIPLES = np.array([2, 4, 8, 16, 32])
CAP_NAMES = ("any_connection", "2", "4", "8", "16", "32", "unclipped")
ANALYSIS_PATH = HERE.parent / "output" / "overlap-domain-result.json"


@dataclass(frozen=True)
class Run:
    training: int
    heldout: int
    burn: int
    kept: int


SETTINGS = {
    ("free", 8): Run(4, 12, 1024, 8192),
    ("free", 16): Run(4, 12, 1024, 8192),
    ("free", 32): Run(4, 12, 1024, 4096),
    ("torus", 8): Run(4, 8, 1024, 4096),
    ("torus", 16): Run(4, 8, 1024, 4096),
    ("torus", 32): Run(4, 8, 1024, 2048),
}


def save(path, result):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def build():
    source = HERE / "overlap-domain-sampler.cpp"
    digest = sha256(source.read_bytes()).hexdigest()
    binary = RAW / f"overlap-domain-sampler-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    return binary, digest


def replica(binary, digest, side, boundary, i):
    settings = SETTINGS[boundary, side]
    folder = RAW / boundary / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / f"replica-{i:02d}.npz"
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{i}:{role}".encode()).digest()[:8], "big")
        for role in ("native-a", "native-b", "conditional-FK")
    ]
    meta = {
        "format": FORMAT, "boundary": boundary, "L": side, "i": i, "beta": BETA,
        "split": "training" if i < settings.training else "heldout",
        "sampler_sha256": digest, "seeds": seeds, "settings": asdict(settings),
    }
    if destination.exists():
        with np.load(destination, allow_pickle=False) as saved:
            if json.loads(saved["metadata"].item()) != meta:
                raise ValueError(f"cached settings differ in {destination}")
            data = saved["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as directory:
            raw = Path(directory) / "sample.bin"
            subprocess.run([str(arg) for arg in (
                binary, side, boundary, *seeds, settings.burn, settings.kept, raw,
            )], check=True)
            data = np.fromfile(raw, dtype="<f8").reshape(settings.kept, 21)
            if not np.all(np.isfinite(data)) or np.any(data[:, 8:] < 0) or np.any(data[:, 8:] > 1 + 1e-12):
                raise ValueError(f"unphysical output for {destination}")
            archive = Path(directory) / destination.name
            np.savez_compressed(archive, sample=data, metadata=json.dumps(meta))
            archive.replace(destination)
    return data


def samples_for(workers, binary, digest, side, boundary):
    draws = SETTINGS[boundary, side]
    count = draws.training + draws.heldout
    jobs = {workers.submit(replica, binary, digest, side, boundary, i): i for i in range(count)}
    rows = [None] * count
    for job in as_completed(jobs):
        rows[jobs[job]] = job.result()
    print(f"{boundary} L{side}: {count} replicas ready", flush=True)
    return rows


def paired(sample):
    d = sample[:, 8:14]
    a = sample[:, 14:20]
    # Domain exchange flips both entries at once. Never factor oriented products.
    return np.stack((d[:, :3], a[:, :3]), axis=1), np.stack((a[:, 5:2:-1], d[:, 5:2:-1]), axis=1)


def minimum_positive_mass(side):
    radius = (side - 1) // 6
    distance = np.arange(-radius, radius + 1)
    axis = np.exp(1 - 1 / (1 - (6 * distance / side)**2))
    return float((axis.min() / axis.sum())**6 * (1 - 1e-12))


def caps_from(training, side):
    caps = []
    first = minimum_positive_mass(side)
    for i in range(2):
        mean = np.mean([paired(sample)[i].mean(axis=(0, 1)) for sample in training], axis=0)
        raw = np.column_stack((np.full(3, first), mean[:, None] * MULTIPLES, np.full(3, np.inf)))
        if np.any(raw[:, 1:] <= raw[:, :-1]):
            raise ArithmeticError("clip thresholds are out of order")
        caps.append(raw)
    return caps


def statistics(sample, caps):
    u, w = paired(sample)
    selected_u = np.minimum(u[..., None], caps[0])
    selected_w = np.minimum(w[..., None], caps[1])
    each_total = np.einsum("napi,napj->pij", selected_u, selected_w) / (2 * len(sample))
    u_positive = u > 0
    w_positive = w > 0
    if np.any(selected_u[..., 0] != u_positive * caps[0][:, 0]) or np.any(
        selected_w[..., 0] != w_positive * caps[1][:, 0]
    ):
        raise ArithmeticError("clip at the minimum positive contribution must be an indicator")
    return {
        "native": sample[:, :8].mean(axis=0),
        "overlap": sample[:, 20].mean(),
        "u": selected_u.mean(axis=(0, 1)),
        "w": selected_w.mean(axis=(0, 1)),
        "uw": each_total,
        "u_positive": u_positive.mean(axis=(0, 1)),
        "w_positive": w_positive.mean(axis=(0, 1)),
        "both_positive": (u_positive & w_positive).mean(axis=(0, 1)),
        "u_when_w_zero": (u * (~w_positive)).mean(axis=(0, 1)),
        "w_when_u_zero": (w * (~u_positive)).mean(axis=(0, 1)),
        "mean_a": sample[:, 14:20].mean(axis=0),
        "mean_d": sample[:, 8:14].mean(axis=0),
    }


def mean_dict(replicas):
    return {key: np.mean([row[key] for row in replicas], axis=0) for key in replicas[0]}


def estimate(rows, periodic):
    r = mean_dict(rows)
    c = r["native"][:6]
    f, v = r["native"][6:]
    c_wick = np.full(6, c.mean()) if periodic else c
    native_k = (np.dot(c_wick[:3], c_wick[5:2:-1]) - f) / v**2
    scale = 8 / v**2
    independent = r["u"][:, :, None] * r["w"][:, None, :]
    joint = r["uw"]
    clipped = scale * (independent - joint)
    padded = np.pad(clipped, ((0, 0), (1, 0), (1, 0)))
    shells = np.diff(np.diff(padded, axis=1), axis=2)
    pu = r["u_positive"]
    pw = r["w_positive"]
    both = r["both_positive"]
    mean_u = r["u"][:, -1]
    mean_w = r["w"][:, -1]
    u_partner_zero_excess = r["u_when_w_zero"] - mean_u * (1 - pw)
    w_partner_zero_excess = r["w_when_u_zero"] - mean_w * (1 - pu)
    u_min_cap = r["u"][:, 0] / pu
    w_min_cap = r["w"][:, 0] / pw
    np.testing.assert_allclose(clipped[:, -1, 0], scale * w_min_cap * u_partner_zero_excess,
                               atol=0, rtol=1e-8)
    np.testing.assert_allclose(clipped[:, 0, -1], scale * u_min_cap * w_partner_zero_excess,
                               atol=0, rtol=1e-8)
    np.testing.assert_allclose(clipped[:, 0, 0], scale * u_min_cap * w_min_cap * (pu * pw - both),
                               atol=0, rtol=1e-8)
    clip_square = np.diagonal(clipped, axis1=1, axis2=2)
    clip_square_increment = np.diff(np.pad(clip_square, ((0, 0), (1, 0))), axis=1)
    return {
        "native_V": v,
        "native_C_over_V": c / v,
        "native_mean_C_over_V": c.mean() / v,
        "native_F_over_V_squared": f / v**2,
        "native_audit_K_over_V_squared": native_k,
        "occupation_fraction_A": r["overlap"],
        "mean_U_over_V": mean_u / v,
        "mean_W_over_V": mean_w / v,
        "A_FK_pair_half_check_over_V": (2 * r["mean_a"] - c) / v,
        "D_FK_pair_half_check_over_V": (2 * r["mean_d"] - c) / v,
        "paired_U_half_check_over_V": (2 * mean_u - c[:3]) / v,
        "paired_W_half_check_over_V": (2 * mean_w - c[5:2:-1]) / v,
        "pooled_half_check_over_V": (2 * np.concatenate((mean_u, mean_w)).mean() - c.mean()) / v,
        "P_U_positive": pu,
        "P_W_positive": pw,
        "P_both_positive": both,
        "P_both_independent": pu * pw,
        "P_both_ratio_to_independent": both / (pu * pw),
        "P_both_ratio_to_independent_averaged_pairings": both.sum() / np.dot(pu, pw),
        "P_U_positive_W_zero": pu - both,
        "P_W_positive_U_zero": pw - both,
        "P_both_zero": 1 - pu - pw + both,
        "P_at_least_one_zero": 1 - both,
        "E_U_partner_zero_excess_over_V": u_partner_zero_excess / v,
        "E_W_partner_zero_excess_over_V": w_partner_zero_excess / v,
        "E_UW_over_independent": joint[:, -1, -1] / independent[:, -1, -1],
        "E_UW_over_independent_averaged_pairings": joint[:, -1, -1].sum() / independent[:, -1, -1].sum(),
        "E_UW_over_V_squared": joint[:, -1, -1] / v**2,
        "independent_E_UW_over_V_squared": independent[:, -1, -1] / v**2,
        "clip_pair_K_over_V_squared": clipped,
        "clip_average_K_over_V_squared": clipped.mean(axis=0),
        "clip_shell_pair_K_over_V_squared": shells,
        "clip_shell_average_K_over_V_squared": shells.mean(axis=0),
        "clip_square_increment_K_over_V_squared": clip_square_increment,
        "clip_square_increment_average_K_over_V_squared": clip_square_increment.mean(axis=0),
        "unclipped_minus_native_audit": clipped[:, -1, -1] - native_k,
        "average_unclipped_minus_native_audit": clipped[:, -1, -1].mean() - native_k,
    }


def jackknife(stats, boundary):
    periodic = boundary == "torus"
    full = estimate(stats, periodic)
    deleted = [estimate(stats[:i] + stats[i + 1:], periodic) for i in range(len(stats))]
    errors = {}
    for key in full:
        parts = np.stack([item[key] for item in deleted])
        errors[key] = np.sqrt((len(stats) - 1) * np.mean((parts - parts.mean(axis=0))**2, axis=0))
    return full, errors


def measured(value, error):
    return {"value": np.asarray(value).tolist(), "se": np.asarray(error).tolist()}


def summarize(rows, side, boundary):
    settings = SETTINGS[boundary, side]
    caps = caps_from(rows[:settings.training], side)
    validation = [statistics(sample, caps) for sample in rows[settings.training:]]
    value, se = jackknife(validation, boundary)
    report = {
        "L": side,
        "boundary": boundary,
        "draws": asdict(settings),
        "pairing_order": PAIR_NAMES,
        "clip_order": CAP_NAMES,
        "caps": {axis: array[:, :-1].tolist() for axis, array in zip(("U", "W"), caps)},
        "estimates": {key: measured(value[key], se[key]) for key in value},
    }
    directory = RAW / boundary / f"L{side}"
    save(directory / "summary.json", report)
    average = value["clip_average_K_over_V_squared"]
    average_se = se["clip_average_K_over_V_squared"]
    print(f"{boundary} L{side}: audit {value['native_audit_K_over_V_squared']:.7g}; "
          f"full {average[-1,-1]:.7g} ± {average_se[-1,-1]:.3g}; "
          f"clip x8 {average[3,3]:.7g} ± {average_se[3,3]:.3g}", flush=True)


def summary():
    cases = []
    for side in SIDES:
        for boundary in BOUNDARIES:
            path = RAW / boundary / f"L{side}" / "summary.json"
            if not path.exists():
                continue
            report = json.loads(path.read_text())
            estimate = report["estimates"]
            averaged = estimate.pop("clip_average_K_over_V_squared")
            paired = estimate.pop("clip_pair_K_over_V_squared")
            estimate.pop("clip_shell_average_K_over_V_squared")
            estimate.pop("clip_shell_pair_K_over_V_squared")
            increment = estimate.pop("clip_square_increment_average_K_over_V_squared")
            increment_pairs = estimate.pop("clip_square_increment_K_over_V_squared")
            report["clipped"] = {}
            for i, label in enumerate(CAP_NAMES):
                panel = {}
                for name, index in (("both", (i, i)), ("U_only", (i, -1)), ("W_only", (-1, i))):
                    j, k = index
                    panel[name] = {
                        "all_pairings": {tag: averaged[tag][j][k] for tag in ("value", "se")},
                        "14|23": {tag: paired[tag][2][j][k] for tag in ("value", "se")},
                    }
                panel["both_increment"] = {
                    "all_pairings": {tag: increment[tag][i] for tag in ("value", "se")},
                    "14|23": {tag: increment_pairs[tag][2][i] for tag in ("value", "se")},
                }
                report["clipped"][label] = panel
            cases.append(report)
    fixture = RAW / "exact-small-graph.json"
    save(ANALYSIS_PATH, {
        "format": FORMAT,
        "beta": BETA,
        "conditional_FK_probability": float(-np.expm1(-4 * BETA)),
        "identity": "K=8(EU EW-E[UW]); U=D-window pair, W=complementary A-window pair",
        "clip_scale": "separate training means for U and W, frozen before heldout estimation",
        "any_connection": "cap is a deterministic lower bound on the smallest positive pair mass",
        "uncertainty": "delete one heldout replica with training caps held fixed",
        "full_tables": "raw/overlap-domain/{free,torus}/L{8,16,32}/summary.json",
        "exact_small_graph_checks": json.loads(fixture.read_text()) if fixture.exists() else None,
        "cases": cases,
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=SIDES, nargs="+", default=SIDES)
    parser.add_argument("--boundary", choices=BOUNDARIES, nargs="+", default=BOUNDARIES)
    parser.add_argument("--analyze-only", action="store_true")
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    if args.analyze_only:
        for side in sorted(set(args.side)):
            for boundary in args.boundary:
                settings = SETTINGS[boundary, side]
                folder = RAW / boundary / f"L{side}"
                paths = [folder / f"replica-{i:02d}.npz" for i in range(settings.training + settings.heldout)]
                if not all(path.exists() for path in paths):
                    continue
                rows = []
                for path in paths:
                    with np.load(path, allow_pickle=False) as saved:
                        rows.append(saved["sample"])
                summarize(rows, side, boundary)
    else:
        binary, digest = build()
        with ThreadPoolExecutor(max_workers=2) as workers:
            for side in sorted(set(args.side)):
                for boundary in args.boundary:
                    rows = samples_for(workers, binary, digest, side, boundary)
                    summarize(rows, side, boundary)
    summary()


if __name__ == "__main__":
    main()

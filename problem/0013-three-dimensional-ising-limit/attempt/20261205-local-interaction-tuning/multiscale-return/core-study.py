# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Train a weakening allocation and test the four-source certificate independently."""

import argparse
from collections import deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import csv
from dataclasses import dataclass
from itertools import permutations, product, zip_longest
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np
from scipy.stats import t


BETA = 0.221654626
DOSE = 0.12
SHELL_NAMES = ("0", "1", "2_3", "4_7")
TETRA = np.array((0, 3, 5, 6))
PAIRINGS = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
ALLOCATIONS = {
    8: {
        "equal": (.5, .5),
        "focus0": (.65, .35),
        "focus1": (.35, .65),
        "strong0": (.80, .20),
        "strong1": (.20, .80),
    },
    16: {
        "equal": (1 / 3, 1 / 3, 1 / 3),
        "focus0": (.65, .175, .175),
        "focus1": (.175, .65, .175),
        "focus2": (.175, .175, .65),
        "pair01": (.45, .45, .10),
        "pair02": (.45, .10, .45),
        "pair12": (.10, .45, .45),
        "graded0": (.55, .30, .15),
        "graded2": (.15, .30, .55),
    },
}


def settings(r, name, allocation, dose):
    n = r // 2
    counts = [3 * n**3 // 2**(j + 1) for j in range(n.bit_length() - 1)]
    p = np.array(allocation)
    if name == "original":
        strength = np.full(len(counts), BETA)
    else:
        strength = BETA * (1 - dose * p * sum(counts) / np.array(counts))
        assert np.isclose(p.sum(), 1)
        assert np.isclose(np.array(counts) @ (BETA - strength), dose * BETA * sum(counts))
        assert np.all(strength > 0)
    return {
        "name": name,
        "p": p.tolist(),
        "interior_bonds_by_level": counts,
        "J": strength.tolist(),
        "fk_open_given_aligned": (-np.expm1(-2 * strength)).tolist(),
        "total_dose_fraction": 0.0 if name == "original" else dose,
    }


def models(r, dose):
    k = (r // 2).bit_length() - 1
    weights = 2.0 ** -np.arange(1, k + 1)
    allocations = {
        "original": [0] * k,
        "common": weights / weights.sum(),
        **ALLOCATIONS[r],
    }
    return {name: settings(r, name, allocation, dose) for name, allocation in allocations.items()}


class Geometry:
    def __init__(self, r):
        n = r // 2
        self.sites = n**3
        self.upper = np.triu_indices(self.sites)
        self.stride = len(self.upper[0]) + 4 * self.sites + 3
        coords = np.array(list(product(range(n), repeat=3)))
        corners = np.array(np.unravel_index(TETRA, (2, 2, 2))).T
        g_orbit = np.full((self.sites, self.sites), self.sites**2)
        f_orbit = np.full((4, self.sites), 4 * self.sites)
        for axes, flips in product(permutations(range(3)), product((0, 1), repeat=3)):
            if sum(flips) % 2:
                continue
            site = np.ravel_multi_index(np.where(flips, n - 1 - coords[:, axes],
                                                coords[:, axes]).T, (n, n, n))
            window_ids = np.ravel_multi_index(np.where(flips, 1 - corners[:, axes],
                                                      corners[:, axes]).T, (2, 2, 2))
            window = np.searchsorted(TETRA, window_ids)
            g_orbit = np.minimum(g_orbit, site[:, None] * self.sites + site)
            f_orbit = np.minimum(f_orbit, window[:, None] * self.sites + site)
        self.g_orbit, self.g_count = self.orbit_map(g_orbit)
        self.f_orbit, self.f_count = self.orbit_map(f_orbit)
        representatives = np.full(len(self.f_count), len(self.f_orbit))
        np.minimum.at(representatives, self.f_orbit, np.arange(len(self.f_orbit)))
        self.f_representatives = np.array(np.unravel_index(representatives, (4, n, n, n))).T
        distance = np.max(np.abs(coords[:, None] - coords[None, :]), axis=-1)
        self.shell = np.searchsorted((1, 2, 4, 8), distance, side="right").ravel()
        self.source_shell = np.max(np.abs(2 * coords - n + 1), axis=1) // 2
        self.source_shell_values = tuple(range(1, n, 2))
        self.layers = []
        for j in range(n.bit_length() - 1):
            left, right = [], []
            for dim, step in enumerate((n**2, n, 1)):
                plane = np.flatnonzero((coords[:, dim] + 1) % 2**(j + 1) == 2**j)
                left.extend(plane)
                right.extend(plane + step)
            self.layers.append((left, right))

    @staticmethod
    def orbit_map(indices):
        _, inverse = np.unique(indices.ravel(), return_inverse=True)
        return inverse, np.bincount(inverse)

    def load(self, path):
        raw = np.fromfile(path, dtype="<f8").reshape(2, self.stride)
        if not np.isfinite(raw).all():
            raise ValueError(f"Nonfinite raw mean in {path}")
        halves = []
        for row in raw:
            m = self.sites
            f = row[-4 * m - 3:-3]
            g = np.empty((m, m))
            g[self.upper] = row[:len(self.upper[0])]
            g[self.upper[::-1]] = g[self.upper]
            if not np.allclose(g.diagonal(), 1):
                raise ValueError(f"Core two-point diagonal differs from one in {path}")
            g_means = np.bincount(self.g_orbit, weights=g.ravel()) / self.g_count
            f_means = np.bincount(self.f_orbit, weights=f) / self.f_count
            halves.append(np.r_[g_means, f_means, row[-3:]])
        return np.asarray(halves)

    def metrics(self, mean, original_v, secondary):
        m = self.sites
        g_size = len(self.g_count)
        g = mean[:g_size][self.g_orbit].reshape(m, m)
        f = mean[g_size:-3][self.f_orbit].reshape(4, m)
        term = np.prod(f, axis=0)
        numerator = term.sum()
        g_squared = g**2

        def pair(i, j):
            return np.outer(f[i], f[j]) + np.outer(f[j], f[i])

        shell_terms = []
        for i, j, k, ell in PAIRINGS:
            kernel = g_squared * pair(i, j) * pair(k, ell)
            shell_terms.append(np.bincount(self.shell, weights=kernel.ravel(), minlength=4))
        shell_terms = np.asarray(shell_terms)
        if not np.allclose(shell_terms, shell_terms[0], rtol=1e-10, atol=1e-14):
            raise ValueError("The core or window geometry is inconsistent with tetrahedral symmetry")
        shells = shell_terms.mean(axis=0)
        d = shell_terms.sum(axis=1)
        if not np.isclose(shells[0], 4 * numerator, rtol=1e-10, atol=1e-15):
            raise ValueError("Distance-zero D does not agree with 4T")
        q = numerator**2 / ((np.sqrt(d[0]) + np.sqrt(d[1]))**2 * original_v**2)
        values = {"Q": q, "T": numerator, "D": d.mean()}
        for name, value in zip(SHELL_NAMES, shells):
            values[f"D_shell_{name}"] = value
            values[f"D_fraction_{name}"] = value / d.mean()
        for j, indices in enumerate(self.layers):
            values[f"G_nearest_level_{j}"] = g[indices].mean()
        for i, radius in enumerate(self.source_shell_values):
            inside = self.source_shell == i
            values[f"F_mean_site_shell_{radius}"] = f[:, inside].mean()
            values[f"T_site_shell_{radius}"] = term[inside].sum()
        if secondary:
            v, c, w = mean[-3:]
            values.update(V=v, C=c, W=w, d_direct=(3 * c**2 - w) / original_v**2)
        return values


@dataclass(frozen=True)
class Job:
    r: int
    stage: str
    model: str
    strengths: tuple
    burn: int
    sweeps: int
    chain: int
    seed: int

    @property
    def filename(self):
        return f"R{self.r}-{self.stage}-{self.model}-c{self.chain}.bin"


def make_jobs(r, stage, candidates, options):
    if stage == "pilot":
        burn, sweeps, count = (300 if r == 8 else 384), options.pilot_sweeps, 2
    else:
        burn = 600 if r == 8 else 512
        sweeps = options.validation_sweeps8 if r == 8 else options.validation_sweeps16
        count = options.validation_chains
    base = 700000000 + 10000 * r + (1000000 if stage == "validation" else 0)
    if options.running_reference is not None:
        base += 10000000
    return [
        Job(r, stage, name, tuple(model["J"]), burn, sweeps, chain, base + 100 * i + chain)
        for i, (name, model) in enumerate(candidates.items())
        for chain in range(min(count, 4) if name == "inherited" else count)
    ]


def write_json(path, value):
    temporary = path.with_suffix(".part")
    temporary.write_text(json.dumps(value, allow_nan=False, indent=2) + "\n")
    temporary.replace(path)


def run_job(binary, folder, job, stride):
    path = folder / job.filename
    manifest = path.with_suffix(".json")
    strength = ",".join(str(value) for value in job.strengths)
    parameters = [str(6 * job.r), str(job.r), str(BETA), strength, str(job.burn),
                  str(job.sweeps), str(job.seed)]
    metadata = {
        "file": path.name,
        "r": job.r,
        "L": 6 * job.r,
        "stage": job.stage,
        "model": job.model,
        "chain": job.chain,
        "seed": job.seed,
        "burn": job.burn,
        "retained_sweeps": job.sweeps,
        "sampler_arguments": parameters,
    }
    expected_bytes = 2 * stride * 8
    if path.exists():
        recorded = json.loads(manifest.read_text())
        if any(recorded[key] != value for key, value in metadata.items()) or path.stat().st_size != expected_bytes:
            raise ValueError(f"Mismatched sampler metadata or file size in {path}")
        return recorded
    start = perf_counter()
    partial = path.with_suffix(".part")
    with partial.open("wb") as file:
        subprocess.run([str(binary), *parameters], stdout=file, check=True)
    if partial.stat().st_size != expected_bytes:
        raise ValueError(f"Malformed sampler data in {partial}")
    partial.replace(path)
    metadata["seconds"] = perf_counter() - start
    write_json(manifest, metadata)
    print(f"R{job.r} {job.stage} {job.model} c{job.chain} elapsed={metadata['seconds']:.1f}s", flush=True)
    return metadata


def summarize(geometry, data, secondary):
    original_v = data["original"][-3]
    per_model = {name: geometry.metrics(mean, original_v, secondary) for name, mean in data.items()}
    flat = {(name, key): value for name, metrics in per_model.items() for key, value in metrics.items()}
    if secondary:
        comparisons = [("selected", "common"), ("selected", "original"), ("common", "original")]
        if "inherited" in per_model:
            comparisons.extend([("inherited", "common"), ("inherited", "selected")])
        for first, second in comparisons:
            left, right = per_model[first], per_model[second]
            label = f"{first}_vs_{second}"
            for key in ("Q", "T", "D", "V"):
                flat[label, f"{key}_ratio"] = left[key] / right[key]
            for key in ("Q", "d_direct", "C"):
                flat[label, f"{key}_difference"] = left[key] - right[key]
    return flat


def analyze(geometry, folder, records, secondary):
    by_model = {}
    for record in sorted(records, key=lambda item: (item["model"], item["chain"])):
        path = Path(record.get("source_chain_directory", folder)) / record["file"]
        data = geometry.load(path)
        by_model.setdefault(record["model"], []).append(data)
    by_model = {name: np.asarray(chains) for name, chains in by_model.items()}
    chain_means = {name: chains.mean(axis=1) for name, chains in by_model.items()}
    means = {name: chains.mean(axis=0) for name, chains in chain_means.items()}
    full = summarize(geometry, means, secondary)
    contributions = []
    for name, chains in chain_means.items():
        total = chains.sum(axis=0)
        count = len(chains)
        omitted = []
        for chain in chains:
            result = summarize(geometry, {**means, name: (total - chain) / (count - 1)}, secondary)
            omitted.append([result[key] for key in full])
        omitted = np.asarray(omitted)
        variance = (count - 1) / count * np.sum((omitted - omitted.mean(axis=0))**2, axis=0)
        contributions.append((count, variance))
    total = np.sum([variance for _, variance in contributions], axis=0)
    denominator = np.sum([variance**2 / (count - 1) for count, variance in contributions], axis=0)
    degrees = np.divide(total**2, denominator, out=np.full_like(total, np.inf), where=denominator > 0)
    error = np.sqrt(total)
    margin = error * t.ppf(.975, degrees)
    results = {}
    for (name, metric), point, se, radius in zip(full, full.values(), error, margin):
        results.setdefault(name, {})[metric] = {"estimate": point, "se": se,
                                               "ci95": [point - radius, point + radius]}
    if not secondary:
        return {"estimate": results}
    halves = [
        summarize(geometry, {name: data[:, i].mean(axis=0) for name, data in by_model.items()}, True)
        for i in range(2)
    ]
    split = {}
    for name, metric in full:
        if metric in ("Q", "Q_ratio", "d_direct", "d_direct_difference", "T", "D"):
            split.setdefault(name, {})[metric] = [half[name, metric] for half in halves]
    source = {}
    for name, chains in chain_means.items():
        factors = chains[:, len(geometry.g_count):-3]
        errors = factors.std(axis=0, ddof=1) / np.sqrt(len(chains))
        source[name] = [
            {"representative": coords.tolist(), "orbit_size": int(count), "F": value, "se": error}
            for coords, count, value, error in zip(
                geometry.f_representatives, geometry.f_count, factors.mean(axis=0), errors,
            )
        ]
    return {"estimate": results, "split_first_last": split, "source_profile": source}


def write_tables(folder, cases):
    with (folder / "core-setting.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("R", "model", "selected", "level", "interior_bonds", "dose_fraction",
                         "allocation_p", "J", "fk_open_given_aligned"))
        for r, case in cases.items():
            for name, model in case["models"].items():
                columns = zip(model["p"], model["interior_bonds_by_level"],
                              model["J"], model["fk_open_given_aligned"])
                for j, (p, bonds, strength, probability) in enumerate(columns):
                    writer.writerow((r, name, name == case.get("selected"), j, bonds,
                                     model["total_dose_fraction"], p, strength, probability))
    with (folder / "core-estimate.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("R", "stage", "model_or_contrast", "metric", "estimate", "se", "low95", "high95"))
        for r, case in cases.items():
            for stage in ("pilot", "validation"):
                for model, metrics in case.get(stage, {}).get("estimate", {}).items():
                    for metric, result in metrics.items():
                        writer.writerow((r, stage, model, metric, result["estimate"],
                                         result["se"], *result["ci95"]))
    with (folder / "core-profile.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("R", "model", "source_index", "x", "y", "z", "orbit_size", "F", "se"))
        for r, case in cases.items():
            for name, profiles in case.get("validation", {}).get("source_profile", {}).items():
                for row in profiles:
                    writer.writerow((r, name, *row["representative"], row["orbit_size"], row["F"], row["se"]))


def dose_setting(options):
    if options.running_reference is None:
        return {
            "label": "fixed",
            "fraction_by_R": {r: DOSE for r in options.scales},
        }
    reference = json.loads(options.running_reference.read_text())
    means = {
        row["R"]: float(np.mean([chain["mean"][0] for chain in row["chain_VCW"]["reference"]]))
        for row in reference["rows"]
    }
    gamma = DOSE * BETA * 8**3 * means[8]
    return {
        "label": "susceptibility_matched",
        "reference_file": str(options.running_reference),
        "reference_field": "rows[].chain_VCW.reference[].mean[0] (independent hard final chains)",
        "V_reference": {r: means[r] for r in sorted(set([8, *options.scales]))},
        "gamma": gamma,
        "fraction_by_R": {r: gamma / (BETA * r**3 * means[r]) for r in options.scales},
    }


def shared_original(options):
    if options.shared_original is None:
        return {}
    root = options.shared_original
    original = json.loads((root / "core-summary.json").read_text())["cases"]
    return {
        (r, stage): [
            {**record, "source_chain_directory": str(root / "chains")}
            for record in original[str(r)][stage]["chains"] if record["model"] == "original"
        ]
        for r in options.scales for stage in ("pilot", "validation")
    }


def inherited_setting(options, r, dose):
    if r != 16 or options.shared_original is None:
        return None
    previous = json.loads((options.shared_original / "core-summary.json").read_text())["cases"]["8"]
    source = previous["models"][previous["selected"]]
    allocation = [value * 6 / 7 for value in source["p"]] + [1 / 7]
    model = settings(r, "inherited", allocation, dose)
    counts = np.asarray(model["interior_bonds_by_level"])
    old_weakenings = BETA - np.asarray(source["J"])
    literal_minimum = counts[:2] @ old_weakenings / counts.sum()
    model["frozen_R8_source"] = source["name"]
    model["frozen_R8_J"] = source["J"]
    model["literal_frozen_fine_average_weakening_with_coarse_unmodified"] = literal_minimum
    model["literal_frozen_fine_average_weakening_with_coarse_at_mean"] = (
        literal_minimum + counts[-1] / counts.sum() * BETA * dose
    )
    model["matched_average_weakening_target"] = BETA * dose
    return model


def run_study(options):
    output = options.output
    output.mkdir(parents=True, exist_ok=True)
    folder = output / "chains"
    folder.mkdir(exist_ok=True)
    dose = dose_setting(options)
    shared = shared_original(options)
    cases = {
        r: {"models": models(r, dose["fraction_by_R"][r]), "status": "pilot",
            "average_absolute_weakening": BETA * dose["fraction_by_R"][r]}
        for r in options.scales
    }
    for r, case in cases.items():
        inherited = inherited_setting(options, r, dose["fraction_by_R"][r])
        if inherited is not None:
            case["models"]["inherited"] = inherited
    geometry = {r: Geometry(r) for r in cases}
    plans = {
        (r, "pilot"): make_jobs(r, "pilot", {
            name: model for name, model in case["models"].items()
            if name != "inherited" and (name != "original" or not shared)
        }, options)
        for r, case in cases.items()
    }
    queue = deque(job for row in zip_longest(*plans.values()) for job in row if job is not None)
    finished = {key: [] for key in plans}

    def checkpoint():
        write_json(output / "core-summary.json", {
            "beta": BETA,
            "dose": dose,
            "training": "largest two-point Q among predeclared multiscale allocations",
            "uncertainty": "stratified independent-chain delete-one jackknife, Welch-Satterthwaite t interval",
            "sampling_symmetry": "24 cube symmetries preserving the source tetrahedron",
            "cases": cases,
        })
        write_tables(output, cases)

    checkpoint()
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        running = {}
        while queue or running:
            while queue and len(running) < options.workers:
                job = queue.popleft()
                future = pool.submit(run_job, options.binary, folder, job, geometry[job.r].stride)
                running[future] = job
            done, _ = wait(running, return_when=FIRST_COMPLETED)
            for future in done:
                job = running.pop(future)
                key = (job.r, job.stage)
                records = finished[key]
                records.append(future.result())
                if len(records) != len(plans[key]):
                    continue
                case = cases[job.r]
                all_records = [*records, *shared.get(key, [])]
                result = analyze(geometry[job.r], folder, all_records, job.stage == "validation")
                result["chains"] = sorted(all_records, key=lambda record: (record["model"], record["chain"]))
                case[job.stage] = result
                if job.stage == "pilot":
                    q = {name: result["estimate"][name]["Q"]["estimate"] for name in ALLOCATIONS[job.r]}
                    winner = max(q, key=q.get)
                    case.update(selected=winner, status="validation")
                    controls = ("common",) if shared else ("original", "common")
                    candidates = {name: case["models"][name] for name in controls}
                    candidates["selected"] = case["models"][winner]
                    if "inherited" in case["models"]:
                        candidates["inherited"] = case["models"]["inherited"]
                    key = (job.r, "validation")
                    plans[key] = make_jobs(*key, candidates, options)
                    finished[key] = []
                    # Validation of the smaller scale proceeds while the remaining larger pilots run.
                    queue.extendleft(reversed(plans[key]))
                    print(f"R{job.r} locked {winner}: pilot Q {q}", flush=True)
                else:
                    case["status"] = "complete"
                    print(f"R{job.r} independent validation completed", flush=True)
                checkpoint()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--scales", nargs="+", type=int, choices=tuple(ALLOCATIONS), default=(8, 16))
    parser.add_argument("--pilot-sweeps", type=int, default=640)
    parser.add_argument("--validation-sweeps8", type=int, default=2048)
    parser.add_argument("--validation-sweeps16", type=int, default=1536)
    parser.add_argument("--validation-chains", type=int, default=6)
    parser.add_argument("--running-reference", type=Path,
                        help="independent hard running-estimate.json for susceptibility-matched weakening")
    parser.add_argument("--shared-original", type=Path,
                        help="reuse original chains from a completed fixed-dose output directory")
    options = parser.parse_args()
    options.binary = options.binary.resolve()
    options.scales = sorted(set(options.scales))
    if options.workers < 1 or options.validation_chains < 2:
        parser.error("require at least one worker and two validation chains")
    if options.shared_original is not None and options.running_reference is None:
        parser.error("--shared-original is intended for the susceptibility-matched comparison")
    if any(sweeps < 2 or sweeps % 2 for sweeps in (options.pilot_sweeps,
                                                 options.validation_sweeps8,
                                                 options.validation_sweeps16)):
        parser.error("retained sweeps must be even and at least two")
    run_study(options)


if __name__ == "__main__":
    main()

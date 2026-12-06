# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
ENSEMBLE = runpy.run_path(str(HERE / "magnetic-ensemble.py"))
PRIMARY = HERE.parent / "output" / "raw" / "ensemble" / "native"
DIRECTIONS = ("radial", "shape")
METRICS = ("score_variance_per_site", "dC_dt", "dF_dt", "dK_dt")
PAIRS = np.triu_indices(4, k=1)


def cube_table(document):
    offsets = np.arange(8)
    bits = 1 << np.arange(3)
    sigma = 2 * ((np.arange(256)[:, None] >> offsets) & 1) - 1
    total = sigma.sum(axis=1)
    contrast = 1 - 2 * ((offsets[:, None] & bits) != 0)
    dipole = ((sigma @ contrast) ** 2).sum(axis=1) / 8
    energy = np.zeros(256, dtype=int)
    for bit in bits:
        lower = offsets[(offsets & bit) == 0]
        energy += (sigma[:, lower] * sigma[:, lower + bit]).sum(axis=1)
    axis_stripe = 0b00001111
    checkerboard = 0b10010110
    if not (
        (energy[255], dipole[255], total[255]) == (12, 0, 8)
        and (energy[axis_stripe], dipole[axis_stripe], total[axis_stripe]) == (4, 8, 0)
        and (energy[checkerboard], dipole[checkerboard], total[checkerboard]) == (-12, 0, 0)
    ):
        raise ValueError("invalid cube energy or dipole normalization")

    rows = {row["s"]: row for row in document["radial"]}
    if sorted(rows) != list(range(-8, 9, 2)) or len(document["radial"]) != len(rows):
        raise ValueError("fixed replacement must specify all nine signed block sums")
    radial = np.array([rows[s]["v_radial"] for s in total])
    shape = np.array([rows[s]["v_shape"] for s in total])
    gamma = np.array([rows[s]["gamma"] for s in total])
    beta_energy = document["beta"] * energy
    score = np.column_stack((radial - beta_energy, shape + gamma * dipole - beta_energy))
    if not np.all(np.isfinite(score)):
        raise ValueError("nonfinite score")
    np.testing.assert_allclose(score, score[::-1], atol=1e-13, rtol=0)

    weight = np.exp(beta_energy)
    diagnostic = []
    for s in sorted(rows):
        states = total == s
        probability = weight[states] / weight[states].sum()
        mean = probability @ score[states]
        square = probability @ score[states]**2
        center = probability @ (score[states] - mean)**2
        diagnostic.append({
            "s": s,
            "probability": float(weight[states].sum() / weight.sum()),
            "score_rms": dict(zip(DIRECTIONS, np.sqrt(square).tolist())),
            "centered_score_norm": dict(zip(DIRECTIONS, np.sqrt(center).tolist())),
        })
    return score.astype("<f8"), diagnostic


def replay(binary, table, digest, beta, side, replica):
    archive = PRIMARY / f"L{side}" / f"replica-{replica:02d}.npz"
    destination = table.parent / f"L{side}" / archive.name
    destination.parent.mkdir(parents=True, exist_ok=True)
    with np.load(archive, allow_pickle=False) as primary:
        metadata = json.loads(primary["metadata"].item())
        if metadata["J"] != beta or metadata["ensemble"] != "native":
            raise ValueError(f"source archive does not use the native coupling: {archive}")
        marked = primary["mark"]
        if destination.exists():
            with np.load(destination, allow_pickle=False) as saved:
                if saved["input_sha256"].item() != digest or saved["seed"].item() != metadata["seed"]:
                    raise ValueError(f"stale score archive: {destination}")
                score = saved["score"]
        else:
            with TemporaryDirectory(prefix=".replay-", dir=destination.parent) as directory:
                pulse = Path(directory) / "pulse.bin"
                primary_replay = Path(directory) / "primary.bin"
                subprocess.run([
                    str(binary), str(side), repr(beta), str(metadata["seed"]), str(metadata["burn"]),
                    str(metadata["kept"]), str(primary_replay), str(table), str(pulse),
                ], check=True)
                sample = np.fromfile(primary_replay, dtype=ENSEMBLE["dtype"](side))
                for name in sample.dtype.names:
                    np.testing.assert_array_equal(sample[name], primary[name])
                score = np.fromfile(pulse, dtype="<f8").reshape(-1, len(DIRECTIONS))
                if score.shape != (len(marked), len(DIRECTIONS)) or not np.all(np.isfinite(score)):
                    raise ValueError(f"invalid score for {archive}")
                temporary_archive = Path(directory) / destination.name
                np.savez_compressed(
                    temporary_archive, score=score, input_sha256=digest,
                    seed=np.uint64(metadata["seed"]),
                )
                temporary_archive.replace(destination)
        if score.shape != (len(marked), len(DIRECTIONS)) or not np.all(np.isfinite(score)):
            raise ValueError(f"invalid saved score for {archive}")
    return marked, score


def sufficient_statistics(mark, score):
    pair = (mark[:, PAIRS[0]] * mark[:, PAIRS[1]]).mean(axis=1)
    four = mark.prod(axis=1)
    return np.stack((np.broadcast_to(pair.mean(), 2), np.broadcast_to(four.mean(), 2),
                     score.mean(axis=0), (score**2).mean(axis=0),
                     (pair[:, None] * score).mean(axis=0),
                     (four[:, None] * score).mean(axis=0)))


def estimate(stats, side):
    pair, four, score, score_square, pair_score, four_score = np.mean(stats, axis=0)
    d_pair = pair_score - pair * score
    d_four = four_score - four * score
    d_cumulant = 6 * pair * d_pair - d_four
    variance = (score_square - score**2) / side**3
    return np.stack((variance, d_pair, d_four, d_cumulant))


def check_finite_difference(mark, scores, side):
    pair = (mark[:, PAIRS[0]] * mark[:, PAIRS[1]]).mean(axis=1)
    four = mark.prod(axis=1)
    analytic = estimate([sufficient_statistics(mark, scores)], side)[1:]
    numeric = []
    for score in scores.T:
        step = 1e-5 / max(1, float(np.ptp(score)))
        estimates = []
        for t in (-step, step):
            weights = np.exp(t * (score - score.mean()))
            weights /= weights.sum()
            c = weights @ pair
            f = weights @ four
            estimates.append(np.array((c, f, 3*c*c - f)))
        numeric.append((estimates[1] - estimates[0]) / (2*step))
    np.testing.assert_allclose(analytic, np.array(numeric).T, rtol=1e-5, atol=1e-8)


def summarize(samples, side):
    mark, score = samples[0]
    check_finite_difference(mark, score, side)
    stats = np.array([sufficient_statistics(mark, score) for mark, score in samples])
    count = len(stats)
    result = estimate(stats, side)
    leave_one = np.array([estimate(np.delete(stats, index, axis=0), side) for index in range(count)])
    result = np.column_stack((result, result[:, 1] - result[:, 0]))
    leave_one = np.concatenate((leave_one, (leave_one[:, :, 1] - leave_one[:, :, 0])[:, :, None]),
                               axis=2)
    se = np.sqrt((count - 1) / count * np.sum((leave_one - leave_one.mean(axis=0))**2, axis=0))
    pair, four = stats[:, :2, 0].mean(axis=0)
    return {
        "L": side,
        "replicas": count,
        "kept_per_replica": len(mark),
        "native_C": float(pair),
        "native_F": float(four),
        "native_K": float(3 * pair**2 - four),
        **{
            metric: {
                column: {"estimate": float(result[i, j]), "se": float(se[i, j])}
                for j, column in enumerate((*DIRECTIONS, "shape_minus_radial"))
            }
            for i, metric in enumerate(METRICS)
        },
    }


def run(input_path, output_path):
    source = input_path.read_bytes()
    digest = sha256(source).hexdigest()
    document = json.loads(source)
    table, diagnostic = cube_table(document)
    scratch = HERE.parent / "output" / "raw" / "local-replacement-response" / digest[:16]
    scratch.mkdir(parents=True, exist_ok=True)
    table_path = scratch / "score-table.bin"
    table.tofile(table_path)
    binary = scratch / "magnetic-sampler"
    ENSEMBLE["build_sampler"](binary)
    subprocess.run([str(binary), "--self-test"], check=True)

    result = {
        "input": os.path.relpath(input_path, HERE.parent / "output"),
        "input_sha256": digest,
        "beta": document["beta"],
        "weight_convention": "exp(beta * fine_energy + t * O), O=sum_B(V_B-beta*E_B)",
        "block": "aligned 2^3 physical fine blocks, u=(physical+L/4) mod L",
        "C": "mean of the six original-window pair expectations",
        "K": "3*C^2-F, F=mean product of the four original windows",
        "uncertainty": "paired delete-one-replica jackknife; full native replicas replayed exactly",
        "local_diagnostic": {
            "measure": "exact isolated open cube at native beta, conditional on its total spin",
            "boundary_conditional_log_error_abs_max": dict(
                zip(DIRECTIONS, document["worst_absolute_log_error"])
            ),
            "score_norm_by_total_spin": diagnostic,
        },
        "size": [],
    }
    for side in ENSEMBLE["SIDES"]:
        with ThreadPoolExecutor(max_workers=2) as workers:
            pending = [
                workers.submit(replay, binary, table_path, digest, document["beta"], side, replica)
                for replica in range(ENSEMBLE["REPLICAS"])
            ]
            samples = [task.result() for task in pending]
        report = summarize(samples, side)
        result["size"].append(report)
        print(json.dumps(report), flush=True)
    output_path.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=HERE.parent / "output" / "local-replacement.json")
    parser.add_argument("--output", type=Path, default=HERE.parent / "output" / "local-replacement-response.json")
    options = parser.parse_args()
    run(options.input.resolve(), options.output.resolve())

# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "ensemble" / "native"
MARKED_CORNERS = np.array([0, 3, 5, 6])
CORNERS = np.arange(8)
REPLICAS = 8


def replica_moments(side, replica):
    path = RAW / f"L{side}" / f"replica-{replica:02d}.npz"
    with np.load(path, allow_pickle=False) as archive:
        meta = json.loads(archive["metadata"].item())
        mark = archive["mark"]
        point = archive["point"]
        block = archive["block"]
    octant_width = side // 4
    octant = (
        block.reshape(-1, 2, octant_width, 2, octant_width, 2, octant_width)
        .sum(axis=(2, 4, 6), dtype=np.int32)
        .reshape(-1, 8)
    )
    uniform = octant[:, MARKED_CORNERS] / (side // 2)**3
    center = point[:, MARKED_CORNERS]
    moments = np.mean([
        (mark**2).ravel(),
        (mark * center).ravel(),
        (mark * uniform).ravel(),
        (uniform**2).ravel(),
    ], axis=1)

    # Translate each marked corner to the origin, and flip so its sign is positive.
    neighbors = point[:, MARKED_CORNERS[:, None] ^ CORNERS[None, 1:]]
    pattern = ((neighbors * center[..., None]) < 0) @ (1 << np.arange(7))
    aligned_mark = (mark * center).ravel()
    pattern = pattern.ravel()
    pattern_count = np.bincount(pattern, minlength=128)
    pattern_sum = np.bincount(pattern, weights=aligned_mark, minlength=128)
    return meta, moments, pattern_count, pattern_sum


def estimate(replicas):
    _, moments, counts, totals = zip(*replicas)
    mark_square, center_cross, uniform_cross, uniform_square = np.mean(moments, axis=0)
    central = center_cross**2 / mark_square
    uniform = uniform_cross**2 / (mark_square * uniform_square)

    # Fit the conditional window mean in one fixed partition and score in the other.
    split = np.array([meta["split"] == "train" for meta, *_ in replicas])
    counts = np.array(counts)
    totals = np.array(totals)
    square_reduction = 0.0
    for training in (split, ~split):
        train_count = counts[training].sum(axis=0)
        train_total = totals[training].sum(axis=0)
        prediction = np.full(128, train_total.sum() / train_count.sum())
        np.divide(train_total, train_count, where=train_count > 0, out=prediction)
        test_count = counts[~training].sum(axis=0)
        test_total = totals[~training].sum(axis=0)
        square_reduction += np.sum(2 * prediction * test_total - prediction**2 * test_count)
    points = square_reduction / (counts.sum() * mark_square)
    return np.array([central, uniform, points])


def summarize(side):
    replicas = [replica_moments(side, replica) for replica in range(REPLICAS)]
    result = estimate(replicas)
    deleted = np.array([
        estimate(replicas[:index] + replicas[index + 1:])
        for index in range(REPLICAS)
    ])
    se = np.sqrt((REPLICAS - 1) / REPLICAS * np.sum((deleted - deleted.mean(axis=0))**2, axis=0))
    return {
        "L": side,
        "J": replicas[0][0]["J"],
        "replicas": REPLICAS,
        "kept_per_replica": replicas[0][0]["kept"],
        "native_mark_second_moment": float(np.mean([moment[0] for _, moment, _, _ in replicas])),
        **{
            name: {"estimate": float(value), "se": float(error)}
            for name, value, error in zip(
                ("central_spin_r2", "own_octant_r2", "eight_sign_crossfit_r2"), result, se,
            )
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(8, 16, 32), nargs="+", default=(8, 16, 32))
    parser.add_argument("--output", type=Path, default=HERE.parent / "output" / "native-carrier.json")
    options = parser.parse_args()
    report = {
        "target": "original smooth tetrahedral magnetization windows, pooled over four symmetric corners",
        "moment": "zero-mean squared correlation E[MX]^2/(E[M^2]E[X^2])",
        "own_octant": "uniform magnetization over the final dyadic cell containing the marked window",
        "eight_sign": (
            "crossfit 1-MSE/E[M^2] of the empirical conditional mean for all eight corner signs,"
            " pooled by translation and global sign flip, fitting replicas 0–3 or 4–7"
            " and scoring the other partition"
        ),
        "uncertainty": "delete-one-replica jackknife with conditional means refit on each deletion",
        "size": [summarize(side) for side in sorted(set(options.side))],
    }
    options.output.write_text(json.dumps(report, indent=2) + "\n")

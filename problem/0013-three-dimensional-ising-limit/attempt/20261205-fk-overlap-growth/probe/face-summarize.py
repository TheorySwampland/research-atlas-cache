"""Compute paired batch errors for the native-face probe."""

from collections import defaultdict
import csv
from math import sqrt, tanh
from pathlib import Path
from statistics import fmean, stdev
import sys


BETA = 0.221654626
T = tanh(BETA)
FACE_FACTOR = T / (1 + T) ** 2


def read_chains(paths):
    data = defaultdict(dict)
    for path in paths:
        with path.open(newline="") as stream:
            for row in csv.DictReader(stream):
                side, burn, base, seed, index, common, face = (
                    int(row[key])
                    for key in ("L", "burn", "batch", "seed", "index", "common_pairs", "face_pairs")
                )
                area = (side // 2) ** 2
                if not 0 <= 4 * common <= face <= 4 * base * area * (area - 1):
                    raise ValueError(f"out-of-range count for L={side}, seed={seed}, index={index}")
                chain = data[side].setdefault(seed, (burn, base, row["start"], {}))
                if chain[:3] != (burn, base, row["start"]) or index in chain[3]:
                    raise ValueError(f"inconsistent data for L={side}, seed={seed}, index={index}")
                chain[3][index] = (common, face)
    return data


def chain_blocks(side, chains, length):
    area = (side // 2) ** 2
    result = {}
    for seed, (_, base, start, values) in chains.items():
        if sorted(values) != list(range(len(values))) or length % base:
            raise ValueError(f"invalid block indices or requested batch for L={side}, seed={seed}")
        step = length // base
        if len(values) % (2 * step):
            raise ValueError(f"each half-chain must divide into full batches for L={side}, seed={seed}")
        batches = []
        for first in range(0, len(values), step):
            common = sum(values[i][0] for i in range(first, first + step))
            face = sum(values[i][1] for i in range(first, first + step))
            batches.append((common / (length * area), FACE_FACTOR * face / (length * area)))
        result[seed] = (start, batches)
    return result


def paired_estimates(blocks):
    common, face = zip(*blocks, strict=True)
    count = sqrt(len(blocks))
    c = fmean(common)
    n = fmean(face)
    r = c / n
    residual = [a - r * b for a, b in blocks]
    return (1 + c, stdev(common) / count), (1 + n, stdev(face) / count), (
        r, stdev(residual) / (count * n)
    )


def summarize(paths):
    for side, chains in sorted(read_chains(paths).items()):
        lengths = (64, 128, 256)
        print(f"L={side}")
        print("batch blocks EC SE(C) EN SE(N) ratio SE(ratio)")
        for length in lengths:
            by_chain = chain_blocks(side, chains, length)
            blocks = [pair for _, values in by_chain.values() for pair in values]
            estimates = paired_estimates(blocks)
            print(length, len(blocks), *(" ".join(f"{x:.8f}" for x in pair) for pair in estimates))

        by_chain = chain_blocks(side, chains, 128)
        splits = {
            "cold": [pair for start, blocks in by_chain.values() if start == "cold" for pair in blocks],
            "hot": [pair for start, blocks in by_chain.values() if start == "hot" for pair in blocks],
            "first half": [pair for _, blocks in by_chain.values() for pair in blocks[:len(blocks) // 2]],
            "second half": [pair for _, blocks in by_chain.values() for pair in blocks[len(blocks) // 2:]],
        }
        for label, blocks in splits.items():
            estimates = paired_estimates(blocks)
            print(label, *(" ".join(f"{x:.8f}" for x in pair) for pair in estimates))


if __name__ == "__main__":
    summarize(map(Path, sys.argv[1:]))

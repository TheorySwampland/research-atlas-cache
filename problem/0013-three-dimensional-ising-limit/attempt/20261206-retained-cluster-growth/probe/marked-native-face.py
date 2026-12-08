"""Measure marked one-hop face capture under the a**k source tilt."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from array import array
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PAIR = runpy.run_path(str(HERE / "native-face-pair.py"))
SIDES, FRAMES, CHAINS, RANK = (PAIR[k] for k in ("SIDES", "FRAMES", "CHAINS", "RANK"))
ORDERS = (1, 2, 4, 8, 16, 32)
MODES = ("native", "spliced")
SLOTS = 12
BETA_TRANSFER = math.tanh(RANK["BETA"])
INTEGER = ("L", "s", "sample", "left", "right", "k")
FLOATS = ("Z", "log_numerator", "N", "right_chi")
FIELDS = (*INTEGER, *FLOATS)
ARCHIVE = HERE / "marked-native-face-rows.csv.gz"


def read_rows(stream):
    return [{k: int(r[k]) for k in INTEGER} | {k: float(r[k]) for k in FLOATS} for r in csv.DictReader(stream)]


def build(directory, stem):
    binary = directory / stem
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    HERE / (stem + ".cpp"), "-o", binary], check=True)
    return binary


def exact_face(left, right, k):
    a, b = Counter(left), Counter(right)
    overlap = Counter(zip(left, right, strict=True))
    power = {x: n**k for x, n in a.items()}
    return (sum(a[x] * w for x, w in power.items()),
            math.fsum(a[x] * w * math.log(a[x]) for x, w in power.items()),
            sum(a[x] * b[y] * (power[x] - (a[x] - n)**k) for (x, y), n in overlap.items()),
            sum(m * m for m in b.values()))


def audit_labels(rows, traces, L):
    area = (L // 4)**2
    samples = []
    for path in traces:
        sites = array("I")
        with path.open("rb") as stream:
            sites.fromfile(stream, SLOTS * 2 * area)
        samples.append(sites)
    for row in rows:
        if row["sample"] != 0 or (row["left"], row["right"]) not in ((0, 0), (0, 1), (1, 0)):
            continue
        left, right, k = row["left"], row["right"], row["k"]
        values = [exact_face(samples[left][(2*j)*area:(2*j + 1)*area],
                             samples[right][(2*j + 1)*area:(2*j + 2)*area], k) for j in range(SLOTS)]
        expected = [math.fsum(v[i] for v in values) / (SLOTS * area) for i in range(len(FLOATS))]
        if any(not math.isclose(row[name], x, rel_tol=1e-12, abs_tol=1e-12)
               for name, x in zip(FLOATS, expected, strict=True)):
            raise ValueError(f"direct integer-power audit failed at {(L, left, right, k)}")


def verify_legacy(rows):
    chis = defaultdict(list)
    with gzip.open(PAIR["ARCHIVE"], "rt") as stream:
        for r in csv.DictReader(stream):
            key = tuple(int(r[k]) for k in ("L", "sample", "left", "right"))
            chis[key].append(float(r["root_mean"]))
    for row in rows:
        if row["k"] == 1:
            key = tuple(row[k] for k in ("L", "sample", "left", "right"))
            archived = chis[key]
            if len(archived) != SLOTS or not math.isclose(
                (row["Z"] + row["right_chi"]) / 2, math.fsum(archived) / SLOTS, rel_tol=1e-13,
            ):
                raise ValueError(f"old face susceptibility differs at {key}")


def replay(directory, jobs, reuse=False):
    if not reuse:
        PAIR["BRIDGE"]["native_header"](directory)
        capture = build(directory, "native-face-pair")
    cases = [(L, c) for L in reversed(SIDES) for c in CHAINS]
    with ThreadPoolExecutor(jobs) as workers:
        if reuse:
            pending = {}
            for L, c in cases:
                trace = directory / f"inner-{L}-{c}.bin"
                if trace.stat().st_size != FRAMES * SLOTS * 2 * (L // 4)**2 * 4:
                    raise ValueError(f"unexpected label file size at {(L, c)}")
        else:
            pending = {(L, c): workers.submit(PAIR["capture"], capture, directory, L, c) for L, c in cases}
        analyzer = build(directory, "marked-native-face")
        results = []
        for L in SIDES:
            traces = [directory / f"inner-{L}-{c}.bin" if reuse else pending[L, c].result() for c in CHAINS]
            dest = directory / f"marked-native-{L}.csv"
            subprocess.run([analyzer, str(L), str(FRAMES), dest, *traces], check=True)
            with dest.open() as stream:
                rows = read_rows(stream)
            audit_labels(rows, traces, L)
            results.extend(rows)
    return results


def summarize(rows):
    by_trial, source, pair_blocks = {}, {}, defaultdict(list)
    for r in rows:
        L, s, i, l, c, k = (r[key] for key in INTEGER)
        identity = L, i, l, c, k
        z, ell, n, chi = (r[key] for key in FLOATS)
        if identity in by_trial or s != L // 4 or not 1 <= z <= s**(2*k)*(1 + 1e-12) or not (
            0 <= ell <= z * math.log(s*s) * (1 + 1e-12) and z*(1 - 1e-12) <= n <= z*s*s*(1 + 1e-12)
            and 1 <= chi <= s*s
        ):
            raise ValueError(f"invalid or duplicate marked trace at {identity}")
        by_trial[identity] = z, ell, n
        if source.setdefault((L, i, l, k), (z, ell)) != (z, ell):
            raise ValueError(f"source tilt depends on the target at {identity}")
        pair_blocks[L, l, c, k].append((z, ell, n))
    expected = {(L, i, l, c, k) for L in SIDES for i in range(FRAMES) for l in CHAINS for c in CHAINS for k in ORDERS}
    if by_trial.keys() != expected:
        raise ValueError("incomplete marked trace archive")
    pair_sum = {key: tuple(map(math.fsum, zip(*values, strict=True))) for key, values in pair_blocks.items()}

    @cache
    def frame_entropy(L, chosen, k):
        weights = [source[L, i, c, k][0] for c in chosen for i in range(FRAMES)]
        total = math.fsum(weights)
        normalizer = total / len(weights)
        d = math.fsum(w * math.log(w / normalizer) for w in weights) / total
        if d < -1e-10:
            raise ValueError("frame-marginal entropy is negative")
        return max(0., d)

    @cache
    def read(L, chosen, mode, k):
        blocks = [pair_sum[L, l, c, k] for l in chosen for c in chosen if (l == c) == (mode == "native")]
        z_total, ell, n = map(math.fsum, zip(*blocks, strict=True))
        z = z_total / (FRAMES * len(blocks))
        mu = n / z_total
        entropy = k * ell / z_total - math.log(z)
        if entropy < -1e-10:
            raise ValueError("tilted entropy is negative")
        entropy = max(0., entropy)
        frames = frame_entropy(L, chosen, k)
        if frames > entropy + 1e-10:
            raise ValueError("frame-marginal entropy exceeds the joint entropy")
        score = mu / math.sqrt(entropy + math.log(2))
        frame_score = mu / math.sqrt(frames + math.log(2 * SLOTS))
        return {
            "Z": z, "mu": mu, "KL": entropy, "score": score, "paid_score": BETA_TRANSFER * score,
            "frame_KL": frames, "frame_score": frame_score, "paid_frame_score": BETA_TRANSFER * frame_score,
        }

    def metric(L, groups, mode, k, what):
        return read(L, tuple(groups[L]), mode, k)[what]

    def estimate(L, mode, k):
        return {what: RANK["jackknife"]((L,), lambda g: metric(L, g, mode, k, what))
                for what in read(L, tuple(CHAINS), mode, k)}

    def concentration(L, k):
        weights = {(c, i): source[L, i, c, k][0] for c in CHAINS for i in range(FRAMES)}
        total = math.fsum(weights.values())
        by_chain = {c: math.fsum(weights[c, i] for i in range(FRAMES)) / total for c in CHAINS}
        top_chain = max(by_chain, key=by_chain.get)
        top_frame = max(weights, key=weights.get)
        return {
            "chain_shares": by_chain,
            "heaviest_chain": top_chain,
            "heaviest_chain_share": by_chain[top_chain],
            "heaviest_frame_chain": top_frame[0],
            "heaviest_frame_sample": top_frame[1],
            "heaviest_frame_share": weights[top_frame] / total,
        }

    sizes = {}
    for L in SIDES:
        sizes[L] = {"s": L // 4, "source_concentration": {k: concentration(L, k) for k in ORDERS}}
        for mode in MODES:
            sizes[L][mode] = {k: estimate(L, mode, k) for k in ORDERS}
        sizes[L]["spliced_over_native"] = {
            k: RANK["jackknife"]((L,), lambda g: metric(L, g, "spliced", k, "mu") / metric(L, g, "native", k, "mu"))
            for k in ORDERS
        }
        for k in ORDERS:
            for what in ("Z", "KL", "frame_KL"):
                if sizes[L]["native"][k][what] != sizes[L]["spliced"][k][what]:
                    for stat in ("mean", "chain_se"):
                        if not math.isclose(sizes[L]["native"][k][what][stat], sizes[L]["spliced"][k][what][stat],
                                            rel_tol=1e-12, abs_tol=1e-12):
                            raise ValueError("source mean or uncertainty changed across pairing modes")

    slopes = {}
    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        if lo not in sizes or hi not in sizes:
            continue
        slopes[f"{lo//4}_to_{hi//4}"] = {
            mode: {
                k: {
                    what: RANK["jackknife"](
                        (lo, hi),
                        lambda g: math.log(metric(hi, g, mode, k, what) / metric(lo, g, mode, k, what)) / math.log(hi/lo),
                    )
                    for what in ("mu", "score", "frame_score")
                } for k in ORDERS
            } for mode in MODES
        }
    return {"beta_transfer": BETA_TRANSFER, "sizes": sizes, "effective_exponents": slopes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--snapshots", type=Path, help="read prior verified binary label snapshots")
    source.add_argument("--aggregate", type=Path, help="summarize an archived joint trial table")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            print(json.dumps(summarize(read_rows(stream)), indent=2))
        return
    if args.snapshots is not None:
        rows = replay(args.snapshots, args.jobs, reuse=True)
    else:
        with TemporaryDirectory(prefix="marked-native-face-") as temp:
            rows = replay(Path(temp), args.jobs)
    verify_legacy(rows)
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "marked-native-face-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()

"""Convert the frozen diagonal pair records into counts of distinct newly acquired sites."""

import csv
import gzip
import json
import runpy
from collections import defaultdict
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
PROBE = runpy.run_path(str(HERE / "frontier-stopped-diagonal.py"))
STOPPED = PROBE["STOPPED"]
JACKKNIFE = STOPPED["RANK"]["jackknife"]
GAMMA = STOPPED["GAMMA"]
SIZES, CHAINS = STOPPED["SIZES"], STOPPED["CHAINS"]
GEOMETRIES = PROBE["WINDOWS"]


def identity(row):
    return tuple(int(row[k]) for k in ("L", "chain", "sample"))


def witnessed_mass(rows, seed):
    # Each source leaf has a single weight, even if several other leaves witness it.
    mass = {}
    adjacent = defaultdict(set)
    for r in rows:
        u, v = int(r["leaf_u"]), int(r["leaf_v"])
        for side, leaf in (("u", u), ("v", v)):
            value = (int(r["root_sites_" + side]), int(r["known_sites_" + side]))
            if not 0 <= value[1] <= value[0] or mass.setdefault(leaf, value) != value:
                raise ValueError("inconsistent site count on a repeated leaf")
        if v in adjacent[u]:
            raise ValueError("duplicate leaf pair")
        adjacent[u].add(v)
        adjacent[v].add(u)

    new = {i: full - known for i, (full, known) in mass.items()}
    either = sum(n for i, n in new.items() if any(mass[j][0] > 0 for j in adjacent[i]))
    both = sum(n for i, n in new.items() if any(new[j] > 0 for j in adjacent[i]))
    far = sum(n for i, n in new.items() if PROBE["leaf_distance"](seed, i) > 3)
    return either, both, sum(new.values()), far


def read_frames():
    pairs = defaultdict(list)
    with gzip.open(HERE / "frontier-stopped-diagonal-rows.csv.gz", "rt", newline="") as f:
        for r in csv.DictReader(f):
            pairs[identity(r), r["window"]].append(r)
    expected = defaultdict(set)
    for mode, u, v in PROBE["CORNER_PAIRS"] + PROBE["DISTANT_PAIRS"]:
        expected[mode].add((u, v))
    records = {}
    with gzip.open(HERE / "frontier-stopped-rows.csv.gz", "rt", newline="") as f:
        for r in csv.DictReader(f):
            key = identity(r)
            m0, selected, seed = int(r["m0"]), int(r["selected"]), int(r["seed_leaf"])
            result = {"m0": m0, "gain": selected - m0, "winner": int(r["winner"])}
            for mode in GEOMETRIES:
                group = pairs.pop((key, mode))
                if {(int(p["leaf_u"]), int(p["leaf_v"])) for p in group} != expected[mode]:
                    raise ValueError(f"incomplete leaf set at {key}")
                either, both, subtotal, far = witnessed_mass(group, seed)
                if not 0 <= both <= either <= subtotal <= result["gain"]:
                    raise ValueError(f"inconsistent newly acquired mass at {key}")
                result[mode] = {"either": either, "both": both}
                if mode == "distant":
                    covered = {leaf for pair in expected[mode] for leaf in pair}
                    omitted = [PROBE["leaf_distance"](seed, i) for i in range(64) if i not in covered]
                    invisible = result["gain"] - subtotal
                    result["far_low"] = far + invisible * (min(omitted) > 3)
                    result["far_high"] = far + invisible * (max(omitted) > 3)
            if key in records:
                raise ValueError(f"duplicate frame {key}")
            records[key] = result
    if pairs or len(records) != len(SIZES) * len(CHAINS) * STOPPED["FRAMES"]:
        raise ValueError("unmatched frames")
    seen = set()
    with gzip.open(HERE / "frontier-stopped-feedback-rows.csv.gz", "rt", newline="") as f:
        for r in csv.DictReader(f):
            key = identity(r)
            data = records[key]
            if key in seen or any(int(r[k]) != data[k] for k in ("m0", "winner")):
                raise ValueError("feedback frame mismatch")
            seen.add(key)
            data["free_near"] = float(r["free_star_reweighted"]) - data["far_high"]
    if seen != records.keys():
        raise ValueError("incomplete feedback prices")
    return records


def summarize(frames):
    archive = json.loads((HERE / "frontier-stopped-result.json").read_text())["chain_means"]
    stats = {"retention": GAMMA, "geometries": {}}
    for mode in GEOMETRIES:
        chains = {}
        for L in SIZES:
            chains[L] = {}
            for c in CHAINS:
                sample = [r for (size, chain, _), r in frames.items() if (size, chain) == (L, c)]
                if len(sample) != STOPPED["FRAMES"]:
                    raise ValueError("incomplete chain")
                chains[L][c] = {k: mean(r[k] for r in sample) for k in ("m0", "gain", "winner")}
                chains[L][c].update({k: mean(r[mode][k] for r in sample) for k in ("either", "both")})
                if mode == "distant":
                    chains[L][c].update({k: mean(r[k] for r in sample) for k in ("far_low", "far_high", "free_near")})
                if chains[L][c]["winner"] != archive[str(L)][str(c)]["winner"]:
                    raise ValueError("frozen sample and archive disagree")

        def read(groups, L, key):
            return mean(chains[L][c][key] for c in groups[L])

        def native(groups, L):
            return mean(archive[str(L)][str(c)]["native"] for c in groups[L])

        def score(groups, L, mode_score, witness):
            baseline = read(groups, L, "m0")
            new_gain = (read(groups, L, "free_near") - baseline if witness == "free_near"
                        else GAMMA * read(groups, L, witness))
            fair = 4**2.25 * native(groups, L // 4)
            if mode_score == "gain_only":
                return new_gain / fair
            level = baseline + new_gain
            if mode_score == "calibrated":
                level += native(groups, L) - read(groups, L, "winner")
            return level / fair

        sizes = {}
        witnesses = ("either", "both", "free_near") if mode == "distant" else ("either", "both")
        for L in SIZES:
            sample = [r for (size, _, _), r in frames.items() if size == L]
            sizes[L] = {
                "both_nonzero_frames": sum(r[mode]["both"] > 0 for r in sample),
                "either_nonzero_frames": sum(r[mode]["either"] > 0 for r in sample),
                "both_sites": JACKKNIFE((L,), lambda g: read(g, L, "both")),
                "either_sites": JACKKNIFE((L,), lambda g: read(g, L, "either")),
                "both_share_of_new_mass": JACKKNIFE(
                    (L,), lambda g: read(g, L, "both") / read(g, L, "gain")
                ),
                "either_share_of_new_mass": JACKKNIFE(
                    (L,), lambda g: read(g, L, "either") / read(g, L, "gain")
                ),
            }
            for witness in witnesses:
                sizes[L][witness] = {
                    key: JACKKNIFE((L, L // 4), lambda g: score(g, L, key, witness))
                    for key in ("gain_only", "raw", "calibrated")
                }
            if mode == "distant":
                sizes[L]["far_share_bounds"] = {
                    key: JACKKNIFE((L,), lambda g: read(g, L, key) / read(g, L, "gain"))
                    for key in ("far_low", "far_high")
                }
        product = {}
        for witness in witnesses:
            product[witness] = {
                key: JACKKNIFE((16, 64, 256), lambda g: score(g, 64, key, witness) * score(g, 256, key, witness))
                for key in ("raw", "calibrated")
            }
        stats["geometries"][mode] = {"sizes": sizes, "aligned_16_64_256": product}
    return stats


if __name__ == "__main__":
    result = summarize(read_frames())
    (HERE / "diagonal-new-mass-result.json").write_text(json.dumps(result, indent=2) + "\n")

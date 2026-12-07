"""Reuse the frozen reports to evaluate the contact-weighted mass and the small cycle-space floor."""

import csv
import gzip
import json
import math
import runpy
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
RANK, SIZES, CHAINS = (STOPPED[k] for k in ("RANK", "SIZES", "CHAINS"))


def read_rows(name):
    with gzip.open(HERE / f"frontier-stopped-{name}-rows.csv.gz", "rt") as f:
        rows = list(csv.DictReader(f))
    result = {tuple(int(r[k]) for k in ("L", "chain", "sample")): r for r in rows}
    if len(result) != len(rows) or len(rows) != len(SIZES)*len(CHAINS)*STOPPED["FRAMES"]:
        raise ValueError("unmatched frozen frame count")
    return result


def summarize():
    outlet, bypass = read_rows("outlet"), read_rows("bypass")
    if outlet.keys() != bypass.keys():
        raise ValueError("probe identities differ")
    archive = json.loads((HERE / "frontier-stopped-result.json").read_text())["chain_means"]

    grouped = {}
    for (L, c, i), r in outlet.items():
        b = bypass[L,c,i]
        if any(int(r[k]) != int(b[k]) for k in ("m0", "selected", "winner", "exit_keys", "seed_site")):
            raise ValueError("stopping report mismatch")
        held, keys = int(r["m0"]), int(r["exit_keys"])
        four, path = float(r["k4"]), float(r["path"])
        if not math.isclose(path, float(b["path"]), abs_tol=1e-6):
            raise ValueError("selected single path differs")
        parity = max(path, four + float(r["joint"]) - float(r["tree"]))
        records = {
            "known": keys*held,
            "four": keys*(held+four),
            "one_with_bypass": keys*(held+float(b["lower"])),
            "reported_path": keys*(held+path),
            "rank_five": held+parity,
            "keys": keys,
            "dense": int(keys >= (L//4)**1.125),
            "winner": int(r["winner"]),
        }
        grouped.setdefault((L,c), []).append(records)
    stats = {(L,c): {k: mean(r[k] for r in group) for k in group[0]}
             for (L,c),group in grouped.items()}
    jack = RANK["jackknife"]

    def get(g, L, key):
        return mean(stats[L,c][key] for c in g[L])

    def native(g, L):
        return mean(archive[str(L)][str(c)]["native"] for c in g[L])

    def ratio(g, L, key):
        return get(g,L,key)/(L//4)**3.5

    def rank_ratio(g, L, calibrated):
        numerator = get(g,L,"rank_five")
        if calibrated:
            numerator += native(g,L)-get(g,L,"winner")
        return numerator/(4**2.25*native(g,L//4))

    results = {}
    for L in SIZES:
        vals = [r for c in CHAINS for r in grouped[L,c]]
        mass_key = "one_with_bypass"
        total = sum(r[mass_key] for r in vals)
        results[L] = {
            "normalized": {k: jack((L,),lambda g: ratio(g,L,k))
                           for k in ("known","reported_path","four","one_with_bypass")},
            "mean_keys": jack((L,),lambda g: get(g,L,"keys")),
            "dense_frames": sum(r["dense"] for r in vals),
            "known_share": jack((L,),lambda g: get(g,L,"known")/get(g,L,mass_key)),
            "heaviest_chain_share": max(sum(r[mass_key] for r in grouped[L,c]) for c in CHAINS)/total,
            "heaviest_frame_share": max(r[mass_key] for r in vals)/total,
        }
    contrasts = {}
    for lo, hi in ((64,128),(128,256),(64,256)):
        contrasts[f"{lo}_{hi}"] = {
            k: jack((lo,hi),lambda g: ratio(g,hi,k)/ratio(g,lo,k))
            for k in ("known","reported_path","four","one_with_bypass")
        }
    products = {mode: jack((16,64,256),lambda g: rank_ratio(g,64,cal)*rank_ratio(g,256,cal))
                for mode,cal in (("raw",False),("calibrated",True))}
    return {"sizes": results, "normalized_contrasts": contrasts, "rank_five_mass_floor_products": products}


if __name__ == "__main__":
    (HERE / "contact-mass-result.json").write_text(json.dumps(summarize(), indent=2) + "\n")

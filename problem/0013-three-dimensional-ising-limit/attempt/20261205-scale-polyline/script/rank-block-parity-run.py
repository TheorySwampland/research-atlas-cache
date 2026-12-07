# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read anchored dyadic parity certificates and exact rank deficits on native ES graphs."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-block-parity"
FORMAT = "rank-block-parity/1"
PATH_RUN = runpy.run_path(str(HERE / "rank-window-path-run.py"))
WIDTHS = (2,4,8,16)
PREFIX = ("native_x", "corner_sites", "raw_bond_rank", "native_rank", "open_color_bonds")
BLOCK = ("certificate_x", "occupied_blocks", "missing_u", "anchored_rank", "synchronized", "same_source_value")
FIELDS = (*PREFIX, *(f"width_{b}_{name}" for b in WIDTHS for name in BLOCK))
IDX = {name: i for i,name in enumerate(FIELDS)}
SEED_ORDER = ("native_0", "native_1", "native_2", "native_3", "ES_bond")


def build():
    sources = (HERE / "rank-block-parity.cpp", HERE / "rank-glue.cpp")
    digest = sha256(b"".join(source.read_bytes() for source in sources)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-block-parity"
    if not binary.exists():
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(sources[0]), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary, digest


def chain(binary, side, i, burn, kept):
    seeds = [int.from_bytes(sha256(f"{FORMAT}:{side}:{i}:{role}".encode()).digest()[:8], "big")
             for role in range(len(SEED_ORDER))]
    path = binary.parent / f"L{side}-chain-{i:02d}-b{burn}-n{kept}.bin"
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(arg) for arg in (binary,side,burn,kept,int(i == 0),pending,*seeds)],check=True)
        pending.replace(path)
    data = np.fromfile(path,dtype="=f8").reshape(kept,len(FIELDS))
    if not np.isfinite(data).all() or np.any(data[:,IDX["native_x"]] < 0):
        raise ValueError(f"invalid native graph sample {path}")
    native = data[:,IDX["native_x"]]
    native_rank = data[:,IDX["native_rank"]]
    last_x, last_u = np.zeros(kept), native_rank
    for b in (width for width in WIDTHS if width <= side):
        x, blocks, u, anchored_rank, synced, same_value = (data[:,IDX[f"width_{b}_{name}"]] for name in BLOCK)
        if (np.any(x < last_x-1e-12) or np.any(x > native+1e-12) or np.any(u > last_u) or np.any(u < 0)
                or np.any(u > np.maximum(blocks-1,0)) or np.any(native_rank-anchored_rank != u)
                or np.any(synced != (u == 0)) or np.any(same_value != (np.abs(x-native) <= 1e-12))):
            raise ValueError(f"invalid width-{b} source certificate {path}")
        last_x, last_u = x,u
    if not np.array_equal(last_x,native) or np.any(last_u != 0):
        raise ValueError(f"one-block identity failed {path}")
    return data, {"path": str(path.relative_to(OUTPUT)), "seeds": seeds}


def chain_mean(data, side):
    native = data[:,IDX["native_x"]]
    positive = native > 0
    conditional = [positive.mean()]
    for b in (width for width in WIDTHS if width <= side):
        x,_,u,_,synced,same = (data[:,IDX[f"width_{b}_{name}"]] for name in BLOCK)
        unsynced = 1-synced
        conditional += [(native*synced).mean(), (native*u).mean(), (x*unsynced).mean(),
                        (native*unsynced).mean(), (positive*synced).mean(), (native*same).mean()]
    return np.r_[data.mean(axis=0),conditional]


def ratio(a, b):
    return a/b if b else np.nan


def statistic(values, audit, side):
    v = audit[7]
    scale = 4/v**2
    native = values[IDX["native_x"]]
    positive = values[len(FIELDS)]
    report = {
        "native_mean_x": native,
        "native_K_over_V_squared": scale*native,
        "independent_original_spin_K_over_V_squared": (3*audit[:6].mean()**2-audit[6])/v**2,
        "native_window_variance": v,
        "native_source_positive_probability": positive,
        "mean_corner_sites": values[IDX["corner_sites"]],
        "mean_open_color_bonds": values[IDX["open_color_bonds"]],
        "mean_raw_bond_rank": values[IDX["raw_bond_rank"]],
        "mean_native_rank": values[IDX["native_rank"]],
    }
    for j,b in enumerate(width for width in WIDTHS if width <= side):
        x,blocks,u,rank,synced,same = (values[IDX[f"width_{b}_{name}"]] for name in BLOCK)
        i = len(FIELDS)+1+6*j
        source_sync, source_u, trapped, available, positive_sync, source_same = values[i:i+6]
        group = {
            "mean_anchored_certificate_x": x,
            "normalized_native_graph_source_certificate": scale*x,
            "paired_loss_in_normalized_native_graph_source_certificate": scale*(native-x),
            "retained_native_weight_source_fraction": ratio(x,native),
            "native_weighted_retention_when_unsynchronized": ratio(trapped,available),
            "all_block_charges_synchronized_probability": synced,
            "all_block_charges_synchronized_given_positive_native_read": ratio(positive_sync,positive),
            "native_source_weighted_all_charges_synchronized_fraction": ratio(source_sync,native),
            "complete_source_value_preserved_probability": same,
            "native_source_weighted_complete_source_value_preserved_fraction": ratio(source_same,native),
            "mean_missing_u": u,
            "native_source_weighted_mean_missing_u": ratio(source_u,native),
            "mean_occupied_blocks": blocks,
            "mean_anchored_rank": rank,
        }
        report.update({f"width_{b}_{name}": item for name,item in group.items()})
    return report


def finite(value):
    if isinstance(value,dict):
        return {name: finite(item) for name,item in value.items()}
    if isinstance(value,(float,np.floating)):
        return float(value) if np.isfinite(value) else None
    return value


def support(weights):
    return {"positive": int(np.count_nonzero(weights)),
            "weight_ESS_before_chain_correction": float(weights.sum()**2/(weights@weights)) if weights.any() else 0}


def summarize(side, jobs, burn):
    audit, audit_paths = PATH_RUN["native_audit"](side)
    rows, inputs = zip(*jobs)
    means = np.stack([chain_mean(data,side) for data in rows])
    all_rows = np.concatenate(rows)
    native = all_rows[:,IDX["native_x"]]
    by_width = {}
    for b in (width for width in WIDTHS if width <= side):
        x = all_rows[:,IDX[f"width_{b}_certificate_x"]]
        u = all_rows[:,IDX[f"width_{b}_missing_u"]].astype(int)
        value,count = np.unique(u,return_counts=True)
        by_width[b] = {
            "u_distribution_counts": {str(a): int(n) for a,n in zip(value,count)},
            "u_median": float(np.median(u)),
            "source_certificate_support": support(x),
            "paired_source_loss_support": support(np.maximum(0,native-x)),
        }
    function = lambda row, norm: statistic(row,norm,side)
    return {
        "L": side, "burn": burn, "chains": len(rows), "kept_per_chain": len(rows[0]), "raw": inputs,
        "native_audit_raw": audit_paths,
        "native_source_support": support(native),
        "by_width": by_width,
        "estimates": finite(PATH_RUN["jackknife"](means,audit,function)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=(8,16), action="append")
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--kept", type=int, default=256)
    parser.add_argument("--burn", type=int, default=384)
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT / "rank-block-parity-result.json")
    options = parser.parse_args()
    sides = options.side or [8,16]
    if len(set(sides)) != len(sides) or options.chains < 2 or options.kept < 1 or options.burn < 0:
        parser.error("invalid chain budget")
    binary, digest = build()
    cases = {side: [None]*options.chains for side in sides}
    with ThreadPoolExecutor(max_workers=options.workers) as executor:
        pending = {executor.submit(chain,binary,side,i,options.burn,options.kept): (side,i)
                   for i in range(options.chains) for side in sides}
        for task in as_completed(pending):
            side,i = pending[task]
            cases[side][i] = task.result()
            print(f"L{side} block parity chain {i:02d} complete",flush=True)
    report = {
        "format": FORMAT, "source_digest": digest, "beta": 0.221654626, "boundary": "three-dimensional torus",
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64", "fields": FIELDS, "seed_order": SEED_ORDER},
        "law": "Four original native Ising replica chains and one product Edwards–Sokal bond draw given their transformed spins. Both the full source witness and every block certificate use the same native amplitudes and occupied-color graph.",
        "certificate": "Contract raw physical rows with a same-color DSU. At each corner let gamma_z contain its four cluster coordinates. At width b impose all even differences within each occupied dyadic block and one native corner row anchored at the lexicographically first actual corner. The exact positive four-window read tests each charge against this anchored physical subspace with the original masses and all 24 assignments. This is a source certificate read on native graphs and carries no separately normalized block-model marginal.",
        "rank": "Adjoin one auxiliary coordinate t_B per occupied block. Generate the augmented row space by gamma_z+t_B and by the anchor block's t_B. Its physical intersection is the anchored subspace, and the projection onto auxiliaries has full rank equal to the number of occupied blocks. Subtract this number from the augmented rank before computing the deficit u relative to the full native rank. Shared physical leaf pruning preserves every tested source event and accounts for its removed rank explicitly. u=0 iff all block-charge differences already vanish in the quotient by unanchored block-even relations, by the parity functional that evaluates every gamma_z to one.",
        "validation": "At each width, ranks and source reads satisfy the nested inequalities on every retained graph. At width L all source and rank values agree with the native ones exactly. On the first three graphs of the first chain for each size, compare with independent direct within-block difference generators and with the original native contact kernel.",
        "uncertainty": "The retention fraction pairs certificate and native witness before dividing chain means. Chain jackknife standard errors use whole independent chains. The independent original-spin variance audit enters only normalized statistics, with its own chain jackknife.",
        "cases": [summarize(side,cases[side],options.burn) for side in sides],
    }
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()

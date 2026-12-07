# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Replay the linear path's native-spin streams with ordinary FK moment estimators."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
LINEAR = runpy.run_path(str(HERE / "rank-window-path-linear-run.py"))
SIGNED = LINEAR["SIGNED"]
OUTPUT = SIGNED["OUTPUT"]
RAW = SIGNED["RAW"] / "native-audit"
FORMAT = "rank-window-path-native-audit/1"


def replay(task):
    binary,side,i,pair,first,second,burn,kept = task
    path = RAW / f"L{side}-replica-{i:02d}-pair-{pair}-{burn}-{kept}.bin"
    salt = int.from_bytes(sha256(f"{FORMAT}:{side}:{i}:{pair}".encode()).digest()[:8],"big")
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(a) for a in (binary,side,"torus",first,second,salt,burn,kept,pending)], check=True)
        pending.replace(path)
    raw = np.fromfile(path, dtype="<f8").reshape(kept,21)
    if not np.all(np.isfinite(raw)):
        raise ValueError(f"native replay produced nonfinite data in {path}")
    return raw[:,:8], {"path": str(path.relative_to(OUTPUT)), "seeds": [first,second,salt]}


def tau_positive_pairs(rows):
    centered = rows-rows.mean()
    gamma = [(centered[:, :-k]*centered[:, k:]).mean() if k else (centered**2).mean()
             for k in range(min(128,rows.shape[1]//4))]
    tau = -1.0
    for a,b in zip(gamma[::2],gamma[1::2]):
        if a+b <= 0:
            break
        tau += 2*(a+b)/gamma[0]
    return tau, gamma[1]/gamma[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extra", type=int, default=4096)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--output", type=Path, default=OUTPUT / "rank-window-path-native-audit.json")
    options = parser.parse_args()
    if options.extra < 1 or options.workers < 1:
        parser.error("positive extension and worker count required")
    RAW.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((OUTPUT / "rank-window-path-linear-result.json").read_text())
    case = next(c for c in manifest["cases"] if c["side"] == 16)
    marked = case.get("arms", {}).get("window", case)
    auditing = runpy.run_path(str(HERE / "overlap-domain-run.py"))
    binary,digest = auditing["build"]()
    burn,kept = case["burn"],case["kept"]
    tasks = [(binary,16,i,pair,*entry["seeds"][2*pair:2*pair+2],burn,kept+options.extra)
             for i,entry in enumerate(marked["raw"]) for pair in (0,1)]
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        runs = list(pool.map(replay,tasks))
    rows = np.stack([(runs[i][0]+runs[i+1][0])/2 for i in range(0,len(runs),2)])
    replay_files = [meta for _,meta in runs]
    original = np.stack([np.fromfile(OUTPUT / entry["path"],dtype="=f8").reshape(kept,len(LINEAR["FIELDS"]))
                         for entry in marked["raw"]])
    native = original[:,:,LINEAR["IDX"]["native_x"]]
    fp = LINEAR["IDX"]["end_x"]
    st = LINEAR["IDX"]["start_x"]
    diagnostics = (slice(0,kept), slice(0,kept//2), slice(kept//2,kept), slice(kept,None))
    matched = [np.concatenate([rows[:,region].mean(axis=1),
                               np.c_[native[:,region].mean(axis=1),original[:,region,st].mean(axis=1),
                                     original[:,region,fp].mean(axis=1)]],axis=1)
               for region in diagnostics[:-1]]
    reference = SIGNED["native_audit"](16)[0]

    def statistic(values, audit):
        k = 3*values[:6].mean()**2-values[6]
        scale = 1/audit[7]**2
        report = {"FK_K_over_original_V_squared": k*scale, "matched_FK_window_variance": values[7],
                  "archived_FK_window_variance": audit[7],
                  "archived_FK_K_over_original_V_squared": (3*audit[:6].mean()**2-audit[6])*scale}
        report["matched_minus_archived_FK_K_over_original_V_squared"] = report["FK_K_over_original_V_squared"]-report["archived_FK_K_over_original_V_squared"]
        if len(values) > 8:
            report.update({"colored_ES_K_over_original_V_squared": 4*values[8]*scale,
                           "colored_ES_minus_same_native_FK_over_original_V_squared": (4*values[8]-k)*scale,
                           "paired_relative_linear_gain": (values[10]-values[9])/values[9]})
        return report

    matched.append(rows[:,diagnostics[-1]].mean(axis=1))
    tau,lag_one = tau_positive_pairs(native)
    es_chain = native.mean(axis=1)
    gain_chain = (original[:,:,fp]-original[:,:,st]).mean(axis=1)
    result = {"format": FORMAT, "native_FK_source_digest": digest, "L": 16, "boundary": "torus",
              "same_window_check": "Both samplers use centers (0,3,5,6) in units of half the torus shifted by L/4, coordinate-wise periodic distances, product smooth bump supported at distance < L/6 in each axis, per-window unit sum, and beta=0.221654626. Both SW implementations draw the same threshold sequence modulo probability rounding at one uint53 tick, and have identical union-by-size ties and color assignment order.",
              "burn": burn, "original_kept": kept, "extended_kept_after_original": options.extra,
              "replay_raw": replay_files,
              "estimates": {name:SIGNED["jackknife"](block,reference,statistic) for name,block in
                            zip(("matching_window_run","matching_first_half","matching_second_half","later_FK_replay"),matched)},
              "colored_ES_witness_lag_one": lag_one, "colored_ES_witness_pooled_integrated_autocorrelation_time": tau,
              "correlation_between_native_ES_and_linear_gain_chain_means": float(np.corrcoef(es_chain,gain_chain)[0,1])}
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()

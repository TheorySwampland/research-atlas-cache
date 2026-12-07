# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read the existing shell-distance kernel with p as the base threshold."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
DISTANCE = runpy.run_path(str(HERE/"height-shell-distance-run.py"))
HEAD, KEPT = (DISTANCE[key] for key in ("HEAD","KEPT"))
FIELDS = (*HEAD,*DISTANCE["FIELDS"][:6])


def replay(binary,folder,index,shell,distance,distance_columns):
    meta = json.loads((OUTPUT/shell["same_original_chain_and_seeds"]).read_text())["metadata"]
    seeds = tuple(shell[key] for key in ("archive_fine_coin_seed","archive_neutral_coin_seed",
                                        "archive_width16_coin_seed","shell_clock_seed"))
    stem = folder/f"L32-shell-p-distance-{index:02d}-n{KEPT}"
    data,audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    if not (data.is_file() and audit.is_file()):
        a,b = data.with_suffix(".bin.pending"),audit.with_suffix(".audit.pending")
        args = (binary,*meta["seeds"],meta["burn"],KEPT,meta["kept"]//16,*seeds,a,b,"--native-base")
        subprocess.run([str(arg) for arg in args],check=True)
        a.replace(data)
        b.replace(audit)
    sample = np.fromfile(data,dtype="=f8").reshape(KEPT,len(FIELDS))
    old = np.fromfile(OUTPUT/distance["data"],dtype="=f8").reshape(KEPT,len(distance_columns))
    W,d,earlier = (sample[:,FIELDS.index(key)] if key!="earlier" else old[:,distance_columns.index("D")]
                   for key in ("W","D","earlier"))
    native = sample[:,FIELDS.index("native_hit")]>0
    strong = sample[:,FIELDS.index("strong_hit")]>0
    if (not np.array_equal(sample[:,:len(HEAD)],old[:,:len(HEAD)]) or
            audit.read_bytes()!=(OUTPUT/distance["audit"]).read_bytes() or
            not np.array_equal(strong,old[:,distance_columns.index("strong_hit")]>0) or
            not np.array_equal(d==0,native) or not np.array_equal(d>=0,strong) or np.any(d>earlier)):
        raise ValueError(f"original p graph or strong shell group mismatch at {data}")
    print(f"L32 shell p-distance {index:02d} verified",flush=True)
    return W,d,earlier,strong&~native,{"data":str(data.relative_to(OUTPUT)),"audit":str(audit.relative_to(OUTPUT)),
                                       "original_u_distance_reference":distance["data"]}


def measure(rows):
    weights,distance,earlier,selected = (np.concatenate([row[j] for row in rows]) for j in range(4))
    weight = weights*selected
    den = weight.sum()
    hist = np.bincount((distance[selected]).astype(int),weights=weight[selected])
    cdf = np.cumsum(hist)
    return {
        "fraction_of_original_weight":den/weights.sum(),"mean_D_p":weight@distance/den,
        "u_distance_minus_D_p_paired_mean":weight@(earlier-distance)/den,
        **{f"D_p_at_most_{k}":weight@(distance<=k)/den for k in (1,2,3,4,8,16)},
        **{f"D_p_q{int(q*100)}":np.searchsorted(cdf,q*cdf[-1]) for q in (.1,.25,.5,.75,.9,.95,.99)},
    }


def main():
    shell,old = (json.loads((OUTPUT/name).read_text()) for name in
                 ("height-neutral-shell-result.json","height-shell-distance-result.json"))
    binary,digest = DISTANCE["build"](shell)
    folder = OUTPUT/"raw"/"height-core-spacing"/digest
    folder.mkdir(parents=True,exist_ok=True)
    start = monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        tasks = [workers.submit(replay,binary,folder,i,s,d,old["raw_binary_layout"]["columns"])
                 for i,(s,d) in enumerate(zip(shell["raw"],old["raw"],strict=True))]
        rows = [task.result() for task in tasks]
    point = measure(rows)
    deleted = np.array([tuple(measure(rows[:i]+rows[i+1:]).values()) for i in range(len(rows))])
    errors = np.sqrt((len(rows)-1)*deleted.var(axis=0))
    support = DISTANCE["SHELL"]["ARCHIVE"]["support"](np.concatenate([row[0]*row[3] for row in rows]))
    result = {
        "format":"height-core-spacing-shell-p-distance/1","source_digest":digest,"L":32,
        "retained_per_chain":KEPT,"original_chains":len(rows),"wall_seconds":monotonic()-start,"workers":2,
        "base_and_strong_thresholds":{"base":old["rates"]["native"],"strong":old["rates"]["strong"]},
        "definition":"D_p counts distinct added physical edges along a shortest source path after contracting the complete native p graph, with all remaining allowed edges drawn from the same two neutral shell cohorts up to .99. Report distances conditional on native p disconnection and strong connection. Use the same native masks, clocks, and weight as the previous split.",
        "estimates":{key:{"value":float(value),"chain_se":float(err)}
                     for (key,value),err in zip(point.items(),errors)},"stratum_weight_and_ESS":support,
        "raw":[row[-1] for row in rows],"verified_earlier_p_and_strong_rows":len(rows)*KEPT,
        "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":FIELDS,
                             "column_note":"u_hit denotes a connection at the current base p and D denotes D_p."},
    }
    dest = OUTPUT/"height-core-spacing-shell-p-distance-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()

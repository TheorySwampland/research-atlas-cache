# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Transfer surface transition tables without observing the larger box's surface labels."""

import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
model = runpy.run_path(str(HERE/"seam-tree-calibration.py"))
tree = model["tree"]


def magnetic_variances(side):
    moments = []
    for i in range(4):
        # Only terminal magnetizations are loaded at the target size.
        with np.load(tree["RAW"]/f"tree-{side}-{i}.npz") as data:
            sums = tree["spin_sums"](data["leaves"])
            moments.append(np.einsum("ij,ij->i",sums,sums,dtype=float) / sums.shape[1])
    return np.array(moments)


def transfer(source, target_v):
    labels = np.concatenate([x for x,_ in source])
    labels = tree["encode"](labels,tree["scale_report"](labels),(17,),equal_steps=True)
    x = tree["spin_sums"](np.concatenate([a for _,a in source]))
    v = np.einsum("ij,ij->i",x,x,dtype=float)/x.shape[1]
    v[0]=1.
    x = x * np.sqrt((target_v/target_v[1])/v)[:,None]
    return model["propagate"](labels,x,"variance",bins=17)


def run(side):
    source=[tree["source"](side,i) for i in range(4)]
    tv=magnetic_variances(2*side)
    point=transfer(source,tv.mean(axis=0))
    source_leaves=[transfer(source[:i]+source[i+1:],tv.mean(axis=0)) for i in range(4)]
    target_leaves=[transfer(source,np.delete(tv,i,axis=0).mean(axis=0)) for i in range(4)]
    se={k: np.sqrt(3*(np.var([v[k] for v in source_leaves])+np.var([v[k] for v in target_leaves])))
        for k in point}
    print(side,point["r"],se["r"],point["D"],flush=True)
    return {"source":side,"target":2*side,"prediction":point,"chain_se":se}


if __name__=="__main__":
    record={"method":"Use all label triples and conditional leaf laws from the smaller free cube. "
                     "Carry the resulting model forward at each of the nine splits. At the larger size read "
                     "only ordinary zero-field variances at the corresponding positions to set local "
                     "magnetic units and recalibrate the 511 interactions.",
            "predictions":[]}
    for side in (16,32,64):
        record["predictions"].append(run(side))
        (HERE.parent/"output"/"seam-table-transfer-result.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")

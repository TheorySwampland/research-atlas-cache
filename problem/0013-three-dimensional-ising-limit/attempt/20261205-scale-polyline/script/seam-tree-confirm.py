# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Predict the original free-box magnetic response with a frozen, variance-only tree rule."""

import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
calibration = runpy.run_path(str(HERE/"seam-tree-calibration.py"))
tree = calibration["tree"]
RAW = tree["RAW"]


def predict(samples):
    raw = np.concatenate([r for r,_ in samples])
    spins = tree["spin_sums"](np.concatenate([s for _,s in samples]))
    labels = tree["encode"](raw,tree["scale_report"](raw),(17,),True)
    fit = calibration["propagate"](labels,spins,"variance",bins=17)
    fit["variance_total_spins"] = np.mean(spins[1].astype(float)**2)
    return fit


def native(samples, unit=None):
    a = np.concatenate(samples).astype(float)
    variance = (a*a).sum(axis=1).mean()
    if unit is None:
        unit = np.sqrt(variance)
    a /= unit
    v = variance / unit**2
    z1 = np.cosh(a).prod(axis=1).mean()
    weight = np.cosh(2*a).prod(axis=1)
    z2 = weight.mean()
    r = np.average((a*np.tanh(2*a)).sum(axis=1),weights=weight) / (2*v)
    return {"variance_total_spins":variance, "D":4*np.log(z1)-np.log(z2),"r":r,
            "normalized_source_strength":2*np.sqrt(v)}


def errors(point, omitted):
    return {key: np.sqrt(len(omitted)-1)*np.std([v[key] for v in omitted]) for key in point}


def fit_side(side):
    trained = [tree["source"](side,i) for i in range(4)]
    fit = predict(trained)
    fit_se = errors(fit, [predict(trained[:i]+trained[i+1:]) for i in range(4)])
    return fit, fit_se


def run(side):
    fit, fit_se = fit_side(side)
    measured = []
    for i in range(4):
        with np.load(RAW/f"total-{side}-{i}.npz") as f:
            meta = json.loads(f["metadata"].item())
            assert (meta["side"],meta["replica"],meta["beta"],meta["format"])==(side,i,.221654626,"split-seam-total-orbit/1")
            measured.append(f["mass"])
    bare = native(measured)
    bare_se = errors(bare, [native(measured[:i]+measured[i+1:]) for i in range(4)])
    bare_at_frozen_field = native(measured,np.sqrt(fit["variance_total_spins"]))
    diff = {k: [fit[k]-bare[k], np.hypot(fit_se[k],bare_se[k])] for k in ("r","D")}
    print(side, fit["r"], bare["r"], diff, flush=True)
    return {"L":side,"fit":fit,"fit_se":fit_se,"native":bare,"native_se":bare_se,
            "fit_minus_native":diff,"native_at_frozen_physical_field":bare_at_frozen_field}


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--sides",type=int,nargs="+",default=[16,32,64,128])
    args=parser.parse_args()
    for size in args.sides:
        record=run(size)
        (RAW/f"confirm-{size}.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    default=(16,32,64,128)
    if all((RAW/f"confirm-{size}.json").exists() for size in default):
        result={"beta":.221654626,"boundary":"free","depth":9,"leaf_count":512,
                "rule":"Seventeen equally spaced levels from -4 to +4 surface SD, saturating in the tails. "
                       "At each of the 511 joins refit one interaction on the two child labels, evaluated on "
                       "the actually inherited conditional first and second moments. Match the local native "
                       "zero-field variance. No parent magnetic fourth or finite-field value enters the rule.",
                "comparison":"Four training chains fit bins, variance and transitions. Four new independent "
                             "FK chains measure the native response. Each central r is at twice inverse own SD. "
                             "Paired fit and native differences have independent-group one-chain jackknife SE. "
                             "The common physical-field native check uses the frozen training SD. Rules were "
                             "selected in earlier finite 16,32,64 pilots. Size 128 was excluded from selection.",
                "records":[json.loads((RAW/f"confirm-{size}.json").read_text()) for size in default]}
        (HERE.parent/"output"/"seam-tree-confirm-result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")

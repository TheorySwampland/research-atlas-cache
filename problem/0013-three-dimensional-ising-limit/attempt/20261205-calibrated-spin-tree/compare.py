# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy","scipy"]
# ///
"""Evaluate the two return bounds using independent whole-chain replicas."""
import json
import math
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.stats import t as student

BASE = Path(__file__).resolve().parent


def read(path):
    return json.loads((BASE/path).read_text())


def ordinary(file, radius):
    return {r["profile"]:r for r in read(file) if r["R"]==radius}


def as_columns(row, *names):
    return np.array([[c["mean"][name] for name in names] for c in row["replicas"]])


def wired(file):
    return {name:np.array([r["m"] for r in profile["chains"]])
            for name,profile in read(file)["profiles"].items()}


def square_unbiased(values):
    n = len(values)
    return (values.sum()**2 - values @ values)/(n*(n-1))


def four_arms(values):
    return np.mean([math.prod(group) for group in combinations(values,4)])


def estimate(groups, one, all_rooms):
    c = groups[0][:,0].mean()
    v = groups[0][:,1].mean()
    m2 = square_unbiased(groups[1])
    result = {"native_pair":c,"native_variance":v,"m_squared":m2,
              "x":m2/c,"wired_four_over_native_variance_squared":2*four_arms(groups[1])/v**2}
    index = 2
    if all_rooms:
        cg = groups[index].mean()
        result["y_all"] = cg/c
        result["all_return_signed_over_native_pair_squared"] = 3*(cg/c)**2-four_arms(groups[1])/c**2
        index += 1
    if one:
        c1 = groups[index].mean()
        y = c1/c
    else:
        c1,y = c,1.0
    result["c_one"] = c1
    result["y_one"] = y
    result["mixed_y_cubed_over_x"] = y**3/(m2/c)
    result["mixed_return_over_native_variance_squared"] = 1.5*(c1**3/m2)/v**2
    return result


def jackknife(groups, one, all_rooms):
    value = estimate(groups, one, all_rooms)
    contributions = []
    for i,g in enumerate(groups):
        dropped = np.array([list(estimate(groups[:i]+[np.delete(g,j,axis=0)]+groups[i+1:],
                                          one,all_rooms).values()) for j in range(len(g))])
        contributions.append((len(g)-1)/len(g)*np.sum((dropped-dropped.mean(axis=0))**2,axis=0))
    variance = np.sum(contributions,axis=0)
    denom = sum(s*s/(len(g)-1) for s,g in zip(contributions,groups))
    df = np.divide(variance**2,denom,out=np.full_like(variance,1e6),where=denom>0)
    half = student.ppf(.975,df)*np.sqrt(variance)
    return {k:{"estimate":float(v),"se":float(se),"ci95":[float(v-e),float(v+e)]}
            for (k,v),se,e in zip(value.items(),np.sqrt(variance),half)}


def main():
    out = {}
    for R in (4,8,16):
        native = read("graded-native-R16.json")[0] if R==16 else ordinary("ordinary-native.json",R)["native"]
        rows = {"graded":ordinary(f"graded-one-R{R}.json",R)["graded"]}
        hard = wired(f"raw/wired/graded-validation-R{R}.json")
        all_soft = {}
        if R<16:
            hard.update(wired(f"raw/wired/validation-R{R}.json"))
            hard.update(wired(f"raw/wired/secondary-R{R}.json"))
            rows.update(ordinary(f"ordinary-one-R{R}.json",R))
            rank = read(f"raw/ranked/summary-R{R}.json")
            hard.update(wired(rank["wired_source"]))
            rows["ranked"] = ordinary(rank["ordinary_source"],R)["supply_ranked_v1"]
            all_soft = ordinary(f"ordinary-soft-R{R}.json",R)
        report = {}
        for name,m in hard.items():
            if name=="all_closed":
                continue
            g = [as_columns(native,"C","V"),m]
            if name in all_soft:
                g.append(as_columns(all_soft[name],"C"))
            if name in rows:
                g.append(as_columns(rows[name],"C1"))
            report[name] = jackknife(g,name in rows,name in all_soft)
        out[str(R)] = report
    (BASE/"comparison.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    main()

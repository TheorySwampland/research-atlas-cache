# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Tune each real-seam coarse transition using zero-field magnetic readings."""

import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
tree = runpy.run_path(str(HERE/"seam-tree.py"))
WIDTHS = (17,3)
BINS = int(np.prod(WIDTHS))


def accumulate(ids, weights, n):
    return np.bincount(ids, weights=weights, minlength=n)


def condition(ids, w, count, values):
    return np.column_stack([accumulate(ids, w * col, len(count)) / np.maximum(count, 1e-250)
                            for col in values.T])


def leaf_table(ids, spins, bins):
    ids = np.r_[ids,bins-1-ids]
    x = np.r_[spins,-spins]
    e1 = np.exp(x)
    values = np.column_stack((x,x*x,e1,e1*e1,x*e1*e1))
    return condition(ids, np.ones(len(x)), np.bincount(ids,minlength=bins), values)


def join_table(ids, left_ids, right_ids, left, right, physical, mode, root, bins):
    ids = ids if not root else np.full(len(ids), bins//2, dtype=int)
    code = (ids.astype(np.int32)*bins+left_ids)*bins+right_ids
    distinct, counts = np.unique(np.r_[code, bins**3-1-code],return_counts=True)
    parent = distinct//(bins**2)
    l, r = left[(distinct//bins)%bins].T, right[distinct%bins].T
    values = np.column_stack((l[0]+r[0],l[1]+r[1]+2*l[0]*r[0],l[2]*r[2],l[3]*r[3],
                              l[4]*r[3]+l[3]*r[4]))
    native_v = (physical**2).mean()
    if native_v <= 0:
        raise ValueError("zero spin variance in real block")
    count = np.bincount(parent,weights=counts,minlength=bins)
    prob = count / count.sum()
    score = np.array((values[:,1]/native_v,)).T
    target = np.array([1.])
    if mode=="variance_and_boundary" and not root:
        # Native mean of the block given its observed face label, in local standard-deviation units.
        # This uses one spin sum per observation, with no higher magnetic moment in the target.
        x = physical/np.sqrt(native_v)
        signs = np.r_[ids,bins-1-ids]
        native_mean = accumulate(signs,np.r_[x,-x],bins)/np.maximum(count,1)
        score = np.column_stack((score,native_mean[parent]*values[:,0]/np.sqrt(native_v)))
        target = np.append(target,prob@(native_mean**2))
    def at(a, with_gradient=False):
        z = score @ a
        top = np.full(bins,-np.inf)
        np.maximum.at(top,parent,z)
        weights = counts*np.exp(z-top[parent])
        norm = accumulate(parent,weights,bins)
        denom = np.maximum(norm,1e-250)
        if with_gradient:
            active = count>0
            log_ratio = top[active] + np.log(denom[active]/count[active])
            mean = (prob[parent]*weights/denom[parent])@score
            return prob[active]@log_ratio - a@target, mean-target
        return condition(parent,weights,norm,values)
    alpha = np.zeros(len(target))
    if mode != "untuned":
        solution = minimize(lambda a: at(a,True),alpha,jac=True,method="L-BFGS-B",
                            bounds=[(-4.,4.)]*len(alpha),options={"ftol":1e-13,"gtol":1e-8})
        alpha = solution.x
    table = at(alpha)
    _, error = at(alpha, True)
    return table, (float(np.max(np.abs(error))), float(np.max(np.abs(alpha))))


def propagate(labels, spins, mode, depth=9, bins=BINS):
    scale = np.sqrt(np.mean(spins[1].astype(float)**2))
    count = 2**depth
    tables = {}
    fit = []
    for i in range(2*count-1,count-1,-1):
        tables[i] = leaf_table(labels[i], spins[i]/scale, bins)
    for i in range(count-1,0,-1):
        tables[i], audit = join_table(labels[i],labels[2*i],labels[2*i+1],tables.pop(2*i),
                                      tables.pop(2*i+1),spins[i]/scale,mode,i==1,bins)
        fit.append(audit)
    _,v,z1,z2,m2 = tables[1][bins//2]
    fit = np.asarray(fit)
    return {"D":4*np.log(z1)-np.log(z2),"r":m2/(2*z2),"variance":v,
            "max_moment_error":fit[:,0].max(),"capped":np.mean(fit[:,1]>3.999),
            "max_abs_parameter":fit[:,1].max()}


def experiment(side):
    cal=[tree["source"](side,i)[0] for i in range(4)]
    unit=tree["scale_report"](np.concatenate(cal))
    del cal
    val=[tree["source"](side,i) for i in range(4,8)]
    per=len(val[0][0])
    labels=tree["encode"](np.concatenate([c[0] for c in val]),unit,WIDTHS)
    spins=tree["spin_sums"](np.concatenate([c[1] for c in val]))
    del val
    def comparison(l,x):
        y=x[1]/np.sqrt(np.mean(x[1].astype(float)**2))
        z2=np.cosh(2*y).mean()
        output={"native":{"D":4*np.log(np.cosh(y).mean())-np.log(z2),"r":np.mean(y*np.sinh(2*y))/(2*z2)}}
        for mode in ("untuned","variance","variance_and_boundary"):
            output[mode]=propagate(l,x,mode)
            for key in ("D","r"):
                output[mode][key+"_minus_native"]=output[mode][key]-output["native"][key]
        return output
    point=comparison(labels,spins)
    print("central",side,point,flush=True)
    leaves=[]
    for i in range(4):
        keep=np.r_[0:per*i,per*(i+1):4*per]
        leaves.append(comparison(np.ascontiguousarray(labels[:,keep]),np.ascontiguousarray(spins[:,keep])))
    result={}
    for mode,values in point.items():
        result[mode]={}
        for key,v in values.items():
            sample=[leaf[mode][key] for leaf in leaves]
            se=np.sqrt(3)*np.std(sample)
            result[mode][key]={"raw":v,"jackknife":4*v-3*np.mean(sample),"se":se}
    return result


if __name__=="__main__":
    output={"beta":.221654626,"bins":WIDTHS,"depth":9,
            "method":"Four training chains fix the boundary encoding. Four fresh chains estimate site-dependent "
                     "local transition tables and zero-field calibration targets. Leaves are real L/8 boxes. "
                     "Spin reversal is preserved exactly, normalized source strength is 2. Chain deletions "
                     "refit each interaction and the native variance unit.",
            "sizes":{}}
    for side in (16,32,64):
        output["sizes"][side]=experiment(side)
        (HERE.parent/"output"/"seam-tree-calibration-result.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n")

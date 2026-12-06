# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""One fixed lower function of 33 cluster masses, trained at L=64."""
import json
from pathlib import Path
import runpy

import numpy as np

HERE=Path(__file__).resolve().parent
rank=runpy.run_path(str(HERE/"fk-contact-rank.py"))
Ranked=rank["Ranked"]


def features(group):
    unit=np.sqrt(np.mean([c.variance for c in group]))
    return np.concatenate([c.features(unit,32) for c in group]).T


def score(data,p):
    u,f,s,w,b=data
    q=-np.expm1(-8*b)
    z=np.minimum(q,p["cap"])
    linear=b*b+6*np.maximum(u-p["center"],0)
    alpha,gamma=p["alpha"],p["gamma"]
    quad=alpha-3*z*z
    assert quad.min()>0
    return (f-3*(u-p["center"])**2-alpha*(1+2*w/3-s*s)-gamma*(1-s)
            -np.maximum(z*linear-alpha*(2*s-2*b*b/3)-gamma,0)**2/(4*quad)
            -((q-z)*linear)**2/(4*p["epsilon1"])-9*(q*q-z*z)**2/(4*p["epsilon2"])
            -3*p["epsilon1"]-105*p["epsilon2"])


def train(data):
    u,f,s,w,b=data
    center=round(float(u.mean()),3)
    q=-np.expm1(-8*b)
    linear=b*b+6*np.maximum(u-center,0)
    best=-np.inf
    for factor in (1.,1.25,1.5,2.):
        cap=round(min(1.,factor*q.mean()),3)
        z=np.minimum(q,cap)
        e1=round(max(.001,np.sqrt(np.mean(((q-z)*linear)**2)/12)),6)
        e2=round(max(.00005,1.5*np.sqrt(np.mean((q*q-z*z)**2)/105)),6)
        for slack in (.1,.5,2.,8.):
            alpha=round(3*cap**2*(1+slack),3)
            quad=alpha-3*z*z
            v=z*linear-alpha*(2*s-(2/3)*b*b)
            order=np.argsort(v)[::-1]
            ordered=v[order]
            weight=.5/quad[order]
            threshold=(np.cumsum(weight*ordered)-len(v)*(1-s.mean()))/np.cumsum(weight)
            index=np.flatnonzero(threshold>=np.r_[ordered[1:],-np.inf])[0]
            gamma=round(float(threshold[index]),3)
            p=dict(center=center,cap=cap,alpha=alpha,gamma=gamma,epsilon1=e1,epsilon2=e2)
            val=score(data,p).mean()
            if val>best:
                best=val
                best_params=p
    return best_params


def main():
    training=[Ranked(64,i,"free",(32,)) for i in range(4)]
    p=train(features(training))
    print("frozen",p,flush=True)
    out=[]
    for source in ("free","hierarchy-free"):
        for side in (16,32,64,128):
            group=training if source=="free" and side==64 else [Ranked(side,i,source,(32,)) for i in range(4)]
            val=score(features(group),p).mean()
            loo=[score(features(group[:i]+group[i+1:]),p).mean() for i in range(4)]
            se=np.sqrt(3)*np.std(loo)
            out.append({"sample":source,"L":side,"lower_function_mean":val,"chain_se":se})
            print(source,side,round(val,5),round(se,5),flush=True)
    (HERE.parent/"output"/"fk-contact-frozen-result.json").write_text(json.dumps({"ranked_inputs":33,"poisson_rate":8,
        "frozen_on":"first four free L=64 chains only; both sets reuse exactly the same constants",
        "parameters":p,"error":"four independent chains; delete one and recompute the original spin SD; conditional on the frozen constants",
        "records":out},indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()

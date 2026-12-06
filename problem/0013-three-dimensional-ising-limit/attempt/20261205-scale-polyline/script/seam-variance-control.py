# /// script
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Hold the root variance fixed after the quadratic correction on the reverse seam."""

import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent


def weights(x):
    w=np.exp(x-np.max(x))
    return w/w.sum()


def fit(logw,z):
    target=z.mean()
    def avg(b):
        return float(weights(logw+b*z) @ z)
    lo,hi=-1.,1.
    while avg(lo)>target:
        lo*=2
    while avg(hi)<target:
        hi*=2
    for _ in range(48):
        mid=(lo+hi)/2
        if avg(mid)<target: lo=mid
        else: hi=mid
    return (lo+hi)/2


def main():
    base=json.loads((HERE.parent/"output"/"seam-counterterm-result.json").read_text())
    out=[]
    for size in base["size"]:
        raw=[]
        for j in range(8):
            paths=sorted((HERE.parent/"output"/"raw/seam-counterterm").glob(f"{size['raw_prefix']}-{j:02d}-??-512.bin"))
            raw.append(np.concatenate([np.fromfile(p,dtype="=f8").reshape(-1,10) for p in paths]))
        raw=np.stack(raw)
        assert raw.shape==(size["replicas"],size["draws_per_replica"],10)
        unit=size["native_V"]["estimate"]**2
        exact_root=size["exact_H"]["root_mean_square"]
        for i,t in enumerate((.25,.5,1.)):
            def estimate(groups):
                train=np.concatenate([raw[j] for j in groups if j<4])
                test=np.concatenate([raw[j] for j in groups if j>=4])
                lt=train[:,3+i]-t*t/2*train[:,2]
                b=fit(lt,train[:,6]/exact_root)
                lw=test[:,3+i]-t*t/2*test[:,2]+b*test[:,6]/exact_root
                w=weights(lw)
                c,f=w@test[:,0],w@test[:,1]
                c0,f0=test[:,:2].mean(axis=0)
                return np.array([b,((3*c*c-f)-(3*c0*c0-f0))/unit,c/c0,
                                 (w@test[:,6])/exact_root,1/(w@w),w.max()])
            all_groups=list(range(8))
            center=estimate(all_groups)
            var=np.zeros(len(center))
            for stratum in (range(4),range(4,8)):
                jk=np.stack([estimate([k for k in all_groups if k!=j]) for j in stratum])
                var+=3*jk.var(axis=0)
            se=np.sqrt(var)
            passed=(center[4]>=max(1000,.02*len(raw[4:].reshape(-1,10))) and center[5]<=.01)
            output={"L":size["L"],"t":t,"holdout_draws":len(raw[4:].reshape(-1,10)),"overlap_pass":bool(passed)}
            for key,v,e in zip(("global_b","delta_K_over_native_V2","C_ratio","root_second_over_target","ess","max_weight"),center,se):
                output[key]=dict(value=float(v),se=float(e))
            out.append(output)
            print(size["L"],t,round(center[0],4),round(center[1],5),round(se[1],5),round(center[2],5),round(center[3],4),round(center[4]),passed)
    (HERE.parent/"output"/"seam-variance-control.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    main()

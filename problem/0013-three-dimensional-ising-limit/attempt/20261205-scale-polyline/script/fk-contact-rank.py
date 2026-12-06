# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Certify a lower function of the first k+1 ranked masses, with a uniform analytic tail."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix

HERE=Path(__file__).resolve().parent
RAW=HERE.parent/"output"/"raw"/"fk-contact-return"
RANKS=(4,16,32,64,128,256,1024,4096)
RATE=8.


class Ranked:
    def __init__(self, side, replica, sample, ranks=RANKS):
        with np.load(RAW/f"{sample}-{side}-{replica}.npz") as raw:
            pairs,offsets=raw["pairs"],raw["offsets"]
        masses=(pairs[:,0]>>7).astype(np.int32)
        counts=pairs[:,1].astype(np.int32)
        total_counts=np.r_[0,np.cumsum(counts,dtype=np.int64)]
        above=(np.repeat(total_counts[offsets[1:]],np.diff(offsets))-total_counts[1:]).astype(np.int32)
        if np.any(above<0):
            raise ValueError("component histogram overflow")
        self.variance=np.mean(np.add.reduceat(masses.astype(float)**2*counts,offsets[:-1]))
        self.mass,inverse=np.unique(masses,return_inverse=True)
        self.cuts={}
        for k in ranks:
            top=np.clip(k-above,0,counts)
            matrix=csr_matrix((top.astype(float),inverse,offsets),shape=(len(offsets)-1,len(self.mass)))
            matrix.eliminate_zeros()
            next_mass=np.maximum.reduceat(np.where((above<=k)&(above+counts>k),masses,0),offsets[:-1])
            self.cuts[k]=matrix,next_mass

    def features(self, unit, k):
        mat,b=self.cuts[k]
        a=self.mass/unit
        q=-np.expm1(-RATE*a)
        sums=mat@np.column_stack((q*a*a, (3*q*q-q)*a**4, a*a, a**4))
        return np.column_stack((sums,b/unit))


def moment_cost(u, s, w, b, q, residual_mean, residual_l2, initial_cost):
    """Upper-bound both missing-mass terms under the same two native moment constraints."""
    budget=1+(2/3)*w.mean()-np.mean(s*s)
    linear=b*b+6*np.maximum(u-u.mean(),0)
    best=initial_cost
    if q.max()==0:
        return 0.
    for factor in (1.,1.25,1.5,2.):
        cap=min(1.,factor*q.mean())
        z=np.minimum(q,cap)
        excess=residual_l2*np.sqrt(np.mean(((q-z)*linear)**2))
        excess+=3*np.sqrt(105*np.mean((q*q-z*z)**2))
        for slack in (.1,.5,2.,8.):
            alpha=3*cap**2*(1+slack)
            quad=alpha-3*z*z
            v=z*linear-alpha*(2*s-(2/3)*b*b)
            # The common multiplier for E R=1-E s minimizes a convex
            # one-dimensional quadratic envelope. Sorting solves it exactly.
            order=np.argsort(v)[::-1]
            ordered=v[order]
            weight=.5/quad[order]
            threshold=(np.cumsum(weight*ordered)-len(v)*residual_mean)/np.cumsum(weight)
            index=np.flatnonzero(threshold>=np.r_[ordered[1:],-np.inf])[0]
            gamma=threshold[index]
            bound=alpha*budget+gamma*residual_mean+excess
            bound+=np.mean(np.maximum(v-gamma,0)**2/quad)/4
            best=min(best,max(0.,bound))
    return best


def estimate(chains):
    unit=np.sqrt(np.mean([c.variance for c in chains]))
    out={}
    for k in RANKS:
        u,f,s,w,b=np.concatenate([c.features(unit,k) for c in chains]).T
        q=-np.expm1(-RATE*b)
        # Split at the observed population mean of q. Every deterministic split
        # is valid; the delete-one analysis recomputes the entire function.
        center=np.mean(q)
        tail_l2=min(105**.25*np.mean(q**4)**.25,
                    np.sqrt(3)*center+105**.25*np.mean(np.maximum(q-center,0)**4)**.25)
        fourth_tail=np.sqrt(3*np.mean(b**4*q**2))
        variance=np.var(u)
        # The positive-part covariance bound and the Cauchy bound both use
        # only these k+1 masses, native variance one and Ising Wick domination.
        cov_upper=min(np.sqrt(variance)*tail_l2,
                      np.sqrt(3*np.mean((np.maximum(u-u.mean(),0)*q)**2)))
        basic_cost=fourth_tail+6*cov_upper+3*tail_l2**2
        # Native Lebowitz gives E T^2 <= 1 + (2/3) E sum a^4.
        # Bound the L2 norm of T-s using only its known mean and rank data.
        residual_mean=max(0.,1-s.mean())
        residual_l2=np.sqrt(3.)
        for floor in (0.,.15,.3,.45,.6,.8,1.):
            c=1+2*w.mean()/3-np.mean(s*s)-2*floor*residual_mean
            lin=(2/3)*np.sqrt(np.mean(b**4))+2*np.sqrt(np.mean(np.maximum(floor-s,0)**2))
            if lin**2+4*c>=0:
                residual_l2=min(residual_l2,(lin+np.sqrt(lin**2+4*c))/2)
        for factor in (0.,.8,1.,1.1,1.25,1.5,2.):
            split=min(1.,factor*q.mean())
            tail_l2=min(tail_l2, split*residual_l2+105**.25*np.mean(np.maximum(q-split,0)**4)**.25)
        fourth_tail=min(fourth_tail,np.sqrt(np.mean(b**4*q**2))*residual_l2)
        cov_upper=min(cov_upper,np.sqrt(variance)*tail_l2)
        g=np.maximum(u-u.mean(),0)*q
        for factor in (0.,.25,.5,1.,2.):
            split=factor*np.sqrt(np.mean(g*g))
            cov_upper=min(cov_upper,split*residual_mean+residual_l2*np.sqrt(np.mean(np.maximum(g-split,0)**2)))
        separate_cost=fourth_tail+6*cov_upper+3*tail_l2**2
        cost=moment_cost(u,s,w,b,q,residual_mean,residual_l2,separate_cost)
        rank_value=f.mean()-3*variance
        out[str(k)]={"rank_value":rank_value,"tail_cost":cost,"certified_function":rank_value-cost,
                     "basic_lower":rank_value-basic_cost,"separate_lower":rank_value-separate_cost,
                     "residual_mean":residual_mean,
                     "residual_l2_upper":residual_l2,
                     "next_mass_mean":np.mean(b),"tail_fourth_allowance":fourth_tail,
                     "tail_second_l2_allowance":tail_l2}
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sides",nargs="+",type=int,default=[16,32,64,128])
    p.add_argument("--sample",choices=["free","hierarchy-free"],default="free")
    p.add_argument("--output",type=Path,default=HERE.parent/"output"/"fk-contact-rank-result.json")
    args=p.parse_args()
    panels=[]
    for b in args.sides:
        chains=[Ranked(b,i,args.sample) for i in range(4)]
        point=estimate(chains)
        leaves=[estimate(chains[:i]+chains[i+1:]) for i in range(4)]
        se={k:{j:np.sqrt(3)*np.std([s[k][j] for s in leaves]) for j in v} for k,v in point.items()}
        panels.append({"L":b,"central":point,"se":se})
        print(b,[round(float(v["certified_function"]),4) for v in point.values()],flush=True)
    args.output.write_text(json.dumps({"rate":RATE,"geometry":"free","beta":.221654626,
        "ensembles":args.sample,
        "records":panels},indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()

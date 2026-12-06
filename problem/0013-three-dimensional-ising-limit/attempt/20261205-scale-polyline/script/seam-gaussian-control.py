# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Replay the same coarse interactions on Ising and covariance-matched Gaussian data."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr

HERE = Path(__file__).resolve().parent
tree = runpy.run_path(str(HERE/"seam-tree.py"))
HALF = 512
LIMIT = 10.
LOG_CAP = 8.
SQRT_TAU = np.sqrt(2*np.pi)


def density(x):
    return np.exp(-.5*x*x)/SQRT_TAU


def bounded_edges(n, b, x, minimum):
    if b==1:
        return np.array([-np.inf,np.inf])
    base = np.r_[-np.inf, (np.arange(1,n) - n/2) * (8/(n-1)), np.inf]
    raw = np.searchsorted(base[1:-1],x)
    count = np.bincount(raw,minlength=n)
    count += count[::-1].copy()
    used = np.flatnonzero(count >= minimum)
    if n//2 not in used:
        raise ValueError("empty central bin")
    # Merge a missing interval into its closest retained neighbor. Break ties towards zero.
    distance = np.abs(np.arange(n)[:,None]-used[None,:]) + .001*np.abs(used[None,:]-n//2)
    assign = np.argmin(distance,axis=1)
    return base[np.r_[True, np.diff(assign)!=0, True]]


def gaussian_leaf(edges, v, cov):
    a,b=edges[:-1],edges[1:]
    p=ndtr(b)-ndtr(a)
    fa,fb=density(a),density(b)
    mu=cov*(fa-fb)/p
    af=np.where(np.isfinite(a),a,0.)*fa
    bf=np.where(np.isfinite(b),b,0.)*fb
    second=v+cov**2*(af-bf)/p
    def at(t):
        q=ndtr(b-t*cov)-ndtr(a-t*cov)
        e=np.exp(.5*t*t*v)/p
        return e*q, e*(t*v*q+cov*(density(a-t*cov)-density(b-t*cov)))
    z2,m2=at(2.)
    return np.column_stack((mu,second,at(1.)[0],z2,m2))


def empirical_leaf(ids, x, n):
    ids=np.r_[ids,n-1-ids]
    x=np.r_[x,-x]
    w=np.bincount(ids,minlength=n)
    if np.any(w==0):
        raise ValueError("missing leaf state")
    z=np.exp(x)
    return np.column_stack([np.bincount(ids,weights=col,minlength=n)/w
                            for col in (x,x*x,z,z*z,x*z*z)])


def gaussian_triple(edges, covariance, quadrature, root):
    p,l,r=edges
    if root:
        assert np.array_equal(l,r)
        return np.diag(np.diff(ndtr(l)))[None,:,:]
    # Integrate over two independent standard normals. Conditional third-bin
    # probabilities are analytic. Handles the exactly duplicated root face above.
    a,c,d=covariance[0,1],covariance[0,2],covariance[1,2]
    width=np.sqrt(max(0.,1-a*a))
    if width<1e-7:
        raise ValueError("an additional exactly correlated face needs explicit handling")
    slope=(d-a*c)/width
    residual=np.sqrt(max(0.,1-c*c-slope*slope))
    if residual < 1e-6:
        raise ValueError("degenerate third face")
    nodes,weights=quadrature
    p=np.clip(p,-LIMIT,LIMIT)
    x=(p[:-1,None]+p[1:,None])/2 + np.diff(p)[:,None]*nodes/2
    wx=np.diff(p)[:,None]*weights*density(x)/2
    cuts=np.clip((l[None,None,:]-a*x[:,:,None])/width,-LIMIT,LIMIT)
    span=np.diff(cuts,axis=2)
    y=(cuts[:,:,:-1,None]+cuts[:,:,1:,None])/2 + span[:,:,:,None]*nodes/2
    w=wx[:,:,None,None]*span[:,:,:,None]*weights*density(y)/2
    m=c*x[:,:,None,None]+slope*y
    cdf=ndtr((r-m[:,:,:,:,None])/residual)
    jp=np.einsum('ijkl,ijklm->ikm',w,np.diff(cdf,axis=4),optimize=True)
    jp=(jp+jp[::-1,::-1,::-1])/2
    jp=np.maximum(jp,0.)
    return jp/jp.sum()


def joined_values(l,r):
    u,v,p,q,m=l.T[:,:,None]
    x,y,a,b,c=r.T[:,None,:]
    return np.stack((u+x,v+y+2*u*x,p*a,q*b,m*b+q*c),axis=-1)


def transition(joint, log_weight):
    row=joint*np.exp(log_weight)
    return row/row.sum(axis=(1,2),keepdims=True)


def apply(joint,l,r):
    values=joined_values(l,r)
    return joint.reshape(joint.shape[0],-1) @ values.reshape(-1,5)


def fit(joint,l,r,target):
    values=joined_values(l,r)
    score=values[:,:,1]/target
    def scale(alpha):
        return np.clip(alpha*score,-LOG_CAP,LOG_CAP)
    prior=joint.sum(axis=(1,2))
    def mismatch(alpha):
        row=transition(joint,scale(alpha))
        return prior @ (row.reshape(len(prior),-1) @ score.ravel())-1
    if mismatch(-4)>0:
        alpha=-4.
    elif mismatch(4)<0:
        alpha=4.
    else:
        alpha=brentq(mismatch,-4.,4.,xtol=1e-10)
    cost=scale(alpha)
    return cost,float(abs(mismatch(alpha)))


def read(law):
    u,v,z1,z2,m2=law[0]
    return np.array([4*np.log(z1)-np.log(z2), m2/(2*z2), v-u*u])


def prepare(chains,bins,order, minimum):
    boundary=np.concatenate([c[0] for c in chains]).T.astype(float)
    spins=tree["spin_sums"](np.concatenate([c[1] for c in chains])).astype(float)
    spins /= np.sqrt(np.mean(spins[1]**2))
    var=np.einsum('ij,ij->i',spins,spins)/spins.shape[1]
    scale=np.sqrt(np.einsum('ij,ij->i',boundary,boundary)/boundary.shape[1])
    scale[:2]=1.
    boundary /= scale[:,None]
    edges=[None]+[bounded_edges(bins,i,boundary[i],minimum) for i in range(1,2*HALF)]
    ids=[None]+[np.searchsorted(edges[i][1:-1],boundary[i]).astype(np.int16) for i in range(1,2*HALF)]
    pl,gl={},{}
    for i in range(HALF,2*HALF):
        cov=np.mean(spins[i]*boundary[i])
        pl[i]=empirical_leaf(ids[i],spins[i],len(edges[i])-1)
        gl[i]=gaussian_leaf(edges[i],var[i],cov)
    pp,gp={},{}
    quad=np.polynomial.legendre.leggauss(order)
    max_margin_error=0.
    for i in range(1,HALF):
        ixs=[i,2*i,2*i+1]
        shape=tuple(len(edges[j])-1 for j in ixs)
        ix=(ids[i].astype(int)*shape[1]+ids[2*i])*shape[2]+ids[2*i+1]
        count=np.bincount(ix,minlength=np.prod(shape)).reshape(shape)
        pp[i]=(count+count[::-1,::-1,::-1])/(2*len(ix))
        covariance=boundary[ixs]@boundary[ixs].T/spins.shape[1]
        gp[i]=gaussian_triple([edges[j] for j in ixs],covariance,quad,i==1)
        for a,j in enumerate(ixs):
            v=gp[i].sum(axis=tuple(q for q in range(3) if q!=a))
            max_margin_error=max(max_margin_error,np.max(np.abs(v-np.diff(ndtr(edges[j])))))
    return pl,gl,pp,gp,var,max_margin_error


def control(chains,bins=17,order=9,minimum=8):
    pl,gl,pp,gp,var,accuracy=prepare(chains,bins,order,minimum)
    weights={}
    working=pl.copy()
    errors=[]
    for i in range(HALF-1,0,-1):
        l,r=working[2*i],working[2*i+1]
        w,err=fit(pp[i],l,r,var[i])
        weights[i]=w
        working[i]=apply(transition(pp[i],w),l,r)
        errors.append(err)
    def replay(leaves,physical_depth,refit=False):
        working=leaves.copy()
        for i in range(HALF-1,0,-1):
            j=pp[i] if i.bit_length()-1<physical_depth else gp[i]
            l,r=working[2*i],working[2*i+1]
            w=fit(j,l,r,var[i])[0] if refit else weights[i]
            working[i]=apply(transition(j,w),l,r)
        return read(working[1])
    curves=[replay(gl,j) for j in range(10)]
    out={'PP':read(working[1]), 'PG':curves[-1], 'GP':replay(pl,0), 'GG':curves[0],
         'GG_refitted':replay(gl,0,True),'PG_refitted':replay(gl,9,True),
         'max_gaussian_margin_error':accuracy,'max_fit_error':max(errors),
         'max_log_weight':max(np.abs(w).max() for w in weights.values())}
    out['surface_only_difference']=out['PG']-out['GG']
    out['both_difference']=out['PP']-out['GG']
    out['surface_D_by_depth']=np.array(curves)[:,0]
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--sides',nargs='+',type=int,default=(16,32,64,128))
    parser.add_argument('--order',type=int,default=9)
    parser.add_argument('--bins',type=int,default=17)
    parser.add_argument('--no-errors',action='store_true')
    args=parser.parse_args()
    for side in args.sides:
        chains=[tree["source"](side,i) for i in range(4)]
        point=control(chains,args.bins,args.order)
        se={}
        if not args.no_errors:
            leaves=[control(chains[:j]+chains[j+1:],args.bins,args.order) for j in range(4)]
            se={k:np.sqrt(3)*np.std([v[k] for v in leaves],axis=0) for k in point}
        def plain(row):
            return {k:np.asarray(v).tolist() for k,v in row.items()}
        panel={'L':side,'estimate':plain(point),'chain_se':plain(se),'bins':args.bins,'quadrature':args.order}
        path=tree['RAW']/f"gaussian-control-{side}-{args.bins}-{args.order}-{'pilot' if args.no_errors else 'full'}.json"
        path.write_text(json.dumps(panel,indent=2,allow_nan=False)+'\n')
        print(side,{k:np.round(point[k],5).tolist() for k in ('PP','PG','GG','GG_refitted','surface_D_by_depth')},
              point['max_gaussian_margin_error'],flush=True)
    if tuple(args.sides)==(16,32,64,128) and not args.no_errors:
        result={'geometry':'Free cubic boxes, nine joins, 512 leaves.','beta':.221654626,
                'method':'First letter: physical or matched Gaussian zero-field three-face table. '
                         'Second: physical or matched Gaussian conditional leaf magnetization. '
                         'All usual comparisons reuse exactly the weights frozen on PP. The two refitted '
                         'controls retune inherited conditional second moments. Log weights limited to 8; '
                         'low-count intervals merged symmetrically on both inputs. D, magnetic response '
                         'in native units at source 2, output variance. Errors delete each of four chains '
                         'including covariance, common discretization and training; integration error separate.',
                'panels':[json.loads((tree['RAW']/f'gaussian-control-{b}-{args.bins}-{args.order}-full.json').read_text())
                          for b in args.sides]}
        (HERE.parent/"output"/'seam-gaussian-control-result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

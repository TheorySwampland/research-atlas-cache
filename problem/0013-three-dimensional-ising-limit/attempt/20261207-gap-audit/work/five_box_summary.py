"""Cross-group variance normalization and paired, whole-group deletion errors."""
import numpy as np
import sys


def summarize(rows, paired):
    step=rows[:,3]
    offset=4 if paired else 5
    per=rows[:,offset:]/step[:,None]
    g=per[:,0]; count=len(g)
    norm=(g.sum()**2-g@g)/(count*(count-1))
    agg=per.mean(axis=0)
    if paired:
        # The paired estimator sums three sectors for one labelled port assignment.
        # The parent full-window integral contains 24 disjoint equivalent assignments.
        result={'paired_prefactor':24*agg[1]/norm,'paired_gate_return':16*agg[5]/norm,
                'canonical_return':16*agg[7]/norm,'paired_joined':agg[3]/agg[1]}
        if len(agg)>9:
            result.update(connected_upper=16*agg[9]/norm,anti_upper=16*agg[10]/norm,
                          gatefree_upper=16*(agg[10]-agg[5])/norm)
        if len(agg)>11:
            result.update(two_site_return=16*agg[12]/norm,
                          heavy_two_site_return=16*agg[14]/norm,
                          both_gate_return=16*(agg[12]+agg[5])/norm)
        return result
    h=agg[1]
    labels=['uniform','geodesic','projected_4','projected_2','projected_1','local_0','local_01','local_013','plateau_loss','list_size','gate_success','fallback','gate_exists']
    result=dict(zip(labels,agg[3:]/h))
    result['prefactor']=h/norm
    for lab in ['geodesic','local_01','gate_success','fallback']:
        result[lab+'_return']=2/3*h/norm*result[lab]
    result['gatefree_local_return']=result['fallback_return']-result['gate_success_return']
    result['local_gain']=result['local_01']-result['geodesic']
    result['fallback_gain']=result['fallback']-result['geodesic']
    return result


def report(path, paired):
    data=np.loadtxt(path,ndmin=2)
    for w in sorted(set(data[:,0])):
        d=data[data[:,0]==w]
        assert len(set(d[:,1]))==len(d)>=3
        v=summarize(d,paired)
        deleted=[summarize(np.delete(d,i,axis=0),paired) for i in range(len(d))]
        i=5 if paired else 6
        sw=d[:,3];ess=(d[:,i]/sw).sum()**2/(d[:,i+1]/sw**2).sum()
        print(f'W {int(w)} raw ESS {ess:.2f}')
        if paired:
            num=(d[:,9]/sw).sum()**2;d2=(d[:,10]/sw**2).sum()
            print('gate raw ESS',round(num/d2,2) if d2 else 0)
        for k,x in v.items():
            err=np.std([h[k] for h in deleted])*np.sqrt(len(d)-1)
            print(f'{k:20} {x:.8f} {err:.8f}')


if __name__=='__main__':
    report(sys.argv[1],False)
    if len(sys.argv)>2:
        report(sys.argv[2],True)
        a,b=np.loadtxt(sys.argv[1],ndmin=2),np.loadtxt(sys.argv[2],ndmin=2)
        for w in sorted(set(a[:,0])&set(b[:,0])):
            av=a[a[:,0]==w];bv=b[b[:,0]==w]
            def estimate(rows,paired,key):
                value=summarize(rows,paired)[key]
                jack=[summarize(np.delete(rows,i,axis=0),paired)[key] for i in range(len(rows))]
                return value,np.var(jack)*(len(rows)-1)
            x,v=estimate(av,False,'gatefree_local_return')
            y,t=estimate(bv,True,'paired_gate_return')
            print('combined lower',int(w),f'{x+y:.8f}',f'{np.sqrt(v+t):.8f}')

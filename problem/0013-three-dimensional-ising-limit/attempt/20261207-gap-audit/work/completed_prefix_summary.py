"""Paired original-window estimators and whole-chain jackknife uncertainties."""
from pathlib import Path
import sys
import numpy as np

names=['T/G2','s','first','last','inverse','B_unrestricted/G2','B_success/G2','B_exact/G2',
       'last_raw/G2','last2_raw/G2','diam/G2','diam_exact/G2','threshold1/G2','threshold2/G2',
       'threshold4/G2','threshold8/G2','nonempty_gap','interior_nonempty_gap','true_interior',
       'first/G2','last/G2','inverse/G2','E_success_C','E_exact_future','E_exact_past',
       'moment_ratio','last-first/G2','inverse-first/G2']
for side in (1,2,4,8):
    names.extend(f'block{side}_{v}' for v in ('eligible','rawlast/G2','rawlast2/G2','inverse/G2'))
names.extend(['convex/G2','direction/G2','width_quarter','nonempty_convex/G2','nonempty_direction/G2','gap_without_diameter'])

def estimate(data):
    z=data[:,5:]/data[:,3,None]
    g=z[:,0];g2=(g.sum()**2-g@g)/(len(g)*(len(g)-1))
    T=z[:,1].mean()
    a=z[:,3:].mean(axis=0)/T
    c,y,first,last,inv,yc,f,p=a[:8]
    gnorm=T/g2
    out=[gnorm,y,first,last,inv,*[gnorm*y*y/(y+2*h) for h in (c,yc,f)],
         gnorm*a[8],gnorm*a[9],gnorm*a[11],gnorm*a[12],*(gnorm*a[13:17]),
         *a[17:20],gnorm*first,gnorm*last,gnorm*inv,yc,f,p,(y+2*c)/(y+2*f),
         gnorm*(last-first),gnorm*(inv-first)]
    for i in range(20,36,4):
        out.extend((a[i],*(gnorm*a[i+1:i+4])))
    out.extend([gnorm*64*a[36]/19,gnorm*a[37],a[38],gnorm*64*a[39]/19,gnorm*a[40],a[41]])
    return np.asarray(out)

def group_eval(data):
    width=data[0,0];assert len(set(data[:,1]))==len(data)>=3
    score=estimate(data)
    samples=[estimate(np.delete(data,i,axis=0)) for i in range(len(data))]
    err=np.std(samples,axis=0)*np.sqrt(len(data)-1)
    assert len(names)==len(score)
    for name,v,e in zip(names,score,err):
        print(int(width),name,f'{v:.8f}',f'{e:.8f}',sep='\t')

if __name__=='__main__':
    data=np.loadtxt(sys.argv[1]);print('# width\tquantity\testimate\tjackknife_separated_chain')
    if len(sys.argv)>2:
        older=np.loadtxt(sys.argv[2])
        for row in data:
            old=older[(older[:,0]==row[0])&(older[:,1]==row[1])]
            if len(old)==1:
                np.testing.assert_allclose(old[0,:8],row[:8],atol=1e-13,rtol=1e-13)
                # Previous program adds the three equal-role thirds in a different order.
                np.testing.assert_allclose(old[0,[8,13]],row[[9,10]],atol=2e-13,rtol=2e-13)
                if old.shape[1]==15:
                    np.testing.assert_allclose(old[0,14],row[8],atol=5e-13,rtol=2e-13)
    for w in sorted(set(data[:,0])):
        group_eval(data[data[:,0]==w])

"""Original magnetic weights, mixed gates, and paired whole-chain uncertainty."""
import sys
import numpy as np

NAMES=('direct','retained_connected','cells2','hit2','union2','direct2','cells4','hit4',
       'union4','direct4','union_best','direct_best')

def estimate(rows):
    v=(rows[:,4:]/rows[:,3,None]).mean(axis=0)
    q=v[3:].reshape(3,12)/v[0];out={}
    for i,key in enumerate(('odd','half','full')):
        for j,k in enumerate(NAMES):out[key,k]=q[i,j]
        out[key,'union_best_gain']=q[i,10]-q[i,0]
        out[key,'direct_best_gain']=q[i,11]-q[i,0]
        out[key,'gap_from_full_direct']=q[i,10]-q[2,0]
    return out

def main():
    raw=np.loadtxt(sys.argv[1]);previous=np.loadtxt(sys.argv[2])
    for x in raw:
        old=previous[(previous[:,0]==x[0])&(previous[:,1]==x[1])][0]
        np.testing.assert_array_equal(x[:4],old[:4])
        np.testing.assert_array_equal(x[[4,5,6,31,32]],old[[6,7,4,12,8]])
    print('# W retention observable estimate delete_one_chain_se')
    for w in np.unique(raw[:,0]):
        d=raw[raw[:,0]==w];js=[estimate(np.delete(d,i,axis=0)) for i in range(len(d))]
        for (l,k),val in estimate(d).items():
            error=np.std([j[l,k] for j in js])*np.sqrt(len(d)-1)
            print(int(w),l,k,f'{val:.10g}',f'{error:.10g}')
if __name__=='__main__':main()

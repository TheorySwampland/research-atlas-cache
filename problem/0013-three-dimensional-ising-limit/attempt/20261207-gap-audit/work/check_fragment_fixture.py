"""Independent exact finite sums (floating evaluation) for a path and a 2x2x3 Ising box."""
from itertools import product
import math


def components(size,mask,removed=()):
    blocks=[]
    for v in range(size):
        if v in removed:continue
        if v and v-1 not in removed and mask>>(v-1)&1:blocks[-1].add(v)
        else:blocks.append({v})
    return blocks


def path():
    beta=.221654626
    p=math.tanh(beta)
    A={0,2,4};B={1,3}
    def mass(c):return len(c&A)/3
    total=direct=split=big=frequency=0.
    G=sum(p**abs(x-y)/6 for x in A for y in B)
    for x in A:
        for y in B:
            low,high=sorted([x,y])
            required=sum(1<<e for e in range(low,high))
            for red in range(16):
                if red & required!=required:continue
                # Two independent positive even currents occupy off-path edges with probability p^2.
                degrees=4-(high-low)
                ext=(red^required).bit_count()
                rw=p**abs(x-y)/6*(p*p)**ext*(1-p*p)**(degrees-ext)
                K=next(c for c in components(5,red) if x in c)
                for observer in range(16):
                    m=observer.bit_count();w=rw*p**m*(1-p)**(4-m)
                    clusters=components(5,observer)
                    daughters=components(5,observer,K)
                    q=sum(mass(c)**2 for c in clusters)
                    direct+=w*sum(mass(c)**2-mass(c-K)**2 for c in clusters)
                    split+=w*(sum(mass(c-K)**2 for c in clusters)-sum(mass(c)**2 for c in daughters))
                    found=False
                    for c in clusters:
                        a=sorted((mass(d) for d in daughters if d<=c),reverse=True)
                        if len(a)>=2 and mass(c)>=.5*math.sqrt(q) and a[1]>=.25*mass(c):
                            found=True;big+=w*2*a[0]*a[1]
                    frequency+=w*found
                    total+=w
    assert abs(total-G)<1e-13
    weights=[1/3,1/2,1/3,1/2,1/3]
    variance=sum(f*g*p**abs(i-j) for i,f in enumerate(weights) for j,g in enumerate(weights))
    return G,variance,8*(direct+split)/variance**2,8*direct/variance**2,8*split/variance**2,big/split,frequency/G


def box():
    n=12
    edges=[(x+2*y+4*z,x+2*y+4*z+h) for z in range(3) for y in range(2) for x in range(2)
           for h,keep in ((1,x==0),(2,y==0),(4,z<2)) if keep]
    z=g=v=ux=q=0.
    for s in product((-1,1),repeat=n):
        w=math.exp(.221654626*sum(s[i]*s[j] for i,j in edges))
        a,b=sum(s[:4])/4,sum(s[-4:])/4
        z+=w;g+=w*a*b;v+=w*(a+b)**2;ux+=w*a**3*b;q+=w*a*a
    g/=z;v/=z
    return g,v,4*(3*g*q/z-ux/z)/v**2


if __name__=='__main__':
    print('P5 G V_F frozen direct split large-fraction large-frequency',*path())
    print('2x2x3 G V_F rooted-U31',*box())

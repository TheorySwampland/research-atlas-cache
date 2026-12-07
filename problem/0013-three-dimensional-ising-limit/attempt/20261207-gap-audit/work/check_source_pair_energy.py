"""Exact Ising cycle and bare odd-route split on a pair of lattice corridors."""
from fractions import Fraction as F
from itertools import product


def diamond(length,t):
    q=t*t
    spin=lambda s:(t**s+t**(2*length-s))/(1+t**(2*length))
    uv=spin(length)
    t_over_p=2+2*sum((spin(s)*spin(length-s)/uv)**2 for s in range(1,length))
    cycle=t**(2*length)/(1+t**(2*length))
    hit=lambda s:cycle+(1-cycle)*(q**s+q**(length-s)-q**length)
    opposite=2+2*sum(hit(s) for s in range(1,length))
    same=length+1+sum(hit(s)**2 for s in range(1,length))
    assert t_over_p==(opposite+same)/2
    assert F(1,2)*opposite/t_over_p==opposite/(opposite+same)
    return opposite,same,t_over_p,opposite/(opposite+same)


def direct_coarea():
    # Enumerate labelled units; for each grouped output count both inverse-sizes exactly.
    edges=[(0,4),(1,4),(2,5),(3,5),(4,6),(6,5),(4,7),(7,5),(6,7),(6,7)]
    domain={6,7}
    total=(1<<len(edges))-1
    boundary=[0]*(total+1)
    component=[]
    for mask in range(total+1):
        adj=[set() for _ in range(8)]
        for e,(u,v) in enumerate(edges):
            if mask>>e&1:
                boundary[mask]^=(1<<u)|(1<<v);adj[u].add(v);adj[v].add(u)
        comp=[]
        for x in range(8):
            reached={x};stack=[x]
            while stack:
                fresh=adj[stack.pop()]-reached;reached.update(fresh);stack.extend(fresh)
            comp.append(reached)
        component.append(comp)
    def split(mask,source):
        x=mask
        while True:
            if boundary[x]==source:yield x
            if not x:break
            x=(x-1)&mask
    records=0
    for j in (1,2,3):
        k,l=[n for n in (1,2,3) if n!=j]
        red_src=1|(1<<j);blue_src=(1<<k)|(1<<l)
        rooted=reported=F(0)
        for red in split(total,red_src):
            blue=total^red; I=domain&component[red][0]&component[blue][k]
            if not I:continue
            for a,b in product(split(red,red_src),split(blue,blue_src)):
                true=domain&component[a][0]&component[b][k]
                assert true<=I
                # Each x in I has one equal-weight planted preimage for this paired coloring.
                rooted+=sum((F(1,len(true)) for x in I if x in true),F(0))
                reported+=int(bool(true));records+=1
        assert rooted==reported
    print('eligible unit-colored reports',records,'exact direct-source coareas verified')


if __name__=='__main__':
    direct_coarea()
    print('length EN_opposite EN_same u/T planted_opposite')
    for length in (4,8,16,64,256):
        opp,same,t_over_p,f=diamond(length,F(1,5))
        print(length,*(f'{float(x):.9g}' for x in (opp,same,2/t_over_p,f)))

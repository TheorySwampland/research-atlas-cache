"""Compare all four-color posterior weights against a direct two-half enumeration of labelled units."""
from collections import Counter
from fractions import Fraction
from itertools import product
from subprocess import check_output
import sys


def half_counts(units):
    counts={0:1}
    for a,b in units:
        step=(1<<(3*a))^(1<<(3*b))
        new=Counter()
        for old,n in counts.items():
            for s in (0,step,step<<1,step<<2):
                new[old^s]+=n
        counts=new
    return counts


def weights(n,units,ends):
    left=half_counts(units[:len(units)//2])
    right=half_counts(units[len(units)//2:])
    src=0
    for i,a in enumerate(ends[:3]):src^=1<<(3*a+i)
    answer=[]
    for x in range(n):
        target=src^(7<<(3*x))
        answer.append(sum(v*right.get(key^target,0) for key,v in left.items()))
    return answer


def test_branches():
    ends=(0,1,2,3)
    leaves=[(0,4),(1,4),(2,5),(3,5)]
    tube=leaves+[(4,6)]*2+[(6,5)]*2
    w=weights(7,tube,ends)
    assert max(w)==w[4]==w[6]==w[5]>0
    for k in (2,4,6,8):
        ext=weights(8,tube+[(6,7)]*k,ends)
        assert ext[4]==ext[5]==ext[6]==max(ext)
        assert Fraction(ext[7],ext[6])==Fraction(2**k-4,2**k+4)
    # Add a genuine cycle to the single-terminal branch. C_x/C_gate is computed on that branch alone.
    units=tube+[(4,7),(7,8),(8,4)]
    g=weights(9,units,ends)
    local=weights(9,[(4,7),(7,8),(8,4)],(4,4,4,4))
    for u in (4,7,8):
        assert g[u]*local[4]==local[u]*g[4]
    print("two-two plateau",w[4:7],"bundle, cycle-side and block gate checks passed")


def test_four_cut():
    # A four-stub physical compartment is the single edge 4--5. For x inside,
    # attach stubs to the four external endpoints through different exterior graphs.
    ends=(0,1,2,3)
    stubs=[(4,0),(4,1),(4,2),(5,3)]
    interior=[(4,5)]*3
    w=weights(6,stubs+interior,ends)
    assert all(w[x] for x in (4,5))
    outer=weights(6,stubs+interior+[(0,1),(1,3),(3,0)],ends)
    assert w[4]*outer[5]==w[5]*outer[4]
    print("four-unit compartment ratio",Fraction(w[4],w[5]))


def two_gate_maximum():
    # The fixed gadget contains a full K4, with extra physical units restoring the desired gate parity.
    from itertools import combinations
    for r in (0,1):
        n=4;u,v=0,1
        units=list(combinations(range(n),2))+[(2,3)]+([(0,1)] if r==0 else [])
        L={k:weights(n,units,(u,)*k+(v,)*(4-k)) for k in range(r,5,2)}
        hi=4-r;low_z=L[r][v];high_z=L[r][u]
        assert low_z>=high_z
        for x in range(n):
            assert L[r][x]+L[hi][x]<=low_z+high_z
            if low_z>high_z:
                lam=max(Fraction(0),Fraction(L[hi][x]-high_z,low_z-high_z))
            else:lam=Fraction(1,2)
            assert 0<=lam<=1
            for k,row in L.items():
                assert row[x]<=lam*row[u]+(1-lam)*row[v]
        # Add external terminal legs and an external loop. The same numerical lambda remains valid.
        k=2 if r==0 else 3
        extra=[(u,4+i) if i<k else (v,4+i) for i in range(4)]+[(u,4),(4,7),(7,u)]
        full=weights(8,units+extra,(4,5,6,7))
        for x in range(n):
            lam=max(Fraction(0),Fraction(L[hi][x]-high_z,low_z-high_z)) if low_z>high_z else Fraction(1,2)
            assert full[x]<=lam*full[u]+(1-lam)*full[v]
    for m in range(1,10):
        for n in range(1,10):
            if (m-n)%2:continue
            for k in range(m%2,5,2):
                ways=lambda size,odd:(4**size+(4-2*odd)*2**size)//8
                x=ways(m,k)*ways(n,4-k)
                u=ways(m,4-k)*ways(n,4-k);v=ways(m,k)*ways(n,k)
                assert (2**m+2**n)*x<=2**m*u+2**n*v
    print("two-gate convex domination with both cut parities; degree-two rule for 41 pairs of multiplicities")


def compare_solver(binary):
    ends=(0,1,2,3)
    examples=[
       (7,[(0,4),(1,4),(2,5),(3,5)]+[(4,6),(6,5)]*2,ends),
       (6,[(4,0),(4,1),(4,2),(5,3)]+[(4,5)]*3+[(0,1),(1,3),(3,0)],ends),
       (8,[(4,0),(4,1),(4,2),(5,3)]+[(4,5)]*3+[(4,6),(6,7),(7,4)],ends),
       (5,[(0,4),(1,4),(2,4),(3,4),(0,1),(1,4),(4,0),(2,4),(2,4)],ends),
    ]
    for n,units,term in examples:
        joint=weights(n,units,term)
        graph=Counter(tuple(sorted(e)) for e in units)
        req=[f"{n} {len(graph)}"," ".join(map(str,term)),
             *(f"{a} {b} {m}" for (a,b),m in graph.items())]
        rows=check_output([binary],input="\n".join(req)+"\n",text=True).splitlines()
        cnt,*median=map(int,rows[0].split());assert cnt==len(median)
        ub,nb=map(int,rows[1].split());assert len(rows)==nb+2
        for b,line in enumerate(rows[2:]):
            a=list(map(int,line.split()));nodes,values=a[::2],a[1::2]
            for j,x in enumerate(nodes):
                for k,y in enumerate(nodes):
                    assert joint[x]*values[k]==joint[y]*values[j]
            if b==ub:
                assert max(joint)==max(joint[x] for x in nodes)
        assert all(joint[x]==max(joint) for x in median)
    print("GMP block solver and physical articulation decisions agree with independent labelled-unit counts")


if __name__=="__main__":
    if len(sys.argv)>1:compare_solver(sys.argv[1])
    test_branches()
    test_four_cut()
    two_gate_maximum()

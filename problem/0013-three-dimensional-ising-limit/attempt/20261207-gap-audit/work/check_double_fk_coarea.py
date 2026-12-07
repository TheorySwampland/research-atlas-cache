"""All pairs of simple four-vertex FK graphs, with unequal vertex masses."""
from functools import lru_cache
from itertools import combinations, product

n = 4
edges = list(combinations(range(n), 2))
mass = (1, 2, 3, 5)
full = (1 << n) - 1

@lru_cache(None)
def parts(mask, keep):
    adjacency = [0] * n
    for e,(u,v) in enumerate(edges):
        if mask >> e & 1:
            adjacency[u] |= 1 << v
            adjacency[v] |= 1 << u
    answer = []
    while keep:
        current = keep & -keep
        reached = 0
        while current:
            reached |= current
            fringe = 0
            for u in range(n):
                if current >> u & 1:
                    fringe |= adjacency[u]
            current = fringe & keep & ~reached
        keep &= ~reached
        answer.append(reached)
    return tuple(answer)

def total(vertices):
    return sum(mass[v] for v in range(n) if vertices >> v & 1)

@lru_cache(None)
def records(mask, common):
    doubles=parts(common,full); parent=parts(mask,full)
    witnesses=[]
    for x,y in product(range(n),repeat=2):
        observed=(1<<x)|(1<<y)
        if not any(k&observed==observed for k in parent):
            continue
        internal=0
        for j,d in enumerate(doubles):
            if d&observed:
                continue
            if not any(k&observed==observed for k in parts(mask,full&~d)):
                internal |= 1<<j
        witnesses.append((internal,mass[x]*mass[y]))
    a=[]; joint={}
    for j,d in enumerate(doubles):
        k=next(q for q in parent if q&d)
        cut=parts(mask,k&~d)
        a.append(sum(total(s) for s in cut)**2-sum(total(s)**2 for s in cut))
        for h in range(j):
            other=doubles[h]
            if not k&other:
                joint[h,j]=0
                continue
            left=sum(total(s) for s in cut if not s&other)
            right=sum(total(s) for s in parts(mask,k&~other) if not s&d)
            joint[h,j]=2*left*right
    for j,value in enumerate(a):
        assert value==sum(weight for bits,weight in witnesses if bits>>j&1)
    for (h,j),value in joint.items():
        assert value==sum(weight for bits,weight in witnesses if bits>>j&1 and bits>>h&1)
    return witnesses,a,joint

def check():
    count=0
    for first,second in product(range(1<<len(edges)),repeat=2):
        w,a,aa=records(first,first&second)
        v,b,bb=records(second,first&second)
        one=sum(x*y for x,y in zip(a,b))
        two=one+2*sum(aa[pair]*bb[pair] for pair in aa)
        measured1=measured2=success=0
        for mask1,h1 in w:
            for mask2,h2 in v:
                overlap=(mask1&mask2).bit_count()
                measured1+=h1*h2*overlap
                measured2+=h1*h2*overlap**2
                if overlap:
                    success+=h1*h2
        assert (one,two)==(measured1,measured2)
        assert one**2<=success*two
        count+=1
    print(f"Verified internal one- and two-component weights and second-moment bound for {count} graph pairs.")

if __name__=='__main__':
    check()

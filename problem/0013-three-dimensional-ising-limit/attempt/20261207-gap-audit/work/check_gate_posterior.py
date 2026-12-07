"""Count labelled units exactly by eliminating parity masks along a spanning tree."""
from itertools import product


def bond(m, mask):
    k = mask.bit_count()
    if m == 0:
        return int(not mask)
    if (m - k) % 2:
        return 0
    return (4**m + (4-2*k)*2**m) // 8


def neighbourhood(edges, n, banned=-1):
    adj = [[] for _ in range(n)]
    for idx,(u,v,m) in enumerate(edges):
        if m and u != banned and v != banned:
            adj[u].append((v,idx)); adj[v].append((u,idx))
    return adj


def reachable(adj, start):
    seen = {start}
    todo = [start]
    for u in todo:
        for v,_ in adj[u]:
            if v not in seen:
                seen.add(v); todo.append(v)
    return seen


def sector(edges, targets):
    n=len(targets); adj=neighbourhood(edges,n)
    parent={0:(-1,-1)}; order=[0]
    for u in order:
        for v,e in adj[u]:
            if v not in parent:parent[v]=(u,e);order.append(v)
    assert len(order)==n
    tree={e for _,e in parent.values()}
    extra=[e for e in range(len(edges)) if e not in tree]
    allowed=[[q for q in range(16) if bond(edges[e][2],q)] for e in extra]
    total=0
    for colors in product(*allowed):
        stub=list(targets); ways=1
        for e,q in zip(extra,colors):
            u,v,m=edges[e];stub[u]^=q;stub[v]^=q;ways*=bond(m,q)
        for u in reversed(order[1:]):
            p,e=parent[u];ways*=bond(edges[e][2],stub[u]);stub[p]^=stub[u]
        if not stub[0]:total+=ways
    return total


def check(edges,n):
    planted=[]
    for x in range(n):
        req=[0]*n
        for i in range(4):req[i]^=1<<i
        req[x]^=15
        planted.append(sector(edges,req))
    for j in (1,2,3):
        k,l=[a for a in (1,2,3) if a!=j]
        req=[0]*n;req[0]^=1;req[j]^=1;req[k]^=4;req[l]^=4
        p=sector(edges,req)
        assert p>0
        for x,sites in enumerate(planted):
            adj=neighbourhood(edges,n,x)
            def blocked(a,b):return x in (a,b) or b not in reachable(adj,a)
            sat=blocked(0,j) and blocked(k,l)
            assert sites<=p and (sites==p)==sat
            if sat:assert sites==max(planted)
    for u,v,m in edges:
        if u>=4 and v>=4:
            adj=neighbourhood([e for e in edges if u not in e[:2] and v not in e[:2]],n)
            for j in (1,2,3):
                k,l=[a for a in (1,2,3) if a!=j]
                if j in reachable(adj,0) or l in reachable(adj,k):continue
                req=[0]*n;req[0]^=1;req[j]^=1;req[k]^=4;req[l]^=4
                pp=sector(edges,req)
                assert planted[u]+planted[v]>=pp
                if m>=3:assert 5*(planted[u]+planted[v])>=8*pp
        rest=[e for e in edges if e!=(u,v,m)]
        side=reachable(neighbourhood(rest,n),u)
        if v in side:continue
        k=sum(i in side for i in range(4))
        # Cross multiplication also handles an impossible parity sector.
        assert planted[u]*bond(m,(1<<k)-1)==planted[v]*bond(m,(1<<(4-k))-1)


if __name__=='__main__':
    for m in range(9):
        raw=[0]*16
        for assignment in product(range(4),repeat=m):
            q=0
            for i in assignment:q^=1<<i
            raw[q]+=1
        assert raw==[bond(m,q) for q in range(16)]
    leaves=[(0,4,1),(1,4,1),(2,5,1),(3,5,1)]
    cases=[]
    for m in (2,4,6):
        cases.append((leaves+[(4,5,m)],6))
        cases.append((leaves+[(4,6,m),(6,5,m)],7))
        cases.append((leaves+[(4,6,1),(6,5,1),(4,7,m-1),(7,5,m-1)],8))
    cases += [([(0,4,1),(1,5,1),(2,5,1),(3,5,1),(4,5,m)],6) for m in (1,3,5)]
    cases += [([(i,4+i,1) for i in range(4)]+[(4+i,4+(i+1)%4,1+i%2+2*j) for i in range(4)],8) for j in (0,1)]
    # K_{2,4} with a positive central joining bond: no single gate, a two-site gate.
    for m in (1,2,3,4):
        spokes=[(i,4,2 if i==0 and m%2 else 1) for i in range(4)]
        spokes += [(i,5,1 if i==0 and m%2 else 2) for i in range(4)]
        cases.append((spokes+[(4,5,m)],6))
    for edges,n in cases:check(edges,n)
    print(f'PASS: 0..8 unit multiplicities, {len(cases)} graph reports, every vertex and all 3 paired sectors.')

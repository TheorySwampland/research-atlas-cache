"""Exact labelled-unit coarea, joined base, topological certificate and bounded waiting."""
from collections import Counter, defaultdict
from fractions import Fraction as F


def run(domain):
    edges=[(0,4),(1,4),(2,5),(3,5),(4,6),(6,5),(4,7),(7,5),(6,7),(6,7)]
    all_units=(1<<len(edges))-1
    vertices=8
    boundary=[0]*(all_units+1)
    blocks=[]
    adjacency=[]
    for mask in range(all_units+1):
        nb=[set() for _ in range(vertices)]
        for bit,(a,b) in enumerate(edges):
            if mask>>bit&1:
                nb[a].add(b)
                nb[b].add(a)
                boundary[mask]^=(1<<a)|(1<<b)
        adjacency.append(nb)
        comps=[0]*vertices
        for a in range(vertices):
            if comps[a]:
                continue
            reached,stack={a},[a]
            while stack:
                fresh=nb[stack.pop()]-reached
                reached.update(fresh)
                stack.extend(fresh)
            for x in reached:
                comps[x]=sum(1<<v for v in reached)
        blocks.append(comps)

    def partials(mask,demand):
        s=mask
        while True:
            if boundary[s]==demand:
                yield s
            if s==0:
                return
            s=(s-1)&mask

    def disjoint(red,a,blue,b,c):
        # Can a simple red path 0--a avoid a simultaneous blue path b--c?
        stack=[(0,1)]
        while stack:
            v,red_nodes=stack.pop()
            if v==a:
                active=blue
                for i,(u,z) in enumerate(edges):
                    if red_nodes&((1<<u)|(1<<z)):
                        active&=~(1<<i)
                if blocks[active][b]&(1<<c):
                    return True
            else:
                for w in adjacency[red][v]:
                    if not red_nodes>>w&1:
                        stack.append((w,red_nodes|(1<<w)))
        return False

    good=defaultdict(lambda:[0]*3)
    count=defaultdict(lambda:[0]*3)
    records=[]
    totals=[]
    topological=Counter()
    for j in range(1,4):
        k,l=[x for x in (1,2,3) if x!=j]
        red_boundary=1|(1<<j)
        blue_boundary=(1<<k)|(1<<l)
        t=0
        for red in partials(all_units,red_boundary):
            blue=all_units^red
            n=(blocks[red][0]&blocks[blue][k]&domain).bit_count()
            rs=list(partials(red,red_boundary))
            bs=list(partials(blue,blue_boundary))
            for x in range(vertices):
                if domain>>x&1:
                    nr=len(list(partials(red,(1<<x)^1)))
                    nb=len(list(partials(blue,(1<<x)^(1<<k))))
                    assert nr*nb==(len(rs)*len(bs) if blocks[red][0]&blocks[blue][k]&(1<<x) else 0)
                    t+=nr*nb
            hits=0
            for r in rs:
                for b in bs:
                    bare=r|b
                    if not blocks[bare][0]&(1<<k):
                        continue
                    hits+=1
                    base=(bare,red^r,blue^b)
                    count[base][j-1]+=1
                    if n:
                        good[base][j-1]+=1
                        records.append((j,n,len(rs)*len(bs),base))
            assert (hits==len(rs)*len(bs))== (not disjoint(red,j,blue,k,l))
            topological[hits==len(rs)*len(bs)]+=1
        totals.append(t)
    assert len(set(totals))==1
    assert all(len(set(c))==1 for c in count.values())
    total=sum(n[0] for n in count.values())
    prob={w:F(sum(good[w]),3*c[0]) for w,c in count.items()}
    print('D', [i for i in range(vertices) if domain>>i&1],
          'planted',totals[0],'joined_per_sector',total,'q=1/other reports',dict(topological))
    print('base p support',sorted(set(prob.values())))
    for limit in (1,2,4,8,32):
        left=F(0)
        for j,n,mult,w in records:
            # T-report n*mult; draw a particular joined subcolor with 1/mult; divide by n.
            p=prob[w]
            left+=F(n*mult,n*mult*3)*(1-(1-p)**limit)/p
        right=sum(count[w][0]*(1-(1-p)**limit) for w,p in prob.items())
        assert left==right
        print(f'L={limit}: recovered={float(right/total):.9f}, 2T-normalized={float(2*left/totals[0]):.9f}')
    print('infinite coverage',F(sum(count[w][0] for w,p in prob.items() if p),total))
    grouped=Counter()
    grouped_good=Counter()
    for w in count:
        key=(w[0],w[1]|w[2])
        grouped[key]+=count[w][0]
        grouped_good[key]+=sum(good[w])
    p2={key:F(grouped_good[key],3*g) for key,g in grouped.items()}
    for limit in (1,2,4,8,32):
        previous=sum(count[w][0]*(1-(1-p)**limit) for w,p in prob.items())
        new=sum(grouped[w]*(1-(1-p)**limit) for w,p in p2.items())
        assert new>=previous
        print('vacuum sum L',limit,'coverage',f'{float(new/total):.9f}')



if __name__=='__main__':
    run((1<<6)|(1<<7))
    run(1<<6)

    # Independent four-unit necks verify a strict gain from resplitting the vacuum.
    from itertools import product
    from math import prod
    colored=[row for row in product(range(4),repeat=4)
             if all(row.count(color)%2==0 for color in range(4))]
    laws=[]
    for erase in (False,True):
        groups=defaultdict(list)
        for row in colored:
            bare=tuple(i for i,c in enumerate(row) if c in (0,2))
            vac=tuple(i for i,c in enumerate(row) if c==1)
            key=bare if erase else (bare,vac)
            groups[key].append(any(c<2 for c in row) and any(c>=2 for c in row))
        pcounts=Counter()
        for v in groups.values():
            pcounts[F(sum(v),len(v))]+=len(v)
        law={v:F(cnt,len(colored)) for v,cnt in pcounts.items()}
        laws.append(law)
        print('one even neck, vacuum erased',erase,'p law',sorted(law.items()))
    for limit in (1,2,4,8,32):
        vals=[]
        for law in laws:
            val=sum(prod(law[p] for p in seq)*(1-(1-prod(seq))**limit)
                    for seq in product(law,repeat=4))
            vals.append(val)
        assert vals[1]>=vals[0]
        if limit>1:
            assert vals[1]>vals[0]
        print('four necks, L',limit,'fixed/erased',*(f'{float(x):.9f}' for x in vals))
    assert (1-laws[0][0])**4==F(19,20)**4 and 0 not in laws[1]

    from math import cosh, tanh, log, log10, log1p
    print('tree: k, log10(1/r), log10(1+relative_variance)')
    for k in (10,100,10000,1000000,10000000000):
        J=0.4*log(k)
        t=tanh(J)
        # c(s)=1 when s=0 and 2^(1-s) otherwise for an even bare total s.
        e_c2=4*(cosh(J/4)/cosh(J))**2-3/cosh(J)**2
        e_fail2=4*e_c2**2-3/cosh(J)**4
        var=max(0,e_fail2-(1-t**4)**2)
        print(k,f'{-4*k*log10(t):.8g}',f'{k*log1p(var/(t**8))/log(10):.8g}')

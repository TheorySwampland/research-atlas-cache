"""Orbit-size certificate for the six-loop completion list."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import factorial
import json


def edge(i,j):
    return (min(i,j),max(i,j))


@cache
def count(degree):
    """Count labelled graphs, always filling the least remaining vertex."""
    if not degree:
        return 1
    n=degree[0]
    tail=degree[1:]
    answer=0
    for c in combinations([i for i,a in enumerate(tail) if a],n):
        answer+=count(tuple(sorted(a-int(i in c) for i,a in enumerate(tail))))
    return answer


def check(graph):
    edges=set(edge(a,b) for a,b in graph)
    assert all(a!=b for a,b in edges)
    assert Counter(i for e in edges for i in e)=={i:4 for i in range(8)}
    cut=min(sum((a in c)!=(b in c) for a,b in edges)
            for k in range(2,5) for c in combinations(range(8),k))
    def relabel(p):
        return tuple(sorted(edge(p[a],p[b]) for a,b in edges))
    images={relabel(p) for p in permutations(range(8))}
    return dict(cut=cut, orbit=len(images), automorphisms=factorial(8)//len(images),
                representative=min(images))


def power(n):
    return {edge(i,(i+j)%n) for i in range(n) for j in [1,2]}


def family(labels):
    e=set(combinations(range(4),2))
    active=list(range(3))
    for k,z in enumerate(labels,4):
        a,b=[x for i,x in enumerate(active) if i!=z]
        e.remove(edge(a,b))
        e.update(edge(k,i) for i in active)
        active[z]=k
    e.update(edge(i,7) for i in active+[3])
    return e


def triangle_product():
    # K5 and octahedron share ports 0,1,2.
    e=set(combinations(range(5),2))
    e.update(set(combinations([0,1,2,5,6,7],2))-{(0,5),(1,6),(2,7)})
    return e-set(combinations(range(3),2))


def arms(lengths):
    # 0,1,2,3 are the two anchors, the moving point and infinity.
    edges=set()
    i=4
    for length in lengths:
        prev=1
        for j in range(length):
            edges.update({edge(i,prev),edge(i,0),edge(i,3)})
            prev=i
            i+=1
        edges.add(edge(prev,2))
    return edges


def main():
    cube_complement=(set(combinations(range(4),2))
                      |set(combinations(range(4,8),2))
                      |{(i,i+4) for i in range(4)})
    examples={"Z6":power(8),"C012":family((0,1,2)),
              "product":triangle_product(),"M":arms((1,1,1,1)),
              "L":arms((0,1,1,2)),"excluded":cube_complement}
    rows={k:check(g) for k,g in examples.items()}
    assert check(family((2,0,2)))["representative"]==rows["Z6"]["representative"]
    assert len(set(x["representative"] for x in rows.values()))==6
    assert all((x["cut"]>=6)==(k!="excluded") for k,x in rows.items())
    n=count((3,)*8)
    assert sum(x["orbit"] for x in rows.values())==n
    print(json.dumps({"labelled":n,"class":rows},separators=(",",":")))


if __name__=="__main__":
    main()

"""Check the terminal response, the previsible bond queries, and balanced-seam counting."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import math
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

from check_layer import partition


HERE = Path(__file__).resolve().parents[1] / "probe"
DRIVER = runpy.run_path(str(HERE / "separator-spin.py"))


def finite_fk():
    bases = [5, 8, 11, 7, 4]
    # The final two vertices have identical incidences and equal masses.
    sites = [*bases, 6, 6]
    direct = [(0,1,2,3),(1,2,1,5),(2,3,3,1),(3,4,1,7)]
    arms = [(0,2),(2,1),(4,3)]
    links = direct + [(i,v,n,0) for v in (5,6) for i,n in arms]
    beta = math.atanh(.2)
    graph = {"w": bases, "base": bases,
             "edges": [(i,j,n*beta) for i,j,n,_ in direct],
             "edge_bonus": [d for _,_,_,d in direct], "old_anchors": [0,3],
             "factors": [([(i,n*beta) for i,n in arms], 2, 12)]}
    # Within each retained-bond pattern accumulate unnormalized anchor responses.
    by_bits = {}
    norm = Q(0)
    largest = moment = old_max = Q(0)
    for bits in product((0,1),repeat=len(links)):
        edges = [(i,j) for bit,(i,j,_,_) in zip(bits,links) if bit]
        labels = partition(7,edges)
        weight = Q(2**len(set(labels))) * math.prod(Q(3,2)**n-1 for bit,(_,_,n,_) in zip(bits,links) if bit)
        sizes = Counter()
        for i, mass in enumerate(sites):
            sizes[labels[i]] += mass
        for bit,(i,_,_,d) in zip(bits,links):
            if bit:
                sizes[labels[i]] += d
        xs = [sizes[labels[i]] for i in range(5)]
        x = max(xs)
        norm += weight
        largest += weight*x
        moment += weight*x*x
        old_max += weight*max(xs[0],xs[3])
        sub = by_bits.setdefault(bits[:len(direct)],[Q(0)]*5)
        for i, v in enumerate(xs):
            sub[i] += weight*v
    fixed = [sum(row[i] for row in by_bits.values())/norm for i in range(5)]

    def after(queries):
        read = {}
        for bits, xs in by_bits.items():
            key = tuple(bits[k] for k in queries)
            row = read.setdefault(key,[Q(0)]*5)
            for i,v in enumerate(xs):
                row[i] += v
        return sum(max(row) for row in read.values())/norm

    q1 = max(after((e,)) for e in range(4))
    q2 = max(after(ef) for ef in combinations(range(4),2))
    return graph,fixed,q1,q2,largest/norm,old_max/norm,moment/norm


def check_solver(binary):
    g,fixed,q1,q2,largest,old,second = finite_fk()
    draws = 50000
    vals = DRIVER["solve"](binary,[DRIVER["encode"](g,draws,389,True)])[0]
    assert all(math.isclose(x,float(y),rel_tol=1e-12) for x,y in zip(vals[1:6],fixed))
    s,ss,sampled,sold,inc2,one,two = vals[-7:]
    assert math.isclose(one,float(q1),rel_tol=1e-12) and math.isclose(two,float(q2),rel_tol=1e-12)
    assert max(fixed) <= q1 <= q2 <= largest
    se = math.sqrt((ss-s*s/draws)/(draws*(draws-1)))
    assert abs(float(max(fixed))+s/draws-float(largest)) < 6*se
    assert abs(sampled/draws-float(max(fixed))) < .25
    assert abs(float(max(fixed[0],fixed[3]))+sold/draws-float(old)) < .16
    assert abs(float(max(fixed))**2+inc2/draws-float(second)) < 5.
    # A chain of length 64 also exercises vertex 63 and disconnected-spin symmetry.
    m = [1.+i%5 for i in range(64)]
    chain = {"w": m, "edges": [(i,i+1,.42) for i in range(63)], "old_anchors": [0,63]}
    vals = DRIVER["solve"](binary,[DRIVER["encode"](chain,0,1)])[0]
    assert vals[0] == 1
    for i in range(64):
        answer = sum(w*math.tanh(.42)**abs(i-j) for j,w in enumerate(m))
        assert math.isclose(vals[1+i],answer,rel_tol=1e-12)


def check_face_count():
    vertices = list(product(range(2), repeat=3))
    bonds = [(i,j) for i,j in combinations(range(8),2)
             if sum(a!=b for a,b in zip(vertices[i],vertices[j])) == 1]
    alpha = Q(1,4) # Test the sharper per-direction counting before adding directions.
    for mask in range(1 << len(bonds)):
        opened = [e for j,e in enumerate(bonds) if mask >> j & 1]
        labels = partition(8,opened)
        comp = {i for i,c in enumerate(labels) if c == labels[0]}
        inside = [(i,j) for i,j in opened if i in comp]
        assert len(inside)>=len(comp)-1
        for ax in range(3):
            small = min(sum(vertices[i][ax]==v for i in comp) for v in (0,1))
            if small < alpha*len(comp):
                assert sum(vertices[i][ax]!=vertices[j][ax] for i,j in inside) <= small


def check_cut_cost():
    # Many unit-strength passive paths need no individual strong physical bond.
    t = Q(1,5)
    direct_count = 2
    relay_counts = [(1,1,17),(1,4,3),(3,2,5),(4,6,2)]
    likelihood = Q(2,3)**direct_count
    capacity = direct_count
    for a,b,reps in relay_counts:
        def transmission(n):
            return (Q(3,2)**n-1)/(Q(3,2)**n+1)
        product_t = transmission(a)*transmission(b)
        likelihood *= ((1-product_t)/(1+product_t))**reps
        capacity += min(a,b)*reps
    assert likelihood <= Q(12,13)**capacity
    # The true FK disconnection probability is twice the spin disagreement.
    prob = 2*likelihood/(1+likelihood)
    assert prob <= 2*Q(12,13)**capacity
    assert (1-t*t)/(1+t*t) == Q(12,13)
    # Two-terminal wiring tilts only disconnected outcomes, by 1/2.
    weighted_close = (prob/2)/(1-prob+prob/2)
    assert 0 <= prob-weighted_close <= prob


if __name__ == "__main__":
    with TemporaryDirectory(prefix="check-seam-spin-") as t:
        binary = Path(t)/"test"
        subprocess.run(["c++","-std=c++20","-O2",HERE/"separator-spin.cpp","-o",binary],check=True)
        check_solver(binary)
    check_face_count()
    check_cut_cost()
    print("Verified marked FK responses, bond queries, cut capacity, and balanced-face counting on finite graphs.")

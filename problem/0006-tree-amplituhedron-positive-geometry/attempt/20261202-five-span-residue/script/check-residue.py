"""Exact signed residue fixture for the five-span branch at (k,n)=(4,9)."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
from sys import argv

triple = "--triple" in argv

one = {(0, 0): 1}


def add(a, b):
    c = a.copy()
    for ij, v in b.items():
        c[ij] = c.get(ij, 0) + v
        if c[ij] == 0:
            del c[ij]
    return c


def times(a, b):
    c = {}
    for (i, j), v in a.items():
        for (k, l), w in b.items():
            ij = i + k, j + l
            c[ij] = c.get(ij, 0) + v * w
    return {ij: v for ij, v in c.items() if v}


def scale(a, v):
    return {ij: v * w for ij, w in a.items() if v * w}


def det(a):
    u = {}
    for p in permutations(range(len(a))):
        v = one
        for i, j in enumerate(p):
            v = times(v, a[i][j])
        sg = (-1) ** sum(x > y for x, y in combinations(p, 2))
        u = add(u, scale(v, sg))
    return u


def constant_det(cols):
    return det([[{(0, 0): x} if x else {} for x in c] for c in cols]).get((0, 0), 0)


def v(t, dim):
    return [t**i for i in range(dim)]


n = 9
z = [v(i, 8) for i in range(1, 10)]
kap = [(-1)**j * comb(8, j) for j in range(n)]
assert all(sum(k * c[i] for k, c in zip(kap, z)) == 0 for i in range(8))


def source_cols(x, y):
    if triple:
        # Start in rotated order 234567891, undo the signed shift.
        c = [v(i, 4) for i in range(1, 4)]
        d = 100
        c += [[d*d, 4*d*d+h*d, 16*d*d+8*h*d+h*h, 64*d*d+48*h*d+12*h*h]
              for h in range(1, 7)]
        c[3][-1] -= x
        c[-1][-1] += y
        return [[-a for a in c[-1]]] + c[:-1]
    c = [v(i, 4) for i in range(1, 6)]
    dv = [0, 1, 12, 108]
    c += [[u + h * d for u, d in zip(v(6, 4), dv)] for h in range(1, 5)]
    c[-1] = [a - x*b + y*d for a, b, d in zip(c[-1], c[0], c[4])]
    return c


tiny = F(1, 10**9)
counts = (111, 121, 121, 125) if triple else (105, 117, 117, 120)
for (x, y), positive in zip([(0, 0), (tiny, 0), (0, tiny), (tiny, tiny)], counts):
    c = source_cols(x, y)
    minors = [constant_det([c[i] for i in j]) for j in combinations(range(n), 4)]
    assert min(minors) >= 0 and sum(w > 0 for w in minors) == positive


def affine(values):
    a, b, c = values
    return {ij: v for ij, v in zip([(0, 0), (1, 0), (0, 1)], [a, b-a, c-a]) if v}


def fiber_row(j):
    inds = sorted((j+i) % n for i in range(4))
    evaluations = []
    for x, y in ((0, 0), (1, 0), (0, 1)):
        c = source_cols(x, y)
        cc = [c[i] for i in inds]
        constant = constant_det(cc)
        row = []
        for q in range(4):
            tweaked = [[val+(kap[i] if q==l else 0) for l, val in enumerate(c[i])]
                       for i in inds]
            row.append(constant_det(tweaked)-constant)
        evaluations.append(row+[constant])
    return [affine(w) for w in zip(*evaluations)]


h = [fiber_row(j) for j in range(n)]
edges = [(i, (i+1) % n) for i in range(n)]
facets = {frozenset(a+b) for a,b in combinations(edges,2) if len(set(a+b)) == 4}
fixtures = {}


def terms(j):
    if j not in fixtures:
        a = det([h[i][:4] for i in j])
        assert a
        bs = [det([h[i] for i in j+(q,)]) for q in range(n) if q not in j]
        assert all(bs)
        fixtures[j] = a, bs
    return fixtures[j]


def val(poly, perm):
    lead = min(poly, key=lambda ij: tuple(ij[i] for i in perm))
    return tuple(lead[i] for i in perm), poly[lead]


def coef(a, bs, perm):
    (ax, ay), v = val(a, perm)
    rows = [val(b, perm) for b in bs]
    ox, oy, c = 4*ax, 4*ay, F(v**4 if v > 0 else -v**4)
    for (bx, by), w in rows:
        ox -= bx
        oy -= by
        c /= w
    assert ox >= -1
    if ox != -1:
        return 0
    assert oy >= -1
    return c if oy == -1 else 0


def mapped(p):
    # Middle bracket vanishes at u=0, generic w.
    a, b = 6772211712000000, 270888468480000
    out = {}
    for (i,j), v in p.items():
        for k in range(i+1):
            out = add(out, {(k, i+j-k): v*b**i*a**j*comb(i,k)*(-1)**(i-k)})
    return out


expected = F(173746581464422620741350736392261,
             195179354814413930616707103316004595329654784000000000000)
if triple:
    expected = F(
        142860021060697402581831769387696958573250371385095015580028146552527149968608407,
        47297305699235577228252129193088848670914860331239838481396950386623531631607902357931955655691302380503761930977280000000000000000000000000000000,
    )
for point in range(n):
    poles = [tuple(sorted(set(range(n))-f-{point})) for f in facets if point not in f]
    assert len(poles) == 15
    for perm in ((0,1),(1,0)):
        numbers = [coef(*terms(pole), perm) for pole in poles]
        assert sum(bool(x) for x in numbers) == (10 if triple else 6)
        assert sum(numbers) == expected, (point, perm, sum(numbers))
    if triple:
        continue
    middle = []
    for pole in poles:
        a, bs = terms(pole)
        # Keep the sign fixed on the positive wedge when changing coordinates.
        sign = 1 if val(a, (0, 1))[1] > 0 else -1
        assert sign == (1 if val(a, (1, 0))[1] > 0 else -1)
        (au, aw), ac = val(mapped(a), (0, 1))
        u, w, c = 4*au, 4*aw, F(sign*ac**4)
        for b in bs:
            (bu, bw), bc = val(mapped(b), (0, 1))
            u, w, c = u-bu, w-bw, c/bc
        assert u >= -1
        if u == -1:
            assert w == 0  # first residue is regular, not identically zero
            middle.append(c)
    assert middle == [F(49, 67517584299875605250865912348672000000000000)]
print("9 fans, both orders:", expected)
if not triple:
    print("Middle divisor: simple pole; its residue is regular along the ridge.")


def check_owner():
    point = 5  # Pull from cyclic-polytope vertex 6.
    poles = sorted(tuple(sorted(set(range(n)) - f - {point})) for f in facets if point not in f)
    negative_counts = []
    owner_ratio = None
    for j in poles:
        a, bs = terms(j)
        contribution = coef(a, bs, (0, 1))
        if not contribution:
            continue
        assert a.get((0, 0))
        outside = [i for i in range(n) if i not in j]
        assert [i for i, b in zip(outside, bs) if not b.get((0, 0))] == [5]
        d6 = bs[outside.index(5)]
        assert all(i >= 1 and j >= 1 for i, j in d6) and d6.get((1, 1))
        counts = []
        for x, y in [(0, 0), (tiny, tiny)]:
            def ev(poly):
                return sum(c*x**i*y**k for (i, k), c in poly.items())

            rows = [list(map(ev, h[i])) for i in j]
            lam = [F(constant_det([[r[i] if i != u else -r[-1] for i in range(4)]
                                   for r in rows]))/ev(a) for u in range(4)]
            lift = [[w+kap[i]*lam[q] for q, w in enumerate(c)]
                    for i, c in enumerate(source_cols(x, y))]
            counts.append(sum(constant_det([lift[i] for i in rows]) < 0
                              for rows in combinations(range(n), 4)))
        negative_counts.append(counts)
        if counts == [0, 0]:
            assert owner_ratio is None
            owner_ratio = contribution/expected
    assert negative_counts == [[0, 0], [5, 5], [43, 53], [7, 8], [38, 44], [31, 46]]
    assert owner_ratio == F(11473438213126066571257883554217224000, 607591795381085904732503525163736717)
    print("Only positive contributing lift, ratio to total:", owner_ratio)


if not triple:
    check_owner()


def check_reduced_fiber():
    cols = source_cols(0, 0)
    f, e, a, b, c, d = [cols[i-1] for i in (1, 5, 6, 7, 8, 9)]
    delta0 = constant_det([f, e, b, c])

    def augmented5(inds, x, y):
        s = source_cols(x, y)
        return constant_det([s[i-1] + [kap[i-1]] for i in inds])

    xi_num = augmented5((1, 5, 7, 8, 6), 0, 0)
    zeta_num = augmented5((1, 5, 7, 8, 9), 0, 0)
    sign = -1 if xi_num*zeta_num*delta0 > 0 else 1
    assert (F(xi_num, delta0), F(zeta_num, delta0)) == (-120, 45)
    p1 = augmented5((1, 6, 7, 8, 9), 0, 1)
    p5 = augmented5((5, 6, 7, 8, 9), 1, 0)
    assert p1 == p5 == 12000

    L = (1, 2, 3, 4, 8, 9)
    pair = {(1, 2), (1, 4), (2, 8), (3, 4), (4, 8), (8, 9)}
    poles = [tuple(sorted(set(range(n))-facet-{5}))
             for facet in facets if 5 not in facet]
    reduced = {}

    def ridge_minor(i, t):
        lam = [x*t[0]+y*t[1] for x, y in zip(b, c)]
        inds = sorted((i-1+j) % n for j in range(4))
        return constant_det([[x + kap[j]*u for x, u in zip(cols[j], lam)]
                             for j in inds])

    gradients = {i: tuple(ridge_minor(i, t)-ridge_minor(i, (0, 0))
                          for t in ((1, 0), (0, 1))) for i in L}
    for j in poles:
        aj, bs = terms(j)
        assert aj.get((0, 0))
        outside = [i for i in range(n) if i not in j]
        assert [i for i, poly in zip(outside, bs) if not poly.get((0, 0))] == [5]
        b6 = bs[outside.index(5)]
        if not {4, 6}.issubset(j):
            assert b6.get((1, 0)) or b6.get((0, 1))
            continue
        i, l = ij = tuple(q+1 for q in j if q not in (4, 6))
        u, v = gradients[i]
        w, z = gradients[l]
        di, dl = ridge_minor(i, (0, 0)), ridge_minor(l, (0, 0))
        g = u*z-v*w
        t = (F(-di*z+v*dl, g), F(w*di-u*dl, g))
        assert ridge_minor(i, t) == ridge_minor(l, t) == 0
        q = 1 + kap[6]*t[0] + kap[7]*t[1]
        value = F(sign, abs(g)*p1*p5)/q
        for q in set(L)-set(ij):
            value /= ridge_minor(q, t)
        reduced[ij] = value
        assert value == coef(aj, bs, (0, 1)) == coef(aj, bs, (1, 0))
    assert set(reduced) == pair and sum(reduced.values()) == expected
    print("Six two-dimensional terms match their full four-dimensional residues individually.")


if not triple:
    check_reduced_fiber()


def check_projected_wall(lo, hi, active, delta, normalized):
    cols = source_cols(0, 0)
    cols[hi-1] = cols[lo-1][:]
    values = [constant_det([cols[j] for j in inds]) for inds in combinations(range(9), 4)]
    assert min(values) == 0 and sum(v > 0 for v in values) == 84

    def cyclic(i):
        return tuple(sorted((i-1+j) % 9+1 for j in range(4)))

    def normal_gradient(inds):
        return [constant_det([[int(q==j) for q in range(4)] if i==hi else cols[i-1]
                              for i in inds]) for j in (1, 2, 3)]

    basis = [normal_gradient(cyclic(i)) for i in active]
    assert constant_det(basis) == delta
    retained = (1, 2, 3, 4, 5, 6, 9)
    hit = []
    for inds in combinations(retained, 4):
        val = constant_det([cols[i-1] for i in inds])
        if not {lo, hi}.issubset(inds):
            assert val > 0
            continue
        assert val == 0
        g = normal_gradient(inds)
        coeff = tuple(F(constant_det([g if i==j else u for j,u in enumerate(basis)]), delta)
                      for i in range(3))
        assert all(x >= 0 for x in coeff) and any(coeff)
        if inds not in tuple(map(cyclic, active)) and 0 in coeff:
            # A row with a zero can be supported by two basis rows with at least one
            # other column in common: all three functionals annihilate that column.
            supported = [set(cyclic(i)) for i,x in zip(active, coeff) if x]
            assert len(supported) == 2
            assert (set.intersection(set(inds), *supported) - {lo, hi})
        hit.append(coeff)
    assert len(hit) == 10

    b, c = cols[6:8]
    L = (1, 2, 3, 4, 8, 9)

    def eval_at(i, t):
        return constant_det([[x + kap[j-1]*(t[0]*u + t[1]*v)
                              for x,u,v in zip(cols[j-1], b, c)] for j in cyclic(i)])

    h = {i: eval_at(i, (0, 0)) for i in L}
    grad = {i: [eval_at(i,t)-h[i] for t in ((1,0),(0,1))] for i in L}
    assert set(active) == {i for i in L if h[i]==0}
    cross = [constant_det([grad[i],grad[j]]) for i,j in zip(active, active[1:]+active[:1])]
    assert tuple(cross) == normalized and all(x<0 for x in cross)
    incidents = []
    for i,j in ((1,2),(1,4),(2,8),(3,4),(4,8),(8,9)):
        u,v=grad[i]
        w,z=grad[j]
        g=u*z-v*w
        assert g
        t=(F(v*h[j]-z*h[i],g), F(w*h[i]-u*h[j],g))
        assert 1+kap[6]*t[0]+kap[7]*t[1]
        zeros=tuple(k for k in L if eval_at(k,t)==0)
        if len(zeros)>2:
            incidents.append(((i,j),zeros,t))
    assert incidents == [((1,2),active,(0,0))]
    print(f"Projected {lo}||{hi} wall: one pole from the (1,2) root, triangle collapses.")


if not triple:
    check_projected_wall(3,4,(1,2,3),-8928,(-48771072,-23623488,-27179712))
    check_projected_wall(2,3,(1,2,9),-82944,(-11943936,-199065600,-597196800))


def check_full_fiber_wall():
    cols = source_cols(0, 0)
    cols[4] = [x+F(2*a-b,100) for x,a,b in zip(cols[3],cols[5],cols[6])]
    for inds in combinations(range(1,10),4):
        minor = constant_det([cols[j-1] for j in inds])
        zero = sum(j>=6 for j in inds)>=3 or {4,5}.issubset(inds) and inds[2]>=6
        assert minor == 0 if zero else minor > 0

    L = (1,2,3,4,8,9)
    u0, v0 = cols[6:8]
    base = constant_det([cols[0],cols[1],u0,v0])
    assert base > 0

    def value(i,t):
        inds = sorted((i-1+j)%9+1 for j in range(4))
        c = [[x+kap[j-1]*(u*t[0]+v*t[1]) for x,u,v in zip(cols[j-1],u0,v0)]
             for j in inds]
        # D4/[c4,c5,u0,v0] extends to the coefficient of the exterior
        # pair (6,7) in the fixed exterior basis.
        if i == 4:
            return F(constant_det([cols[0],cols[1],*c[2:]]),base)
        return constant_det(c)

    h = {i:value(i,(0,0)) for i in L}
    G = {i:[value(i,t)-h[i] for t in ((1,0),(0,1))] for i in L}
    total = F(0)
    for i,j in ((1,2),(1,4),(2,8),(3,4),(4,8),(8,9)):
        u,v=G[i]
        w,z=G[j]
        g=u*z-v*w
        assert g
        t=(F(v*h[j]-z*h[i],g),F(w*h[i]-u*h[j],g))
        q=1+kap[6]*t[0]+kap[7]*t[1]
        assert q
        contrib=F(1,abs(g)*q)
        for l in set(L)-{i,j}:
            assert value(l,t)
            contrib/=value(l,t)
        total+=contrib
    assert total
    print("45 exterior-quotient wall: full-dimensional positive fiber; nonzero six-term H coefficient:",total)


if not triple:
    check_full_fiber_wall()


def check_meeting_of_ridges():
    cols = source_cols(0, 0)
    cols[4] = [-x+100*(2*a-b) for x,a,b in zip(cols[0],cols[5],cols[6])]
    for inds in combinations(range(1,10),4):
        m=constant_det([cols[j-1] for j in inds])
        zero=sum(j>=6 for j in inds)>=3 or {1,5}.issubset(inds) and inds[2]>=6
        assert m == 0 if zero else m>0

    L=(1,2,3,4,8,9)
    b,c=cols[6:8]
    positive = [set(I) for I in combinations(range(1,10),4)
                if constant_det([cols[j-1] for j in I]) > 0]
    edge = [(i,i%9+1) for i in range(1,10)]
    support = {frozenset(a+b) for a,b in combinations(edge,2) if len(set(a+b)) == 4}
    assert {tuple(sorted(S)) for S in support if not any(not (S & I) for I in positive)} == {
        (1,2,3,4), (1,2,4,5), (2,3,4,5)
    }
    assert constant_det([cols[0],cols[4],b,c])==0
    assert constant_det([cols[0],cols[1],b,c])>0

    def value(i,t):
        inds=sorted((i-1+j)%9+1 for j in range(4))
        return constant_det([[x+kap[j-1]*(u*t[0]+v*t[1]) for x,u,v in zip(cols[j-1],b,c)]
                             for j in inds])

    h={i:value(i,(0,0)) for i in L}
    G={i:[value(i,t)-h[i] for t in ((1,0),(0,1))] for i in L}
    total=F(0)
    for i,j in ((1,2),(1,4),(2,8),(3,4),(4,8),(8,9)):
        a,b_=G[i]
        w,z=G[j]
        g=a*z-b_*w
        assert g
        t=(F(b_*h[j]-z*h[i],g),F(w*h[i]-a*h[j],g))
        q=1+kap[6]*t[0]+kap[7]*t[1]
        assert q
        contrib=F(1,abs(g)*q)
        for l in set(L)-{i,j}:
            assert value(l,t)
            contrib/=value(l,t)
        total+=contrib
    assert total == F(4085404189355221764127496248423231,
                      56902529633327267952084005915238428387393117760000000000)
    print("15 quotient wall at intersection of real ridges: regular reduced coefficient",total)


if not triple:
    check_meeting_of_ridges()


def check_contact_orders():
    """Full three-normal calculation at the common contact, not the 2D formula."""
    base=source_cols(0,0)
    base[4]=[-x+100*(2*a-b) for x,a,b in zip(base[0],base[5],base[6])]
    # Variables, in array order: x,y,h. On y=0, the second outer bracket
    # vanishes precisely at x=0 or h=0.
    u=(0,0,0)
    section=[[{u:v} for v in col] for col in base]
    for j in range(4):
        section[4][j][(0,0,1)] = base[1][j]
        section[8][j][(1,0,0)] = -base[0][j]
        section[8][j][(0,1,0)] = base[1][j]

    def mul(a,b):
        c={}
        for I,v in a.items():
            for J,w in b.items():
                T=tuple(i+j for i,j in zip(I,J))
                c[T]=c.get(T,0)+v*w
        return {I:v for I,v in c.items() if v}

    def d3(a):
        d={}
        for p in permutations(range(len(a))):
            v={u:1}
            for i,j in enumerate(p):
                v=mul(v,a[i][j])
                if not v:
                    break
            d=add(d,scale(v,(-1)**sum(i>j for i,j in combinations(p,2))))
        return d

    def line(i):
        inds=sorted((i+j)%9 for j in range(4))
        cols=[section[j] for j in inds]
        h0=d3(cols)
        h=[]
        for j in range(4):
            cols2=[[add(v,{u:kap[k]}) if l==j else v for l,v in enumerate(col)]
                   for col,k in zip(cols,inds)]
            h.append(add(d3(cols2),scale(h0,-1)))
        return h+[h0]

    def sign_interior(poly):
        # x=2h^2,y=h^3 lies in the positive wedge on the five-span side.
        vals={}
        for (i,j,k),v in poly.items():
            w=2*i+3*j+k
            vals[w]=vals.get(w,0)+2**i*v
        val=vals[min(k for k,v in vals.items() if v)]
        return 1 if val>0 else -1

    strict = 0
    for inds in combinations(range(9),4):
        poly = d3([section[i] for i in inds])
        diag = {}
        for (i,j,k), coeff in poly.items():
            w = 2*i+3*j+k
            diag[w] = diag.get(w,0)+2**i*coeff
        if any(diag.values()):
            strict += 1
            assert diag[min(w for w in diag if diag[w])] > 0
    assert strict == 120
    h=[line(i) for i in range(9)]

    def residue(j, perm):
        a=d3([h[i][:4] for i in j])
        terms=[d3([h[i] for i in j+(q,)]) for q in range(9) if q not in j]
        assert a and all(terms)
        first = 4*min(I[1] for I in a)-sum(min(I[1] for I in p) for p in terms)
        if first == -1:
            for p in terms:
                ymin = min(I[1] for I in p)
                leading = [(i,k) for (i,j,k) in p if j == ymin]
                assert (min(i for i,k in leading), min(k for i,k in leading)) in leading
        (i,j,k), av=val(a,perm)
        exp=[4*i,4*j,4*k]
        co=F(sign_interior(a)*av**4)
        for term in terms:
            e,w=val(term,perm)
            for r in range(3):
                exp[r]-=e[r]
            co/=w
        assert exp[0] >= -1
        if exp[0] != -1:
            return 0
        assert exp[1] >= -1
        if exp[1] != -1:
            return 0
        assert exp[2] >= -1
        return co if exp[2] == -1 else 0

    target = F(4085404189355221764127496248423231,
               131103428275186025361601549628709339004553743319040000000000000000)
    for v in range(9):
        ps=[tuple(sorted(set(range(n))-f-{v})) for f in facets if v not in f]
        ah=[residue(j,(1,0,2)) for j in ps]
        ax=[residue(j,(1,2,0)) for j in ps]
        assert sum(map(bool,ah))==sum(map(bool,ax))==6
        assert sum(ah)==sum(ax)==target
    print("Contact, 9 fans and both branches:",target)


if not triple:
    check_contact_orders()

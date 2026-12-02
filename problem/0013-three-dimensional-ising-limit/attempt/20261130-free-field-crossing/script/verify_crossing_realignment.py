"""Exact realignment, Gaussian fixture and fixed-chaos norm checks.

Run with uv run --no-project python script/verify_crossing_realignment.py.
The dimension-independent inequalities are proved in the companion notes.
"""
import json
from itertools import combinations_with_replacement, product
from math import factorial
import sympy as sp

checks = []


def check(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


def eq(name, lhs, rhs):
    check(name, sp.simplify(lhs - rhs) == 0)


def basis(m, degree):
    return [tuple(t.count(i) for i in range(m))
            for t in combinations_with_replacement(range(m), degree)]


def norm(alpha):
    return sp.prod(factorial(k) for k in alpha)


def realign(matrix, m, n):
    return sp.Matrix(m*n, m*n,
                     lambda i, j: matrix[(i//n)*m+j//n, (i % n)*n+j % n])


def sharp_countermodel(eta):
    ident = sp.eye(2)
    projection = sp.diag(1, 0)
    u = sp.Matrix(1, 4, list(ident))
    v = -(1-eta)*sp.Matrix(1, 4, list(projection))
    even = u.T*v
    moved = realign(even, 2, 2)
    odd = sp.kronecker_product(ident, ident-projection)
    error = -eta*sp.kronecker_product(ident, projection)
    check(f'eta={eta}: tail-stable identity', odd == sp.eye(4)+moved+error)
    check(f'eta={eta}: rank counterexample', odd.rank()+even.rank() == 3)
    completion = u.row_join(v)
    check(f'eta={eta}: positive completion',
          completion.T*completion == (u.T*u).row_join(even).col_join(
              even.T.row_join(v.T*v)))
    eq(f'eta={eta}: sharp negative price', sp.trace(moved*moved),
       (4-odd.rank())*(1-eta)**2)
    eq(f'eta={eta}: native Frobenius price', sp.trace(even.T*even),
       sp.trace(moved.T*moved))
    eq(f'eta={eta}: error norm', sp.trace(error.T*error), 2*eta**2)


def weighted_block_check(weights):
    m = len(weights)
    b1, b2, b3 = basis(m, 1), basis(m, 2), basis(m, 3)
    a = sp.zeros(len(b3), m*len(b2))
    c = sp.zeros(len(b1), m*len(b2))
    for i, w in enumerate(weights):
        for j, occupation in enumerate(b2):
            target = list(occupation)
            target[i] += 1
            a[b3.index(tuple(target)), i*len(b2)+j] = w*sp.sqrt(occupation[i]+1)
            if occupation[i]:
                target[i] -= 2
                c[b1.index(tuple(target)), i*len(b2)+j] = w*sp.sqrt(occupation[i])
    total2 = sum(w*w for w in weights)
    total4 = sum(w**4 for w in weights)
    check(f'weighted m{m}: creation block', a*a.T == sp.diag(*[
        sum(occupation[i]*weights[i]**2 for i in range(m)) for occupation in b3]))
    check(f'weighted m{m}: contraction block', c*c.T == sp.diag(*[
        total2+sum(occupation[i]*weights[i]**2 for i in range(m))
        for occupation in b1]))
    off = c*a.T
    check(f'weighted m{m}: commutator block', off*off.T == sp.diag(*[
        2*total4+4*sum(occupation[i]*weights[i]**4 for i in range(m))
        for occupation in b1]))


def fixture(m):
    b2 = basis(m, 2)
    odd = basis(m, 1) + basis(m, 3)
    n = len(b2)
    B = sp.zeros(len(odd), m*n)
    A = sp.zeros(n, m*m)
    F = sp.zeros(n, n*n)
    for i, (j, a) in product(range(m), enumerate(b2)):
        col = i*n+j
        q = list(a)
        q[i] += 1
        B[odd.index(tuple(q)), col] += 1
        if a[i]:
            q = list(a)
            q[i] -= 1
            B[odd.index(tuple(q)), col] += a[i]
    for i, j in product(range(m), repeat=2):
        a = tuple(int(k == i) + int(k == j) for k in range(m))
        A[b2.index(a), i*m+j] += 1
    for (ia, a), (ib, b) in product(enumerate(b2), repeat=2):
        for i in range(m):
            if a[i] and b[i]:
                q = tuple(a[k]+b[k]-2*int(k == i) for k in range(m))
                F[b2.index(q), ia*n+ib] += a[i]*b[i]
    Dodd = sp.diag(*[norm(a) for a in odd])
    S = sp.diag(*[norm(a) for a in b2])
    C = sp.kronecker_product(sp.eye(m), S)
    O = B.T*Dodd*B
    E = A.T*S*F
    realigned = sp.zeros(m*n)
    for a, c, b, d in product(range(m), range(m), range(n), range(n)):
        realigned[a*n+b, c*n+d] = E[a*m+c, b*n+d]
    check(f'm{m}: independent Wick crossing', O == C+realigned)
    ro = B.rank()
    re = E.rank()
    check(f'm{m}: odd rank', ro == sp.binomial(m+2, 3)+m)
    check(f'm{m}: even rank', re == n)
    x = sp.symbols('x')
    # This rational matrix is similar to the orthonormal BB^dagger.
    BB = B*C.inv()*B.T*Dodd
    cp = sp.factor(BB.charpoly(x).as_expr())
    expected = (x-3)**(sp.binomial(m+2, 3)-m)*(x*x-(m+4)*x+m-1)**m
    eq(f'm{m}: odd exact spectrum', cp, expected)
    hs2 = sum(E[a*m+c,b*n+d]**2/(S[b,b]*S[d,d])
              for a,c,b,d in product(range(m),range(m),range(n),range(n)))
    eq(f'm{m}: whitened even Frobenius', hs2, 2*m*(m*m+3*m+4))
    eq(f'm{m}: odd trace', sp.trace(BB), n*(m+4))
    eq(f'm{m}: odd trace square', sp.trace(BB*BB), sp.Rational(m,2)*(5*m*m+21*m+24))
    # Common even maps have positive Gram completions by construction.
    hsig = A*A.T*S
    heps = F*sp.kronecker_product(S.inv(),S.inv())*F.T*S
    eq(f'm{m}: sigma even spectrum', hsig.charpoly(x).as_expr(), (x-2)**n)
    eq(f'm{m}: epsilon common even spectrum', heps.charpoly(x).as_expr(),
       (x-(4*m+4))*(x-(2*m+4))**(n-1))
    return {'m':m, 'n':n, 'central_rank':m*n, 'odd_rank':int(ro),
            'native_even_rank':int(re), 'unweighted_rank_sum':int(ro+re),
            'odd_spectrum_polynomial':str(cp), 'even_frobenius_squared':str(hs2)}


sharp_countermodel(sp.S.Zero)
sharp_countermodel(sp.Rational(1, 4))
weighted_block_check([sp.S.One, sp.Rational(1, 2)])
weighted_block_check([sp.S.One, sp.Integer(2), sp.Integer(3)])

# Whitening acts on every external slot, not on one matrix cut only.
test_even = sp.Matrix(4, 4, list(range(1, 17)))
ws, wt = sp.diag(1, sp.sqrt(2)/2), sp.diag(sp.sqrt(3)/3, sp.sqrt(5)/5)
local_white = sp.kronecker_product(ws, wt)
even_white = sp.kronecker_product(ws, ws)*test_even*sp.kronecker_product(wt, wt)
check('product whitening respects realignment',
      sp.simplify(realign(even_white, 2, 2)
                  -local_white*realign(test_even, 2, 2)*local_white) == sp.zeros(4))

result = [fixture(m) for m in (2,3,4)]
check('four mode strict counterexample', result[-1]['unweighted_rank_sum'] < result[-1]['central_rank'])
negative_budget = 16+4*(sp.sqrt(13)-3)**2
eq('negative budget simplification', negative_budget, 104-24*sp.sqrt(13))
check('negative witness certifies 23', 22 < 40-negative_budget < 23)
eq('four mode Frobenius', sp.Integer(result[-1]['even_frobenius_squared']), 256)
m = sp.symbols('m', positive=True)
eq('general rank deficit', m*m*(m+1)/2-(m*(m+1)*(m+2)/6+m+m*(m+1)/2),
   m*(2*m*m-3*m-11)/6)
U = lambda a,s,t: (s+4*a+sp.sqrt((s-2*a)**2+8*t+16*a*a))/2
eq('damping bound recovers exact finite mode norm', U(1,m,m),
   (m+4+sp.sqrt(m*m+4*m+20))/2)
r = sp.sqrt(2)-1
s = sp.simplify(r*(1+r*r)/(1-r*r)**2)
t = sp.simplify(r*r*(1+r**4)/(1-r**4)**2)
eq('crossing damping trace square', s, sp.sqrt(2)/2)
eq('crossing damping trace fourth', t, sp.Rational(3,16))
u = sp.simplify(U(r,s,t))
eq('crossing damping bound', u, -2+9*sp.sqrt(2)/4+sp.sqrt(58-38*sp.sqrt(2))/2)
check('crossing bound below 9/4', u < sp.Rational(9,4))
check('rational proof of last bound', 219**2-2*154**2 == 529)
print(json.dumps({'status':'pass', 'checks':len(checks), 'check_name':checks,
    'scope':'Finite Gaussian mode-algebra fixture; no claim of a complete local CFT or interacting sewing bound.',
    'fixture':result,
    'negative_spectrum_budget_m4':str(sp.simplify(negative_budget)),
    'negative_spectrum_rank_certificate_m4':23,
    'damped_mode_bound_at_crossing':str(u)}, indent=2))

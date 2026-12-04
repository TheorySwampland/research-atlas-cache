"""Finite binary-form support tests for the permutation-invariant cuts."""

from math import comb, log2
from itertools import product
from fractions import Fraction
import json

import sympy as sp


def signed_transform(n):
    cols = []
    for j in range(n+1):
        # Polynomial coefficients, in the unnormalized monomial basis.
        cols.append(sp.Matrix([
            sp.Rational(comb(n,j), 2**n)*sum(
                comb(n-j, t-k)*3**(t-k)*comb(j,k)*(-1)**k
                for k in range(max(0,t-(n-j)),min(t,j)+1))
            for t in range(n+1)]))
    return sp.Matrix.hstack(*cols)


def native_transform_test(n):
    m = signed_transform(n)
    # Every tensor entry uses the exact (off/on Bell) by
    # (symmetric/alternating) local matrix [[1,1],[3,-1]]/2.
    count = 0
    for t in range(n+1):
        sums = [0]*(n+1)
        for word in product((0,1),repeat=n):
            term = 1
            for a in word[:t]:
                term *= -1 if a else 3
            sums[sum(word)] += term
        for j in range(n+1):
            assert m[t,j] == sp.Rational(comb(n,t)*sums[j],2**n)
            count += 1
    return count


def solve_supports(n):
    v = [comb(n,j)*3**(n-j) for j in range(n+1)]
    m = signed_transform(n)
    cross = -sp.diag(*(comb(n,j) for j in range(n+1)))
    want = sp.Matrix([comb(n,j) for j in range(n+1)])
    thresholds = sorted({0,*v})
    checks = 0
    first_common = None
    for ra,rz in product(thresholds,repeat=2):
        ix = [i for i,x in enumerate(v) if x<=ra]
        iy = [i for i,x in enumerate(v) if x<=rz]
        columns = [m[:,i] for i in ix]+[cross[:,i] for i in iy]
        T = sp.Matrix.hstack(*columns) if columns else sp.zeros(n+1,0)
        rank = T.rank()
        assert rank == min(n+1,len(columns))
        soluble = rank == T.row_join(want).rank()
        assert soluble == (len(columns)>=n+1)
        checks += 1
        if first_common is None and soluble and ra==rz:
            solution, params = T.gauss_jordan_solve(want)
            vector = solution.subs({p:0 for p in params})
            assert T*vector == want
            rank_a = sum(v[i] for k,i in enumerate(ix) if vector[k])
            rank_z = sum(v[i] for k,i in enumerate(iy) if vector[len(ix)+k])
            assert max(rank_a,rank_z) <= (n+1)*ra
            first_common = {"n":n, "individual_level_threshold":ra,
                            "interpolated_ranks":[rank_a,rank_z]}
    return checks,first_common


def entropy_gap(x):
    first = x*log2(4*x) if x else 0
    second = (1-x)*log2(4*(1-x)/3) if x<1 else 0
    return first+second


def root(f, left, right):
    for _ in range(75):
        mid = (left+right)/2
        if (f(left)<0)==(f(mid)<0):
            left = mid
        else:
            right = mid
    return (left+right)/2


def width(delta):
    lower = root(lambda x:entropy_gap(x)-delta,0,.25) if delta<entropy_gap(0) else 0
    upper = root(lambda x:entropy_gap(x)-delta,.25,1)
    return upper-lower


def rational_log2(x):
    """Enclose log2(x) via log(y)=2 atanh((y-1)/(y+1)), 1<=y<=2."""
    def ln_unit(y):
        ratio = (y-1)/(y+1)
        lo = sum(2*ratio**j/j for j in range(1,40,2))
        hi = lo+2*ratio**41/(41*(1-ratio**2))
        return lo,hi

    y = Fraction(x)
    exponent = 0
    while y < 1:
        y *= 2
        exponent -= 1
    while y >= 2:
        y /= 2
        exponent += 1
    low,high = ln_unit(y)
    base_lo,base_hi = ln_unit(Fraction(2))
    return exponent + low/base_hi, exponent + high/base_lo


def level_exponent(p):
    # h(p)=p log2(1/p)+(1-p)log2(3/(1-p)).
    first = rational_log2(1/p)
    second = rational_log2(3/(1-p))
    return tuple(p*a+(1-p)*b for a,b in zip(first,second))


def check_positive_bound():
    low,high = Fraction("1.58740105"),Fraction("1.58740106")
    assert low**3 < 4 < high**3
    l_hi = Fraction("0.000202")
    k_lo,k_hi = Fraction("0.6079920"),Fraction("0.6079921")
    assert level_exponent(l_hi)[0] > high
    assert level_exponent(k_lo)[0] > high
    assert level_exponent(k_hi)[1] < low
    def v(k):
        return (Fraction(3,4)-k)/(1-k)
    assert v(k_hi)-Fraction(5,4)*l_hi > Fraction("0.361")
    assert v(k_lo) < Fraction("0.363")
    assert k_lo/(3-2*k_lo)>Fraction(1,3) and k_hi/(3-2*k_hi)<Fraction(1,2)
    # p_*(1-p_*) > 2/9 > 1/5. v decreases in k, and h decreases above 1/4.
    rounded = Fraction("1.95533")
    assert level_exponent(v(k_lo))[0] > rounded

    # Independently check the Bernstein expectation identity (5) for the
    # symmetric signed transform on each basis spectrum and rational tilt.
    count = 0
    for n in range(1,8):
        m = signed_transform(n)
        for p in (sp.Rational(1,4),sp.Rational(1,3),sp.Rational(2,5)):
            q = sp.Rational(1,2)-p
            for j in range(n+1):
                assert sum(m[t,j]*q**t*(1-q)**(n-t) for t in range(n+1)) == (
                    comb(n,j)*p**j*(1-p)**(n-j))
                count += 1
    return str(rounded),count


native = sum(native_transform_test(n) for n in range(1,8))
cases = [solve_supports(n) for n in range(1,9)]
common = 2-root(lambda s:width(s)-.5,.20,.30)
second = 2-root(lambda s:width(2-2**(2/3))+width(s)-1,.1,.2)
positive_floor,tilt_checks = check_positive_bound()
assert 1.7387234 < common < 1.7387235 and 1.8449857 < second < 1.8449858
print(json.dumps({"status":"pass","integer_native_transform_checks":native,
                  "binary_form_support_tests":sum(c for c,_ in cases),
                  "small_signed_fixtures":[row for _,row in cases],
                  "equal_rank_exponent":common,
                  "crossed_exponent_at_physical_creation_budget":second,
                  "positive_common_lower_bound":1+log2(3)/2,
                  "certified_positive_second_lower_bound_at_physical_budget":positive_floor,
                  "rational_Bernstein_tilt_checks":tilt_checks},indent=2))

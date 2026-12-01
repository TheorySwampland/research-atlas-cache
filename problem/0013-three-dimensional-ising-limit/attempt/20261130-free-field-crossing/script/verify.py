"""Reproduce the free-field crossing benchmark.

Run from this attempt directory:
    uv run --no-project python script/verify.py

Needs numpy, sympy and mpmath. The separate certify_atom.py verifier uses
only the Python standard library and is the exact rational certificate.
This script mixes exact symbolic checks and explicitly labelled numerical
checks; it does not certify a region of interacting CFT data.
"""

from functools import lru_cache
from math import comb, factorial, sqrt
from pathlib import Path
import json

import mpmath as mp
import numpy as np
import sympy as sp


def wick(counts, covariance):
    """Normal-ordered powers: pair across sites, never within one site."""
    @lru_cache(None)
    def evaluate(count):
        if not any(count):
            return 1
        first = next(i for i, n in enumerate(count) if n)
        left = list(count)
        left[first] -= 1
        total = 0
        for j in range(len(left)):
            if j == first or not left[j]:
                continue
            multiplicity = left[j]
            left[j] -= 1
            total += multiplicity * covariance[first][j] * evaluate(tuple(left))
            left[j] += 1
        return total
    return evaluate(tuple(counts))


def coefficient(a, b, c):
    twice = (a + b - c, a + c - b, b + c - a)
    if any(n < 0 or n % 2 for n in twice):
        return sp.Integer(0)
    r, s, t = (n // 2 for n in twice)
    return sp.sqrt(sp.factorial(a) * sp.factorial(b) * sp.factorial(c)) / (
        sp.factorial(r) * sp.factorial(s) * sp.factorial(t)
    )


def symbolic_check():
    c12, c13, c14, c23, c24, c34 = sp.symbols("c12 c13 c14 c23 c24 c34")
    cov = [[0, c12, c13, c14], [c12, 0, c23, c24],
           [c13, c23, 0, c34], [c14, c24, c34, 0]]
    free = c12*c34 + c13*c24 + c14*c23
    mixed = c12*c34**2 + 2*c13*c24*c34 + 2*c14*c23*c34
    even = (c12**2*c34**2 + c13**2*c24**2 + c14**2*c23**2
            + 4*(c12*c23*c34*c14 + c12*c24*c34*c13 + c13*c23*c24*c14))
    assert sp.expand(wick((1, 1, 1, 1), cov) - free) == 0
    assert sp.expand(wick((1, 1, 2, 2), cov)/2 - mixed) == 0
    assert sp.expand(wick((2, 2, 2, 2), cov)/4 - even) == 0

    u, v, q = sp.symbols("u v q", positive=True)
    def g_phi(u, v):
        return 1 + sp.sqrt(u) + sp.sqrt(u/v)
    def g_even(u, v):
        return 1 + u + u/v + 4*(sp.sqrt(u) + sp.sqrt(u/v) + u/sp.sqrt(v))
    def g_aabb(u, v):
        return 1 + 2*sp.sqrt(u) + 2*sp.sqrt(u/v)
    def g_abab(u, v):
        return u**sp.Rational(3, 4) + 2*u**sp.Rational(1, 4) + 2*u**sp.Rational(3, 4)/sp.sqrt(v)
    assert sp.simplify(sp.sqrt(v)*g_phi(u, v) - sp.sqrt(u)*g_phi(v, u)) == 0
    assert sp.simplify(v*g_even(u, v) - u*g_even(v, u)) == 0
    assert sp.simplify(g_aabb(u, v) - u**sp.Rational(3, 4)*g_abab(1/u, v/u)) == 0

    c = sp.symbols("c", real=True)
    s = 4*q/(1+q*q-2*q*c)
    t = 4*q/(1+q*q+2*q*c)
    a_series = sp.series(s+t, q, 0, 5).removeO()
    b_series = sp.series(s*s+t*t+4*s*t, q, 0, 6).removeO()
    p2 = sp.legendre(2, c)
    assert sp.expand(a_series - 8*q - q**3*(sp.Rational(8, 3)+sp.Rational(64, 3)*p2)) == 0
    assert sp.expand(b_series - 96*q*q - q**4*(sp.Rational(64, 3)+sp.Rational(1280, 3)*p2)) == 0
    # Independent angular integration, beyond the two low-energy coefficients.
    for energy in range(3, 24, 2):
        actual = sp.Rational(5, 2)*sp.integrate(sp.chebyshevu(energy-1, c)*p2, (c, -1, 1))
        expected = sp.Rational(5*(energy*energy-1), energy*(energy*energy-4))
        assert actual == expected

    # Fock norms, with X and Y in orthogonal mode-occupation sectors.
    g2 = sp.diag(1, sp.Rational(4, 3))
    d2, t2 = sp.Matrix([2, 1]), sp.Matrix([2, -3])
    assert (d2.T*g2*t2)[0] == 0
    assert (d2.T*g2*d2)[0] == sp.Rational(16, 3)
    assert (t2.T*g2*t2)[0] == 16
    g4 = sp.diag(6, sp.Rational(8, 3))
    d4, t4 = sp.Matrix([2, 3]), sp.Matrix([2, -3])
    assert (d4.T*g4*t4)[0] == 0
    assert sp.Rational(4, 3)**2 * (d4.T*g4*d4)[0] == sp.Rational(256, 3)
    assert sp.Rational(8, 3)**2 * (t4.T*g4*t4)[0] == sp.Rational(1024, 3)
    g3 = sp.diag(2, sp.Rational(4, 3))
    d3, t3 = sp.Matrix([1, 1]), sp.Matrix([2, -3])
    assert (d3.T*g3*t3)[0] == 0 and (t3.T*g3*t3)[0] == 20
    delta = sp.Rational(3, 4)
    descendant = 4**(2*delta)*16*delta/(3*(2*delta+1))
    primary = 4**(2*delta)*64*delta**2*(delta+1)/(3*(2*delta+1))
    assert descendant == sp.Rational(64, 5) and primary == sp.Rational(336, 5)

    def channel(a, b, c, d, cutoff, damping=1):
        return sp.simplify(sum(damping**k*coefficient(a, b, k)*coefficient(c, d, k)
                               for k in range(cutoff+1)))
    assert channel(1, 1, 2, 2, 2) == 5
    assert channel(1, 2, 1, 2, 2) == 2
    assert channel(1, 2, 1, 2, 4) == 5
    difference = q**3*(channel(1, 1, 2, 2, 4, q)-channel(1, 2, 1, 2, 4, q))
    assert sp.factor(difference-q**3*(1-q)*(3*q*q-q+1)) == 0
    # Gaussian four-moment contraction agrees after completing all intermediates.
    for a in range(4):
        for b in range(4):
            for c0 in range(4):
                for d in range(4):
                    assert channel(a,b,c0,d,6) == channel(a,c0,b,d,6)

    # The source paper's one-fermion Pascal pairing has determinant one,
    # but inverse Hilbert norm need not be bounded.
    n = 8
    pascal = sp.Matrix([[sp.binomial(i,j) if j <= i else 0 for j in range(n+1)] for i in range(n+1)])
    sign = sp.diag(*[(-1)**i for i in range(n+1)])
    assert pascal*sign*pascal*sign == sp.eye(n+1)
    assert sum(comb(n,j)**2 for j in range(n+1)) == comb(2*n,n)
    return {"wick": "pass", "crossing_with_external_prefactor": "pass",
            "fock_primary_split": "pass", "angular_moment_formula": "pass",
            "hermite_full_sewing": "pass", "cutoff_defect": "3",
            "odd_E7_over_2_primary_norm_squared": "20",
            "damped_sewing_defect": "q^3*(1-q)*(3*q^2-q+1)",
            "pascal_inverse_norm_lower_at_N20": comb(40,20)}


def gram_check():
    radius = np.array([.20, .35, .50, .65])
    axis = np.array([[1.,0,0], [0,1.,0], [0,0,1.], [.6,.8,0]])
    count = len(radius)
    a, b = np.empty((count,count)), np.empty((count,count))
    direct = np.empty((2*count,2*count))
    for i in range(count):
        for j in range(count):
            q, c = radius[i]*radius[j], axis[i] @ axis[j]
            s, t = 4*q/(1+q*q-2*q*c), 4*q/(1+q*q+2*q*c)
            a[i,j], b[i,j] = s+t, s*s+t*t+4*s*t
            points = np.array([axis[i]/radius[i], -axis[i]/radius[i],
                               radius[j]*axis[j], -radius[j]*axis[j]])
            covariance = [[0. if k == l else 1/np.linalg.norm(points[k]-points[l])
                           for l in range(4)] for k in range(4)]
            for ia, power_a in enumerate((1,2)):
                for ib, power_b in enumerate((1,2)):
                    correlation = wick((power_a,power_a,power_b,power_b), covariance)/(factorial(power_a)*factorial(power_b))
                    prefactor = 2**power_a * radius[i]**(-power_a) * (2*radius[j])**power_b
                    direct[ia*count+i,ib*count+j] = prefactor*correlation-1
    predicted = np.block([[a,2*a],[2*a,4*a+b]])
    error = float(np.max(abs(direct-predicted)))
    assert error < 1e-11
    assert min(np.linalg.eigvalsh(a)) > -1e-12
    assert min(np.linalg.eigvalsh(b)) > -1e-12
    assert min(np.linalg.eigvalsh(predicted)) > -1e-12
    return {"configuration_count": count, "wick_vs_kernel_max_error": error,
            "A_min_eigenvalue": float(min(np.linalg.eigvalsh(a))),
            "B_min_eigenvalue": float(min(np.linalg.eigvalsh(b))),
            "mixed_min_eigenvalue": float(min(np.linalg.eigvalsh(predicted)))}


def tensor_check():
    cutoff = 30
    fact = [factorial(n) for n in range(cutoff)]
    rows = []
    for q in (.1,.25,.4):
        tensor = np.zeros((cutoff,cutoff,cutoff))
        for a in range(cutoff):
            for b in range(cutoff):
                for c in range(cutoff):
                    twice = (a+b-c,a+c-b,b+c-a)
                    if any(n < 0 or n%2 for n in twice):
                        continue
                    r,s,t = (n//2 for n in twice)
                    tensor[a,b,c] = q**((a+b+c)/2)*sqrt(fact[a]*fact[b]*fact[c])/(fact[r]*fact[s]*fact[t])
        squared = np.linalg.svd(tensor.reshape(cutoff,-1),compute_uv=False)**2
        z = 1/((1-q*q)*sqrt(1-4*q*q))
        kappa = sqrt((1+3*q*q+4*q**4)/((1-q*q)*(1-4*q*q)))
        zeta = (kappa-1)/(kappa+1)
        predicted = z*(1-zeta)*zeta**np.arange(8)
        error = float(max(abs(squared[:8]-predicted)))
        assert error < 1e-10
        qprime = (q+.5)/2
        tail_bound = (q/qprime)**cutoff/((1-qprime*qprime)*sqrt(1-4*qprime*qprime))
        observed_tail = z-float(np.sum(tensor*tensor))
        assert observed_tail > -1e-12 and observed_tail <= tail_bound+1e-12
        rows.append({"q":q,"exact_norm_squared":z,"geometric_ratio":zeta,
                     "first_eight_schmidt_squared_max_error":error,
                     "observed_coefficient_tail":observed_tail,
                     "proved_coefficient_tail_upper":tail_bound,
                     "best_rank_8_relative_squared_error":zeta**8})
    return {"per_leg_cutoff":cutoff,"check":"numeric cross-check of analytic formula", "rows":rows}


def moment_check():
    mp.mp.dps = 90
    q = mp.mpf(1)/4
    normalization = (15*q*q+10+15/q**2)*mp.atanh(q)-15*(q+1/q)
    weights = []
    for k in range(250):
        energy = mp.mpf(3+2*k)
        weights.append(40*(energy*energy-1)/(energy*(energy*energy-4))*q**energy/normalization)
    moments = [sum(w*mp.mpf(k)**j for k,w in enumerate(weights)) for j in range(21)]
    assert abs(moments[0]-1) < mp.mpf("1e-80")
    rows = []
    for degree in (0,2,4,6,8,10):
        h = mp.matrix([[moments[i+j] for j in range(degree+1)] for i in range(degree+1)])
        row = {"degree":degree}
        for name,target in (("existing_E3",mp.mpf(0)),("missing_E7_over_2",mp.mpf(1)/4)):
            value = mp.matrix([target**j for j in range(degree+1)])
            solution = mp.lu_solve(h,value)
            bound = 1/(value.T*solution)[0]
            coeff = list(solution*bound)
            independent = sum(w*mp.polyval(list(reversed(coeff)),k)**2 for k,w in enumerate(weights))
            assert abs(independent-bound) < mp.mpf("1e-65")
            row[name] = mp.nstr(bound,25)
        rows.append(row)
    return {"q":"1/4","normalization":mp.nstr(normalization,30),
            "actual_E3_energy_mass":mp.nstr(weights[0],30),
            "check":"high-precision numerical; separate degree-8 certificate is exact", "rows":rows}


def main():
    result = {"symbolic":symbolic_check(),"radial_gram":gram_check(),
              "schmidt":tensor_check(),"moment":moment_check(),
              "package_version":{"numpy":np.__version__,"sympy":sp.__version__,"mpmath":mp.__version__}}
    output = Path(__file__).resolve().parents[1]/"output"/"verification.json"
    output.write_text(json.dumps(result,indent=2)+"\n")
    print("PASS: exact Wick/crossing, Fock primary split, sewing countercheck, Pascal identity.")
    print("PASS: noncollinear radial Gram, finite Schmidt comparison, and moment sequence.")
    print("Detailed result: output/verification.json")


if __name__ == "__main__":
    main()

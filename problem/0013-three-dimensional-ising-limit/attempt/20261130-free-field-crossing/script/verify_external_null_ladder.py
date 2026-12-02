"""Exact checks for the external null-ideal kernel and GFF sewing.

Run:
  uv run --no-project python script/verify_external_null_ladder.py

Requires SymPy and the Python standard library.
"""
import json
import sympy as sp

x, delta, t, eps = sp.symbols("x delta t eps", positive=True)
I = sp.I
coords = sp.symbols("x0:3")
r2 = sum(q*q for q in coords)


def K(mu, f, d):
    lap = sum(sp.diff(f, q, 2) for q in coords)
    xdot = sum(coords[i] * sp.diff(f, coords[i], coords[mu])
                for i in range(3))
    return sp.expand(2*d*sp.diff(f, coords[mu]) + 2*xdot - coords[mu]*lap)


def K2(f, d):
    return sp.expand(sum(K(mu, K(mu, f, d), d) for mu in range(3)))


def trace_kappa(d, j, k):
    n = j + 2*k
    return sp.factor(
        (2*d+n+j)*(n+2-j)*(n+j+3)*(2*d+n-j-1)
    )


def N_formula(d, j, k):
    return sp.factor(
        2**j * sp.factorial(j) * sp.rf(d, j)
        * 16**k * sp.rf(d+j, k) * sp.factorial(k)
        * sp.rf(sp.Rational(j, 1)+sp.Rational(3, 2), k)
        * sp.rf(d-sp.Rational(1, 2), k)
    )


def gegenbauer_legendre_coeff(j, k, d):
    return sp.factor(
        (2*j+1)*sp.rf(d, j)*sp.sqrt(sp.pi)
        /(2*sp.gamma(sp.Rational(j, 1)+sp.Rational(3, 2)))
        * sp.rf(d+j, k)*sp.rf(d-sp.Rational(1, 2), k)
        /(sp.factorial(k)*sp.rf(sp.Rational(j, 1)+sp.Rational(3, 2), k))
    )


def main():
    checks = 0

    # The trace sector is not a conformal submodule above the free bound.
    for mu in range(3):
        assert sp.simplify(K(mu, r2, delta)
                           -4*(delta-sp.Rational(1, 2))*coords[mu]) == 0
        checks += 1

    # Exact scalar-module trace ladder.
    for j in range(5):
        H = sp.expand((coords[0]+I*coords[1])**j / sp.sqrt(2)**j)
        assert sp.simplify(sum(sp.diff(H, q, 2) for q in coords)) == 0
        checks += 1
        for k in range(4):
            v = sp.expand(r2**k * H)
            kap = trace_kappa(delta, j, k)
            assert sp.simplify(K2(r2*v, delta)-kap*v) == 0
            checks += 1

            base = 2**j * sp.factorial(j) * sp.rf(delta, j)
            product = base
            for m in range(k):
                product *= (
                    16*(delta+j+m)*(m+1)
                    *(j+m+sp.Rational(3, 2))
                    *(delta+m-sp.Rational(1, 2))
                )
            assert sp.simplify(product-N_formula(delta, j, k)) == 0
            checks += 1

    # Gegenbauer-to-Legendre connection coefficients through degree 8.
    for n in range(9):
        Cn = sp.gegenbauer(n, delta, x).expand()
        js = list(range(n % 2, n+1, 2))
        coeffs = sp.symbols(f"a0:{len(js)}")
        expansion = sum(coeffs[i]*sp.legendre(j, x)
                        for i, j in enumerate(js))
        solution = sp.solve(
            sp.Poly(sp.expand(Cn-expansion), x).coeffs(),
            coeffs, dict=True
        )[0]
        for i, j in enumerate(js):
            k = (n-j)//2
            exact = gegenbauer_legendre_coeff(j, k, delta)
            assert sp.simplify(solution[coeffs[i]]-exact) == 0
            checks += 1
            if k == 0:
                harmonic = sp.rf(delta, j)/sp.rf(sp.Rational(1, 2), j)
                assert sp.simplify(exact-harmonic) == 0
                checks += 1

        total = sp.rf(2*delta, n)/sp.factorial(n)
        harmonic = sp.rf(delta, n)/sp.rf(sp.Rational(1, 2), n)
        trace_sum = sum(
            gegenbauer_legendre_coeff(j, (n-j)//2, delta)
            for j in js if j < n
        )
        assert sp.simplify(total-harmonic-trace_sum) == 0
        checks += 1

    # Exact null-ideal kernel coefficients and their trace decomposition.
    for n in range(2, 10):
        d_n = (
            sp.rf(2*delta, n)/sp.factorial(n)
            - sp.rf(delta, n)/sp.rf(sp.Rational(1, 2), n)
        )
        trace_sum = sum(
            gegenbauer_legendre_coeff(j, (n-j)//2, delta)
            for j in range(n % 2, n, 2)
        )
        assert sp.simplify(d_n-trace_sum) == 0
        checks += 1

    # Check the derivative majorant at the endpoint; the proof for the
    # whole interval is the termwise estimate stated in the note.
    for n in range(2, 10):
        d_n = (
            sp.rf(1+2*eps, n)/sp.factorial(n)
            - sp.rf(sp.Rational(1, 2)+eps, n)
              /sp.rf(sp.Rational(1, 2), n)
        )
        H_n = sum(sp.Rational(1, m) for m in range(1, n+1))
        assert sp.simplify(d_n.subs(eps, 0)) == 0
        derivative = sp.diff(d_n, eps)
        derivative_upper = 2*(n+1)*H_n
        assert sp.simplify(
            derivative_upper-derivative.subs(eps, sp.Rational(1, 2))
        ) >= 0
        checks += 1

    # Exact crossing-frame coefficient in the summed trace-ideal bound.
    tstar = 3-2*sp.sqrt(2)
    simple_bound = sp.simplify(
        2*tstar*(2-tstar)/(1-tstar)**3
    )
    assert sp.simplify(simple_bound-(3+sp.sqrt(2))/4) == 0
    checks += 1

    # Direct coordinate verification of the one-particle Laplacian norm
    # and crossed overlap at rational dimensions/radii.
    xx = list(coords)
    yy = sp.symbols("y0:3")
    kernel = (
        1-2*sum(xx[i]*yy[i] for i in range(3))
        +sum(q*q for q in xx)*sum(q*q for q in yy)
    )**(-delta)
    lap_x = sum(sp.diff(kernel, q, 2) for q in xx)
    lap_y_lap_x = sum(sp.diff(lap_x, q, 2) for q in yy)
    chi = 2*delta*(2*delta-1)
    norm_formula = (
        chi*(6+4*(2*delta-1)*t+chi*t**2)
        *(1-t)**(-2*delta-4)
    )
    cross_formula = chi*t*(1+t)**(-2*delta-2)
    for dv in (sp.Rational(3, 5), sp.Rational(3, 4)):
        for rv in (sp.Rational(1, 3), sp.Rational(1, 2)):
            sub_same = {xx[0]:rv, xx[1]:0, xx[2]:0,
                        yy[0]:rv, yy[1]:0, yy[2]:0,
                        delta:dv, t:rv**2}
            direct_norm = lap_y_lap_x.subs(sub_same)
            assert sp.simplify(direct_norm-norm_formula.subs(sub_same)) == 0
            checks += 1
            sub_opposite = dict(sub_same)
            sub_opposite[yy[0]] = -rv
            direct_cross = lap_x.subs(sub_opposite)
            assert sp.simplify(direct_cross-cross_formula.subs(sub_same)) == 0
            checks += 1

    free_trace = sp.simplify(N_formula(sp.Rational(1, 2), 0, 1))
    gff_trace = sp.simplify(N_formula(sp.Rational(3, 4), 0, 1))
    assert free_trace == 0
    assert gff_trace == sp.Rational(9, 2)
    checks += 2

    result = {
        "status": "pass",
        "arithmetic": "exact SymPy polynomial, Pochhammer and algebraic identities",
        "checks": checks,
        "verified_trace_ladder": "j=0,...,4; k=0,...,3",
        "verified_Gegenbauer_Legendre": "degree N <= 8",
        "trace_kernel": "(1-t)**(-2*delta) - hyper([delta,1],[1/2],t)",
        "trace_kernel_bound": (
            "K_N(delta=1/2+eps,t) <= "
            "2*eps*(t-log(1-t))/(1-t)**2"
        ),
        "crossing_frame_bound": (
            "K_N(t*=3-2*sqrt(2)) <= eps*(3+sqrt(2))/4"
        ),
        "GFF_sewing": (
            "||B(f tensor k)||^2 = ||f||^2||k||^2 + |<f,k>|^2; "
            "null-ideal bound = (1-r^2)^(-2delta)+K_N(r^2)"
        ),
        "free_P2_norm": str(free_trace),
        "gff_delta_3_4_P2_norm": str(gff_trace),
        "scope": (
            "fixed fundamental second leg after vacuum subtraction; "
            "the O(eps) kernel bounds a specified coherent projection, "
            "not all unit vectors in the trace sector. Composite local "
            "sewing and interacting connected kernels require separate bounds."
        ),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

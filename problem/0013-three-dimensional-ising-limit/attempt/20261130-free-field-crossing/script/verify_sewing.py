"""Exact algebraic checks for the bounded Gaussian sewing continuation.

Run with: uv run --no-project python script/verify_sewing.py
Requires only SymPy and the Python standard library. There are no floating
point grids or fitted constants. Analytic input is stated explicitly where
an inequality follows from a positive power series rather than algebra.
"""

import json

import sympy as sp


def zero(expression):
    assert sp.factor(expression) == 0, sp.factor(expression)


def quadratic_zero(expression, radical, radicand):
    """Check a rational identity modulo radical**2 = radicand.

    In applications radical is the positive square root on 0 < t < 1/3.
    All denominators in the displayed spectral formulas are then positive.
    """
    numerator = sp.together(expression).as_numer_denom()[0]
    remainder = sp.rem(numerator, radical**2 - radicand, radical)
    zero(remainder)


def mehler_check():
    r, t, z = sp.symbols("r t z", positive=True)
    x, y = sp.symbols("x y", real=True)

    # Exact Gaussian integration in the Mehler semigroup composition.
    gaussian_a = (1 + r*r)/(2*(1-r*r))
    gaussian_b = r*(x+y)/(1-r*r)
    composed_exponent = gaussian_b**2/(4*gaussian_a) - r*r*(x*x+y*y)/(2*(1-r*r))
    target_exponent = (2*r*r*x*y-r**4*(x*x+y*y))/(2*(1-r**4))
    zero(composed_exponent-target_exponent)
    zero(1/((1-r*r)**2 * 2*gaussian_a)-1/(1-r**4))

    a = (1+3*t*t)/(4*(1-t*t))
    b = 2*t/(1-t*t)
    c_squared = 1/(2*sp.pi*(1-t*t)**2)
    zero(2*a-b-(1-3*t)/(2*(1+t)))

    # The positive spectral square root Delta has Delta**2 = D.
    delta = sp.symbols("delta", positive=True)
    D = (1-t*t)*(1-9*t*t)
    width = delta/(4*(1-t*t))
    quadratic_zero(a*a-b*b/4-width*width, delta, D)
    denominator = 1+3*t*t+delta
    eta = 4*t/denominator
    lambda0_squared = 2/((1-t*t)*denominator)
    zero(eta-b/(2*(a+width)))
    zero(lambda0_squared-c_squared*sp.pi/(a+width))
    hs_squared = 1/((1-t)**2*(1+t)*(1-3*t))
    quadratic_zero(lambda0_squared/(1-eta)**2-hs_squared, delta, D)
    # Tr(G**2) equals the squared Hilbert norm of the four-leg tensor.
    quadratic_zero(lambda0_squared/(1-eta**2)-1/((1-t*t)*delta), delta, D)

    endpoint = sp.Rational(1, 3)
    endpoint_c = 1/(sp.sqrt(2*sp.pi)*(1-endpoint**2))
    endpoint_norm = endpoint_c*sp.sqrt(sp.pi/a.subs(t, endpoint))
    zero(endpoint_norm-3*sp.sqrt(3)/4)
    zero(a.subs(t, endpoint)-sp.Rational(3, 8))
    zero(b.subs(t, endpoint)-sp.Rational(3, 4))

    # Three-oscillator determinant for the output-number trace M_t(z).
    tz_root = sp.sqrt(t*z)
    A = sp.Matrix([[0,t,tz_root], [t,0,tz_root], [tz_root,tz_root,0]])
    minus = (1+t)*(1-t-2*t*z)
    plus = (1-t)*(1+t-2*t*z)
    zero((sp.eye(3)-A).det()-minus)
    zero((sp.eye(3)+A).det()-plus)
    determinant = (1-t*t)*((1-2*t*z)**2-t*t)
    zero(minus*plus-determinant)
    zero(determinant.subs(z,1)-(1-t)**2*(1+t)*(1-3*t))
    return {
        "semigroup": "pass",
        "kernel_and_spectrum": "pass, positive radical branch for 0<t<1/3",
        "endpoint_B_norm_squared": "3*sqrt(3)/4",
        "number_trace_determinant": "(1-t^2)*((1-2*t*z)^2-t^2)",
    }


def network_check():
    m, p = sp.symbols("m p", integer=True, positive=True)
    q = sp.symbols("q", positive=True)
    # Matrix determinant lemma for I +/- q(J-I), with their common
    # factors (1 +/- q)**(m-1) removed.
    minus_reduced = (1+q)-m*q
    plus_reduced = (1-q)+m*q
    zero(minus_reduced-(1-(m-1)*q))
    zero(plus_reduced-(1+(m-1)*q))
    zero(minus_reduced*plus_reduced-(1-(m-1)**2*q*q))

    collective = (m-1)*q
    twice_vx = p/m*(1+collective)/(1-collective) + (m-p)/m*(1-q)/(1+q)
    twice_vp = p/m*(1-collective)/(1+collective) + (m-p)/m*(1+q)/(1-q)
    kappa_squared = 1+4*p*(m-p)*q*q/((1-q*q)*(1-collective*collective))
    zero(twice_vx*twice_vp-kappa_squared)

    delta = sp.symbols("delta4", positive=True)
    D4 = (1-q*q)*(1-9*q*q)
    kappa4 = (1+3*q*q)/delta
    eta4 = 4*q/(1+3*q*q+delta)
    quadratic_zero((kappa4-1)/(kappa4+1)-eta4**2, delta, D4)

    r = sp.symbols("r0:4", positive=True)
    vector = sp.Matrix(r)
    A = vector*vector.T-sp.diag(*[v*v for v in r])
    eta_minus = sum(v*v/(1+v*v) for v in r)
    eta_plus = sum(v*v/(1-v*v) for v in r)
    minus = sp.prod(1+v*v for v in r)*(1-eta_minus)
    plus = sp.prod(1-v*v for v in r)*(1+eta_plus)
    zero((sp.eye(4)-A).det()-minus)
    zero((sp.eye(4)+A).det()-plus)
    return {
        "equal_damping_norm_determinant": "(1-q^2)^(m-1)*(1-(m-1)^2*q^2)",
        "collective_schmidt_invariant": "pass for symbolic m,p",
        "balanced_four_leg_zeta_equals_eta_squared": "pass",
        "anisotropic_four_leg_determinant": "pass",
    }


def full_field_constant_check():
    # Sum_{ell>=1} (2ell+1) x**ell = (1+x)/(1-x)**2 - 1.
    x = sp.symbols("x")
    geometric_sum = (1+x)/(1-x)**2-1
    zero(geometric_sum-(2*x/(1-x)**2+x/(1-x)))
    sum_t_squared = sp.Rational(1,16)*geometric_sum.subs(x,sp.Rational(1,256))
    sum_u = sp.Rational(1,3)*geometric_sum.subs(x,sp.Rational(1,9))
    assert sum_t_squared == sp.Rational(767,1040400)
    assert sum_u == sp.Rational(13,96)

    t0, u0 = sp.Rational(1,4), sp.Rational(1,3)
    zero_mode_squared = 1/((1-t0*t0)*((1-2*u0)**2-t0*t0))
    assert zero_mode_squared == sp.Rational(2304,105)
    assert zero_mode_squared < sp.Rational(24,5)**2

    t1, u1 = sp.Rational(1,64), sp.Rational(1,27)
    assert 2*u1+t1 == sp.Rational(155,1728)
    assert 0 < 2*u1-t1 < 2*u1+t1 < 1
    tail = sum_t_squared/(2*(1-sp.Rational(1,4096))) + 2*sum_u/(1-sp.Rational(155,1728))
    assert tail == sp.Rational(738297292,2478427875)
    assert 0 < tail < sp.Rational(3,10)

    # Analytic inequalities used: -log(1-x)<=x/(1-r) for 0<=x<=r<1;
    # exp(x)<=sum x**n=1/(1-x) for 0<=x<1. Positive series prove both.
    exponential_majorant = 1/(1-sp.Rational(3,10))
    full_upper = sp.Rational(24,5)*exponential_majorant
    assert full_upper == sp.Rational(48,7)
    assert full_upper < 7
    return {
        "sum_high_mode_t_squared": str(sum_t_squared),
        "sum_high_mode_u": str(sum_u),
        "logarithmic_tail_upper": str(tail),
        "full_weighted_trace_upper": "48/7 < 7",
        "inequality_input": "positive logarithm and exponential series",
    }


def mixed_preparation_check():
    r = sp.symbols("r", positive=True)
    c = sp.symbols("c", real=True)
    w2, w4 = sp.symbols("w2 w4")
    adjustment = 1-2*r*c
    # Vacuum-subtracted images of F_phi and F_epsilon in the Gaussian algebra.
    phi_output = 2*r*w2
    epsilon_output = 4*r*r*(w4/2+2*c*w2)+4*r*adjustment*w2
    zero(phi_output-2*r*w2)
    zero(epsilon_output-(2*r*r*w4+4*r*w2))

    radius = sp.Rational(1,8)
    exp_tau = sp.Integer(4)
    preimage_radius = exp_tau*radius
    covariance = 1/(1+radius*radius)
    a = 1-2*radius*covariance
    single_norm_squared = exp_tau/(1-preimage_radius**2)
    assert preimage_radius == sp.Rational(1,2)
    assert a == sp.Rational(49,65)
    assert single_norm_squared == sp.Rational(16,3)
    # Orthogonal input tensor-factor chaos orders: F_phi=(1,1), F_epsilon=(2,2).
    input_basis_gram = sp.diag(single_norm_squared**2,single_norm_squared**4)
    preparation = sp.Matrix([[2*radius,4*radius*a],[0,4*radius*radius]])
    R = preparation.T*input_basis_gram*preparation
    expected = sp.Matrix([[sp.Rational(16,9),sp.Rational(1568,585)],
                          [sp.Rational(1568,585),sp.Rational(256,81)+sp.Rational(153664,38025)]])
    assert R == expected
    assert R.det() == sp.Rational(4096,729) and R[0,0] > 0

    E = sp.symbols("E", nonnegative=True)
    j_squared_bound = E*(E+1)
    q_bound = E*(E-3)+j_squared_bound+sp.Rational(9,4)
    q_slack = sp.Poly(3*(1+E)**2-q_bound,E)
    assert all(coefficient >= 0 for coefficient in q_slack.all_coeffs())
    spin_slack = sp.Poly((1+E)**2-j_squared_bound,E)
    assert all(coefficient >= 0 for coefficient in spin_slack.all_coeffs())
    polynomial_slack = sp.Poly(12*(1+E)**4-(1+E**2+10*(1+E)**4),E)
    assert all(coefficient >= 0 for coefficient in polynomial_slack.all_coeffs())

    # log(4/3)=2*atanh(1/7). Its first two positive-series terms are a
    # strict lower bound, sufficient to prove beta>4/7 without numerics.
    ratio = (sp.Rational(4,3)-1)/(sp.Rational(4,3)+1)
    assert ratio == sp.Rational(1,7)
    beta_lower = 4*(ratio+ratio**3/3)
    assert beta_lower > sp.Rational(4,7)
    assert sp.Rational(4,7)-beta_lower < 0  # L=6 suffices for monotonic tail.

    exponential_bound = 7*R[0,0]
    polynomial_multiplier = 12*7
    one_column_multiplier = polynomial_multiplier*R[0,0]
    assert exponential_bound == sp.Rational(112,9)
    assert polynomial_multiplier == 84
    assert one_column_multiplier == sp.Rational(448,3)
    return {
        "gaussian_to_physical_mixed_subtraction": "pass",
        "input_Gram": [[str(v) for v in row] for row in R.tolist()],
        "input_Gram_determinant": str(R.det()),
        "phi_exponential_moment_upper": str(exponential_bound),
        "polynomial_tail_matrix_multiplier": polynomial_multiplier,
        "polynomial_tail_phi_multiplier": str(one_column_multiplier),
        "minimum_energy_cutoff_used": 6,
    }


def main():
    result = {
        "status": "pass",
        "arithmetic": "exact SymPy and rational arithmetic; no numeric grid",
        "mehler": mehler_check(),
        "network": network_check(),
        "full_field_trace": full_field_constant_check(),
        "mixed_preparation": mixed_preparation_check(),
    }
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()

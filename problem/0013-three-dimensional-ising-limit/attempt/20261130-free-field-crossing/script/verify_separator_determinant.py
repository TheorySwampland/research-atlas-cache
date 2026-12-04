"""Exact pseudoscalar null and exterior-square response on a 2x2 Ising prism."""

from itertools import product
import json

import sympy as sp


STATES = list(product((1, -1), repeat=4))
EPS = sp.Rational(1, 4)
# The four corners are in cyclic order. Each row is sign, X corner, Y corner.
TERMS = [(1, 0, 1), (-1, 0, 3), (-1, 2, 1), (1, 2, 3),
         (-1, 1, 0), (1, 1, 2), (1, 3, 0), (-1, 3, 2)]


def horizontal(s):
    return sum(s[i] == s[(i+1) % 4] for i in range(4))


def vertical(t, s):
    return sum(x == y for x, y in zip(t, s))


def dihedral_null():
    # The projector onto proper-rotation-invariant, reflection-odd
    # functions vanishes on every even Walsh character of a square.
    checks = 0
    for mask in range(16):
        if mask.bit_count() % 2:
            continue
        for s in STATES:
            def orbit_value(r, sign):
                return sp.prod(s[(r+sign*i) % 4] for i in range(4) if mask & (1 << i))
            assert sum(orbit_value(r, 1)-orbit_value(r, -1) for r in range(4)) == 0
            checks += 1
    def sign_check(t, s):
        def angular(x, y):
            X, Y = [a+EPS*b for a,b in zip(x,y)], [EPS*a+b for a,b in zip(x,y)]
            return sum(c*X[i]*Y[j] for c,i,j in TERMS)
        u = angular(t,s)
        assert u == angular(t[1:]+t[:1], s[1:]+s[:1])
        assert -u == angular(t[::-1],s[::-1])
        return u != 0
    nonzero = sum(sign_check(t,s) for t in STATES for s in STATES)
    assert nonzero > 0
    return checks, nonzero


def symbolic():
    v = sp.symbols("v", positive=True)
    a, b = (1,1,-1,1), (1,1,-1,-1)
    Zs, Ns = [], []
    for s in (a,b):
        p = [v**(horizontal(t)+vertical(t,s)) for t in STATES]
        Zs.append(sp.factor(sum(p)))
        Ns.append(sp.factor(sum(w*(t[0]-t[2])/(s[0]-s[2]) for t,w in zip(STATES, p))))
    N = v**2*(v-1)*(v+1)**3
    assert all(sp.expand(x-N) == 0 for x in Ns)
    cross = sp.factor(N*(Zs[1]-Zs[0]))
    assert sp.expand(cross+v**3*(v-1)**5*(v+1)**5) == 0
    l1, l3 = v**2*(v-1)*(v+1)**3, v**2*(v-1)**3*(v+1)
    # f=s0-s2 and f*s1*s3 are orthogonal with squared norms 32.
    # On their support sqrt(w)=v. The unmixed boundary h_out has
    # coefficient v*N on f. h_in has coefficient v*(Z_+-Z_-)/2 on f*s1*s3.
    wedge = sp.factor(32**2*(v**2*N*(Zs[0]-Zs[1])/2)**2*(1-EPS**2)**2)
    assert sp.expand(wedge-225*(v*(v**2-1))**10) == 0
    return {"conditional_normalizers_for_s1s3_plus_and_minus": list(map(str, Zs)),
            "common_dipole_numerator_divided_by_s0_minus_s2": str(sp.factor(N)),
            "conditional_ratio_cross_numerator": str(cross),
            "odd_sector_eigenvalues": [str(l1), str(l3)],
            "mixed_boundary_Gram_determinant": str(wedge),
            "exact_covariance_determinant": "225*[v*(v^2-1)]^(8*h-2)/Z^2"}


def continuous_time():
    # Transverse-field Hamiltonian with J=Gamma=1 in the spin basis;
    # the evolution uses B=ZZ+X and its *largest* eigenvector.
    B = sp.zeros(16)
    for i,s in enumerate(STATES):
        B[i,i] = sum(s[j]*s[(j+1) % 4] for j in range(4))
        for j in range(4):
            t = s[:j]+(-s[j],)+s[j+1:]
            B[i,STATES.index(t)] = 1
    lam = sp.sqrt(16+8*sp.sqrt(2))
    b = 1/sp.sqrt(32)
    a,c,d = 4*b/(lam-4), 4*b/lam, 4*b/(lam+4)
    def amplitude(s):
        return a if abs(sum(s)) == 4 else b if abs(sum(s)) == 2 else c if horizontal(s) else d
    omega = sp.Matrix([amplitude(s) for s in STATES])
    assert all(sp.simplify(x) == 0 for x in B*omega-lam*omega)
    assert sp.simplify(omega.dot(omega)-1) == 0
    f = sp.Matrix([s[0]-s[2] for s in STATES])
    f3 = sp.Matrix([(s[0]-s[2])*s[1]*s[3] for s in STATES])
    assert B*f == 2*f and B*f3 == -2*f3 and f.dot(f3) == 0
    dipole = omega.multiply_elementwise(f)
    e1, e3 = f/sp.sqrt(32), f3/sp.sqrt(32)
    c1, c3 = sp.sqrt(8)*(b+c), sp.sqrt(8)*(b-c)
    assert all(sp.simplify(x) == 0 for x in dipole-c1*e1-c3*e3)
    assert sp.simplify(c1*c3-(sp.sqrt(2)-1)/4) == 0

    # A unit positive packet on [1/16,1/8] has Laplace mass >= exp(-m/8).
    # A translation by 1/4 multiplies each mode by exp(-m/4).
    # Using masses lam-2 and lam+2 gives the displayed constant.
    def enclose_root(x):
        unit = 10**24
        q = sp.Rational(x)
        n = sp.integer_nthroot((q.p*unit**2)//q.q, 2)[0]
        lo,hi = sp.Rational(n,unit),sp.Rational(n+1,unit)
        assert lo**2 <= q < hi**2
        return lo,hi
    def enclose_exp(x):
        # Positive terms, with a geometric majorant starting at term N+1.
        x = sp.Rational(x)
        N = 45
        assert 0 < x < N+2
        lo, term = sp.Integer(1), sp.Integer(1)
        for j in range(1,N+1):
            term = term*x/j
            lo += term
        return lo, lo+term*x/(N+1)/(1-x/(N+2))
    sqrt_lo,sqrt_hi = enclose_root(2)
    lam_lo,lam_hi = enclose_root(16+8*sqrt_lo)[0],enclose_root(16+8*sqrt_hi)[1]
    l_exp,u_exp = enclose_exp(lam_lo)[0],enclose_exp(lam_hi)[1]
    l_e,u_e = enclose_exp(1)
    lo = (3-2*sqrt_hi)*(l_e+1/u_e-2)/(768*u_exp)
    hi = (3-2*sqrt_lo)*(u_e+1/l_e-2)/(768*l_exp)
    scale = 10**15
    numerator_lo, numerator_hi = int(sp.floor(lo*scale)), int(sp.ceiling(hi*scale))
    assert (numerator_lo,numerator_hi) == (1303915290,1303915291)
    return {"J": 1, "Gamma": 1, "largest_eigenvalue": str(lam),
            "spectrum_on_odd_dipoles": [2,-2], "overlap_product": "(sqrt(2)-1)/4",
            "unit_positive_test_function_support": ["1/16","1/8"],
            "deeper_packet_translation": "1/4",
            "analytic_normalized_lower_bound":
                "(3-2*sqrt(2))*(exp(1)+exp(-1)-2)*exp(-sqrt(16+8*sqrt(2)))/768",
            "certified_enclosure_of_bound": {"lower_numerator": numerator_lo,
                                             "upper_numerator": numerator_hi,
                                             "denominator": scale}}


def record(v, half_layers):
    root = [v**(horizontal(s)//2) for s in STATES]
    V = sp.Matrix(16, 16, lambda i,j: v**vertical(STATES[i], STATES[j]))
    T = sp.diag(*root)*V*sp.diag(*root)
    f = sp.Matrix([s[0]-s[2] for s in STATES])
    fs = sp.Matrix([(s[0]-s[2])*s[1]*s[3] for s in STATES])
    basis = f.row_join(fs)
    assert basis.T*basis == 32*sp.eye(2)
    eigen = sp.diag(v**2*(v-1)*(v+1)**3, v**2*(v-1)**3*(v+1))
    assert T*basis == basis*eigen
    # Boundary columns in order: 1, X0..X3, Y0..Y3, eight pair observables.
    H = sp.zeros(16, 17)
    for i,s in enumerate(STATES):
        for j,t in enumerate(STATES):
            weight = root[i]*root[j]**2*V[i,j]
            X = [a+EPS*b for a,b in zip(t,s)]
            Y = [EPS*a+b for a,b in zip(t,s)]
            row = [1]+X+Y+[X[a]*Y[b] for _,a,b in TERMS]
            for k, item in enumerate(row):
                H[i,k] += weight*item
    signed = sp.Matrix([c for c,_,_ in TERMS])
    assert H[:,9:]*signed == sp.zeros(16,1)
    D = (H[:,1]-H[:,3]).row_join(H[:,5]-H[:,7])
    assert basis*basis.T*D == 32*D
    boundary_det = (D.T*D).det()
    assert boundary_det == 225*(v*(v**2-1))**10
    n = 2*half_layers-3
    propagator = T**n
    G = H.T*propagator*H
    Z = G[0,0]
    assert Z == (sp.Matrix(root).T*T**(2*half_layers-1)*sp.Matrix(root))[0]
    G /= Z
    K = D.T*propagator*D/Z
    det = K.det()
    assert det == boundary_det*eigen.det()**n/Z**2
    assert det == 225*(v*(v**2-1))**(8*half_layers-2)/Z**2
    W = sp.zeros(8)
    for i,(_,a,b) in enumerate(TERMS):
        for j,(_,c,d) in enumerate(TERMS):
            W[i,j] = (G[9+i,0]*G[0,9+j]+G[1+a,1+c]*G[5+b,5+d]
                      + G[1+a,5+d]*G[5+b,1+c])
    assert (signed.T*W*signed)[0] == 2*det > 0
    deficits = W-G[9:,9:]
    assert min(deficits) >= 0 and (signed.T*deficits*signed)[0] == 2*det
    same = [(i,j) for i in range(8) for j in range(8) if signed[i] == signed[j]]
    denom = sum(W[i,j] for i,j in same)
    best, i, j = max((deficits[i,j]/W[i,j],i,j) for i,j in same)
    estimate = 2*det/denom
    assert 0 < estimate <= best
    def number(x):
        return {"rational": str(x), "decimal": str(sp.N(x, 14))}
    return {"equal_spin_weight": str(v), "layers": 2*half_layers,
            "partition": str(Z), "crossed_dipole_covariance": [[str(x) for x in row]
                                                                for row in K.tolist()],
            "sum_of_same_sign_Wick_weights": number(denom), "twice_det_K": number(2*det),
            "guaranteed_normalized_positive_window_lower_bound": number(estimate),
            "largest_actual_same_sign_normalized_deficit": number(best),
            "one_maximizer_X_and_Y_corners_on_each_face": [TERMS[i][1:],TERMS[j][1:]]}


def macroscopic_packets():
    # Uniform curvature and spherical-mean enclosures in the stated geometry.
    curvature = sp.Rational(45, 289)
    radius = sp.Rational(1, 20)
    error = sp.Rational(4, 3)*radius**2*25/(2-2*radius)**4
    lower = 1-((1+error)/(1-error))**2 / (1+curvature+curvature**2/2)
    assert lower > sp.Rational(3, 25)
    return {"packet_radius": str(radius), "minimum_log_curvature": str(curvature),
            "maximum_relative_smearing_error": str(error),
            "normalized_determinant_lower_bound": str(lower)}


if __name__ == "__main__":
    tests, nonzero = dihedral_null()
    print(json.dumps({"status": "pass", "geometry": "2x2 square with free edges, 2h free layers",
                      "outer_and_inner_mixing_epsilon": str(EPS),
                      "even_Walsh_projector_state_checks": tests,
                      "two_depth_states_with_nonzero_pseudoscalar": nonzero,
                      "symbolic": symbolic(), "continuous_time": continuous_time(),
                      "macroscopic_packets": macroscopic_packets(), "benchmarks": [
                          record(v,h) for v,h in [(sp.Integer(2),3),(sp.Rational(3,2),3),
                                                   (sp.Integer(2),4)]]}, indent=2))


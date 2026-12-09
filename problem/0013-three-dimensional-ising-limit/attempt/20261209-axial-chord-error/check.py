"""Check the finite-graph identities with uv run python check.py.

Use a free 6 x 2 strip, t = tanh(beta) = 1/5, and two sources
u=(1,0), v=(3,0). Horizontal reflection maps the source pair to its
parallel axial shift (with endpoints exchanged). Vertical reflection maps
the source pair to its parallel transverse shift.
The finite-graph and polynomial checks use rational arithmetic. A separate
floating-point check compares two formulas for the logarithmic chord.
"""

from fractions import Fraction as F
from math import comb, exp, fsum, log, log1p


def find_root(parent, vertex):
    while parent[vertex] != vertex:
        vertex = parent[vertex]
    return vertex


def graph():
    width, height = 6, 2

    def vertex(x, y):
        return y * width + x

    edges = [
        (vertex(x, y), vertex(x + dx, y + dy))
        for y in range(height)
        for x in range(width)
        for dx, dy in ((1, 0), (0, 1))
        if x + dx < width and y + dy < height
    ]
    return width * height, edges


def check_toggle():
    n, edges = graph()
    t = F(1, 5)
    a, b = t.numerator, t.denominator
    ne = len(edges)
    incidence = [(1 << x) ^ (1 << y) for x, y in edges]

    # Parity route: enumerate every edge subset with fixed boundary {u,v}.
    # Integer weight = b**ne * t**|A|.  For the toggled subsets use the
    # random variable t**(1-2*I_e), not the occupancy I_e itself.
    source = (1 << 1) ^ (1 << 3)
    ht_weight = [a**k * b ** (ne - k) for k in range(ne + 1)]
    fixed = []
    for mask in range(1 << ne):
        boundary = 0
        for i, edge_boundary in enumerate(incidence):
            if mask & (1 << i):
                boundary ^= edge_boundary
        if boundary == source:
            fixed.append((mask, ht_weight[mask.bit_count()]))

    norm = sum(weight for _, weight in fixed)

    def toggle_moment(edge_mask):
        return (
            sum(
                weight
                * t ** (edge_mask.bit_count() - 2 * (mask & edge_mask).bit_count())
                for mask, weight in fixed
            )
            / norm
        )

    # Independent spin route: a spin assignment has unnormalized weight
    # prod_e (1 + t*sigma_x*sigma_y).  Multiply all weights by b**ne.
    # Sum spin products for all possible pairs directly.
    spin_weight = [(b + a) ** (ne - k) * (b - a) ** k for k in range(ne + 1)]
    weights = []
    for spins in range(1 << n):
        disagree = sum((spins & e).bit_count() == 1 for e in incidence)
        weights.append(spin_weight[disagree])

    z = sum(weights)

    def G(x, y):
        pair = (1 << x) ^ (1 << y)
        return F(
            sum(
                weight if (spins & pair).bit_count() % 2 == 0 else -weight
                for spins, weight in enumerate(weights)
            ),
            z,
        )

    u, v = 1, 3
    base = G(u, v)
    print(f"Free 6 x 2 strip: {n} vertices, {ne} edges, t={t}")
    print(f"Fixed-source parity subsets: {len(fixed)}; G(u,v)={base}")
    assert base > 0

    # Third, independent route: enumerate actual FK bonds, with cluster
    # weight 2**k (including isolated vertices in k), and retain the
    # configurations in which u and v are connected.  No spin labels or
    # fixed-source parity weights enter this enumeration.
    p = 2 * t / (1 + t)
    a_fk, b_fk = p.numerator, p.denominator
    bond_weight = [a_fk**k * (b_fk - a_fk) ** (ne - k) for k in range(ne + 1)]
    connected = []
    total_fk = 0
    for mask in range(1 << ne):
        parent = list(range(n))
        components = n

        for i, (x, y) in enumerate(edges):
            if mask & (1 << i):
                rx, ry = find_root(parent, x), find_root(parent, y)
                if rx != ry:
                    parent[rx] = ry
                    components -= 1
        weight = bond_weight[mask.bit_count()] * 2**components
        total_fk += weight
        if find_root(parent, u) == find_root(parent, v):
            connected.append((mask, weight))

    cond_norm = sum(weight for _, weight in connected)
    assert F(cond_norm, total_fk) == base

    def fk_moment(edge_mask):
        return F(
            sum(weight for mask, weight in connected if mask & edge_mask == edge_mask),
            cond_norm,
        )

    print(f"FK p={p}; connected bond subsets: {len(connected)}")
    for label, u_image, v_image in (
        ("axial outward", 0, 4),
        ("axial parallel", 2, 4),
        ("transverse parallel", 7, 9),
    ):
        i = edges.index(tuple(sorted((u, u_image))))
        j = edges.index(tuple(sorted((v, v_image))))
        one = toggle_moment(1 << i)
        two = toggle_moment(1 << j)
        both = toggle_moment((1 << i) | (1 << j))
        cov = both - one * two

        q1 = G(u_image, v) / base
        q2 = G(u, v_image) / base
        q12 = G(u_image, v_image) / base
        assert (one, two, both, cov) == (q1, q2, q12, q12 - q1 * q2)
        if label == "axial outward":
            assert q1 != q2
        elif label == "transverse parallel":
            # Vertical reflection of the whole free strip, not an
            # invocation of infinite-volume translation invariance.
            assert q12 == 1 and q1 == q2
        elif label == "axial parallel":
            # Horizontal reflection x -> 5-x takes u to v_image and
            # v to u_image.  This is not translation invariance.
            assert q12 == 1

        open1 = fk_moment(1 << i)
        open2 = fk_moment(1 << j)
        open12 = fk_moment((1 << i) | (1 << j))
        assert open1 == p / 2 * (1 + q1)
        assert open2 == p / 2 * (1 + q2)
        assert open12 == (p / 2) ** 2 * (1 + q1 + q2 + q12)
        fk_cov = open12 - open1 * open2
        assert (2 / p) ** 2 * fk_cov == cov

        print(f"{label}:")
        print(f"  q1={q1}; q2={q2}; q12={q12}")
        print(
            f"  toggle covariance = (2/p)^2 FK covariance = {cov} ({float(cov):+.8f})"
        )
        print(f"  conditional FK covariance={fk_cov}")

    print("Parity, spin and actual FK moments and covariances: exact agreement.")


def check_chebyshev():
    # Coefficients of the shifted Chebyshev polynomials, in the x basis.
    # The recurrence is P_l = (4*x-2)*P_{l-1} - P_{l-2}.
    def polynomials(kmax):
        p = [[1], [-1, 2]]
        while len(p) <= kmax:
            prev, prev2 = p[-1], p[-2]
            nxt = [0] * (len(prev) + 1)
            for i, c in enumerate(prev):
                nxt[i] -= 2 * c
                nxt[i + 1] += 4 * c
            for i, c in enumerate(prev2):
                nxt[i] -= c
            p.append(nxt)
        return p

    def evaluate(p, x):
        val = F(0)
        for c in reversed(p):
            val = val * x + c
        return val

    for m in (1, 2, 3, 5, 8):
        kmax = 2 * m
        polys = polynomials(kmax)
        coeff = [
            F((2 if l else 1) * comb(4 * m, 2 * m - l), 2 ** (4 * m))
            for l in range(kmax + 1)
        ]
        # Verify the complete identity as a formal polynomial.
        full = [F(0)] * (kmax + 1)
        for c, p in zip(coeff, polys):
            for i, a_i in enumerate(p):
                full[i] += c * a_i
        assert full == [0] * kmax + [1]
        assert sum(coeff) == 1

        # |T_l(y)| <= 1 for y in [-1,1], proved independently of the
        # polynomial identity, gives x**(2m) >= partial sum - tail mass.
        # The grid check below is an additional finite arithmetic diagnostic.
        for x in (F(j, 16) for j in range(17)):
            partial, tail = F(0), F(1)
            for c, p in zip(coeff, polys):
                partial += c * evaluate(p, x)
                tail -= c
                assert partial - tail <= x**kmax <= partial + tail

        # A synthetic positive spectral measure on [0,1] checks the
        # short-interval certificate, including nonmultiples of m.
        if m in (2, 5, 8):
            lower = [F(0)] * m
            tail = sum(coeff[m:])
            for c, poly in zip(coeff[:m], polys[:m]):
                for j, a_j in enumerate(poly):
                    lower[j] += c * a_j
            lower[0] -= tail

            def q(k):
                return sum(
                    weight * z**k
                    for z, weight in (
                        (F(0), F(1, 6)),
                        (F(1, 2), F(1, 3)),
                        (F(4, 5), F(1, 3)),
                        (F(19, 20), F(1, 6)),
                    )
                )

            for n in (25, 29) if m == 5 else (m * m,):
                h, r = divmod(n, m)
                s = n + 2 * r
                assert 0 <= r < h and s + 2 * m * h == 3 * n
                assert n <= s <= s + (m - 1) * h < 2 * n
                cheb = sum(a_j * q(s + j * h) for j, a_j in enumerate(lower))
                cs = q(2 * n) ** 2 / q(n)
                bound = max(cs, cheb)
                assert bound > 0 and 0 <= q(3 * n) - bound <= 2 * tail * q(s)
                print(
                    f"Moment certificate (n,m)=({n},{m}), h={h}, r={r}, s={s}: passed."
                )

    print("Chebyshev identity and truncated bounds: exact checks passed.")


def check_chord():
    """Compare the exact finite tail collapse with the three raw log values."""
    theta = log(2) / log(3)

    def log_q(j):
        # Two positive Laplace components, multiplied by the uniform moment.
        return log(0.01 + 0.99 * exp(-j / 5)) - log1p(j)

    signs = set()
    for n in (2, 5, 8, 12, 16, 24, 32, 40, 64):
        direct = log_q(2 * n) - (1 - theta) * log_q(n) - theta * log_q(3 * n)
        signs.add(direct > 0)
        terms = []
        for j in range(n + 1, 3 * n):
            curvature = log_q(j - 1) + log_q(j + 1) - 2 * log_q(j)
            weight = (1 - theta) * n + theta * j - min(2 * n, j)
            terms.append(weight * curvature)
        tail = (2 * theta - 1) * n * (log_q(3 * n - 1) - log_q(3 * n))
        recovered = fsum(terms) + tail
        assert abs(recovered - direct) < 2e-12
    assert signs == {False, True}
    print("Signed chord and finite curvature sum agree for both signs.")


if __name__ == "__main__":
    check_toggle()
    check_chebyshev()
    check_chord()

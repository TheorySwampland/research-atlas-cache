#!/usr/bin/env python3
"""Check four-window responses to exp(t Y**2) for independent spins and a torus marginal."""
import argparse
import csv
from itertools import islice, product
from math import exp, fsum, isclose, log, log1p, sqrt


def parameters(n):
    if n < 4 or n % 4:
        raise ValueError("n must be a positive multiple of four")
    epsilon = (2 / n) ** 0.25
    return epsilon, (1 - epsilon) / 2


def binomial_moments(n, t, full=False):
    """Return E[Y**2], E[Y**4] for Y = sum(spins)/sqrt(n)."""
    # w(s) is relative to the weight at total spin s=0; w(-s)=w(s).
    # For t used here, 4t/n <= 2/(n+1). Also
    # log[(n-s)/(n+s+2)] = -2 atanh((s+1)/(n+1)) <= -2(s+1)/(n+1).
    # Thus w(s) is nonincreasing. A discarded tail costs at most 2n^3 w(s)
    # in any of the three unnormalised sums, since Y^4 <= n^2 and n >= 4.
    underflow_cut = -750 - log(2) - 3 * log(n)

    def terms():
        log_w = 0.0
        for s in range(0, n + 1, 2):
            if not full and 4*t/n <= 2/(n+1) and log_w < underflow_cut:
                break
            weight = (1 if s == 0 else 2) * exp(log_w)
            y_squared = s * s / n
            yield weight, weight * y_squared, weight * y_squared * y_squared
            if s < n:
                log_w += log1p(-s/n) - log1p((s+2)/n) + 4*t*(s+1)/n

    sums = [[], [], []]
    rows = terms()
    while batch := list(islice(rows, 4096)):
        for partials, column in zip(sums, zip(*batch)):
            partials.append(fsum(column))
    z, second, fourth = map(fsum, sums)
    return second / z, fourth / z


def four_windows(n, t, full=False):
    v, fourth = binomial_moments(n, t, full)
    # Exchangeability gives E[sigma_1 sigma_2] and E[sigma_1 ... sigma_4]
    # at distinct sites by expanding (sum sigma)^2 and (sum sigma)^4.
    pair = (v - 1) / (n - 1)
    quad = (n*fourth - (6*n-8)*v + 3*(n-2)) / ((n-1)*(n-2)*(n-3))
    # There are (n/4)^4 distinct cross-window site tuples, each of weight n^-2.
    return v, (n*n/256) * (3*pair*pair - quad)


def enumerate_spins(n, t):
    """Independent check using all states and the actual four window variables."""
    group = n // 4
    weighted = []
    for spins in product((-1, 1), repeat=n):
        x = [sum(spins[j:j+group]) / sqrt(n) for j in range(0, n, group)]
        y = sum(x)
        weight = exp(t*y*y)
        pairs = [x[i]*x[j] for i, j in ((0,1),(2,3),(0,2),(1,3),(0,3),(1,2))]
        weighted.append([weight] + [weight*z for z in [y*y, x[0]*x[1]*x[2]*x[3], *pairs]])
    z, *totals = map(fsum, zip(*weighted))
    v, quad, ab, cd, ac, bd, ad, bc = [value/z for value in totals]
    return v, ab*cd + ac*bd + ad*bc - quad


def torus_check(path):
    """Use the 4^3 native marginal at the four tetrahedral retained sites."""
    with open(path, newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    log_weights = {int(row["mask"]): float(row["log_weight_Jcrit"]) for row in rows}
    if len(rows) != 256 or set(log_weights) != set(range(256)):
        raise ValueError("expected one native log-weight per eight-spin mask")
    shift = max(log_weights.values())
    native = []
    for mask, value in log_weights.items():
        if not isclose(value, log_weights[255 ^ mask], rel_tol=0, abs_tol=1e-12):
            raise ValueError("native weights must be invariant under global spin flip")
        a, b, c, d = [2 * ((mask >> site) & 1) - 1 for site in (0, 3, 5, 6)]
        s2 = (a + b + c + d) ** 2
        native.append((exp(value - shift), (s2, s2*s2, a*b*c*d, a*b, c*d, a*c, b*d, a*d, b*c)))
    v0 = fsum(w * obs[0] for w, obs in native) / fsum(w for w, _ in native)
    print(f"4^3 torus: S=sum of four point spins, Var_0(S)={v0:.12f}, Y=S/sqrt(Var_0(S))")
    print("t       Var_t(Y)         raw_spin_K       original_Y_units_K    own_Y_units_K")
    for t in (0, 0.25, 0.5):
        weighted = [(w * exp(t * obs[0] / v0), obs) for w, obs in native]
        z = fsum(w for w, _ in weighted)
        s2, s4, quad, ab, cd, ac, bd, ad, bc = [
            fsum(w * obs[i] for w, obs in weighted) / z for i in range(9)
        ]
        v = s2 / v0
        raw_k = ab * cd + ac * bd + ad * bc - quad
        k = raw_k / v0**2
        print(f"{t:<7.2f} {v:.12f}   {raw_k:.12f}   {k:.12f}        {k/v**2:.12f}")
        if t == 0:
            d0 = 3 - s4 / s2**2
        if t == 0.25:
            gap = 1 / v - 0.5
            lower, upper = 6 * gap / 7, 48 * gap / 7
            assert lower - 1e-12 <= d0 <= upper + 1e-12
            print(f"d0={d0:.12f}, v_1/4={v:.12f}, bounds=[{lower:.12f}, {upper:.12f}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", nargs="*", type=int, default=[10_000, 1_000_000, 100_000_000])
    parser.add_argument("--full", action="store_true", help="iterate over every nonnegative total spin")
    parser.add_argument("--torus-logweight", metavar="PATH", help="also read the exact-logweight.tsv torus marginal")
    args = parser.parse_args()
    for t in (0.0, parameters(8)[1]):
        analytic = four_windows(8, t, full=True)
        enumerated = enumerate_spins(8, t)
        if not all(isclose(a, b, rel_tol=1e-12, abs_tol=1e-14) for a, b in zip(analytic, enumerated)):
            raise RuntimeError(f"eight-spin cross-check failed at t={t}: {analytic} vs {enumerated}")
    print("eight-spin direct enumeration passed at t=0 and at the tilted dose")
    print("n              epsilon          256*K4minus       epsilon*Var(Y)")
    for n in args.n:
        epsilon, t = parameters(n)
        v, k = four_windows(n, t, full=args.full)
        print(f"{n:<14d} {epsilon:.10f}     {256*k:.10f}       {epsilon*v:.10f}")
    if args.torus_logweight:
        torus_check(args.torus_logweight)


if __name__ == "__main__":
    main()

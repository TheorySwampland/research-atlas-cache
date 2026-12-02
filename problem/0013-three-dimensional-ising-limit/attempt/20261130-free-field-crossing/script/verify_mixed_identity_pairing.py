"""Exact dimension and null-pairing checks for the mixed identity route.

Run:
  uv run --no-project python script/verify_mixed_identity_pairing.py

Requires SymPy and the Python standard library.
"""
import json
import sympy as sp


def trace_norm(d, jv, kv):
    return sp.factor(
        2**jv * sp.factorial(jv) * sp.rf(d, jv)
        * 16**kv * sp.rf(d+jv, kv) * sp.factorial(kv)
        * sp.rf(sp.Rational(jv, 1)+sp.Rational(3, 2), kv)
        * sp.rf(d-sp.Rational(1, 2), kv)
    )


def trace_dim_formula(level_cutoff):
    return sp.binomial(level_cutoff+3, 3)-(level_cutoff+1)**2


def direct_trace_dim(level_cutoff):
    total = 0
    for n in range(level_cutoff+1):
        for kv in range(1, n//2+1):
            jv = n-2*kv
            total += 2*jv+1
    return total


def main():
    checks = 0
    dimensions = {}
    for cutoff in range(0, 10):
        d = trace_dim_formula(cutoff)
        assert sp.simplify(d-direct_trace_dim(cutoff)) == 0
        dimensions[str(cutoff)] = int(d)
        checks += 1

    eps = sp.symbols("eps", nonnegative=True)
    delta = sp.Rational(1, 2)+eps
    leading = {}
    for jv in range(5):
        for kv in range(1, 5):
            n = trace_norm(delta, jv, kv)
            limit = sp.simplify(sp.limit(n/eps, eps, 0, dir="+"))
            expected = (
                2**jv * sp.factorial(jv)
                * sp.rf(sp.Rational(1, 2), jv)
                * 16**kv * sp.rf(jv+sp.Rational(1, 2), kv)
                * sp.factorial(kv) * sp.rf(jv+sp.Rational(3, 2), kv)
                * sp.factorial(kv-1)
            )
            assert sp.simplify(limit-expected) == 0
            leading[f"j={jv},k={kv}"] = str(limit)
            checks += 1

    level_two = sp.simplify(trace_norm(delta, 0, 1))
    assert sp.simplify(level_two-12*delta*(2*delta-1)) == 0
    checks += 1

    for ncut in range(0, 8):
        for mcut in range(0, 5):
            rank = trace_dim_formula(ncut)*sp.binomial(mcut+3, 3)
            direct_even_dimension = sum(
                (2*jv+1)
                for level in range(mcut+1)
                for jv in range(level % 2, level+1, 2)
            )
            assert rank == direct_trace_dim(ncut)*direct_even_dimension
            checks += 1

    result = {
        "status": "pass",
        "arithmetic": "exact dimensions and Pochhammer limits",
        "checks": checks,
        "trace_ideal_dimension_through_N": dimensions,
        "leading_trace_norms": leading,
        "level_two_norm": str(level_two),
        "central_pairing_rank": (
            "dim(N_sigma through N)*binomial(M+3,3)"
        ),
        "scope": (
            "finite external Shapovalov pairing only; this script does "
            "not verify a crossing rank-sum bound. That earlier claim "
            "was invalid because the even and odd matrix cuts differ. "
            "See verify_crossing_realignment.py for the corrected witness."
        ),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

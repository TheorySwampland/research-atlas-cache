"""Check compressed prefix certificates and evaluate the fixed MRRW chord."""

from itertools import product
from math import log2, sqrt
import json

import numpy as np

from verify_expurgated_crossing import subspaces


def prefix_witnesses(n):
    """Check the exact Plotkin suffix witness and native counts for every prefix."""
    length_count = kernels = prefix_cases = 0
    for k in range(n+1):
        for span in subspaces(n, k):
            length_count += 1
            for m in range(n+1):
                suffix = n-m
                suffix_mask = 2**suffix-1
                multiplicities = [3**v.bit_count() for v in range(2**suffix)]
                for nonidentity in range(2**m):
                    prefix_cases += 1
                    bad_prefix = nonidentity << suffix
                    residual = [u for u in span if not u & bad_prefix]
                    assert len(residual) >= 2**max(0, k-nonidentity.bit_count())
                    if len(residual) == 1:
                        continue
                    kernels += 1
                    members = [u & suffix_mask for u in residual if u]
                    picked = min(members, key=int.bit_count)
                    w = picked.bit_count()
                    assert 2*w*(len(residual)-1) <= suffix*len(residual)
                    witness_count = native_count = 0
                    for bad_suffix, mult in enumerate(multiplicities):
                        if not bad_suffix & picked:
                            witness_count += mult
                        if any(not bad_suffix & word for word in members):
                            native_count += mult
                    assert witness_count == 4**(suffix-w) <= native_count
    return {"codes": length_count, "prefix_cases": prefix_cases, "nonzero_shortening": kernels}


def random_projector(rng, dim, rank):
    vectors = rng.normal(size=(dim, rank)) + 1j*rng.normal(size=(dim, rank))
    basis, _ = np.linalg.qr(vectors)
    return basis @ basis.conj().T


def projection_check():
    n, m, ell = 4, 2, 2
    dim = 2**n
    eye = np.eye(2)
    paulis = [eye, np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
              np.diag([1, -1])]

    def one_side(labels):
        matrix = np.kron(paulis[labels[0]], paulis[labels[1]])
        mask = (2 if labels[0] else 0) + bool(labels[1])
        return matrix, mask

    label_set = [one_side(labels) for labels in product(range(4), repeat=2)]
    full = [(np.kron(w, v), (mw << ell) | mv)
            for w, mw in label_set for v, mv in label_set]
    rng = np.random.default_rng(130057)
    core = random_projector(rng, 8, 5)
    pairs = [(random_projector(rng, dim, 9), random_projector(rng, dim, 7)),
             (np.kron(np.diag([1, 0]), core), np.kron(np.diag([0, 1]), core))]
    subset_checks = code_checks = 0
    q = 0.57
    prefix_mass = [q**(m-mask.bit_count())*((1-q)/3)**mask.bit_count()
                   for _, mask in label_set]
    assert abs(sum(prefix_mass)-1) < 1e-12
    for pair_number, (px, py) in enumerate(pairs):
        def overlap(s, u):
            return np.trace(px @ u.conj().T @ s @ u).real/dim

        small = [(u, mask) for u, mask in full if mask.bit_count() <= 1]
        translate, j = max(small, key=lambda entry: overlap(py, entry[0]))
        aligned = translate.conj().T @ py @ translate
        beta = overlap(aligned, np.eye(dim))
        if pair_number == 1:
            assert overlap(py, np.eye(dim)) < 1e-13 and beta > 0.3 and j == 8
        original = np.array([overlap(py, u) for u, _ in full])
        retained = np.array([overlap(aligned, u) for u, _ in full])
        # Check the external conjugation in the direct Bell-vector trace.
        projected = np.kron(px.conj(), aligned)
        for u, _ in full[::59]:
            vector = u.T.reshape(-1)/sqrt(dim)
            assert abs(vector.conj() @ projected @ vector - overlap(aligned, u)) < 1e-12
        conditioned = retained.reshape(4**m, 4**ell)
        beta_w = conditioned[:, 0]
        assert np.dot(prefix_mass, beta_w) >= beta**2-1e-12
        for w_index in range(4**m):
            for h in range(2**ell):
                keep = [i for i, (_, v_mask) in enumerate(label_set) if not v_mask & h]
                conditional = np.mean(conditioned[w_index, keep])
                assert abs(len(keep)/4**ell - 4.0**(-h.bit_count())) < 1e-14
                assert conditional >= beta_w[w_index]**2-1e-12
                subset_checks += 1
        for k in range(n+1):
            for span in subspaces(n, k):
                short = [u for u in span if u and not u & j]
                native = np.array([any(not u & mask for u in short) for _, mask in full])
                old_support = np.array([any(u and not u & mask for u in span) for _, mask in full])
                actual_retained = np.mean(native*retained)
                assert np.mean(old_support*original) >= actual_retained-1e-12
                assert abs(np.mean(native*original)-actual_retained) < 1e-12
                certified = 0.0
                for index, (_, w_mask) in enumerate(label_set):
                    choices = [u for u in short if not u & (w_mask << ell)]
                    if not choices:
                        continue
                    suffix_mask = (1 << ell)-1
                    h = min((u & suffix_mask for u in choices), key=int.bit_count)
                    weight = h.bit_count()
                    allowed = [vi for vi, (_, vm) in enumerate(label_set) if not vm & h]
                    assert all(native[index*4**ell+vi] for vi in allowed)
                    certified += 4.0**(-m-weight)*beta_w[index]**2
                assert actual_retained >= certified-1e-12
                code_checks += 1
    return {"qubits_per_leg": n, "prefix_length": m, "leg_pairs": len(pairs),
            "fixed_prefix_suffix_subset_checks": subset_checks, "code_projection_checks": code_checks,
            "includes_initially_disjoint_complex_legs": True, "matrix_tolerance": 1e-12}


def constants():
    x, q, p = 1/86, 33/70, 1/4
    r = -x*log2(x)-(1-x)*log2(1-x)
    s = 1-q
    low = 1-2*sqrt(x*(1-x))
    high = q*log2(q/p)+(1-q)*log2((1-q)/(1-p))
    slope = (high-low)/(s-r)
    intercept = low-slope*r
    physical_rate = 2-2**(2/3)
    intersection = intercept/(1-slope)
    assert r < intersection < physical_rate < s
    balanced = 2-intercept-slope*physical_rate
    assert balanced > 1.67066989
    assert 2-intersection > 1.62180250
    return {"suffix_entropy_argument": "1/86", "prefix_identity_probability": "33/70",
            "suffix_rate": r, "prefix_rate": s, "suffix_MRRW_cost": low, "prefix_tilt_cost": high,
            "interpolation_slope": slope, "interpolation_intercept": intercept,
            "balanced_rate": physical_rate, "balanced_prefix_fraction": (physical_rate-r)/(s-r),
            "balanced_crossed_exponent_bound": balanced, "worst_cut_exponent_bound": 2-intersection,
            "plotkin_balanced_crossed_bound": 1+physical_rate*log2(3)}


def main():
    record = {"scope": "Exact finite shortening and native erasure counts, numerical complex projection identities, and analytic asymptotic constants. The MRRW distance theorem is an external input.",
              "prefix_enumeration": {str(n): prefix_witnesses(n) for n in range(1, 7)},
              "adaptive_compression": projection_check(),
              "asymptotic_bound": constants()}
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()

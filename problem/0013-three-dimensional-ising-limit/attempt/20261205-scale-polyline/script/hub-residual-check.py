# /// script
# requires-python = ">=3.11"
# ///

"""Exact coefficient search for the four-copy common-star residual."""

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
import math
from pathlib import Path
import random


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "hub-residual-check.json"
SEED = 2026120518
RATIOS = ((1, 1), (101, 100), (3, 2), (3, 1), (11, 1), (401, 1))
PAIRS = tuple(combinations(range(4), 2))
MATCHINGS = ((0, 5), (1, 4), (2, 3))
HADAMARD = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (-1, 1, 1, -1))


@cache
def spins(n):
    return tuple((1, *tail) for tail in product((-1, 1), repeat=n-1))


@cache
def edge_weights(n, edges):
    return tuple(math.prod(aligned if state[i] == state[j] else opposed
                           for i, j, aligned, opposed in edges) for state in spins(n))


@cache
def efg_kernel(order, parity_a, parity_b):
    shift = (parity_a+parity_b)//2
    parity = (parity_a+parity_b)%2
    return tuple(tuple(math.comb(2*k+parity, 2*i+parity_a) for i in range(k-shift+1))
                 for k in range(order+1))


def efg(a, b, parity_a=0, parity_b=0):
    """Multiply exponential generating functions indexed by one power parity."""
    shift = (parity_a+parity_b)//2
    return [sum(factor*a[i]*b[k-shift-i] for i, factor in enumerate(row))
            for k, row in enumerate(efg_kernel(len(a)-1, parity_a, parity_b))]


def _moment_rows(edges, windows, y):
    n = len(y)
    rows = defaultdict(lambda: [0]*12)
    normalizer = 0
    for sigma, native in zip(spins(n), edge_weights(n, edges)):
        x = [sum(w*s for w, s in zip(window, sigma)) for window in windows]
        field = sum(w*s for w, s in zip(y, sigma))
        sign = 1 if field >= 0 else -1
        row = rows[abs(field)]
        row[0] += native
        for k, (i, j) in enumerate(PAIRS, start=1):
            row[k] += native*x[i]*x[j]
        row[7] += native*math.prod(x)
        for k, a in enumerate(x, start=8):
            row[k] += native*sign*a
        normalizer += native
    return normalizer, rows


def residual_coefficients(edges, windows, y, order):
    """Return ((2m)!*Z_native^4*[s^(2m)]B) for m=0,...,order."""
    normalizer, rows = _moment_rows(edges, windows, y)
    moments = [[0]*(order+1) for _ in range(12)]
    for field, row in rows.items():
        power = 1
        field_square = field*field
        odd_weight = [field*a for a in row[8:]]
        for m in range(order+1):
            for k, value in enumerate(row[:8]):
                moments[k][m] += value*power
            for k, value in enumerate(odd_weight, start=8):
                moments[k][m] += value*power
            power *= field_square
    z, *nontrivial = moments
    pairs, four, odd = nontrivial[:6], nontrivial[6], nontrivial[7:]
    current = [-x for x in efg(z, four)]
    for i, j in MATCHINGS:
        current = [a+b for a, b in zip(current, efg(pairs[i], pairs[j]))]
    full = efg(efg(z, z), current)
    hub = efg(efg(odd[0], odd[1], 1, 1), efg(odd[2], odd[3], 1, 1))
    return [a-2*b for a, b in zip(full, hub)], normalizer


def _laurent_product(a, b):
    result = defaultdict(int)
    for ea, va in a.items():
        if va:
            for eb, vb in b.items():
                result[ea+eb] += va*vb
    return dict(result)


def _laurent_sum(result, term, factor):
    for exponent, coeff in term.items():
        result[exponent] += factor*coeff


def independent_exponential_check(edges, windows, y, coefficients):
    """Expand in exp(s) first, and then take the exact derivatives."""
    moments = [defaultdict(int) for _ in range(12)]
    for sigma, native in zip(spins(len(y)), edge_weights(len(y), edges)):
        x = [sum(w*s for w, s in zip(window, sigma)) for window in windows]
        field = sum(w*s for w, s in zip(y, sigma))
        for flip in (-1, 1):
            exponent = flip*field
            moments[0][exponent] += native
            for k, (i, j) in enumerate(PAIRS, start=1):
                moments[k][exponent] += native*x[i]*x[j]
            moments[7][exponent] += native*math.prod(x)
            for k, a in enumerate(x, start=8):
                moments[k][exponent] += native*a*flip
    z2 = _laurent_product(moments[0], moments[0])
    result = defaultdict(int)
    for i, j in MATCHINGS:
        _laurent_sum(result, _laurent_product(z2, _laurent_product(moments[i+1], moments[j+1])), 1)
    _laurent_sum(result, _laurent_product(z2, _laurent_product(moments[0], moments[7])), -1)
    _laurent_sum(result, _laurent_product(_laurent_product(moments[8], moments[9]),
                                         _laurent_product(moments[10], moments[11])), -2)
    if any(value != result[-exponent] for exponent, value in list(result.items())):
        raise ArithmeticError("common hub residual must be even in s")
    for m, expected in enumerate(coefficients):
        got = sum(coefficient*power**(2*m) for power, coefficient in result.items())
        if got != 16*expected:
            raise ArithmeticError("exponential and EGF coefficient routes disagree")
    return {k: v*(2 if k else 1) for k, v in result.items() if k >= 0 and v}


def _all_orders_from_exponents(exponents, checked_order):
    """An Abel or a largest-exponent certificate for an individual finite instance."""
    if not exponents:
        return "identically_zero"
    suffix = 0
    suffix_positive = True
    for k in sorted(exponents, reverse=True):
        suffix += exponents[k]
        suffix_positive &= suffix >= 0
    if suffix_positive:
        return "nonnegative_exponent_suffix_sums"
    top = max(exponents)
    power = 2*checked_order
    if exponents[top] > 0 and exponents[top]*top**power >= sum(-v*k**power for k, v in exponents.items() if v < 0):
        return "largest_exponent_dominates_all_negative_terms_after_checked_order"
    return "no_tested_all_orders_certificate"


def _unit(n, site):
    return tuple(int(i == site) for i in range(n))


def _orthogonal(sigmas):
    return tuple(sum(a*b for a, b in zip(color, sigmas))//2 for color in HADAMARD)


LOCAL_STATES = tuple(_orthogonal(spin) for spin in product((-1, 1), repeat=4))


@cache
def _local_sum(exponents):
    return sum(math.prod(value**degree for value, degree in zip(state, exponents)) for state in LOCAL_STATES)


def _verify_local_states():
    axes = [state for state in LOCAL_STATES if sum(x != 0 for x in state) == 1 and max(map(abs, state)) == 2]
    corners = [state for state in LOCAL_STATES if all(abs(x) == 1 for x in state) and math.prod(state) == 1]
    if len(set(axes)) != 8 or len(set(corners)) != 8:
        raise ArithmeticError("site transform did not give the eight axis and eight positive-parity corner states")
    count = 0
    for exp in product(range(7), repeat=4):
        value = _local_sum(exp)
        legal = len({x % 2 for x in exp}) == 1
        if value < 0 or bool(value) != legal:
            raise ArithmeticError("local monomials violate the parity or positivity rule")
        count += 1
    return {"axis_states": axes, "positive_parity_corners": corners, "monomials_checked": count,
            "allowed_site_parities": [[0, 0, 0, 0], [1, 1, 1, 1]]}


def _partitions(items):
    if not items:
        yield ()
        return
    head, *rest = items
    for partition in _partitions(rest):
        yield ((head,), *partition)
        for i, block in enumerate(partition):
            yield partition[:i] + ((head, *block),) + partition[i+1:]


def _cumulant(items, moments):
    return sum((-1)**(len(partition)-1)*math.factorial(len(partition)-1)
               * math.prod(moments[sum(1 << i for i in block)] for block in partition)
               for partition in _partitions(items))


def _verify_cumulant_prefactors():
    coefficients = {}
    for partition in _partitions(list(range(4))):
        coefficient = math.prod(Fraction(sum(math.prod(HADAMARD[color][replica] for color in block)
                                             for replica in range(4)), 2**len(block)) for block in partition)
        if coefficient:
            label = "|".join("".join("TUVW"[color] for color in block) for block in partition)
            coefficients[label] = str(coefficient)
    if coefficients != {"T|UVW": "-1", "TUVW": "-1/4"}:
        raise ArithmeticError("unexpected joint moment/cumulant partition prefactor")
    return coefficients


def _tilted_moments(edges, windows, y, ratio):
    native_partition, field_partition = 0, Fraction(0)
    numerators = [Fraction(0)]*16
    full = []
    for spin in product((-1, 1), repeat=len(y)):
        native = math.prod(a if spin[i] == spin[j] else b for i, j, a, b in edges)
        field = sum(w*s for w, s in zip(y, spin))
        weight = native * ratio**field
        mark = tuple(sum(w*s for w, s in zip(window, spin)) for window in windows)
        native_partition += native
        field_partition += weight
        full.append((weight, mark))
        for mask in range(16):
            numerators[mask] += weight * math.prod(mark[i] for i in range(4) if mask >> i & 1)
    return [value / field_partition for value in numerators], native_partition, field_partition, full


def _marked_transforms(replicas):
    return [tuple(sum(HADAMARD[color][r]*replicas[r][i] for r in range(4)) for i in range(4))
            for color in range(4)]


def _hadamard_numerators(transforms):
    values = []
    for i in range(4):
        order = (i, *(j for j in range(4) if j != i))
        values.append(math.prod(transforms[c][label] for c, label in enumerate(order)))
    return values


def _verify_field_identity(edges, windows, y, ratio):
    moments, native_z, field_z, full = _tilted_moments(edges, windows, y, ratio)
    kappa4 = _cumulant(range(4), moments)
    predicted = [-kappa4/4 - moments[1 << i]*_cumulant([j for j in range(4) if j != i], moments) for i in range(4)]
    factors = [Fraction(0)]*4
    for i in range(4):
        order = (i, *(j for j in range(4) if j != i))
        for indices in product(range(4), repeat=4):
            masks = [0]*4
            for label, replica in zip(order, indices):
                masks[replica] |= 1 << label
            coefficient = math.prod(HADAMARD[c][r] for c, r in enumerate(indices))
            factors[i] += Fraction(coefficient, 16)*math.prod(moments[mask] for mask in masks)
    if len(y) <= 3:
        direct = [Fraction(0)]*4
        for copies in product(full, repeat=4):
            raw = _marked_transforms([mark for _, mark in copies])
            density = math.prod(weight for weight, _ in copies)
            for i, value in enumerate(_hadamard_numerators(raw)):
                direct[i] += density*value
        if [a/(16*field_z**4) for a in direct] != factors:
            raise ArithmeticError("full replica sum disagrees with the mark-membership expansion")
    m = [moments[1 << i] for i in range(4)]
    w = sum(moments[(1 << i)|(1 << j)]*moments[15 ^ ((1 << i)|(1 << j))] for i, j in ((0, 1), (0, 2), (0, 3)))
    r = w-moments[15]-2*math.prod(m)
    if factors != predicted or sum(factors) != r:
        raise ArithmeticError("four-copy Hadamard identity failed")
    return {"edges": edges, "windows": windows, "Y": y, "exp_s": str(ratio),
            "four_Hadamard_reads": list(map(str, factors)), "residual_R": str(r),
            "normalized_B_equals_Z_power_four_times_R": str((field_z/native_z)**4*r),
            "checked_by_full_four_replica_configuration_sum": len(y) <= 3}


def _four_compositions(total):
    return ((a, b, c, total-a-b-c) for a in range(total+1) for b in range(total-a+1)
            for c in range(total-a-b+1))


def _verify_joint_polynomial():
    # Two underlying sites, one original coupling J, and four weighted marks.
    windows = ((1, 0), (0, 2), (1, 1), (3, 1))
    y = (1, 3)
    edge_order, field_order = 5, 10
    derivative_sum = [[0]*(field_order+1) for _ in range(edge_order+1)]
    for sa, sb in product(tuple(product((-1, 1), repeat=4)), repeat=2):
        ha, hb = _orthogonal(sa), _orthogonal(sb)
        edge = sum(a*b for a, b in zip(sa, sb))
        if edge != sum(a*b for a, b in zip(ha, hb)):
            raise ArithmeticError("Hadamard rotation did not preserve the same-color edge energy")
        source = y[0]*sum(sa) + y[1]*sum(sb)
        if source != 2*(y[0]*ha[0]+y[1]*hb[0]):
            raise ArithmeticError("common field did not rotate entirely to color T")
        insertion = sum(_hadamard_numerators([tuple(w[0]*a+w[1]*b for w in windows) for a, b in zip(ha, hb)]))
        for k in range(edge_order+1):
            for m in range(field_order+1):
                derivative_sum[k][m] += insertion*edge**k*source**m

    insertions = defaultdict(int)
    for i in range(4):
        order = (i, *(j for j in range(4) if j != i))
        for sites in product((0, 1), repeat=4):
            exponents = [[0]*4 for _ in range(2)]
            for color, site in enumerate(sites):
                exponents[site][color] += 1
            insertions[tuple(map(tuple, exponents))] += math.prod(windows[label][site] for label, site in zip(order, sites))
    expanded = [[0]*(field_order+1) for _ in range(edge_order+1)]
    nonzero = 0
    for k in range(edge_order+1):
        for color_count in _four_compositions(k):
            edge_multinomial = math.factorial(k)//math.prod(math.factorial(v) for v in color_count)
            for m in range(field_order+1):
                for left in range(m+1):
                    field_factor = math.comb(m, left)*(2*y[0])**left*(2*y[1])**(m-left)
                    for (ma, mb), weight in insertions.items():
                        ea = tuple(a+c+(left if i == 0 else 0) for i, (a, c) in enumerate(zip(ma, color_count)))
                        eb = tuple(b+c+(m-left if i == 0 else 0) for i, (b, c) in enumerate(zip(mb, color_count)))
                        coefficient = weight*edge_multinomial*field_factor*_local_sum(ea)*_local_sum(eb)
                        if coefficient:
                            # Each color U,V,W has global odd degree. A nonzero
                            # term therefore has an odd number of all-odd sites.
                            all_odd = sum(all(p % 2 for p in row) for row in (ea, eb))
                            if coefficient < 0 or all_odd % 2 != 1 or m % 2:
                                raise ArithmeticError("joint expansion violates the four-odd-site selection rule")
                            nonzero += 1
                        expanded[k][m] += coefficient
    if derivative_sum != expanded:
        raise ArithmeticError("joint integer expansion disagrees with four-replica differentiation")
    return {"windows": windows, "Y": y, "checked_edge_degree": edge_order, "checked_field_degree": field_order,
            "number_of_nonzero_expansion_terms_checked": nonzero,
            "integer_mixed_derivative_numerators_by_edge_then_field_degree": derivative_sum,
            "normalization": "divide by 16^2, then multiplying out J^k*s^m requires k!m!; the native partition relative to the flat prior remains outside the normalized B"}


def verify_hadamard():
    cases = (
        ((), ((1,),)*4, (2,), Fraction(9, 8)),
        (((0, 1, 5, 2),), ((1, 0), (0, 1), (2, 1), (0, 1)), (1, 3), Fraction(5, 4)),
        (((0, 1, 3, 2), (1, 2, 2, 1), (0, 2, 5, 3)),
         ((1, 0, 0), (0, 2, 1), (0, 1, 0), (3, 0, 2)), (1, 2, 3), Fraction(7, 6)),
        (((0, 1, 3, 1), (1, 2, 2, 1), (2, 3, 3, 2)),
         tuple(_unit(4, i) for i in range(4)), (1, 2, 3, 4), Fraction(11, 10)),
    )
    return {"local_selection": _verify_local_states(),
            "nonzero_cumulant_partition_prefactors": _verify_cumulant_prefactors(),
            "field_identity_checks": [_verify_field_identity(*case) for case in cases],
            "joint_integer_coefficients": _verify_joint_polynomial(),
            "argument": [
                "Multiply the sum of the four T_i U_j V_k W_l identities by Z(s)^4. The cumulant identity gives the stated B(s).",
                "Use four independent flat original spin replicas. The rotated original-edge exponent is a sum of same-color products with nonnegative couplings. The common positive field is 2s times the T-color window.",
                "Each unnormalized joint edge/field coefficient is a sum of products of nonnegative single-site moments. Every contributing term contains an odd number of original sites at which the four color degrees are all odd, since U,V,W each have globally odd degree.",
                "The normalized B(s) divides this joint expansion by the fourth power of the zero-field native partition relative to the flat prior. At fixed original couplings this positive scale preserves every s² coefficient.",
            ],
            "native_J_normalization_check": "For one edge and windows (sigma_1,sigma_1,sigma_2,sigma_2) at s=0, normalized B=2*tanh(J)^2. Its J^4 coefficient is -4/3. The joint edge/field positivity concerns the unnormalized numerator."}


def _examples(order):
    independent = tuple(_unit(4, i) for i in range(4))
    repeated = (_unit(2, 0),)*3 + (_unit(2, 1),)
    tests = (
        ("independent_disjoint", (), independent, (1, 1, 1, 1)),
        ("independent_three_repeated", (), repeated, (1, 1)),
        ("single_site_all_repeated", (), ((1,),)*4, (2,)),
        ("four_path", ((0, 1, 2, 1), (1, 2, 3, 2), (2, 3, 5, 2)), independent, (1, 3, 2, 5)),
    )
    examples = []
    for label, edges, windows, y in tests:
        coefficients, norm = residual_coefficients(edges, windows, y, order)
        exponents = independent_exponential_check(edges, windows, y, coefficients)
        if (label == "independent_disjoint" and any(coefficients) or
                label == "independent_three_repeated" and coefficients[1] != 4*norm**4 or
                label == "single_site_all_repeated" and coefficients != [2*4**(2*m) for m in range(order+1)]):
            raise ArithmeticError("exact elementary residual benchmark failed")
        examples.append({"name": label, "edges": edges, "windows": windows, "Y": y,
                         "B_even_coefficients": [str(Fraction(value, math.factorial(2*m)*norm**4))
                                                 for m, value in enumerate(coefficients)],
                         "exact_all_orders_certificate": _all_orders_from_exponents(exponents, order),
                         "cosh_expansion_of_normalized_B": {str(k): str(Fraction(v, 16*norm**4))
                                                               for k, v in sorted(exponents.items())}})
    return examples


def _connected(n, pairs):
    reached = {0}
    for _ in range(n):
        for i, j in pairs:
            if i in reached or j in reached:
                reached.update((i, j))
    return len(reached) == n


def representatives(n):
    """Connected simple graph representatives under label permutations."""
    possible = tuple(combinations(range(n), 2))
    index = {edge: k for k, edge in enumerate(possible)}
    relabel = [tuple(1 << index[tuple(sorted((p[i], p[j])))] for i, j in possible) for p in permutations(range(n))]
    visited = set()
    for mask in range(1 << len(possible)):
        if mask in visited or mask.bit_count() < n-1:
            continue
        positions = tuple(i for i in range(len(possible)) if mask >> i & 1)
        pairs = tuple(possible[i] for i in positions)
        for target in relabel:
            visited.add(sum(target[i] for i in positions))
        if _connected(n, pairs):
            yield pairs


def deterministic_cases():
    for n in range(1, 7):
        point = tuple(_unit(n, i) for i in range(n))
        marks = list(combinations_with_replacement(range(n), 4)) if n <= 3 else list(combinations(range(n), 4))
        if n >= 4:
            marks += [(0, 0, 0, 0), (0, 0, 0, n-1), (0, 0, n-1, n-1), (0, 0, 1, n-1)]
        y_cases = [tuple(1 for _ in range(n)), tuple(1+2*i for i in range(n))]
        if n <= 4:
            y_cases.append(_unit(n, 0))
        for shape in representatives(n):
            for j in RATIOS:
                edges = tuple((*edge, *j) for edge in shape)
                for mark in marks:
                    label = "disjoint_points" if len(set(mark)) == 4 else "repeated_points"
                    windows = tuple(point[i] for i in mark)
                    for y in y_cases:
                        yield n, edges, windows, y, label


def random_cases(rng, count):
    for trial in range(count):
        n = 2 + trial % 7
        shape = []
        for i, j in combinations(range(n), 2):
            if rng.random() < ((trial % 3)+1)/4:
                shape.append((i, j, *rng.choice(RATIOS)))
        mode = trial % 5
        if mode == 0 and n >= 4:
            index = rng.sample(range(n), 4)
            windows = tuple(_unit(n, i) for i in index)
            label = "disjoint_points"
        elif mode <= 1:
            windows = tuple(_unit(n, rng.randrange(n)) for _ in range(4))
            label = "point_repetitions_allowed"
        elif mode == 2 and n >= 4:
            category = list(range(4)) + [rng.randrange(4) for _ in range(n-4)]
            rng.shuffle(category)
            weights = [rng.choice((1, 2, 4, 8)) for _ in range(n)]
            windows = tuple(tuple(weights[i] if m == kind else 0 for i, kind in enumerate(category)) for m in range(4))
            label = "disjoint_weighted"
        else:
            windows = tuple(tuple(rng.choice((0, 0, 1, 2, 4, 8, 16)) for _ in range(n)) for _ in range(4))
            windows = tuple(window if any(window) else _unit(n, rng.randrange(n)) for window in windows)
            label = "overlap_allowed_weighted"
        y = tuple(rng.choice((0, 1, 2, 3, 5, 8, 16, 32)) for _ in range(n))
        if not any(y):
            y = _unit(n, 0)
        yield n, tuple(shape), windows, y, label


def check(order, random_count, exponential_count):
    examples = _examples(order)
    rng = random.Random(SEED)
    candidates = (deterministic_cases(), random_cases(rng, random_count))
    counts = defaultdict(lambda: [0]*3)
    violations = {}
    tested = 0
    exponential_counts = defaultdict(int)
    for origin, cases in zip(("exhaustive_small", "heterogeneous_random"), candidates):
        for n, edges, windows, y, label in cases:
            coeff, normalizer = residual_coefficients(edges, windows, y, order)
            tested += 1
            first_negative = None
            for m, value in enumerate(coeff):
                counts[(origin, n, label, m)][(value > 0)-(value < 0)+1] += 1
                if value < 0 and first_negative is None:
                    first_negative = m
            if first_negative is not None:
                exponents = independent_exponential_check(edges, windows, y, coeff)
                key = (n, first_negative)
                if key not in violations:
                    violations[key] = {
                        "origin": origin, "n": n, "edges": edges, "windows": windows, "Y": y,
                        "negative_s_power": 2*first_negative,
                        "negative_coefficient": str(Fraction(coeff[first_negative], math.factorial(2*first_negative)*normalizer**4)),
                        "integer_sequence": list(map(str, coeff)), "half_native_partition": str(normalizer),
                        "exponential_coefficient_crosscheck": {str(k): str(v) for k, v in sorted(exponents.items())},
                    }
            elif origin == "heterogeneous_random" and sum(exponential_counts.values()) < exponential_count:
                exponents = independent_exponential_check(edges, windows, y, coeff)
                certificate = _all_orders_from_exponents(exponents, order)
                exponential_counts[certificate] += 1
    return {
        "format": "hub-residual-check/1", "seed": SEED, "maximum_s_power": 2*order,
        "tested_models": tested, "integer_coefficient_convention": "coefficient of s^(2m) multiplied by (2m)! and the fourth power of the half native partition sum",
        "edge_convention": ["vertex_i", "vertex_j", "aligned_weight", "opposed_weight"],
        "coefficient_count_by_scope": [
            {"origin": scope, "vertices": n, "marks": label, "power_of_s": 2*m,
             "negative": stat[0], "zero": stat[1], "positive": stat[2]}
            for (scope, n, label, m), stat in sorted(counts.items())
        ],
        "negative_witnesses_by_vertices_and_first_negative_order": [value for _, value in sorted(violations.items())],
        "independent_exponential_checks_for_random_subset": dict(exponential_counts),
        "elementary_and_weighted_checks": examples,
        "four_copy_switching_gap": "Pairwise switching makes the product of hub-mark source sums a condition that the hub joins each mark pair in the union of that pair's source-current copy and one sourceless copy. It implies connectivity in all four copies together. The four-point switching event uses the two sourced copies. These event conditions require a further comparison.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, default=20, help="degree in the variable s²")
    parser.add_argument("--random", type=int, default=4000)
    parser.add_argument("--exponential-checks", type=int, default=160)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--verification-only", action="store_true", help="reuse the saved coefficient scan and run exact Hadamard checks")
    args = parser.parse_args()
    if args.order < 2 or args.random < 0 or args.exponential_checks < 0:
        parser.error("order must be at least two and sample counts nonnegative")
    result = json.loads(args.output.read_text()) if args.verification_only else check(args.order, args.random, args.exponential_checks)
    result["hadamard_verification"] = verify_hadamard()
    temporary = args.output.with_suffix(".pending")
    temporary.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    temporary.replace(args.output)
    print(f"{result['tested_models']} exact cases, {len(result['negative_witnesses_by_vertices_and_first_negative_order'])} negative witness groups")


if __name__ == "__main__":
    main()

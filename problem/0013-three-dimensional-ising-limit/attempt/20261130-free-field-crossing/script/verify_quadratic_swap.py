"""Exhaust the quadratic sign functions on one and two Bell pairs."""
import json
from itertools import combinations, product
from fractions import Fraction

import sympy as sp


def polar_basis(n):
    return tuple(1 << i for i in range(2*n))


def q(x):
    return ((x & (x >> 1)) & 0x55555555).bit_count() % 2


def omega(x, y):
    return q(x ^ y) ^ q(x) ^ q(y)


def bit(table, x):
    return (table >> x) & 1


def truth_table(values):
    return sum(int(v) << i for i, v in enumerate(values))


def linear_map(columns, x):
    out = 0
    for i, col in enumerate(columns):
        if (x >> i) & 1:
            out ^= col
    return out


def polynomials(n):
    """Truth tables, including the independent constant monomial."""
    size = 4**n
    basis = [truth_table([1]*size)]
    basis.extend(truth_table(int((x & b) != 0) for x in range(size))
                 for b in polar_basis(n))
    for a, b in combinations(polar_basis(n), 2):
        basis.append(truth_table((x & (a|b)) == (a|b) for x in range(size)))
    return [linear_map(basis, mask) for mask in range(1 << len(basis))]


def polar_operator(f, n):
    """Compute v from the defining bilinear form omega(x, v) on basis bits."""
    cols = []
    for b in polar_basis(n):
        value = 0
        for i, a in enumerate(polar_basis(n)):
            coefficient = bit(f,a ^ b)^bit(f,a)^bit(f,b)^bit(f,0)
            value |= coefficient << (i ^ 1)
        cols.append(value)
    return cols


def symplectic_coordinates(f, g, n):
    """Choose one paired symplectic basis for every joint eigenspace."""
    size = 4**n
    pf, pg = polar_operator(f, n), polar_operator(g, n)
    basis = []
    masks = []
    for b1, b2 in product(range(2), repeat=2):
        space = [x for x in range(size)
                 if linear_map(pf,x) == b1*x and linear_map(pg,x) == b2*x]
        while len(space)>1:
            x = next(v for v in space if v)
            y = next(v for v in space if omega(x,v))
            basis += [x, y]
            masks.append((b1, b2))
            space = [v for v in space if not omega(x,v) and not omega(y,v)]
    assert len(basis) == 2*n
    return [linear_map(basis, y) for y in range(size)], masks


def classify(n):
    size = 4**n
    fs = polynomials(n)
    assert len(set(fs)) == len(fs)
    accepted = {}
    for f in fs:
        vals = [sum((-1)**(bit(f,x)^q(x^y)) for x in range(size))
                for y in range(size)]
        if min(vals) < 0:
            continue
        pf = polar_operator(f, n)
        assert all(linear_map(pf, v)==v for v in pf)
        accepted[f] = pf

    tested = 0
    for f, g in combinations(accepted, 2):
        h = f^g
        if h not in accepted:
            continue
        coords, masks = symplectic_coordinates(f, g, n)
        canonical = [[sum(m[k]*q((y >> (2*i))&3) for i,m in enumerate(masks))%2
                      for y in range(size)] for k in range(2)]
        assert any(all(bit(f,coords[y])==canonical[0][y^w] and
                       bit(g,coords[y])==canonical[1][y^w] for y in range(size))
                   for w in range(size))
        tested += 1
    return {"qubit_pairs": n, "quadratic_functions": len(fs),
            "admissible_reflections": len(accepted), "compatible_generator_pairs": tested}


def check_bell_transform():
    """Use real Pauli representatives I,X,Z,XZ; Bell projectors ignore phases."""
    I, X, Z = sp.eye(2), sp.Matrix([[0,1],[1,0]]), sp.diag(1,-1)
    pauli = [I,X,Z,X*Z]
    count = 0
    for n in (1,2):
        dim = 2**n
        e = sp.Matrix([int(i==j) for i in range(dim) for j in range(dim)])/sp.sqrt(dim)
        bell = []
        for x in range(4**n):
            matrix = sp.kronecker_product(*(pauli[(x >> (2*i))&3] for i in range(n)))
            vector = sp.kronecker_product(sp.eye(dim), matrix)*e
            bell.append(vector*vector.H)
        for x, px in enumerate(bell):
            tx = sp.Matrix(dim*dim,dim*dim,lambda k,l:
                           px[(l//dim)*dim + k%dim, (k//dim)*dim + l%dim])
            expected = sum(((-1)**q(x^y)*py for y,py in enumerate(bell)),
                           sp.zeros(dim*dim))/dim
            assert tx==expected
            count += 1
    return count


def enumerate_all_two_pair_groups():
    # In the truth-table representation the sign sum in (1) is a
    # Hamming distance to the translated swap pattern.
    dim = 16
    shifted = [truth_table(q(x^y) for x in range(dim)) for y in range(dim)]
    ranks = {}
    for f in range(1 << dim):
        spectrum = [dim-2*(f^g).bit_count() for g in shifted]
        if min(spectrum) >= 0:
            ranks[f] = sum(v > 0 for v in spectrum)
    groups = {(0,)}
    summaries = []
    min_trivial, min_parameter = dim, Fraction(1)
    while groups:
        next_groups = set()
        for group in groups:
            negative = 0
            for f in group:
                negative |= f
            trivial_dim = dim-negative.bit_count()
            ratio = Fraction(sum(ranks[f] for f in group), dim*len(group))
            min_trivial = min(min_trivial, trivial_dim)
            min_parameter = min(min_parameter, ratio)
            for f in ranks:
                if f not in group and all((f ^ x) in ranks for x in group):
                    extension = tuple(sorted(set(group) | {x^f for x in group}))
                    next_groups.add(extension)
        summaries.append([len(next(iter(groups))), len(groups)])
        groups = next_groups
    assert [count for _, count in summaries] == [1, 232, 1080, 80]
    # The two independent single-pair swaps attain both minima.
    swap0 = truth_table(q(x & 3) for x in range(dim))
    swap1 = truth_table(q(x >> 2) for x in range(dim))
    standard = [0, swap0, swap1, swap0^swap1]
    assert dim-(swap0|swap1).bit_count() == min_trivial == 9
    assert Fraction(sum(ranks[f] for f in standard), dim*len(standard)) == min_parameter == Fraction(25,64)
    return {"all_boolean_sign_functions": 1 << dim, "admissible":len(ranks),
            "group_order_and_count": summaries, "least_invariant_dimension":min_trivial,
            "least_normalized_crossed_support_sum":str(min_parameter)}


rows = [classify(n) for n in (1,2)]
assert [r["admissible_reflections"] for r in rows]==[5,97]
print(json.dumps({"status":"pass", "bell_projector_partial_transposes":check_bell_transform(),
                  "exhaustive_checks":rows, "all_two_pair_group_checks":enumerate_all_two_pair_groups()},indent=2))

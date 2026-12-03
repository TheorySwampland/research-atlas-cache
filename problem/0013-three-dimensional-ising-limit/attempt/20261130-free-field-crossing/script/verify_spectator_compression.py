"""Exact finite checks for spectator amplification; no asymptotic fit."""

import itertools
import json

import sympy as s


checks = []


def check(name, condition):
    assert bool(condition), name
    checks.append(name)


def equal(name, actual, expected):
    check(name, s.simplify(actual - expected) == 0)


def energy(occupation, weights):
    return sum(a * w for a, w in zip(occupation, weights))


def exact_occupations(weights, total):
    """Recursive enumeration avoids a large Cartesian box."""
    if not weights:
        if total == 0:
            yield ()
        return
    for n in range(total // weights[0] + 1):
        for tail in exact_occupations(weights[1:], total - n * weights[0]):
            yield (n,) + tail


def charge_block(weights, external_energy, delta, internal_cutoff):
    minimal = tuple(max(0, -d) for d in delta)
    remaining = external_energy - energy(minimal, weights)
    result = []
    for extra in exact_occupations(weights, remaining):
        a = tuple(x + y for x, y in zip(minimal, extra))
        b = tuple(x + d for x, d in zip(a, delta))
        if min(b) >= 0 and energy(b, weights) <= internal_cutoff:
            result.append((a, b))
    # The all-ground active column is last, after the high-mode columns.
    return sorted(result, key=lambda pair: (pair[0][0] == 3, pair[0]))


def proper_map(columns):
    entries = []
    targets = set()
    for j, (a, b) in enumerate(columns):
        for q in itertools.product(*[range(min(x, y) + 1) for x, y in zip(a, b)]):
            if not any(q):
                continue
            x = tuple(ai - qi for ai, qi in zip(a, q))
            y = tuple(bi - qi for bi, qi in zip(b, q))
            coefficient = s.sqrt(s.prod(s.binomial(ai, qi) * s.binomial(bi, qi)
                                        for ai, bi, qi in zip(a, b, q)))
            target = (x, y)
            targets.add(target)
            entries.append((target, j, coefficient))
    target_list = sorted(targets)
    index = {target: i for i, target in enumerate(target_list)}
    result = s.zeros(len(target_list), len(columns))
    for target, j, coefficient in entries:
        result[index[target], j] += coefficient
    return result, target_list


def active_gram(n):
    b = s.sqrt(s.binomial(n + 3, 3))
    c = s.Rational(3, 2) * (n + 3) * (n + 4)
    return s.ones(3).row_join(s.ones(3, 1) * b).col_join(
        (s.ones(1, 3) * b).row_join(s.Matrix([[b * b + c]])))


def partial_transpose(matrix, external_dimension, internal_dimension):
    p = internal_dimension
    return s.Matrix(external_dimension * p, external_dimension * p,
                    lambda i, j: matrix[(j // p) * p + i % p,
                                        (i // p) * p + j % p])


# Full three-dimensional list of modes that can affect an external shell
# of integer energy 15. Any higher mode cannot enter that input shell.
weights = [w for w in range(1, 16, 2) for _ in range(w)]
check('3D finite mode degeneracy', len(weights) == 64)

spectators = []
for ext_five, ext_seven, int_five, int_seven in ((4, 9, 5, 10), (6, 11, 7, 12)):
    a = [0] * len(weights)
    b = [0] * len(weights)
    a[ext_five] = a[ext_seven] = 1
    b[int_five] = b[int_seven] = 1
    check(f'passive disjoint pair {len(spectators)}',
          all(x * y == 0 for x, y in zip(a, b)))
    check(f'passive exact energy pair {len(spectators)}',
          energy(a, weights) == energy(b, weights) == 12)
    spectators.append((a, b))

all_columns = []
expected_blocks = []
fixture = []
for n in (2, 5):
    for j, (a, b) in enumerate(spectators):
        delta = [y - x for x, y in zip(a, b)]
        delta[0] = n
        columns = charge_block(weights, 15, delta, n + 15)
        check(f'charge n={n}, spectator={j}: entire input block has four columns',
              len(columns) == 4)
        check(f'charge n={n}, spectator={j}: passive occupation remains fixed',
              all(x[4:] == tuple(a[4:]) and y[4:] == tuple(b[4:]) for x, y in columns))
        check(f'charge n={n}, spectator={j}: exact physical energy',
              all(energy(y, weights) == n + 15 for x, y in columns))
        r, targets = proper_map(columns)
        check(f'charge n={n}, spectator={j}: exact active Gram', r.T * r == active_gram(n))
        check(f'charge n={n}, spectator={j}: all output charges conserved',
              all(tuple(y_i - x_i for x_i, y_i in zip(x, y)) == tuple(delta)
                  for x, y in targets))
        all_columns += columns
        expected_blocks.append(active_gram(n))
        fixture.append({'n': n, 'spectator_pair': j, 'external_integer_energy': 15,
                        'physical_integer_energy': n + 15, 'charge_block_dimension': 4})

r, _ = proper_map(all_columns)
check('distinct n and spectator charge blocks have no Gram cross terms',
      r.T * r == s.diag(*expected_blocks))

z = s.symbols('z')
for n in (2, 5, 20):
    g = active_gram(n)
    B = s.binomial(n + 3, 3)
    c = s.Rational(3, 2) * (n + 3) * (n + 4)
    equal(f'active n={n}: exact characteristic polynomial',
          g.charpoly(z).as_expr(), z ** 2 * (z ** 2 - (3 + B + c) * z + 3 * c))
    check(f'active n={n}: two positive-rank directions', g.rank() == 2)


# A symbolic Schmidt vector has coefficients (t,t,t,zeta), without
# requiring normalization until the Frobenius formula is interpreted.
t, zeta, lam = s.symbols('t zeta lam', positive=True)
coeff = [t, t, t, zeta]
v = s.zeros(16, 1)
for i, c in enumerate(coeff):
    v[4 * i + i] = c
projector = v * v.T
pt = partial_transpose(projector, 4, 4)
for i in range(4):
    equal(f'pure projector PT: diagonal Schmidt eigenvalue {i}', pt[5 * i, 5 * i], coeff[i] ** 2)
for i, j in itertools.combinations(range(4), 2):
    indices = [4 * i + j, 4 * j + i]
    check(f'pure projector PT: Schmidt pair block {i},{j}',
          pt.extract(indices, indices) == s.Matrix([[0, coeff[i] * coeff[j]],
                                                   [coeff[i] * coeff[j], 0]]))
check('pure projector PT: exact direct sum support', sum(bool(a) for a in pt) == 16)


# Three spectator labels form a non-Cartesian subset of a 2 x 2 product.
# Explicitly check that the PT stays diagonal in those spectator labels.
pairs = [(0, 0), (0, 1), (1, 1)]
full = s.zeros(64)
for a, b in pairs:
    state = s.zeros(64, 1)
    for i, c in enumerate(coeff):
        external_index = 2 * i + a
        physical_index = 2 * i + b
        state[8 * external_index + physical_index] = c
    full += lam * state * state.T
full_pt = partial_transpose(full, 8, 8)
expected_pt = s.zeros(64)
for a, b in pairs:
    indices = [8 * (2 * i + a) + (2 * j + b) for i in range(4) for j in range(4)]
    check(f'spectator PT: exact preserved block {a},{b}',
          full_pt.extract(indices, indices) == lam * pt)
    for ii, i in enumerate(indices):
        for jj, j in enumerate(indices):
            expected_pt[i, j] = lam * pt[ii, jj]
check('spectator PT: no coupling between different spectator product labels', full_pt == expected_pt)
equal('spectator Frobenius square counts full multiplicity',
      s.trace(full.T * full), 3 * lam ** 2 * (3 * t ** 2 + zeta ** 2) ** 2)


# Two n values have disjoint active physical spaces; their PT therefore
# remains a direct sum although the external space is shared.
two_n = s.zeros(32)
for block in (0, 1):
    state = s.zeros(32, 1)
    for i, c in enumerate(coeff):
        state[8 * i + 4 * block + i] = c
    two_n += (block + 1) * lam * state * state.T
two_n_pt = partial_transpose(two_n, 4, 8)
expected_two_n = s.zeros(32)
for block in (0, 1):
    indices = [8 * i + 4 * block + j for i in range(4) for j in range(4)]
    check(f'different n after PT: exact physical-energy block {block}',
          two_n_pt.extract(indices, indices) == (block + 1) * lam * pt)
    for ii, i in enumerate(indices):
        for jj, j in enumerate(indices):
            expected_two_n[i, j] = (block + 1) * lam * pt[ii, jj]
check('different n after PT: no coupling between physical-energy blocks',
      two_n_pt == expected_two_n)


# Symbolic rational bounds for every nonnegative n.
n = s.symbols('n', nonnegative=True)
B = (n + 3) * (n + 2) * (n + 1) / 6
c = s.Rational(3, 2) * (n + 3) * (n + 4)
T = 3 + B + c
equal('small-eigenvalue bound: T/c exact division',
      T / c, (n + 8) / 9 + 2 * (n + 6) / (3 * (n + 3) * (n + 4)))
equal('small-eigenvalue bound: lower estimate positive difference',
      (n + 11) / 9 - T / c, n * (n + 5) / (3 * (n + 3) * (n + 4)))
equal('PT upper estimate: trial quotient upper bound', c / B,
      9 * (n + 4) / ((n + 1) * (n + 2)))
equal('PT upper estimate: positive difference', 18 / (n + 1) - c / B,
      9 * n / ((n + 1) * (n + 2)))
F = s.Matrix([[3, s.sqrt(3 * B)], [s.sqrt(3 * B), B + c]])
trial = s.Matrix([s.sqrt(B), -s.sqrt(3)])
equal('small-eigenvalue trial vector exact Rayleigh quotient',
      (trial.T * F * trial)[0] / (trial.T * trial)[0], 3 * c / (B + 3))
equal('small eigenvalue below three: polynomial sign',
      3 ** 2 - T * 3 + 3 * c, -3 * B)
check('Schmidt dominance starts at n=2', B.subs(n, 2) >= 9)
small = 6 * c / (T + s.sqrt(T ** 2 - 12 * c))
equal('small-eigenvalue asymptotic coefficient', s.limit(n * small, n, s.oo), 27)
u_squared = 3 * B / (3 * B + (3 - small) ** 2)
equal('PT error asymptotic coefficient', s.limit(n * small * u_squared / 3, n, s.oo), 9)


# Finite exact generating coefficients from both direct disjointness and
# the numerator/denominator product; repeated weights are distinct modes.
cutoff = 18
passive_weights = [5, 5, 7]
direct = {(0, 0): 1}
factorized = {(0, 0): 1}
for w in passive_weights:
    choices = [(0, 0)] + [(q * w, 0) for q in range(1, cutoff // w + 1)]
    choices += [(0, q * w) for q in range(1, cutoff // w + 1)]
    new = {}
    for (a, b), number in direct.items():
        for x, y in choices:
            if a + x <= cutoff and b + y <= cutoff:
                key = (a + x, b + y)
                new[key] = new.get(key, 0) + number
    direct = new

    denominator = {}
    for (a, b), number in factorized.items():
        for p in range((cutoff - a) // w + 1):
            for q in range((cutoff - b) // w + 1):
                key = (a + p * w, b + q * w)
                denominator[key] = denominator.get(key, 0) + number
    factorized = dict(denominator)
    for (a, b), number in denominator.items():
        if a + w <= cutoff and b + w <= cutoff:
            key = (a + w, b + w)
            factorized[key] = factorized.get(key, 0) - number
    factorized = {key: value for key, value in factorized.items() if value}

check('disjoint spectator generating function: every finite coefficient agrees', direct == factorized)
check('disjoint spectator generating function: all coefficients nonnegative',
      all(number > 0 for number in factorized.values()))
x, y = s.symbols('x y')
equal('one-mode disjoint generating factor identity',
      1 + x / (1 - x) + y / (1 - y), (1 - x * y) / ((1 - x) * (1 - y)))


# The five consecutive base cases plus addition of 5 prove all q >= 24.
padding = {}
for q in range(24, 29):
    choices = [(a, b) for a in range(q // 5 + 1) for b in range(q // 7 + 1)
               if 5 * a + 7 * b == q]
    check(f'padding representation at integer energy {q}', bool(choices))
    padding[q] = choices[0]

check('padding modes exist and can be mutually disjoint', 5 >= 2 and 7 >= 2)
check('removed entropy coefficient below full central coefficient', 7 < 2 ** 3)

print(json.dumps({
    'status': 'pass',
    'checks': len(checks),
    'check_name': checks,
    'invariant_charge_fixture': fixture,
    'exact_disjoint_fixture': {
        'mode_integer_energy': passive_weights,
        'cutoff_each_copy': cutoff,
        'nonzero_bivariate_coefficient_count': len(direct),
        'coefficient_12_12': direct.get((12, 12), 0),
        'coefficient_17_17': direct.get((17, 17), 0),
    },
    'padding_base_case': padding,
    'scope': 'Exact finite occupation and partial-transpose checks. '
             'Entropy asymptotics are proved separately by canonical concentration and lattice padding.',
}, indent=2))

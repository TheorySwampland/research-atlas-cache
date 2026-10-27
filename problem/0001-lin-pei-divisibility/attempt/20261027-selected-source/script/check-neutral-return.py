#!/usr/bin/env python3
"""Exact neutral-return interpolation and three-current reconstruction checks.

The Virasoro checks use the actual physical lowest weight and central charge.
Affine PBW cases test current identities, not holomorphic VOA realizations.
"""

import argparse
from fractions import Fraction as F
from functools import lru_cache
import importlib.util
from math import comb
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location(
    "casimir_checker", Path(__file__).with_name("check-contact-circle-casimir.py"))
engine = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = engine
spec.loader.exec_module(engine)


def add(a, b, c=1):
    for k, v in b.items():
        a[k] = a.get(k, F(0)) + c * v
        if not a[k]:
            del a[k]
    return a


def tau(n):
    return {("tau", n): F(1)} if n > 0 else {}


def pair(n, k):
    if n < 0:
        return {}
    if not k:
        return add({}, tau(n), 2)
    a = abs(k)
    start = 0 if k > 0 else 1
    return {("d", n - r * a): F(a)
            for r in range(start, n // a + 1)}


def sign(labels):
    return (-1) ** sum(labels[i] > labels[j]
                       for i in range(3) for j in range(i + 1, 3))


def ff(n, a, b):
    out = {}
    for r in range(1, n // a + 1):
        add(out, pair(n - r * a, -b))
        add(out, pair(n - r * a, -a - b), -1)
    return out


@lru_cache(None)
def triple(n, labels, modes):
    if n < 0:
        return {}
    assert sum(modes) == 0
    order = lambda k: (k > 0) - (k < 0)
    for i in (0, 1):
        if order(modes[i]) > order(modes[i + 1]):
            ll, mm = list(labels), list(modes)
            ll[i], ll[i + 1] = ll[i + 1], ll[i]
            mm[i], mm[i + 1] = mm[i + 1], mm[i]
            out = dict(triple(n, tuple(ll), tuple(mm)))
            first_mode = modes[0] + modes[1] if i == 0 else modes[0]
            return add(out, pair(n, first_mode), sign(labels))
    if modes == (0, 0, 0):
        out = tau(n)
    elif modes[1] == 0:
        a = -modes[0]
        out = {}
        for r in range(1, n // a + 1):
            add(out, tau(n - r * a), 2)
            add(out, {("d", n - r * a): F(-a * (r - 1))})
    elif modes[1] < 0:
        out = ff(n, -modes[0], -modes[1])
    else:
        out = ff(n, modes[2], modes[1])
    return {k: sign(labels) * v for k, v in out.items()}


D = {(2, 1): 1, (2, 0): -1, (1, 2): -1,
     (0, 2): 1, (1, 0): 1, (0, 1): -1}


def pcoeff(n, i, j):
    out = {}
    for (a, b), c in D.items():
        k, ell = n + a - i, n + b - j
        add(out, triple(n, (0, 1, 2), (k, ell, -k - ell)), c)
    return out


def check_triple_kernel():
    cyclic = transposed = outer = 0
    for n in range(5):
        for k in range(-4, 5):
            for ell in range(-4, 5):
                modes = (k, ell, -k - ell)
                got = triple(n, (0, 1, 2), modes)
                moved = triple(n + k, (1, 2, 0), (ell, -k - ell, k))
                assert got == moved, ("cyclic", n, modes, got, moved)
                cyclic += 1
                reverse = triple(n, (2, 1, 0), tuple(-x for x in modes[::-1]))
                assert got == {key: -value for key, value in reverse.items()}
                transposed += 1
        for i in range(-3, 2 * n + 6):
            for j in range(-3, 2 * n + 6):
                if i < 0 or j < 0 or i > 2 * n + 2 or j > 2 * n + 2:
                    assert not pcoeff(n, i, j), ("outer", n, i, j, pcoeff(n, i, j))
                    outer += 1
    vacuum = {(i, j): pcoeff(0, i, j) for i in range(3) for j in range(3)}
    assert {key: value for key, value in vacuum.items() if value} == {(1, 1): {("d", 0): F(1)}}
    return {"rectangular_cyclicity": cyclic, "invariant_transpose": transposed,
            "polynomial_support": outer, "vacuum_three_current_kernel": "passed"}


def choose(n, k):
    if k < 0:
        return 0
    if n >= 0:
        return comb(n, k) if k <= n else 0
    return (-1) ** k * comb(k - n - 1, k)


def check_interpolation():
    self_cases = mixed_cases = finite_prefixes = 0
    for n in (1, 2):
        for m in (5, 7):
            h, beta = n * m, F(n, m)
            for scale in (F(1), F(1, 2), F(1, 3)):
                def returned(r, s, ell):
                    # Hasse derivatives of the actual stress field.
                    return ((-1) ** (r + s) * scale ** 2 *
                            choose(r + 1 + ell, r) * choose(s + 1 - ell, s) *
                            (2 * h * ell ** 3 - 2 * beta * ell))
                for r in range(8):
                    weight = r + 2
                    moments = []
                    for k in range(weight):
                        value = returned(r, r, k + 1)
                        value -= sum(choose(k + 1 + j, 2 * j + 1) * moments[j]
                                     for j in range(k))
                        moments.append(value)
                    for ell in range(1, 2 * weight + 4):
                        assert returned(r, r, ell) == sum(
                            choose(ell + j, 2 * j + 1) * moments[j]
                            for j in range(weight))
                    for cutoff in (2, 5):
                        for ell in range(1, cutoff + 1):
                            assert returned(r, r, ell) == sum(
                                choose(ell + j, 2 * j + 1) * moments[j]
                                for j in range(min(weight, cutoff)))
                        finite_prefixes += 1
                    for p in (2, 3):
                        for bound in (-2, 0, 2):
                            sample_ok = all(engine.valuation(returned(r, r, ell), p) >= bound
                                            for ell in range(1, weight + 1))
                            expanded_ok = all(engine.valuation(returned(r, r, ell), p) >= bound
                                              for ell in range(1, 2 * weight + 4))
                            assert sample_ok == expanded_ok
                    self_cases += 1
                for r in range(5):
                    for s in range(5):
                        degree = r + s + 3
                        differences = [
                            sum((-1) ** (k - j) * choose(k, j) * returned(r, s, j)
                                for j in range(1, k + 1))
                            for k in range(1, degree + 1)]
                        for ell in range(1, 2 * degree + 3):
                            assert returned(r, s, ell) == sum(
                                choose(ell, k) * differences[k - 1]
                                for k in range(1, degree + 1))
                            assert returned(s, r, ell) == -sum(
                                choose(-ell, k) * differences[k - 1]
                                for k in range(1, degree + 1))
                        mixed_cases += 1
    return {"actual_Virasoro_derivative_self_families": self_cases,
            "actual_Virasoro_derivative_mixed_families": mixed_cases,
            "self_fixed_window_prefixes": finite_prefixes,
            "fractional_ideal_comparisons": "passed",
            "zero_height_path_retained_separately": True}


@lru_cache(None)
def affine_basis(weight):
    generators = [(0, degree, label)
                  for degree in range(1, weight + 1) for label in range(3)]
    result = []
    def visit(word, start, remaining):
        if not remaining:
            result.append(tuple(word))
            return
        for i in range(start, len(generators)):
            generator = generators[i]
            if generator[1] <= remaining:
                visit(word + [generator], i, remaining - generator[1])
    visit([], 0, weight)
    return tuple(result)


def check_affine_traces():
    cases, comparisons = [], 0
    for level, max_weight in ((2, 2), (3, 2), (4, 3)):
        metric = {(0, 2): F(level), (2, 0): F(level), (1, 1): F(2 * level)}
        bracket = engine.old.BRACKET

        @lru_cache(None)
        def action(label, mode, word):
            if mode < 0:
                return engine.current_normal(((0, -mode, label),) + word)
            if not word:
                return {}
            head, tail = word[0], word[1:]
            _, degree, other = head
            out = {}
            for rest, coefficient in action(label, mode, tail).items():
                add(out, engine.current_normal((head,) + rest), coefficient)
            for fused, coefficient in bracket.get((label, other), {}).items():
                add(out, action(fused, mode - degree, tail), coefficient)
            if mode == degree:
                add(out, {tail: mode * metric.get((label, other), F(0))})
            return out

        @lru_cache(None)
        def actual_trace(weight, modes, labels=(0, 1, 2)):
            total = F(0)
            for word in affine_basis(weight):
                state = {word: F(1)}
                for label, mode in reversed(list(zip(labels, modes))):
                    output = {}
                    for original, coefficient in state.items():
                        add(output, action(label, mode, original), coefficient)
                    state = output
                total += state.get(word, F(0))
            return total

        tau_values = {s: actual_trace(s, (0, 0, 0)) for s in range(max_weight + 1)}
        tensor = sum(value * metric.get((label, 2), F(0))
                     for label, value in bracket.get((0, 1), {}).items())
        inverse = {(0, 2): F(1, level), (2, 0): F(1, level), (1, 1): F(1, 2 * level)}
        matrix = [[inverse.get((a, b), F(0)) for b in range(3)] for a in range(3)]
        killing = {(a, b): actual_trace(1, (0, 0), (a, b))
                   for a in range(3) for b in range(3)}
        theta_values = []
        for weight in range(max_weight + 1):
            form = {(a, b): actual_trace(weight, (0, 0), (a, b))
                    for a in range(3) for b in range(3)}
            matrix_theta = sum(
                inverse.get((a, b), F(0)) * form[b, c] *
                inverse.get((c, d), F(0)) * killing[d, a] / 2
                for a in range(3) for b in range(3)
                for c in range(3) for d in range(3))
            direct_theta = -6 * tau_values[weight] * tensor * engine.old.determinant(matrix)
            assert direct_theta == matrix_theta
            for p in (2, 3):
                delta = max(0, max(-engine.valuation(value, p) for value in inverse.values()))
                assert engine.valuation(p ** (2 * delta) * matrix_theta, p) >= 0
                assert engine.valuation(p ** (3 * delta) * matrix_theta, p) >= engine.valuation(6, p)
            theta_values.append(str(matrix_theta))
        count = 0
        for weight in range(max_weight + 1):
            for k in range(-2, 3):
                for ell in range(-2, 3):
                    modes = (k, ell, -k - ell)
                    coefficients = triple(weight, (0, 1, 2), modes)
                    predicted = sum(
                        coefficient * (tensor * len(affine_basis(s)) if kind == "d" else tau_values[s])
                        for (kind, s), coefficient in coefficients.items())
                    assert predicted == actual_trace(weight, modes), (level, weight, modes)
                    count += 1
        comparisons += count
        cases.append({"affine_sl2_level": level, "maximum_seed_weight": max_weight,
                      "exact_mode_trace_comparisons": count,
                      "dimensions": [len(affine_basis(s)) for s in range(max_weight + 1)],
                      "zero_mode_cubic_traces": [str(tau_values[s]) for s in range(max_weight + 1)],
                      "Theta_original_dual_and_matrix_contractions": theta_values,
                      "Theta_original_metric_bounds": "passed"})
    return {"comparisons": comparisons, "cases": cases}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = {"status": "passed", "scope": "exact source algebra, not a VOA-family divisibility scan",
              "interpolation": check_interpolation(),
              "three_current_kernel": check_triple_kernel(),
              "actual_affine_mode_traces": check_affine_traces()}
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))

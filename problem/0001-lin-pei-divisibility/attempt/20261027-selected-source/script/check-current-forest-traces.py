#!/usr/bin/env python3
"""Universal finite AS/IHX certificates for the original 4--6-current source.

No Lie example is used to derive a graph coefficient.  A single previously
used level-six fixture checks signs against the original tensor evaluator.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import importlib.util
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def parity(values):
    return (-1) ** sum(values[i] > values[j]
                       for i in range(len(values)) for j in range(i + 1, len(values)))


def attached_graph(edges, r, s):
    """Literal source contractions followed by the original Ward brackets."""
    vertices, current, parent = [], {}, []

    def wire():
        value = len(parent)
        parent.append(value)
        return value

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a

    for start, size in ((0, r), (r, s)):
        if size == 2:
            edge = wire()
            current[start] = current[start + 1] = edge
        else:
            ports = tuple(wire() for _ in range(3))
            vertices.append(ports)
            current.update({start + i: edge for i, edge in enumerate(ports)})
    for i, j, degree in edges:
        a, b = current[i], current[j]
        if degree == 1:
            edge = wire()
            vertices.append((a, b, edge))
            current[j] = edge
            del current[i]
        else:
            assert degree == 2
            parent[find(a)] = find(b)
            del current[i], current[j]
    assert not current
    result = tuple(tuple(find(edge) for edge in ports) for ports in vertices)
    count = Counter(edge for vertex in result for edge in vertex)
    assert all(multiplicity == 2 for multiplicity in count.values())
    circles = len(set(map(find, range(len(parent)))) - set(count))
    return result, circles


def incidences(vertices):
    where = defaultdict(list)
    for i, ports in enumerate(vertices):
        for edge in ports:
            where[edge].append(i)
    assert all(len(ends) == 2 for ends in where.values())
    return where


def connected(vertices, circles):
    if not vertices:
        return circles == 1
    if circles:
        return False
    where = incidences(vertices)
    adjacency = [set() for _ in vertices]
    for a, b in where.values():
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen, todo = {0}, [0]
    while todo:
        for neighbor in adjacency[todo.pop()] - seen:
            seen.add(neighbor)
            todo.append(neighbor)
    return len(seen) == len(vertices)


def mapped_code_sign(vertices, order):
    where = incidences(vertices)
    mapped = {old: new for new, old in enumerate(order)}
    matrix = Counter(tuple(sorted((mapped[a], mapped[b]))) for a, b in where.values())
    code = tuple(matrix[pair] for pair in combinations(range(len(vertices)), 2))
    sign = 1
    for vertex, ports in enumerate(vertices):
        ordered = []
        for edge in ports:
            a, b = where[edge]
            neighbor = b if a == vertex else a
            ordered.append((mapped[neighbor], edge))
        sign *= parity(ordered)
    return code, sign


@lru_cache(None)
def canonical(vertices):
    """Adjacency normal form with exact antisymmetry sign, or a zero diagram.

    Parallel edge order is simultaneous at its two endpoints, so changing it
    changes two port parities and has no effect on the total sign.
    """
    where = incidences(vertices)
    if any(a == b for a, b in where.values()):
        return None, 0
    best, signs = None, set()
    for order in permutations(range(len(vertices))):
        code, sign = mapped_code_sign(vertices, order)
        if best is None or code < best:
            best, signs = code, {sign}
        elif code == best:
            signs.add(sign)
    key = len(vertices), best
    return key, signs.pop() if len(signs) == 1 else 0


def odd_automorphism(vertices):
    original, original_sign = mapped_code_sign(vertices, tuple(range(len(vertices))))
    for order in permutations(range(len(vertices))):
        code, sign = mapped_code_sign(vertices, order)
        if code == original and sign == -original_sign:
            return order
    return None


def bubble(vertices):
    """One exact double-edge contraction, inserting one J with its sign."""
    for i, j in combinations(range(len(vertices)), 2):
        common = sorted(set(vertices[i]) & set(vertices[j]))
        if len(common) < 2:
            continue
        p, q = common[:2]
        x = next(edge for edge in vertices[i] if edge not in (p, q))
        y = next(edge for edge in vertices[j] if edge not in (p, q))
        coefficient = -parity([vertices[i].index(edge) for edge in (p, q, x)])
        coefficient *= parity([vertices[j].index(edge) for edge in (p, q, y)])
        reduced = tuple(tuple(x if edge == y else edge for edge in ports)
                        for k, ports in enumerate(vertices) if k not in (i, j))
        return reduced, coefficient, (i, j, p, q, x, y)
    return None


def jacobi_triple(vertices, edge):
    ends = [i for i, ports in enumerate(vertices) if edge in ports]
    assert len(ends) == 2
    u, v = ends
    left, right = list(vertices[u]), list(vertices[v])
    while left[-1] != edge:
        left = left[1:] + left[:1]
    while right[0] != edge:
        right = right[1:] + right[:1]
    a, b, _ = left
    _, c, d = right
    terms = []
    for U, V in (((a, b, edge), (edge, c, d)),
                 ((b, c, edge), (edge, a, d)),
                 ((c, a, edge), (edge, b, d))):
        copy = list(vertices)
        copy[u], copy[v] = U, V
        terms.append(tuple(copy))
    return terms


TABLE = {
    'Theta': ((0, 1, 2), (0, 1, 2)),
    'B4': ((0, 1, 2), (3, 4, 5), (0, 3, 4), (1, 2, 5)),
    'T4': ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)),
    'B6': ((0, 1, 2), (3, 4, 5), (6, 7, 8), (3, 6, 7), (0, 4, 8), (1, 2, 5)),
    'A6': ((0, 1, 2), (3, 4, 5), (6, 7, 8), (3, 6, 7), (0, 4, 5), (1, 2, 8)),
    'T6': ((0, 1, 2), (3, 4, 5), (3, 6, 7), (4, 6, 8), (0, 7, 8), (1, 2, 5)),
    'P6': ((0, 1, 2), (3, 4, 5), (3, 6, 7), (0, 6, 8), (1, 4, 8), (2, 5, 7)),
    'Z6': ((0, 1, 2), (3, 4, 5), (3, 6, 7), (4, 6, 7), (0, 5, 8), (1, 2, 8)),
    'K33': ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)),
}


def prove_table():
    """Derive every coefficient from symbolic bubbles and two Jacobi rows."""
    key_to_name, records = {}, []
    coefficients = {'circle': F(1)}
    for name, vertices in TABLE.items():
        key, sign = canonical(vertices)
        assert key not in key_to_name
        key_to_name[key] = name
        assert sign == (0 if name in ('Z6', 'K33') else 1)
    key_to_name[(0, ())] = 'circle'
    for name in ('Z6', 'K33'):
        permutation = odd_automorphism(TABLE[name])
        assert permutation is not None
        coefficients[name] = F(0)
        records.append({'graph': name, 'proof': 'orientation reversing automorphism',
                        'vertex_permutation': permutation, 'coefficient': '0'})

    def prove_bubble(name):
        reduced, sign, witness = bubble(TABLE[name])
        key, canonical_sign = canonical(reduced)
        smaller = key_to_name[key]
        assert smaller in coefficients
        coefficients[name] = sign * canonical_sign * coefficients[smaller]
        records.append({'graph': name, 'proof': 'one original Killing bubble',
                        'bubble_ports': witness, 'bubble_sign': sign,
                        'reduced_graph': smaller, 'reduced_graph_sign': canonical_sign,
                        'added_J_power': 1, 'coefficient': str(coefficients[name])})

    def prove_jacobi(name, input_graph, target_coefficient):
        raw = jacobi_triple(TABLE[input_graph], 0)
        relation = Counter()
        terms = []
        for term in raw:
            key, sign = canonical(term)
            target = key_to_name.get(key, 'self_edge_zero')
            terms.append({'graph': target, 'sign': sign, 'vertices': term})
            if sign:
                relation[target] += sign
        relation = {key: value for key, value in relation.items() if value}
        assert relation[name] == target_coefficient
        known = sum(value * coefficients[key] for key, value in relation.items() if key != name)
        coefficients[name] = -known / relation[name]
        assert sum(value * coefficients[key] for key, value in relation.items()) == 0
        records.append({'graph': name, 'proof': 'literal Jacobi triple at edge 0',
                        'input_graph': input_graph, 'terms': terms, 'relation': relation,
                        'coefficient': str(coefficients[name])})

    prove_bubble('Theta')
    prove_bubble('B4')
    prove_jacobi('T4', 'B4', -2)
    prove_bubble('B6')
    prove_bubble('A6')
    prove_bubble('T6')
    prove_jacobi('P6', 'T6', 2)
    assert coefficients == {'circle': F(1), 'Theta': F(-1), 'B4': F(1),
                            'T4': F(1, 2), 'B6': F(1), 'A6': F(-1),
                            'T6': F(-1, 2), 'P6': F(1, 4), 'Z6': F(0), 'K33': F(0)}
    # All additional Jacobi rows in this finite closure must also hold.
    extra = 0
    for name, vertices in TABLE.items():
        for edge in sorted(set(edge for ports in vertices for edge in ports)):
            relation = F(0)
            for term in jacobi_triple(vertices, edge):
                key, sign = canonical(term)
                if sign:
                    assert key in key_to_name, (name, edge, key)
                    relation += sign * coefficients[key_to_name[key]]
            assert relation == 0, (name, edge, relation)
            extra += 1
    return key_to_name, coefficients, {'symbolic_universal_proof': records,
                                      'additional_Jacobi_rows': extra}


def forest_reduction(edges, r, s, key_to_name, coefficients):
    vertices, circles = attached_graph(edges, r, s)
    assert connected(vertices, circles)
    components = sum(degree == 2 for _, _, degree in edges)
    k = r + s - components - 2
    assert len(vertices) == 2 * k
    key, sign = canonical(vertices)
    name = key_to_name.get(key, 'self_edge_zero')
    bare = sign * coefficients[name] if sign else F(0)
    complete = 2 ** (r + s - 4) * bare
    assert complete.denominator == 1
    gamma = complete.numerator
    if k:
        assert gamma % (2 ** (components - 1)) == 0
    return {'graph': name, 'canonical_sign': sign, 'components': components,
            'J_power': k, 'original_source_integer_coefficient': gamma,
            'bare_coefficient': bare}


def check_all_forests(first, low, key_to_name, coefficients):
    # Reuse the preceding normalization fixture; it is not a source of coefficients.
    algebra = low.Algebra((F(6),))
    H, T = first.source_tensors(algebra)
    tensors = {2: H, 3: T}
    retained, summaries, tensor_checks = [], [], 0
    omitted_forests = omitted_decorations = 0
    total_forests = 0
    for r, s in ((2, 2), (2, 3), (3, 2), (3, 3)):
        counts, class_counts = Counter(), Counter()
        cross_count = omitted = 0
        for forest in first.forests(r + s):
            total_forests += 1
            if not any(i < r <= j for i, j, degree in forest):
                omitted += 1
                omitted_forests += 1
                for edges, numerator, coefficient in first.decorated(forest, r + s, r, s):
                    assert not any(i < r <= j for i, j, degree in edges)
                    inner_degree = sum(numerator[r:]) - sum(degree for i, j, degree in edges if i >= r)
                    assert inner_degree == 0
                    omitted_decorations += 1
                continue
            reduced = forest_reduction(forest, r, s, key_to_name, coefficients)
            bare = reduced.pop('bare_coefficient')
            k, gamma = reduced['J_power'], reduced['original_source_integer_coefficient']
            counts[k, gamma] += 1
            class_counts[reduced['graph']] += 1
            retained.append({'source_type': [r, s], 'forest': forest, **reduced})
            actual = first.invariant(algebra, forest, tensors[r], tensors[s])
            expected = bare * 3 * F(4, 6) ** k
            assert actual == expected, (r, s, forest, actual, expected)
            assert 2 ** (r + s - 4) * actual == gamma * 3 * F(4, 6) ** k
            tensor_checks += 1
            cross_count += 1
        summaries.append({'source_type': [r, s], 'crossing_forests': cross_count,
                          'constant_kernel_forests': omitted,
                          'closed_graph_classes': dict(sorted(class_counts.items())),
                          'integer_conversion_distribution': [
                              {'J_power': k, 'coefficient': gamma, 'forests': number}
                              for (k, gamma), number in sorted(counts.items())]})
    assert total_forests == 362 and len(retained) == 353 and omitted_forests == 9
    digest = hashlib.sha256(json.dumps(retained, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    return {'total_original_forests': total_forests, 'crossing_forests': len(retained),
            'constant_shell_kernel_forests': omitted_forests,
            'constant_shell_decorations_checked': omitted_decorations,
            'full_integer_conversion_sha256': digest,
            'source_channels': summaries,
            'independent_original_tensor_checks': tensor_checks,
            'fixture_scope': 'one reused affine sl2 level-six normalization; no VOA-family scan or holomorphic realization'}, retained


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--support-dir', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    first = module('original_first_return_reference', args.support_dir / 'check-complete-first-return.py')
    low = module('original_current_reference', args.support_dir / 'check-current-low-returns.py')
    names, coefficients, proof = prove_table()
    finite, retained = check_all_forests(first, low, names, coefficients)
    result = {'status': 'passed', 'arithmetic': 'exact integer and rational',
              'source_sha': 'adaae4f7dae63e75d0921576afbdae399a83a47b',
              'scope': 'universal finite AS/IHX and Killing-bubble proof for the whole original current forest list',
              'graph_table': [{'name': name, 'vertices': vertices,
                               'trace_coefficient': str(coefficients[name])}
                              for name, vertices in TABLE.items()],
              'universal_graph_certificate': proof,
              'complete_original_forest_reduction': finite,
              'original_source_policy': 'one original c per source; two original factors 2 absorb tetrahedron/prism denominators; no new inverse Gram or coevaluation',
              'new_cost_bound': 'S belongs to c^2 (R + 2 pi^(-delta_cur) R + 6 pi^(-delta_wedge3-2delta_cur) R)',
              'positive_height_scope': 'same graph and integer-kernel proof for every ell >= 1, replacing coefficient height m by m*ell; zero height excluded',
              'limits': 'no identification with the magnetic conductor; U still requires S-A-8P in 4R; no universal divisibility claim'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': 'passed', 'original_forests': 362, 'crossing_forests': 353,
                      'constant_kernel_forests': 9, 'universal_graph_steps': len(proof['symbolic_universal_proof']),
                      'additional_Jacobi_rows': proof['additional_Jacobi_rows'],
                      'original_tensor_normalization_checks': finite['independent_original_tensor_checks']}, indent=2))


if __name__ == '__main__':
    main()

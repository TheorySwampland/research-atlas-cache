#!/usr/bin/env python3
"""Exact ordinary reflected current traces and integral permutation congruences.

Affine PBW and matrix fixtures check normalizations and arithmetic identities;
they are not asserted to be strongly rational holomorphic VOA realizations.
"""

import argparse
import json
from math import comb
from random import Random
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import importlib.util
import sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('support',ROOT/'check-neutral-return.py')
support=importlib.util.module_from_spec(spec);sys.modules[spec.name]=support;spec.loader.exec_module(support)
engine=support.engine

def multiply(a,b,N):
    out=[F(0)]*(N+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:N+1-i]):out[i+j]+=x*y
    return out

def power(a,k,N):
    result=[F(1)]+[F(0)]*N
    for _ in range(k):result=multiply(result,a,N)
    return result

def predicted(m,dim,Lambda,N):
    d=list(map(F,dim))+[F(0)]*(N+1-len(dim))
    d2=[d[i//2] if i%2==0 else F(0) for i in range(N+1)]
    l2=[Lambda[i//2] if i%2==0 and i//2<len(Lambda) else F(0) for i in range(N+1)]
    odd=[F(0)]*(N+1)
    for a in range(1,N+1):
        for j in range(a,N+1,2*a):odd[j]+=a
    alpha=multiply(d,power(d2,(m-1)//2,N),N)
    q=multiply(d2,odd,N)
    z=[l2[i]+2*dim[1]*q[i] for i in range(N+1)]
    z=multiply(multiply(d,power(d2,(m-3)//2,N),N),z,N)
    return alpha,z

def exact_case(m,level,N):
    metric={(0,2):F(level),(2,0):F(level),(1,1):F(2*level)}
    inverse={(0,2):F(1,level),(2,0):F(1,level),(1,1):F(1,2*level)}
    @lru_cache(None)
    def action(label,mode,word):
        if mode<0:return engine.current_normal(((0,-mode,label),)+word)
        if not word:return {}
        head,tail=word[0],word[1:]
        _,degree,other=head;out={}
        for rest,coefficient in action(label,mode,tail).items():support.add(out,engine.current_normal((head,)+rest),coefficient)
        for fused,coefficient in engine.old.BRACKET.get((label,other),{}).items():support.add(out,action(fused,mode-degree,tail),coefficient)
        if mode==degree:support.add(out,{tail:mode*metric.get((label,other),F(0))})
        return out
    @lru_cache(None)
    def basis(slots,weight):
        if not slots:return ((),) if not weight else ()
        return tuple((w,)+tail for s in range(weight+1) for w in support.affine_basis(s) for tail in basis(slots-1,weight-s))
    dims=[len(support.affine_basis(j)) for j in range(N+1)]
    Lambda=[]
    for weight in range(N//2+1):
        total=F(0)
        for word in support.affine_basis(weight):
            for (a,b),iv in inverse.items():
                for v,coef in action(b,0,word).items():total+=iv*coef*action(a,0,v).get(word,F(0))
        Lambda.append(total)
    alpha,z=predicted(m,dims,Lambda,N)
    counts=[]
    for weight in range(N+1):
        original=basis(m,weight)
        reflection=lambda state:tuple(state[(-i)%m] for i in range(m))
        actual_alpha=sum(reflection(state)==state for state in original)
        assert actual_alpha==alpha[weight]
        for r in range(1,(m+1)//2):
            value=F(0)
            for state in original:
                target=reflection(state)
                for i in range(m):
                    j=(i+r)%m
                    if any(state[t]!=target[t] for t in range(m) if t not in (i,j)):continue
                    for (a,b),iv in inverse.items():
                        for k in range(-weight,weight+1):
                            ai=action(a,k,state[i]).get(target[i],F(0))
                            if ai:value-=iv*ai*action(b,-k,state[j]).get(target[j],F(0))
            assert value==-z[weight],(m,level,weight,r,value,-z[weight])
            counts.append((weight,r,str(value)))
    return {'m':m,'level':level,'max_grade':N,'dimensions':dims,'Lambda':[str(x) for x in Lambda],'alpha':[str(x) for x in alpha],'z':[str(x) for x in z],'edge_checks':len(counts),'edge_trace_values':[{'grade':w,'distance':r,'value':v} for w,r,v in counts]}


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / filename)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def root_weighted_checks(cases):
    top = module('reflected_top_support', 'check-odd-primary-top.py')
    records = []
    for case in cases:
        m, N = case['m'], case['max_grade']
        n = min(2, (m - 1) // 2)
        dims = case['dimensions'][:n + 1]
        ring, b, _, psi, _ = top.root_vectors(engine, m, dims)
        total = ring.zero
        for r in range(1, (m + 1) // 2):
            total = ring.add(total, psi[r])
        sigma = F(dims[-1] * (m - 1), 24) + sum(b.values())
        assert ring.rational(total) == -m * sigma
        values = []
        direct = {(x['grade'], x['distance']): F(x['value'])
                  for x in case['edge_trace_values']}
        for grade in range(N + 1):
            alpha, z = F(case['alpha'][grade]), F(case['z'][grade])
            current = ring.zero
            for r in range(1, (m + 1) // 2):
                current = ring.add(current, ring.scale(psi[r], -direct[grade, r] / m**2))
            stress = F(dims[-1] * grade, 12) * alpha
            actual = stress + ring.rational(current)
            expected = stress - sigma * z / m
            assert actual == expected
            values.append(str(actual))
        records.append({'m': m, 'level': case['level'], 'critical_grade': n,
                        'sigma': str(sigma), 'full_trace_divided_by_epsilon_c': values,
                        'scope': 'actual edge action with formal critical dimension input'})
    return records


def permutation_checks():
    native = module('reflected_native_support', 'check-native-low-casimir.py')
    rng = Random(20261028)
    permutations = ((0,), (1, 0), (0, 2, 1), (0, 1, 3, 2, 5, 4),
                    (1, 0, 3, 2, 5, 4, 7, 6))
    integral_checks = fractional_checks = nonintegral_cases = 0
    for perm in permutations:
        for _ in range(8):
            # One free integer per simultaneous reflection orbit: unlike
            # M=B+rBr, this covers odd entries on fixed matrix positions.
            M = native.parity_matrix(perm, 1, rng)
            tr = native.rtrace(M, perm)
            tr2 = native.rtrace(native.mmul(M, M), perm)
            assert (tr2 - tr * tr) % 2 == 0
            integral_checks += 1
            for h in (5, 6, 7, 9, 10, 13, 14):
                kappa = F(2 * (h-2) * (h-1) * (2*h-1) * (4*h-1)
                          * (4*h-3) * (4*h-15), 45)
                w = engine.valuation(kappa, 2)
                for a in range(1, (w - 1) // 2 + 1):
                    if tr % 2**a:
                        continue
                    A = native.mscale(M, F(1, 2**a))
                    f = native.rtrace(A, perm)
                    square = native.rtrace(native.mmul(A, A), perm)
                    remainder = (square - f*f) * 2**(2*a)
                    assert remainder.denominator == 1 and remainder.numerator % 2 == 0
                    assert engine.valuation(kappa * square, 2) >= 2
                    fractional_checks += 1
                    nonintegral_cases += any(x.denominator > 1 for row in A for x in row)
    # The trace is integral although the operator needs one factor two.
    perm = (0, 1)
    A = [[F(1, 2), F(0)], [F(0), F(-1, 2)]]
    assert native.rtrace(A, perm) == 0
    square = native.rtrace(native.mmul(A, A), perm)
    assert square == F(1, 2)
    kappa5 = F(2 * 3 * 4 * 9 * 19 * 17 * 5, 45)
    assert engine.valuation(kappa5 * square, 2) == 2
    # The commuting premise is material, not inferred from a trace alone.
    swap = (1, 0)
    bad = [[0, 1], [0, 0]]
    assert (native.rtrace(native.mmul(bad, bad), swap)
            - native.rtrace(bad, swap)**2) % 2 == 1
    return {'integral_commuting_matrices': integral_checks,
            'fractionally_cleared_quadratic_conditions': fractional_checks,
            'conditions_passed_with_nonintegral_operator': nonintegral_cases,
            'half_integral_operator_example': {'reflection': 'identity',
                'diagonal': ['1/2', '-1/2'], 'trace': '0', 'trace_square': '1/2',
                'h': 5, 'v2_kappa_times_square': 2},
            'noncommuting_counterexample_rejects_unconditional_extension': True,
            'ramified_scope': 'integral orbit proof works over R/2R; not a finite-field assumption'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=ROOT.parent / 'output/reflected-current-trace-check.json')
    args = parser.parse_args()
    cases = [exact_case(m, k, N) for m, k, N in
             ((5, 1, 3), (5, 3, 3), (7, 2, 3), (5, 9, 4))]
    record = {'status': 'passed', 'arithmetic': 'exact integers and rational numbers',
              'original_source_sha': 'adaae4f7dae63e75d0921576afbdae399a83a47b',
              'ordinary_space': 'U_N cyclic invariant physical grade; not twisted seed vacuum',
              'edge_pbw_cases': cases, 'full_root_weighted_trace': root_weighted_checks(cases),
              'permutation_congruence': permutation_checks(),
              'global_target_status': 'open; no universal clearing bound or VOA counterexample'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': record['status'], 'output': str(args.output),
                      'direct_edge_trace_checks': sum(x['edge_checks'] for x in cases),
                      'root_weighted_cases': len(record['full_root_weighted_trace']),
                      'permutation_congruence': record['permutation_congruence']}, indent=2))


if __name__ == '__main__':
    main()


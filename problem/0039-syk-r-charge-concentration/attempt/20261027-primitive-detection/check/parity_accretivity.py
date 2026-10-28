"""Symbolic checks for the parity-sensitive Fock estimate.

Checks scalar identities only, not the Hilbert-space proof or RC.
No finite exterior-algebra instance or numerical rank computation is used.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s

n, d, t, r, u = s.symbols('n d t r u')
M, D = s.symbols('M D')
b = ((1-t)**-2-(1+t)**2)/2
check = {}
check['negative_loss_generating_derivative'] = s.factor(t*t*s.diff(b,t,2)-t*t*(3/(1-t)**4-1)) == 0
# Ratio of the extracted-mode norm estimate to the previous estimate.
ratio = s.cancel(d*s.factorial(d-2)/s.factorial(r-2)/s.factorial(d-r)/2 / (s.factorial(d)/s.factorial(r)/s.factorial(d-r)))
check['binomial_loss_ratio'] = s.simplify(ratio-r*(r-1)/(2*(d-1))) == 0
A = s.prod(2*n-d+j for j in range(1,5))
uncollapsed = d/(4*(2*n)*(2*n-1))*(6*s.prod(2*n-1+j for j in range(4))/A-2)
R = 3*d*(2*n+1)*(2*n+2)/(2*A)-d/(4*n*(2*n-1))
check['rational_majorant'] = s.factor(uncollapsed-R)==0
margin = s.Rational(3,4)*(2*t**3+1)**4 - 3*t**4*(2*t**4+1)*(2*t**4+2)
positive = 18*t**8*(t-1)+6*t**4*(t**5-1)+18*t**6+6*t**3+s.Rational(3,4)
check['gap_positive_certificate'] = s.expand(margin-positive)==0
coeff=s.Poly(s.expand(margin.subs(t,u+1)),u)
check['gap_shift_coefficients_positive'] = all(c>0 for c in coeff.all_coeffs())
result={'scope':'Exact scalar identities in independent symbols; no rank or proof certificate.',
        'check':check,'all_passed':all(check.values())}
print(json.dumps(result,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
assert result['all_passed']

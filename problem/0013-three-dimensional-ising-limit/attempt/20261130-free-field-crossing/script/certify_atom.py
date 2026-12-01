"""Verify the saved degree-eight free-scalar atom witness using exact arithmetic.

Usage: uv run --no-project python script/certify_atom.py [path/to/atom-certificate.json]
No floating-point or external packages are used by this verifier.
"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1] / 'output' / 'atom-certificate.json'
data=json.loads(path.read_text())
coeff=[F(c) for c in data['coefficients_ascending']]
N=len(coeff)-1
M=int(data['cutoff_k'])
assert data['q']=='1/4' and data['target_k']=='1/4'
assert data['target_energy']=='7/2'
assert N==8 and M>=1

def p(x):
    return sum(c*x**i for i,c in enumerate(coeff))

assert p(F(1,4))==1
finite=F(0)
normalization_lower=F(0)
for k in range(M):
    E=3+2*k
    weight=F(40*(E*E-1),E*(E*E-4)*4**E)
    finite+=weight*p(k)**2
    normalization_lower+=weight
C=sum(abs(c) for c in coeff)
ratio=F(M+1,M)**(2*N)/16
assert ratio<1
upper_tail=F(1,3)*C*C*M**(2*N)*F(1,16**M)/(1-ratio)
upper=(finite+upper_tail)/normalization_lower
assert upper<F(817538,10**13)
print('PASS: normalized free scalar spin-2 energy mass at E=7/2 < 8.17538e-8')
print('Witness calibration and infinite-tail bound checked with exact rational arithmetic.')

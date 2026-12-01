"""Exact direct-radial-tail and unequal-pair Ward checks.

Run: uv run --no-project python script/verify_radial_tail.py
Requires SymPy and the standard library; no numerical fit or sampling.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
import json
from math import comb, factorial
from pathlib import Path

import sympy as sp


def zero(expr):
    assert sp.factor(expr) == 0, sp.factor(expr)


def scalar_kernel_check():
    q = sp.symbols('q',positive=True)
    E = sp.symbols('E',nonnegative=True)
    D = lambda f:q*sp.diff(f,q)
    s = 4*q/(1-q)**2
    t = 4*q/(1+q)**2
    A = s+t
    B = s*s+t*t+4*s*t
    zero(A-8*D(q/(1-q*q)))
    even_geo=q*q/(1-q*q)
    zero(B-sp.Rational(16,3)*(D(D(D(even_geo)))+5*D(even_geo)))
    P = 5*E**4-6*E**3+14*E**2-8*E+5
    zero(P-(1+E*E+(2*E*E-2*E+2)**2+(E*(E+1))**2))
    K=sp.Matrix([[A,2*A],[2*A,4*A+B]])
    Kstar=K.subs(q,sp.Rational(1,2))
    assert Kstar==sp.Matrix([[sp.Rational(80,9),sp.Rational(160,9)],
                            [sp.Rational(160,9),sp.Rational(10432,81)]])
    qcross=3-2*sp.sqrt(2)
    Kcross=K.subs(q,qcross).applyfunc(sp.simplify)
    assert Kcross==sp.Matrix([[sp.Rational(3,2),3],[3,sp.Rational(37,4)]])

    # Three-particle inner products independently enumerate all 3! Wick
    # contractions, with unlike-orientation overlap named w_cross.
    w_same,w_cross=sp.symbols('w_same w_cross')
    bra=[1,-1,-1]
    contractions={}
    for name,ket in [('same',[1,-1,-1]),('reversed',[1,1,-1])]:
        total=0
        for perm in permutations(range(3)):
            total+=sp.prod(w_same if bra[i]==ket[perm[i]] else w_cross for i in range(3))
        contractions[name]=sp.expand(total)
    assert contractions['same']==2*w_same**3+4*w_same*w_cross**2
    assert contractions['reversed']==2*w_cross**3+4*w_cross*w_same**2

    # On the collinear real domain 0<q<1 the square roots have these
    # positive-branch forms, avoiding implicit absolute-value choices.
    sqrt_s=2*sp.sqrt(q)/(1-q)
    sqrt_t=2*sp.sqrt(q)/(1+q)
    d=sqrt_s*(2+s+2*t)
    o=sqrt_t*(2+t+2*s)
    Kodd=sp.Matrix([[d,o],[o,d]])
    Koddstar=Kodd.subs(q,sp.Rational(1,2)).applyfunc(sp.simplify)
    expected_odd=sp.sqrt(2)/27*sp.Matrix([[636,340],[340,636]])
    assert Koddstar==expected_odd
    # Use the verified s=1,t=1/2 at the crossing radius.
    assert sp.simplify(s.subs(q,qcross))==1
    assert sp.simplify(t.subs(q,qcross))==sp.Rational(1,2)
    Kodd_cross=sp.Matrix([[4,9*sp.sqrt(2)/4],[9*sp.sqrt(2)/4,4]])
    assert 1+Kcross[0,1]==Kodd_cross[0,0]

    # Q eigenvalue of the n-th free one-particle descendant.
    n=sp.symbols('n',integer=True,nonnegative=True)
    zero((n+sp.Rational(1,2))*(n-sp.Rational(5,2))+n*(n+1)+sp.Rational(5,4)-n*(2*n-1))
    q_moment=4*sp.sqrt(q)*(4*q*q/(1-q)**3+q/(1-q)**2)
    spectral=4*sp.sqrt(q)*(2*D(D(1/(1-q)))-D(1/(1-q)))
    zero(q_moment-spectral)
    # Independent Fock and angular checks of the odd 7/2 spin-two atom.
    c=sp.symbols('c',real=True)
    wm=(1-2*q*c+q*q)**(-sp.Rational(1,2))
    wp=(1+2*q*c+q*q)**(-sp.Rational(1,2))
    level_two=sp.expand(sp.series(8*wm**3+16*wm*wp**2,q,0,3).removeO()).coeff(q,2)
    odd_p2=sp.simplify(sp.Rational(5,2)*sp.integrate(level_two*sp.legendre(2,c),(c,-1,1)))
    fock=sp.diag(2,sp.Rational(4,3))
    descendant=sp.Matrix([1,1]); primary=sp.Matrix([2,-3]); pair=sp.Matrix([3,-1])
    assert (descendant.T*fock*primary)[0]==0
    assert pair==sp.Rational(7,5)*descendant+sp.Rational(4,5)*primary
    desc_residue=sp.Rational(14,5)**2*(descendant.T*fock*descendant)[0]
    primary_residue=sp.Rational(8,5)**2*(primary.T*fock*primary)[0]
    assert odd_p2==sp.Rational(232,3)==desc_residue+primary_residue
    assert desc_residue==sp.Rational(392,15) and primary_residue==sp.Rational(256,5)
    return {
        'odd_spin_two_energy':'7/2',
        'odd_spin_two_total':str(odd_p2),
        'odd_spin_two_descendant':str(desc_residue),
        'odd_spin_two_primary':str(primary_residue),
        'even_energy_coefficients':'pass',
        'free_even_polynomial_bound':str(P),
        'crossing_even_Gram':[[str(v) for v in row] for row in Kcross.tolist()],
        'enlarged_even_Gram':[[str(v) for v in row] for row in Kstar.tolist()],
        'odd_Wick_contractions':'pass, all 3! terms',
        'enlarged_odd_Gram':[[str(v) for v in row] for row in Koddstar.tolist()],
        'unequal_Ward_one_particle_spectrum':'Q=n(2*n-1), pass',
    }


@lru_cache(None)
def stirling(n,k):
    if n==0:
        return int(k==0)
    if k==0 or k>n:
        return 0
    return k*stirling(n-1,k)+stirling(n-1,k-1)


def geometric_moment(j,x):
    # Sum_{n>=0} n^j x^n from the falling-factorial generating function.
    return sum((Fraction(stirling(j,k)*factorial(k))*x**k/(1-x)**(k+1)
                for k in range(j+1)),Fraction(0))


def arithmetic_progression_moment(power,start,q):
    x=q*q
    return q**start*sum((Fraction(comb(power,j)*start**(power-j)*2**j)
                        *geometric_moment(j,x) for j in range(power+1)),Fraction(0))


def exact_tail_check():
    E=sp.symbols('E')
    P=5*E**4-6*E**3+14*E**2-8*E+5
    odd=sp.Poly(8*E*P,E)
    even=sp.Poly(sp.Rational(16,3)*E*(E*E+5)*P,E)
    def series(poly,start,q):
        return sum((Fraction(str(poly.nth(j)))*arithmetic_progression_moment(j,start,q)
                    for j in range(poly.degree()+1)),Fraction(0))
    assert Fraction(113,80)**2<2  # 3-2sqrt(2) < 7/40.
    output=[]
    for q,upper,label in [(Fraction(7,40),Fraction(3,10**14),'crossing radius, q bounded by 7/40'),
                           (Fraction(1,4),Fraction(6,10**9),'r=1/2')]:
        To=series(odd,33,q)
        Te=series(even,34,q)
        bound=5*To+Te
        assert To>0 and Te>0 and bound<upper
        output.append({'configuration':label,'cutoff':32,
                       'exact_operator_bound':str(bound),'certified_rational_upper':str(upper)})
    return output


def odd_ward_check():
    r=sp.Rational(1,2)
    axis=[sp.Matrix([1,0,0]),sp.Matrix([0,1,0]),sp.Matrix([0,0,1])]
    y=r*axis[2]
    b,k=sp.symbols('b k',real=True)
    origin=sp.zeros(3,1)
    def W(u,v):
        return (1-2*u.dot(v)+u.dot(u)*v.dot(v))**(-sp.Rational(1,2))
    def kernel(u,x,si,sj):
        ip,im=u+si*y,u-si*y
        jp,jm=x+sj*y,x-sj*y
        a,b0,c,d=W(ip,jp),W(ip,jm),W(im,jp),W(im,jm)
        return 4*r*d+8*r**3*(a*d*d+2*b0*c*d)
    def terms(sig):
        # Last term is 2(Delta_a-Delta_b)y.grad_x = -sig*r*d_z.
        return [(0,2,-r*r),(1,2,-r*r),(2,2,r*r),(2,1,-sig*r)]
    def exact(expr):
        return sp.factor(sp.simplify(expr))
    K,Q,QQ=sp.zeros(2),sp.zeros(2),sp.zeros(2)
    for i,si in enumerate((1,-1)):
        for j,sj in enumerate((1,-1)):
            K[i,j]=kernel(origin,origin,si,sj)
            Q[i,j]=sum(co*sp.diff(kernel(origin,k*axis[ax],si,sj),k,degree).subs(k,0)
                       for ax,degree,co in terms(sj))
            total=0
            for ia,ideg,ic in terms(si):
                for ja,jdeg,jc in terms(sj):
                    f=kernel(b*axis[ia],k*axis[ja],si,sj)
                    total+=ic*jc*sp.diff(sp.diff(f,b,ideg).subs(b,0),k,jdeg).subs(k,0)
            QQ[i,j]=exact(total)
    K,Q,QQ=(mat.applyfunc(exact) for mat in (K,Q,QQ))
    circ=lambda a,b:sp.Matrix([[a,b],[b,a]])
    assert K==circ(sp.Rational(4552,675),sp.Rational(5576,1125))
    assert Q==circ(sp.Rational(1098808,151875),sp.Rational(30728,16875))
    assert QQ==circ(sp.Rational(4156027624,34171875),sp.Rational(2406901288,56953125))
    H=K.row_join(Q).col_join(Q.row_join(QQ))
    minors=[sp.factor(H[:n,:n].det()) for n in range(1,5)]
    assert all(x>0 for x in minors)
    assert minors[-1]==sp.Rational(7630864712449292427272912896,36947297000885009765625)
    return {'radius':'1/2','species':['phi epsilon','epsilon phi'],
            'basis':['1','Q'],'Gram':[[str(v) for v in row] for row in H.tolist()],
            'leading_principal_minor':[str(v) for v in minors],
            'Q2_method':'independent bra and ket midpoint derivatives, including unequal-dimension terms'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    data={'status':'pass','arithmetic':'exact SymPy and Fraction arithmetic',
          'kernel':scalar_kernel_check(),'energy_tail':exact_tail_check(),
          'odd_Ward':odd_ward_check()}
    text=json.dumps(data,indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()

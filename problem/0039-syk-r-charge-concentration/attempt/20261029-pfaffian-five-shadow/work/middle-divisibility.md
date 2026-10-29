# Exact singular divisibility of the actual length-two middle obstruction

Date: 2026-10-29. Status: the body-module classification below is proved
from the complete Cartan presentation and full null-annihilator window.
It is a necessary interface for an actual raw source, not a complete
second-compound or eta-incidence theorem.

## 1. Scope and conventions

Let \(M=M_{a,2}\) be one full second-label-two multiplicity module,
with depth \(s\ge1\), and put \(n=s+1\). Its critical, middle and
socle relative degrees are \(n-1,n,2n\). The first relation is the
entire orbit

\[
(x+2ty+t^2z)^n(e+tf)^2=\sum_{j=0}^{2n+2}t^jR_j.
\tag{1.1}
\]

All generators \(\operatorname{Sym}^2H\), relations, determinant
twists and symplectic multiplicities are retained. A fixed symplectic
factor may be suppressed in a calculation and restored by tensoring.

Fix the singular body form \(L=x\). Use dual coordinates
\(E=x^*,F=y^*/2,G=z^*\), with Cartan images
\(X^2,XY,Y^2\). A coefficient point \(p=(a,b,c)\), whose coordinate
values are \(x(p)=a,y(p)=b,z(p)=c\), corresponds to the binary
quadratic

\[
P=aX^2+2bXY+cY^2.
\tag{1.2}
\]

The dual body conic consists of binary squares. Its unique point on
the tangent line \(x=0\) is

\[
\nu_x=[Y^2]=[G].
\tag{1.3}
\]

This point has an intrinsic meaning: for any singular \(L\), let
\(\nu_L\) be the tangency point of the line \(L=0\) with the dual
body conic. Body \(\operatorname{SL}_2\) changes transport all the
statements below from \(x\) to \(L\).

Let \(\Gamma\) be a length-two scheme in the coefficient plane and
\(W=I_{\Gamma,2}\subset S_2\). We determine the exact intersection

\[
J_{\Gamma,x}^{(s)}=
\operatorname{Ann}_{M_n}(W)\cap xM_{n-1}.
\tag{1.4}
\]

The two inherited inputs are the complete
[middle four-space classification](../../20261029-pfaffian-middle-four/work/middle-four-annihilator.md)
and the full
[null-annihilator window](../../20261028-pfaffian-four-shadow/work/quadratic-shadow-four.md).
In particular, the latter gives the exact basis

\[
\operatorname{Ann}_x(M_n)=
\bigoplus_{j=0}^{n-1}\mathbb C\, yv_j
\ \oplus\
\bigoplus_{j=0}^{n-1}\mathbb C\, zv_j,
\qquad v_j=[R_j/x]\in M_{n-1}.
\tag{1.5}
\]

The quotient \(R_j/x\) in (1.5) is a polynomial for \(j<n\).
No exterior multiplication is inverted. By the perfect middle
pairing, a middle vector lies in \(xM_{n-1}\) exactly when its dual
tensor annihilates all of (1.5).

## 2. The classification

**Theorem 2.1.** The intersection (1.4) has the following complete
description.

### Reduced secants

If \(\Gamma=\{p_0,p_1\}\) is reduced, then

\[
\boxed{
J_{\Gamma,x}^{(s)}\ne0
\iff
s=1,\quad \Gamma=\{\nu_x,p\},\quad
p\in\{x=0\},\quad p\ne\nu_x.}
\tag{2.1}
\]

In that case its dimension is one, and it is the entire middle
annihilator of \(W\).

### Tangent schemes

Let \(\Gamma\) be the double point at \(p_0\) in the direction of
\(p_1\), where \(p_0,p_1\) are linearly independent representatives.
Let \(P_0,P_1\) be their binary quadratics and let
\(d=\gcd(P_0,P_1)\), of degree \(e\in\{0,1\}\).

1. If \(x(p_0)\ne0\), then \(J_{\Gamma,x}^{(s)}=0\).
2. If \(x(p_0)=0\) but \(p_0\ne\nu_x\), then
   \[
   \boxed{
   \dim J_{\Gamma,x}^{(s)}=
   \begin{cases}1,&\deg d=1,\\0,&\deg d=0.\end{cases}}
   \tag{2.2}
   \]
   In the nonzero case, its exact binary syzygy parameter is a
   scalar multiple of \(Y\).
3. If \(p_0=\nu_x\), the entire middle annihilator lies in
   \(xM_{n-1}\), so
   \[
   \boxed{\dim J_{\Gamma,x}^{(s)}=1+e.}
   \tag{2.3}
   \]

All assertions hold at every depth \(s\ge1\). In particular,

\[
\boxed{
J_{\Gamma,L}^{(s)}\ne0\quad\Longrightarrow\quad
L^2\in I_{\Gamma,2}.}
\tag{2.4}
\]

For a tangent scheme (2.4) says that its support belongs to
\(L=0\); the tangent direction need not lie on that line.
For a reduced secant both support points lie on that line.

## 3. Dual tensors and exact evaluation

The complete Cartan presentation and middle duality identify the
middle annihilator with

\[
\ker\left[
(S/(W))_n^*\otimes\operatorname{Sym}^2H^*
\longrightarrow\operatorname{Sym}^{2n+2}H^*\right],
\qquad F\otimes g\longmapsto\mu_n(F)g.
\tag{3.1}
\]

Products of dual coefficient vectors are symmetric multilinear
tensors. Thus \(p_0^n\) evaluates a degree-\(n\) polynomial at
\(p_0\), and

\[
(p_0^{n-1}p_1)(Q)=\frac1n(D_{p_1}Q)(p_0).
\tag{3.2}
\]

On a tangent scheme, every annihilator tensor is therefore

\[
\Psi=p_0^n\otimes g_0+p_0^{n-1}p_1\otimes g_1,
\qquad P_0g_0+P_1g_1=0.
\tag{3.3}
\]

The complete syzygy is

\[
g_0=(P_1/d)v,\qquad g_1=-(P_0/d)v,
\qquad v\in\operatorname{Sym}^{e}H^*.
\tag{3.4}
\]

For a binary quadratic \(g\), write \(g(t)=g(1,t)\). Under
the stated pairing this is its evaluation on \((e+tf)^2\),
so \(g(e^2)=g(0)\) and \(g(ef)=g'(0)/2\).

## 4. A tangent supported away from x=0 gives no divisible middle vector

Assume \(a=x(p_0)\ne0\). For \(\ell=y,z\), apply (3.2) to
the rational generating expression

\[
\frac{\ell}{x}(x+2ty+t^2z)^n(e+tf)^2.
\tag{4.1}
\]

Its coefficients of \(t^j\), \(j<n\), are exactly the
polynomials \(\ell R_j/x\) in (1.5). Evaluation and first
differentiation are legitimate at \(p_0\), because \(a\ne0\).
The part in which the derivative does not hit \(\ell/x\)
vanishes by (3.3). The remaining value is

\[
\frac1nD_{p_1}(\ell/x)(p_0)\,P_0(t)^n g_1(t).
\tag{4.2}
\]

The two directional derivatives in (4.2) cannot both vanish:
otherwise \(p_1\) would be proportional to \(p_0\).
Orthogonality to (1.5) therefore forces
\(P_0(t)^ng_1(t)\) to vanish to order at least \(n\) at
\(t=0\). Since \(P_0(0)=a\ne0\), the same is true of
\(g_1(t)\).

But (3.4) makes the order of a nonzero \(g_1\) at zero at
most \(e\le1\): neither \(P_0\) nor its divisor \(d\)
vanishes there, and \(v\) has degree \(e\).
Since \(n\ge2\), this is impossible. Thus \(\Psi=0\),
proving the first tangent case.

## 5. A non-null tangent support on x=0

Now write

\[
p_0=(0,b,c),\quad b\ne0,\qquad
p_1=(a,b_1,c_1).
\tag{5.1}
\]

Only \(v_{n-2}\) and \(v_{n-1}\) can have a nonzero value
or first jet at \(p_0\). This follows directly from (1.1):
the term with \(x\)-power \(k\) in \(R_j\) has
\(t\)-degree at least \(n-k\). Explicitly,

\[
v_{n-2}(p_0)=0,\qquad
D_{p_1}v_{n-2}(p_0)=
a\binom n2(2b)^{n-2}e^2,
\tag{5.2}
\]

and

\[
v_{n-1}(p_0)=n(2b)^{n-1}e^2,
\tag{5.3}
\]

\[
\begin{split}
D_{p_1}v_{n-1}(p_0)
={}&a\binom n2\left((n-2)(2b)^{n-3}c\,e^2
                       +2(2b)^{n-2}ef\right)\\
&+2n(n-1)b_1(2b)^{n-2}e^2.
\end{split}
\tag{5.4}
\]

At \(n=2\), the first summand with factor \(n-2\) is zero.
No negative power is used in that case.

Put \(u=g_1(0)\), \(v_1=g'_1(0)\), and \(w=g_0(0)\).
The constant and linear coefficients of (3.3) are

\[
au=0,\qquad 2bw+av_1+2b_1u=0.
\tag{5.5}
\]

The equations from \(\ell v_{n-2}\) add nothing to
\(au=0\). Substituting (5.3)--(5.5) into the equations from
\(\ell v_{n-1}\), dividing only by the nonzero power
\((2b)^{n-2}\), gives exactly

\[
2u\bigl(b\ell(p_1)-b_1\ell(p_0)\bigr)
-\frac{n+1}{2}av_1\ell(p_0)=0,
\qquad \ell=y,z.
\tag{5.6}
\]

Consequently the full null-window orthogonality is equivalent to

\[
av_1=0,\qquad u(bc_1-b_1c)=0,
\tag{5.7}
\]

together with the already imposed binary syzygy.

If \(a\ne0\), these equations force \(u=v_1=0\).
Write \(P_0=Y(2bX+cY)\). Since \(P_1(1,0)=a\ne0\),
the common divisor cannot be \(Y\). If \(e=0\), (3.4)
has a simple zero at \(Y=0\), contradicting \(v_1=0\).
If \(e=1\), then \(d\) is proportional to \(2bX+cY\),
and (3.4) has a double zero exactly when its parameter
\(v\) is proportional to \(Y\). This gives one dimension.

If \(a=0\), independence of \(p_0,p_1\) gives
\(bc_1-b_1c\ne0\). Both quadratics have the common factor
\(Y\), so \(e=1\), and (5.7) is \(u=0\).
Again (3.4) makes this equivalent to \(v\in\mathbb CY\).
This proves (2.2), including its exact tensor subspace.

## 6. A tangent at the polar null point

Normalize \(p_0=(0,0,1)\), so \(P_0=Y^2\), and write
\(p_1=(a,b_1,c_1)\). All the values \(v_j(p_0)\),
\(j<n\), vanish. If \(n\ge4\), their first derivatives
also vanish. Indeed a term surviving a first derivative
can have at most one residual \(x\) or \(y\) factor;
its minimal \(t\)-degree is \(2n-4\), which exceeds
\(n-1\) for \(n\ge4\).

For the remaining small depths the entire calculation is:

- At \(n=3\), only \(D_{p_1}v_2(p_0)=3a e^2\) can
  contribute.
- At \(n=2\), the possible derivatives are
  \[
  D_{p_1}v_0(p_0)=a e^2,\qquad
  D_{p_1}v_1(p_0)=4b_1e^2+2aef.
  \tag{6.1}
  \]

Every syzygy (3.4) has \(g_1(0)=0\), because its factor
\(P_0/d\) is divisible by \(Y\). If \(a\ne0\), then
\(e=0\) and \(g_1\) is proportional to \(Y^2\), so also
\(g'_1(0)=0\). If \(a=0\), the term involving that
derivative in (6.1) is already zero.

Thus every tensor (3.3) annihilates the complete window (1.5),
at all \(n\ge2\). This proves (2.3).

## 7. Reduced secants, including the depth-one condition

For a reduced scheme, the inherited middle calculation gives
zero annihilator at \(n\ge3\). At \(n=2\), it is nonzero
exactly when \(P_0,P_1\) share a linear factor. Writing
\(P_0=d\ell_0\), \(P_1=d\ell_1\), its tensor line is

\[
\Psi=p_0^2\otimes\ell_1^2-p_1^2\otimes\ell_0^2.
\tag{7.1}
\]

The two \(\ell_i\) are independent, so this tensor has
quadratic multiplication rank two and annihilator exactly
\(W\). The proved depth-one singular-divisibility calculation
([middle-four-annihilator.md, Corollary 6.1](../../20261029-pfaffian-middle-four/work/middle-four-annihilator.md))
states that a middle vector in \(xM_1\) of quadratic rank at
most two is killed by \(x^2\). Applied to (7.1), it forces
\(x^2\in W\), hence \(x(p_0)=x(p_1)=0\).

Write

\[
p_i=(0,b_i,c_i),\quad
P_i=Y(2b_iX+c_iY),\quad
\Delta=b_0c_1-b_1c_0\ne0.
\tag{7.2}
\]

In this normalization (7.1) has
\(g_0=(2b_1X+c_1Y)^2\),
\(g_1=-(2b_0X+c_0Y)^2\).
The complete middle null window is

\[
xy e^2,\quad xz e^2,\quad
4y^2e^2+2xyef,\quad
4yze^2+2xzef.
\tag{7.3}
\]

The first three evaluations of (7.1) on (7.3) are zero.
The fourth is

\[
16b_0b_1(b_1c_0-b_0c_1)=-16b_0b_1\Delta.
\tag{7.4}
\]

It vanishes exactly when \(b_0b_1=0\), since \(\Delta\ne0\).
One and only one of the points is then \(\nu_x\).
Conversely these conditions make every evaluation zero, proving
(2.1) and its one-dimensional assertion.

## 8. Exact next null-filtration level

The classification has a further useful consequence for an actual
lift \(\phi=x\beta\).

For a tangent tensor (3.3) in the nonzero cases above,
\(x(p_0)=0\). Transposing multiplication by \(x\) contracts
one coefficient factor, giving

\[
x\phi\ \longleftrightarrow\
\frac{x(p_1)}{n}\,p_0^{n-1}\otimes g_1
\quad\text{in }(M_{n-1})^*.
\tag{8.1}
\]

There are no body relations below degree \(n\), and a nonzero
syzygy has \(g_1\ne0\). Thus

\[
\boxed{
x\phi=0\iff x(p_1)=0,\qquad x^2\phi=0
\quad\text{for every tangent }\phi\in J_{\Gamma,x}^{(s)}.}
\tag{8.2}
\]

Every reduced-secant vector in (2.1) is killed by \(x\),
because both of its evaluation points belong to \(x=0\).

Consequently a lift \(\beta\) obeys \(x^2\beta=0\) for
the allowed reduced secants and tangent directions contained
in \(x=0\). For a nonzero allowed tangent vector whose
direction leaves \(x=0\), one instead has

\[
\boxed{x^2\beta\ne0,\qquad x^3\beta=0.}
\tag{8.3}
\]

These are genuine body-module exceptions. Their exact tensors
are given by (3.3)--(3.4) and Theorem 2.1, and membership in
\(xM_{n-1}\) was proved with the full pairing. Thus a proposed
reduction to \(\ker x^2\) in all tangent cases would lose
actual possible lifts. The result does not claim that any of
these body lifts solves the same-net raw compound equation.

For a concrete uniform example, take the tangent scheme at
\(p_0=G\) in direction \(p_1=E\). At every \(n\ge2\),

\[
\Psi=G^n\otimes X^2-G^{n-1}E\otimes Y^2
\tag{8.4}
\]

has zero Cartan image and represents a nonzero
\(\phi\in J_{\Gamma,x}^{(s)}\). Its \(x\)-image is represented
by \(-G^{n-1}\otimes Y^2/n\), which is nonzero. Hence every
lift \(x\beta=\phi\) has precisely the nonzero second iterate
and zero third iterate asserted in (8.3). This example is a
body-module obstruction to shortening the filtration, not an
actual raw source or a generic RC counterexample.

## 9. Actual-source interface and scope

For a rank-two raw source
\(A\otimes\alpha+B\otimes\beta\) with
\(x\alpha=0\), multiplication of the full raw equation by
\(x\) gives

\[
W_B(x\beta)=0.
\tag{9.1}
\]

When \(w(B)=4\), the actual-net classification for odd
\(q\ge11\) identifies \(W_B\) with
\(I_{\Gamma,2}\) for the same net's Pfaffian secant or
tangent. Therefore every nonzero second-label-two projection
of \(x\beta\) satisfies Theorem 2.1, with no assumed
equation \(A\wedge B=0\).

If all such projections vanish and the other positive labels
have already been removed by their proved middle-annihilator
theorem, the corresponding positive-label source has a common
annihilator and is removed by the inherited all-required-compound
null-window injection. Otherwise the remaining \(\Gamma\)
and its exact syzygy must belong to the cases listed here.
Restoring each full symplectic factor preserves the statements.

The genuine tangent exceptions show that body divisibility by
itself does not finish the raw equation. Actual auxiliary
relations are still required. No scalar body branch is deleted
by this positive-label calculation; full eta boundaries cannot
be projected to body types. All incoming images, spectator
terms, actual coefficient correlations and higher primitive
corrections remain in the original problem.

This proof uses symbolic polynomial identities valid at every
depth. It uses no finite physical-parameter rank checks and
establishes no complete eta-cohomology, first-wall or RC theorem.

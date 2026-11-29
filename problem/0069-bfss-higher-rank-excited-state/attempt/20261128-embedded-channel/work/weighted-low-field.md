# Weighted low field

Date: 2026-11-29. This note gives an actual inward weighted estimate
and an exact interior Cauchy condition for the same global SU(3)
eigenfield whose complete finite core was fixed in
[assembled escape][assembled], (G.33)--(G.34). Every fast mode and
lower occupation band is included. The weight is a whole-operator
inner angular barrier, with the correct leading corner logarithm.
It is not the entire triangle action from the well.

The distinction matters. Along the explicit scale-minimized
comparison curve from the well to a first-crest point, the vacuum and all three
two-occupation pair sheets are classically allowed. Neither the
actual absorbing inverse nor a minimum-band Agmon argument supplies
the missing triangle-weighted field estimate there. The obstruction
and its size are recorded before the new estimate.

## The lower sheets on the comparison curve

Use the unit-side normalization
\[
 h=\epsilon=j/k,\qquad j=\sqrt3/2,\qquad
 E_0=9/2,\qquad \lambda_k=(k,k,0,0).
 \tag{L.1}
\]
On the scale-minimized isosceles triangle comparison curve of
[the first crest][crest], (C.10)--(C.12), put
\(a=b=\eta c\), \(1\le\eta\le3/2\). Write \(U_T\) for its
triangle energy, \(U_0\) for its common angular term and
\(U_{2r}=U_0+2r\) for a complete pair on root \(r\).
Scale stationarity gives
\[
 U_0=\frac{U_T}{3},\qquad
 c=\frac{2U_T}{3(2\eta+1)},\qquad
 1\le\frac{U_T}{E_0}\le(11/9)^{1/3}<\frac{11}{10}.
 \tag{L.2}
\]
Consequently
\[
 \begin{split}
 U_{2c}&=\frac{2\eta+5}{3(2\eta+1)}U_T,\\
 U_{2a}=U_{2b}&=\frac{6\eta+1}{3(2\eta+1)}U_T
          \le\frac56U_T<\frac{11}{12}E_0,\\
 U_0&<\frac{11}{30}E_0.
 \end{split}
 \tag{L.3}
\]
Since \(c\le a=b\), the same strict upper bound applies to
\(U_{2c}\). Thus all these lower sheets are allowed with a
fixed positive margin along the entire compact path. Degeneracies
within a pair sheet do not change this scalar principal conclusion.
It does not identify these oscillator occupations with atomic
SU(2) eigenvalues or delete their complete physical fibers.
This curve is not the mixed minimizing Agmon connector later
constructed in [the forbidden path][path]. Independently of
that distinction, at the actual well one has
\(U_0=3/2\) and \(U_{2r}=7/2<E_0\), so every continuous
connector starts in a neighborhood where these lower sheets
are allowed. No claim that (L.3) holds along the whole actual
mixed connector is needed or made.

For a scalar phase \(S\) increasing from the well, conjugation
of a retained scalar principal symbol gives
\[
 \operatorname{Re}p_{n,S}(b,\xi)
   =\frac{|\xi|_g^2}{2}+U_n(b)-z
                        -\frac{|dS|_g^2}{2}.
 \tag{L.4}
\]
At \(\xi=0\), the lower diagonal blocks in (L.3) therefore
have a negative real part even before a nonzero phase is added.
The full matrix has no positive minimum-band Agmon form on
this path. This is a statement about the actual retained low
matrix, not an omission of its pair blocks.

The polynomial stability estimate (B.27) in
[actual low boundary][boundary] does not repair this by a
small perturbation. In physical Cartesian coordinates,
\[
 e^{S/h}(\mathscr H_h-z)e^{-S/h}
 =\mathscr H_h-z+h\nabla S\cdot\nabla
       +\frac h2\Delta S-\frac12|\nabla S|^2.
 \tag{L.5}
\]
On compact semiclassical covectors the new first-order term
has size \(O(|dS|)\), not \(O(h|dS|)\). Composing the
available form estimate with its \(h^{-1}\) loss gives the
bound \(C h^{-1}(|dS|+|dS|^2+O(h))\). It cannot be
absorbed for a fixed nonzero action gradient. This diagnoses
the proposed Neumann argument; it does not assert that every
possible weighted inverse has this norm.

Different weights on distinct retained bands have a separate
cost. A coefficient \(h^mK_{ab}\) acquires the factor
\(e^{(S_a-S_b)/h}\), and its Hermitian reverse acquires the
opposite factor. A fixed positive weight difference is larger
than every power of \(h\). In particular the complete nonzero
third-order canonical \(T/P_4\) coefficient paid in
[analytic low transport][analytic], (A.29)--(A.35), must be
included when designing such weights. A finite-order removal
of off-cluster coefficients does not turn the remaining
\(h^N e^{\delta S/h}\) into a relative error. A triangular
weight scheme needs an additional actual inverse or a
nonperturbative elimination; self-adjoint coupling alone does
not make it triangular.

## An exact angular bound on the whole physical sector

Work in the full physical Cartesian configuration
\(x\in\mathbb R^{72}\), with \(r=|x|\). The Hamiltonian is
\[
 \mathscr H_h=-\frac{h^2}{2}\Delta_x
                  +h^{-2}V_4(x)+V_F(x),\qquad
 V_4\ge0,\quad V_F(x)\ge-C_Fr.
 \tag{L.6}
\]
This is the exact scaled expression used in
[compact core concentration][compact], (C.3), and
[actual low boundary][boundary], (B.2). The finite Clifford
module is retained in full before imposing the physical
subspace.

There is a useful whole-sector improvement over using only
the quadratic Spin(9) Casimir. A degree-\(\ell\) spherical
harmonic on \(S^{71}\) is contained in
\(\operatorname{Sym}^\ell(\mathbb C^9\otimes\mathbb C^8)\).
For the spatial Cartan element with weight coordinates
\(H=(1,1,0,0)\), every coordinate vector has weight at most
one. The harmonic representation therefore has maximal
\(H\)-weight at most \(\ell\).

The sixteen real fermions for one color transform as the
Spin(9) spinor. Its complex \(H\)-weights are \(+1,0,-1\)
with multiplicities \(4,8,4\). There are four real rotation
planes of frequency one. Their Clifford spin lift has maximal
weight \(4/2=2\). With eight SU(3) colors, the complete
fermion module has maximal \(H\)-weight at most sixteen.
Gauge invariance and the other physical restrictions cannot
increase that bound.

The highest weight \((k,k,0,0)\) has \(H\)-weight \(2k\).
Thus an ambient harmonic degree that occurs in this total
physical isotype necessarily satisfies
\[
 \ell\ge m_k:=(2k-16)_+.
 \tag{L.7}
\]
This argument tests the highest weight in the representation,
not an arbitrarily selected magnetic state. Since the spherical
Laplacian commutes with total Spin(9), its harmonic decomposition
then gives on the entire isotypic space, at almost every radius,
\[
 \int_{S^{71}}|\nabla_{S^{71}}u(r,\omega)|^2\,d\omega
 \ge m_k(m_k+70)
       \int_{S^{71}}|u(r,\omega)|^2\,d\omega.
 \tag{L.8}
\]
The same inequality holds on every compatible physical
subspace. No commuting-locus approximation or fast occupation
projection is used.

Define
\[
 a_h=\frac{h^2}{2}m_k(m_k+70).
\]
For \(k\ge8\), the relation \(hk=j\) gives exactly
\[
 a_h=2j^2+38jh-432h^2.
 \tag{L.9}
\]
In particular, for all sufficiently small \(h\),
\(a_h-2j^2\ge19jh>0\). From polar kinetic energy and
(L.6)--(L.8), every physical form vector supported in a
fixed ball satisfies
\[
 \mathfrak q_h[u]\ge
 \frac{h^2}{2}\|\partial_r u\|^2
 +\int\left(\frac{a_h}{r^2}-C_Fr\right)|u|^2\,dx
 +h^{-2}\|V_4^{1/2}u\|^2.
 \tag{L.10}
\]
All radial norms use the actual Cartesian measure. The same
local inequality holds for the ball form without imposing
an outer Dirichlet trace; its proof does not integrate by
parts in the radial direction.

## A same-field inward phase estimate

Fix the same window \(I_h\) and common finite core map
\(\mathcal T_h\) as in [actual low boundary][boundary],
(B.3)--(B.4). Let
\[
 (\mathscr H_h-z)\Psi=0,\qquad z\in I_h,\qquad
 \mathfrak c=\mathcal T_h\Psi.
 \tag{L.11}
\]
The already proved same-energy core inequality gives
\(\|\Psi\|\le2\|\mathfrak c\|\) for sufficiently small
\(h\), by [assembled escape][assembled], (G.34).

Choose a fixed \(E_*>\sup I_h\) for small \(h\), and
\(\delta>0\). Choose fixed \(0<R_0<R_1\) so small that
\[
 W_*(r)=\frac{2j^2}{r^2}-E_*-C_Fr-\delta>0,
                  \qquad 0<r\le R_1.
 \tag{L.12}
\]
Let \(\chi\) be radial, equal to one for \(r\le R_0\),
and supported in \(r<R_1\). Define
\[
 \phi(r)=
 \begin{cases}
  \displaystyle\int_r^{R_0}\sqrt{2W_*(s)}\,ds,&0<r<R_0,\\
  0,&r\ge R_0.
 \end{cases}
 \tag{L.13}
\]
A harmless radial smoothing at \(R_0\) is permitted if it
does not increase \(|\phi'|\). Alternatively use the
piecewise Lipschitz phase literally. Its nonconstant part is
disjoint from the support of \(\chi'\).

The following is an estimate for the actual field (L.11):
\[
 \boxed{
 \begin{split}
 \|e^{\phi/h}\chi\Psi\|&\le Ch\|\mathfrak c\|,\\
 \|r^{-1}e^{\phi/h}\chi\Psi\|&\le C\sqrt h\|\mathfrak c\|,\\
 \|h\partial_r(e^{\phi/h}\chi\Psi)\|
   +h^{-1}\|V_4^{1/2}e^{\phi/h}\chi\Psi\|
                               &\le Ch\|\mathfrak c\|,\\
 \|h\nabla(e^{\phi/h}\chi\Psi)\|
                               &\le C\sqrt h\|\mathfrak c\|.
 \end{split}}
 \tag{L.14}
\]
Constants depend on the fixed radii and window, not on the
magnetic vector or internal polarization.

For the proof put \(\phi_N=\min(\phi,N)\) and
\(U_N=e^{\phi_N/h}\chi\Psi\). For each fixed \(N,h\)
this is an admissible compactly supported physical form vector.
The exact eigenfield IMS identity, with the disjoint derivative
supports just specified, is
\[
 \mathfrak q_h[U_N]-z\|U_N\|^2
    -\frac12\|\phi_N' U_N\|^2
       =\frac{h^2}{2}\|\chi'\Psi\|^2.
 \tag{L.15}
\]
On the nonconstant phase region,
\(|\phi_N'|^2/2\le W_*\). Outside it, (L.12) gives the
same lower bound. Therefore (L.9)--(L.10) imply
\[
 \frac{h^2}{2}\|\partial_r U_N\|^2
  +19jh\|r^{-1}U_N\|^2+\delta\|U_N\|^2
  +h^{-2}\|V_4^{1/2}U_N\|^2
                  \le Ch^2\|\mathfrak c\|^2.
 \tag{L.16}
\]
The constants are independent of the truncation. The full
Cartesian kinetic bound follows by returning to (L.15), using
\(|\phi_N'|\le C/r\), (L.16), and \(V_F\ge-C_FR_1\).
Fatou's lemma and weak form compactness then allow \(N\to\infty\)
and prove (L.14). No decay assumption on a separately specified
source or on an auxiliary well quasimode enters this argument.

The leading logarithm is exact:
\[
 \phi(r)=-2j\log r+C_{R_0}
           +\frac{E_*+\delta}{4j}r^2
           +\frac{C_F}{6j}r^3+O(r^4).
 \tag{L.17}
\]
In particular the estimate does not lose a fixed fraction of
the leading corner action. The positive \(O(h)/r^2\) margin
in (L.9) is what allows this sharper weight.

## Actual Cauchy data inside the barrier

Let \(0<R<R_0\) be fixed. Interior elliptic regularity for
(L.6), on a fixed annular buffer around \(r=R\), together
with (L.14), gives the concrete polynomial bound
\[
 \boxed{
 e^{\phi(R)/h}\left(
   \|\Psi|_{r=R}\|_{H^{1/2}(S_R)}
  +\|h\partial_r\Psi|_{r=R}\|_{H^{1/2}(S_R)}\right)
                 \le C_R h^{-2}\|\mathfrak c\|.}
 \tag{L.18}
\]
The exponent \(-2\) is sufficient and is not optimized. To
check that no semiclassical regularity is assumed here, put
\(U=e^{\phi/h}\Psi\) on that buffer. Equations (L.14)
give \(\|U\|=O(h)\|\mathfrak c\|\) and
\(\|\nabla U\|=O(h^{-1/2})\|\mathfrak c\|\).
The exact conjugated differential equation has bounded smooth
annular coefficients, except for the explicit \(h^{-2}V_4\).
After solving for \(\Delta U\), its largest term is
\(h^{-4}V_4U\), so
\(\|U\|_{H^2}\le C_Rh^{-3}\|\mathfrak c\|\)
on a smaller buffer. The Dirichlet \(H^{1/2}\) trace uses
the already controlled \(H^1(U)=O(h^{-1/2})\) norm;
the normal \(H^{1/2}\) trace uses \(hH^2(U)=O(h^{-2})\).
The identity
\(e^{\phi/h}h\partial_r\Psi=h\partial_rU-\phi'U\)
then gives (L.18). All Clifford dimensions are fixed in this estimate.

There is also an exact restriction on these two Cauchy entries.
Consider the actual physical Dirichlet operator on the full
ball \(B_R\). Estimate (L.10) makes
\(\mathscr H_h-z\) strictly positive there for the radii
chosen above. Given an admissible physical boundary trace
\(g\), form extension and the Dirichlet inverse therefore give
a unique interior solution. Define its semiclassical
Dirichlet-to-Neumann operator by
\[
 \Lambda_{h,R}(z)g=h\partial_r u_g|_{r=R}.
 \tag{L.19}
\]
Its form is defined on the physical trace space; elliptic
regularity defines the displayed conormal trace distribution.
Averaging an extension over the gauge group and projecting its
Spin(9) type preserves the ball and gives the required physical
extension. No artificial regular fast slice is imposed inside
the ball.

This Cauchy graph is positive. Set
\[
 \gamma_R^2=4j^2-2(E_*+C_FR)R^2>0,
 \qquad
 \beta_{h,R}=\sqrt{\gamma_R^2+35^2h^2}-35h.
 \tag{L.20}
\]
Then
\[
 \boxed{
 \langle g,\Lambda_{h,R}(z)g\rangle
   \ge\frac{\beta_{h,R}}R\|g\|_{L^2(S_R)}^2
   \ge\frac{\gamma_R}{2R}\|g\|^2
 }
 \tag{L.21}
\]
for sufficiently small \(h\), with the first pairing understood
as the boundary form pairing. It is real since \(z\) is real.

Here is a direct boundary proof. Put \(d=72\),
\(f(r,\omega)=r^{(d-1)/2}u(r,\omega)\). From (L.10),
\[
 2(\mathfrak q_{h,B_R}[u]-z\|u\|^2)
 \ge\int_0^R\left(h^2\|\partial_ru\|_{S^{71}}^2
               +\frac{\gamma_R^2}{r^2}
                        \|u\|_{S^{71}}^2\right)r^{d-1}\,dr.
 \tag{L.22}
\]
Changing to \(f\) adds the standard radial coefficient
\(h^2(d-1)(d-3)/(4r^2)\) and the boundary term
\(-h^2(d-1)\|g\|_{S_R}^2/(2R)\). Complete the square
\(\|h\partial_rf-\kappa f/r\|^2\), where
\[
 \kappa=\frac h2+
         \sqrt{\gamma_R^2+\frac{(d-2)^2h^2}{4}}.
\]
Its integrated boundary term leaves exactly
\(h\beta_{h,R}\|g\|_{S_R}^2/R\). The inner boundary term
vanishes by form closure; one can first use smooth physical
vectors and then take the limit. For the solution \(u_g\),
Green's identity identifies the left side of (L.22) with
\(h\langle g,\Lambda_{h,R}(z)g\rangle\), proving (L.21).

For the actual global eigenfield in (L.11), uniqueness now gives
\[
 \boxed{h\partial_r\Psi|_{r=R}
       =\Lambda_{h,R}(z)\,\Psi|_{r=R}.}
 \tag{L.23}
\]
Thus its inner Cauchy entries are on one fixed actual positive
graph. There is no independent singular solution that may be
added from the origin with the same boundary trace. The graph
contains every fast, pair, vacuum and Clifford component.
It is an inward regularity condition, not a physical outgoing
condition in a binary end.

## What the inner estimate still does not identify

Small fixed first-crest configurations lie in this barrier
ball. Thus (L.14), (L.18), and the actual graph (L.23) apply to
the same field on a neighborhood of those configurations.
Complete finite-column observations, with their compact phase
cutoffs applied after weighting, inherit polynomial bounds.
The finite-column weighted coordinate comparison of
[analytic low transport][analytic], (A.34)--(A.35), is the
appropriate endpoint comparison. No weighted unitary map on
arbitrary high-fast vectors is needed or asserted.

The phase nevertheless differs from the actual well-normalized
triangle phase by a finite action. On a fixed regular cone,
[uniform corner action][corner], (U.2)--(U.4), gives
\[
 S_T(u,v)=-j\log(uv)+C_*
               +\frac{E_0}{4j}(u^2+v^2)+O(r^3).
 \tag{L.24}
\]
Writing \(u=r\cos\theta\), \(v=r\sin\theta\), equations
(L.17) and (L.24) give
\[
 S_T-\phi=C_*-C_{R_0}
              -j\log(\sin\theta\cos\theta)+O(r^2).
 \tag{L.25}
\]
The logarithmic divergences cancel, but this fixed difference
is not \(O(h\log h^{-1})\). A bound in the \(\phi\) weight
therefore cannot be promoted to a polynomial bound in the
\(S_T\) weight by sending the crest radius toward zero.
It can still lose a fixed exponential factor. In particular
(L.14) has not identified the actual triangle coefficient with
the analytically well-normalized transport field.

Likewise, positivity of the complete interior Cauchy graph does
not make its projection to the triangle band equal to the
single decaying WKB root. Other retained boundary components
enter that projected graph coherently. Their elimination, and
the relation between the inner regular graph and the exterior
binary outgoing graph, remain necessary. These are the same
actual field data; replacing them by freely chosen lower-band
solutions would change the problem.

The new paid interface is the full physical inward exponential
bound with the exact leading corner logarithm, plus an actual
positive interior Cauchy graph. The fixed action difference and
the allowed lower-sheet data already visible on the explicit
comparison curve remain an obstruction to the requested relative
outgoing calculation.

[assembled]: assembled-escape.md
[boundary]: actual-low-boundary.md
[compact]: compact-core-concentration.md
[crest]: rotating-well-escape-crest.md
[analytic]: analytic-low-transport.md
[corner]: uniform-corner-action.md

[path]: forbidden-path.md

# Actual corner action

Date: 2026-11-28. This note determines the first three homogeneous
orders of the **actual** triangle Agmon action near the small-scale
corner, uniformly at bounded isosceles side ratio. In particular it
fixes the cubic term needed in the endpoint transport calculation.
An undetermined term proportional to \((v^2-u^2)^{3/2}\) is excluded
by a Hessian comparison for the actual minimizing graph, not by
assuming that a formal corner expansion is analytic.

No outgoing amplitude or endpoint determinant is computed here.
The small-scale crest family is used as an actual regular family
on which the triangle transport can be studied; its separated
\(P_4\) energies need not be those of the synchronized escaping
connector.

## Statement and normalization

Use the actual isosceles potential and kinetic metric from
[the forbidden path](forbidden-path.md):
\[
 U(u,v)=W(u,v)+\frac{j^2}{2u^2}+\frac{j^2}{2v^2},
 \quad W=\sqrt2u+\sqrt2d,\quad d=\sqrt{u^2+3v^2},
\]
\[
 j^2=\frac34,\quad E=\frac92,\quad
 \rho=\frac1{\sqrt2}.
\tag{A.1}
\]
Let \(S=S_T\) be the unique infinite-past minimizing action
constructed there. Its graph \(\eta=\nabla S\) satisfies
\[
 q'=\eta,\qquad \eta'=\nabla U,
 \qquad \frac12|\eta|^2=U-E.
\tag{A.2}
\]
The following estimates are uniform on any fixed cone
\[
 0<u\le v\le K u,\qquad u\longrightarrow0,
\tag{A.3}
\]
with finite \(K>1\). For the selected first crest,
\(K=\sqrt{8/3}\) suffices.

There is a constant \(C_0\), determined by the actual well action,
such that, with \(r=(u^2+v^2)^{1/2}\),
\[
\boxed{
\begin{split}
 S(u,v)={}&-j\log(uv)+C_0
   +\frac{E}{4j}(u^2+v^2)\\
 &-\frac{\sqrt2}{3j}u^3
   -\frac{\sqrt2}{12j}(u^2+3v^2)^{3/2}
   +O(r^4).
\end{split}}
\tag{A.4}
\]
The gradient of the displayed remainder is \(O(r^3)\).
The proof below also gives an exact differential identity and
uniform bounds before any asymptotic expansion is taken.

## The actual contracting trajectory

Every endpoint in (A.3) with sufficiently small \(v\) has an
ordered trajectory \(u(s)\le v(s)\). The sorting and maximum
principles proved in the path note give
\[
 v(s)\le\rho.
\tag{A.5}
\]
For a nonisotropic endpoint the ordering is strict at every finite
time. Thus \(u<\rho\), and
\(u''=W_u-j^2/u^3<0\), since \(W_u\le3/\sqrt2\).
Its past velocity tends to zero, so \(u'<0\).

The other coordinate also decreases throughout the actual trajectory
when the endpoint is sufficiently small. To prove this, let
\(v=\varphi(u)\) be the unique solution of \(U_v(u,v)=0\).
The strict inequalities \(U_{vv}>0\), \(U_{vu}<0\) give
\[
 \varphi'(u)>0,\qquad
 \varphi(0)=v_0:=\left(\frac{j^2}{\sqrt6}\right)^{1/3}.
\tag{A.6}
\]
Near the well, (A.5) selects the contracting breathing sign. The
pure strong-anisotropy germ would instead have \(v>\rho\), so
it is excluded for these endpoints. Hence \(v'<0\) initially.
If \(v'\) first became zero, it would do so at
\(v\ge\varphi(u)\). Since \(u'<0\) and \(\varphi'>0\), the
difference \(v-\varphi(u)\) then increases as soon as \(v'\ge0\).
Consequently \(v''>0\) and \(v'>0\) persist. Such a trajectory
cannot end at \(v<v_0\). The tangential case \(v''=0\) at this
first zero is also impossible: there
\(v'''=U_{vu}u'>0\), contradicting a preceding negative velocity.
Therefore
\[
 u'<0,\qquad v'<0
\tag{A.7}
\]
on every trajectory under consideration.

The ratio is monotone in the opposite direction. Put
\(t=v/u\), \(h=\sqrt{1+3t^2}\), and
\(L=uv'-vu'\). Direct differentiation gives
\[
 L'=(t^2-1)\left[
   \frac{j^2}{u^2}\frac{t^2+1}{t^3}
   -\frac{3\sqrt2u t}{h(h+2)}\right]>0
 \quad(t>1).
\tag{A.8}
\]
For the sign, use
\((t^2+1)h(h+2)>3t^4\) and
\(u^3\le\rho^3<j^2/\sqrt2\).
Since \(L\to0\) at the well, \(t'=L/u^2>0\).
In particular a trajectory ending in (A.3) stays within
\(1\le v/u\le K\) throughout its contracting part.

## Uniform separated-energy bounds

Define the actual two separated quantities on the triangle graph by
\[
 e_u=\frac{j^2}{2u^2}-\frac{\eta_u^2}{2},\qquad
 e_v=\frac{j^2}{2v^2}-\frac{\eta_v^2}{2}.
\tag{A.9}
\]
They are not separately conserved on the triangle branch. Along
the monotone trajectory they obey the exact identities
\[
 \frac{de_u}{du}=-W_u,\qquad
 \frac{de_v}{dv}=-W_v,
 \qquad e_u+e_v=E-W.
\tag{A.10}
\]
At the well each equals \(3/4\), while on \(u\le v\),
\[
 \sqrt2\le W_u\le\frac3{\sqrt2},\qquad
 \frac3{\sqrt2}\le W_v<\sqrt6.
\]
Integration, with both coordinates decreasing from \(\rho\), gives
the uniform bounds
\[
 \frac34\le e_u\le\frac94,\qquad
 \frac34\le e_v\le\frac34+\sqrt3.
\tag{A.11}
\]
Thus, in a sufficiently small fixed corner,
\[
 \eta_i=-\frac{\sqrt{j^2-2e_iq_i^2}}{q_i},\qquad
 0\le\eta_i+\frac j{q_i}\le Cq_i,
 \quad(q_u,q_v)=(u,v).
\tag{A.12}
\]
This pays the leading inward branch uniformly; its sign is not
selected independently at the corner.

## A bounded Hessian after removing the logarithm

Let
\[
 H=\nabla^2S,\qquad
 H_c=\operatorname{diag}(j/u^2,j/v^2),\qquad
 Q=H-H_c=\nabla^2\mathcal R,
 \quad\mathcal R=S+j\log(uv).
\tag{A.13}
\]
Differentiating the actual eikonal identity along its gradient
flow gives \(H'+H^2=\nabla^2U\). Consequently
\[
 Q'+H_cQ+QH_c+Q^2=\mathscr R,
\]
\[
 \mathscr R=\nabla^2W+
  \operatorname{diag}\left(
    \frac{2j(\eta_u+j/u)}{u^3},
    \frac{2j(\eta_v+j/v)}{v^3}\right)\ge0.
\tag{A.14}
\]
The perimeter \(W\) is convex, and the diagonal terms are positive
by (A.11)--(A.12). At the well, the two eigenvalues of \(Q\) are
\(3-\sqrt3\) and \(\nu-\sqrt3\), with \(\nu^2=21/2\),
both positive. Matrix Riccati comparison therefore gives \(Q\ge0\)
along every contracting trajectory. At a hypothetical first zero
eigenvector, the terms containing \(Q\) vanish in its quadratic
form, while the source in (A.14) is positive.

There is also a uniform upper bound. Fix a sufficiently small
section \(u=r_0\). By (A.8), its relevant endpoints satisfy
\(r_0\le v\le Kr_0\), a compact regular set on which the actual
analytic Hessian is bounded. In the remaining corner,
\(\nabla^2W=O(u^{-1})\), and (A.12) gives
\[
 \mathscr R\le C_1u^{-2}I,\qquad
 H_c\ge\frac{j}{K^2u^2}I.
\]
Choose a fixed sufficiently large \(C\), including the bound on
the entry section, so that
\(\mathscr R\le2CH_c+C^2I\). The constant matrix \(CI\) is then
a supersolution of (A.14). At a first eigenvector of \(Q\) with
eigenvalue \(C\), the Riccati equation gives a nonpositive outward
derivative. The standard strict-barrier perturbation, or a slightly
larger \(C\), proves
\[
 \boxed{0\le\nabla^2\mathcal R\le CI}
\tag{A.15}
\]
uniformly in (A.3). Every point in that cone is covered by the
same argument, so (A.15) is a bound on the actual graph, not only
on one selected characteristic.

This step excludes the alternative singular angular Hessian that
a formal corner Hamilton--Jacobi equation alone would allow.
It is also independent of a hypothetical uniformly analytic
expansion at the corner itself.

## Squared-radius difference and the exact cubic coefficient

Put
\[
 D=v^2-u^2,\qquad \delta e=e_v-e_u.
\tag{A.16}
\]
On the breathing line the two components of \(\nabla\mathcal R\)
are equal. Equation (A.15), applied between \((u,u)\) and \((u,v)\),
therefore bounds their difference by \(C(v-u)\).
Since \(\mathcal R_i=O(q_i)\), the exact relation
\[
 e_i=\frac{j\mathcal R_i}{q_i}-\frac12\mathcal R_i^2
\]
gives
\[
 |\delta e|\le C\frac D{u^2}.
\tag{A.17}
\]
Let \(A_u=\sqrt{j^2-2e_uu^2}\),
\(A_v=\sqrt{j^2-2e_vv^2}\). Using \(u\) as the monotone
trajectory parameter, direct differentiation gives
\[
 \frac{dD}{du}
 =-\frac{4u(e_vD+\delta e\,u^2)}{A_u(A_u+A_v)}.
\tag{A.18}
\]
The denominator is bounded below by a positive constant in the
fixed corner. Equations (A.11), (A.17) imply
\[
 \left|\frac{dD}{du}\right|\le CuD.
\tag{A.19}
\]
For a trajectory whose endpoint is \((u_e,v_e)\), Gronwall's
inequality now gives
\[
 e^{-Cr_0^2/2}D_e\le D(u)\le e^{Cr_0^2/2}D_e,
 \qquad u_e\le u\le r_0.
\tag{A.20}
\]
Thus the squared-radius difference at a fixed outer section is
\(O(D_e)\), not merely \(O(\sqrt{D_e})\). In particular the
actual small-corner trajectories tend to the breathing trajectory
at every fixed regular section.

The needed coefficient can now be calculated without assuming an
asymptotic series. From (A.10), and
\(v_u=(u/v)(A_v/A_u)\), one obtains exactly
\[
 \boxed{
 \frac d{du}\left[\delta e+\frac{d-2u}{\sqrt2}\right]
       =-\frac3{2\sqrt2d}\frac{dD}{du}.
 }
\tag{A.21}
\]
For example \(D_u=2u(A_v/A_u-1)\); inserting this in the
derivative of \(d=\sqrt{4u^2+3D}\) verifies every term in
(A.21).

At the fixed section \(u=r_0\), the bracket in (A.21) is
\(O(D_e)\) by (A.17), (A.20), and
\(d-2u=3D/(d+2u)\). Its derivative has magnitude at most
\(CD(u)\), by (A.19) and \(d\ge2u\). Integrating to the
actual endpoint therefore proves the uniform estimate
\[
 \boxed{\delta e=-\frac{d-2u}{\sqrt2}+O(D).}
\tag{A.22}
\]
Using the exact sum in (A.10) gives
\[
\boxed{
\begin{aligned}
 e_u&=\frac E2-\sqrt2u-\frac{\sqrt2}{4}d+O(D),\\
 e_v&=\frac E2-\frac{3\sqrt2}{4}d+O(D).
\end{aligned}}
\tag{A.23}
\]
In particular both actual energies tend to \(E/2=9/4\).

Expanding the already selected negative square roots in (A.12)
now yields
\[
\begin{aligned}
 \eta_u={}&-\frac j u+\frac{E}{2j}u
       -\frac{\sqrt2}{j}u^2-\frac{\sqrt2}{4j}ud+O(r^3),\\
 \eta_v={}&-\frac j v+\frac{E}{2j}v
       -\frac{3\sqrt2}{4j}vd+O(r^3).
\end{aligned}
\tag{A.24}
\]
These are precisely the gradients of the terms displayed in (A.4).
Equation (A.12) first shows that \(\mathcal R\) has a common finite
corner limit, by comparison with the breathing line. Integration of
(A.24) along any fixed-ratio radial segment then proves (A.4),
including its uniform gradient remainder.

A term \(K D^{3/2}\) in the cubic action would contribute
\(6jK\sqrt D\) to the left side of (A.22). Its proved \(O(D)\)
bound forces \(K=0\). No interchange of a nonuniform analytic
corner limit has been used.

## The forcing used by the endpoint transport

Define the finite correction to the singular angular rate by
\[
 \kappa_u=\frac{\eta_u+j/u}{u},\qquad
 \kappa_v=\frac{\eta_v+j/v}{v}.
\]
The actual graph now gives
\[
 \boxed{\kappa_v-\kappa_u
 =-\frac{d-2u}{\sqrt2j}+O(r^2).}
\tag{A.25}
\]
On the selected first crest,
\(u=c/\sqrt2\), \(v=2c/\sqrt3\), and \(d=3u\), so
\[
 \kappa_v-\kappa_u=-\frac{c}{2j}+O(c^2).
\tag{A.26}
\]
This is a rigorously determined next forcing coefficient for the
actual corner transport. It is not yet a statement that the resulting
terminal external product is nonzero: the angular and Yukawa transfer,
its inherited normalization, and every term of the same order must
still be combined in that matrix calculation.

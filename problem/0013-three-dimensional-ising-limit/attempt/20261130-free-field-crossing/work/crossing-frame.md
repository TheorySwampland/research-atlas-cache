# A concrete crossing frame and a conditional coercive moment constraint

## Result

The symmetric reflected four-point geometry cannot lie inside the earlier
small-radius domain of the globally bounded Gaussian multiplication map:
its insertion radius is \(r_*=\sqrt2-1>1/3\). This obstruction has an exact
channel-map formula and is not removed by unequal damping of the two
Gaussian input legs.

The relevant local prepared-state subspace admits a different extension.
Radial dilation identifies its exponentially weighted Gram with the Gram
at a larger insertion radius. This is valid up to the actual radial OPE
boundary \(R=1\), so it covers the crossing fixed point. At that point,
the first differentiated crossing equation is already an explicit energy
moment identity. Combined with a stated nonvacuum support input
\(g>\sqrt2\delta\), it makes the scalar atom objective bounded and gives
an interval-atom bound. Crossing at a second radius then bounds the larger
Gram needed for a uniform tail completion.

The support assumption is substantive. Unitarity alone supplies no such
gap for a general physical scalar of dimension \(\delta\ge1/2\).
The following is a concrete conditional relaxation and a free-field
calibration, not a new Ising spectral exclusion.

## Exact channel geometry

Take four distinct points on a unit axis \(e\), ordered as

\[
X(r)=(-r,r,r^{-1},-r^{-1})e,\qquad 0<r<1.
\]

Here \(r\) is the actual insertion radius of each ket and reflected bra
preparation. For the \((12)|(34)\) channel, define

\[
u=\frac{x_{12}^2x_{34}^2}{x_{13}^2x_{24}^2}=z^2,
\qquad
v=\frac{x_{14}^2x_{23}^2}{x_{13}^2x_{24}^2}=(1-z)^2.
\]

A direct distance calculation gives

\[
z(r)=\frac{4r^2}{(1+r^2)^2},\qquad
\rho(z)=\frac{z}{(1+\sqrt{1-z})^2}=r^2.
\tag{1}
\]

Thus the usual radial cross-ratio variable is \(\rho=r^2\), not \(r\).
The balanced reflected pair geometry uses one square root of the usual
radial variable on each side of the Gram pairing.

The crossed channel \(z\mapsto1-z\), associated here with swapping slots
2 and 4, has radius

\[
\boxed{T(r)=\frac{1-r}{1+r},\qquad T(T(r))=r,\qquad
z(T(r))=1-z(r).}
\tag{2}
\]

Its unique positive fixed point is

\[
r_*=\sqrt2-1,\qquad \rho_*=3-2\sqrt2,\qquad z_*=1/2.
\tag{3}
\]

In particular \(r<1/3\) implies \(T(r)>1/2\): the two crossed balanced
channels cannot both use the previous \(r<1/3\) sewing-derived local
preparation estimate.

This has a complex Euclidean analogue. In the two convergent radial
charts, let \(w=\sqrt{\rho(z)}\) with the compatible branch. Then
\(\sqrt{\rho(1-z)}=(1-w)/(1+w)\), up to an irrelevant sign. Therefore

\[
\left|\sqrt{\rho(1-z)}\right|
\ge\frac{1-|w|}{1+|w|}.
\]

Consequently

\[
\max\{|\sqrt{\rho(z)}|,|\sqrt{\rho(1-z)}|\}\ge\sqrt2-1,
\tag{4}
\]

with equality at the real crossing point. This statement concerns the
canonical balanced radial charts; it does not assume a new theorem about
arbitrary noncentered preparation maps.

## Why unequal global damping does not repair this frame

For one Gaussian mode, take unequal Ornstein–Uhlenbeck factors and define
\(B_{\alpha,\gamma}(f\otimes g)=(\alpha^Nf)(\gamma^Ng)\).
Put \(t=\alpha^2\), \(u=\gamma^2\). The output kernel of
\(B_{\alpha,\gamma}B_{\alpha,\gamma}^*\) is \(k_t(x,y)k_u(x,y)\).
After conjugation to Lebesgue measure, its exponent is
\(-a(x^2+y^2)+bxy\), with

\[
a=\frac14+\frac{t^2}{2(1-t^2)}+\frac{u^2}{2(1-u^2)},\qquad
b=\frac{t}{1-t^2}+\frac{u}{1-u^2}.
\]

Thus

\[
2a-b=\frac{1-t-u-3tu}{2(1+t)(1+u)},
\]

and the exact boundedness criterion is \(t+u+3tu\le1\). Strict
inequality gives a compact Gaussian integral operator; equality gives a
bounded convolution, and the opposite sign gives unbounded translated
quadratic forms.

In the physical free field, the zero-mode values for input dampings
\(e^{-\tau_1D}\), \(e^{-\tau_2D}\) are \(t=e^{-\tau_1}\),
\(u=e^{-\tau_2}\). Preparing the two local insertion wavefunctions at
balanced radius \(r\) requires \(e^{\tau_i}r<1\), hence \(t>r\) and
\(u>r\). Boundedness would therefore require

\[
1\ge t+u+3tu>2r+3r^2.
\]

This is possible only for \(r<1/3\). The failure at the symmetric
crossing frame therefore persists for unequal input damping within this
global multiplication construction. The local dilation construction
below changes the controlled domain to the actual prepared-state span;
it does not assert that the global multiplication map becomes bounded.

## A finite conformal map, including its jet

Let \(S\) be a transverse reflection with \(Se=e\), \(S^2=I\), and
\(\det S=-1\). The conformal transformation

\[
\boxed{F(X)=e+\frac{2S(X-e)}{|X-e|^2}}
\tag{5}
\]

is a proper conformal involution. It is the composition of a translation,
inversion, transverse reflection, dilation and translation. Its local
scale and Jacobian are

\[
\Omega(X)=\frac2{|X-e|^2},\qquad
DF(X)=\Omega(X)S\bigl[I-2\widehat{(X-e)}\widehat{(X-e)}^{\mathsf T}\bigr].
\tag{6}
\]

On the axis, \(F(se)=(s+1)(s-1)^{-1}e\). Hence

\[
(F(X_1),F(X_4),F(X_3),F(X_2))=X(T(r)).
\tag{7}
\]

At \(r=r_*\), the map fixes slots 1 and 3 and exchanges slots 2 and 4.
Its four scales are

\[
(\Omega_1,\Omega_2,\Omega_3,\Omega_4)
=(1,r_*^{-2},1,r_*^2).
\tag{8}
\]

For scalar fields with dimensions \(\Delta_i\), finite covariance reads

\[
\mathcal F_{a_1a_2a_3a_4}(X_1,\ldots,X_4)
=\prod_i\Omega(X_i)^{\Delta_i}
\mathcal F_{a_1a_2a_3a_4}(F(X_1),\ldots,F(X_4)).
\tag{9}
\]

Differentiate (9) in all insertion coordinates through the retained
order, then permute slots 2 and 4. This is an explicit finite triangular
linear map on the raw jet arrays. Every coefficient is determined by
(5)–(6), the external dimensions and the base configuration. Applying
it twice gives the identity, including the external factors. At the
fixed frame, the crossing condition is therefore a linear involution
constraint \(J=CJ\), which can be parameterized by \((I+C)/2\).
Local Ward equations alone do not provide this finite frame relation.

For the mixed labels \(aabb\), equation (9) specializes at the fixed
frame to

\[
\mathcal F_{aabb}(X(r_*))
=r_*^{2(\Delta_b-\Delta_a)}
\mathcal F_{abba}(X(r_*)).
\tag{10}
\]

The crossed channel consists of the ordered mixed pairs \(ab\) and
\(ba\). For Ising labels \(a=\sigma,b=\epsilon\), it is the odd sector.
An actual mixed crossing relaxation must retain positivity for those
pair states as well as the even \(aa,bb\) Gram.

## A small scalar four-jet parameterization

For four identical scalars of dimension \(\delta\), write the standard
reduced correlator

\[
\mathcal F(X_i)=(x_{12}^2x_{34}^2)^{-\delta}G(u,v).
\]

Crossing is \(v^\delta G(u,v)=u^\delta G(v,u)\). Define

\[
h(u,v)=u^{-\delta}G(u,v),\qquad h(u,v)=h(v,u).
\]

Then the raw correlator has the particularly convenient form

\[
\mathcal F(X_i)=(x_{13}^2x_{24}^2)^{-\delta}h(u,v).
\tag{11}
\]

At \(u=v=1/4\), introduce
\(p=(u+v-1/2)/2\), \(m=(u-v)/2\). A four-jet satisfying this crossing
relation is parameterized by the nine coefficients of

\[
\boxed{h(p,m)=\sum_{i+2j\le4} h_{i,2j}p^im^{2j}+O((|p|+|m|)^5).}
\tag{12}
\]

There are five coefficients with \(j=0\), three with \(j=1\), and one
with \(j=2\). Other permutation-orbit jets are transported by their known
cross-ratio maps and external prefactors. This gives a much smaller
scalar starting point than treating all 1,820 raw coordinate derivatives
of twelve variables through order four as independent.

Substitute (11) into the radial Gram formula and apply the full Ward
operators before restricting. Every first-level \((1,D,Q,J^2)\) Gram
entry is affine in these nine coefficients. Global extension of these
jets to a full correlator remains an additional condition; this is a
finite outer relaxation. In particular, a finite jet does not itself
impose the asymptotic OPE identity coefficient at \(u=0\).

## The first selfdual energy moment

Let

\[
K(r)=\langle\Psi_\delta(r),\Psi_\delta(r)\rangle,
\qquad G(r)=1+K(r).
\]

The normalization of the existing antipodal pair states makes this
\(G(r)\) exactly the standard reduced correlator at
\((u,v)=(z(r)^2,(1-z(r))^2)\). Equations (7)–(9) give

\[
\boxed{G(r)=P_\delta(r)G(T(r)),\qquad
P_\delta(r)=\left(\frac{2r}{1-r^2}\right)^{4\delta}.}
\tag{13}
\]

At \(r_*\), \(P_\delta=1\), \(T'=-1\), and
\(r_*\partial_r\log P_\delta=4\sqrt2\delta\). Differentiating once
therefore gives

\[
r_*G'(r_*)=2\sqrt2\delta G(r_*).
\]

The normalized state obeys \(D\Psi(r)=r\partial_r\Psi(r)\).
Differentiating its norm changes both sides, so
\(rK'(r)=2\langle\Psi,D\Psi\rangle\). Thus the exact moment identity is

\[
\boxed{m_1=a(1+m_0),\qquad a=\sqrt2\delta,\qquad
\int(E-a)\,d\mu_{r_*}(E)=a.}
\tag{14}
\]

Here \(m_0=K(r_*)\), \(m_1=\langle\Psi,D\Psi\rangle\), and the
spectral measure is vacuum-subtracted. The factor of two from the two
radial legs is essential.

For the ordinary free \(\phi\) column, \(\delta=1/2\),
\(m_0=3/2\), \(m_1=5\sqrt2/4\), and (14) holds exactly. For the free
\(\epsilon\) column, \(\delta=1\), \(m_0=37/4\),
\(m_1=41\sqrt2/4\). These provide exact checks at the crossing frame,
separate from the previous \(r=1/2\) Ward check.

For mixed even pair columns \(a,b\), let
\(E_{ab}(r)=1+K_{aa,bb}(r)\), and let \(O_{ba}(r)\) be the full
norm of the ordered mixed pair \(ba\); when \(a\ne b\), it has no vacuum
component. The precise mixed relation is

\[
E_{ab}(r)=\left(\frac{2r}{1-r^2}\right)^{2(\Delta_a+\Delta_b)}
O_{ba}(T(r)).
\tag{15}
\]

At \(r_*\), this gives \(E_{ab}=O_{ba}\), and the first moments obey

\[
m^{\mathrm{even}}_{1,ab}+m^{\mathrm{odd}}_{1,ba}
=\sqrt2(\Delta_a+\Delta_b)E_{ab}.
\tag{16}
\]

For free \(\phi,\epsilon\), the values are \(E_{\phi\epsilon}=4\),
\(m^{\mathrm{even}}_{1,\phi\epsilon}=5\sqrt2/2\), and
\(m^{\mathrm{odd}}_{1,\epsilon\phi}=7\sqrt2/2\). Thus the crossed
odd positivity is part of a literal finite mixed system, not merely a
label permutation of the even primary matrix.

## Conditional coercivity and interval mass

Assume that the actual vacuum-subtracted pair measure is supported on
\([g,\infty)\), with

\[
\boxed{g>a=\sqrt2\delta.}
\tag{17}
\]

This is an additional support input, not a consequence of the Ward
identities or of finite Gram positivity. At the first moment level it is
implemented by the localizer \(m_1-gm_0\ge0\). Together with (14),

\[
\boxed{0\le m_0\le\frac{a}{g-a}.}
\tag{18}
\]

Consequently the first-level scalar atom objective is genuinely bounded.
For any joint spin-two primary interval \(I\subseteq[\Delta_-,\infty)\)
with \(\Delta_->a\), its total prepared-state mass satisfies

\[
\boxed{\mu\{E\in I,Q=0,J^2=6\}
\le\frac{a}{\Delta_--a}.}
\tag{19}
\]

Indeed the integrand in (14) is nonnegative on the remaining support,
and is at least \(\Delta_--a\) on the stated atom set. The same argument
bounds a single atom, and can subtract any already fixed positive
contribution to (14). This is a finite upper bound, not an absence or gap
certificate.

If lower states below \(a\) are present but their total weighted deficit
is bounded by \(B\), namely
\(\int_{E<a}(a-E)d\mu\le B\), the right side of (19) becomes
\((a+B)/(\Delta_--a)\). Without either (17) or a bound of this type,
the first sum rule alone does not bound a positive high-energy mass.

For free \(\phi\), the actual pair gap is \(g=1\), so (18) gives
\(m_0\le1+\sqrt2\), compared with the exact \(3/2\). For a general
unitary scalar \(\delta\ge1/2\), the scalar unitarity bound only gives
\(g\ge1/2\), which does not imply (17). In particular, the free
\(\epsilon\) pair has gap one while \(a=\sqrt2\), so this simple
coercivity argument cannot be applied to that column. An interacting
Ising application must state and justify the support data it uses.

## A two-radius support constraint and a uniform larger Gram

Normalized pair states obey the exact radial semigroup relation

\[
\Psi_a(r)=e^{-sD}\Psi_a(R),\qquad s=\log(R/r),\quad 0<r<R<1.
\tag{20}
\]

For a finite family whose nonvacuum support lies in \([g,\infty)\), this
implies the matrix inequality

\[
\boxed{K(r)\preceq(r/R)^{2g}K(R).}
\tag{21}
\]

For no quantitative gap beyond positivity, one can use \(g=0\).
A finite-dimensional relaxation can impose (21) directly as a linear
matrix inequality in its retained Gram variables. Its validity follows
from the common positive spectral measure; it is not an inference from
unrelated PSD matrices at the two radii.

The dilation relation also gives an exact weighted moment:

\[
\int e^{\beta E}\,dM_r(E)=K(R),\qquad
\beta=2\log(R/r).
\tag{22}
\]

Thus the larger Gram may remain an unknown variable in a valid positive
tail completion. A universal numerical bound on it is not needed merely
to define an outer relaxation. Such a bound is needed if the objective
is to be proved bounded by this route.

Under the scalar support condition (17), crossing supplies one. Let
\(R>r_*\), so \(T(R)<r_*\). Combining (13), (18), and (21) yields

\[
\boxed{K(R)\le
P_\delta(R)\left[1+
\left(\frac{T(R)}{r_*}\right)^{2g}\frac{a}{g-a}\right]-1.}
\tag{23}
\]

This is a bound uniform over every actual candidate satisfying the
stated dimensions, crossing and support condition. It does not insert
known free correlator values as assumptions on unknown interacting data.

The particularly simple choice

\[
R=1/\sqrt2,\qquad T(R)=r_*^2,
\qquad \beta=\log\frac{3+2\sqrt2}{2}>1
\]

gives

\[
\boxed{K(R)\le C_{\delta,g}:=
2^{6\delta}\left[1+r_*^{2g}\frac{\sqrt2\delta}{g-\sqrt2\delta}\right]-1.}
\tag{24}
\]

For free \(\phi\)'s dimensions and gap, \(C_{1/2,1}=8\sqrt2-1\),
whereas the exact free value is \(80/9\).

Using the already proved \(\sum_{p\in\{1,D,Q,J^2\}}p^2\le12(1+D)^4\),
(22) gives the scalar primary-moment completion

\[
\boxed{0\preceq H-H_L\preceq
12C_{\delta,g}(L+1)^4(6-4\sqrt2)^L I_4,\qquad L\ge3.}
\tag{25}
\]

The same formula with \(I_4\otimes K(R)\) in place of
\(C_{\delta,g}I_4\) is the general mixed, candidate-dependent bound.
It is linear in the larger Gram variable. A bound for one diagonal
column does not automatically bound the other diagonal of a mixed matrix.

## A concrete retained configuration list

A finite starting system can retain the following data:

1. At \(X(r_*)\), retain four-jets for \(aaaa\), \(bbbb\), and all
   permutations of \(aabb\). Impose the explicit involution (9), Ward
   identities, the even \(8\times8\) primary Gram, and the odd ordered-pair
   Gram. Add the primary atom variable at the selected dimension or a
   suitable interval moment extension.
2. Retain the same label orbit at \(X(R)\) and \(X(s)\), with
   \(R=1/\sqrt2\), \(s=r_*^2=T(R)\). Equation (9) transports the two
   finite frame jets exactly; at minimum their zeroth Gram variables
   are needed for the tail completion and the scalar coercivity estimate.
3. Add the justified support localizer and the two-radius matrix
   inequalities relating \(s,r_*,R\). For a scalar column satisfying
   (17), equations (18) and (24) give explicit bounds on its Gram variables.

This list is closed under the chosen crossing involution: it fixes
\(r_*\) and interchanges \(R,s\). Full raw label permutations are finite
and do not require an infinite orbit. If cross-radius Gram blocks between
all preparations are also retained, the balanced effective radii are
\(\sqrt{r_i r_j}\); add their crossed partners \(T(\sqrt{r_i r_j})\)
and use the same map. The list remains finite.

For ordered mixed pairs, the normalized special conformal operator has
an external-dimension difference term. With
\(\Psi_{ab}(x,y)=(2|y|)^{\Delta_a+\Delta_b}
O_a(x+y)O_b(x-y)\Omega\), the correct formula is

\[
\mathcal K_\mu^{ab}
=A_{\mu\nu}\partial_{x_\nu}+B_{\mu\nu}\partial_{y_\nu}
+2(\Delta_a-\Delta_b)y_\mu.
\tag{26}
\]

Its one-action antipodal primary penalty is therefore

\[
\mathcal Q_0^{ab}
=2(y\cdot\partial_x)^2-|y|^2\Delta_x
+2(\Delta_a-\Delta_b)y\cdot\partial_x.
\]

Keeping only the odd zeroth Gram does not need this extra operator; using
odd primary moments does. The same off-slice composition rule remains
necessary for higher powers.

## Source and check

The standard radial variable and its conformal-block interpretation are
discussed by Matthijs Hogervorst and Slava Rychkov, *Radial Coordinates for
Conformal Blocks*, [arXiv:1303.1111](https://arxiv.org/abs/1303.1111).
The frame map, normalization factors, first-moment identities and
conditional bounds here are derived explicitly. The first differentiated
crossing sum rule is a standard bootstrap mechanism in this normalization,
not a claim of a new abstract bootstrap theorem.

An accompanying exact symbolic check verifies the radius involution,
finite-map Jacobian, fixed-point scale factors, free scalar and mixed
moment identities, and the algebraic constants. The local dilation/tail
proof is developed separately in the direct radial-tail note.

The exact check is [verify_crossing_frame.py](../script/verify_crossing_frame.py),
with recorded output [crossing-frame-verification.json](../output/crossing-frame-verification.json).

# An explicit four-variable crossing relaxation

## Result and convention

At the crossing radius $r_*=\sqrt2-1$, the first primary-sensitive Gram
matrix can be written using only four real variables. This is an actual
finite matrix, rather than an unspecified list of raw coordinate jets.
Its elementary gap-backed atom optimization has an exact supremum,
proved without a numerical solver. The optimizing sequence sends higher
moments to infinity, explaining why this small cone alone does not
resolve the free forbidden atom.

The [external-null constraint](external-null.md) supplies additional
four-point information: in the ordinary free scalar it makes the same
$\phi\phi$-coupled spin-two atom vanish exactly. The two statements use
different explicitly listed constraints.

Let $\delta$ be the fixed external scalar dimension. Use

\[
c_*=-3+\frac{9\sqrt2}{4}>0,\qquad
\mathcal R=Q-c_*D,
\qquad p=(1,D,\mathcal R,J^2).
\]

Write

\[
M=\|\Psi\|^2,\quad
Y=\langle\Psi,J^2\Psi\rangle,\quad
Z=\langle\Psi,D^2\Psi\rangle,\quad
T=\langle\Psi,(J^2)^2\Psi\rangle,\qquad n=\delta(M+1).
\]

The fixed external dimension makes every entry of the following matrix
affine in $(M,Y,Z,T)$:

\[
\boxed{
H=\begin{pmatrix}
M&\sqrt2 n&0&Y\\
\sqrt2 n&Z&3\sqrt2 n/8&B\\
0&3\sqrt2 n/8&15n/16+Y/2+3Z/4&3n/2+Y/2\\
Y&B&3n/2+Y/2&T
\end{pmatrix},
\quad
B=\sqrt2\left[\frac Z2+\left(\delta+\frac12\right)Y
-\left(\delta-\frac14\right)n\right].}
\tag{1}
\]

Every actual identical-scalar CFT preparation at this geometry produces
this matrix. It incorporates the first two orders of the reduced
crossing identity and the full off-slice Ward action. The variable $T$
is a fourth-order differential moment; it is not a second independent
spin quantum number.

For a spin-two primary at $\Delta_*$, the evaluation vector is

\[
v_*=(1,\Delta_*,-c_*\Delta_*,6)^{\mathsf T}.
\]

The literal small SDP studied below imposes

\[
H-wv_*v_*^{\mathsf T}\succeq0,\qquad w\ge0,
\]

\[
\boxed{\sqrt2 n-gM-(\Delta_*-g)w\ge0.}\tag{2}
\]

The last inequality is the **residual** $D-g$ localizer, after removal of
the target atom. A localizer on the total moment matrix alone would not
supply that support condition for the residual. Assume here
$g>\sqrt2\delta$ and $\Delta_*\ge\max\{g,3\}$; the gap is a declared
channel input. Scalar representation localizers may be added as listed
below. Higher matrix localizers and the external-null Gram are separate
strengthenings, not implicit in (1)–(2).

## Derivation from a reduced jet

For the standard reduced four-point function, $K=G(U,V)-1$ at arbitrary
normalized identical-pair configurations: the pair normalization exactly
cancels the two-point prefactor and radial inversion factors.
At the symmetric configuration, $U=V=1/4$.
Crossing gives

\[
G_U=4\delta G_0+G_V,\qquad
G_{UU}=16\delta(\delta-1)G_0+8\delta G_V+G_{VV}.
\tag{3}
\]

The six reduced jets through order two therefore leave four independent
variables. The invertible change to the physical variables above is

\[
M=G_0-1,\qquad Y=-\delta G_0-G_V,
\]

\[
Z=\frac{8\delta^2G_0-2\delta G_0-G_{UV}
 +(4\delta+2)G_V+G_{VV}}4,
\]

\[
T=\frac{8\delta^2G_0-4\delta G_0+3G_{UV}
 +(4\delta+10)G_V+5G_{VV}}4.
\tag{4}
\]

Using the midpoint calculation below and then changing the probe from
$Q$ to $\mathcal R$ gives (1). These reduced two-jets are sufficient for
this particular first Gram, even though it uses up to four **coordinate**
derivatives. A general four-coordinate-jet system also has higher
reduced jets; the nine-coefficient crossing parameterization in
[crossing-frame.md](crossing-frame.md) retains them.

As a useful independent identity, on any collinear diagonal radius,

\[
\langle\Psi,Q\Psi\rangle
=\frac{6q^2}{1-q^2}\langle\Psi,D\Psi\rangle,
\qquad q=r^2.
\]

At $q=3-2\sqrt2$, this coefficient equals $c_*$. Hence the
$(1,\mathcal R)$ entry of (1) vanishes; this is an expectation identity,
not an assertion that $\mathcal R\Psi=0$.

## Midpoint operator

Let $a=1+q^2+2qc$, $z=1+q^2-2qc$, and use reduced cross-ratios
$U=16q^2/a^2$, $V=z^2/a^2$. The normalized pair Gram is $G(U,V)-1$.
At zero ket midpoint, the first midpoint derivatives of both cross-ratios
vanish. Therefore the primary penalty acts as

\[
QG=(Q U)G_U+(Q V)G_V,
\]

with

\[
QU=\frac{4q^2 U[4(q+c)^2-a]}{a^2},
\]

\[
QV=4q^2\left[\frac{z-4(q-c)^2}{a^2}
 +\frac{z^2[4(q+c)^2-a]}{a^4}\right].
\]

These formulas agree with [verify_crossing_jet.py](../script/verify_crossing_jet.py). To check the first,
write the denominator as
$(a+|u|^2x^2)^2-4[(|u|^2y+u)\cdot x]^2$.
The Hessian of its inverse, contracted with
$2yy^T-|y|^2I$, gives precisely the displayed $QU$. Applying the same
calculation to the numerator gives $QV$.

For two independent midpoint variables $b,k$, every first derivative of
$U,V$ vanishes at the antipodal configuration. The fourth chain rule is
therefore exactly

\[
\partial_b^2\partial_k^2 G
=\sum_i G_i U_{i,bbkk}
 +\sum_{ij}G_{ij}
 (U_{i,bb}U_{j,kk}+2U_{i,bk}U_{j,bk}).
\]

The prototype retains all these terms. In its denominator expansion,
$\varepsilon$ starts at total degree two. Hence retaining
$1-\varepsilon+\varepsilon^2$ is exact through $b^2k^2$; no higher
inverse-series term can contribute. This verifies the independent
bra/ket $Q^2$ construction without freezing a one-sided operator.

## Independent free check

For $G=1+\sqrt U+\sqrt{U/V}$ at $U=V=1/4$, the six jets are

\[
(G_0,G_U,G_V,G_{UU},G_{UV},G_{VV})=(5/2,3,-2,-6,-4,12).
\]

Substitution gives

\[
H_{\rm free}=\begin{pmatrix}
3/2&5\sqrt2/4&45/8-15\sqrt2/4&3/4\\
5\sqrt2/4&21/8&-63/8+51\sqrt2/8&7\sqrt2/4\\
45/8-15\sqrt2/4&-63/8+51\sqrt2/8&927/16-153\sqrt2/4&81/8-21\sqrt2/4\\
3/4&7\sqrt2/4&81/8-21\sqrt2/4&6
\end{pmatrix}.
\]

All entries except $Q^2$ were also checked directly from the known free
kernels and the safe $D,J^2$ actions. For $Q^2$, an independent expansion
of the two actual Wick pairings in the bra and ket midpoints gives,
for arbitrary radius $0<r<1$ on the diagonal,

\[
\langle Q\Psi_r,Q\Psi_r\rangle
=\frac{32r^6(9r^{16}+254r^{12}+660r^8+282r^4+11)}
 {(r-1)^6(r+1)^6(r^2+1)^6}.
\]

At $r=\sqrt2-1$ this equals $927/16-153\sqrt2/4$, as required.
The full determinant is $4131/2048>0$.

## Harmonicity does not reduce these jets to one scale

For external dimension $\delta=1/2$, impose the four undifferentiated
external Laplace equations at the collinear crossing-symmetric point.
As linear equations on the six reduced jets, they have rank one.
Before crossing the equation is

\[
G_{UU}-2G_{UV}+G_{VV}+2G_U+10G_V=0.
\]

After the identical-crossing relations
$G_U=2G_0+G_V$ and $G_{UU}=-4G_0+4G_V+G_{VV}$, it becomes

\[
G_{UV}=8G_V+G_{VV}.
\]

In the compact moment variables this is

\[
Z=Y+\tfrac34(M+1),
\qquad M=H_{00},\quad Y=\langle J^2\rangle,
\quad Z=\langle D^2\rangle.
\]

Three independent variables remain. Higher coordinate derivatives of
harmonicity require their own jet bookkeeping; they must not be assumed
as a claim that the present finite jet is exactly $tG_{\rm free}$.

## Compact matrix check and a feasible positive atom

Set

\[
c=-3+9\sqrt2/4>0,\qquad R=Q-cD,
\qquad n=\delta(M+1).
\]

The compact matrix (1) in the basis $(1,D,R,J^2)$ was checked
symbolically for arbitrary $\delta$, by solving for the four reduced
jet variables in terms of $M,Y,Z,T$. Its free values are

\[
M=3/2,\quad Y=3/4,\quad Z=21/8,\quad T=6.
\]

At target $\Delta_*=7/2$, $v=(1,\Delta_*,-c\Delta_*,6)^T$, and
$w=1/100$, the leading principal minors of $H-wvv^T$ are

\[
\frac{149}{100},\quad
\frac{241}{400}+\frac{7\sqrt2}{80},\quad
-\frac{37413}{25600}+\frac{15057\sqrt2}{6400},\quad
-\frac{86553}{20480}+\frac{107163\sqrt2}{25600}.
\]

All are strictly positive. With gap $g=1$, the scalar residual gap
localizer is

\[
\langle D\rangle-gM-(\Delta_*-g)w
=-\frac{61}{40}+\frac{5\sqrt2}{4}>0.
\]

This is an exact feasible witness, not a numerical optimum claim.

## Exact supremum of the small cone without higher-moment control

There is an analytic optimum statement for a precisely delimited
four-variable cone. Let $a=\sqrt2\delta$, assume $g>a$, and take a target
$\Delta_*\ge g$. Use the compact first matrix from equation (1), impose

\[
H-wvv^T\succeq0,\quad w\ge0,
\quad a(M+1)-gM-(\Delta_*-g)w\ge0,
\]

and, if desired, the scalar residual $J^2$ and $Q$ support constraints.
Do not silently include further differentiated localizers or harmonic
relations in the theorem below.

The exact dual identity gives the upper bound

\[
a-(\Delta_*-a)w
=[a(M+1)-gM-(\Delta_*-g)w]+(g-a)(M-w)\ge0.
\]

It is also the exact supremum of this small cone. For any
$0<w<a/(\Delta_*-a)$, put

\[
s=a-(\Delta_*-a)w>0,\qquad
\epsilon=\frac{s}{2(g-a)},\qquad
M=w+\epsilon,\quad Y=6w+1,\quad T=Z.
\]

The scalar residual gap is $s/2>0$; the residual $J^2$ entry is one;
and the $Q$ mean is $ca(M+1)>0$. The first diagonal of $H-wvv^T$ is
$\epsilon>0$, and its other first-row entries are fixed as $Z$ varies.
The lower $3\times3$ block divided by $Z$ tends to

\[
B_\infty=\begin{pmatrix}
1&0&1/\sqrt2\\
0&3/4&0\\
1/\sqrt2&0&1
\end{pmatrix}\succ0.
\]

Its smallest eigenvalue is $1-1/\sqrt2>0$. Thus for sufficiently large
$Z$, the lower block is positive definite and its inverse tends to zero.
The Schur complement tends to $\epsilon>0$, proving strict feasibility.
This is an analytic feasible family, not an extrapolated numerical fit.

The supremum is not attained at finite moments. At equality the dual
identity forces $M=w$. A positive semidefinite residual matrix with
zero first diagonal must have its first row zero, but its $(1,R)$ entry
is $wc\Delta_*>0$, a contradiction. Therefore

\[
\boxed{\sup w=\frac{a}{\Delta_*-a},\quad
\text{with no finite maximizing jet in this small cone}.}
\]

The obstruction is explicit escape of the higher moments $Z,T$ to
infinity. At this minimal level the primary-sensitive Gram matrix does
not improve the elementary energy bound. An outer-radius norm cap
controls such moments through an exponential moment; additional
crossing or spectral constraints may also remove this family. This
result does not claim the same supremum for the complete fourth-order
raw-coordinate jet system or for actual CFT correlators.

### Harmless scalar representation constraints

The supremum proof also survives adding any subset of the following
scalar total or residual localizers (subtract the target value times
$w$ for the residual version):

\[
\langle Q\rangle\ge0,\quad
\langle J^2\rangle\ge0,\quad
\langle D(D-g)\rangle\ge0,\quad
\langle DQ\rangle\ge0,\quad
\langle DJ^2\rangle\ge0,\quad
\langle QJ^2\rangle\ge0,
\]

\[
\langle D(D+1)-J^2\rangle\ge0,\qquad
\left\langle2D^2-2D+\tfrac94-Q\right\rangle\ge0.
\]

For the even total-spin antipodal pair one may also include
$\langle J^2(J^2-6)\rangle\ge0$. Along the displayed family,
$\langle Q\rangle=ca(M+1)>0$ and the residual $J^2$ mean is one.
Every other displayed inequality has a strictly positive coefficient
of $Z$ after its fixed target contribution is removed; hence it holds
for sufficiently large $Z$. The inequality involving $9/4$ uses
$C_2\ge-9/4$, together with $J^2\le D(D+1)$. These are scalar
representation constraints, not the full matrix hierarchy of their
polynomial localizers.

The large-$Z$ choice can be made explicit. Write the lower block of the
residual Gram as $ZB_\infty+B_0$ and its first off-diagonal row as $b^T$.
With $\lambda=1-1/\sqrt2$, any

\[
Z>\max\left\{\frac{2\|B_0\|_{\mathrm F}}\lambda,
              \frac{4\|b\|^2}{\epsilon\lambda}\right\}
\]

makes its lower block positive and its Schur complement at least
$\epsilon/2$. Increasing $Z$ further handles the finitely many affine
scalar localizers above. All quantities are explicit algebraic functions
of the selected $w,\delta,g,\Delta_*$.

For $\delta=1/2$, $g=1$, and $\Delta_*=7/2$, the exact supremum is

\[
\frac{\sqrt2}{7-\sqrt2}=\frac{2+7\sqrt2}{47}.
\]

This theorem deliberately does not include an external-null Gram
constraint. A null insertion is additional information: it can force a
particular primary atom to vanish even when the generic moment cone has
the positive supremum above. The distinction is the explicit extra
constraint, rather than an error in the recession construction.

## A uniform norm cap makes the primary constraint stronger

The preceding escape family is removed by an actual outer-radius norm
bound. This step is conditional on the same declared channel support
$g>a=\sqrt2\delta$ and uses no known free moments as assumptions.
At $R=1/\sqrt2$, the [frame calculation](crossing-frame.md) proves

\[
K(R)\le C=C_{\delta,g}
=2^{6\delta}\left[1+r_*^{2g}\frac{a}{g-a}\right]-1.
\]

Radial dilation gives $\int e^{\beta_*E}d\mu_{r_*}\le C$ with
$\beta_*=\log((3+2\sqrt2)/2)>1$. Therefore

\[
Z\le\frac47C,\qquad
Y\le Z+a(M+1),\qquad T\le52C.
\tag{5}
\]

For the first estimate, $E^2e^{-\beta_*E}\le4/e^2<4/7$; the positive
series for $e^2$ has first five terms summing to seven. For the second,
use $J^2\le D(D+1)$. For the third,
$[E(E+1)]^2\le2(E^4+E^2)$ and the exponential series gives
$E^4\le24e^E$, $E^2\le2e^E$. These are bounds on every actual candidate,
not empirical estimates from the free model.

Add (5) explicitly to the finite cone. Together with
$0\le M\le a/(g-a)$, $Y\ge0$, and Gram positivity, they bound all four
moment variables; its feasible set is closed and bounded. Higher moments
can no longer escape to infinity.

A simple analytic consequence already improves the primary-atom bound.
The $(\mathcal R,\mathcal R)$ entry of (1) satisfies

\[
H_{\mathcal R\mathcal R}\le
B_{\delta,g}:=
\left(\frac{15\delta}{16}+\frac a2\right)\frac g{g-a}
+\frac{5C}{7}.
\tag{6}
\]

The residual $(1,\mathcal R)$ principal minor gives

\[
(M-w)\bigl(H_{\mathcal R\mathcal R}-c_*^2\Delta_*^2w\bigr)
\ge c_*^2\Delta_*^2w^2,
\]

hence $(M-w)B_{\delta,g}\ge c_*^2\Delta_*^2w^2$. Combine this with
the exact residual-gap dual identity to obtain

\[
a-(\Delta_*-a)w\ge\kappa w^2,
\qquad
\kappa=\frac{(g-a)c_*^2\Delta_*^2}{B_{\delta,g}}>0.
\]

Thus for $\Delta_*\ge\max\{g,3\}$,

\[
\boxed{w\le
\frac{2a}{\Delta_*-a+\sqrt{(\Delta_*-a)^2+4\kappa a}}
<\frac{a}{\Delta_*-a}.}\tag{7}
\]

This is a strict candidate-uniform primary-sensitive improvement over the
small-cone energy bound, under the stated support assumption. It is not
claimed to be the optimum of the enlarged SDP. At
$\delta=1/2,g=1$, the algebraic variance cap is
$B=(162+1497\sqrt2)/224$.
The [external-null constraint](external-null.md) makes the corresponding free
$\phi\phi$ atom exactly zero; for an interacting external field, it is
(7), with its declared assumptions, that is currently established.

## Reproduction

[verify_crossing_jet.py](../script/verify_crossing_jet.py) constructs the
Gram by actual cross-ratio and independent midpoint differentiation,
checks its symbolic reduction to (1), verifies the free matrix and the
positive finite atom witness, and checks the exact dual identity and
large-moment limiting matrix. Its recorded output is
[crossing-jet-verification.json](../output/crossing-jet-verification.json).
The supremum statement follows from the displayed analytic
Schur-complement argument; no floating-point optimizer is used.

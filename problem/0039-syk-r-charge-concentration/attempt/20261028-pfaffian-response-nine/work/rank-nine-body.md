# The complete joint quadratic-shadow-three locus

Date: 2026-10-28. Status: the scalar rank-three classification, the
joint-shadow rigidity, and the conic-degree obstruction below are proved.
Combined with the companion actual quadratic-net reduction, they classify
the complete joint quadratic-shadow-three locus in the positive ideal.
No complete second-compound or RC conclusion is asserted.

## 1. Actual body, grading, and main theorem

Put $q=2h+1\ge9$, $r=h+1$, and $Z=E_{2r}\otimes H_2$. The three actual
body two-forms act through $S=\mathbb C[x_1,x_2,x_3]$, each variable
having exterior degree two. Retain the full actual decomposition

\[
\Lambda Z=\bigoplus_{a+b\le r}
V_{(2^a,1^b)}^{\operatorname{Sp}(E)}\otimes M_{a,b},
\qquad s=r-a-b.
\tag{1.1}
\]

The source degree is $2r-2$. In a channel with even $b=2c$, its relative
polynomial degree is $s+c-1$. The full positive body ideal at this degree
is

\[
\mathcal B_+=S_1\Lambda^{2r-4}Z.
\]

Let $\mathcal S\subset\mathcal B_+$ be a two-dimensional coefficient space with

\[
\dim(S_2\mathcal S)=3.
\tag{1.2}
\]

The inherited quadratic rank-at-most-two theorem says that every
nonzero $\gamma\in\mathcal B_+$ has $\dim S_2\gamma\ge3$. Consequently

\[
S_2\gamma=S_2\mathcal S=:T
\quad\text{for every }0\ne\gamma\in\mathcal S.
\tag{1.3}
\]

**Theorem 1.1 (complete joint-shadow classification).** A positive-ideal
plane satisfies (1.2) if and only if there are a nonzero fixed vector
$v\in V_{(2^{r-2})}^{\operatorname{Sp}(E)}$ and a two-plane
$\Pi\subset S_1$ such that

\[
\boxed{\mathcal S=v\otimes\Pi
\subset V_{(2^{r-2})}^{\operatorname{Sp}(E)}\otimes(M_{r-2,0})_1.}
\tag{1.4}
\]

In particular there is no mixing with any other body type or with an
independently varying symplectic coefficient. Sections 3--7 prove the
intermediate scalar dichotomy: either (1.4) holds or all scalar
projections vanish. Section 8 excludes that remaining alternative using
the companion individual-coefficient classification and an exact
degree calculation on the parameter line.

The component in (1.4) is the scalar first-interior channel: $s=2$,
source $S_1$, and target $S_3/\mathcal H_3$ of dimension three. Every
plane (1.4) really does have joint quadratic image three. Therefore the
plane (1.4) is a genuine body locus and cannot be deleted by a pure
body-growth assertion.

The theorem applies in particular to the actual raw coefficient-rank-two
stratum with $c(K)=9$, where the inherited joint-response argument forces
(1.2). It does not say that any plane (1.4) admits auxiliary coefficients
satisfying the actual compound equation.

## 2. Retained inputs

The reference is
`TheorySwampland/syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.
We use the actual
[body decomposition and presentation](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md),
the full
[quadratic rank-at-most-two theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md),
and the inherited actual
[auxiliary-response criterion](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).

The preceding attempt proved that the quadratic ideal of every
noncollinear length-three scheme annihilates no nonzero critical source
in a positive-second-label channel, including all multiplicities and
mixtures. We retain that precise result from
[the body-shadow note, Lemma 2.1](../../20261028-pfaffian-pencil-closure/work/body-rank-three.md).

We also use symplectic Lefschetz: if $L$ is a nonsingular body form, then

\[
L^2:\Lambda^{2r-2}Z\xrightarrow{\sim}\Lambda^{2r+2}Z.
\tag{2.1}
\]

In particular no nonzero critical source has zero quadratic image.

## 3. A concise ternary inverse form with quadratic rank three

We first prove the elementary apolar fact needed for all scalar depths.
Let $F$ be a homogeneous polynomial of degree $d\ge4$ in three dual
variables, with no nonzero linear differential annihilator. Suppose its
space of second derivatives has dimension three. Write

\[
W=\operatorname{Ann}(F)_2\subset S_2,
\qquad\dim W=3.
\]

### 3.1 The quadratic annihilator is a noncollinear three-point ideal

The three quadrics cannot form a regular sequence. Otherwise the
complete intersection $S/(W)$ has socle degree three; the homogeneous
form $F$ of degree at least four annihilated by $(W)$ would be zero.

They cannot have a common factor either. Such a factor would be linear,
and dimension three would force $W=L S_1$. All first derivatives of
$L(\partial)F$ would then be zero. Since that polynomial has positive
degree, it would vanish, contradicting conciseness. Thus $(W)$ has
height two and its generators have no common factor.

Let $t$ be the number of linearly independent linear syzygies among a
basis of $W$. The degree-three quotient by these quadrics has dimension

\[
\dim(S/(W))_3=10-(9-t)=1+t.
\tag{3.1}
\]

If $t\le1$, the apolar algebra of $F$ would have degree-three dimension
at most two. In a standard graded quotient of a polynomial ring, a
Hilbert value at most two in degree $n\ge2$ cannot subsequently rise
above two. Here is the elementary monomial reason. Pass to a homogeneous
initial ideal. A surviving monomial of degree $n+1$ must have every
degree-$n$ divisor among at most two surviving monomials. It cannot
involve three variables. A mixed monomial in two variables is determined
by its two such divisors; at most one is possible. Pure powers add at
most one more unless the two given monomials are both pure, in which
case no mixed monomial can have their least common multiple of degree
$n+1$ for $n\ge2$. Thus at most two monomials survive in the next
degree, and induction proves the assertion.

This contradicts the symmetric Hilbert function of the apolar
Gorenstein algebra. For $d=4$ its degree-three value is its degree-one
value three. For $d\ge5$ its degree-$(d-2)$ value is its degree-two value
three. Consequently $t\ge2$.

Choose two independent linear syzygies. They are independent over the
fraction field: a rational dependence between primitive linear columns
would be constant, while a nonprimitive linear syzygy would factor as a
linear form times a forbidden constant relation among the quadrics.
Their cross product is a nonzero quadratic vector proportional to the
three quadrics over the fraction field. Since the quadrics have no common
factor, the proportionality factor is a nonzero constant. Thus $W$ is
the space of maximal minors of a $3\times2$ linear matrix, and its
height-two resolution is

\[
0\longrightarrow S(-3)^2\longrightarrow S(-2)^3
\longrightarrow(W)\longrightarrow0.
\tag{3.2}
\]

For completeness, exactness can be seen without replacing this matrix
by a generic one. Any syzygy of its minors is a rational combination of
the two columns. At every height-one prime, some minor is a unit, so
the rational coefficients have no height-one pole. The polynomial ring
is the intersection of its height-one localizations, hence those
coefficients are polynomials. This proves (3.2).

The numerator $1-3t^2+2t^3$ gives Hilbert function $(1,3,3,\ldots)$.
The resulting projective scheme has length three. It is not collinear,
since a collinear length-three scheme has quadratic ideal $L S_1$,
which would give the common factor already excluded. Thus

\[
\boxed{W=I_{\Gamma,2}
\quad\text{for a noncollinear length-three scheme }\Gamma.}
\tag{3.3}
\]

Equivalently, the height-two determinantal ideal in (3.2) is saturated;
this also follows from its free resolution, whose quotient has depth
one.

### 3.2 If a nondegenerate quadratic divides the inverse form

Now suppose in addition that $F$ is divisible by a nondegenerate ternary
quadratic $Q$. The four length-three scheme types in (3.3) have the
following degree-$d$ inverse forms, after a linear coordinate change:

\[
\begin{array}{c|c}
\Gamma&\text{general inverse form}\\\hline
\text{three distinct noncollinear points}
&A X^d+B Y^d+C Z^d\\
\text{double point plus a point off its tangent line}
&X^{d-1}(A X+B Y)+C Z^d\\
\text{noncollinear curvilinear triple point}
&X^{d-2}(A X^2+B XY+C(Y^2+\kappa XZ))\\
\text{first infinitesimal neighborhood of one point}
&X^{d-1}(A X+B Y+C Z).
\end{array}
\tag{3.4}
\]

Here $\kappa\ne0$ is a fixed scalar depending on the normalization and
$d$; it can be absorbed into $Z$. These expressions follow by applying
the corresponding quadratic differential ideals. For instance the
curvilinear ideal is, in suitable differential coordinates,
$\langle z^2,yz,xz-\mu y^2\rangle$ with $\mu\ne0$; solving its three
equations gives precisely the third row, with a nonzero $d$-dependent
coefficient of $XZ$.

Conciseness in the first row requires $ABC\ne0$. Its plane curve is
smooth, hence irreducible: the three partial derivatives have no common
projective zero, while two distinct positive-degree components would
meet and create a singular point. It therefore has no quadratic factor
when $d\ge4$.

Conciseness in the second row requires $BC\ne0$. That form is primitive
and linear as a polynomial in $Y$ over $\mathbb C[X,Z]$: its coefficient
$B X^{d-1}$ is coprime to $A X^d+C Z^d$. It is irreducible and again has
no quadratic factor. The fourth row is a product of linear factors and
cannot contain the irreducible nondegenerate $Q$.

Only the third row remains. Its displayed quadratic is nondegenerate
when $C\ne0$, as conciseness requires. Unique factorization gives

\[
\boxed{F=\text{constant}\cdot Q\ell^{d-2},}
\tag{3.5}
\]

where $\ell$ is isotropic for the dual quadratic to $Q$. Indeed in the
coordinates of that row $\ell=X$, and $Q|_{X=0}$ is a square; equivalently
$X=0$ is tangent to the nonsingular conic $Q=0$.

The coordinate changes in (3.4) classify the scheme and inverse form.
They do not replace the fixed actual body quadratic by an independently
chosen one.

## 4. Complete scalar-depth consequence

The scalar channel $M_{a,0}$ of depth $s=r-a$ is the apolar algebra of
$Q^s$, where $Q$ is the fixed nondegenerate dual body quadratic. Its
critical source is freely $S_{s-1}$. For a source $f$ define its inverse
form

\[
F_f=f(\partial)Q^s.
\]

Every derivative of order $s-1$ leaves at least one factor $Q$, so
$F_f=Q g_f$ with $\deg g_f=s-1$. The map $f\mapsto g_f$ is an
isomorphism: it is injective because the first apolar relation occurs
in degree $s+1$, and its source and target have the same dimension.
Moreover the quadratic body image of $f$ is isomorphic to the space
of second derivatives of $F_f$.

The nonzero form $F_f=Qg_f$ is concise. Indeed a linear differential
annihilator would make it a binary form after a coordinate change.
Over $\mathbb C$ every homogeneous binary form factors into linear
forms, whereas the nondegenerate ternary quadratic $Q$ is irreducible.

For $s\ge3$, (3.5) proves

\[
\boxed{\dim S_2 f=3
\quad\Longrightarrow\quad
g_f\text{ is a pure }(s-1)\text{st power of an isotropic linear form}.}
\tag{4.1}
\]

Conversely such a form has exactly three independent second derivatives,
as the curvilinear expression in (3.4) shows. This also identifies the
source itself with a power of the corresponding null body linear form,
using the fixed quadratic pairing.

In particular no two-plane in a scalar channel of depth $s\ge3$ has
quadratic image dimension at most three for every nonzero member. Under
$f\mapsto g_f$, it would be a projective line consisting of pure powers
of degree $s-1\ge2$. Such a line cannot exist: the sum of powers of two
independent linear forms is not a pure power, as comparison of the
mixed monomial coefficients shows.

The depth-one scalar channel is the bare primitive bottom and has zero
intersection with $\mathcal B_+$. The only remaining scalar possibility for a
positive-ideal plane is therefore depth two.

### A fixed three-point annihilator determines one null-power channel

The scalar calculation also has an exact consequence for a single
coefficient, useful when an actual auxiliary equation supplies a
quadratic ideal.

**Proposition 4.2.** Suppose $0\ne\beta\in\mathcal B_+$ and
$I_{\Gamma,2}\beta=0$ for a noncollinear length-three scheme. Then
$\Gamma$ is a curvilinear triple point supported at a point of the fixed
body conic. Moreover $\beta$ is supported in exactly one scalar depth
$s\ge2$, and has the form

\[
\boxed{\beta=v\otimes L^{s-1}}
\tag{4.2}
\]

for a fixed nonzero symplectic coefficient $v$ and the null body form
$L$ corresponding to that conic point under the invariant quadratic
pairing. The precise scale of $L$ is immaterial.

**Proof.** The inherited noncollinear length-three lemma removes every
$b>0$ component. Every nonzero scalar projection has quadratic rank
exactly three: its rank is at most three because it is killed by the
three-dimensional quadratic ideal, and at least three because it lies
in the positive ideal. Thus its quadratic annihilator is exactly
$I_{\Gamma,2}$.

For $s\ge3$, Section 3 gives the asserted null power. At $s=2$, use
$Q=X_1^2+X_2^2+X_3^2$ and the explicit action
$m_\ell(A)=\operatorname{tr}(A)\ell+2A\ell$, derived in Section 7.
If $\ell$ is nonisotropic, normalize it to $e_3$. Its quadratic
annihilator contains

\[
xy,\qquad x^2-y^2,\qquad z^2-3x^2.
\]

These three quadrics have no common projective zero, so they cannot be
the ideal of $\Gamma$. Therefore the depth-two source is isotropic as
well.

For every allowed depth, choose one fixed coordinate normalization of
the actual dual quadratic, $Q=XZ-Y^2$, with the null inverse-form factor
$X$. The inverse form is $X^{s-1}Q$. Direct differentiation gives

\[
\boxed{
\operatorname{Ann}(X^{s-1}Q)_2
=\langle z^2,yz,2xz+s y^2\rangle.}
\tag{4.3}
\]

Its scheme is the curvilinear triple point at $[x:y:z]=[1:0:0]$;
on $x=1$ it has $z=-s y^2/2$ and $y^3=0$. This support is on the
coefficient conic. The scheme determines its support, hence the null
direction under the fixed quadratic pairing. With that direction and
the body quadratic fixed, the spaces in (4.3) for different $s$ are
distinct: reducing modulo $\langle z^2,yz\rangle$ compares the
independent monomials $xz,y^2$.

Consequently all nonzero scalar components of $\beta$ have the same
depth and the same null-power line. Their full symplectic coefficients
combine into the single vector $v$ in (4.2). This proves the proposition.
$\square$

In particular, if an actual coefficient point $t$ is a base point of
such a quadratic ideal annihilating a nonzero positive-ideal coefficient,
then $t$ is necessarily its unique support point and lies on the fixed
body conic. This conclusion includes all body mixtures and does not
assume the auxiliary coefficients were selected independently.

## 5. Projection rigidity for a joint three-dimensional target

Let $\pi$ denote projection to a body channel followed by any functional
on its symplectic representation factor. It commutes with the three
actual body actions. Suppose its scalar-channel projection on
$\mathcal S$ is nonzero.

Every nonzero projected source in a positive scalar channel has
quadratic image at least three, and at most three by (1.2). Hence the
projection $\pi:T\to\pi(T)$ has rank three and is an isomorphism onto
its image. If $\pi|_{\mathcal S}$ had a nonzero kernel vector $\beta$,
all its quadratic images would lie in $T$ and project to zero, forcing
$S_2\beta=0$. Equation (2.1) would give $\beta=0$, a contradiction.
Thus every nonzero scalar projection of $\mathcal S$ has dimension two.

Section 4 then excludes every scalar depth $s\ge3$. Choose a nonzero
projection to the depth-two component. Its source image is a two-plane
$\Pi\subset S_1$, and its target image is the whole three-dimensional
depth-two target. The full target $T$ is therefore a graph over that
scalar target.

## 6. One isotropic member removes all positive second labels

Every projective line in $\mathbb P(S_1)$ meets the smooth body conic
over $\mathbb C$, including tangency. Choose a nonzero member
$\gamma\in\mathcal S$ whose chosen scalar projection is isotropic.
In inverse-form coordinates that scalar source has

\[
F=X(XZ-Y^2).
\]

Its quadratic annihilator is exactly

\[
W=\langle z^2,yz,xz+y^2\rangle.
\tag{6.1}
\]

Direct differentiation checks (6.1). Its base scheme is the
noncollinear curvilinear triple point: on the chart $x=1$ its quotient
has $z=-y^2$ and $y^3=0$.

Since the projection of $T$ to the scalar target is injective, the same
$W$ annihilates the full vector $\gamma$. The preceding attempt's
length-three annihilator lemma therefore kills every positive-second-
label projection of $\gamma$.

For any such projection, the graph description of $T$ supplies a fixed
linear map $J$ from the scalar target to that projected target. The
quadratic action of $\gamma$ in the scalar target is onto. Its projected
quadratic action is zero, so $J=0$. It follows that every quadratic
image of every vector in $\mathcal S$ has zero projection to this
positive-second-label component. By (2.1), the source projection is
also zero.

This argument needs only one isotropic member of $\Pi$. It therefore
covers a tangent line as well as a secant line. All positive-second-
label components and all their symplectic multiplicities have now been
removed from a plane with nonzero scalar projection.

## 7. The symplectic coefficient is fixed across the plane

Only copies of the scalar depth-two module remain. Choose coordinates
in which the dual body quadratic is $Q=X_1^2+X_2^2+X_3^2$ and identify
the scalar source with a vector $\ell\in\mathbb C^3$ through
$F_\ell=Q(\ell\cdot X)$. Up to one fixed nonzero scalar, its quadratic
action is

\[
m_\ell(A)=\operatorname{tr}(A)\ell+2A\ell,
\qquad A=A^{\mathsf T}\in\operatorname{Sym}^2\mathbb C^3.
\tag{7.1}
\]

The two-plane $\Pi$ contains a nonisotropic vector. Use that member as
$\alpha$, and normalize its chosen scalar projection to $\ell=e_3$
by an orthogonal coordinate change and rescaling. Consider any other
functional on the full symplectic factor. The graph property gives

\[
m_{\ell'}=Jm_{e_3}
\tag{7.2}
\]

for its projected source $\ell'$ and some linear target map $J$.
The symmetric matrix $A=\operatorname{diag}(1,-1,0)$ is in
$\ker m_{e_3}$. Equation (7.1) applied to (7.2) gives
$\ell'_1=\ell'_2=0$. Hence $\ell'=c e_3$.
Since $m_{e_3}$ is onto, (7.2) forces $J=cI$.

For the second source member $\beta$, the same graph map then gives
$m_{\ell'_\beta}=c m_{\ell_\beta}$. The map
$\ell\mapsto m_\ell$ is injective by (7.1), so
$\ell'_\beta=c\ell_\beta$. The scalar $c$ depends linearly on the
chosen functional on the symplectic factor. Therefore both source
vectors have the same fixed factor $v$ in that representation:

\[
\alpha=v\otimes\ell_\alpha,\qquad
\beta=v\otimes\ell_\beta.
\]

This proves the scalar dichotomy stated after Theorem 1.1.

## 8. A conic-degree obstruction excludes the positive-second-label plane

The companion
[actual quadratic-net reduction](quadratic-net-reduction.md) proves the
following individual-coefficient statement, with the complete body
presentation and positive ideal retained:

> If a nonzero critical coefficient $\gamma\in\mathcal B_+$ is supported entirely
> in positive-second-label channels and has $\dim S_2\gamma=3$, then
> there is a singular body form $L_\gamma$ such that
> $\operatorname{Ann}(\gamma)_2=L_\gamma S_1$ and $L_\gamma\gamma=0$.

Its proof classifies the three quadratic annihilators by their actual
linear syzygies and saturation. Finite length-one and length-two bases
are removed by body levelness and the saved two-point theorem; a
noncollinear length-three base is removed by the preceding attempt's
three-point theorem. A base-point-free complete intersection would
confine the source to $(s,b)=(1,2)$ or $(0,4)$, where the complete actual
relation excludes it. Thus the common-factor case in the displayed
statement is the only one left. This statement does not replace an
annihilator by an independently chosen quadratic net.

Suppose now that all scalar projections of a plane satisfying (1.2)
vanish. Every nonzero member $\gamma=u\alpha+v\beta$ has quadratic
image exactly $T$ by (1.3), and hence has the common-factor annihilator
in the displayed statement. These actual quadratic-action maps form a
surjective bundle morphism over the coefficient parameter line:

\[
S_2\otimes\mathcal O_{\mathbb P^1}
\xrightarrow{\ m_{u\alpha+v\beta}\ }
T\otimes\mathcal O_{\mathbb P^1}(1).
\tag{8.1}
\]

Its kernel bundle $\mathcal K$ has rank three and degree $-3$.

The annihilating line $\mathbb C L_\gamma$ is unique. If two independent
body forms killed $\gamma$, their span would contain a nonsingular form,
contradicting Lefschetz injectivity. It varies algebraically with
$[u:v]$: it is the rank-one kernel of the corresponding linear-action
matrix, whose rank is exactly two at every parameter. Write its line
subbundle as

\[
\mathcal L\simeq\mathcal O_{\mathbb P^1}(-e)
\subset S_1\otimes\mathcal O_{\mathbb P^1}.
\]

Multiplication of polynomials gives an everywhere injective bundle map

\[
\mathcal L\otimes S_1\longrightarrow S_2\otimes\mathcal O.
\]

Its fiber is exactly $L_\gamma S_1=\ker m_\gamma$. Therefore

\[
\mathcal K\simeq\mathcal L^{\oplus3},\qquad
-3=\deg\mathcal K=-3e,
\quad\text{so }e=1.
\tag{8.2}
\]

On the other hand, every $L_\gamma$ is singular. The resulting morphism
$\mathbb P^1\to\mathbb P(S_1)$ has image in the smooth body conic.
If it is constant, $e=0$. If it moves, its pullback of
$\mathcal O_{\mathbb P(S_1)}(1)$ has even positive degree, because a
smooth conic is embedded by $\mathcal O_{\mathbb P^1}(2)$. In either
case $e$ is even, contradicting (8.2).

Thus there is no joint quadratic-shadow-three plane supported entirely
in positive-second-label types. Together with Sections 3--7, this proves
the forward implication of Theorem 1.1. Conversely every plane (1.4)
lies in the positive ideal and its entire target is the three-dimensional
scalar depth-two target; each nonzero member has quadratic rank three,
so its joint image is exactly three. The theorem is complete.

The argument preserves the fixed common target $T$. Merely knowing
that each member has quadratic image dimension three, without those
images coinciding, would not give the surjection (8.1) to a fixed
three-dimensional space and would not imply the degree contradiction.

## 9. Application and exact remaining obligation

For an actual raw rank-two source with $c(K)=9$, the inherited
joint-response inequalities give (1.2), and the actual adjacent-primitive
theorem puts $\mathcal S$ in $\mathcal B_+$. Theorem 1.1 therefore places the
source in one fixed symplectic copy of the scalar first-interior channel.
The companion
[first-interior compound theorem](first-interior-compound.md) proves
generic actual injectivity on that entire channel for odd $q\ge9$.
On the common actual net open, this excludes the complete $c(K)=9$
rank-two raw-source stratum.

The classification here is a body theorem. The final exclusion uses the
actual first-interior compound, not the existence or nonexistence of
the body planes (1.4). Remaining rank-two auxiliary pencils must have
$c(K)\le8$, with the sharper inherited constraint
$c(K)\le3+\min w$ still in force. Higher coefficient ranks and the
full eta-incidence problem remain separate.

Every conclusion concerns the full actual body action, with its positive
ideal and fixed representation factors. No eta condition, eta boundary,
primitive correction, incoming image, or higher corrected-differential
term has been omitted. No finite physical-parameter rank calculation is
used.

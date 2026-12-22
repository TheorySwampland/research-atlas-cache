# The actual response-eight stratum and its four-point closure

Date: 2026-10-28. Status: the middle-degree hyperplane-annihilator
classification, actual rank-three-member exclusion, and exact
four-point factor criterion below are proved. Combined with the
companion four-point orbit theorem, they close the entire actual
response-eight rank-two stratum. The conclusions retain the full
actual modules and the coefficients of one matrix.

## 1. Actual setting and new conclusion

Put $q=2h+1\ge9$, $r=h+1$, and $Z=E_{2r}\otimes H_2$. Let
$S=\mathbb C[x_1,x_2,x_3]$ act through the three actual body forms, and
let $\Omega(x)=\sum_i x_i\Omega_i$ be one ternary alternating net.
For a rank-two raw source write

\[
a=A\otimes\alpha+B\otimes\beta,\qquad
K=\langle A,B\rangle,\qquad
\mathcal S=\langle\alpha,\beta\rangle.
\tag{1.1}
\]

The two displayed pairs are independent. Retain the exact coefficient
map and its actual body-response subspace:

\[
C_K:K\otimes S_2^*\longrightarrow\Lambda^2U^*,\qquad
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\tag{1.2}
\]

These maps and their correlation are those of the
[original auxiliary-pencil proof](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
The preceding response-nine closure gives
$\dim(S_2\mathcal S)\ge4$. Thus when $c(K)=8$,

\[
\boxed{\dim(S_2\mathcal S)=4,\qquad D_a=\ker C_K.}
\tag{1.3}
\]

The [scalar-plane theorem](scalar-four-shadow.md) removes every scalar
body projection of such an actual source. Its full coefficient plane
lies in the summed positive ideal
$\mathcal B_+=S_1\Lambda^{2r-4}Z$ and only in channels with positive
second label.

**Theorem 1.1.** On the common nonempty actual-net open, for every odd
$q\ge9$, a rank-two raw source with $c(K)=8$ satisfies

\[
\boxed{\dim S_2\gamma=4
\quad\text{for every }0\ne\gamma\in\mathcal S.}
\tag{1.4}
\]

Thus even one quadratic-rank-three member is impossible. This is
stronger than excluding planes all of whose members have rank three.
Its proof uses the full actual source equation, not merely the
geometry of body planes.

## 2. A hyperplane of quadratic relations

We first record an elementary fact about a five-dimensional subspace
$W\subset S_2$.

**Lemma 2.1.** Exactly one of the following applies:

1. $W=I_{t,2}$ for one point $t\in\mathbb P(S_1^*)$;
2. $S_3\subset(W)$.

In the second case $W$ has no projective base point.

**Proof.** A base point immediately gives $W\subset I_{t,2}$, and both
spaces have dimension five. If $S_3/(S_1W)\ne0$, choose a nonzero
dual cubic $G$ annihilating $S_1W$. All its first derivatives lie in
the one-dimensional annihilator $W^\perp\subset S_2^*$. A homogeneous
polynomial with one-dimensional gradient span depends on one linear
coordinate, so $G$ is a nonzero cube. Its derivative span is the
square of that coordinate. Consequently $W$ is precisely the
quadratic ideal of the corresponding point. This proves the
alternative. $\square$

This is a statement about the given hyperplane $W$. It does not
replace an actual coefficient span by a general five-space.

## 3. The complete middle-degree body annihilator

Retain one actual body channel
$V_{\operatorname{Sp}(E)}(2^a,1^b)\otimes M_{a,b}$, and put

\[
b=2c>0,\qquad s=r-a-b,\qquad n=s+c.
\]

The critical source and its middle-degree linear image have relative
$S$ degrees $n-1$ and $n$, respectively. The actual module has sole
socle degree $2s+b=2n$, and its complete presentation is

\[
S(-s-1)\otimes\operatorname{Sym}^{2s+b+2}H
\longrightarrow S\otimes\operatorname{Sym}^bH
\longrightarrow M_{a,b}\longrightarrow0.
\tag{3.1}
\]

All symplectic factors and determinant twists are retained; the
one-dimensional twists are suppressed only from this display.
The presentation and graded pairing are the actual ones in
[spin-body-decomposition.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
and
[spin-body-tor.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).

The critical coefficient belongs to the positive ideal only if
$n-1\ge1$. Thus throughout this application $n\ge2$.

**Proposition 3.1.** Suppose $W\subset S_2$ is five dimensional and
$0\ne\phi\in(M_{a,b})_n$, with $b>0$ and $n=s+b/2\ge2$, satisfies
$W\phi=0$. Then necessarily

\[
\boxed{(s,b)=(1,2),\qquad W=\mathcal H_2,}
\tag{3.2}
\]

where $\mathcal H_2\subset S_2$ is the fixed actual harmonic Cartan
space. In particular all other positive-second-label channels have
zero such annihilator.

### 3.1 Point ideals give zero in every allowed channel

Suppose $W=I_{t,2}$ and put $R=S/(W)$. Then $R_0=\mathbb C$,
$R_1=S_1$, and $R_j$ is the one-dimensional point-evaluation space
for every $j\ge2$. At relative degree $n=s+c$, (3.1) gives

\[
R_{c-1}\otimes\operatorname{Sym}^{2s+2c+2}H
\longrightarrow
R_n\otimes\operatorname{Sym}^{2c}H
\longrightarrow(M_{a,b}/WM_{a,b})_n\longrightarrow0.
\tag{3.3}
\]

The coefficient evaluation $R_{c-1}\to\mathbb C$ is onto: its degree
is zero when $c=1$, one when $c=2$, and otherwise at least two.
At any nonzero point represented by a binary quadratic $p$, the
dual of the actual Cartan evaluation is multiplication

\[
\operatorname{Sym}^{2c}H^*
\xrightarrow{\ p^{s+1}\ }
\operatorname{Sym}^{2s+2c+2}H^*.
\tag{3.4}
\]

This is injective, so the actual evaluation in (3.3) is onto and
the cokernel is zero. The body pairing identifies its dual with
the $W$-annihilator in complementary degree $2n-n=n$. Thus this
annihilator is zero. No reduced or flat replacement of the actual
presentation has been made.

### 3.2 Base-point-free hyperplanes reduce to two low modules

In the other case of Lemma 2.1, $S_3\phi=0$. A cyclic submodule
generated in degree $n$ would end no later than $n+2$. Body
levelness forces it to be zero if $n+2<2n$, hence whenever $n\ge3$.

The only remaining positive-second-label pairs with $n=2$ are

\[
(s,b)=(1,2),\qquad(0,4).
\tag{3.5}
\]

Their middle degree is two and their socle degree four. A nonzero
$\phi$ has nonzero quadratic image by levelness. Since $W$ is a
hyperplane, that image has dimension exactly one.

Pairing the top degree with the bottom generator space identifies
the quadratic multiplication matrix of $\phi$ with a nonzero
simple tensor

\[
\Psi=Q^*\otimes v
\in S_2^*\otimes\operatorname{Sym}^bH^*.
\tag{3.6}
\]

The vector $\Psi$ must annihilate the complete actual degree-two
relation space.

For $(s,b)=(1,2)$ that relation space is the Cartan
$\operatorname{Sym}^6H\subset S_2\otimes\operatorname{Sym}^2H$.
The dual Cartan projection of (3.6) is the product of the harmonic
quartic component of $Q^*$ with the nonzero binary quadratic $v$.
Binary polynomial multiplication has no zero divisors. Therefore
the harmonic component of $Q^*$ vanishes, and $Q^*$ is a nonzero
multiple of the invariant quadratic. Its kernel is exactly
$\mathcal H_2$, which gives (3.2).

For $(s,b)=(0,4)$ the first relation has degree one and is
$\operatorname{Sym}^6H\subset S_1\otimes\operatorname{Sym}^4H$.
In degree two all its products by $S_1$ are relations. Thus for
every $\ell\in S_1$, contraction of (3.6) in the first factor gives

\[
(\iota_\ell Q^*)\,v=0
\quad\text{in }\operatorname{Sym}^6H^*.
\tag{3.7}
\]

Here $\iota_\ell Q^*$ is a binary quadratic under
$S_1^*\simeq\operatorname{Sym}^2H^*$. Since $v\ne0$, every such
contraction is zero. This would make $Q^*=0$, contradicting (3.6).
The second module in (3.5) contributes nothing.

These arguments prove Proposition 3.1. Applying arbitrary functionals
to the full symplectic representation factors proves the same
statement for all their multiplicities and mixtures.

## 4. The inherited bare-channel theorem is exactly the needed trace

Choose fixed Cartesian coordinates for the actual body quadratic.
For an auxiliary bivector $B$, the scalar coordinate span of
$\Lambda^2\Omega(x)B$ is contained in $\mathcal H_2$ if and only if

\[
\boxed{\left(\sum_{i=1}^3\Lambda^2\Omega_i\right)B=0.}
\tag{4.1}
\]

Indeed the Laplacian of each quadratic coordinate is twice the
displayed trace.

The operator in parentheses is the **already proved** complete
bare scalar-channel compound. That channel has scalar depth one,
source $S_0$, and target $S_2/\mathcal H_2$, both multiplicity
dimension one. The actual multiplication pairing makes its
compound exactly the trace (4.1), up to a fixed nonzero scalar.
The original
[bare-channel anisotropy theorem, equations (1)--(2) and (13)](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-anisotropy.md)
proves this operator generically invertible for every odd $q\ge7$.

Consequently, on that inherited actual-net open,

\[
0\ne B\quad\Longrightarrow\quad
W_B\not\subset\mathcal H_2.
\tag{4.2}
\]

This trace conclusion is an application of an inherited determinant,
not a newly claimed independent-compound witness.

## 5. Proof of the rank-three-member exclusion

Suppose a source in (1.1) with $c(K)=8$ has a nonzero coefficient
$\alpha$ of quadratic rank three. The preceding
[individual rank-three classification](../../20261028-pfaffian-response-nine/work/quadratic-net-reduction.md)
and the absence of scalar projections give a singular body form
$L\ne0$ with

\[
L\alpha=0,\qquad \operatorname{Ann}(\alpha)_2=L S_1.
\tag{5.1}
\]

Choose any independent $\beta$ to complete the source basis and
retain the corresponding actual auxiliary basis $A,B$.

Projection of $D_a$ to its $A$ coordinate has rank three, namely
the rank of $m_\alpha^*$. By (1.3), $D_a=\ker C_K$ has dimension
four. Hence

\[
\begin{aligned}
\dim\ker C_B
&=\dim\bigl(D_a\cap(B\otimes S_2^*)\bigr)\\
&=4-\operatorname{rank}m_\alpha^*=1,
\end{aligned}
\]

and therefore

\[
\boxed{w(B)=5.}
\tag{5.2}
\]

This is the exact restriction of one coefficient map. It does not
use independent positioning of the two auxiliary responses.

Multiply the actual raw equation
$T_A(\alpha)+T_B(\beta)=0$ by the even body form $L$. Body
multiplications commute, so (5.1) gives

\[
T_B(L\beta)=0.
\tag{5.3}
\]

Since the five actual output coefficient vectors defining $W_B$
are independent, (5.3) is exactly

\[
W_B(L\beta)=0.
\tag{5.4}
\]

Every component of $L\beta$ has the middle degree and positive
second label covered by Proposition 3.1. If $L\beta\ne0$, that
proposition forces $W_B=\mathcal H_2$. Equation (4.2) then
contradicts $B\ne0$.

Thus $L\beta=0$. Together with (5.1), the entire raw source lies
in the common singular-annihilator subspace. The
[complete common-annihilator injection](quadratic-shadow-four.md)
for the same actual net excludes it. This contradiction proves
Theorem 1.1.

The proof used literal raw multiplication and all body components.
It did not treat $L\beta$ as a new critical source, apply the
critical rank-one theorem at a different degree, or erase a
middle-degree obstruction. Proposition 3.1 computes that obstruction
at its actual degree, and the inherited bare determinant removes
its sole surviving type.

### A quadratic-rank-three member in any four-shadow raw plane

The same proof has a useful scope beyond $c(K)=8$.

**Proposition 5.2.** Suppose an actual rank-two raw source has
$\dim S_2\mathcal S=4$ and has a nonzero member $\alpha$ of
quadratic rank three. In the basis (1.1) beginning with that
member, the complementary auxiliary bivector necessarily satisfies

\[
\boxed{w(B)=4,\qquad c(K)\le7.}
\tag{5.5}
\]

**Proof.** The scalar-plane theorem and full first-interior injection
remove all scalar body projections from every such four-shadow
raw plane, independently of $c(K)$. The same classification
therefore gives (5.1).

Now $\dim D_a=4$, and its projection to the $A$ coordinate has
rank three. Consequently

\[
\dim\bigl(D_a\cap(B\otimes S_2^*)\bigr)=1.
\]

The inclusion $D_a\subset\ker C_K$ places this line inside
$B\otimes\ker C_B$, so $w(B)\le5$. The inherited response
floor gives $w(B)\ge4$. If $w(B)=5$, the middle-degree argument
(5.3)--(5.4), Proposition 3.1, the inherited trace determinant,
and common-annihilator injection give the same contradiction
as before. Thus $w(B)=4$. The exact inherited inequality
$c(K)\le3+\min_{A'\ne0\in K}w(A')$ then gives $c(K)\le7$.
$\square$

The proposition uses a rank-three member. Its existence for every
actual four-shadow coefficient plane is established in Section 6
using the separate four-point orbit theorem.

## 6. Reduction and closure of the constant-rank-four residual

Let $T=S_2\mathcal S$, of dimension four. Theorem 1.1 makes the
quadratic-action pencil an everywhere surjective bundle map

\[
S_2\otimes\mathcal O_{\mathbb P(\mathcal S)}
\longrightarrow T\otimes\mathcal O_{\mathbb P(\mathcal S)}(1).
\tag{6.1}
\]

Its kernel is a rank-two bundle of degree $-4$. It gives a regular
map

\[
\mathbb P^1\longrightarrow\operatorname{Gr}(2,S_2),
\qquad [\gamma]\longmapsto\operatorname{Ann}(\gamma)_2.
\tag{6.2}
\]

For positive-second-label coefficients the common-factor reduction
in [the companion body note](quadratic-shadow-four.md) shows that
a common factor in the two quadratic annihilators would give a
linear annihilator, hence quadratic rank at most three. Therefore
every fiber of (6.2) consists of coprime quadrics and defines a
complete intersection of length four.

The same companion note proves that such a complete intersection
annihilates no critical component with second label $b\ge4$.
Thus the remaining source has only $b=2$ components, with scalar
depth parameter $s\ge1$. For clarity about mixtures, any nonzero
projection onto a body type and a functional on its symplectic
factor is injective on $\mathcal S$, by
[the projection lemma](scalar-four-shadow.md). Its joint quadratic
target cannot be three dimensional, by the preceding complete
shadow-three classification, so it is four dimensional and the
projection of $T$ to it is an isomorphism. Consequently all
nonzero such projections have the same quadratic annihilator
map (6.2).

It is therefore enough to understand a two-plane in the sum of
the second-label-two channels, all of whose members have quadratic
rank four, with joint target dimension four and coprime quadratic
annihilators.

The [four-point orbit theorem](four-point-orbits.md), using the
exact factor criterion in Proposition 7.1 below, excludes this
entire possibility. For each fixed depth, the eligible complete
intersections form two explicitly classified orbits. Each orbit
is closed inside the coprime-pencil open and contains no complete
curve. Only finitely many depths occur for fixed $q$. Thus the
map (6.2) from the complete irreducible parameter line is constant.
That contradicts degree $-4$ of the kernel bundle in (6.1), since
a fixed annihilator two-space gives a trivial kernel bundle.
This argument retains all mixtures of depths and multiplicities.

Consequently the full actual $c(K)=8$ rank-two stratum is absent.
Together with the preceding response-nine closure, the resulting
necessary response bound is

\[
\boxed{
c(K)\le7
\quad\text{for every actual rank-two raw source, }q\ge9\text{ odd}.
}
\tag{6.3}
\]

### The surviving four-shadow stratum has a four-response member

More generally suppose a rank-two raw source has joint quadratic
shadow exactly four, without prescribing $c(K)$. The scalar-plane
theorem and first-interior injection remove every scalar
projection. The higher-label theorem in
[quadratic-shadow-four.md](quadratic-shadow-four.md) removes all
$b\ge4$ projections. Thus only $b=2$ components remain.

If every nonzero coefficient had rank four, the common-factor
reduction would make every quadratic annihilator coprime, and
the same four-point orbit theorem would exclude the plane.
Therefore some nonzero coefficient has rank three. Proposition
5.2 applies to a basis starting with that member and gives

\[
\boxed{
\dim S_2\mathcal S=4
\quad\Longrightarrow\quad
\text{some complementary auxiliary member has }w(B)=4.
}
\tag{6.4}
\]

In particular (6.4) again yields $c(K)\le7$. It does not exclude
all four-shadow raw sources and does not raise the general
quadratic-shadow lower bound from four to five.

## 7. Exact four-point factor criterion for the b equals two residual

Fix $s\ge1$ and a complete intersection
$\Gamma=V(q_1,q_2)\subset\mathbb P(S_1^*)$ of two coprime
quadrics. Set $W=\langle q_1,q_2\rangle$ and $R=S/(W)$.
Let $M=M_{a,2}$, whose critical degree is $s$ and whose socle
degree is $2s+2$.

Choose a linear form $\ell_0$ nonzero at every point of the finite
scheme $\Gamma$. Normalize homogeneous sections by its powers and
write

\[
A=H^0(\Gamma,\mathcal O_\Gamma),\qquad
U=R_1/\ell_0\subset A.
\]

Then $\dim A=4$, $\dim U=3$, $1\in U$, and
$R_j/\ell_0^j=A$ for $j\ge2$. Let $p\in A\otimes
\operatorname{Sym}^2H^*$ be the universal nonzero binary quadratic
represented by the coefficient point of $\Gamma$ after this
normalization.

**Proposition 7.1.** Up to the fixed one-dimensional twists, there
is an exact vector-space identification

\[
\boxed{
\operatorname{Ann}_{M_s}(W)
\simeq
\left\{F\in\operatorname{Sym}^{2s+4}H^*:
F\otimes1\in
p^{s+1}\bigl(A\otimes\operatorname{Sym}^2H^*\bigr)
\right\}.}
\tag{7.1}
\]

Thus a nonzero actual body coefficient requires one **constant**
binary form $F$ divisible by the universal $p^{s+1}$ over the
entire scheme algebra, including all nilpotents.

### 7.1 The needed Frobenius pairing, with no reduced replacement

There is, up to scale, a unique linear functional $\lambda:A\to
\mathbb C$ with $\ker\lambda=U$. Its pairing

\[
(a,b)\longmapsto\lambda(ab)
\tag{7.2}
\]

is nondegenerate.

Here is a filtered proof. Dehomogenize the two quadrics using
$\ell_0=1$. Their leading binary quadratic parts have no common
projective zero: such a zero would be a point of $\Gamma$ on
$\ell_0=0$. They form a homogeneous regular sequence. The
associated graded algebra of $A$, for affine polynomial degree,
is therefore their Artin complete intersection, with Hilbert
function $(1,2,1)$. To check equality rather than a quotient,
the natural surjection from that homogeneous complete
intersection onto the associated graded algebra has dimension
four on both sides.

The functional $\lambda$ reads the top filtered quotient
$A/U$. For every nonzero $a$, choose in the graded Gorenstein
algebra a complementary-degree element pairing nontrivially
with its leading term. A lift $b$ then satisfies
$\lambda(ab)\ne0$. This proves (7.2), including nonreduced
complete intersections. Since $\lambda(U)=0$ and $1\in A$,

\[
U^\perp=\mathbb C\,1.
\tag{7.3}
\]

### 7.2 Dualizing the complete actual relation

At the degree $s+2$ complementary to the critical degree $s$,
the full actual presentation after quotienting by $W$ is

\[
U\otimes\operatorname{Sym}^{2s+4}H
\xrightarrow{\ \mathcal C_p\ }
A\otimes\operatorname{Sym}^2H
\longrightarrow(M/WM)_{s+2}\longrightarrow0.
\tag{7.4}
\]

The first coefficient degree is one, which is exactly why the
three-dimensional subspace $U$ rather than all of $A$ occurs.
The middle coefficient degree $s+2\ge3$ is already the whole
scheme algebra.

Dualize (7.4) by the Frobenius pairing (7.2). The actual dual
Cartan evaluation is polynomial multiplication by $p^{s+1}$.
An element $a\in A\otimes\operatorname{Sym}^2H^*$ is orthogonal
to the image if and only if every binary coefficient of
$p^{s+1}a$ lies in $U^\perp$. By (7.3), this is precisely

\[
p^{s+1}a=1\otimes F
\tag{7.5}
\]

for a constant binary form $F$ of degree $2s+4$.
Multiplication by $p^{s+1}$ is injective over $A$: locally
choose a binary coordinate in which a leading coefficient of
the residue quadratic is nonzero, hence a unit, and compare
leading terms. Thus $a\ne0$ is equivalent to $F\ne0$.
Finally the actual body pairing identifies the dual cokernel
of (7.4) with the left side of (7.1). This proves the
proposition using the full actual relation.

### 7.3 Four reduced points are excluded, but nilpotents matter

If $\Gamma$ consists of four distinct points represented by
binary quadratics $p_1,\ldots,p_4$, then (7.1) says that
$\operatorname{lcm}(p_1,\ldots,p_4)^{s+1}$ divides a form of
degree $2s+4$. Four distinct quadratic divisors have least
common multiple of degree at least four: a binary divisor of
degree at most three has at most three distinct degree-two
subdivisors. But

\[
4(s+1)>2s+4\qquad(s\ge1).
\]

Hence the annihilator is zero for four reduced points.

There are genuine nonreduced individual exceptions. For example
take $p_0=XY$ and $F=(XY)^{s+2}$. In local root coordinates
$p=(X-uY)(Y-vX)$, the exact local factor scheme for
$p^{s+1}\mid F$ has ideal $(u^2,v^2)$ and length four.
This yields a nonzero coefficient annihilator by (7.1).
It is not a rank-two raw source and supplies no coefficient
plane with a fixed four-dimensional target.

The universal factor criterion (7.1) is the interface used by
the companion [complete orbit classification](four-point-orbits.md).
Its treatment of the nonreduced schemes, followed by the
fixed-target bundle argument, closes the constant-rank-four
family as explained in Section 6. Replacing the nonreduced
scheme by four reduced points would discard genuine individual
body coefficients and would not justify that closure.

## 8. Scope

The new actual source conclusions are the exclusion of the
entire response-eight stratum, the bound (6.3), and the precise
four-response condition (6.4) on any surviving four-shadow
plane. Proposition 7.1 supplies the full nonreduced interface
needed for the companion orbit theorem.

General lower-response rank-two sources, higher coefficient
ranks, and the full second compound remain open. All assertions
concern full actual modules and the same net. No eta boundary,
incoming image, primitive correction, or higher corrected-
differential term is removed here, and no finite physical-
parameter rank test is used.

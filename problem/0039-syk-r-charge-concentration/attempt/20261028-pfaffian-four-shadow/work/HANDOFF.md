# Handoff: response eight and zero-pairing secants are closed

Date: 2026-10-28. Read [ATTEMPT.md](../ATTEMPT.md) and
[RESULT.md](../output/RESULT.md). The full second compound, first wall,
and all-parameter generic RC remain open.

## 1. Do not restart the response-eight branch

For every odd $q\ge9$, the entire coefficient-rank-two raw stratum
with $c(K)=8$ is excluded on a common nonempty actual-net open.
The preceding response-nine exclusion is retained. Every surviving
rank-two raw source must satisfy

\[
\boxed{
c(K)\le7,\qquad w(A)\ge4\ (A\ne0),\qquad
c(K)\le3+\min_{0\ne A\in K}w(A).
}
\tag{1.1}
\]

The completed proof chain is:

1. The correlated response inclusion at $c(K)=8$ forces a fixed
   four-dimensional joint quadratic target and $D_a=\ker C_K$.
2. Every scalar depth $s\ge3$ has joint quadratic shadow at least
   five on a two-plane. The full first-interior channel was already
   excluded by the preceding actual compound theorem.
3. Two coprime quadratic annihilators kill no critical $b\ge4$
   component. A non-scalar constant-individual-rank-three coefficient
   space has a common singular annihilator; the exact binary window
   excludes its raw source. Only $b=2$, $s\ge1$, remains.
4. Even one rank-three coefficient in a response-eight source
   forces a complementary auxiliary member with $w(B)=5$.
   Multiplication by its singular annihilator produces a genuine
   middle-degree five-quadric obstruction. The complete middle
   classification and inherited bare-channel trace determinant force
   a common annihilator, contradicting actual binary injection.
5. The constant-rank-four residual gives a complete parameter line
   of coprime four-point ideals. The full nonreduced factor criterion
   puts them in finitely many explicit closed orbits. No such orbit
   contains a complete curve. The annihilator would be constant,
   contradicting the actual kernel bundle's degree $-4$.

The proofs are
[scalar-four-shadow.md](scalar-four-shadow.md),
[quadratic-shadow-four.md](quadratic-shadow-four.md),
[response-eight-geometry.md](response-eight-geometry.md), and
[four-point-orbits.md](four-point-orbits.md).

The conclusion is $c(K)\le7$. It does **not** increase the universal
joint quadratic-shadow lower bound from four to five.

## 2. The focused four-shadow residual

If an actual rank-two raw source has joint quadratic target
dimension four, its entire coefficient plane is in $b=2$.
The four-point orbit theorem forces some member $\alpha$ to have
quadratic rank three, with $L\alpha=0$ for a singular body form $L$.

Write $a=A\otimes\alpha+B\otimes\beta$. The four-dimensional actual
$D_a$ has a three-dimensional projection to its $A$ coordinate.
Its one-dimensional projection kernel lies in $\ker C_B$, so
$w(B)\le5$. The same middle-degree proof excludes $w(B)=5$ without
requiring $D_a=\ker C_K$. The inherited floor gives the exact
remaining condition

\[
\boxed{
w(B)=4,\qquad W_B(L\beta)=0,\qquad \dim W_B=4.
}
\tag{2.1}
\]

This is a concrete next target. The proved hyperplane lemma handles
five quadratic relations and cannot be substituted into (2.1).
One route is to classify middle-degree four-quadric annihilators
while retaining the actual span $W_B$. Another is to classify the
four-response bivectors of a generic actual net that can occur as
this complementary member. Do not assume without proof that every
four-response bivector is decomposable.

For $c(K)=7$, the joint quadratic target has dimension four or five:
it is at least four and lies in the five-dimensional kernel of
$C_K$. The four-dimensional branch has (2.1). The five-dimensional
branch may contain body types removed only under the four-shadow
hypothesis, and requires a separate argument.

Every branch still satisfies the literal inclusion

\[
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\tag{2.2}
\]

An auxiliary parameter count alone is not a substitute for it.

## 3. A complete common-annihilator model for all required compounds

For every actual body module $M_{a,b}$, put $s=r-a-b$ and take a
singular body form $x$. The exact free window is

\[
\operatorname{Ann}_x(M_{a,b})_{s+t}
\cong\mathbb C[y,z]_t^{\,s+1},\qquad 0\le t\le b,
\tag{3.1}
\]

with zero annihilator below degree $s$. It commutes with multiplication
through the whole displayed window. Its generators and absence of
relations are derived from the complete Cartan matrix and the first
syzygy shift; this is not the old $s=0$ special realization.

For the $k$th compound, body source degree $2r-k$, and spectator
sector $\varepsilon=0,1$, the source polynomial degree is

\[
d=(b-k-\varepsilon)/2<h-k+1.
\]

Both source and target lie in (3.1). The saved every-line binary
compound gap therefore applies to the restriction of the same net.
For every $1\le k\le h$, the entire source killed by a common
nonzero body form is excluded, with all coefficient ranks,
multiplicities, and spectator terms. The statement holds
simultaneously for every singular form on the constant-corank-one
open. Nonsingular source annihilators are zero by Lefschetz.

This supplies a uniform source theorem for the higher-compound
route. It does not show that arbitrary compound kernels possess
such an annihilator, so it does not establish the complete
injections required by the corrected differential.

The same body note proves that every non-scalar coefficient space
whose nonzero members all have individual quadratic rank three
has one common singular annihilator. The proof first works on
each parameter line; uniqueness then gives the same annihilator
on an arbitrary-dimensional coefficient space. Its actual raw
sources are consequently excluded at every coefficient rank.

## 4. Pfaffian tangent and secant members with the wedge condition

For every odd $q\ge11$, the combined previous and current theorems
exclude all rank-two raw sources on

\[
K=\langle A_0,B\rangle,\qquad A_0\wedge B=0,
\]

where $A_0$ is a Pfaffian tangent bivector or
$P(t_1)\wedge P(t_2)$ for distinct coefficient points. Both values
of the secant scalar pairing are now covered.

The newly completed
[zero-pairing proof](zero-pairing-secant.md) retains the enlarged
inverse-image three-spaces. Its nonexceptional branch forces a
marked $3\to5$ compression. At the totally isotropic $q=11$
boundary, actual minor compatibility imposes two further
conditions and restores positive codimension.

The double exceptional branch has the exact bridge equations

\[
\Omega_xw=\Omega_yu,\qquad \Omega_zs=\Omega_yv.
\tag{4.1}
\]

If the four vectors are independent, their image under the three
actual forms spans at least seven dimensions. The complete
marked $4\to6$ incidence has bad codimension at least $2q-21$,
including all sixteen marking parameters. The true compound
then gives $c(K)\ge8$, while its secant member has four responses
and requires $c(K)\le7$ for a raw source.

Still open are other decomposable support lines, pencils with
$A_0\wedge B\ne0$ even for a tangent or secant member, and pencils
with no decomposable member. The established whole Grassmann-pencil
closure is unchanged.

The old actual structured family with $8\le c(K)\le9$ still
disproves a blanket auxiliary assertion $c(K)\ge10$.
It has no raw source and is not an RC counterexample.

## 5. Nonreduced four-point data that can be reused

For second label two, depth $s\ge1$, and $m=s+1$, the exact
criterion for a coprime quadratic annihilator is one constant
binary form $F$ satisfying $F\in p^m\operatorname{Sym}^2H$ over
the entire four-point algebra. With $p=uX^2+aXY+bY^2$, the two
complete intersection types are

\[
\begin{array}{c|c|c}
\text{support}&F&\text{quadratic ideal}\\\hline
XY&(XY)^{m+1}&\langle u^2,b^2\rangle\\
X^2&X^{2m+2}&
\langle b^2,ub-\frac{m+2}{6}a^2+\ell ab\rangle.
\end{array}
\tag{5.1}
\]

The symbol $b$ in this display is a coefficient coordinate.
Both rows represent genuine nonreduced body annihilators.

The full null pure-power factor algebra has length six and is

\[
\mathbb C[a,b]/
\left(
ab-\frac{m+2}{6}a^3,\quad
b^2-\frac{(m+2)(m+1)}{12}a^4
\right).
\tag{5.2}
\]

Its basis is $1,a,a^2,a^3,a^4,b$, and $a^5=0$. Its length-four
complete intersection quotients are exactly the curvilinear
family in (5.1). Reduced support alone would lose these classes.

The two orbit compactifications are explicit divided Plücker
systems on $\mathbb P^1\times\mathbb P^1$ of bidegrees $(3,3)$
and $(5,1)$. Their diagonal images have a common quadratic
factor, so there are no omitted coprime boundary orbits.

## 6. Eta, higher ranks, and the first wall

The inherited $k=1$ theorem holds for odd $q\ge7$ in body degrees
at most $q$. Full cubic target primitive elimination and actual
rank-one raw-source exclusion hold for odd $q\ge9$. Their ranges
are unchanged.

Full $\eta$ does not preserve body types. A compound image
equal to an $\eta$-boundary must still pass through the full
cubic-primitive theorem and spectator reduction before any
new raw-source exclusion is applied.

The actual coefficient-span incidence for surviving rank-two
strata and every higher coefficient rank remains. Keep the
complete evaluation $\dim(\mathcal S\wedge\Lambda^4W)$, the
spectator, the exact fourth/third shadow budget, and all
same-matrix relations. Dimensions of the small auxiliary
orbits do not bound the actual Grassmann image of coefficient
spans by themselves.

The saved
[corrected-differential bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
retains all low incoming images, $\eta$-boundaries, primitive
corrections, and higher terms. Simultaneous full injection of
all required compounds is sufficient by scalar dilation.
A single compound only yields its exact Schur residual.
The present all-compound common-annihilator theorem is a
partial source theorem and does not meet the full hypothesis.

No larger-$N$ induction should use the first wall as a proved
premise. This batch gives no generic RC counterexample, complete
first-wall vanishing, or finite physical-parameter rank certificate.

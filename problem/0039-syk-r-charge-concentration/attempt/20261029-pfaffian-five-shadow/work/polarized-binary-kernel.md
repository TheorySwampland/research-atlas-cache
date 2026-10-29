# The exact polarized second-compound kernel of a binary pencil

Date: 2026-10-29. Status: proved for every constant-corank-one binary
alternating pencil. This identifies a necessary actual auxiliary source
space; it does not assert that the remaining ternary equations vanish.

## 1. Statement with the original two matrices

Let \(\dim U=2h+1\), and let \(X,Z:U\to U^*\) be alternating
maps such that every projective member of \(yX+zZ\) has rank
\(2h\). Define the literal polarization

\[
\mathcal P(X,Z)(u\wedge v)
=Xu\wedge Zv+Zu\wedge Xv.
\tag{1.1}
\]

Let \(F\subset U\) be the span of the Pfaffian curve of this
binary pencil. The preceding binary bundle theorem, or Section 2
of [the new line-rigidity proof](response-seven-auxiliary.md), gives
\(\dim F=h+1\), and both \(X\) and \(Z\) vanish on
\(\Lambda^2F\).

**Theorem 1.1.** The entire polarized kernel is contained in
\(\Lambda^2F\), and has dimension \(h\):

\[
\boxed{
\ker\mathcal P(X,Z)\subset\Lambda^2F,\qquad
\dim\ker\mathcal P(X,Z)=h.}
\tag{1.2}
\]

An explicit basis is given in Section 4. This is a statement about
the two actual members, with no independent compound coefficients.
The endpoints \(X,Z\) may be any two independent members of a
fixed constant-rank pencil.

## 2. The cross block follows directly from the Pfaffian curve

Choose a basis \(f_0,\ldots,f_h\) of \(F\) such that the
Pfaffian polynomial, up to a nonzero common scalar, is

\[
P(y,z)=\sum_{i=0}^h(-1)^i y^{h-i}z^i f_i.
\tag{2.1}
\]

This is possible because its linear system on the coefficient line
is the complete degree-\(h\) system. Choose any complement
\(G\) of \(F\) in \(U\). Since \(F\) is isotropic for the
pencil, \((yX+zZ)F\subset F^\perp\simeq G^*\).

The linear syzygies of the coefficient vector in (2.1) are exactly
the \(h\) independent rows

\[
z f_i^*+y f_{i+1}^*,\qquad 0\le i<h.
\tag{2.2}
\]

For completeness, write any linear row as
\(\sum_i(a_i y+b_i z)f_i^*\). Pairing it with (2.1) gives
\(a_0=b_h=0\) and \(a_{i+1}=b_i\), which proves (2.2).
The actual cross block has rank \(h\) at every point, so its
\(h\) rows give a basis of this syzygy space. Choose the dual
basis \(g_0^*,\ldots,g_{h-1}^*\) accordingly. Then

\[
Zf_i=g_i^*,\qquad Xf_i=g_{i-1}^*,
\tag{2.3}
\]

with every out-of-range vector defined to be zero. By skewness,
the \(F^*\) components of the other columns are

\[
(Zg_j)_{F^*}=-f_j^*,\qquad
(Xg_j)_{F^*}=-f_{j+1}^*.
\tag{2.4}
\]

The \(G^*\) components of \(Xg_j,Zg_j\) are arbitrary and
remain present. No assertion that their skew blocks vanish is
needed anywhere in the proof.

## 3. Elimination of the other two auxiliary blocks

Decompose an arbitrary bivector as

\[
C=C_{FF}+C_{FG}+C_{GG}.
\tag{3.1}
\]

The \(\Lambda^2F^*\) component of \(\mathcal P(X,Z)C\)
comes only from \(C_{GG}\). Its map is

\[
g_i\wedge g_j\longmapsto
f_i^*\wedge f_{j+1}^*+f_{i+1}^*\wedge f_j^*.
\tag{3.2}
\]

It is injective. Identify a bivector with its antisymmetric
bivariate polynomial, sending \(g_i\wedge g_j\) to
\(u^iv^j-u^jv^i\). Formula (3.2) becomes multiplication by
\(u+v\), into the space with each exponent at most \(h\).
There is no truncation, so polynomial multiplication is injective.
Thus a vector in the full kernel has \(C_{GG}=0\).

With this established, the \(F^*\wedge G^*\) component of the
response comes only from \(C_{FG}\). Its map is

\[
f_i\wedge g_j\longmapsto
f_j^*\wedge g_{i-1}^*+f_{j+1}^*\wedge g_i^*.
\tag{3.3}
\]

This map is an isomorphism. To check its kernel explicitly, let
\(a_{ij}\) be the coefficient of \(f_i\wedge g_j\), for
\(0\le i\le h\), \(0\le j<h\). The coefficient of
\(f_k^*\wedge g_l^*\) is

\[
a_{l+1,k}+a_{l,k-1},
\qquad 0\le k\le h,\quad0\le l<h,
\tag{3.4}
\]

again with out-of-range entries zero. At \(k=0\) this gives
\(a_{i0}=0\) for \(i\ge1\). The recurrence gives
\(a_{ij}=(-1)^i a_{0,j-i}\) when \(j\ge i\), and zero
otherwise. At \(k=h\), it gives \(a_{l,h-1}=0\) for every
\(l=0,\ldots,h-1\), hence all the remaining top-row entries
vanish. Domain and target of (3.3) both have dimension
\(h(h+1)\), proving the isomorphism.

The arbitrary skew blocks retained after (2.4) cannot affect
either elimination: their possible contributions to the second
step came from the already zero \(C_{GG}\). Therefore every
kernel vector belongs to \(\Lambda^2F\), as asserted.

## 4. The complete remaining h-dimensional kernel

On \(\Lambda^2F\), the map is exactly

\[
f_i\wedge f_j\longmapsto
g_{i-1}^*\wedge g_j^*+g_i^*\wedge g_{j-1}^*.
\tag{4.1}
\]

It is the transpose of (3.2), up to an irrelevant common sign,
under the natural coefficient pairings. Consequently it is onto
\(\Lambda^2G^*\), and its kernel dimension is

\[
\binom{h+1}{2}-\binom h2=h.
\tag{4.2}
\]

There is also a literal recurrence description. Extend the
coefficients \(c_{ij}\) antisymmetrically. The equations are

\[
c_{a,b+1}+c_{a+1,b}=0,
\qquad 0\le a<b<h.
\tag{4.3}
\]

On an even-index-sum diagonal the central equation forces all
coefficients to be zero. Each odd-index-sum diagonal has one
free coefficient. A basis is therefore

\[
\boxed{
C_j=\sum_{i=\max\{0,2j+1-h\}}^j
(-1)^i f_i\wedge f_{2j+1-i},
\qquad 0\le j<h.}
\tag{4.4}
\]

Every term in a fixed \(C_j\) uses disjoint basis pairs, so

\[
\operatorname{rank}C_j=2\min(j+1,h-j).
\tag{4.5}
\]

In particular this polarized kernel contains nondecomposable
bivectors when \(h\ge3\). A mixed quadratic relation cannot
be treated as a square relation, whose kernel is
\(P(t)\wedge U\).

## 5. Application to the exact depth-one five-shadow systems

Use the literal coefficient convention

\[
\Lambda^2\Omega(x,y,z)=
x^2M_{xx}+xyM_{xy}+xzM_{xz}
+y^2M_{yy}+yzM_{yz}+z^2M_{zz}.
\tag{5.1}
\]

The [depth-one five-shadow calculation](five-shadow-planes.md)
leaves, after excluding a rank-three positive-label member, two
normal coefficient planes. Their exact equations include

\[
\left(\epsilon M_{zz}-\frac53M_{xz}\right)C=0,
\qquad \epsilon\in\{0,1\}.
\tag{5.2}
\]

Set \(X=\Omega_x\), \(Z=\Omega_z\) and
\(Z'=\frac\epsilon2 Z-\frac53X\). Then the operator in
(5.2) is exactly \(\mathcal P(Z,Z')\), since
\(\mathcal P(Z,Z)=2\Lambda^2Z\). The two matrices \(Z,Z'\)
are independent and span the same coefficient line \(y=0\).
Theorem 1.1 therefore gives the necessary restriction

\[
\boxed{
C\in\Lambda^2F_{\{y=0\}},\qquad
C\in\ker\mathcal P(Z,Z'),\qquad
\dim\ker\mathcal P(Z,Z')=h.}
\tag{5.3}
\]

The kernel basis in (4.4) is taken in Pfaffian coordinates
adapted to the two endpoints \(Z,Z'\). It is not the same
basis for both values of \(\epsilon\) without that change.
All the other same-net equations in the five-shadow note must
still hold. The restriction (5.3) does not solve them and does
not give a generic raw source or a generic RC counterexample.

The entire argument is uniform in \(h\), is deterministic once
the actual binary constant-rank condition holds, and uses no
finite physical-parameter rank experiment.

# Strict split-facet normalization in arbitrary rank

At external corank one, \(n=k+5\), the normalized source-fiber residue
on a strict split facet extends to every rank \(k\). Both complementary
arcs are nonempty. Strictness means the ranks and ordered source minor
pattern below, on the isolated physical wall. There is a nonempty
such open wall patch for each split type and each positive external
matrix. This replaces the rank-four end-ray argument, not the
analysis of degenerate or higher-corank fibers.

## The normal cone

Let \((A,P,B,Q)\) be the cyclic order of the two complementary arcs
and the two omitted adjacent pairs. Write \(|A|=a, |B|=b\), so
\(a+b=k+1\), with deficient ranks \(a-1,b-1\).
Require every ordered maximal minor avoiding both full deficient arcs
to be positive. Rotate so \(A\) is first, using the usual rank-\(k\)
twisted cyclic shift on source columns. The rank variation of \(A\)
is the variation of its unique dependent combination, taken modulo
the span of \(A\). It is a vector \(u\) in a \(b\)-dimensional quotient.
Adjoining an oriented basis of \(a-1\) columns of \(A\) gives
quotient columns \(d_1,\ldots,d_{b+4}\) in the order \((P,B,Q)\).
Their only vanishing ordered maximal minor is \(B\), which has rank
\(b-1\). The derivative of the source minor on \(A\cup J\) is
\(\det(u,d_J)\) with one common positive orientation convention for
\(u\). In this rotated chart all \(A\) columns precede \(J\);
the formula follows by expanding the dependent combination.
Converting a cyclic ordered \(k\)-minor to its ordinary increasing
order moves \(q\) columns across \(k-q\) columns and contributes
\((-1)^{q(k-q)}=(-1)^{q(k-1)}\); this is precisely the
source seam twist. After rotation the tests on \(u\) therefore
have the same ordered signs even for crossing cyclic windows.

Put \(N=b+4\). The \(b\) active cyclic tests through \(A\) are
\[
 \omega_j(u)=\det(u,d_1,\ldots,d_j,d_{N-b+2+j},\ldots,d_N),
 \qquad 0\le j\le b-1 .
\]
Testing on \(d_{i+1}\) for \(0\le i\le b-1\) gives zero when \(j>i\)
and a nonzero diagonal: the \(b\) determinant columns on the
diagonal include at least one endpoint, hence cannot be \(B\).
The test on the other arc gives \(a\) independent coordinates
on its independent rank variation.

**All ordered tests are nonnegative in the cyclic cone.**
First suppose the \(d\) frame is positive. For sufficiently small
\(\epsilon>0\), \(u_\epsilon=\sum_i(-\epsilon)^{i-1}d_i\) is a
positive extension on the left. In \(\det(u_\epsilon,d_J)\) the
first nonzero term is indexed by the smallest \(i\notin J\), since
every \(i\) below it is in \(J\). Sorting \(d_i\) past those \(i-1\)
columns makes the leading coefficient positive. Now join \(u_\epsilon\)
to any \(u\) with strictly positive \(\omega_j\). All cyclic interval
minors in \((u_t,d_1,\ldots,d_N)\) stay positive, since the minors
containing \(u_t\) are the tests and the others are minors of \(d\).
At a first exit from positivity all ordered minors would still be
nonnegative. Every cyclic interval then belongs to the matroid, so
the minimum basis in each cyclic order is its first interval.
This is the top Grassmann necklace and forces the top positroid by
[Postnikov, Theorems 3.3 and 3.8](https://math.mit.edu/~apost/papers/positive_Grassmannian.pdf).
This rules out a first zero. For the given \(d\) approximate by
positive frames, for example by a short totally positive right flow.
Strict \(\omega_j\) persist through approximation, so the ordered
tests are weakly nonnegative on taking the limit. For a boundary
\(u\), approximate it by points with strict \(\omega_j\), using the
independence just proved.

**The tests on the complementary arc are strictly positive.**
For \(b\ge2\) let \(H=\operatorname{span}(d_B)\). Suppose a nonzero
cone vector \(u\) lies in \(H\). Choose ordered bases \(J_0,J_1\) of
\(H\), the former from \(B\) and the latter from \(B\cup\{u\}\)
with \(u\) first. Let \(d_L,d_R\) lie strictly before and after \(B\)
in the \(d\) frame. Both lie outside \(H\), because an ordered
maximal minor using either with a basis from \(B\) is strict.
The ratio \(\det(d_L,J_i)/\det(d_R,J_i)\) is independent of the
ordered basis of \(H\) and nonzero. In the augmented nonnegative
frame, moving \(d_R\) to first position always contributes
\((-1)^{b-1}\); moving \(d_L\) to first position contributes \(+1\)
for \(J_0\) and \(-1\) for \(J_1\), where it passes \(u\).
The four ordered determinants are positive, by nonnegativity and
nonvanishing. This gives opposite ratio signs, a contradiction.
Each \(B\setminus\{\ell\}\) is a basis of \(H\), by extending it with
one endpoint and using positivity. Thus \(\det(u,d_{B\setminus\{\ell\}})>0\)
for every nonzero cyclic cone vector and every \(\ell\in B\).
For \(b=1\) the conclusion is the single condition \(u>0\).

## The normalized open wall

Write \(L_i\) for the \(k+1\) active cyclic minors from the two arcs.
Every vanished source maximal minor contains exactly one full arc,
so its first variation is a nonnegative combination of \(dL_i\).
This variation is nonzero: each set \(J\) of \(b-1\) quotient
columns can be completed to a maximal minor other than \(B\)
(and symmetrically for the other arc). Thus the strictly positive
cyclic direction opens all the source minors at once. Each active
normal ray also opens a complementary minor in \(I=A\sqcup B\)
by the strict test. Consequently the physical bracket with the
positive Cauchy–Binet sign satisfies \(dw=\sum_i q_i\,dL_i\),
with every \(q_i>0\).

The [split fiber argument](corank-one-facet-profile.md) applies in
rank \(k\): the alternating external kernel has nonzero pairing
with each block's one-dimensional dependence, so a tangent
vertical shift must lie in \(\operatorname{span}C_A\cap
\operatorname{span}C_B=0\). The argument also gives a unique
nonnegative lift on this isolated split stratum. The strict source
stratum thus maps locally diffeomorphically onto the physical
wall; it has codimension \(k+1\) before projecting along \(k\)
affine fiber directions. For the normal pencil choose a strict
opening with \(L_i=w a_i+O(w^2)\), \(a_i>0\). The active fiber
matrix \(G\) has rank \(k\), \(Gq=0\), and \(q\cdot a=1\).
Use the same positive coarea change of variables as in the
rank-four note: scale the \(k+1\) active duals by \(w^{-1}\)
and cost \(w^k\) for the \(k\) fiber constraints. Solving the
constraints with any active index \(j\) omitted gives the
simple-pole coefficient
\[
 \frac{q_j}{|\det G_{\widehat j}|\prod_{\ell\ {\rm strict}}L_\ell}.
\]
There are four unscaled strict duals; the positive section values
bound their integral by an exponential, and the positive rate of
the uneliminated active dual does the same for it. The normal
Jacobian in the matching source gauge is
\(|\det G_{\widehat j}|/q_j\) by the cofactor identity and
\(q\cdot a=1\). Thus this is precisely the degree-one pushforward
of the normalized \(k+1\)-fold source residue in the induced
relative orientation.

To see reachability for each \(Z\), put positive \(k\times(k+3)\)
columns in the order \(A',P,B',Q\) with lengths \(a-1,2,b-1,2\).
Expand the \(A'\) and \(B'\) blocks by rectangular matrices with
strict maximal minors, making blocks of lengths \(a,b\)
(use a zero column for rank zero). Block Cauchy–Binet makes exactly
the minors avoiding both full arcs positive. A \((k+1)\)-element
complement contains no strict \(k\)-minor only if it contains both
arcs, hence only for \(I=A\sqcup B\). The omitted pair-of-pairs is
therefore the only physical wall at this point. Adjoining any
omitted column to a basis of the complement gives a strict
\(k\)-minor, so the four coefficients of the supported line are
nonzero. This reaches the strict split patch and verifies its
nonemptiness without a genericity restriction on \(Z\).

## Boundary of the result

[Lam's closed-ball theorem](https://arxiv.org/html/2612.04015v1#S1.SS1)
is global in \(n\) and concerns the real ambient topological boundary.
The argument here concerns the local normalized residue of the
ambient pushforward at corank one. A topological collar alone gives
neither this determinant normalization nor the recursive algebraic
boundary residues at degenerations.

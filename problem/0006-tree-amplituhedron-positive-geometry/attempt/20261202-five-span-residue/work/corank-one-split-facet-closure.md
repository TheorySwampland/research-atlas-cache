# Closed split facets and a fully recursive singleton-arc family

At \(n=k+5\), \(k\ge2\), fix a physical four-set \(S\) of two cyclic
adjacent pairs. Define its **closed isolated facet** as the closure
in the amplituhedron of the locus where its bracket, and no other
physical bracket, vanishes. For separated pairs let \(A,B\) be the
two nonempty complementary arcs and \(I=S^c=A\sqcup B\).
Then the closed isolated facet is the image of the closed split
positroid with rank deficits \((1,1)\). The normalized physical
residue is its positroid form pushed forward as a rational form on
the physical divisor. **If either arc is a singleton, the closed
facet pair is a positive geometry with its full recursive normalized
residues.** For nonsingleton arcs, equality of rational forms on
the divisor does not prove recursion of the image pair.

## Every isolated lift has the split profile

At an isolated \(S\)-wall point, Cauchy–Binet with all positive
external coefficients implies \(\operatorname{rank}C_I\le k-1\)
for every nonnegative lift. For each \(s\in S\), there is \(i\in I\)
such that \(S-\{s\}+\{i\}\) is a different physical set: for
separated pairs retain the partner of \(s\) and shift its pair
toward the adjoining complementary arc. For a contiguous physical
four-set, rotate to \(1234\): for dropping \(1,2,3,4\) respectively,
use \(2345,\{n,1,3,4\},1245,\{n,1,2,3\}\).
The new complementary set is \(I-\{i\}+\{s\}\), and must have rank
\(k\). This forces \(\operatorname{rank}C_I=k-1\) and every
\(s\)-column transverse to the span of \(C_I\).

We also need that the external kernel line does not lie in the
exterior rowspace. In a rotated source frame choose the usual
twist so the omitted pairs are not split at the seam. The external
kernel \(\kappa\) alternates, by ordered external maximal minors.
It can be taken alternating also after rotation: a simultaneous
rank-\((k+4)\) column twist has the same sign as the rank-\(k\)
twist. Since every omitted block between successive exterior
indices has even length, the restricted vector \(\kappa_I\)
strictly alternates on the \(k+1\) ordered coordinates of \(I\).
Orient a row basis of the exterior rowspace by extending each
exterior basis \(J\) with any one fixed transverse \(s\in S\).
The same determinant expansion as in the
[profile theorem](corank-one-facet-profile.md) shows that flipping
the sign of all coordinates strictly after \(s\) in \(I\) makes
its \((k-1)\)-minors nonnegative, up to one common orientation.
The same flip leaves at least \(k-1\) sign changes on \(\kappa_I\).
By [the sign-variation characterization](https://arxiv.org/abs/1503.05622),
a nonzero vector in a nonnegative \((k-1)\)-plane has at most
\(k-2\) sign changes (after dropping zeros). Hence \(\kappa_I\)
is outside the rowspace. The augmented rank is \(k\),
and the target line in the span of the four omitted columns
has all four coefficients nonzero because each exterior basis
can be extended by every omitted label.

The split profile theorem now applies without a genericity
hypothesis on the isolated locus: both deficiencies are one,
and the nonnegative lift is unique. Let \(P\) be the strict
positroid cell whose positive bases are exactly the \(k\)-sets
avoiding both full arcs. Its nonemptiness and strict wall image
for every positive \(Z\) were verified in the
[all-rank residue chart](corank-one-strict-split-any-rank.md).
By the positroid closure order (equivalently the weak cyclic
interval rank bounds), an exterior lift with the two rank bounds
belongs to \(\overline P\): its allowed bases are contained in
those of \(P\). Since \(p_Z\) is continuous on the nonnegative
Grassmannian, \(p_Z(\overline P)\) is compact, contains every
isolated wall point, and is contained in their closure by density
of \(P\). This proves equality for the closed isolated facet.

## Rational residue and full recursion when one arc is a singleton

The complex positroid variety of \(P\) is irreducible. The target
physical divisor is the irreducible Schubert divisor of \(k\)-planes
meeting the four-column span of \(S\). The strict chart has
dimension \(4k-1\) and maps to an open wall patch, so the projection
dominates that divisor. On its dense generic strict chart, after
fixing the same target frame, a second complex lift is obtained
by adding \(\lambda\kappa\). Each block is at maximum allowed rank
and \(\kappa_A,\kappa_B\) lie outside the corresponding restricted
rowspaces. Retaining that rank under the shift forces
\(\lambda\) to lie in the respective block column span: otherwise
the shift adds an independent row functional \(\kappa\) in an
independent column direction. Those two column spans intersect
trivially at a strict lift, by exterior rank \(k-1\), so
\(\lambda=0\). The transverse chart, or the recovered block
rowspaces as intersections with the fixed augmented exterior
rowspace, yields a degree-one rational map of these irreducible
divisors. The local strict normalized residue identity therefore
extends as a rational form on the target divisor with that
induced orientation.

If \(A=\{a_0\}\), this positroid has \(C_{a_0}=0\) throughout its
complex closure. Deleting \(a_0\) identifies the supporting
Grassmannian with \(\operatorname{Gr}(k,k+4)\), and the remaining
external linear map is invertible by positivity. This is an
algebraic isomorphism of the entire positroid pair onto the
closed facet pair. The known
[positroid positive geometry theorem (Theorem 7.8)](https://link.springer.com/article/10.1007/s11005-024-01854-4)
therefore transports every recursive face and canonical form
with its residue orientation, down to the point units \(\pm1\).
No inference about analogous descending maps with two nonsingleton
arcs is needed. This is a facet result, not the positive-geometry
theorem for the whole amplituhedron.

## Degenerate fibers and the larger bracket zero set

A restriction of a nonnegative plane to a consecutive arc has a
nonnegative rowspace in its actual rank \(r\): take a basis of
the arc's column span and extend it to a full basis by fixed
outside columns. Expanding against that fixed extension compares
all \(r\)-minors with the same orientation and same shuffle sign.
Hence the alternating kernel on either arc never belongs to
its rowspace while its rank is deficient. For any two positive
lifts in the closed split positroid, write their difference as
\(\lambda\kappa\). If on an arc \(\lambda\) were outside the first
column span, a linear functional annihilating that span but not
\(\lambda\) would put the restricted kernel in the second
rowspace. This is impossible. Interchanging lifts shows every
fiber has fixed block ranks and fixed block column spans, so all
its directions lie in their intersection. This also gives
injectivity at degenerate sources whenever the intersection is
zero; it does not prove that this condition holds on every
recursive face. With common orientation all maximal minors are
affine in \(\lambda\), since a double use of the rank-one shift
vanishes. Rank bounds on the blocks amount to additional linear
equalities on those maximal minors. The restricted nonnegative
fibers are thus compact convex polytopes. A common orientation
can be fixed using any positive auxiliary \(k\)-frame with rows
in \(\kappa^\perp\) (take the span of a positive Vandermonde
frame and rescale its columns positively), since its ordered
minors pair positively with every nonnegative lift.

For \(k=2,n=7,S=1245\), take external moment-curve columns
\(Z_j=(1,j,\ldots,j^5)\) and source columns \(C_1=-e_2\),
\(C_3=C_6=C_7=e_1\), all others zero. The lift is nonnegative
and the target has ten physical zeros, including \(1245\).
The singleton arc \(A=\{3\}\) requires a zero at column \(3\)
in the split closure. With
\(\kappa=(1,-6,15,-20,15,-6,1)\), the only aligned shift killing
that column is \(\lambda=-e_1/15\). Its ordered \(15\) minor is
\(-1\) and its \(12\) minor is \(2/5\); no common orientation
makes it nonnegative. The target is in the physical bracket
zero set but not in the closed isolated facet. These signs and
the exchange property are checked by the
[exact replay](../script/check-split-facet-closure.py).

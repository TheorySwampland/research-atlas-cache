# The contiguous corank-one residue in arbitrary rank

Let \(k\ge2\), \(n=k+5\), and let the external data be strictly
positive of size \(n\times(k+4)\). On the physical wall \(1234\), put
\(I=\{5,\ldots,k+5\}\). Suppose at a nonnegative lift the complement has
rank \(k-1\), its augmentation by the external kernel has rank \(k\),
its oriented \((k-1)\)-minors are strict, and every ordered source
\(k\)-minor meeting \(1234\) is strict. Then the strict contiguous
facet calculation is valid in this rank: the exact wall fiber has
dimension \(k-1\), and the local simple residue is the positive affine
pushforward of the ordinary double source residue. In particular
there is such a strict reached patch for **every** positive external
matrix and every \(k\). This generalizes the [rank-four chart](corank-one-contiguous-facet.md),
not the global recursive statement on all of the facet.

## A nonempty patch for each external matrix

Take any strictly positive \(k\times(k+3)\) source matrix \(A\).
Keep the first four columns. Replace the last \(k-1\) columns by
multiplying that block by any totally positive rectangular matrix of
size \((k-1)\times(k+1)\). For example, take powers \(0,\ldots,k-2\)
on strictly increasing positive arguments; the ordered generalized
Vandermonde minors are positive. Cauchy–Binet shows that every mixed
\(k\)-minor is positive, and the exterior has rank \(k-1\) with
strict oriented \((k-1)\)-minors. The strictly alternating external
kernel is not in the exterior row-space: on any \(k\) consecutive
exterior columns, its pairing with the alternating vector of
\((k-1)\)-cofactors has one strict sign. Thus the augmentation has
rank \(k\). The complementary expansion of each physical bracket
has one sign and involves the \(k\)-minors on its complementary
\(k+1\) indices. Every complement other than \(I\) contains a mixed
\(k\)-subset and therefore has strictly nonzero physical bracket.
This argument is independent of the choice of positive external data.

## Normal coordinates and the entire fiber in the strict chart

Let \(\kappa\) be the alternating external kernel. In a fixed local
target frame, a lift changes by \(\lambda\kappa\) with \(k\) free
coordinates \(\lambda\). The top row vanishes on \(I\) at the
reference point, and can be chosen with top entry positive on
column 1. Along the physical wall the augmented exterior has one
row relation within this chart. Use it to choose the top row and
remove its kernel multiple, so it vanishes on \(I\) in the
reference section all along the wall. The bottom \(k-1\) rows
parametrize the exterior. For the transverse coordinate, add
\((-1)^{k+1}x\) to the top of the last exterior column. The
complementary-minor expansion is strictly increasing in this
direction at the strict reference: adding that last column to
a bottom \((k-1)\)-minor contributes with positive sign. The
physical bracket is \(x\) times a positive smooth unit.

There are just two exterior cyclic intervals of size \(k\),
\(5,\ldots,k+4\) and \(6,\ldots,k+5\). Write their minors as \(s\)
and \(L_6\), and write \(T\) for the remaining \(k-1\) shift
coordinates. At the wall both minors are multiples of the top
kernel shift; expanding along the top row gives opposite signs
for those two derivatives, since the kernel alternates, and
all bottom minors are positive at the reference. Each derivative
is independent of \(T\), since a change by the kernel in a bottom
row disappears in the determinant defining the derivative.
In fact, in the fixed target-frame gauge the two minors are exactly
\[
 L_5=s,\qquad L_6=xC(T)-\mu s,\qquad \mu>0,
\]
where \(C(T)\) is the bottom \((k-1)\)-minor on \(6,\ldots,k+4\).
Put \(\rho=\partial_{\lambda_{\rm top}}s\ne0\).
Denote the other \(k+3\) cyclic minors by \(F_j(s,T;x)\).
They and \(C\) are affine in the applicable fiber coordinates by
the rank-one update formula. On the wall a nonnegative source
must have \(s=0\), and the minor using column 1 with \(6,\ldots,k+4\)
implies \(C(T)\ge0\).

The converse uses only two exterior directions. The exterior bottom
frame has a two-dimensional Gale space. Its kernel vectors, after
alternating the exterior coordinates and orienting, have strictly
ordered two-minors by complementary minors of the bottom frame.
The oriented pure exterior \(k\)-minors after adding any top row
are coordinates of one vector in this twisted Gale space: they are
the complementary cofactors of the resulting \(k\times(k+1)\) matrix.
The two endpoint coefficient vectors generate a cone containing
every intermediate coefficient vector as a positive combination.
Indeed for ordered vectors \(u_1,\ldots,u_{k+1}\) with all ordered
two-minors positive, \(u_j\) has coefficients
\(\det(u_j,u_{k+1})/\det(u_1,u_{k+1})\) and
\(\det(u_1,u_j)/\det(u_1,u_{k+1})\) in the endpoint basis.
The endpoint tests are precisely \(L_5,L_6\). At the strict
reference choose \(s=xC(T)/(2\mu)\) for positive small \(x\).
The two endpoint signs open all pure exterior minors, and the
already strict mixed minors stay positive.

For any \(T\) with \(C(T)>0\) and all \(F_j(0,T;0)>0\), the same
choice of \(s\) gives all positive cyclic minors for small \(x>0\).
Join this point in the affine lift fiber to the strictly positive
reference section. Cyclic minors remain positive along the segment.
At a first exit of the nonnegative Grassmannian it would still
have every cyclic interval basis. Its Grassmann necklace would
then be that of the top cell and all bases would be present, a
contradiction ([Postnikov, positroid description](https://math.mit.edu/~apost/papers/positive_Grassmannian.pdf#page=6)).
Letting \(x\downarrow0\), and then using affine interpolation
with the strict point for weak inequalities, identifies the
closed fiber as
\[
 \mathcal P=\{T:C(T)\ge0,\;F_j(0,T;0)\ge0\}.
\]
The fiber is bounded. The external kernel never lies in a
nonnegative source plane: for a positive plane the cofactor
test on \(k+1\) consecutive columns excludes any strictly
alternating vector, and approximating a nonnegative plane by
positive planes preserves any strictly alternating vector
in it under nearby orthogonal projection. Consequently the
image projection is everywhere defined on a compact set.
The chosen target frame gives bounded representatives of
source lifts above its compact small neighborhoods. This
also gives boundedness of \(\mathcal P\), and strict feasibility
gives its full dimension \(k-1\).

## The coefficient

The gradients of the \(k+4\) affine factors \(C,F_j(0,T;0)\)
positively span the \(k-1\) tangent fiber directions by boundedness.
Equivalently they span and have a strict positive relation.
Use the positive affine coarea integral for the ambient cyclic
form, and rescale the dual of \(L_6\) as \(t_6=U/x\). The constraint
in the \(s\)-direction eliminates \(t_5\):
\[
 t_5=\mu U/x-\sum_j (\partial_sF_j)t_j.
\]
There is a \(1/x\) from the rescaled dual, and the shift-coordinate
Jacobian is \(1/|\rho|\). The residual constraints are the
\(k-1\) tangent-gradient equations for \(C,F_j(0,T;x)\). Solve a
fixed full-rank tangent minor and use a continued strict interior
reference point: the exponential rates there stay positive.
The solved inequalities have boundary measure zero from the
strict positive relation, and the eliminated \(t_5\) is positive
in the limit for \(U>0\). Dominated convergence on the independent
nonnegative coordinates therefore gives the coefficient
\[
 \frac1{|\rho|}\operatorname{contour}
 \frac{d^{k-1}T}{C(T)\prod_j F_j(0,T;0)}.
\]
Taking instead the ordinary pair of source residues in \(L_5,L_6\)
gives exactly the same coefficient: the transverse determinant
in coordinates \(s,x\) is \(C(T)\), with the same absolute
gauge factor \(1/|\rho|\). Thus the local orientation is the
one set by increasing the physical bracket, and the residue
has the normalized source coefficient in each rank.

The [exact replay](../script/check-corank-one-contiguous-any-rank.py)
checks strict incidence, the augmentation, the two normal slopes
and actual interior openings for ranks 2 through 6. Rank drops and
complete global boundary recursion are not covered.

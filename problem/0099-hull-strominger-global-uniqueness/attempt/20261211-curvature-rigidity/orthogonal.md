# A nonabelian obstruction from a parallel symmetric form

## Theorem

In the setting of [#99](source.md), suppose the restricted tangent Chern holonomy of a solution preserves a nondegenerate complex symmetric bilinear form. Then the background is flat and the normalized pair equals the reference pair at **every** positive coupling. Only preservation of the form itself is assumed here. Preservation of its projective class alone is a different condition.

The argument below includes the irreducible orthogonal case and does not require the holonomy to be abelian. A key point is that the anomaly fixes the imaginary part of a torsion contraction in an adapted frame.

## Global reduction

Work on the universal cover for the moment. The holonomy hypothesis extends a nondegenerate form to a parallel tensor. Let \(W\) be the finite-dimensional space of all symmetric complex bilinear forms parallel there for the solution's tangent Chern connection. The metric on \(W\) is constant and deck transformations act unitarily by transport of the tensors. This gives a flat unitary bundle on \(X\), with the evaluation map to \(\operatorname{Sym}^2 T^*X\) holomorphic because parallel tensors are holomorphic. For the Ricci-flat Kähler background both bundles carry zero-mean-curvature connections. The Bochner formula applied to the evaluation homomorphism on the compact base makes it parallel for these connections.

Consequently any chosen nondegenerate tensor \(Q\in W\) is parallel for the lifted reference connection as well. For fixed \(\bar y\),
\[
 (x,v,w)\longmapsto Q(R_0(x,\bar y)v,w)
\]
is symmetric in its first two arguments by the Kähler symmetry and antisymmetric in its last two by preservation of \(Q\). Such a trilinear form vanishes, as the two expressions for the transposition of first and last arguments via three adjacent transpositions have opposite signs. Hence \(R_0=0\). As in [the holonomy argument](holonomy.md), the gauge connection is flat, and we may work on a finite torus covering, or on \(\mathbb C^3\) with translation-periodic metric.

We may choose \(Q\) unitary for the lifted solution metric. Indeed at a point take a unitary basis in which the complex symmetric form has positive diagonal singular values. A unitary matrix preserving that diagonal form commutes with the square of the diagonal and is real orthogonal on each equal-value subspace. It thus preserves the symmetric identity matrix in this basis. Extend the latter form by parallelism instead. This tensor is still in \(W\), hence reference-parallel. In fixed linear coordinates it is a constant form and we arrange \(Q=I\). If \(G=(g_{j\bar i})_{ij}\) is the Hermitian matrix on column vectors, unitarity of \(Q\) says
\[
 G^T G=I,\qquad \det G=1 .
\]
Thus the metric is balanced. At any chosen point a **constant complex orthogonal** frame change by \(G^{-1/2}\) arranges \(G=I\) at the point without changing \(Q\) or the flat-coordinate nature of the frame.

## Curvature symmetry

In these coordinates \(A_i=G^{-1}\partial_i G\) is complex skew-symmetric by preservation of \(Q\), and
\[
 (A_i)^k{}_j=\sum_\ell\varepsilon_{k\ell j}M_{i\ell}.
\]
Since \(\det G=1\), the divergence condition for balance gives \(\sum_i(A_i)^i{}_j=0\). This is exactly \(M=M^T\). Both statements hold on the entire coordinate domain. Write \(R_{i\bar j}=-\partial_{\bar j}A_i\), and
\(r_{ijk}=-\partial_{\bar j}M_{ik}\). At the chosen point, \(R_{i\bar j}^\dagger=R_{j\bar i}\) implies
\[
 r_{ijk}=r_{kji},\qquad r_{jik}=-\overline{r_{ijk}} .
\]
The product of those two transpositions has order three. Applying it three times shows \(r=-\bar r\), so \(r\) is purely imaginary and fully symmetric in these three labels.

In particular \(S=\sum_iR_{i\bar i}\) is purely imaginary skew-symmetric. The real \((1,1)\)-form \(*_g\operatorname{Tr}(R_g^2)\), with the conventional factor \(i\) removed to read its Hermitian matrix, has **real symmetric** entries here. Indeed the entries of the curvature coefficient matrices are purely imaginary, hence their quadratic wedge coefficients are real. The star on \((2,2)\)-forms in a unitary frame gives the real complementary-index contractions after removal of the factor \(i\).

## The sign fixed by anomaly

Write \(L=(\operatorname{tr}M)I-M\). In the adapted frame
\[
 T^k{}_{ij}=(A_i)^k{}_j-(A_j)^k{}_i
 =\sum_\ell\varepsilon_{ij\ell}L_{k\ell},\qquad
 s=|T|^2=\operatorname{tr}(LL^\dagger).
\]
The norm sums over \(i<j\). The torsion input Gram matrix in [the metric identity (5)](comparison.md) is
\[
 B_{\bar p q}=\sum_{i,k}T^k{}_{iq}\overline{T^k{}_{ip}}
 =s\delta_{pq}-(LL^\dagger)_{pq}.
\]
Here the symmetry of \(L\) is used. On \((2,2)\)-forms in complex dimension three, \(*P=(\Lambda^2P/2)\omega-\Lambda P\). As \(\operatorname{tr}S=0\), we obtain
\[
 *_g(i\partial\bar\partial\omega)
 =sI-B+S=LL^\dagger+S
\]
as a Hermitian matrix. By the anomaly equation and the preceding curvature symmetry this matrix is real. It follows that
\[
 S=\tfrac12(\overline{LL^\dagger}-LL^\dagger)
  =\tfrac12(M^\dagger M-MM^\dagger).
\tag{1}
\]
This is where the absence of a gauge contribution, proved on the original base, is needed.

## Bochner argument

For a constant holomorphic row covector \(\theta\) on the torus cover, direct differentiation of \(\theta G^{-1}\theta^\dagger\) at the chosen point yields
\[
 \Delta_g|\theta|_g^2
 =\theta\left(\sum_i A_i A_i^\dagger+S\right)\theta^\dagger .
\]
Contracting the two alternating symbols gives \(\sum_i A_i A_i^\dagger=|M|^2I-M^\dagger M\), where \(|M|\) is the Hilbert–Schmidt norm. By (1), the matrix on the right is
\[
 |M|^2I-\tfrac12(M^\dagger M+MM^\dagger)\ \ge 0 .
\]
Both products are positive semidefinite with trace \(|M|^2\). The pointwise test used a constant frame change, so it applies to every constant covector and every point. On the compact torus all their squared norms are therefore constant by the maximum principle. Polarization gives constant \(G\). Thus the original metric is background-parallel, and its prescribed harmonic projection identifies it with the reference. The gauge metric is already fixed. This proves the result.

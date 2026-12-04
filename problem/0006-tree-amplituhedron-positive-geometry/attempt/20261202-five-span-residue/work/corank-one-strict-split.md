# Normalization on strict split facets at rank four

This extends the [split \(1256\) fixture](corank-one-facet-profile.md) to the strict rank-four nine-point split patches, including the other cyclic gap type \(1245\). A strict split point has just the specified separated-pair physical bracket zero, nonzero inside line coefficients, and all four-minors positive that do not contain a full deficient complementary block. Under those conditions the active cyclic normal conormals are a basis; all ordered source minors open along one strictly positive normal direction; the ambient physical residue is the degree-one pushforward of the ordinary cyclic source residue.

## Reduce each block to an ordered extension

Rotate labels so one contiguous deficient block \(A\) is first, and write \(|A|=a,\ |B|=b,\ a+b=5\). The two block ranks are \(a-1,b-1\). Normal variations of the \(A\)-rank condition are parametrized by the linearized dependence of its \(a\) columns, modulo their span, in a quotient of dimension \(b\). Choose an oriented basis of \(a-1\) columns of \(A\). In its quotient write \(d_1,\ldots,d_N\) for the other columns in cyclic order, \(N=b+4\). Their ordered \(b\)-minors are positive except the full other block \(B\), whose determinant vanishes. This follows directly by adjoining the chosen basis of \(A\). The endpoints \(d_1,d_2\) and \(d_{N-1},d_N\) are the two omitted pairs, so every quotient maximal minor containing an endpoint is strict.

Up to a common positive scale and orientation of the dependence variation \(u\), the derivative of any ordered four-minor containing \(A\) is \(\det(u,d_J)\), for \(|J|=b-1\). Expand after replacing one column of the dependent block by its linear dependence to see this with the same sign for every ordered \(J\). When the original cyclic four-minor crosses the label seam, moving its columns to the order \(A,J\) gives the same sign as the cyclic twist of the positive Grassmannian, so \(J\) may be kept in the fixed complement order. The \(b\) cyclic minors through all of \(A\) give the tests
\[
 \omega_j(u)=\det(u,d_1,\ldots,d_j,d_{N-b+2+j},\ldots,d_N),
 \qquad 0\le j\le b-1 .
\]
The first and last strings have total length \(b-1\), with an empty string allowed. They are independent by evaluating on \(d_{j+1}\): the resulting matrix is triangular and its diagonal consists of nonzero endpoint-containing minors. Interchanging the blocks gives the remaining \(a\) cyclic tests, on the independent normal variation of \(B\).

## Every ordered test lies in the same normal cone

It suffices to check the rays dual to the \(\omega_j\). The \(j\)-th dual ray lies in the intersection of the span of the first \(j+1\) columns with the span of the last \(b-j\). The sum uses \(b+1\) distinct columns and all its maximal minors are positive (each contains an endpoint). Thus the intersection is a line, the signed ray on it is fixed by \(\omega_j>0\), and all other \(\omega_i\) vanish there. The extreme rays are \(d_1\) and \((-1)^{b-1}d_N\), which clearly satisfy every ordered test. For \(b=1\) this is a single one-dimensional condition.

Since \(b\le4\), all interior rays use at most two columns at one end. By reversal with the orientation correction, it is enough to use the first two. The corresponding ray is
\[
 u=d_1-\rho d_2,\qquad
 \rho=\frac{[1,J_{\rm last}]}{[2,J_{\rm last}]},\qquad
 J_{\rm last}=\{N-b+2,\ldots,N\}.
\]
It belongs to the suffix span, and \(\omega_1(u)>0\), since the \(d_2\) term has negative sign when exchanged past \(d_1\). For \(J\) containing one or both of \(1,2\), the sign of \(\det(u,d_J)\) follows directly by that same exchange or by vanishing. Otherwise, the ratio \([1,J]/[2,J]\) is nonincreasing when any index of \(J\) is increased without crossing another. For a replacement \(s\to t>s\), cancelling the common \(b-2\) indices in the Plücker relation gives the sign of
\[
 [1,J_s][2,J_t]-[1,J_t][2,J_s]
   =[1,2,K]\,[K,s,t]_{\rm sorted}.
\]
Here \(K=J_s\setminus\{s\}=J_t\setminus\{t\}\); the right side consists of ordered minors. The sign is positive or zero because \(s,t\) occupy the same slot in the two ordered sets. Consequently the ratio is at least its value at the last \(b-1\) indices, proving the assertion. In particular for \(J=B\setminus\{\ell\}\) the test is **strict on every ray**: for an interior ray, increase the last index of \(J\) to \(N\) in the first replacement, so the second factor on the right is strict as it contains an endpoint. The reversed argument gives the other interior ray, and endpoint rays are strict directly. Thus every complementary \(k\)-minor containing the full block \(A\) has strictly positive derivative on each of the \(A\)-normal rays, and vice versa for \(B\).

## Residue

All \(k+1=5\) active cyclic source conormals are independent. Every other vanishing minor contains exactly one full block and has a nonzero nonnegative combination of the conormals as differential. For nonvanishing, extend the \(b-1\) quotient columns by one strict endpoint not in the set. Therefore a strict normal direction exists, as does a transverse reached target opening. Positive Cauchy–Binet coefficients now give \(dw=\sum q_i\,dL_i\) with every \(q_i>0\), by the strict complementary tests on each ray. The projection has no vertical tangent on the split stratum by the block argument in the earlier note, so the rank-four fiber matrix \(G\) of active cyclic gradients has positive kernel \(q\). The same coarea computation gives \(q_j/(|\det G_{\widehat j}|\prod_{\ell\ {\rm strict}}L_\ell)\), the exactly normalized relative cyclic source residue. No calculation on a unique lift alone would give this: the strict sign of the transverse conormal coefficients is what makes the positive coarea degeneration work.

The [exact replay](../script/check-corank-one-facet-profile.py) checks both rank-four cyclic types over positive external data. The isolated strict split normalization does not identify the canonical form globally on a facet where strictness is lost, or treat the contiguous-pair family with only one complementary block.

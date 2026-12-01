# Four-region quotient and macroscopic cycle witness

## 1. The quotient-cycle tensor

This note is an auxiliary finite-graph calculation. It does not replace the thermodynamic source graph by a graph confined to the source window. Tensor coefficients are complex, while the code and all parities are binary.

Let \(K\) be a finite FK base graph and partition its vertices into four connected macroscopic regions \(V_1,\ldots,V_4\). For each pair \(i,j\), define the aggregate interface parity
\[
y_{ij}(\xi)=\sum_{e\in E(V_i,V_j)}\xi_e\pmod2,
\qquad \xi\in Z(K).
\]
The vector \(y(\xi)\) is an even subgraph of the four-region quotient graph \(Q\): at each region, the sum of incident interface parities vanishes. This follows by summing the even-degree condition \(\partial\xi=0\) over all vertices in that region.

For the abstract quotient graph \(Q=C_4\),
\[
Z(C_4)=\{(0,0,0,0),(1,1,1,1)\}.
\]
If the quotient map \(Z(K)\to Z(C_4)\) is onto, its quotient code tensor is exactly
\[
T_{C_4}
=\sum_{t\in\mathbb F_2}
e_t^{(12)}\otimes e_t^{(23)}
\otimes e_t^{(34)}\otimes e_t^{(41)}
=\Delta_{\{12,23,34,41\}}(2).
\]
If its four interface parties are placed at the corners of a square of side \(R\), the mean-width law gives
\[
\boxed{H(T_{C_4})=W(\text{square})=2R.}
\tag{1.1}
\]
Thus one macroscopic quotient cycle is one shared parity bit with price \(2R\). This particular quotient has dimension at most one. It does not carry an arbitrary number \(m\) of independent bits. If a different, explicitly constructed quotient has \(m\)-bit vector outputs at each of the four parties, and its image is exactly \(\{(u,u,u,u):u\in\mathbb F_2^m\}\), its tensor is instead \(\Delta_4(2^m)\) and its price is \(2mR\). Those are additional hypotheses, not consequences of partitioning a physical graph into four regions.

Two independent uniform traces on the same such image agree with probability \(2^{-m}\) when their affine cosets agree. Even then, equality of these coarse labels need not certify physical connection. The original argument requires real physical marks or a sound connected-class quotient; see [source-quotient.md](source-quotient.md).

The quotient map is a useful algebraic compression, but aggregating all physical edges in an interface into one output bit requires grouping those edge legs at one party. The resulting price is evaluated at the *grouped* placement. It cannot be combined directly with a local-network upper bound computed with every edge party at its physical midpoint. This placement issue prevents the abstract quotient formula (1.1) from immediately giving a bound for the full FK graph.

## 2. A physical cycle gives a valid restriction

There is a placement-consistent way to extract a macroscopic witness. Define the full cycle-space tensor at physical edge midpoints by
\[
T_{Z(K)}=\sum_{\xi\in Z(K)}\bigotimes_{e\in E(K)}e_{\xi_e}.
\]
For any simple cycle \(\gamma\subset K\), contract every edge leg outside \(\gamma\) against \(e_0^*\). Since the cycle space of the subgraph \(\gamma\) consists only of \(0\) and \(\gamma\), this restriction is exactly
\[
\Delta_{\operatorname{supp}\gamma}(2).
\]
Consequently
\[
H(T_{Z(K)})\ge
W\!\left(\operatorname{conv}\{\text{edge midpoints in }\gamma\}\right).
\]
If \(\gamma\) crosses four macroscopic regions at well-separated locations, its convex hull has diameter of order \(R\), so this price is at least \(cR\).

For \(m\) vertex-disjoint such cycles, the cycle-space tensor restricts to the tensor product of their diagonal tensors. Their prices add, giving
\[
H(T_{Z(K)})\ge c\,mR.
\tag{2.1}
\]
Vertex-disjointness is used here: it makes the cycle space of their union the direct sum of the individual one-dimensional cycle spaces.

## 3. The trivial upper budget is too large

There is an exact local tensor-network representation of \(T_{Z(K)}\). Put the even-parity tensor
\[
P_v=\sum_{\substack{x\in\mathbb F_2^{E(v)}\\\sum_{e\ni v}x_e=0}}
\bigotimes_{e\ni v}e_{x_e}
\]
at each vertex \(v\). For every edge \(e=vw\), use a three-party copy tensor
\[
C_e=\sum_{s\in\mathbb F_2}e_s^{(v)}\otimes e_s^{(w)}\otimes e_s^{(e)}
\]
at the two endpoints and the physical edge midpoint. Contracting the vertex legs produces exactly \(T_{Z(K)}\).

Each \(P_v\) is local at one site and has zero price. The three sites of \(C_e\) lie on a unit segment, so its price is \(1\). Tensor-product additivity and restriction monotonicity therefore give the deterministic upper bound
\[
\boxed{H(T_{Z(K)})\le |E(K)|.}
\tag{3.1}
\]
If \(K\) is additionally contained in a box of side \(O(R)\), then \(|E(K)|\le CR^3\). Combining this with (2.1) bounds the number of vertex-disjoint macroscopic cycles by \(O(R^2)\). That packing number is not the rank of a trace map, a pairwise row-space intersection, or the whole cycle-space quotient. No identification between those quantities has been proved.

**Correction on continuation.** The initial research consequence implicitly treated this disjoint-cycle count as a matching-rank bound. The argument establishes only the stated packing estimate. Moreover, source locations at scale \(R\) do not confine their FK components to an \(O(R)\) box.

## 4. Research consequence

The Euclidean theory prices an extracted shared cycle, but it does not identify the extracted modes with the modes causing a small source-connection probability. The continuation supplies two sharper checks:

1. [Microscopic price](microscopic-price.md) proves that the raw tensor price is of the order of actual source-component mass, with an exponentially small lower-tail exception under the original source-conditioned FK law. On the full graph the price is of volume order.
2. [The ladder obstruction](ladder-obstruction.md) gives a source-compatible family with raw price \(O(R)\) and an exponentially small odd connection probability. The full integer-current connection probability is also exponentially small in that example. Consequently a linear raw price bound would not by itself be sufficient.

The replacement target is the actual affine witness family. [Source quotient](source-quotient.md) permits aggregation only inside classes guaranteed connected in every odd-current realization. [Affine core subtraction](affine-core-subtraction.md) then removes a shared affine event before estimating the residual overlap. Those constructions preserve the probability problem; a generic four-region aggregation does not.


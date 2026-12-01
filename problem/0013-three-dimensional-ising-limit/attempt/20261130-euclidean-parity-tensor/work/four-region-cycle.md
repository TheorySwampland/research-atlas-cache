# Four-region quotient and macroscopic cycle witness

## 1. The quotient-cycle tensor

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
Thus one macroscopic quotient cycle is one shared parity bit with price \(2R\). More generally, if the common quotient image of the two color trace maps is an \(m\)-dimensional subspace with the same \(m\) independent four-interface coordinates, the quotient tensor is \(\Delta_4(2^m)\), its price is \(2mR\), and two independent uniform traces agree with probability \(2^{-m}\), provided their affine offsets are compatible.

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
\boxed{H(T_{Z(K)})\le |E(K)|\le C R^3.}
\tag{3.1}
\]
Combining (2.1) and (3.1) gives only \(m\le C R^2\). This is far from the \(m=O(1)\), or an appropriate exponential-integrability substitute, needed for a constant matching probability.

## 4. Research consequence

The Euclidean theory prices each macroscopic shared cycle correctly, but the elementary local representation pays once for every microscopic edge. The next theorem must compress the *source-relevant macroscopic cycle quotient* without paying for all local cycles and without changing the affine source paths or the source normalizer.

This is not a proof of non-Gaussianity. It isolates the precise improvement required: replace the \(O(R^3)\) upper budget by \(O(R)\) on a positive source-weighted family of records, or obtain a different bound that directly controls the exponential moment of the macroscopic quotient-cycle rank.

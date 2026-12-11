# Signed cut gates in the full endpoint law

The [separator transfer](closed-collar-separator-transfer.md) exploits cancellation in the signed cut energy but spends deterministic site mass to sum over pairs. The [component truncation](closed-collar-component-truncation.md) spends physical window moments instead, but grouping ordinary open bonds across a cut gives the sum of absolute link strengths. Expand a cut as one gate to use both improvements at once.

## A cut as one positive factor

Condition on the native geometry \(\omega\) in the [signed endpoint model](closed-collar-signed-cluster-link.md). Partition any chosen subset of the grouped auxiliary links into disjoint blocks \(E_i\), chosen measurably from \(\omega\); factors not in a block remain unchanged. Write \(H_i(\tau)=\sum_{uv\in E_i}K_{uv}\tau_u\tau_v\), \(J_i=\max_\tau |H_i(\tau)|\), and use
\[
    e^{H_i(\tau)}=e^{-J_i}\bigl[1+(e^{J_i+H_i(\tau)}-1)\bigr].
\]
The second summand is nonnegative. Introduce a gate \(B_i\) selecting that summand. Conditional on \(\omega,\tau\), the gates are independent with probabilities
\[
    \mathbb P_*(B_i=1\mid\omega,\tau)=1-e^{-J_i-H_i(\tau)}
    \le 1-e^{-2J_i}.
\]
This is augmentation of the exact endpoint law, not comparison of the native geometry to the compensated reference. For a bipartite cut \(J_i\) is the maximum absolute signed bilinear energy; it can be strictly smaller than the sum of absolute couplings. For example the cut matrix \(a\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\) has \(J_i=2|a|\) instead of \(4|a|\).

For the component graph, a live gate joins all vertices of its block in one hyperedge; the untouched pair factors are retained as edges, or expanded individually if preferred. A dead gate gives no spin constraint. Conditional on \(\omega,B\), the resulting components have independent signs in the sense of **independent spin configurations**: each factor is contained in one component, and each component law is invariant under global flip within it. In contrast to ordinary signed bonds, its internal relative signs need not be fixed.

## Whole-window certificate

Suppose \(m\) edge cuts in the native cluster graph separate the **entire** supports of the two windows (after restricting to the correct species), and that the edges of each cut form a single gate. Require the cuts to be edge-disjoint and that the hyperedge of any active gate has vertices on both sides only of its own cut; for example this holds for ordered strips with no edges skipping strips, taking one gate per interface. Then a component can meet both windows only when all \(m\) gates are live. Consequently, on a native geometry with that certificate,
\[
    \mathbb P_*(\text{a component meets both windows}\mid\omega)
    \le \prod_{i=1}^m(1-e^{-2J_i}).
\]
The bound is for a single event, with no union over source sites. It also permits a geometry-dependent number of cuts and strengths or an additional geometry-measurable selector.

For clarity, the exponential-moment step still works with internal spin fluctuations. For \(F_C,G_C\) the restricted window sums, the zero conditional means and conditional independence give \(\sum_C\mathbb E[F_C^2\mid\omega,B]=\mathbb E[F^2\mid\omega,B]\), and similarly for \(G\). The absolute sum of the conditional component mixed moments is bounded by the geometric mean of these two conditional variances. Thus the Jensen proof of [component truncation](closed-collar-component-truncation.md) gives the same \(O(Rs_F s_G\,p\log(e/p))\) Ward error, with \(p\) the unconditional probability of the selected common-component event. The minus endpoint is still obtained by flipping all odd-cluster signs; in its gate formula replace \(H_i\) by its transformed value, preserving the joint law of \(\omega,B\).

In particular, uniformly bounded physical window proxies and \(m\ge (1+\varepsilon)\log R/|\log(1-e^{-2J_0})|\) for \(J_i\le J_0\) suffice on the geometries having such separating cuts, with no deterministic site-mass factor. The complement remains open: the bond geometry can already identify far-apart contacts into single native vertices, leaving no chain of cuts across the two entire source supports. An estimate of its tilted source mass is needed to use this certificate on the full response.

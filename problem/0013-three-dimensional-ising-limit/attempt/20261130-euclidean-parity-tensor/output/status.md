# Status

**State:** open. The latest continuation generalizes exact two-terminal composition to arbitrary connected multi-terminal pieces. It identifies each local piece by its boundary syndrome and its full connectivity partition, then contracts the resulting stochastic kernels with the original affine boundary code. A three-port triangle gives a strict finite example: a neutral cycle connects the red root to a blue-anchored pair with probability \(1/2\), while the root-unit cut test is incompatible. No improved critical joining lower bound or non-Gaussianity is proved.

## Result

### Multi-terminal factorization

For an edge-disjoint decomposition \(K=\bigcup_i H_i\) into connected pieces, with all shared vertices and sources in the boundary set, the uniform sourced parity law has the exact bijection
\[
\{\eta:\partial\eta=A\}
\cong \mathcal C_A\times\prod_i Z(H_i).
\]
Here \(\mathcal C_A\) is the affine code of compatible even boundary syndromes. Conditional on its uniform coarse syndrome, all local cycle variables are independent and uniform.

After revealing the red parity, full-current completion, and any permitted neutral factors, each local piece induces a partition of the revealed-background classes meeting that piece. Its local kernel \(K_i(b_i,\pi)\) is row-stochastic. The exact connection probability is the contraction
\[
p(B_0,K)=
\frac1{|\mathcal C_A|}
\sum_{b\in\mathcal C_A}\sum_{\pi_1,\ldots,\pi_m}
J_o(\pi_1,\ldots,\pi_m)\prod_iK_i(b_i,\pi_i),
\]
where \(J_o\) tests whether the join of the local partitions connects the red-root class to the blue-source class.

This retains all source offsets and every even-cycle relay. It strictly contains the earlier two-terminal composition as a special case.

### A finite three-port gain

For a triangle with boundary ports \(a,b,c\), fix boundary syndrome \(110\). Its two uniform local parities are \(\{ab\}\) and \(\{ac,bc\}\), each with probability \(1/2\). If \(a,b\) are already anchored to the blue source and \(c\) is the red-root class, the exact local connection probability is \(1/2\).

For the cut \(\delta(\{c\})=\{ac,bc\}\), the attainable endpoint traces are \(000\) and \(110\), so the root unit \(001\) is incompatible. The root-unit cut certificate gives zero. The partition kernel sees the neutral-cycle connection exactly.

### A probability-safe compression criterion

The local kernels are nonnegative and row-stochastic. If row-stochastic approximations \(\widetilde K_i\) satisfy
\[
\sup_{b_i}\|K_i(b_i,\cdot)-\widetilde K_i(b_i,\cdot)\|_{\rm TV}
\le\varepsilon_i,
\]
then their global connection contractions differ by at most \(\sum_i\varepsilon_i\). This gives the correct norm for approximate tensor compression in this problem. The Euclidean price can guide boundary-channel compression, but price alone cannot control the probability amplitude or replace stochastic normalization.

A tree decomposition with adhesion \(w\) admits an exact dynamic program with at most \(2^w\mathrm{Bell}(w)\) boundary-syndrome/partition states. The natural three-dimensional separators have \(w=O(R^2)\); no scale-uniform compression of these states is known.

## Not established

- No positive lower bound for the original-source-weighted average of \(p(B_0,K)\).
- No scale-uniform approximation of the local partition kernels in row-wise total variation.
- No critical occurrence estimate for neutral cycles joining a root class to a blue-anchored boundary group.
- No positive exact-critical Binder floor and no non-Gaussian subsequence.
- No scaling limit, OS reconstruction, or conformal covariance.

## Next step

Estimate the original-source-weighted distribution of the multi-terminal partition kernels, beginning with the probability that a neutral cycle joins the red-root class to a boundary group already attached to the blue source. In parallel, seek a Euclidean-price-guided compression of boundary states that preserves row-stochasticity and has a summable total-variation error. Keep the original source normalizers and average over every record.

## Verification

The boundary-syndrome bijection follows from connectedness of each piece and the constant cardinality of every cycle-space fiber. The partition contraction follows from the exact join of local connected-component partitions after the revealed background is contracted. The triangle example is enumerated exactly. The total-variation error follows by telescoping product measures. These are finite-graph identities; no numerical critical-scaling evidence or external peer review is claimed.

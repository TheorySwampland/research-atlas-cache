# Batch 004: zero-average radiation and the exact comparison obstruction

Date: 2026-10-28. This continues the same cache attempt after [batch 003](batch-003.md), published at [197c684e7719b8f6e2e40cc86aef35461e24ddb1](https://github.com/TheorySwampland/research-atlas-cache/commit/197c684e7719b8f6e2e40cc86aef35461e24ddb1). Source BFSS main was rechecked and remains at `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. The source repository and all other problem/attempt directories are read-only.

**The original all-rank positive point-spectrum assertion remains unresolved. No higher-rank positive eigenvalue or absence theorem is established.** The physical consequences below retain the inherited preparation, source-response and Cartan-wave-operator assumptions.

## New cancellation mechanism

The earlier full cube could not meet the radiation target; batches 002–003 shortened its longitudinal side. This batch instead returns to the original side length and keeps only longitudinal even-indexed sine modes. Those envelopes have zero longitudinal average, while all transverse modes and the full positive carrier Clifford fiber remain. The resulting complete Weyl coefficient space has dimension at least \(2^{50}\), larger than the previous guaranteed \(2^{49}\).

The [new theorem](../work/zero-average-radiation.md) proves, at the unchanged source and spectral parameters,

\[
\boxed{\|B_zW_{\rm C}T_0\|^2<2^{-3200}\kappa_*p^{-1/2},\qquad p=1+M\ge2.}
\]

This is an operator bound for every mixture in the selected coefficient space. It is not a numerical observation, a bound on the entire old cube, or an estimate on the unresolved compact physical comparison.

The essential gain is a zero in the longitudinal Fourier amplitude. The proof does not flatten the energy sphere: it controls the curvature using a transverse frequency split and the actual first transverse derivative. The longitudinal tail uses the exact sine transform, including the negative energy-shell branch through a turning-point-safe integral. All six Weyl cross terms are paid. No second derivative of a zero-extended sine function is assumed.

Before inserting the large original radius, the general estimate is

\[
\|\zeta(K-E-i\zeta)^{-1}T_0\|^2\le
6\zeta^2b^3/v+
6(\zeta b/v)(1+17\pi^2N^2)(bv)^{-2/3}
+2^{15}N^3\sqrt\zeta/(b^3v^4),
\]

where \(v=\sqrt{2E}\), \(b=L/64\). The three terms, divided by \(\kappa_*\), are at most \(2^{-9838}p^{-5/2}\), \(2^{-3202}p^{-1/2}\), and \(2^{-9542}p^{-5/2}\). The large numerical gain reflects the old extremely large physical radius; it does not change BFSS parameters or introduce a mass deformation.

The compact physical preparation is normalized on the new subspace itself, retaining its exact Gram. Its first-order charge budget and the original weak-source admission remain valid. With \(D_0=U_0-W_{\rm C}T_0\), it is now sufficient, but still unproved, that

\[
\boxed{\|B_zD_0\|\le\tfrac7{10}\sqrt{\kappa_*}}
\]

to obtain the admitted-column squared response target \(\kappa_*/2\). This replaces the preceding sufficient constant \(1/5\); the physical input complement still needs a separate estimate.

## Exact form of the remaining comparison

The [companion operator note](../work/physical-comparison-leakage.md) sets \(P=W_{\rm C}W_{\rm C}^*\), \(\Xi=W_{\rm C}^*U_0-T_0\), and \(Y=(1-P)U_0\). Orthogonality of reducing subspaces gives the exact positive identity

\[
\boxed{(B_zD_0)^*B_zD_0
=\Xi^*G_z^*G_z\Xi+Y^*B_z^*B_zY,\quad
G_z=\zeta(K-E-i\zeta)^{-1}.}
\]

The two terms are respectively in-channel coefficient error and complementary physical spectral response. They cannot cancel each other. A quantitative spectral-window criterion is supplied: at half-width \(\Delta=5\zeta/\sqrt{\kappa_*}\), if their combined unweighted spectral-window Gram is at most \(\kappa_*I/4\), their response Gram is strictly below \(41\kappa_*I/100\). The actual spectral-window matrix has not been estimated.

Every exact parent atom at \(E\) contributes \(U_0^*\mathbf1_{\{E\}}(H_3)U_0\) to the complementary response with weight one. An explicit abstract direct-sum model, retaining all sixteen Clifford supercharges, shows that small charge residuals and arbitrarily small free radiation alone cannot bound this atom overlap. That model is a logical counterexample to an abstract inference, not a counterexample to the BFSS assertion or to the detailed physical preparation hypotheses.

## Verification and provenance

The new Fourier and spectral arguments were checked directly for curvature, true Fourier-tail regularity, arbitrary mixtures, full Weyl interference, exact Gram order and all physical spectral components. No separate independent review or full audit of inherited estimates is claimed.

The standard-library [exact arithmetic script](../script/check-zero-average.py) was actually executed with `uv run --offline`; its [output](zero-average-certificate.json) records all checks passing. It also checks a rational finite-dimensional instance of the orthogonal Gram identity. These checks do not verify BFSS eigenvalues or the analytic PDE hypotheses. The preceding aspect-ratio rational margins were also recomputed and agree with their stored values.

[Source-batch-004.json](../input/source-batch-004.json) records the pinned source, previous cache commit and inspected external lead. The external abstract about exact vanishing Fourier restriction on a sphere is not used: the present directional cancellation is weaker, so its missing curved-shell condition is paid explicitly rather than assumed.

The next substantive task is to bound the actual in-channel error and complementary physical spectral Gram (or certify the sufficient spectral-window condition), together with the remaining source-input complement. Further reduction of the nominal free-radiation constant is no longer the main issue at this parameter scale. The physical core nonzero-incidence certificate and the allowed threshold superspin multiplicity maps also remain open tasks.

# Source, dependency and verification boundary

## Repository scope

The destination is [problem 0070 in research-atlas-cache](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/problem.md). Its statement is read-only. Repository instructions in AGENTS.md and workflow/problem-attempt.md were reread. Only this new attempt is written; shared metadata, other problems and the source repository are unchanged.

The source unit is pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The source main reference was checked at the start of this attempt and again during final review; it remained at that commit. Its latest own-unit substantive report is batch 100. The date in this attempt name uses Asia/Shanghai.

The immediately preceding cache result is [a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d](https://github.com/TheorySwampland/research-atlas-cache/tree/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint). Its files remain unchanged. This attempt supplies further derivations rather than silently replacing its finite but unquantified Hardy constant.

## Canonical physical input

The [canonical problem statement](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/input/70-bfss-finite-mass-point-spectrum.md) explicitly defines the relative Hamiltonian as the self-adjoint closure on compact smooth gauge-invariant vectors. This gives the operator core used in the graph argument. The full fermion module, all Spin(9) types, both parities and the removed free center of mass are retained.

The [hard-current energy theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) supplies:

- The actual forced coefficient $T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha$ and $T_\alpha^2=H_{\rm center}+\sum_aH_a$.
- Compact soft projections $P_a$, hard complements $C_a=1-P_a$, and the bounds on $Q_aP_a$ and $H_aP_a$.
- The noncommuting hard-energy estimate with the complete soft-projection debit.

The [stopped family-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md), especially equations (6), (10) and (12), supplies the locally Lipschitz Ward form, the unchanged $r_N=O(N^{-13/4})$ source scale and the leading $q/3+o(q)$ pairing. The new cutoff preserves that pairing termwise on the original hard vectors. It does not bypass the canonical exact-witness reduction or assert the existence of the witness.

The preceding cache [all-rank tail](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/all-rank-tail.md) supplies the weighted inertia observation for every $n\ge2$ with its exact remainder. Its [Hardy endpoint](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/endpoint-hardy.md) supplies the full reducible-cone dimension and distance comparison, together with the original-form radial localization. Its [Jordan theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/jordan-defect.md) supplies the exact quartic identity and $g_n\le2^{19}\sqrt{J_n}$ for $n\ge32$.

## External quantitative theorem

The new external input is Saugata Basu and Antonio Lerario, [Hausdorff approximations and volume of tubes of singular algebraic sets, arXiv:2104.05053v1](https://arxiv.org/pdf/2104.05053), **Theorem 1.1, equations (1.1)–(1.2), PDF page 1**. The primary PDF was opened and the theorem statement inspected directly.

The theorem applies to a common real zero set of bounded-degree polynomials using an upper bound on its real dimension, with arbitrary ball center and radius. It allows singular sets and requires no complete-intersection hypothesis. Here the ambient dimension is $D=9(n^2-1)$, the determinant degree is at most $\ell=2(n^2-1)$, and the dimension bound is $D-16(n-1)$. The choice $A=8D\ell$ satisfies the theorem's small-tube range. These hypotheses are checked explicitly in the proof.

Only this tube-volume result is imported for the new quantitative constant. The saturated moment estimate, weighted Newton and biharmonic Schur arguments, resolvent regularization, polynomial rank bounds and transfers to physical forms/graphs are derived in this attempt. The earlier Assouad/Hardy theorem is not assumed to provide an unstated uniform constant.

## Actual-fiber input and new construction

The [irreducible balanced-fiber theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md) supplies the four-Haar-unitary eight-direction model, its stated expander event, finite field moments, canonical occupation spacing, chiral covariance, color variance and actual orbit-section formula. This attempt retains those source inputs at their stated scope; it does not independently re-prove the underlying quantum-expander theorem or all earlier source batches.

The [joint gauge comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-joint-gauge-well-limitation.md) retains the full realized color Casimir and field square without commutation. The [packet multiplier constraint](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-packet-constraint.md), its [force improvement](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-force-packet.md), and the [transverse determinant barrier](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/optimized-transverse-radius-barrier.md) identify the intrinsic necessary conditions actually checked.

The ninth fixed matrix, its elementary Haar contractions, new quartic potential and Gram limits, retargeted finite occupation, full-field variance, Jordan limit and fixed-neighborhood margins are new derivations. The ninth field commutes with the old chirality, so its expectation vanishes in the selected chiral occupation. The variance is evaluated in the original full Majorana convention. All these claims concern an actual fiber and a covariant gauge-orbit section; none asserts a spatial low-energy source.

## Independent review and exact check

The quantitative geometry argument was reviewed against the primary singular-algebraic theorem and independently through both Green-kernel normalizations, weighted Schur factors and resolvent truncations. The graph proof was checked against the original operator-core definition, exact Casimir coefficient, radial multiplier commutator and graph closure. The distinction between the normalized orbit map and the ordinary native-coordinate mechanical connection was checked explicitly.

The logarithmic-gate argument was independently recalculated through the gap derivative, radial derivative, weighted Ward factors, exact physical charge normalization and all-child summation. Its product-source proof retains the source residual, right Clifford action, continuous frame labels and noncommuting compact projections. The full product partition is justified by induction with no factor from its number of cells.

The full-nine construction was independently reviewed for the Majorana variance coefficient, ninth-direction adjoint trace, retargeted occupation, matrix-array perturbation estimates and actual scalar comparison optimization. The vanishing center residual and the fixed-neighborhood statement are kept separate.

The three committed certificates pass **31**, **24** and **41** named check groups respectively, for **96** in total. The logarithmic-gate script also performs **9,207** rational rank inequalities, comprising nine per rank for $2\le n\le1024$. Its universal product statements are based on verified polynomial induction identities, not on extrapolation from those finite rank checks. The Hardy script uses nonnegative polynomial coefficients after $n=2+u$ to certify its stated rank inequalities for every $n\ge2$.

The outputs were regenerated from the committed scripts with uv. They check constants, exact algebra and displayed exponents. They are not formal verification of the analytic proofs, numerical BFSS spectral calculations, evidence from a finite box, or an interchange of energy and rank limits.

## Boundary

The first reciprocal observation and the logarithmic gate use the original first physical form. The second reciprocal observation uses the original Hamiltonian graph. A general forced coefficient with only an $L^2$ first-order residual is not upgraded to that graph.

The controlled Ward form is not a boundedness theorem for the unbounded dilation primitive. The product coefficient has joint inner-good support before compact projection; the leading current is still controlled on the original hard vectors. These facts are not identified by a fictitious projection commutation.

The full-nine fiber passes only the intrinsic conditions explicitly calculated. It is not claimed to evade every parametrized-family tube restriction, and its open neighborhood does not imply positive source or heat mass. Its orbit kinetic contribution and the missing spatial/fermion derivatives remain part of the actual problem.

The original finite positive mass point-spectrum question is still open in both directions.

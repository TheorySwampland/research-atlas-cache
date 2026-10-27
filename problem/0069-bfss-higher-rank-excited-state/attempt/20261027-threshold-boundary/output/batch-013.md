# Batch 013: a complete filtered trial core and controlled spectral prefilter

Date: 2026-10-28. This continues the same attempt from remote main `41309854d46e81cc28431d5ef527080c491b550c`, preserving its existing batch-011 and batch-012 reports. The old entry still described batch 010; the new result is numbered 013 rather than overwriting those records. The source BFSS main was rechecked and remains `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. All changes are confined to this attempt.

**The original all-rank positive point-spectrum assertion remains unresolved. No new higher-rank eigenvalue, successful subthreshold trial, or numerical sector threshold is obtained.** This batch adds analytic proofs, not a physical or synthetic example.

## The gap identified in the previous batch is closed

Batch 010 supplied an exact local superspin filter Z = H^8 E and proved that no actual eigenmultiplet is invisible to every finite seed. It explicitly left open whether the filtered seeds are dense in the energy form norm. Mere overlap is insufficient for a variational upper bound. The already present [batch 012](batch-012.md) explicitly identified D(H^(17/2)), not merely D(H^8), as the sufficient graph-core requirement. Its statement is preserved; the present proof supplies that requirement.

The new [core theorem](../work/superspin-filter-core.md) proves that the complete filtered finite Hermite seed spaces, at a fixed local diagonal Spin(9) label and one auxiliary chirality, form an energy-form core of the corresponding actual positive superspin multiplicity operator. In fact they are dense at every fixed Hamiltonian graph order.

The proof uses the actual charge principal symbol and propagation speed 1/sqrt(2). Even compact-time charge smoothing preserves the diagonal rotation label, gives smooth compactly supported approximants, and proves a common core for every fixed charge power. Hermite approximation then preserves the same compact-group labels. The final filter is applied in a sufficiently high graph norm: Q^16 controls its norm, and Q^17 controls its energy square root. The matching projection is never commuted through a position or Hermite cutoff.

This also identifies the closure of the polynomial filter on finite Hermite seeds with its natural self-adjoint spectral realization H^8 E. The needed high-order core is proved, rather than assumed from first-order essential self-adjointness.

Consequently the generalized finite Gram eigenvalues decrease to every actual subthreshold superspin energy. Given a valid full-operator sector threshold, any genuinely existing state below that threshold is eventually detected by a successful finite trial. This is a completeness statement for the variational family, not a proof that such a state exists or an estimate on the required trial size.

## The H^8 amplification has an explicit full-output budget

The new [finite-time prefilter](../work/finite-propagation-prefilter.md) designs a smooth scalar band b supported in (delta,Lambda), delta>0, and sets f(q)=q^(-16)b(q^2). This is a nonsingular known scalar function. If k is its inverse Fourier transform and k_T(t)=chi(t/T)k(t), define f_T from k_T and B_T=Z f_T(Q).

For the fully retained physical operator, not a channel compression,

\[
\boxed{
\|\mathcal B_T-b(\mathbb H)\mathcal E\|\le r_{16}(T),\qquad
\|\mathbb H^{1/2}(\mathcal B_T-b(\mathbb H)\mathcal E)\|
\le r_{17}(T),
}
\]

where r_j(T)=||partial_t^j[(chi(t/T)-1)k(t)]||_1. The note gives explicit bounds for these numbers using only the prescribed scalar cutoff derivatives. Both errors decay faster than any fixed inverse power of T. Their constants and the cost near zero energy are retained, not assumed small.

The filtered range has the exact intended superspin label at every finite T. A seed supported in B_R produces a smooth field supported in B_(R+T/sqrt(2)). Thus the spectral approximation has a controlled finite spatial range. It does not assert that the exact matching projector itself is local.

After a complete Hermite approximation of the smoothed seed, let d_0,d_1 be the total norm and energy-square-root errors against b(H)E, and let g be a certified lower singular value of the actual trial map. Its full Rayleigh quotient is at most

\[
\boxed{\left(\sqrt\Lambda+\frac{\sqrt\Lambda d_0+d_1}{g}\right)^2.}
\]

This separates the known scalar leakage budget from the still-unknown physical normalization. It controls the high-energy amplification that the raw H^8 filter introduced. It does not establish a nonzero band weight, bound the actual normalization Gram, compute the wave propagator, or evaluate a subthreshold inequality.

The exact finite-output requirements remain m+32 for normalization and m+34 for the full energy-form charge stack. No intermediate output is projected away. Known smooth seeds have explicit oscillator-seminorm Hermite error bounds; unknown high seed derivatives are not replaced by guesses.

## Threshold and evidence boundary

The source SU(3) sector threshold remains qualitative and conditional on its research proof chain. Its constants are not made numerical here, and a channel-model threshold is not substituted for the full operator. The new core and prefilter arguments need only canonical algebra/domain input and the batch-010 filter identity. They do not use the inherited whole-band moment C_M.

Finite propagation, graph cores for powers, and Rayleigh–Ritz convergence are standard mechanisms. The proof records their BFSS hypotheses and their exact compatibility with auxiliary chirality, physical superspin and the high-order local filter. Primary background is recorded in the core note. Internal checks covered the speed and Fourier conventions, symmetry preservation of even time kernels, the Q^16/Q^17 distinction, the bounded spectral-band inverse used only in the density proof, all finite output rows, and normalization in the final energy bound. There was no independent review, formal proof verification, numerical example, or new research script.

The remaining dynamical step is a quantitative full-operator sector threshold together with a genuinely nonzero trial satisfying the strict binding inequality. Density removes a possible blind spot in the trial family; it does not supply the missing binding estimate. The original all-rank question is not resolved by this batch.

## Branch maintenance

The eight previously created temporary branches were re-listed and remain present with their recorded heads. The exposed GitHub connector still has no branch-deletion action. The container has git but no gh executable and still cannot resolve github.com. No remote deletion occurred; the prior pending inventory and leased cleanup script are unchanged. Publication of this batch uses a leased main update and creates no additional temporary branch.

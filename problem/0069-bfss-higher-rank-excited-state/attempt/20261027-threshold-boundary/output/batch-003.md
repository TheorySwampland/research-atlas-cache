# Batch 003: fixed-energy superspin selection and optimized admitted radiation

Date: 2026-10-28 (Asia/Shanghai). Source BFSS main remains at commit 104716666422a5bb310d009b335baf713fea58a5 (source batch 108). This continues the same cache attempt after [batch 002](batch-002.md), merged at [f86924b420a63a716315b60261c29e59663620c8](https://github.com/TheorySwampland/research-atlas-cache/commit/f86924b420a63a716315b60261c29e59663620c8).

**The original question remains unresolved.** No positive energy eigenvalue for a new rank is shown. This batch makes two smaller, proved deductions under explicitly listed inherited physical-column and response assumptions.

## 1. Fixed-energy superspin selection

The previous batch proved that the actual canonical threshold flux \(\mathscr T_e\) intertwines all 16 complete supercharges. The new [superspin-selection theorem](../work/threshold-superspin-selection.md) uses the fixed globally Spin(9)-equivariant column to prove the separate exact rotation relation. After removing the universal 256-dimensional positive-energy Clifford factor,

\[
\mathscr T_e=1_{256}\otimes B_e,\qquad
B_e\in\operatorname{Hom}_{\operatorname{Spin}(9)}
\bigl(\mathcal M_{3,e},\mathcal M_{2,e}\otimes(44\oplus84\oplus128)\bigr).
\]

Thus only the finite set of superspin representations appearing in the child energy-\(e\) multiplicity tensor the center Clifford factor can carry a nonzero canonical monopole. If the parent's superspin weight is \(\lambda\), a necessary condition for a nonzero block is that some child superspin weight \(\mu\) obeys

\[
|\lambda_1-\mu_1|\le2.
\]

In particular all parent superspins with \(\lambda_1>\max_\mu\mu_1+2\) have *zero* monopole for the fixed finite child energy block. The first-batch Newtonian theorem then upgrades those extracted coefficients to \(L^2_3\) in center position. Every nonzero singular value in a given superspin block has multiplicity divisible by \(256\dim V_\lambda\).

This exclusion is **fixed energy and fixed finite physical column**, not an all-energy or all-channel assertion. The source's unrestricted high-superspin channel coverage is not contradicted. The finite-radius shell flux is exactly ordinary-rotation equivariant but only asymptotically charge/superspin equivariant; on the forbidden superspin block it has an \(O(R^{-1/2})\) rather than a claimed exact-zero bound.

## 2. Stronger source-admitted radiation budget at unchanged dimension

The old sine cube was proved to fail the radiation component target in batch 001. Batch 002 repaired it by setting the longitudinal side to \(b/32\). The new [optimized-aspect note](../work/longitudinal-admission-optimization.md) shortens this side again to \(a=b/55\) while retaining the same \(n=\lfloor N/4\rfloor\) longitudinal modes, all transverse modes and full Clifford/Weyl reconstruction. The admitted dimension stays at least \(2^{49}\).

The free-charge width is still strictly below the original physical source budget: a rational \(\pi<22/7\) estimate gives its coefficient below 2042, leaving positive room below 2048 for the inherited compact correction. The previous *complete-space* free resolvent estimate and its true Fourier-tail error therefore yield

\[
\boxed{\|B_zW_{\rm C}T_{55}\|^2
<\tfrac9{40}\kappa_* .}
\]

With the original exact physical source comparison unchanged, it is now sufficient, though unproved, that

\[
\|B_z(U_{55}-W_{\rm C}T_{55})\|
\le\tfrac15\sqrt{\kappa_*}
\]

to obtain the admitted-column squared target \(\kappa_*/2\). The allowable comparison norm is increased by a factor \(16/5=3.2\) relative to the preceding \(1/16\) target.

The independent physical input complement remains unbounded. Nothing here promotes wave-operator strong convergence to the needed quantitative estimate. The coefficient-space constants and physical-admission arithmetic are checked by [the exact script](../script/check-aspect-ratio.py) and [its certificate](aspect-ratio-certificate.json).

## Validation and next step

The new superspin argument is an algebraic factorization using the previous actual-flux charge intertwiner and the source's **fixed-map** rotation covariance; no second derivative of an unknown parent state is newly introduced. Its finite-shell statement carefully distinguishes ordinary rotation from finite-radius superspin covariance. The aspect-ratio argument preserves the full input and output Hilbert spaces, all six Weyl copies and the actual physical source; its strict constants were checked by exact rational arithmetic.

The source physics input has not been independently re-proved, and no core-tail nonzero margin has been computed.

The highest priority remains a true physical operator estimate on \(B_zD_{55}\), plus the complementary physical response. Separately, the allowed finite superspin multiplicity blocks of the actual monopole are the remaining dynamical unknowns; their vanishing or nonvanishing needs more than Clifford and rotation symmetry. The one-sided physical core residual certificate from batch 002 also awaits numerical constants.
# Source pins, review, and claim boundaries

## Repository scope and provenance

Only this new attempt under problem 0070 is written. The original statement, earlier attempts, other problems, and the source repository are read-only. The [researcher workflow](https://github.com/TheorySwampland/research-atlas-cache/blob/3829b8a45a863b7fc1aec96371b5248f61be640d/workflow/problem-attempt.md) was fetched again during publication preparation; the isolated-directory and commit-message rules are unchanged.

The read-only source unit is pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). Its main was rechecked at the beginning and end of the mathematical work and remained at that commit. The [original question](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/input/70-bfss-finite-mass-point-spectrum.md) requires exact square-integrable positive physical eigenstates, all rotation sectors and both parities, with strictly positive finite accumulation of $2N\varepsilon_N$.

The immediate predecessor is [cba923a5636356a5f0438e3a6fdda3e0636e457b](https://github.com/TheorySwampland/research-atlas-cache/tree/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs). The attempt date continues the Asia/Shanghai convention. The user's instruction to prefer general derivations over examples is followed throughout: this batch has no new matrix example, rank sweep, or numerical physics calculation.

## The existing capture theorem and the scope correction

The original [adaptive forest theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/adaptive-forest-frame.md#ordinary-graph-estimate), equation (15), was read directly at the pinned commit. It gives a uniform all-form norm-loss bound for the complete forest.

The map identification uses the pinned [full physical-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/forest-physical-current.md), the [recursive eigenstate-source theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/recursive-eigenstate-source.md), equations (1)--(3), and the [soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md), equation (19). The refined retained correction changes the equation and its error accounting, not the forest analysis map.

The pinned [stopped-child current calculation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md#internal-and-free-energy-alternative), equations (24)--(25), already invokes norm capture for the same canonical coefficient.

The preceding graph-source note did not import this estimate and therefore withheld normalization. The present correction does not change its residual calculations. At its original already paid floor, the forest loss dominates the later orthogonal spectral loss and scalar-gate loss. This proves near-unit norm and permits normalization without adding a new floor.

This all-form statement also gives a compressed Gram lower bound on the original physical energy band. It does not make the forest isometric on all energies or preserve the band as a subspace. It does not capture the norm of a selected hard row or a chosen family of terminal patterns.

## Natural mass-window regularization

The newly used source input is the pinned [physical charge-scale form envelope](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-charge-form-envelope.md), especially its bilinear equation (3). This is a fixed-rank signed weak form theorem. Its derivation uses full-kernel reduced Hardy control and zero-mode graph norms. No rank-uniform bound for its $C_n$ is assumed or proved in this attempt; the cited analytic derivation remains an explicit dependency.

The actual total hard form is the bare graded curvature minus a bounded compact-soft operator. This identity is supplied by [the compact-current transfer theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/compact-current-transfer.md). Summing the fixed-rank bilinear estimate over children and the original direct sum costs $2\sqrt N\max C_n$, without a label-count or column-count factor.

The complete source budget and the ordering of intrinsic choices before the external floor are pinned to [soft-current cancellation, equations (23)--(25)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md#paying-the-source-at-all-ranks). Both source terms are retained. The actual coefficient is regenerated at the selected floor; an older coefficient is not simply assigned a smaller residual.

A bounded spectral projection of the canonical Hamiltonian commutes strongly with all sixteen left charges and the independent right Clifford actions. The high tail has norm $O(r_N/q)$ and charge norm $O(r_N)$. The complete hard-current debit is

$$
O\left(\widehat C_Nr_N/q+\mathfrak S_Nr_N/q^2\right)
$$

after division by $q$. The extra inverse charge in the bounded soft contribution is essential.

The smooth graph product is the one proved in the predecessor's [graph-source note](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/graph-source-regularization.md#a-joint-smooth-product-on-the-total-hamiltonian-graph), based on the earlier [smooth graph-core theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/smooth-graph-core.md). It is applied after the spectral projection. The Hamiltonian residual is obtained on a bounded spectral range, then by the proved graph multiplier; the original first-order residual is never differentiated.

The new result is a normalized conditional canonical source. Its spatial support is exact at the gate's inner thresholds; its later spectral support is only approximate with an explicit squared leakage bound. The operators and coefficient spaces vary with rank. None of these assertions constructs an exact original eigenvector.

## The redesigned common-width Ward gate

The prior [coupled inertia gate](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/coupled-inertia-gate.md) and [full coupled Ward theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/full-coupled-ward.md) supply the physical Hardy inequality, radius-weighted tail, total kinetic estimate, and compact-projection correction.

The new gate uses the full canonical physical radius, including the free centers, in every logarithmic width. Its derivative therefore has a common radial direction, while each gap derivative retains the already controlled inverse-gap weight. The finite-product derivative proof is valid at every child count and with common coordinate dependence.

The original quadratic Ward identity and actual soft and hard charge estimates are pinned to the [soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md) and [hard-current energy theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). The center primitive is retained so that the charge term is the total canonical charge.

The ordinary compact projections are never commuted through the gate or their own Hamiltonians. Their bounded Hamiltonian correction uses the actual compact support of $H_aP_a$, not a derivative bound on the gate. The soft charge is summed using its true graded anticommutation, so the width debit is a square-sum rather than the number of children.

The good primitive generally fails to map the charge domain into $L^2$. The new Hamiltonian commutator is a continuous weak form inherited from the signed current and the paid full flux. The bad primitive has a separate tail-supported $D(T)\to L^2$ bound. Neither is silently promoted to a bounded generator theorem. Small graph residuals alone are not used to cancel an unbounded primitive.

This gate is distinct from the smooth own-child graph product. The two theorems are not presented as properties of an unproved composite operation.

## All-radius geometry and current restriction

The finite-rank commuting-pair cover is pinned to the predecessor's [spatial theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/commuting-pair-spatial-exclusion.md). It covers the closed-ball family with arbitrary paired spectra, unrestricted remaining fields, and full spatial rotations. Its exact residual entropy exponent is retained, including the $O(n)$ spectral terms and the rotation-net contribution.

The original [volume-to-Dirichlet-gap input](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md#from-paid-volume-to-an-actual-gap) and the cache [bounded-right-action observer](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/compact-response-current.md#a-dimension-free-observation-lemma-for-a-bounded-right-action) are used at their general energy and radius parameters.

The new width cancels all growing observer energy and radius terms. The spectral split is performed separately at the actual increasing shell energy and retains its cross-term factor. The high part is summed by a convergent inverse-square series. The low part has a summable radius-weighted exponential observation. Monotone convergence removes any need to assume the weighted integral is initially finite.

The exact-response version requires $L_nT=v_0(y)T\mu$ with bounded scalar multiplication $v_0$. It does not allow an arbitrary bounded left operator in place of $v_0$. The scalar buffer commutes with $v_0$; a localized Gram operator need not commute with $\mu$. The ordinary compact projection inherits the same rates with a uniform condition-number factor after its exterior-onset factors cancel.

The actual hard-current result uses only the original child energy and the full canonical source, plus $|M_a|\le|X_a|^2$. This gives absolute integrability of the removed current. It does not apply a sharp scalar multiplier to the source vector or require a new cutoff Ward identity. The complete-source residual remains unchanged.

The algebraic criteria follow from the predecessor's [commutator-distance theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/algebraic-commutator-observation.md). Its approximants decrease the radius and therefore stay in the closed-ball family required here. No minimizing rotation or Gram eigenvector is differentiated.

The all-radius regions shrink with radius. No fixed angular width is proved at infinity, and child ranks below 400 remain outside the theorem.

## Review and reproducibility

The capture route was checked against the original forest definition and the exact source chain. Its later losses were reviewed as squared-norm losses: the spectral projection uses orthogonality, while the scalar gate uses positivity. This avoids weakening the normalization estimate by taking an unnecessary first power of the spectral tail.

The natural-window proof received an independent check of both floor terms, the uniform treatment of an unbounded intrinsic constant $G_N$, the graded forest sum, the bounded soft-current debit, graph-domain preservation, and the separation of transfer errors from the inherited leading-current error. The source norm and leakage constants were also checked to use only the upper mass-window endpoint.

The product-Ward proof received two independent checks of the arbitrary finite-product inequality, all three differentiated terms, the Hardy and radial coefficients, the first-order IMS constants, the genuine soft-charge square-sum, and the noncommuting Hamiltonian compression sign. Its weak-form scope was reviewed separately from the stronger bad-primitive $L^2$ property.

The all-radius proof received two independent checks of the complete finite-rank entropy exponent, actual observer parameters, growing Dirichlet gap, low/high cross cost, infinite-shell summation, gradient constants, and physical current scaling. Review clarified the closed-ball definition, the uniformly bounded source norm needed in the $o(h)$ corollary, and the condition-number factor in compact projection transfer.

Only exact rational powers, polynomial identities, free operator algebra, and coefficient inequalities are checked by the four scripts. They execute 24, 18, 31, and 42 named checks, respectively. No matrix examples, sampled configurations, or rank scans are performed. Analytic source and domain theorems remain explicit inputs rather than passed arithmetic tests.

These checks do not formally verify the inherited analytic results or settle the original point-spectrum problem. The new useful boundary is a normalized near-shell source, a paid whole-product geometric Ward flux, and a current restriction valid at every radius. The complementary current still requires an independent dynamical estimate.

# Source, inheritance and audit for the scalar Gaussian route

Date: 2026-10-28. Ninth continuation.

## Repository boundary

Owner requested continuation in `TheorySwampland/research-atlas-cache`, with only a brief progress statement in chat, and directed the research toward analytic completion rather than local numerical-bound refinement. Only the existing directory `problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/` is changed. The original problem and every other attempt are untouched.

The target main read at the start was `f802f10e6314b149e809266a699cf88acc63b9a3`; the previous published batch was `6404f106d7e2a707c0c87227da5a28abf680b22a`. The read-only source main was checked again and remained `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. Publication is rebased on the latest target head with a checked non-force ref update.

## Inherited result

The source root for the following files is [the pinned original unit](https://github.com/TheorySwampland/n4-sym-superconformal-index/tree/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy).

| File | Git blob | Use |
| --- | --- | --- |
| `work/envelope.md` | `46d3b0005af9b56fedb252a7eadf427e3627b47d` | Original support, vacuum, absolute coefficient majorant, local squared-norm equivalence, and existing four-charge Gaussian localization. |
| `work/toeplitz-norm.md` | `51f3b2cb9c3178938b7887754135bc007c12561e` | Distinction between signed canonical norms and gauge-integrand total variation. No Gaussian–Toeplitz positivity is assumed. |
| `work/geometry.md` | `15adba31f696150bdd5e6d599c4d4b3a41799e15` | The exact support cone, compact core optimization, upper semicontinuity, and the positive interior comparison. |
| `work/finite-beta-geometry.md` | `78b0f6fa52cbb49cdea8e70e6ec696f3b120422b` | Global finite transverse-temperature support inequality, its unique supporting core, and equality exactly on the scalar-dressed ray. |
| `work/strict-modulus-canonical-equivalence-57.md` | `5a63d16703426fac04bd5da132c182da5f38d771` | Compact facet-strip bound and finite-cover strategy, used only in the conditional necessity of the new pressure criterion. |

The prior eighth-batch notes `analytic-collective-contour-pressure.md` and `analytic-fiber-reduction.md` were read. The new sufficient coefficient theorem does not rely on their claimed convex-fiber regularity. Their exact total-variation pressure is used only as a possible upper input in equation (6) of the transform note; it is never substituted for the lower bound in the physical mixed norm.

The boundary-strip input is inherited through the pinned source's explicit statement and references. This batch does not claim an independent re-proof of the full normalized-Pieri chain. That input is not required for the sufficient tangent theorem, strict-torus filter identity, or geometric exposure theorem; it is needed for the direction from the universal original window conjecture to the necessary mixed-pressure limit.

## Established literature

The general Gaussian-ensemble and supporting-parabola mechanism is established, and is not a new invention of this attempt. Relevant primary sources are M. Costeniuc, R. S. Ellis, H. Touchette and B. Turkington, [The generalized canonical ensemble and its universal equivalence with the microcanonical ensemble](https://arxiv.org/abs/cond-mat/0408681), especially its vector-valued ensemble framework, and [Generalized canonical ensembles and ensemble equivalence](https://arxiv.org/html/cond-mat/0505218v2), especially section V. The primary manuscript text was read to check this attribution. The displayed factors, one-direction penalty, and all-rank signed-index transfer are derived directly in the present notes rather than imported as an already evaluated SYM result.

The source unit already proved recovery of both local rates from a four-dimensional Gaussian penalty after taking its strength to infinity. The new distinction is a single scalar penalty at fixed positive strength, exact realization by a scalar Fourier filter of the original strict-torus index, eight one-sided pressure-tangent conditions, and the exact target germ on the entire supported ray A≥4.

## Proof audit

The following normalization and logical points were checked in the analytic derivation:

- The raw localized pressure uses 1/(2N²), not 1/N², because its coefficients are squared. The local absolute-sum rate is recovered only after the polynomial-size window comparison.
- The scalar Fourier filter shifts its Gaussian center by b/(2τ). Its prefactor is exp(nbu+nb²/(4τ)); the autocorrelation formula doubles the exponent and changes the Gaussian normalization accordingly.
- The exact moment-generating identity shifts the scalar center by t₁/(2τ), shifts the transverse potential by −t⊥, and includes ut₁+t₁²/(4τ).
- The sufficient theorem proves central pressure convergence from one lower value and paired directional upper germs; it does not assume liminf and limsup agree.
- Chernoff parameters are fixed after selecting a fixed window and before taking all-rank limits. No interchange of the rank and window limits occurs.
- The geometric pressure value P₀ and derivatives (0,−3,−3,0) are proved only for the prescribed gravitational comparison. Their equality with the actual localized norm remains an open hypothesis.
- A scalar Gaussian alone plus one lower norm value is not enough to recover transverse charges without the transverse tangent or localization conditions.

Five Gaussian-exponent/tilt/heat-normalization identities were additionally checked by exact symbolic algebra with SymPy; no numerical values or sampled fixtures were evaluated. This check is not a formal verification of the analytic theorems. No numerical optimizer, sampled example, phase-grid certificate, new decimal bound, formal proof verification, or external independent review is claimed. Earlier numerical artifacts are left unchanged and not rerun. The exact heat equation is an identity with unresolved coefficient-dependent initial data, not a solution of the large-rank problem.

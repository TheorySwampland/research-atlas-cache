# Charge-stencil provenance and research decision

Date: 2026-10-28. Eleventh continuation. Only this attempt directory is modified. The source repository is read-only and frozen at `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. The target main initially read for this batch was `2d2bfc3e3546dbc78fc9fd1231966ae08b6742a0`; the preceding attempt commit was `a2f203614234f41de18f68e4e5f0a2616430b7ef`.

## Direction

The main unresolved input is a lower bound for the actual signed coefficient or scalar-Gaussian norm. Further improvement of local total-variation caps was not pursued. The selected analytic route is to isolate a contributing coefficient packet using neighboring original charge values, so that rank-dependent interference between separated phases does not itself require a new noncancellation conjecture.

The batch establishes the interpolation and exact lower-certificate mechanism. It does not supply the physical packet expansion, its original-cycle incidence, or its remainder. This is a reduction of a specific lower-bound obstruction, not a completed physical lower bound.

## Internal dependency

- The exact coefficient definition, support cone, charge quotient and original SU normalization are from [the immutable problem](../../../problem.md) and the source's [coefficient.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/coefficient.md).
- The strict-torus absolute coefficient majorant and Parseval convergence are from the pinned source's [envelope.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/envelope.md). They justify the unchanged original Cauchy integral; no new positive representation of the gauge integral is asserted.
- The mixed scalar-Gaussian norm, all-rank tangent criterion and two-strength variant are from this attempt's [ninth-batch bridge](scalar-gaussian-coefficient-bridge.md) and [exact transform](scalar-gaussian-transform.md).
- The supported-ray geometric value and chemical data are inherited from [finite-beta-geometry.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/finite-beta-geometry.md) and [scalar-gaussian-dressed-ray.md](scalar-gaussian-dressed-ray.md). They are not an actual index pressure input.
- The finite-head operator transfer in the source's [batch 61](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-dense-assembly-finite-head-transfer-61.md) was inspected as an alternative coefficient route. Its complete signed operator remains uncontrolled at macroscopic degree; a bound on its scalar transfer cost alone was not used as a lower bound.

## Established external method

Polynomial interpolation, Hermite interpolation and recovery of exponential-polynomial packets are established mathematics. A primary reference is D. Batenkov and Y. Yomdin, *On the accuracy of solving confluent Prony systems*, [arXiv:1106.1137](https://arxiv.org/abs/1106.1137), SIAM Journal on Applied Mathematics 73 (2013). The current note gives direct elementary proofs of the particular detector and Hermite matrix needed here; it does not claim to invent Prony recovery or use that paper's quantitative stability theorems without checking their assumptions.

Two primary physics references clarify why a complete expansion is still required. O. Aharony, O. Mamroud, S. Nowik and M. Weissman, [arXiv:2402.03977](https://arxiv.org/abs/2402.03977), analyze unequal-angular-momentum Bethe contributions, including large terms whose cancellation matters. F. Benini et al., [arXiv:2005.12308](https://arxiv.org/abs/2005.12308), identify a universal black-hole contribution while treating its dominance as a conjectural input. Neither supplies the complete all-rank coefficient expansion assumed in the present application. Different Bethe labels at a fixed physical fugacity are not automatically distinguishable coefficient characters.

The original dressed-phase proposal remains that of S. Choi et al., [arXiv:2501.17217](https://arxiv.org/abs/2501.17217). The specific local-window target is the repository's stated formulation. No inference from the broad proposal to the missing signed-norm lower bound is made. These focused source checks were not an exhaustive new literature audit.

## Boundary and rejected shortcut

The exact detector can separate distinct original four-fugacity vectors, including a complex-conjugate pair, but cannot distinguish chemical-potential lifts of the same vector. Contributions at the same vector must first be added with their actual signs. A nonzero finite jet can be recovered only when the complete expansion actually contains it.

A low-order saddle approximation is not automatically enough near node collisions: its error must be small compared with the inverse-interpolation loss. For a growing stencil, the Taylor error of an action is of order |k|²/N² and must be controlled. Neither complication is discarded by the subquadratic logarithm of a formal interpolation bound.

The exact total-variation limits in batches eight and ten remain upper-bound tools. Their matching lower rate is not a lower rate for a signed packet, an inserted coefficient, or the scalar-Gaussian norm.

## Check and next target

The general derivations were checked internally for the direction of the coefficient shift, Hermite normalization, the original four-variable alias relation, the Gaussian weight in the dual lower bound, and the all-integer-rank/window order. No numerical optimization, sampled example, old-certificate rerun, formal verification or external independent review is claimed.

The next concrete analytic target is a nonzero **fully assembled same-fugacity cluster** of the original coefficient integral together with an insertion-uniform remainder. A controlled finite family of distinct clusters then needs no additional arithmetic condition on their relative phases. The physical existence and size of such clusters, and the upper tangent input for the dressed ray, remain open.

# Batch 018: the global classical breakup minimum for every SU(3) angular spectrum

Date: 2026-10-28. Continue the existing attempt after batch 017 at `ed6f1b4a82eb5197ed8438295f02ef31bcd2aee9`. The source BFSS main was rechecked and remains `104716666422a5bb310d009b335baf713fea58a5`. All published changes are confined to this attempt.

**The original all-rank unbounded positive point-spectrum problem remains unresolved. No new higher-rank quantum eigenstate or actual quantum exclusion interval is obtained.** The advance is an exhaustive classical theorem, beyond the two equal-angular rays, and its full-quantum radius-budget consequence.

## 1. Arbitrary angular anisotropy is now included

For every complete spatial angular tensor with skew parameters a>=b>=c>=d>=0, the [new global theorem](../work/su3-global-angular-minimum.md) proves

\[
\boxed{\inf_{\mathrm{Gauss}=0,\;\operatorname{skew\,spec}L=(a,b,c,d)}H_B=F(b,c,d).}
\]

Here F is the exact SU(2) child minimum, hence the lowest classical SU(2)+1 breakup infimum. Every finite configuration is strictly above this number when L is nonzero. A separating sequence approaches it while retaining the full angular tensor and Gauss constraint. Thus every classical minimizing sequence at fixed nonzero angular momentum has divergent radius.

This includes all covariance anisotropies, position ranks, color orientations and momenta. It is not the calculation of another rotating ansatz. No quantum exterior theorem or eigenstate moment estimate is used in the classical proof.

The unequal-weight case needs a different kinetic argument from the opposite-pairing result used for equal weights. At a stationary angular orientation, repeated Lyapunov multipliers can mix unequal angular planes. A real-to-complex covariance majorization handles the entire repeated block and reduces it, for a lower bound, to at most four effective radii. The SU(3) covariance lower function is both coordinatewise monotone and Schur-concave, so all kernel directions and all extra position ranks are accounted for.

The remaining scalar problem closes with the harmonic radius h=xy/(x+y). For x>=y>=z>=w>=0, z>0,

\[
W(x,y,z,w)\ge h(z+w)+zw,
\qquad
\frac{a^2}{2x}+\frac{b^2}{2y}
=\frac{b^2}{2h}+\frac{a^2-b^2}{2x}.
\]

The only zero shape-error case has all four radii equal, and its child radii (y/2,y,y) cannot minimize the ordered child problem. This proves strictness rather than only a non-strict limiting inequality.

## 2. A new explicit radius penalty

When a>b and c>0, the same proof gives the phase-space inequality

\[
\boxed{H_B\ge F(b,c,d)+\frac{a^2-b^2}{2|X|^2}.}
\]

At a=b every bounded-radius classical region still has a positive gap, established by compactness and the strict global theorem; no new closed gap formula is claimed for all tied cases. The explicit equal-ray formulas from batch 017 remain unchanged.

## 3. Full quantum consequence on every positive-threshold ray

The [quantum continuation](../work/su3-general-angular-quantum-escape.md) treats exact ordinary highest-weight physical states with rho^(j)/k_j -> (a,b,c,d), c>0, and a stated uniform scaled first-radius expectation <=C. It retains the full Yukawa operator and uses no channel compression. For a>b it proves

\[
\boxed{\liminf_j q_3[\Psi_j]/k_j^{4/3}
\ge F(b,c,d)+\frac{a^2-b^2}{2C^2}.}
\]

This follows by integrating the global classical inverse-square gap against a unit-mass semiclassical measure and using Jensen's inequality. For a=b, the positive bounded-radius gap gives a strict excess as well. All angular root constraints are retained; fixing only four Cartan expectations would not justify the argument.

Under the separately inherited sharp **full-operator ordinary-sector** threshold asymptotic, every actual subthreshold eigenstate family on any fixed ray with c>0 must therefore satisfy

\[
\boxed{k_j^{-1/3}\langle |X|\rangle\longrightarrow\infty.}
\]

This extends the necessity from two equal rays to the full positive-threshold angular chamber. It is first-moment divergence, not escape of all probability. It neither rules out second-scale quantum binding nor proves that such eigenstates exist. The threshold interpretation retains its source proof-chain dependency; the classical theorem and stated-moment quantum excess do not use that dependency.

## Research decision and publication boundary

Changing to unequal angular weights cannot rescue the SU(3) **leading classical compact-core** binding route. The global theorem now exhausts that possibility, rather than leaving a further color or covariance search. The remaining positive mechanisms must use genuinely quantum subleading energy, an appropriate noncompact scale, embedded point spectrum, a different angular scaling regime, or another gauge rank. None is established by this batch.

A limited scalar relaxation exploration guided the new inequality; no floating-point value enters the published proof. No illustrative quantum model, spectral diagonalization, new research script or independent audit was added. Necessary internal reasoning addressed the repeated-multiplier block, majorization direction, singular covariance limit, harmonic-radius equality case and the exact distinction between classical and quantum claims. Primary matrix-theory background is identified in the proof and proved in the needed finite-dimensional form.

Provenance and hypothesis boundaries are recorded in [source-batch-018.json](../input/source-batch-018.json). Earlier reports and proofs are retained. Publication uses an expected-SHA update of main with no new temporary branch. The prior branch-cleanup inventory remains unchanged; no remote branch deletion was performed in this batch.

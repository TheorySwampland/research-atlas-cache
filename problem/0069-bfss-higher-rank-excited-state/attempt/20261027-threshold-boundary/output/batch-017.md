# Batch 017: global classical threshold and a quantum radius-budget obstruction

Date: 2026-10-28. This continues the existing attempt after batch 016, published at `6cfa0ab867da65aca786271f3dd3244c0ec7cf67`. The initial remote-main snapshot was `57ace64969e6f33862352ec3d7a16ea15819d31a`. Source BFSS main was checked and remains `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is modified.

**The original all-rank unbounded positive point-spectrum problem remains unresolved.** The new result is an exhaustive classical minimization on two angular rays, followed by a quantitative obstruction for full physical quantum states with a bounded natural-scale radius budget. It is not a higher-rank eigenvalue or a quantum absence theorem.

## 1. The entire classical configuration space is now included

The [global minimum proof](../work/su3-global-equal-angular-minimum.md) establishes

\[
\boxed{\begin{aligned}
\inf H_B\big|_{(J,J,J,0)}&=3\,2^{-2/3}J^{4/3},\\
\inf H_B\big|_{(J,J,J,J)}&=9\,2^{-4/3}J^{4/3}.
\end{aligned}}
\]

Both infima impose the **entire** spatial angular tensor and the actual color Gauss constraint. Every finite compatible configuration lies strictly above the appropriate value. The bounds are approached by explicit SU(2)+1 separating sequences. There is no finite classical minimizer on either ray.

This covers every color orientation, every covariance anisotropy, every allowed position rank, and every compatible momentum. It is not a test of one more finite-dimensional ansatz. In particular the anisotropic and higher-position-rank compact-core options left open in batch 016 cannot lower the leading classical energy on these two rays.

The three ingredients are all proved explicitly. First, the kinetic minimization at a prescribed equal-angular skew spectrum reduces the entire orientation problem to opposite pairing of the largest covariance eigenvalues; the proof uses the inverse Lyapunov equation and its stationary orbit, not a guessed paired rotator. Second, the exact SU(3) covariance identity is strengthened by the fixed length of the traceless square of every trace-unit color matrix. Its lower bound decreases under merging covariance eigenvalues. Third, a scalar endpoint argument gives the sharp constants 4 and 27 in the scale-invariant kinetic-potential products.

The classical theorem requires no quantum exterior theorem, moment hypothesis, adiabatic approximation, or numerical search.

## 2. Compact configurations have a quantitative excess

Let e_3=3*2^(-2/3), e_4=9*2^(-4/3), beta_3=(27/16)^(1/3), beta_4=(32/27)^(1/3). If |X|<=R J^(1/3), the same proof gives

\[
\boxed{H_B\ge e_m\min\{\beta_m,(1+1/(8R^2))^{2/3}\}\,J^{4/3}>e_mJ^{4/3}.}
\]

Thus every classical minimizing sequence must escape the natural core scale. This is uniform over momenta and all color shapes within that radius, not merely nonattainment at a previously chosen stationary point.

## 3. A consequence for the original quantum operator

The [quantum note](../work/su3-equal-angular-quantum-escape.md) considers normalized physical highest-weight vectors with ordinary types rho^(j)/k_j tending to (1,1,1,0) or (1,1,1,1). It retains the complete Yukawa operator and every physical Clifford component. If

\[
k_j^{-1/3}\langle |X|\rangle\le C,\qquad C\ge1,
\]

and the full energy is bounded on the k_j^(4/3) scale, then

\[
\boxed{\liminf_j\frac{q_3[\Psi_j]}{k_j^{4/3}}
\ge e_m+\frac{e_m}{2}\left[\left(1+\frac1{32C^2}\right)^{2/3}-1\right]>e_m.}
\]

The radius budget makes the scaled full Yukawa term o(1), while position and momentum tightness produce a unit-mass semiclassical measure with the **complete** angular constraint. The new bounded-region classical gap then yields the displayed strict quantum leading-order excess. This argument does not insert an unevaluated whole-band moment constant C_M; C is a stated uniform hypothesis on the particular family being tested.

Under the separately inherited sharp full-operator ordinary-sector threshold asymptotic, any actual subthreshold eigenstate family on either ray must therefore have

\[
\boxed{k_j^{-1/3}\langle |X|\rangle\longrightarrow\infty.}
\]

This concerns the first radius moment. It does not assert that all probability mass escapes, does not rule out a quantum bound state at a growing second scale, and does not prove that such eigenstates exist. The threshold comparison keeps its source proof-chain dependency. The classical minimization and the explicit compact-radius quantum excess do not use that dependency.

## Research decision

Stop trying to repair the two equal-angular compact-core routes merely by adding covariance anisotropy, more position directions, different color frames, or more general momenta: they are all covered by the new theorem. Viable remaining directions include unequal angular rays or a genuinely noncompact high-weight quantum mechanism with controlled intercluster corrections. A leading classical threshold identity cannot settle the sign of a subleading quantum binding correction.

The other source-complement, threshold-flux, and core-tail questions remain available. No additional generic detector or unevaluated finite matrix test was introduced. No illustrative example, numerical search, new research script, independent audit, or machine verification was performed. Necessary internal checks addressed the inverse-Lyapunov factors, zero covariance eigenvalues, all omitted position directions, the covariance-merging inequality, scalar endpoint signs, complete angular support, and the distinction between first-moment divergence and probability escape.

Provenance is in [source-batch-017.json](../input/source-batch-017.json). Prior proof files and reports are preserved. Publication uses an expected-SHA update of main and creates no temporary branch. The old branch deletions were not executed: the exposed connector still lacks a branch-delete action, and the container still has no usable GitHub name resolution or gh executable. The prior pending inventory and cleanup script remain unchanged.

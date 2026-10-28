# Threshold rigidity continuation after batch 018

Date: 2026-10-28. This continuation preserves the concurrently published batch-017 global equal-angular theorem and batch-018 arbitrary-angular theorem. It does not overwrite or re-attribute either result. New work is in [quantitative threshold-minimizer rigidity](../work/su3-threshold-minimizer-rigidity.md).

**The original all-rank positive quantum point-spectrum problem remains unresolved.** No new higher-rank eigenstate or quantum absence theorem is obtained.

## New dynamical information

For the three- and four-equal-angular SU(3) rays, let delta=H_B-e_m J^(4/3), k=m-1, and q_*=[J^2/(2(k-1))]^(1/3). The prior global theorem only forced minimizing configurations to escape. Retaining the unmerged covariance defect now proves, with explicit constants and an explicit small-excess regime,

\[
\boxed{q_1\ge J^2/(4\delta),\qquad
q_2,\ldots,q_m=q_*+O(\sqrt\delta),\qquad
q_{m+1},\ldots,q_8=O(\delta/q_*).}
\]

Here q_i are **all** position covariance eigenvalues, in decreasing order. The proof retains every color and position direction. A global AM--GM stability identity, rather than an unevaluated local Hessian constant, controls the internal radii. The unused directions are paid by the nonnegative pair-products that were discarded in the previous minimum proof.

The leading trace-unit color matrix must also approach a repeated-eigenvalue U(1) generator. If B_i is the orthonormal color frame and S_eta=sum_(i=2)^m ||[B_1,B_i]||^2, a matrix B_0 conjugate to plus or minus diag(1,1,-2)/sqrt(6) satisfies

\[
\boxed{\|B_1-B_0\|^2\le S_\eta/(m-2).}
\]

The remaining normalized color directions have an explicit distance bound to the embedded su(2) centralizer of B_0. These are quantitative frame statements, not a claimed full Born--Oppenheimer graph estimate after multiplying the frame error by the diverging outer radius.

Thus the only near-threshold geometry on these rays is resolved into one large outer scale, a uniquely normalized internal SU(2) core and collapsing unused directions. The outer separation is at least J/(2 sqrt(delta)). This makes the second-scale obligation concrete; it does not supply the sign of the missing quantum interaction at that scale.

## Additive core gap and quantum moment consequence

An additional all-configuration estimate is

\[
H_B\ge e_mJ^{4/3}+\min\{\Delta_mJ^{4/3},J^2/(2|X|^2)\},
\quad
\Delta_3=3\,25^{1/3}/4-e_3,\quad
\Delta_4=3\,2^{1/3}-e_4.
\]

It supplements the published valid radius bound. Its large-radius inverse-square coefficient is 1/2. Taking the greatest convex minorant of the displayed pointwise gap gives a sharper explicit quantum first-radius-moment consequence. With t_m=sqrt(3/(2 Delta_m)), define gamma_m(C)=Delta_m-C/t_m^3 for C<=t_m and gamma_m(C)=1/(2C^2) for C>=t_m. For a normalized physical ordinary-isotypic trial family with <|X|>/J^(1/3)<=C,

\[
\boxed{\liminf q_3[\psi_J]/J^{4/3}\ge e_m+\gamma_m(C).}
\]

The full Yukawa term is retained. A highest-weight **density matrix** preserves the energy and moment sums simultaneously, extending the argument to arbitrary ordinary-isotypic vectors without selecting a component with an uncontrolled radius moment. Comparing this result with the actual ordinary-sector essential threshold retains the previously listed source dependency. No additional sharp superspin threshold is assumed.

## Boundary and publication

The new contribution is quantitative stability and centralizer selection, not a second claim to have discovered the already published global minimum. The general unequal-angular result of batch 018 supersedes the earlier proposal to search unequal classical rays; it is preserved and should guide the overall project. The remaining positive routes require genuinely quantum subleading binding, a different noncompact angular scaling, embedded spectrum or another rank. This continuation does not close them.

A short classical exploration and symbolic derivative check preceded the analytic proof; neither supplies a numerical theorem premise. No quantum numerical example, diagonalization, new research script, independent audit or formal verification was added. Sources and publication baselines are recorded in [source-threshold-rigidity.json](../input/source-threshold-rigidity.json). Only this attempt is changed. Publication creates no new branch; the old branch cleanup remains unexecuted.

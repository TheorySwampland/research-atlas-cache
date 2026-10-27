# Eighth continuation: an analytic description of exact contour pressure

Date: 2026-10-28. The original signed-coefficient entropy identity remains unresolved. This batch proves analytic structure rather than improving the preceding numerical caps.

## Exact finite-displacement pressure

At arbitrary fixed strict physical radii, retain the **entire four-dimensional phase torus** and any closed interval of first-harmonic contour steps lying strictly inside the logarithmic Fourier tube. The original determinant-preserving collective graph is homologous to the undeformed SU cycle.

After removing the Haar collision logarithm exactly, its complete pair energy is a uniformly real-analytic kernel. The resulting full measure functional is
\[
 \mathscr E_\xi(\rho)=-\mathscr H(\rho)
 +B_{\xi,z_1(\rho)}(\rho,\rho),\qquad
 V_\xi=\sup_\rho\mathscr E_\xi(\rho).
\]
No Taylor majorant or source-mode truncation appears in this definition. The new theorem proves both
\[
 |\mathcal I_N|\le\mathcal T_N^\xi
 \le|\mathcal C|^{-1}\exp\{N^2V_\xi+K N\}
\]
and
\[
 N^{-2}\log\mathcal T_N^\xi\longrightarrow V_\xi
\]
uniformly on compact strict parameter sets. Here \(\mathcal T_N^\xi\) is the **full total variation on that particular collective graph**, not the signed index. The diagonal source, SU factor, collective Jacobian, collision term and empirical-parameter smoothing are included. The scalar cancellation is exact, and the linear-rank allowance is not optimized numerically.

## Finite nonconvex sector and unique convex fiber

Uniform exponential decay of the exact kernel's double Fourier coefficients implies that one finite low-moment correction makes its negative energy strongly convex. The same finite number \(M\) works for all physical phases in the compact parameter set.

Fixing the first \(M\) Fourier moments therefore leaves a unique optimizing probability measure, with a quantitative weighted-Fourier rigidity inequality. If \(P_{\xi,a}(c)\) is the associated convex profile, the exact graph pressure is
\[
 V_\xi=\max_{c\in\mathfrak M_M^\circ}
 \left\{D\sum_{m\le M}|c_m|^2/m-P_{\xi,c_1}(c)\right\}.
\]
The profile diverges at the moment-body boundary, so no atomic boundary optimizer is lost. Its convex dual is attained with a unique multiplier; the profile is \(C^1\), and the dual gradient is Lipschitz. A correctly differentiated self-consistent potential yields a Herglotz quadratic identity and a continuous square-root density for the **actual constrained optimizer**.

This is an exact finite-dimensional *outer* reduction. The remaining fiber is a uniquely solvable infinite-dimensional convex problem; its value has not been given in closed form. Neither a presumed saddle nor an unproved regularity condition on arbitrary near-optimizers is used.

## Original coefficient connection

Cauchy extraction of the original four-variable index gives the unevaluated analytic upper criterion
\[
 s_+(\alpha)\le\beta\cdot\alpha+
       \sup_{\omega\in\mathbb T^4}\inf_{0\le\eta\le\eta_0}V_{\beta,\omega,\eta}.
\]
It has full phase coverage and the original all-integer-rank/window order. The theorem does not evaluate its right side at the gravitational entropy and gives no signed-coefficient lower bound.

## Proof and review status

The [exact contour-pressure proof](../work/analytic-collective-contour-pressure.md), [convex-fiber and density proof](../work/analytic-fiber-reduction.md), and [source/boundary record](../work/analytic-contour-source.md) contain the derivation. This batch has no new numerical experiment, fitted extremizer, grid certificate or claimed numerical improvement. The earlier numerical certificates are preserved unchanged and were not rerun. The analytical derivation has been checked internally for its pair-counting factor, source diagonal cancellation, dependence on the empirical first moment, convexification sign, and constant-rotation term in the Herglotz equation. No formal verification or external independent review is claimed.

## Remaining target

The logarithmic tube restriction is essential to the analytic-kernel proof. It does not automatically extend to the larger pole-free elliptic-product domain across additional vector zeros. The original dressed coefficient-window equality remains neither proved nor refuted. Further work must determine cancellation-sensitive coefficient asymptotics or evaluate an appropriate exact variational/dual structure with the required phase and charge control; local numerical cap refinement is not the continuation target.

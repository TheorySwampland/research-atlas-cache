# Complete-source signed continuation

Date: 2026-10-28 (Asia/Shanghai). Third continuation of the same attempt. The original dressed-entropy proposition remains unresolved. This batch turns the preceding residual mechanism into an evaluated signed-integral certificate and replaces the source's unspecified uniform cancellation constant by an explicit one.

## Main result

Keep the original moduli \(P=e^{-1/17}\), \(Q=e^{-50/17}\), \(X=e^{-1}\), all four physical phases, and \(q=x_1x_2x_3/p\). Write \(V(\omega)\) for the complete real gauge-energy pressure, including the full negative Haar term. Define the closed four-dimensional phase box
\[
\Omega_*:\quad
|\alpha-0.3209109977740863|\le10^{-6},\qquad
|\beta_j+1.6732632256093569|\le10^{-6}\quad(j=1,2,3).
\]
These are independent angle variations; the box is distinct from the charge-space neighborhood in the previous batch.

Throughout \(\Omega_*\), the new exact certificates prove
\[
\boxed{2.03<V(\omega)<2.083543,}
\]
and, for the actual signed SU index at every \(N\ge2\),
\[
\boxed{
|\mathcal I_N(\omega)|
\le\exp\{N^2[V(\omega)-2\times10^{-9}]+187N+185\}.
}
\tag{1}
\]
Consequently the complete-box signed upper rate is below \(2.083542788\). This is a certified improvement relative to the actual real pressure, not an inference from an optimizer's feasible trial value. The improvement is small and does not reach the source's canonical gravitational comparison near \(0.306827\).

The [signed debit proof](../work/phase-box-signed-debit.md) and [real-pressure proof](../work/phase-box-real-pressure.md) give the full finite-rank and phase-domain statements. The latter's lower bound is only for \(V\); it is not a signed-index or coefficient lower bound.

## Why the new residual estimate is quantitative

For the complete source \(f_m=A_m+ib_m\), the preceding batch proved a pressure deficit for the real loop residual \(R_1\), together with a centered Gram bound for the complete imaginary force. The new step telescopes their correlated combination before bounding the tail:
\[
Y=b_1R_1+A_1D_1
=b_1z_1+\kappa_2\overline{z_1}z_2
+\sum_{m\ge2}(\kappa_{m+1}-\kappa_m)\overline{z_m}z_{m+1},
\]
\[
\kappa_m=A_1b_m-b_1A_m.
\]
Thirty-nine fixed rational Schur weights and an analytic infinite tail prove
\[
\left|\sum_{m\ge2}(\kappa_{m+1}-\kappa_m)\overline{z_m}z_{m+1}\right|
\le12\sum_{m\ge2}\frac{1-A_m}{m}|z_m|^2.
\tag{2}
\]
The first 255 weighted rows are enclosed over the entire phase box. Their largest upper bound is approximately \(11.20386118<12\); every later row is covered by a monotone geometric majorant derived from the full balanced letter.

Toeplitz positivity then gives \(|Y|>3/2\) on the actual energy band \(E\ge2\). Combining the real residual loss and the centered force bound yields
\[
\boxed{
(V-E)+\epsilon L\ge
\frac{9\epsilon/4}{16/3+16368\epsilon}
\quad(E\ge2).
}
\tag{3}
\]
The source's existing contour theorem applies at \(\epsilon=10^{-8}\). This batch certifies its complete remainder bound \(C(\epsilon)<11000000\), leaving a net loss above \(3.1186205\times10^{-9}\). Equation (1) uses the safer \(2\times10^{-9}\). No bath term, SU scalar, collision term, or Jacobian is silently discarded.

## The high-energy band is nonempty

The same nonnegative density works throughout the phase box:
\[
d\rho_{12}(\theta)
=\frac{|1+e^{i\theta}|^{24}}{\binom{24}{12}}\frac{d\theta}{2\pi}.
\]
Its moments vanish exactly above degree twelve. The full-source energy is certified to lie in
\[
2.03459236084130<E_\omega(\rho_{12})<2.03466518734024.
\]
Thus the band in (3) contains a concrete measure at every phase. The separate real-pressure cap is global over all probability measures: it combines exact interval bounds on source coefficients, the complete constrained Haar-energy inequality, a Toeplitz inequality for \(z_2\), and a rational tangent to a strictly concave one-variable upper bound. The upper value is below \(2.083542790\), so the sharper common rational cap \(2.083542790\) is valid without further phase-box error. Subtracting the certified signed decrement gives the stated bound \(2.083542788\).

## Explicit improvement on the entire deep exceptional set

A second route covers all physical phases with \(\operatorname{Re}f_1\ge11/8\). It uses logarithmic energy and annular Green capacity to quantify the analyticity argument underlying the source's earlier compactness theorem.

For the complete force, a lower Laurent coefficient and an upper analytic norm prevent its small-value set from carrying half the mass of a bounded-logarithmic-energy measure. The [Green-capacity lemma](../work/green-capacity-force-bound.md) proves an explicit force-square lower bound without requiring a smooth density or a stationarity assumption.

Substituting the full physical source bounds and the entire contour remainder gives
\[
d_* =\exp[-50000e^{100}]>0,
\]
\[
\boxed{
|\mathcal I_N(\omega)|
\le\exp\{N^2[V(\omega)-d_*]+330N+193\},
\quad N\ge2,\quad \operatorname{Re}f_1\ge11/8.
}
\tag{4}
\]
The [uniform theorem](../work/uniform-signed-pressure-gap.md) derives all constants. Equation (4) specifies a previously existential cancellation decrement, but its size is far too small to settle the gravitational target. Its role is a complete quantitative theorem over the full exceptional phase domain; the local interval certificate (1) is much stronger numerically.

## Exact structure of real equilibria

The [equilibrium density note](../work/equilibrium-density.md) sums the full real loop equations into a Herglotz quadratic identity. Every actual real-energy maximizer has a continuous density
\[
w(-\theta)=\sqrt{[A(e^{i\theta})^2+1+4B(e^{i\theta})]_+},
\]
where \(A,B\) are explicitly defined analytic Laurent series of the same physical source and moments. In particular,
\[
0\le w\le\sqrt{1+8\sum_m m|\operatorname{Re}f_m|}.
\]
This gives \(w<215\) under the uniform source constants and \(w<39\) on \(\Omega_*\). The associated Toeplitz upper bounds are valid constraints when optimizing the real pressure. They have not been proved for arbitrary near-maximizers or for maximizers of \(E-\epsilon L\), and are not imposed there in this batch.

## Verification and failure record

Three new certificate programs use only the Python standard library. The physical phase-box calculations use 120-bit dyadic intervals with outward integer/fraction rounding, exact rational Taylor remainder bounds, and complete infinite source tails. Every proof assertion is exact; floating displays are informational. The new uniform-gap certificate keeps its nested exponentials symbolic and verifies their required comparisons through finite positive series.

From the attempt directory:

```sh
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/phase_box_debit_certificate.py
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/phase_box_pressure_certificate.py
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/uniform_signed_gap_certificate.py
```

All three saved outputs report PASS. The exact-center specialization was also run with `--phase-halfwidth 0 --output output/canonical-center-certificate.json`. The prior three arithmetic certificates were not rerun, because this continuation introduces no change to their inputs or derivations.

Bounded NumPy/SciPy exploration is preserved separately in [the diagnostic record](../explore/force-projection/README.md). It suggested that the first imaginary-force projection can miss much of the true force near the gravitational energy level, while four real sine probes capture considerably more. A search setting both first residuals to zero did not find a positive-energy trial; this is an unsuccessful search, not a theorem. No floating optimizer result enters (1)--(4).

The new analytic steps were cross-checked for the Green normalization and energy-inequality directions, the Herglotz reflection and density cap, and the full-source weighted Schur and contour combination. The source's global-curvature obstruction still stands for its original functional. The present tiny-step signed improvements do not contradict that obstruction or certify a later terminal-flow energy.

## Remaining target

The original universal local coefficient-window entropy statement is neither proved nor refuted. The evaluated complete benchmark coefficient upper bound remains the inherited \(8.133312\); equations (1) and (4) concern the separate fixed-modulus signed canonical integral.

A useful next calculation should retain several real and imaginary transport directions and sharpen the directional or terminal contour estimate near the actual gravitational comparison. Merely increasing the precision of the present tiny decrement will not bridge the remaining pressure gap. Any phase-domain extension must keep all four physical phases and the full source, while any later contour step must retain the inherited contact and homology conditions.

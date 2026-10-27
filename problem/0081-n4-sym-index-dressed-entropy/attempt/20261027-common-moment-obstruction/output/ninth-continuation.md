# Ninth continuation: an analytic scalar-localization bridge to signed coefficients

Date: 2026-10-28. The original universal dressed coefficient-window entropy assertion is unresolved. This batch proves a conditional coefficient-completion criterion and its exact geometric target, not a new numerical pressure cap or a physical entropy equality.

## Main result

A Gaussian penalty in **only the scalar dressing charge** is enough to expose every point α_A=(A,3,3,0), A≥4, of the prescribed supported dressed ray. Its strength τ can be any fixed positive number, independent of rank; no τ→∞ limit is required for this exposure.

For the exact SU(N) coefficients, n=N², define
\[
 G_{N,\tau}(u,\lambda)=\frac1{2n}\log
 \sum_a|c_N(a)|^2e^{-2\lambda\cdot a_\perp}
 e^{-2\tau(a_1-nu)^2/n}.
\]
The proved transfer theorem states that one all-rank lower value and eight directional upper tangent conditions on this pressure imply the original local coefficient-window equality at the selected charge. A differentiable limiting pressure germ is a stronger sufficient hypothesis. Neither hypothesis is asserted to hold for the exact index yet.

The prescribed gravitational geometry gives the exact target at
\[
 (u,\lambda)=(A,g,g,g),\quad g=\pi/\sqrt{15}:
\]
\[
 \mathcal P_\tau=P_0=\pi\sqrt{15}/10,
 \qquad \nabla_{(u,\lambda)}\mathcal P_\tau=(0,-3,-3,0).
\]
Its maximizing charge is uniquely α_A, globally over the full support cone. Matching this physical pressure value and its tangent data would give
\[
 s_-(\alpha_A)=s_+(\alpha_A)=P_0+6g=\pi\sqrt{15}/2.
\]
The last implication is conditional. The physical norm lower bound and tangent control remain open.

## Exact integral connection

The localized norm is the L² norm of a scalar Gaussian Fourier filter of the **original fully signed index**, evaluated at an arbitrary strict scalar radius. The exact formula keeps all four charge labels, q=x₁x₂x₃/p, and the original SU normalization. It does not evaluate the index on the singular scalar boundary or create a positive gauge integrand.

An equivalent autocorrelation formula and a one-dimensional heat/logarithmic-heat equation were derived. Taking a modulus before the scalar Fourier filter recovers only an ordinary canonical upper bound plus an elementary Gaussian cost. In particular, batch eight's total-variation lower rate cannot supply the new signed-norm lower input.

The geometric exposure is global; the index bridge is also not restricted to a small fugacity phase box. Neither statement is a completed full-phase physical pressure comparison.

## Proof and audit

- [Coefficient bridge](../work/scalar-gaussian-coefficient-bridge.md): finite-rank convexity and tilt identity, tangent theorem, all-integer-rank concentration, original-window transfer, and uniform tail control.
- [Exact filter](../work/scalar-gaussian-transform.md): strict-torus Fourier/Parseval representation, autocorrelation, early-modulus limitation, and heat identity.
- [Dressed-ray exposure](../work/scalar-gaussian-dressed-ray.md): unique global geometric maximizer, exact target derivatives, and conditional necessity from the original universal assertion.
- [Source and boundary record](../work/scalar-gaussian-source.md): inherited input, established Gaussian-ensemble literature, and what has not been proved.

The derivations were internally checked, and five normalization identities were checked symbolically without numerical evaluation. No sampled example, numerical optimization, new decimal bound, formal verification, or external independent review is claimed. Earlier certificates remain unchanged and were not rerun.

## Remaining target

Prove the actual mixed-norm lower pressure and directional upper tangent data for the exact signed index. The new theorem makes these sufficient for the original scalar-ray coefficient entropy, while exposing why a lower bound on a gauge contour's total variation is not enough. The original universal equality outside that ray, all competing physical phases, and matching coefficient asymptotics remain unresolved.

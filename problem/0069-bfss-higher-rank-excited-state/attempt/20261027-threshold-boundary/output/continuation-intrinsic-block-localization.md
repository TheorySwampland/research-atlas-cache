# Intrinsic block localization continuation

Date: 2026-10-28. Continue the existing attempt from `3849a09b2b61bb6bf30c028093dedc8b27f6e213`, preserving numbered batch 018 and both named classical-rigidity continuations. The source main was rechecked at `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is changed.

**The original all-rank positive point-spectrum question remains unresolved. No positive SU(3) eigenstate, physical spectral exclusion interval or signed effective binding correction is obtained.** The new advance is an intrinsic smooth color split and a quantitative full-quantum localization, rather than another classical trial or a generic finite matrix detector.

## A canonical split that does not resolve the internal doublet

The [projector proof](../work/su3-intrinsic-block-projector.md) uses the top eigenvector of the color covariance x^t x, interpreted as a trace-unit Hermitian matrix B up to sign. On the explicit dominant, near-SU(2)+1 cone, the singleton eigenvalue beta of B is separated from the internal doublet even when that doublet is exactly degenerate. The rank-one color projector is

\[
P(X)=\frac{B^2+\beta B+(\beta^2-1/2)I}{3\beta^2-1/2}.
\]

It is sign independent, smooth, SU(3)-equivariant and invariant under spatial rotations. With R=sqrt(q_1), the proof gives the complete ambient derivative bounds

\[
\boxed{\|DP[u]\|\le4\|u\|/R,\qquad
\|D^2P[u,v]\|\le128\|u\|\|v\|/R^2.}
\]

No inverse internal eigenvalue difference occurs. The associated geometric color connection and its curvature have explicit R^(-1), R^(-2) bounds; its lift retains the whole 128-Majorana Clifford module. A full kinetic-form comparison pays this connection at order R^(-2). This is not an identification of the interacting fast-vacuum Berry connection or a claim of a globally flat frame.

## A sharper, genuinely cross-block classical scale

Retain every block-diagonal degree of freedom and set

\[
X_I^{\rm bd}=PX_IP+(1-P)X_I(1-P),\qquad d^2=\|X-X^{\rm bd}\|^2.
\]

The earlier exact positive quartic defect now gives, throughout the stated configuration cone,

\[
\boxed{V_B-\Phi\ge\frac9{32}R^2d^2.}
\]

For every classical equal-angular near-threshold configuration in the previous explicit small-excess regime, this implies

\[
\boxed{d^2\le\frac{32\delta}{9q_1}\le\frac{128\delta^2}{9J^2}.}
\]

This is the actual off-block displacement, not an error in a normalized color frame. The improvement over 40delta/q_* comes from retaining slow internal shape changes rather than discarding them in the approximation. No new claim about a gauge-admissible approximate momentum is made.

## Full physical quantum localization at the natural transverse width

The [quantum proof](../work/su3-intrinsic-quantum-tube.md) retains all 72 bosonic derivatives and the full Yukawa operator. The actual matrix potential on the cone is bounded below by

\[
\Phi+\frac9{32}R^2d^2-8\sqrt{15}R.
\]

Scalar gauge- and ordinary-rotation-invariant cutoffs at d of order K/sqrt(R) have the exact IMS cost

\[
\boxed{\frac12\sum_{\pm}|\nabla\chi_\pm|^2
\le400R/K^2+4/R^2.}
\]

On the exterior part, the full physical form obeys

\[
\boxed{q_3[\chi_+\psi]\ge\tfrac12\|\nabla(\chi_+\psi)\|^2
+c_K\int R|\chi_+\psi|^2,\qquad
c_K=9K^2/32-8\sqrt{15}>0\ (K\ge16).}
\]

An additional explicit invariant shape partition enters the cone at IMS cost at most 2^23/R^2; it does not silently assume shape localization. For any normalized physical state supported in R_0<=R<=2R_0 and with q_3[psi]<=E, the resulting estimate is

\[
\boxed{
\int_{\Omega_{\rm in}\cap\{d\ge2K/\sqrt R\}}|\psi|^2
\le\frac{E/R_0+800/K^2+(2^{23}+4)/R_0^3}{c_K}.}
\]

The inner cone is defined explicitly and contains the entire stated classical small-excess set. The estimate controls its quantum off-block exterior without a fast-mode truncation. It does not bound the other shape regions. The original measure is retained, so no uncomputed coordinate Jacobian is used.

## Research boundary

The moving color split now has a regular differential budget, and the dominant potential defect has been combined with the true kinetic and full fermion terms. The new tube bound is at absolute energy E; it does not subtract an excited child energy. In the regime E much larger than R_0 it need not be small at fixed K. Nor is a position-support exterior the orthogonal complement of a fast spectral ground projection. Using it as that complementary inverse would still be incorrect.

The next dynamical task is an energy-shifted slow-fast comparison on the surviving tube, retaining the actual internal spectrum, virtual fast excitation, physical metric and normalized channel. Its signed subleading term remains unknown. Scalar localization preserves ordinary Spin(9) type but is not asserted to preserve the nonlocal superspin projection.

This continuation has analytic proofs and necessary internal algebra/domain checks only. It includes no numerical example, quantum diagonalization, new research script, independent review or machine verification. No subagent execution is claimed. Prior proof files and reports are left unchanged. Source and publication baselines are in [source-intrinsic-block-localization.json](../input/source-intrinsic-block-localization.json). Publication uses an expected-SHA main update, creates no temporary branch, and does not claim that the old pending branch cleanup was executed.

# Fourth continuation: fiber rigidity and sharper signed pressure

Date: 2026-10-28 (Asia/Shanghai). Status: the original N=4 SYM dressed local coefficient-window entropy proposition remains open. This batch is confined to the established attempt under problem 0081.

## Verified new bound

For the same box of **four independent physical phases** of half-width $10^{-6}$ around $(0.3209109977740863,-1.6732632256093569,-1.6732632256093569,-1.6732632256093569)$ and the original one-nome moduli, exact arithmetic certifies

\[
 2.03<V(\omega)<2.0712,
\]
\[
 |\mathcal I_N(\omega)|
 \le\exp\left\{
 N^2\left[V(\omega)-6.7\times10^{-8}\right]+187N+185
 \right\}\qquad(N\ge2).
\]

The earlier conservative upper cap was $2.083543$; the earlier safe signed decrement was $2\times10^{-9}$. This batch improves both without deleting any source mode or contour remainder. The combined signed pressure exponent is below $2.071199933$, still far above the gravitational canonical comparison near $0.306827$.

The improvement uses an exact third-moment inequality, rational tangent certification, and tighter complete-source head/tail accounting in the *inherited* admissible contour remainder. The new script is independent of floating-point optimization and reports PASS, conditional on the two already saved exact interval source certificates.

## Structural result

When every real higher-mode coefficient satisfies $A_m<1$ (as on the full source's one-nome torus), fixing $z_1=c$ gives a **unique** minimizer $\rho_c$ of the complete positive higher-mode penalty. At fixed $z_1$, every trial measure obeys a weighted Fourier stability inequality bounded by its real-energy deficit.

For the full imaginary-force square $L$, define the explicit finite source-dependent constant $K$ from the source's absolutely convergent Fourier coefficients. Then

\[
 0\le\sup_\rho(E-\epsilon L)
 -\max_{0\le r<1}\{W(r)-\epsilon L(\rho_r)\}
 \le\frac{\epsilon^2K^2}{4}.
\]

Thus the *entire signed variational functional* has a one-dimensional first-moment approximation to second order in the contour step; the exact right derivative at zero is given by the minimum force square among real equilibria. This is structural, not a gravitational bound or proof that the original signed integral equals the variational expression.

## File and reproduction

- work/fiber-pressure-rigidity.md: unique fiber optimizer, weighted deficit rigidity, force stability, scalar signed-variational reduction
- work/sharper-phase-box-pressure.md: complete mode-dependent pressure proof and revised contour remainder
- script/sharper_signed_certificate.py: finite standard-library exact rational checks
- output/sharper-signed-certificate.json: PASS output
- output/report.md and ATTEMPT.md: cumulative continuation

Run from the attempt root: python script/sharper_signed_certificate.py. The script reads output/phase-box-pressure-certificate.json and output/phase-box-debit-certificate.json from the preceding batch.

## Open end

The fixed one-nome pressure bound has not crossed the gravitational comparison. The complete original coefficient-window bound $8.133312$ is unchanged. Next useful work: solve or bound the fixed-first-moment convex minimizer and its imaginary-force norm on the relevant full physical phase domain, then quantify admissible finite-step or terminal contour deformations rather than merely refining small-step constants. Any coefficient transfer still requires its own normalization and phase-domain proof.

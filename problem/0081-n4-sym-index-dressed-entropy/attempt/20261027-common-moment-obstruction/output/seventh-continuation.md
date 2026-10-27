# Seventh continuation: signed curvature on a larger phase domain

Date: 2026-10-28. The original dressed coefficient-window entropy proposition remains unresolved.

## Result

The four independent physical phase half-widths are enlarged from $10^{-6}$ to $10^{-4}$, keeping their exact centers, the original one-nome moduli and $q=x_1x_2x_3/p$. On the entire enlarged closed box,
\[
|\mathcal I_N(\omega)|\le\exp\{2.045N^2+22N\},\qquad N\ge2.
\]
The $N^2$ pressure cap improves from $2.053$ to $2.045$ while the box volume grows by $10^8$. The linear-rank allowance grows from 15 to 22. On the old box the previous bound remains available and the minimum of the two may be used; the new finite-rank bound is smaller there for $N>875$.

## New ingredient

The contour still uses the first-harmonic, determinant-preserving collective direction, now at step $\eta=17/1000$. The physical source is not truncated. Its signed second variation is kept as an explicit distance-two quadratic form in all Fourier moments, rather than replaced by a global absolute curvature constant. Only the higher exponential tail is bounded in modulus, using the resummed tail after quadratic order.

Two infinite weighted quadratic-form bounds and the convex-dual square completion reduce the complete-measure estimate to degree-six polynomial inequalities. The exact verifier checks 7000 positive Bernstein coefficients over 1000 panels covering $|z_1|\in[0,1]$. It includes the full source tail, original SU factor, Haar collision distortion, determinant Jacobian and all finite-rank smoothing costs.

## Verification

[Proof](../work/signed-curvature-contour.md), [source record](../work/signed-curvature-source.md), [integer candidate data](../script/curvature-dual-data.json), [verifier](../script/signed_curvature_certificate.py), and [executed certificate](signed-curvature-certificate.json) are saved. A separate [exact identity regression](../script/signed_curvature_identity_check.py) and [its output](signed-curvature-identity-check.json) check 60 Gaussian-rational fixtures. Both programs were actually run and returned PASS.

```sh
uv run --no-project python script/signed_curvature_certificate.py
uv run --no-project python script/signed_curvature_identity_check.py
```

All proof comparisons use exact rational arithmetic or outward intervals. No floating optimum is accepted as a certificate. Bounded discovery and arithmetic implementation failures are recorded separately; no external independent review is claimed.

## Remaining target

The canonical cap is still above the inherited gravitational target near $0.306827$. The enlarged phase box is not the whole torus. The coefficient-window benchmark $8.133312$ is unchanged, and no new signed-index lower bound is established. The next substantive target is an exact finite-product or multi-directional contour estimate that can exploit the larger pole-free domain, rather than rely only on the narrow logarithmic Fourier tube.

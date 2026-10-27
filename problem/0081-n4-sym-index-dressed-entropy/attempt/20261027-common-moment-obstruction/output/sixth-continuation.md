# Sixth continuation: finite projected contour and a larger signed gap

Date: 2026-10-28. This batch changes the deformation direction, rather than only tightening the old full-force Taylor constant. The original local coefficient-window dressed-entropy proposition remains unresolved.

## Result

On the same closed box of four independent physical phases, with the original one-nome moduli and complete SU index, the new exact certificate proves
\[
 |\mathcal I_N(\omega)|\le\exp\{2.053N^2+15N\},\qquad N\ge2.
\]
Using the re-verified positive real-pressure witness $V(\omega)>2.06147$, it also gives
\[
 |\mathcal I_N(\omega)|\le\exp\{N^2[V(\omega)-0.0084]+15N\}.
\]
The earlier numerical signed cap was $2.06168$, and the earlier safe decrement relative to $V$ was $0.00008$. The new decrement is 105 times larger. These are upper bounds on the actual signed integral, not signed-index lower bounds or a new coefficient-window result.

## Mechanism

The new center- and determinant-preserving graph is
\[
 \theta_j\longmapsto\theta_j+\frac{i}{125}
 \operatorname{Im}(e^{i\theta_j}\overline{z_1}).
\]
Only the **direction** uses the first harmonic. Every mode of the physical source is retained. Its first variation is not assumed to be negative everywhere. Instead, the all-mode convex-dual square-completion inequality absorbs that variation together with a variance-dependent source remainder and an exact Haar chord-distortion bound.

After eliminating the higher-moment deviations by square completion, the certification reduces to degree-five polynomial inequalities on the full first-moment interval $[0,1]$. The verifier checks 6000 positive Bernstein coefficients on 1000 panels. The full source tail, original SU scalar, determinant Jacobian and Poisson-smoothing error are all included; the scalar is bounded by one and the total linear-rank cost is below $15N$.

## Reproduction

The [proof](../work/projected-contour.md), [dependency record](../work/projected-contour-source.md), [verifier](../script/projected_contour_certificate.py), and [executed certificate](projected-contour-certificate.json) are retained. Run from the attempt directory:

```sh
uv run --no-project python script/projected_contour_certificate.py
uv run --no-project python script/projected_identity_check.py
```

Both runs completed with PASS. The first uses exact integer/Fraction arithmetic and outward 120-bit intervals; the second is a separate Gaussian-rational regression of the algebraic identities. The preceding complete fifth-batch verifier was also run after restoring and hashing its exact repository files, and reproduced PASS. No external independent review is claimed.

The bounded floating [step exploration](../explore/projected_probe.py) and its [record](../explore/projected-probe.json) are diagnostic only. It suggested the choice $\eta=1/125$. Larger tested steps eventually worsened the conservative bound; this is not a theorem excluding larger or different contours. No floating value is used by the exact verifier.

## Remaining target

The signed pressure cap is still above the canonical gravitational comparison near $0.306827$, and the certified box does not cover the full physical phase domain. The original coefficient-window benchmark $8.133312$ is unchanged. The new result supplies an evaluated finite-displacement alternative to the full-force direction; it does not solve or refute the original entropy identity.

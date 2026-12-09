# A strip localization test in terms of nonlinear magnetic prediction

The [reflected seam excess](closed-collar-reflected-seam-score.md) is positive for every strength. Its block entirely beyond a proposed strip can be evaluated by a one-slab prediction residual, with an exact bound that does not involve the inverse covariance of the whole joined graph. The strip can have arbitrary width.

## Compare the even and odd Schur complements

Use the reflected matched seam and its common Gaussian port field \(y\). In one slab split the spins into the strip \(B\), containing all ports, and its interior complement \(I\). Keep \(S=\mathbb E\operatorname{Cov}(s\mid y)\), \(D=\operatorname{Cov}(\mathbb E[s\mid y])\), and let
\[
 H=S_{IB}S_{BB}^{-1},\qquad
 Z=s_I-Hs_B,\qquad
 S_*=S_{II}-S_{IB}S_{BB}^{-1}S_{BI}.
\]
These are computed in the odd channel \(S\). Write \(D_Z=\operatorname{Cov}(\mathbb E[Z\mid y])\), \(D_{ZB}=\operatorname{Cov}(\mathbb E[Z\mid y],\mathbb E[s_B\mid y])\). The Schur complement in the even channel \(S+2D\), after subtracting \(Hs_B\) from \(s_I\), is \(S_*+2N\) where
\[
 N=D_Z-2D_{ZB}(S_{BB}+2D_{BB})^{-1}D_{BZ}\succeq0.
\]
One way to see the sign is to let \(\varepsilon\) be independent of \(y\), centered with covariance \(S_{BB}/2\). Then \(N\) is the error covariance for the best linear prediction of \(\mathbb E[Z\mid y]\) from \(\mathbb E[s_B\mid y]+\varepsilon\). If \(d=\|S_{BB}^{-1/2}D_{BB}S_{BB}^{-1/2}\|\), the elementary Gram inequality for this noisy regression gives
\[
 (1+2d)^{-1}D_Z\preceq N\preceq D_Z.
\]
For the lower bound, write the two centered predictor maps as \(X,Y\) from \(L^2(y)\) to their coordinate spaces. In the regression formula the operator removed between \(X\) and \(X^{\mathsf T}\) is \(Y^{\mathsf T}(S_{BB}/2+YY^{\mathsf T})^{-1}Y\); its eigenvalues are \(\lambda/(1+\lambda)\) with \(\lambda\le2d\). This proof does not invert \(D_{BB}\).

Since the bare coupling has no \(I,I\) block, the deep block of the positive excess \(E=-K^{UL}_t-tB_{\rm seam}\) is exactly
\[
 E_{II}=\tfrac12[S_*^{-1}-(S_*+2N)^{-1}],
 \qquad
 0\preceq E_{II}\preceq S_*^{-1}D_ZS_*^{-1}.
\]
The upper bound follows by the resolvent identity in its symmetric positive form. It is uniform in the number of spins. In raw units \(S_*\) is bounded below by the same finite-energy constant as \(S\), since \(S_*^{-1}\) is a principal block of \(S^{-1}\).

## Separate the linear and nonlinear strip signals

Set \(g(\eta)=\mathbb E[s_I\mid s_B=\eta]-H\eta\), with the conditional expectation taken in the isolated slab. It is also the conditional mean in the joined slab: the field and the seam only use the strip. Thus \(D_Z=\operatorname{Cov}(\mathbb E[g(s_B)\mid y])\preceq\operatorname{Cov}(g(s_B))\) under the true one-slab marginal of the joined state. This yields a direct sufficient estimate for any deep test \(v_I\):
\[
 v_I^{\mathsf T} E_{II}v_I
 \le \operatorname{Var}\big[(S_*^{-1}v_I)^{\mathsf T}g(s_B)\big].
\]
This concerns an odd-channel linear predictor \(H\), not a projection chosen separately for each magnetic probe. The right-hand variance still includes any mismatch between that predictor and the ordinary linear predictor of the single-slab marginal.

There is also an exact support criterion. For strictly positive port strengths, \(E_{II}\) vanishes if and only if
\(\mathbb E[g(s_B)\mid s_{\rm ports}]=0\) for every port configuration in the isolated slab. Indeed the inequalities above give \(E_{II}=0\) iff \(D_Z=0\). The conditional mean \(\mathbb E[Z\mid y]\) vanishes identically then, by symmetry and continuity; expanding its field numerator over the port configurations gives the criterion, and the reverse direction is immediate. Because \(E\) is positive, \(E_{II}=0\) also forces all strip-to-interior blocks of \(E\) to vanish. More generally,
\[
 |v_I^{\mathsf T} E_{IB} w_B|
 \le (v_I^{\mathsf T}E_{II}v_I)^{1/2}
      (w_B^{\mathsf T}E_{BB}w_B)^{1/2}.
\]
In the planar Fourier modes \(|k_1|=O(R^{-1})\), multiplication by the signed shear and Ward normalization gives a bounded factor \(R\,2i\sin k_1\). Accordingly the same positive energy estimate controls both mixed-strip errors of truncation in those modes, without absolute values on the transported spin coefficients.

The missing estimate is a small variance of this conditional magnetic prediction residual at strip width \(o(R)\), relative to the full excess energy of the same buffered probes. The criterion does not assert that such a thin strip works; a continuum precision tail can obstruct direct truncation. A renormalized strip observable is a separate option, as is extending this reflected calculation to the Euclidean folds.

# Unbounded nonlinear plane-prediction rank on actual critical scales

**Result.** Take the original SQ sequence and the exact critical free law
used in the cache's HPS/SMR plane prediction theorem. Either the model
has a Coulomb QFT tangent (giving comparator D and E), or, for every
fixed integer \(n\), there are \(n\) fixed nonnegative smooth probes
supported in disjoint slabs at positive distance from the plane and a
\(c_n>0\) with the following property. For all sufficiently late SQ
radii, let \(Y_{j,R}\) be their bulk reads in the original SQ units,
\(\mathcal P_R\) the full microscopic plane sigma field and \(\Pi_R\)
the projection onto the closed linear span of all plane spins. Then
\[
 \operatorname{Gram}\left(
 \mathbb E[Y_{j,R}\mid\mathcal P_R]-\Pi_R Y_{j,R}
 \right)_{j=1}^n \ \succeq\ c_n I.
 \tag{1}
\]
No Gaussianity, Riesz kernel, or choice of a new radius subsequence
is required for (1). The order of quantifiers matters: the probes,
constant, and first applicable radius may depend on \(n\).

## Inputs and uniform spectral windows

Use [HPS and SMR](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/navigation/topic/prediction.md#u332-e-spectral-mass-prediction-defect):
every sequence on the SQ list has a further actual NKO kernel
subsequence. For fixed separated sources the whole Gram matrix on
the left of (1) converges on it to the integrated spectral variance
of the sources. This uses the conditional-product identity for the
actual complete plane and the exact full linear regression limit,
not a finite set of linear plane smears. The SQ bound from the
[sharp trace](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/sharp-time-trace.md)
gives, uniformly, a contact-free kernel
\(K(s)=F(s)/(4\pi s)\lesssim s^{-3/2}\) for \(0<s\le1\), where
\(F(s)=\int e^{-sm}\,\eta(dm)\) with \(\eta\ge0\).
The unit covariance normalization satisfies \(M(1)\asymp1\)
uniformly, where \(M(r)=\int_{|x|\le r}K(|x|)\,dx\);
this follows also by comparing the SQ normalization to the
unit-box susceptibility and using cubic monotonicity.

If the Coulomb tangent is absent, the [exact critical endpoint comparison,
(23)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#strict-upper-growth-is-exactly-the-absence-of-a-coulomb-tangent)
gives \(\chi_L/\chi_l\le A(L/l)^{2-\varepsilon}\) for large
\(L\ge l\). Use it with \(L=R,\ l=\lfloor rR/\sqrt3\rfloor\)
and pass to each SQ kernel. The small cube lies inside the ball
of radius \(r\), and the SQ covariance units are uniformly comparable
to susceptibility units. Thus
\[
 c r^{2-\varepsilon}\le M(r)
 =\int_0^r sF(s)\,ds\le Cr^{3/2}\qquad(0<r\le1)
 \tag{2}
\]
with common constants. Radii are fixed in this lattice limit. Shrink
\(\varepsilon\) if necessary so that \(0<\varepsilon<1/2\).

For small \(r\), (2) gives \(M(r^2)\le Cr^3\le M(r)/2\).
As \(F\) decreases,
\(M(r)-M(r^2)\le r^2 F(r^2)/2\), hence
\(F(s)\ge c' s^{-\varepsilon/2}\) for small \(s\).
The upper bound \(F(s)\le C s^{-1/2}\) gives
\(\eta([0,L])\le eF(1/L)\le C'L^{1/2}\) for \(L\ge1\).
Also
\[
 F(s)\le \eta([0,s^{-2}])+e^{-1/(2s)}F(s/2).
\]
Combining, \(c_1 L^{\varepsilon/4}\le\eta([0,L])\le C_1 L^{1/2}\)
for all sufficiently large \(L\), with constants common to all these
actual kernels. In particular one can pick \(n+1\) bounded intervals
\(I_0,\dots,I_n\subset[1,\infty)\), ordered with gaps at least one,
with \(\eta(I_i)\ge1\) for every kernel. Recursively pick the next
upper endpoint so its cumulative lower bound exceeds by one the
cumulative upper bound at the next lower endpoint. Subtraction for
the half-open choice of intervals proves the claim regardless of atoms.
No regular variation or spectral density is used.

## A fixed set of positive probes

Fix \(h>0\) and a nonzero nonnegative \(\psi\in C_c^\infty(\mathbb R^2)\).
Start with the positive measures \(\delta_{jh}\otimes\psi(z)\,dz\),
\(1\le j\le n\). In the SMR formula at tangential momentum \(p\),
write \(\omega(p,m)=\sqrt{|p|^2+m^2}\),
\(\nu_p(dm)=\eta(dm)/(2\omega(p,m))\) (up to a fixed Fourier
convention), and \(x=e^{-h\omega(p,m)}\). The spectral amplitudes
are \(\hat\psi(p)x^j\); subtraction of completed linear prediction
is subtraction of one constant in this fiber. Choose a compact
annulus of positive area with \(|\hat\psi|\) bounded below. It exists
near zero since \(\int\psi>0\). For \(p\) on this annulus each
\(\nu_p(I_i)\) has a positive common lower bound. The allowed
\(x_i\) for \(m_i\in I_i\) are uniformly distinct, by the positive
gaps and bounded intervals. The matrix \((x_i^j)_{i,j=0}^n\)
is then uniformly invertible (its Vandermonde determinant is
bounded away from zero and entries are bounded). It follows for
any coefficients \(a_j\) and any constant \(b\) that
\[
 \sum_{i=0}^n\left|\sum_{j=1}^n a_j x_i^j-b\right|^2
 \ \ge\ c\sum_{j=1}^n |a_j|^2.
\]
Average in each \(m_i\) using the normalized restriction of
\(\nu_p\) to \(I_i\) and multiply by the common lower bound on
their masses. The resulting lower bound also holds for the
full \(\nu_p\) integral after minimizing over \(b\).
Finally integrate over the annulus and include \(|\hat\psi|^2\).

Replace each time delta by the same nonnegative unit bump of width
\(\delta\) centered at \(jh\), with \(\delta<h/3\). This multiplies
the nonconstant columns by the same Laplace factor at each row.
On the selected compact mass and momentum set this factor converges
uniformly to one, so the perturbed matrices keep a common positive
smallest singular value for one fixed \(\delta>0\). Thus the statement
uses fixed smooth probes, not lattice plane point reads. Take half
the resulting continuum Gram floor for \(c_n\). A sequence of
arbitrarily late violations of (1) would admit an actual NKO kernel
subsequence; its matrix converges by HPS/SMR to a matrix above
\(2c_n I\), a contradiction.

## Consequence and remaining gap

Appending at most \(k<n\) arbitrary extra square-integrable features
of the plane to the whole linear plane space cannot recover these
\(n\) conditional means by linear regression. After projecting the
features orthogonally off the linear space, their span has dimension
at most \(k\). The projected Gram matrix has rank at most \(k\);
on its kernel the unprojected residual keeps (1), so the sum of the
unrecovered squared norms is at least \((n-k)c_n\). The features may
vary with lattice radius and need not themselves be linear in spins.
This is a restriction on the final **linear decoder** from the
features; it is not a restriction on arbitrary nonlinear decoding.

The cache's earlier [Riesz rank theorem](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/navigation/topic/boundary.md#u337-riesz-boundary-rank)
concerns a pure-power kernel and a continuum Gaussian state;
the earlier [reflected rank note](reflected-boundary-rank.md) concerns
the full reflected covariance at fixed momentum. Here the rank floor
is after subtraction of the optimal microscopic linear predictor,
uniform across the original late SQ sequence without a pure-power
premise. It strengthens the obstruction to finite-state linear
screening but does not provide a fixed separated three-pin probe
that can read even one residual coordinate. In particular it does
not lower-bound AF16 or prove B.

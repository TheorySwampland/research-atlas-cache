# Two identical Ward values test the flat magnetic shear

Take the plane \(z=0\) and tangential translation in direction \(e_1\). The two magnetic probes will be separated by the plane. Moving **both** probes by the same small normal displacement, while keeping them on their original sides, leaves the Ward target exactly unchanged by translation invariance. That comparison gives a sharp test of the local magnetic direction suggested by the lattice rewire. It uses two fixed compact smooth probe pairs, not fitting a scalar across a continuum of measurements.

## The actual planar bond direction

On the lattice, shift the entire upper half by one tangential step (or use the periodic tangential directions in a finite slab). Its positive and negative rewires change only the normal bonds at the cut to diagonals. The signed linear score on the entire cut, up to overall sign, is
\[
 \frac{\beta_c}{2a}\sum_x \sigma_{x,0}
  (\sigma_{x+e_1,1}-\sigma_{x-e_1,1})
 =
 -\frac{\beta_c}{2a}\sum_x(\sigma_{x,1}-\sigma_{x,0})
  (\sigma_{x+e_1,0}-\sigma_{x-e_1,0}).
\]
Here \(x\) is tangential, and the equality is exact by summation by parts: the contribution with both factors on level zero is identically zero. The local product on the right defines a compact patch direction by multiplication by a smooth tangential cutoff. At a cutoff edge that is a choice of local direction, not the equality obtained by simply weighting the left side. It is an actual even Ising bond observable, not a covariance model.

For that patch in the original infinite-volume lattice at scale \(R=1/a\), the Wick part of its mixed response to any two fixed smooth magnetic probes is bounded by
\[
 C\,\frac{\chi_R}{R^2}.
\]
Indeed \(\left|\nabla_i^{\rm lat}\langle\sigma_xX_R(f)\rangle\right|\le C\chi_R/(R A_R)\) in a fixed physical window, where \(A_R^2=R^3\chi_R\). Move each lattice difference onto the smooth test using translation invariance, then use the original two-point row sum. The two cross-Wick contractions each have both differences, the internal pairing is removed by centering, and the patch has \(O(R^2)\) terms with coefficient \(O(R)\). This part of the estimate does not assume Gaussianity. On a branch with \(\chi_R/R^2\to0\), any nonzero normalized Ward signal for this patch direction at the geometric normalization must therefore come from its **connected** part. This does not itself separate the two local insertion points in the scaling limit.

## An obstruction visible with two fixed pairs

In a contact-free Gaussian Yukawa field with positive mass measure \(\eta\), the covariance in tangential Fourier variables at depth difference \(r>0\) is
\[
 A_0(r,p)=\int\frac{e^{-\omega r}}{2\omega}\eta(dm),
 \qquad \omega=\sqrt{|p|^2+m^2}.
\]
Let \(A_1=-\partial_r A_0\). For the formal plane-integrated Wick shear \(J=\int_{z=0}:\partial_3\Phi\,\partial_1\Phi:\), the two mixed contractions with a source at depth \(s\) below and depth \(t\) above have tangential multiplier, up to orientation,
\[
 ip_1[A_1(s,p)A_0(t,p)+A_0(s,p)A_1(t,p)].
\]
The normal derivative at the plane has opposite signs for the two sources, as does the tangential Fourier momentum in the second pairing, so the two terms **add**. The actual Ward target instead has multiplier \(ip_1A_0(s+t,p)\). All of these are pairings against buffered smooth sources; there is no assertion that the sharp integrated \(J\) exists in Euclidean \(L^2\).

Choose a nonzero real compact smooth tangential bump \(u\) and use \(u\) and \(\partial_1 u\) on the two sides. Choose the same nonnegative compact smooth even depth bump \(w\) around \(-L/2\) and \(+L/2\), and then translate *both* depth bumps up by a fixed \(0<\delta<L/2-\operatorname{rad}(\operatorname{supp}w)\). Define \(b(\omega)=\int w(z)e^{\omega z}dz>0\). The tangential factor after the two derivatives is \(p_1^2|\widehat u(p)|^2\), with a common sign chosen once. The Ward value \(W>0\) is exactly the same for the centered pair and shifted pair. This follows either by common translation or because the exponent for \(A_0\) contains only \(s+t\).

The corresponding Wick-shear values \(J_0,J_\delta\) are obtained by integrating the positive tangential factor against
\[
 \iint \frac{\omega+\nu}{4\omega\nu}\,
      b(\omega)b(\nu)e^{-(\omega+\nu)L/2}
      \cosh[\delta(\omega-\nu)]\,\eta(dm)\eta(dn),
 \qquad \nu=\sqrt{|p|^2+n^2}.
\]
In \(J_0\) set \(\delta=0\). Symmetrization of the identical depth profiles in the two mass variables gives the cosine hyperbolic; buffer and positive Laplace bounds justify the integrals. Any two disjoint positive mass windows give strictly positive mass to \(|\omega-\nu|>0\) on a bounded positive-measure tangential set with \(p_1\widehat u(p)\ne0\). Thus \(J_\delta>J_0>0\) if there is more than one mass. In particular any scalar normalization \(\lambda\), of either sign, obeys
\[
 \max(|\lambda J_0-W|,|\lambda J_\delta-W|)
 \ge W\,\frac{J_\delta-J_0}{J_\delta+J_0}>0 .
\]
This follows by taking the difference of the two errors after multiplying by \(J_\delta\) and \(J_0\), respectively. For a single mass of weight \(q>0\), the multiplier instead matches for all buffered pairs after multiplying by \(1/q\). The same two-pair test applies to the plane-integrated homogeneous magnetic quadratic sector with at most two derivatives and the normal/tangent shear symmetries: the only additional term \(:\Phi\,\partial_3\partial_1\Phi:\) is minus the displayed Wick shear after tangential integration by parts. Scalar improvements integrating to zero cannot fix the comparison.

## What this pays for the closed collar

Use equal-target translated pairs as a test of the sign and common normalization, not a scalar fit to one inside/outside pair. The flat Gaussian calculation proves that simply replacing the local even direction by a derivative of the total magnetic field and evaluating its Wick contractions cannot work on mixed masses. In particular a mass-resolved or genuinely additional even contribution would have to remove the mixed-mass terms, not just rescale them. The supported lattice patch estimate gives a native constraint on that replacement. Neither fact bounds the signed curvature of the genuine [closed-collar bond path](closed-collar-rewire-ward.md), proves a closed-surface Ising Ward limit, or excludes nonmagnetic local stresses.

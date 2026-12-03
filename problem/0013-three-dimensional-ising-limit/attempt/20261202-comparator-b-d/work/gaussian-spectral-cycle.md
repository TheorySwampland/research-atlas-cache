# A Gaussian spectral cycle with no scale-covariant tangent

A compact tangent set of Gaussian reflection-positive laws can return at every dyadic scale and still contain **no** continuously scale-covariant law. This persists when the Gaussian law is the actual lattice law, has a positive Yukawa representation and the infrared bound, and its susceptibility has a well-defined growth exponent. Thus a route that has already reduced D to the Gaussian branch still needs an Ising-specific estimate on its two-point function, not just exact Gaussianity plus positivity. This is a test model, not a counterexample for the Ising Hamiltonian.

## Lattice law and its full tangent set

Fix \(0<\alpha<1/2,\ 0<\varepsilon<1\), and \(\omega=2\pi/\log 2\). Let \(G_m\) denote the massive nearest-neighbor lattice Gaussian covariance with Fourier multiplier
\[
 (\lambda(p)+m^2)^{-1},\qquad \lambda(p)=4\sum_{j=1}^{3}\sin^2(p_j/2).
\]
Use the centered Gaussian law with covariance (not a mixture of Gaussian laws)
\[
 C(x)=\int_0^1 G_m(x)\, m^{\alpha-1}
                    [1+\varepsilon\cos(\omega\log m)]\,dm .
\]
All covariances exist, including at \(x=0\), since the massless lattice Green function is finite there. The mixture is positive, reflection positive and pointwise nonnegative. For example, after Fourier transform in the two directions parallel to the reflection plane, each \(G_m\) has a one-dimensional exponential kernel with positive amplitude, giving a positive rank-one reflected kernel at each spatial momentum. Both properties pass to a positive sum at the covariance level, and Gaussian Wick powers give reflection positivity of polynomials. The spectral multiplier is bounded above by \((1+\varepsilon)/(\alpha\lambda(p))\) for \(p\ne0\), and all connected moments of order greater than two vanish. The critical exponents in this example are not being fed in as information about Ising.

Let \(M_a(f)=a^3\sum_x \sigma_x f(ax)\) here denote smearing the Gaussian lattice field, and put \(X_a=a^{-(1+\alpha)/2} M_a\). If \(a_j\downarrow0\) and \(\omega\log a_j\to\theta\) modulo \(2\pi\), the continuum Fourier covariance multiplier is
\[
 H_\theta(k)=\int_0^\infty
       \frac{s^{\alpha-1}[1+\varepsilon\cos(\theta+\omega\log s)]}{|k|^2+s^2}\,ds .
\]
For details, on the rescaled Brillouin zone the multiplier is
\[
 a^{2-\alpha}\widehat C(ak)=\int_0^{1/a}
 \frac{s^{\alpha-1}[1+\varepsilon\cos(\omega\log a+\omega\log s)]}
      {a^{-2}\lambda(ak)+s^2}\,ds .
\]
Here \(a^{-2}\lambda(ak)\asymp |k|^2\) throughout \([-\pi/a,\pi/a]^3\), with absolute constants, and tends to \(|k|^2\) at fixed \(k\). Uniform domination by a multiple of \(|k|^{\alpha-2}\) follows by extending the positive comparison integral to \(s=\infty\). The Fourier transform of the sampled test, periodized on this zone, tends pointwise to the Euclidean transform and is bounded by \(C_{f,N}(1+|k|)^{-N}\) there for every \(N\), by Poisson summation. This proves covariance convergence for every pair of Schwartz probes. The bound by Schwartz seminorms gives equicontinuous Gaussian characteristic functionals at zero; the nuclear-space continuity theorem gives weak convergence on the strong Schwartz dual. Wick's identity gives all mixed moments. This handles arbitrary real meshes, not only integer scales.

Comparison to the same integral with \(\varepsilon=0\) shows all phase variances for any fixed nonzero test lie in one compact interval of positive numbers. Hence the same argument with unit-variance normalization at a nonnegative Schwartz test \(p\) gives exactly the circle of normalized real-mesh tangents, indexed by \(\theta\). Allowing arbitrary scalar normalizations yields no further nonzero tangent shapes: on any phase-convergent subsequence, convergence at \(p\) forces the relative Gaussian scalar factor to have a finite limit. A zero relative factor makes every test zero, and an unbounded subsequence breaks tightness already at \(p\).

For positive comparison probes, \(a^{-(1+\alpha)}\operatorname{Var} M_a(p)\) is bounded above and below uniformly for small \(a\). The cube variance admits the same bounds by positivity, using one smooth bump below and one above its indicator. For a lattice cube of side comparable to \(R\), division by its volume makes its unnormalized magnetization variance comparable to the box susceptibility, since the overlap counts are at most the cube volume and at least a fixed fraction on the cube of half the radius. Using two comparable cube radii gives \(\chi_R\asymp R^{2-\alpha}\), so its growth exponent exists strictly between \(3/2\) and \(2\).

## Exact lack of a fixed point

For \(r=|x|>0\), the limit kernel is
\[
 K_\theta(r)=\frac{\Gamma(\alpha)+
   \varepsilon\operatorname{Re}\!\left[
       e^{i\theta}\Gamma(\alpha+i\omega)e^{-i\omega\log r}\right]}
       {4\pi\,r^{1+\alpha}} .
\]
This follows by integrating the massive three-dimensional Yukawa kernel \(e^{-sr}/(4\pi r)\); the integral converges at both ends. The oscillation has strictly positive amplitude because the gamma function has no zeros. The kernel is smooth off coincidence, has no contact term (\(1+\alpha<3\)), decays at infinity, and is the covariance of a Euclidean-invariant generalized free field. Reflection positivity and a strictly positive reflected one-field norm for positive half-space probes follow from the positive spectral representation. In particular there is no loss of norm by turning all the fluctuation into a contact term.

Every tangent rescales at \(r=2\) with dimension \(\Delta=(1+\alpha)/2\). More generally applying any dilation moves the phase by a rotation of the circle, with a scalar factor removed by the reference-probe variance. The only possible power dimension for continuous covariance is the one forced by the exact dyadic identity. It would require \(r^{1+\alpha} K_\theta(r)\) constant in \(r\), which is false for every phase. A positive scalar multiplier cannot change that conclusion. In contrast, averaging the covariances uniformly in phase gives an exactly homogeneous Gaussian generalized free field; that covariance is absent from this tangent set.

This supplements the non-Gaussian example in [two-dilation-return.md](two-dilation-return.md). That example has exactly homogeneous covariance but an oscillating fourth cumulant; this one stays in the Gaussian branch and isolates the missing **covariance** rigidity. Constant-order comparability to a fixed power, positivity, all-order moment convergence, and one dyadic return give no fixed point. An actual matched second, incommensurable dilation return on the same subsequence would rule out this cycle. The existing Coulomb endpoint criterion does not apply here because \(2-\alpha<2\).

# Buffered translation Ward response from the magnetic field with finitely many masses

This is an exact Gaussian calibration for the closed-surface mixed Ward test. It uses only the magnetic field in two disjoint smooth bands in a fixed collar, not access to mass-resolved fields or to infinitely sharp surface derivatives. It works with any finite number of distinct Yukawa masses, including zero. It does not construct a local stress tensor for the original 3D Ising measure; it identifies which part of the collar test is already possible in this Gaussian branch. The [local magnetic-kernel obstruction](magnetic-locality-stress-obstruction.md) is unaffected: the kernel below is bilocal, and its two arguments are in disjoint bands.

## Mass selection without observing hidden fields

Let \(\Phi\) be a centered Gaussian distribution on \mathbb R^3 with covariance
\[
 C=\sum_{j=1}^N w_j G_j,\qquad
 G_j(x)=\frac{e^{-m_j|x|}}{4\pi |x|},\quad
 P_j=-\Delta+m_j^2,\quad w_j>0 .
\]
Write \(G_j\) for convolution as well as its kernel, so \(P_jG_j=\mathrm{Id}\). For each \(j\) set
\[
 Q_j=\prod_{k\ne j}\frac{P_k}{m_k^2-m_j^2}.
\]
The covariance multiplier has the exact polynomial division
\[
 C Q_j = w_j G_j + L_j(-\Delta),
\]
where \(L_j\) is a polynomial. Indeed, as a polynomial in \(z=-\Delta\), \(Q_j(-m_k^2)=\delta_{jk}\). Thus on disjoint supports the filtered **magnetic** field \(\Phi(Q_j f)\) has the desired single-mass covariance with the unfiltered magnetic field. The polynomial remainder is supported on the diagonal. The filter applies only to smooth tests and does not require a sharp normal derivative or an independent random degree of freedom.

## Two-band construction

Choose radii \(0<a_0<a_1<b_0<b_1\). Take a smooth radial \(u\) equal to one at radii at most \(a_0\) and zero at radii at least \(a_1\). Take \(v\) zero at radii at most \(b_0\) and one at radii at least \(b_1\). For the translation in direction \(e\) define
\[
 H_j(x,y)=u(x)v(y)\,\partial_{x,e}G_j(x-y),
 \qquad h_j(x,y)=P_j^x P_j^y H_j(x,y).
\]
The product defining \(H_j\) vanishes near the diagonal. Where the cutoffs are constant the derivative of the Green kernel solves the homogeneous elliptic equation in each coordinate, so \(h_j\) is smooth and supported in the product of the two disjoint transition bands. Also
\[
 G_j^x G_j^y h_j=H_j.
\]
For \(m_j>0\) this is the decaying Green inverse. For \(m_j=0\), inverting in the first variable uses compact support; inverting in the second uses \(H_j=O(|y|^{-2})\), with its gradient decaying one power faster. The boundary terms at infinity vanish in Green's formula. Equivalently, the difference is an entire harmonic function which tends to zero.

Set
\[
 J_e=\sum_{j=1}^N w_j^{-1}
   \iint (Q_j^x Q_j^y h_j)(x,y)\,:\!\Phi(x)\Phi(y)\!:\,dx\,dy.
\]
This is a well-defined real centered \(L^2\) observable of the magnetic distribution restricted to the two bands. Each kernel is smooth and compactly supported; its second-chaos variance is bounded by the Fourier integral of its squared Fourier transform against at most a constant times \(|p|^{-2}|q|^{-2}\,dp\,dq\), which is locally integrable in dimension three and finite by rapid decay. One can also obtain the observable by approximating the kernels, in the smooth topology of a slightly enlarged pair of bands, by finite sums of separated smooth products.

Test with any two magnetic insertions supported either at radii below \(a_0\) or above \(b_1\). In Wick's two pairings every use of \(L_j\) gives zero, since the insertions miss both bands. The two resulting kernels are therefore
\[
 \mathbb E[J_e\Phi(x)\Phi(y)]
   =\sum_j w_j \big[H_j(x,y)+H_j(y,x)\big]
\]
as distributions on those open source regions. The two same-side blocks vanish. For \(x\) inside and \(y\) outside, the result is exactly \(\partial_{x,e}C(x-y)\), up to the overall sign convention for the translation charge. For any polynomial in finitely many smoothed magnetic probes in those regions, Wick then gives the corresponding sum over two probe legs. This is the translation Ward variation when the inside probes translate together and the outside probes are fixed.

## What this permits on an actual lattice subsequence

If an actual contact-free Gaussian Ising tangent has this finite mass spectrum, then for any prescribed finite set of buffered source responses the observable has a lattice magnetic approximation using **only fixed smooth band smears**. First approximate its kernel by a finite sum of smooth products. Sample those fixed smears on the original lattice and subtract the exact zero-field lattice means of their products. Mixed-moment convergence gives the limit variance and response for that finite sum. For a fixed tangent and a countable list of tests, a slow diagonal gives approximants along its original sequence, with the same buffered mixed limits. The construction is not a uniform bound as the bands approach each other, is not a local density, and gives no Ward response for sources in the bands. Nor can one drop the Gaussian assumption: mixed fourth moments then have a connected term not paid by the two Wick pairings.

Finite support is used in the polynomial separation and there is no bound uniform in the number or proximity of masses. In the Ising spectral branch with a genuine finite mass tangent, further ultraviolet dilation gives the Coulomb alternative already recorded in the spectral route. The open non-Coulomb regime still needs a native local even observable and its correct normalized mixed response. In particular, success on this buffered test alone cannot be used to infer B or a local Ising stress tensor.

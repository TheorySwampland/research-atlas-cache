# The native signed cross-wall precision has unbounded depth rank

On the no-Coulomb SQ list, for each fixed \(m\) the full-strength flat wall has \(m\) independent buffered depth tests in its **signed inverse covariance**, with a common positive error floor on all sufficiently late radii. The same fixed probes work on all extracted SQ covariances. This is a test of the amputated transport used by the seam program, not the earlier [prediction rank](nonlinear-plane-rank.md) of the unamputated magnetic observable.

## Uniform mass bands for the reciprocal, not just the covariance

Use the [SQ mass bounds](nonlinear-plane-rank.md#inputs-and-uniform-spectral-windows)
\(c M^\delta\le\eta([0,M])\le C M^{1/2}\) at large \(M\), with some common \(0<\delta<1/2\). In the conventions of [the inverse tail](ward-precision-tail.md), \(F(w)=\int(w+m^2)^{-1}\eta(dm)\). At large \(w\), the mass below \(\sqrt w\) gives \(F(w)\ge c w^{-1+\delta/2}\); that mass and dyadic intervals above \(\sqrt w\) give \(F(w)\le Cw^{-3/4}\). Therefore
\[
 c w^{3/4}\le L(w)=F(w)^{-1}\le Cw^\tau,\qquad \tau=1-\delta/2<1 .
\]
In \(L(w)=a+bw+\int w/(w+s)\,\rho(ds)\) this forces \(b=0\), with \(a\le L(1)\le C\). Also \(\rho((0,M])\le2L(M)\le C M^\tau\). For \(M\ge w\) the contribution of \(s>M\) to \(L(w)\) is at most \(2(w/M)L(M)\): on that range \(w/(w+s)\le 2(w/M) M/(M+s)\). Taking \(M=w^K\), with \(K(1-\tau)>1/4\), makes this \(o(w^{3/4})\). Subtract the constant term and use \(w/(w+s)\le1\) on the remaining integral to obtain
\[
             c M^{3/(4K)}\le\rho((0,M])\le C M^\tau .
\]
Thus for each fixed \(m\) we can recursively prescribe \(m\) disjoint compact positive mass intervals with unit mass and positive mutual gaps, common to all actual SQ covariances. Choose each upper endpoint so the lower count exceeds the upper count at its lower endpoint by one. These are bands of the precision's own Bernstein measure, not the Yukawa measure of the spins.

## Fixed buffered rank tests at the original lattice scales

Reflect the lower half across \(x_3=0\). On depths \(u,v>0\) the partial tangential Fourier transform of the reflected **negative** inverse kernel is
\[
 H_k(u,v)=\int \frac{s\,e^{-(u+v)\sqrt{|k|^2+s}}}{2\sqrt{|k|^2+s}}\,\rho(ds).
\]
Contact distributions do not meet these probes. Fix a nonzero smooth nonnegative depth bump \(b_0\) compactly supported at positive depth and take the \(m\) translates \(b_j(u)=b_0(u-jh)\), \(0\le j<m\), with disjoint supports. Put \(z=e^{-h\sqrt{|k|^2+s}}\). Their depth matrix has integrand equal to a strictly positive common factor times the Gram matrix of \(1,z,\ldots,z^{m-1}\). On any fixed compact tangential annulus, that factor has a common positive lower bound on the selected bands. One point from each band produces a uniformly invertible Vandermonde, since all the bands are bounded and separated. Integrate the squared polynomial inequality against the probability-normalized restriction to each band, then use the mass lower bounds. The reflected matrix is therefore bounded below by \(c_m I\) uniformly on the annulus, in the same units across all depths.

To test the *signed* shear with real compact probes, fix a real \(\psi\in C_c^\infty(\mathbb R^2)\) with nonzero integral. Use \(\psi b_i\) on the upper half, and \(-\partial_1\psi\) times the reflection of \(b_j\) on the lower half. With \(Uu(x)=u(x+e_1)\), test \(A_R R(U-U^{-1})(-G^{-1})\) on the corresponding sampled profiles as normalized in [the native tail](closed-collar-native-precision-tail.md). In the limit the tangential weight is \(2k_1^2|\widehat\psi(k)|^2\): the sign chosen on the second profile makes the product of Fourier derivatives positive. The weight has positive integral on a small compact annular sector away from \(k_1=0\) and is nonnegative elsewhere. The resulting real matrix is bounded below by \(c'_m I\). The native polynomial bound and the one-difference dominated-convergence argument apply entrywise along any extracted SQ sequence. Since every subsequence has a further SQ covariance limit with the same lower bound, the smallest singular value of the original matrix is at least \(c'_m/2\) on all sufficiently late SQ radii.

In particular, a closure of this reflected **amputated** cross response through fewer than \(m\) common scalar channels on the displayed tests has operator-norm error at least \(c'_m/2\), even if the channels vary with \(R\). Equivalently the continuum depth fiber has arbitrarily large rank already at fixed nonzero \(k_1\); the real lattice packet above avoids assuming convergence of a finite periodic torus at fixed aspect ratio. This rules out fitting the entire deep tail by a fixed finite list of separable depth kernels. A local stress can still have infinitely many intermediate modes, so the remaining construction must reproduce this deep response, not merely optimize a low-rank fit to it.

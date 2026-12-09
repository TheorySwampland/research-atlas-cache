# The original inverse covariance retains a fixed cross-wall tail

On an actual no-Coulomb SQ subsequence, deleting the cross-wall inverse-covariance block outside any strip of width \(o(R)\) loses a nonzero shear response on two fixed smooth buffered tests. This is an original-lattice obstruction to truncating the precision kernel itself. The needed new step is passage from bounded-frequency inverse symbols to fixed spatial probes; the uniform bound below uses the original positive transfer, not a guessed rate of SQ convergence.

## Control the inverse at every lattice frequency

Let \(A_R\) be the susceptibility unit used for the SQ Fourier limit, so \(A_R\asymp\chi_R\) and \(A_R/R\to\infty\). Write
\[
 L_R(p)=A_R/\widehat G(p/R),\qquad p\in[-\pi R,\pi R]^3 .
\]
The original all-angle comparison and the positive mass windows in [the precision-tail proof](ward-precision-tail.md) give convergence \(L_R(p)\to L(|p|^2)\) for fixed \(p\ne0\) and \(\widehat G(p/R)\ge c A_R\) uniformly on \(p\in[1,2]^3\), along the extracted subsequence. Uniformity on this cube only uses one fixed mass window: its contribution to the normalized reference multiplier is bounded below there; the comparison error is \(O(R/A_R)\).

In coordinate direction \(j\), take the positive axial transfer representation, now resolved at transverse momenta. For clarity, one can obtain the resolution without assuming a transverse plane sum exists: the positive transfer and the two commuting transverse translations in the reflection-positive Hilbert space have a joint spectral measure at the one-spin state. The transfer spectrum lies in \([0,1]\) (bond reflection positivity); a displacement of \(n\) axial steps multiplies by \(\lambda^{|n|}\). Fourier transformation in the axial coordinate then gives, for \(\lambda<1\), the Poisson kernel
\[
 P_\lambda(q)=\frac{1-\lambda^2}{(1-\lambda)^2+4\lambda\sin^2(q/2)}.
\]
A component at \(\lambda=1\) has axial spectral support at \(q=0\); it does not enter comparisons at almost every \(q\). The joint spectral measure construction can also be read directly from the transfer identity tested with transverse trigonometric polynomials. When taking densities, disintegrate relative to the transverse spectral marginal; any singular transverse part stays singular and cannot enter the absolutely continuous density. This yields, at almost every transverse momentum,
\[
 \widehat G(k_\perp,q)\ge
 \min\left(1,\frac{\sin^2(q_0/2)}{\sin^2(q/2)}\right)
 \widehat G(k_\perp,q_0)
\]
for almost every \(q,q_0\); use the ratio of the two positive denominators inside the same spectral integral. Apply this successively in each coordinate, averaging the anchor \(Rq_0\) over \([1,2]\) each time to avoid exceptional slices. Since \(\sin(q_0/2)\ge c/R\) and \(\sin^2(q/2)\le(q/2)^2\), we obtain
\[
                  L_R(p)\le C\prod_{j=1}^3(1+p_j^2).             \tag{1}
\]
This also controls momentum much larger than any fixed cutoff; no rate of divergence of \\(A_R/R\) is required.

## Two compact spatial probes on opposite sides

Use the lattice \(\ell^2\) normalization \(f_R(x)=R^{-3/2}f(x/R)\), and likewise for \(g_R\). For \(f,g\in C_c^\infty(\mathbb R^3)\) the rescaled lattice transforms are periodizations of their Schwartz transforms, with period \(2\pi R\). On the Brillouin cube these periodizations obey a uniform \(C_N(1+|p|)^{-N}\) bound for each fixed \(N\). The inverse covariance \(K=G^{-1}\) here is the bounded multiplier \(1/\widehat G\) on the infinite lattice (condition on either checkerboard class and use the independent spins of uniformly positive conditional variance in the other class; then take the larger of the two bounds to get \(G\succeq cI\)). Equation (1), Fourier isometry and dominated convergence give
\[
 A_R\langle f_R,K g_R\rangle\to
       \langle f,L(-\Delta)g\rangle .                            \tag{2}
\]
The same argument includes one tangential difference multiplied by \(R\): its Fourier factor has modulus at most \(2|p_1|\). This is an original bulk computation. Equivalently, at each fixed \(R\) its matrix element is the limit of the inverses of bulk *marginal* covariance matrices on growing boxes: for a finitely supported \(u\), the inverse quadratic form is the supremum of \(2\langle u,v\rangle-\langle v,Gv\rangle\) over finite-support \(v\). These \(v\) are dense in the covariance form norm by density of trigonometric polynomials in the finite spectral measure of \(G\) (and \(G\succeq cI\)); polarization gives the mixed claim. This statement does not interchange the SQ limit with any prescribed torus-size limit.

Choose nonnegative smooth bumps \(f,g\) in small fixed balls on opposite sides of \(x_3=0\) with \(x_1-y_1\ge d>0\) throughout their supports. With \(Uu(x)=u(x+e_1)\), (2) with the tangential difference \(R(U-U^{-1})\) has limiting kernel \(2\partial_1 \ell^\vee(x-y)\). By the compact Bernstein mass band in the earlier tail proof,
\[
 \partial_1\ell^\vee(z)=
 \frac{z_1}{4\pi |z|^3}\int s(1+\sqrt s|z|)e^{-\sqrt s|z|}\,\rho(ds)
 \ge c>0
\]
on the indicated compact set of differences. Thus the signed original response is bounded away from zero in these units, uniformly over the actual no-Coulomb SQ tangents. Every cross-wall replacement supported with at least one coordinate in a strip of width \(o(R)\) gives exactly zero on this test, even after the two tangential shifts, since both normal depths exceed a fixed multiple of \(R\).

This identifies a definite failure of thin-strip truncation on the full-strength infinite flat wall: reflection identifies its deep cross-precision block with the block just tested, and the bare seam is supported at the wall. It neither transfers the finite periodic two-cap experiment at a fixed aspect ratio nor excludes a strip observable whose *amputated response* develops a deep tail. The latter, not truncation of the response itself, is what a local stress construction would require.

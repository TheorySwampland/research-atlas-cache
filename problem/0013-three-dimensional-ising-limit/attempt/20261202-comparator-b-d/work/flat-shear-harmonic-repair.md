# Local perturbative repair of the four-site shear

In the four-site longitudinal row, a shear score of bounded lattice range can remove the entire transverse wavelength dependence of the isolated magnetic band through any prescribed order in the transverse coupling \(g\). The first repair, at order \(g^2\), is a two-slice bilinear with displacement \(e_1\pm2e_2\). This repairs a **band response**, not the full planar or closed-surface Ward identity. The range grows with the chosen order; there is no convergence assertion at the isotropic critical coupling.

## Local scores that read independent harmonics

Use the transfer representation \(H(g)=K^{1/2}D(g)^2K^{1/2}\) of the [row expansion](flat-shear-row-perturbation.md), with four sites in \(x\), transverse period \(N_y\), and \(k_x=\pi/2\). In the original two-slice Gibbs weight, the signed bond
\[
 \frac{\beta_z}{2}\sum_x\big(\sigma_x\tau_{x+d}-\sigma_{x+d}\tau_x\big)
\]
is an insertion with displacement \(d\) along the slices. Here \(x\) runs over the entire slice, and \(\sigma,\tau\) are its successive spin configurations. Conjugating the insertion as in the [native shear calculation](flat-shear-transfer-current.md) gives the fixed hopping current \(J_d=\gamma\sum_x i(Y_x Z_{x+d}-Z_xY_{x+d})\), with \(\gamma=\beta_z\cosh h_z\sinh h_z\), \(\tanh h_z=e^{-2\beta_z}\). This calculation uses only the onsite product structure of \(K\) and is independent of \(d\) and \(g\). Set \(C_0=J_{e_1}/i\) and
\[
 C_s=\frac{J_{e_1+s e_2}+J_{e_1-s e_2}}{2i},\qquad s\ge1.
\]
Each \(C_s\) is Hermitian and even under transverse reflection.

At \(g=0\), the four-site row vector used for the isolated band is exactly a single reversed \(X\)-spin Fourier wave. The full transverse Bloch state \(u_k\) is therefore a one-reversal wave with momentum \((k_x,k)\). The hopping eigenvalue of \(J_d/i\) on this wave is \(4\gamma\sin(k_x d_x+k d_y)\), in the same orientation as the native current. Hence
\[
 C_s u_k=j_*\cos(sk)u_k,\qquad j_*=4\gamma\sin k_x\ne 0.
\]
In particular the fixed-coupling correction suggested by the [strict sign calculation](flat-shear-four-site-harmonic.md) is
\[
 C_0-\frac{2B}{j_*}g^2 C_2 .
\]
It removes the entire quadratic transverse dispersion, leaving the scalar quadratic term unchanged. It is a local score with one extra displacement, whose coefficient comes from the original one-row spectral sum, not a fit to two coupled-cylinder measurements.

## The harmonic degree cannot grow faster than the order

Fix an order \(m\) and take even \(N_y>2m+2\). Let \(F_s(g,k)\) be the normalized expectation of \(C_s\) on the continued Bloch band. The coefficient of \(g^n\) in \(F_s\), for \(n+s\le m\), is a real even trigonometric polynomial of degree at most \(n+s\); its harmonics have parity \(n+s\bmod 2\).

To verify the bound, use intermediate normalization for the perturbed eigenvector: write \(u(g)=u_k+\sum_{n\ge1}g^n v_n\), with \(v_n\) orthogonal to the whole unperturbed band at fixed longitudinal momentum. Translation in \(y\) ensures that, within the \(k\) sector, orthogonality to \(u_k\) is exactly this condition. The reduced inverse of \(\mu-H(0)\) commutes with the individual row spin flips. The coefficient \(H_\ell\) of \(g^\ell\) is a sum of operators whose parity changes are the incidence boundaries of \(\ell\) adjacent row edges, allowing repetitions: expand \(e^{gW}\) and use the fact that \(K^{1/2},D(0)^2\) preserve row parities. The reduced inverse, the band projection, and \(H(0)\) use no edges. For \(C_s\), each term contributes a single length-\(s\) parity edge, or none when \(s=0\); expand it into \(s\) consecutive edges for counting. In a matrix element between singleton input rows \(r,r'\), the total parity change is \(\{r\}\triangle\{r'\}\). Thus the multiset of parity edges must include an odd-degree path from \(r\) to \(r'\) if they differ; its length is at most the edge budget, and the difference of the row labels has the parity of that budget because the transverse cycle is bipartite. After summing the two Bloch input rows, this bounds the degree and parity of the Fourier polynomial.

The usual eigenvector recurrence follows from the eigenvalue equation: the coefficient of order \(n\) is the reduced inverse applied to \(\sum_{\ell=1}^n H_\ell v_{n-\ell}-\sum_{\ell=1}^{n-1}\lambda_\ell v_{n-\ell}\), with \(v_0=u_k\). The scalar \(\lambda_\ell\) is obtained by testing the coefficient equation against \(u_k\). By induction, scalar factors of order \(\ell\) have degree at most \(\ell\) and parity \(\ell\). They multiply the other Fourier factors, so they do not exceed the same total budget. The denominator for the normalized expectation, \(\|u(g)\|^2\), has constant term one and degree/parity bound at each order from the same argument with the identity insertion. Its formal reciprocal preserves the bound. Transverse reflection and Hermiticity finish the cosine claim. The hypothesis \(N_y>2m+2\) avoids aliasing of these harmonics.

## Cancel the dispersion recursively

Suppose the dispersion through order \(n-1\) has been removed using corrections \(g^r C_s\) with \(1\le s\le r\), \(s\equiv r\bmod 2\). At order \(n\), the remaining nonconstant part is \(\sum_{s>0} b_{n,s}\cos(sk)\), with \(s\le n\) and \(s\equiv n\bmod 2\) by the degree rule. Subtract \(\sum_{s>0}(b_{n,s}/j_*) g^n C_s\). This pays the nonconstant part without changing earlier orders. Induction gives a finite linear combination of original two-slice bond scores, of longitudinal displacement one and transverse displacement at most \(m\).

For this calculation the isolation at \(g=0\) holds for all positive \(\beta_x,\beta_z\), strengthening the small-\(\beta_x\) condition in the four-site sign note. At \(k_x=\pm\pi/2\) the only even row wave is the adjacent-pair wave, whose raw transfer circulant row is \((E,C,C,C)\), so its normalized eigenvalue is \(\mu/q^2\). The odd hole has eigenvalue \(\mu/q^4\). A row tensor product of total momentum \(+\pi/2\) necessarily contains some row at \(\pm\pi/2\). With any second excited row its eigenvalue is at most \(\mu\rho\), where \(\rho<1\) is the largest non-Perron row eigenvalue. With only one excited row it must be at \(+\pi/2\), where only the singleton has eigenvalue \(\mu\). The complementary gap is at least \(\mu\min(1-\rho,1-q^{-2})\).

The construction does not correct the scalar normalization across different longitudinal bands, and does not compare off-diagonal matrix elements of actual buffered sources. Those are separate conditions for the original-model Ward limit. In particular, the finite-order repair does not justify increasing the stencil range with the inverse lattice spacing without new bounds on the coefficients and on the signed critical response.

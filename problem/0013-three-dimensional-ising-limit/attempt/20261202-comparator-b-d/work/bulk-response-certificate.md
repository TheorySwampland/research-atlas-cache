# A single scaled bulk field tests Gaussianity on a nonsummable tangent

**Status:** Conditional certificate using the exact critical free law. Unlike the wired-cutoff certificate, this test needs only a bound at one homogeneous field value per scale, but it needs a nonsummable covariance on the same selected OS tangent. The [scale drift selection](nonsummable-tangent.md) supplies a nonsummable actual OS tangent; the matching scaled bulk upper bound is still open.

Work with integer \(R\) and \(A_R=\sqrt{R^3\chi_R}\). Suppose \(X_R(f)=A_R^{-1}\sum_x f(x/R)\sigma_x\) converges, with mixed moments, to a scalar OS tangent along \(R_j\), and that its covariance is a nonnegative locally finite displacement measure \(C\) with \(C(\mathbb R^3)=\infty\). For one fixed \(\lambda>0\), set \(h_R=\lambda/A_R\). If along any infinite subsequence of these same scales
\[
 \frac{R^3}{A_R}m_c(h_R)\le M<\infty,
\]
then the tangent is non-Gaussian. Here \(m_c\) is the actual homogeneous-field magnetization of the lattice at \(\beta_c\); no pure-power relation between \(h_R\) and \(R\) is needed.

## Finite-scale response inequality

Choose a fixed smooth \(0\le f_L\le1\), one on a cube of radius \(L\) and supported on the cube of radius \(2L\). Set \(W_R=\sum_x f_L(x/R)\), \(v_R=\operatorname{Var}X_R(f_L)>0\), \(\widehat X_R=X_R(f_L)/\sqrt{v_R}\), and \(K_R=3-\mathbb E\widehat X_R^4\). The tilt \(e^{\lambda X_R(f_L)}\) has local fields bounded above by \(h_R\); field monotonicity, followed by the exact variance-normalized Lee–Yang Jensen lower bound from the [wired-cutoff certificate](wired-cutoff-certificate.md), yields
\[
 \frac{W_R}{A_R}m_c(h_R)
 \;\ge\;\frac{d}{d\lambda}\log\mathbb E e^{\lambda X_R(f_L)}
 \;\ge\;\frac{\lambda v_R}{1+K_R\lambda^2v_R/6}.
\]
Thus if \(R^3m_c(h_R)/A_R\le M\) and \(M>0\),
\[
 K_R\;\ge\; \frac{6}{\lambda^2v_R}
     \left[\frac{\lambda v_R}{M(W_R/R^3)}-1\right]_+.
\]
All comparisons involve the actual original positive local source, not an imposed finite-box boundary. No uniformity in large \(L\) or in a complex tilt is invoked.

## Taking the limits in the required order

For fixed \(L\), \(W_R/R^3\to w_L=\int f_L\) and \(v_R\to v_L=\int C(dz)\int f_L(u)f_L(u+z)\,du\). Restrict \(z\) to the cube of radius \(L/2\) and \(u\) to the cube of radius \(L/2\). Then \(v_L/w_L\ge c\,C([-L/2,L/2]^3)\), which diverges as \(L\to\infty\). Choose one finite \(L\) with \(\lambda v_L>2Mw_L\); only then send \(R_j\to\infty\). The finite-scale bound gives a strictly positive limit on this fixed variance-normalized fourth deficit. The [finite separated-probe certificate](finite-probe-certificate.md) transfers it to B if the selected limit has the OS properties on the same subsequence.

Equivalently, along a Gaussian tangent with nonsummable covariance, \(R^3m_c(\lambda/A_R)/A_R\to\infty\) for every fixed positive \(\lambda\). This divergence need not hold in the fixed subcritical CLT, whose continuum covariance is a finite displacement measure concentrated at zero. It is also not inferred from contact-freeness alone: a massive positive Yukawa covariance is contact-free and summable. In the Coulomb branch, nonsummability holds but the manuscript already identifies the limit as Gaussian; the conclusion there is the divergence test on the matching bulk field, not a second route to B.

The concrete target is therefore a single thermodynamic upper comparison \(m_c(\lambda/\sqrt{R^3\chi_R})\lesssim\sqrt{\chi_R/R^3}\) along an actual OS tangent sequence with unbounded cumulative covariance mass. No global \(h\to0\) asymptotic or pointwise lattice exponent is used.

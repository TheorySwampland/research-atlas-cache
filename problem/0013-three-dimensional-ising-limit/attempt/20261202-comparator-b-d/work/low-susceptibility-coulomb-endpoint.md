# Coulomb endpoint of the low-susceptibility branch

The [separate gap audit](../../20261207-gap-audit/work/bubble-scale.md) produces a non-Gaussian inner subsequence and an outer Gaussian subsequence with a contact atom, conditional on \(P_R\le K\) on unbounded radii. In the same branch one can also select an **actual contact-free Coulomb Gaussian tangent**. This gives D and E in that branch, not just failure of uniqueness. The input \(P_R\le K\) remains open.

## The same inner moment controls every fixed outer dilation

Use the audit's notation, with \(H_R=\chi_R/R^{3/2}\), \(P_R=H_R B_R^{1/4}\), and \(J_R=\sum_{j\le R}(1+j)q(j)\). Its moment bounds give
\[
 c\le \frac{\chi_R J_R}{R^2}\le C P_R^{4/3}.
\]
The upper bound is \(J_R^3\le C\chi_R B_R\). For \(b>0\) fixed and \(r=\lfloor bR\rfloor\), axial monotonicity and the MMS lower comparison integrated over \(Q_{\lfloor \min(b,1) R/10\rfloor}\) give \(q(j)\le C_b\chi_R/R^3\) between \(r\) and \(R\). Therefore
\[
 |J_r-J_R|\le C_b\chi_R/R,\qquad
 |J_r/J_R-1|\le C_b H_R^2\longrightarrow0 .
\]
Here \(B_R\to\infty\) and \(H_R\le K B_R^{-1/4}\). Applying the audit's axial inequality \(q(r)rJ_r\ge c\) now at \(r\) yields
\[
 \liminf_{R\to\infty}\frac{R^3 q(\lfloor bR\rfloor)}{\chi_R}
 \ge \frac{c}{K^{4/3}b}.
\]
The constant is independent of \(b\); the required late scale need not be. The shell estimate is uniform for \(b\) in each fixed compact subinterval of \((0,\infty)\), so the same bound and MMS pass to any outer covariance tangent \(\mu\) of \(\chi_R^{-1}\sum_x G(x)\delta_{x/R}\) on compact annuli. Exhausting the punctured space yields \(\mu\ge c_K |x|^{-1}dx\) there. No regularity across the original contact atom is needed.

## The envelope forces an atom at zero *spectral mass*

Use the [positive radial mass representation and dilation convention](spectral-tail-dichotomy.md) for actual covariance tangents:
\[
 \mu(dx)=a\delta_0(dx)+\frac{F(|x|)}{4\pi |x|}\,dx,\qquad
 F(s)=\int_{[0,\infty)}e^{-sm}\,\eta(dm).
\]
The lower envelope gives \(F(s)\ge c'_K\) for every \(s>0\). The Laplace integral is finite for every \(s>0\), so dominated convergence using \(e^{-m}\) for \(s\ge1\) gives
\(\lim_{s\to\infty}F(s)=\eta(\{0\})=:A\ge c'_K\).
This massless component is distinct from the spatial contact \(a\).

For \(b\to\infty\), let \(\nu_b=b^{-2}(x\mapsto x/b)_*\mu\). Its spatial contact is \(a/b^2\) and its density is \(F(b|x|)/(4\pi|x|)\). Fix a small original-coordinate ball of radius 1. Its whole mass after dilation and division is \(O(b^{-2})\). Outside that ball's image \(|x|\le 1/b\), the density is bounded above by \(F(1)/(4\pi|x|)\). Dominated convergence then gives \(\nu_b\to A\,dx/(4\pi|x|)\) against compact smooth or Schwartz tests. Renormalizing by one fixed nonzero magnetic probe's variance just rescales the limit by a finite positive constant. This also identifies the small-contact end of the Gaussian dilation family; mere vanishing of the original atom's fraction would not rule out new concentration from the density.

## Keep the scale sequence in the original model

First fix \(b\) and take the original outer sequence to its tangent, with the exact dilation of the same magnetic test and its own variance normalization. This produces a Gaussian at each fixed \(b\), since the outer tangent is Gaussian. Now take \(b_i\to\infty\). Diagonalize by taking an original outer radius \(R_i\) late enough for scale \(\lfloor b_i R_i\rfloor\) to approximate the first \(i\) mixed moment tests of the fixed-\(b_i\) Gaussian and for \(b_i R_i\ge i\). Tightness and the common Ising moment bounds allow extraction with all Schwartz mixed moments. The limit is Gaussian with the entire contact-free Coulomb covariance. Equivalently the Coulomb rigidity argument in [the spectral criterion](spectral-tail-dichotomy.md) supplies Gaussianity from the same covariance alone. Its reflected one-field norm is positive, and the exact Coulomb Wick pairings give D and E. The distinct inner non-Gaussian witness in the audit is compatible with this endpoint.

Thus the closed conditional branch has both an interacting subsequence at the audit's inner scales and a free conformal one at suitably chosen outer dilations. Neither result shows the actual lattice trajectory enters the bounded-\(P_R\) branch.

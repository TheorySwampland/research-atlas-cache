# Four buffered probes reduce the plaquette test to a pinned covariance

With two antisymmetrized magnetic probes, both conditional magnetic means cancel exactly. After pinning one more spin, the two remaining signed terms in the [reflected-plaquette test](reflected-plaquette-variance-ceiling.md) combine into **one covariance of the original plaquette shear with a remote pinned susceptibility**. The correction costs \(O(\chi_R/R^4)\) per plaquette. This keeps strict magnetic buffers and yields a test of a genuinely nonzero closed Ward response.

## Cancel the conditional source means without modifying the probes

Use the finite symmetric free domain and diagonal reflection \(\theta\) of the plaquette sign test. On one open side take \(Y=X_R(f)\), \(Z=X_R(g)\), with disjoint, smooth compact supports at positive distance from the fixed plane. Use \(F=Y-\theta Y\), \(H=Z-\theta Z\). Given the full plane configuration \(\eta\) both means vanish; conditional independence is exact. In particular no microscopic plane field has been inserted into either probe. The four pairs obtained by expanding \(FH\) have positive separation.

Write \(b=\mathbb E(\sigma_B\mid\eta)\), \(d=\sigma_A\sigma_D\), \(S=\sigma_B\sigma_C-d\), \(k=\operatorname{Cov}(Y,Z\mid\eta)\), \(c_f=\operatorname{Cov}(\sigma_B,Y\mid\eta)\), \(c_g=\operatorname{Cov}(\sigma_B,Z\mid\eta)\), and \(t=\kappa_3(\sigma_B,Y,Z\mid\eta)\). Multiplying the conditional moments on the two sides gives
\[
 \mathbb E[S F H\mid\eta]=2[(b^2-d)k+bt-c_f c_g],\qquad
 \mathbb E[FH\mid\eta]=2k .
\]
For example, for the crossing diagonal the two same-side contributions give \(2b(bk+t)\) and the two opposite-side contributions give \(-2c_fc_g\), after the single-source means cancel. The fixed diagonal contributes \(-2dk\). The Wick terms from \(A,D\) paired with \(F,H\) vanish, and those from \(B,C\) sum to \(-2(\mathbb E c_f)(\mathbb E c_g)\). Thus the connected contrast \({\cal L}=\kappa_4(\sigma_B,\sigma_C,F,H)-\kappa_4(\sigma_A,\sigma_D,F,H)\) is
\[
 \tfrac12{\cal L}=\operatorname{Cov}(b^2-d,k)+\mathbb E[bt]
                                      -\operatorname{Cov}(c_f,c_g).
 \tag{1}
\]

## Exact single-spin pinning combines the two signed terms

Let \(s=\sigma_B\), \(p_\pm=(1\pm b)/2\), \(k_\pm=\operatorname{Cov}(Y,Z\mid\eta,s=\pm1)\) and \(\bar k=p_+k_++p_-k_-\). The elementary two-component covariance decomposition, followed by the field derivative at \(B\), gives
\[
 k=\bar k+\frac{c_fc_g}{1-b^2},\qquad
 t=\frac{1-b^2}{2}(k_+-k_-)-\frac{2b c_fc_g}{1-b^2}.
\]
Indeed the source mean jumps under pinning are \(2c_f/(1-b^2)\), \(2c_g/(1-b^2)\). Under a field tilt at \(B\) the pinned laws are unchanged and \(p_+'=(1-b^2)/2\). Differentiating the covariance decomposition gives precisely the second identity.

Write \(\mu=\mathbb E S=\mathbb E[b^2-d]\). For the \(k_\pm\) terms in (1), the coefficients simplify to \(p_\pm(\pm b-d-\mu)\). Since \(\mathbb E[S\mid\eta,s]=bs-d\), the exact result on the original law is
\[
 \boxed{\quad
  \frac{{\cal L}}{2}
   = \operatorname{Cov}\big(S,\operatorname{Cov}(Y,Z\mid\eta,\sigma_B)\big)
       -\mathbb E\left[\frac{1+d+\mu}{1-b^2}\,c_fc_g\right]
       +(\mathbb E c_f)(\mathbb E c_g) .
 \quad}
 \tag{2}
\]
The first argument is the original plaquette, not a fitted plane score. The second is a connected magnetic covariance in the original half graph with the plane and one extra spin fixed. The coefficient in the correction is uniformly bounded: one-spin finite energy gives \(|b|\le\tanh(6\beta_c)<1\). The existing variance ceiling and Cauchy–Schwarz bound the full correction by \(C\chi_R/R^4\) per plaquette. In a box balancing the two diagonals \(\mu=0\), and for nonnegative \(f,g\) the subtracted term in (2) is nonnegative by conditional FKG, so the only possible positive correction is \((\mathbb E c_f)(\mathbb E c_g)=O(\chi_R/R^5)\) after the large-box choice. On a single diagonal layer with bounded compact strain the correction vanishes off Coulomb. This need not hold when summing arbitrarily many layers or for strain multiplied by \(R\).

## A closed Ward value that the same probes really test

Choose a compact inner region containing both positive-half supports and neither mirror, and use a constant translation in the positive normal direction there. In the continuum two-point Ward test for \(FH\), the two inner insertions of the same-half pair \(YZ\) combine to zero by translation invariance; the mirror pair lies entirely outside. The derivatives of the two reflected cross terms have the same nonzero sign for nonnegative nonzero \(f,g\) and a strictly decreasing radial covariance (including a nonzero positive Yukawa mixture). For \(x,y\) in the positive half, the reflected distance has normal separation \(x_n+y_n\); moving either unreflected source along the positive normal increases this separation, so both derivatives of the underlying covariance are strictly negative before the common minus of \(FH\). Thus the full closed translation target is nonzero, not just a formal null test. The plaquette is one off-diagonal component; the signed pinned susceptibility still needs a native bound, and the diagonal strain and return faces remain in the compact Ward test.

# The optimal single-port contact in the reflected precision bound

The [Hermite contact lower bound](closed-collar-reflected-contact-lower.md) can be optimized exactly, using only the marginal distribution of a single seam pair. The resulting subtraction removes the entire cross-precision excess of an isolated pair at *every* strength, not only its leading cubic term. For the interacting reflected slab it gives a canonical positive remainder after subtracting the best contact of this form. This distinguishes nonlocal transport from the residual left by an arbitrary polynomial choice for the local test.

## Optimize one local test

Keep the [reflected seam notation](closed-collar-reflected-seam-score.md): \(W=S+2D=M+2Q\), \(y\) is the common Gaussian boundary field, and \(Q\) is the covariance left after regressing the one-slab mean \(m(y)\) on the full marginal score. For a port \(i\) with \(j=j_i>0\), write \(w=s_i+z_i\), \(p=\mathbb P(|w|=2)\), and \(a=2\sqrt j\). The density of the single readout \(Y=y_i\) is
\[
 r(y)=(1-p)\phi(y)+\tfrac p2\big[\phi(y-a)+\phi(y+a)\big].
\]
Define \(u(y)=\mathbb E[w\mid Y=y]\), \(b(y)=(\log r)'(y)\), and \(u_\perp=u-\langle u,b\rangle_r b/\|b\|_r^2\). These functions are odd. The score is nonzero and grows linearly at infinity, whereas \(u\) is bounded and nonzero. Thus \(\|u_\perp\|_r>0\).

Consider any odd scalar \(h(Y)\) with \(\mathbb E[h(Y)\mid s,z]=w\) and zero covariance with the full field score. Oddness implies that \(\mathbb E[h\mid w=0]=0\) and the two opposite nonzero values of \(w\) give opposite expectations. Consequently the conditional-mean constraint is equivalent to \(\langle h,u\rangle_r=4p\). Covariance with the other score coordinates is zero because \(h\) depends only on \(Y\), by integration by parts. For the \(i\)-th coordinate, integrating out all other field coordinates gives the marginal score \(b\), so the exact constraint is \(\langle h,b\rangle_r=0\). Cauchy–Schwarz on \(b^\perp\) now makes the unique minimum-variance solution
\[
 h_{\mathrm{opt}}=\frac{4p}{\|u_\perp\|_r^2}\,u_\perp,\qquad
 v_{\mathrm{opt}}=\mathbb E\,\operatorname{Var}(h_{\mathrm{opt}}(Y)\mid s,z)
       =\frac{16p^2}{\|u_\perp\|_r^2}-4p .
\]
This number is strictly positive because any nonconstant \(h\) has positive conditional variance under the everywhere-positive Gaussian channel even when \(w\) is fixed. If an even component were allowed, removing it preserves both constraints and cannot increase variance.

The formula involves only scalar quadrature. For example set \(s_0=\mathbb E[u(Y)^2]\). Then \(b=-Y+\sqrt j\,u\), \(\mathbb E[Yu]=4p\sqrt j\), and \(\mathbb E Y^2=1+4pj\), so
\[
 \|u_\perp\|_r^2=s_0-\frac{j(4p-s_0)^2}{1-j(4p-s_0)}.
\]
The denominator is the strictly positive marginal Fisher information \(\|b\|_r^2\). No pointwise log-concavity is needed.

## Subtract it at every port

For the vector of optimal tests, conditional on the spins the independent auxiliary Gaussian noises give diagonal noise covariance \(V_{\mathrm{opt}}=\operatorname{diag}(v_{\mathrm{opt},i})\). Consequently
\[
 \operatorname{Cov}(h)=2E^{\mathsf T}WE+V_{\mathrm{opt}},\qquad
 \operatorname{Cov}(m(y),h)=WE.
\]
The orthogonality to the full score permits the same linear regression after its subtraction. The Woodbury step therefore gives the optimized contact operator
\[
             -K^{UL}-tB \succeq E V_{\mathrm{opt}}^{-1}E^{\mathsf T}.
\]
This operator dominates the Hermite contact, since the Hermite test was among the scalar admissible choices. The optimization is over additive single-port tests satisfying those constraints, not over all observables of the boundary field. In particular the exact nonnegative remainder can still include collective fluctuations with some endpoint on a port.

For a single seam pair without any slab interactions, \(m(y)=u(Y)/2\) and the residual after projecting off the score is \(u_\perp/2\). The optimal test spans that residual, so the regression step and the resulting precision bound are equalities. Writing \(q=\tanh j\) and inverting the two-spin covariance explicitly gives
\[
          v_{\mathrm{opt}}^{-1}=\tfrac12\sinh(2j)-j .
\]
This also holds independently for each port of a product of matched pairs. After the subtraction the positive remainder is then exactly zero, while the raw excess still has the cubic term \(2j^3/3\). In the actual slab, locating the remainder and transporting its signed projection to an original closed collar remain separate estimates.

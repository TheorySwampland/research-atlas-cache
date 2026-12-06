# A uniform Gaussian comparison for every genuine graph deletion

This is a quantitative conditional result for B and the native current-deletion test. In a fixed magnetic normalization, small original fourth defect forces **every lowered zero-field ferromagnetic law** to be approximately Gaussian with its *own* covariance, uniformly even when the deleted set comes from a current record. At fixed or slowly vanishing observation noise, the resulting finite magnetic experiments can differ only through the covariance. The result does not show that covariance is insensitive to deletion, nor that the original defect vanishes.

## Hypothesis and uniform estimate

Use the original critical susceptibility unit \(A_R^2=R^3\chi_R\). Fix finitely many bounded compact probes in a common physical window, with their pointwise absolute values bounded by one fixed nonnegative smooth envelope \(F\). Write \(U=X_R(F)\) and \(d_R=-\kappa_4(U)\) in the unchanged original law. On an actual Gaussian moment limit \(d_R\to0\). Fix any ferromagnetic couplings \(0\le J'_e\le J_e\) on the same graph. A genuine vertex deletion can be realized by disconnecting the deleted sites, then setting their coefficients in the observed probes to zero; do not change the covariance unit. Let \(Z'\) denote the resulting finite vector of magnetic readouts and \(\Sigma'\) its covariance. The probes may also be bounded signed masks depending on the record that determines \(J'\), provided they share \(F\). All bounds below are recordwise, under the specified lowered law, not under the original Gibbs law conditioned on a current.

For any fixed number \(m\) of readouts,
\[
 \left| \mathbb E_{J'} e^{it\cdot Z'}-
              e^{-t^\top\Sigma' t/2}\right|
 \le C d_R |t|^4 e^{C|t|^2}.
 \tag{1}
\]
To prove this, first take an arbitrary signed real linear combination with site weights \(f\). In the Wick expansion use [Aizenman–Duminil-Copin, (6.44)](https://arxiv.org/html/1912.07973v4#S6.SS3): each even moment's error is bounded by a sum of four-leg Ursell functions times the remaining spin moments. Take absolute weights before summing. [Camia–Jiang–Newman, corrected Theorem 1](https://arxiv.org/html/2611.09151v1#Thmtheorem1) bounds each nonnegative negative-fourth-Ursell weight in \(J'\) by the corresponding original weight. For \(f=\sum_i t_i f_i\), the four-leg sum is then at most \(\|t\|_1^4 d_R\). The remaining moments for \(|f|\) are bounded by the Wick moments with variance at most \(C\|t\|_1^2\), by the original window row sums and Griffiths comparison. Concretely the \(2n\)-th moment error is bounded by
\[
 \frac{3}{2}\binom{2n}{4}\|t\|_1^4 d_R
     \frac{(2n-4)!}{2^{n-2}(n-2)!}
     (C\|t\|_1^2)^{n-2},\qquad n\ge2 .
\]
Odd terms vanish by spin-flip symmetry. Divide by \((2n)!\) and sum to get (1); the quadratic term is already matched. All statements hold first in finite free boxes, then in free-volume limits by moment convergence for fixed windows. These random-current inequalities pertain to zero-field ferromagnetic graphs, so neither connectivity of the survivor graph nor translation invariance of \(J'\) is needed.

## A comparison even as the extra noise shrinks

Let \(G'\) be a centered Gaussian vector with covariance \(\Sigma'\), possibly singular. When \(0<d_R\ll1\), (1) gives
\[
 W_1(\mathcal L(Z'),\mathcal L(G'))
 \le \frac{C}{\sqrt{\log(1/d_R)}} .
 \tag{2}
\]
For a proof, convolve both laws with \(T^{-1}\xi\), where \(\xi\) has a nonnegative Schwartz density with Fourier support in the unit ball. One may use a normalized squared inverse transform of a real even smooth bump supported in the half ball. Each convolution costs \(O(T^{-1})\) in \(W_1\). By Fourier inversion the two smoothed densities differ uniformly by at most \(C d_R T^{m+4}e^{C T^2}\). Test against a unit Lipschitz function vanishing at zero. Integrating over \(|x|\le T\) costs at most \(C d_R T^{2m+5}e^{C T^2}\); the two tails cost at most \(C/T\) by their uniformly bounded second moments. Take \(T=c\sqrt{\log(1/d_R)}\) with sufficiently small \(c\). At \(d_R=0\), (1) already gives equality of laws.

If \(N\) is an independent \(m\)-dimensional standard Gaussian, a Gaussian shift by \(x-y\) changes total variation by at most \(C|x-y|/\varepsilon\) in noise of standard deviation \(\varepsilon\). Apply this to a \(W_1\) coupling to get
\[
 d_{\rm TV}\big(\mathcal L(Z'+\varepsilon N),
                   {\cal N}(0,\Sigma'+\varepsilon^2 I)\big)
 \le \frac{C}{\varepsilon\sqrt{\log(1/d_R)}}.
 \tag{3}
\]
The same estimate holds for the original law, simultaneously. Thus, whenever \(\varepsilon\sqrt{\log(1/d_R)}\to\infty\), these finite experiments are asymptotically equivalent in total variation to their two matched Gaussian experiments. For dependent projected noise with a uniformly nondegenerate bounded covariance matrix, whiten the fixed readouts and apply the same argument.

The matched experiments are close if and only if all eigenvalues of
\[
 (\Sigma+\varepsilon^2 I)^{-1/2}
       (\Sigma'+\varepsilon^2 I)
       (\Sigma+\varepsilon^2 I)^{-1/2}
\]
tend to one. Sufficiency follows by the finite-dimensional Gaussian affinity formula after whitening. For necessity, along any eigenvalue separated from one, a bounded cosine test in its eigenvector direction gives a nonzero difference of characteristic functions; this also detects eigenvalues tending to zero or infinity. This criterion does not assume positive-semidefinite covariance ordering for signed projections.

## Relation to the actual current test

On the eligible Gaussian branch of the current-deletion analysis, a finite set of macroscopic noisy magnetic probes cannot detect non-Gaussian survivor statistics **beyond the surviving covariance** in this noise regime. The Gaussian covariance comparison here is proved uniformly **without** the current occupation-resolvent observation estimate; it complements that estimate, which directly bounds the full noisy output. One still needs a positive-order genuine surviving interaction change for a native contradiction. Blanking signals without changing survivor interactions is not such a mechanism. This estimate neither controls the whole fine-coordinate experiment nor treats noise vanishing arbitrarily fast.

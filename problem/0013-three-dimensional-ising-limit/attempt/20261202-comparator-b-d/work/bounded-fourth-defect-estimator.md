# A bounded estimator for the fourth defect

**Use:** A finite-scale numerical screen for B on a chosen probe of the original Ising law. No data or scale-uniform physical lower bound is asserted.

Let \(S=\sum_x w_x\sigma_x\) for a nonzero finitely supported \(w\ge0\), \(V=\operatorname{Var}S\) and \(Y=S/\sqrt V\), at zero field. Write \(K=3-EY^4\) and define the fixed-frequency observable
\[
 D=-\log E\cos Y-\tfrac12.
\]
Using the [existing Lee–Yang product](wired-cutoff-certificate.md), write \(a_i=\alpha_i^{-2}\), so \(\sum a_i=1/2\), \(\sum a_i^2=K/12\) and \(E\cos Y=\prod_i(1-a_i)\). Since \(0\le a_i\le1/2\), this characteristic value is strictly positive and the power series gives
\[
 \tfrac12 a^2\le -\log(1-a)-a\le a^2\qquad(0\le a\le1/2).
\]
Thus
\[
 \boxed{\ K/24\le D\le K/12\ }.
\]
In particular, \(12D\) is a lower bound on the original Binder deficit, without sampling a fourth power or looking for a zero of the characteristic function. Since \(0\le K\le2\) by the fourth-moment inequalities, the characteristic value is bounded below by \(e^{-2/3}\), uniformly in scale and probe.

## How to measure it

At zero field in the free FK coupling, the conditional sign of each cluster is an independent symmetric sign. If \(W_C=\sum_{x\in C}w_x\), then
\[
 E[\cos Y\mid\omega]=\prod_{C:\,W_C>0}\cos(W_C/\sqrt V).
\]
This product is bounded by one in absolute value and its sampling variance is no greater than that of the signed-spin cosine. It costs one reduction over the clusters meeting the probe. A positive lower confidence bound on \(-\log E\cos Y-1/2\) gives a positive lower confidence bound on \(K\) at that scale. A small upper confidence bound also gives \(K\le24D\), so this screen can reject large effects at sampled sizes. Simulate the same fixed shape, normalization and near/far geometry when comparing scales. A single scalar test does not localize the separated witness or test the OPE by itself.

For independent samples, estimating \(V\) by median-of-means from \(S^2\) has relative error at most \(\varepsilon\) using \(O(\varepsilon^{-2}\log(1/\alpha))\) samples at failure probability \(\alpha\), since \(\operatorname{Var}(S^2)\le2V^2\). If \(\widehat V/V\in[1-\varepsilon,1+\varepsilon]\) with \(\varepsilon\le1/2\), then
\[
 \left|E\cos(S/\sqrt{\widehat V})-E\cos(S/\sqrt V)\right|
 \le E|Y|\,\left|\sqrt{V/\widehat V}-1\right|\le C\varepsilon .
\]
Use an independent second batch for the bounded cluster cosine; Hoeffding gives absolute error \(\varepsilon\) at the same sample order, after allowing the extra normalization error. The logarithm is uniformly Lipschitz in a fixed neighborhood of the true value. Hence the independent sample count for a fixed absolute Binder-gap screen has no volume factor. This is not a CPU-time estimate: Markov-chain mixing, finite-box bias in the original infinite-volume target, and the cost per configuration must still be paid. For a finite periodic or free simulation the bound certifies that simulated law, not automatically the infinite-volume law.

A uniform positive lower bound across an unbounded sequence of the original law, with mixed-moment convergence on the same OS sequence, would activate the [separated-probe transfer](finite-probe-certificate.md). A finite run cannot supply this scale assertion.

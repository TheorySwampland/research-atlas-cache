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

## Bounding boundary and temperature bias with the same probe

Run a finite free FK law at \(\beta_-\le\beta_c\) and a finite wired FK law at \(\beta_+\ge\beta_c\), with the same probe strictly inside both boxes. The domain Markov property and stochastic domination ([FK comparison, Propositions 2.11–2.12](https://arxiv.org/html/2510.23423v2#S2.SS2)) sandwich the original infinite-volume critical probe partition between these two in refinement order. Exterior paths induce a boundary partition no stronger than full wiring and no weaker than the free partition. For the wired law give the wired component a fair sign as well: this symmetrizes the plus law and preserves all even observables used here.

For any partition \(\pi\) of the probe, set \(Q(\pi)=\sum_C W_C^2=E[S^2\mid\pi]\) and \(F(\pi,t)=\prod_C\cos(tW_C)\). Merging cluster masses \(a,b\) changes the product by \(-\sin(ta)\sin(tb)\) times the factors left unchanged. Its absolute value is at most \(t^2ab=(t^2/2)\Delta Q\). Telescoping under the monotone partition coupling gives, for ordered laws \(i\le j\) with second moments \(V_i,V_j\),
\[
 |E_j\cos(tS)-E_i\cos(tS)|\le(t^2/2)(V_j-V_i).
\]
Compare first at \(t=1/\sqrt{V_j}\), then change the normalization on the lower law. For real \(s,t,x\), \(|\cos(tx)-\cos(sx)|\le(x^2/2)|t^2-s^2|\); this follows by differentiating \(\cos(x\sqrt v)\) in \(v\ge0\). Therefore with \(C_i=E_i\cos(S/\sqrt{V_i})\),
\[
 |C_j-C_i|\le (V_j-V_i)/V_j.
\]
In particular \(|C_c-C_-|\le\rho\) and \(|C_+-C_c|\le\rho\), where \(\rho=1-V_-/V_+\). The second moments bracket the original at the same fixed probe. The paired bound does not assume monotonicity of the cosine itself.

Use a joint lower confidence bound \(V_-^L\) and upper confidence bound \(V_+^U\) to control \(\rho\le\rho_U=1-V_-^L/V_+^U\). The cluster statistic \(Q\) estimates each variance directly, with relative variance at most 2 by conditional Jensen and the spin fourth-moment bound. Obtain an upper confidence bound \(C_-^U\) on the self-normalized free-law cosine, including normalization error as above. If \(C_-^U+\rho_U<e^{-1/2}\), the original infinite-volume critical law has the certified bound
\[
 K_c\ge12[-\log(C_-^U+\rho_U)-1/2]>0.
\]
A wired upper bound on \(C_+\) can be used instead or jointly; a lower bound on either cosine minus \(\rho_U\), when positive, similarly bounds \(K_c\) from above using the factor 24. Compare \(V_+/V_-\) first, before investing in cosine precision. This is a stop rule for box padding or temperature accuracy at a fixed probe scale. At exact critical coupling and fixed probe, free and wired two-point limits agree, so the variance bias tends to zero with padding; this gives no convergence rate at growing probe radii or for a fixed nonzero temperature bracket. Actual sampling cost and the critical infinite-sequence problem remain open.

# Averaged stability of the pinned remote covariance

The remaining [strictly buffered plaquette term](four-buffered-pinned-covariance.md) varies its remote susceptibility with an extra pinned spin \(B\). On the actual finite symmetric free model, that one extra pin can be removed at a quantified **per-plaquette** cost after averaging over the plane. The estimate is larger than the previously controlled conditional-product error. It does not by itself vanish at the compact Ward normalization.

## A uniform centered moment bound in the pinned graph

Use the same finite-volume geometry, original coupling and \(Y=X_R(f), Z=X_R(g)\), initially with fixed nonnegative smooth \(f,g\). Conditional on any plane and on \(\sigma_B=s\), the half model has ferromagnetic interactions and external fields of arbitrary signs. Adding \(tY\) still gives arbitrary allowed fields. By [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243#page=2), the variance of \(Y\) under every such tilt is bounded by its zero-field free-graph quadratic form. The latter is uniformly bounded by the original row sum since \(A_R^2=R^3\chi_R\), the source support has \(O(R^3)\) sites and the smear is fixed. Integrating the second derivative of log moment-generating functions proves uniform centered subgaussian tails for \(Y\) and \(Z\), in either conditional pinned law. This argument does not require a bound on the conditional means themselves.

For a fixed plane configuration let \(\Delta_f=\mathbb E[Y\mid\eta,+]-\mathbb E[Y\mid\eta,-]\), and similarly \(\Delta_g\ge0\). There is a monotone coupling of the two pinned half models, since the flip increases the fields at just the original neighbors of \(B\); finite-volume ferromagnetic stochastic monotonicity applies even for mixed background fields. In this coupling \(Y_+\ge Y_-\), \(Z_+\ge Z_-\), because the smears have nonnegative weights. Hence the centered versions \(\widetilde Y_\pm\), \(\widetilde Z_\pm\) have \(L^1\) differences at most \(2\Delta_f,2\Delta_g\), respectively.

Set \(\Delta=\Delta_f+\Delta_g\). For \(k_\pm=\operatorname{Cov}(Y,Z\mid\eta,\sigma_B=\pm)\), clip each centered variable at height \(L\ge1\) in their product. The difference of the two clipped products is bounded in expectation by \(2L\Delta\), by the Lipschitz property of clipping and the bounded other factor. Each clipping error is \(O(e^{-cL^2})\) by the uniform subgaussian tails and the fourth-moment bound, using Cauchy–Schwarz. Optimizing \(L\) proves the uniform inequality
\[
 |k_+-k_-|\le C\Delta\sqrt{\log(e/\Delta)} \qquad (0<\Delta\le1).
 \tag{1}
\]
For \(\Delta=0\) the monotone coupling gives equality of the probe pairs; for \(\Delta>1\) a constant bound suffices. In general (1) cannot be improved by monotone coupling and subgaussian tails alone. For example compare the pair \((0,0)\) to \((L,L)\) with probability \(e^{-L^2}\) and \((0,0)\) otherwise. They admit a monotone coupling and uniform centered subgaussian tails, while the covariance difference is of order \(\Delta\sqrt{\log(1/\Delta)}\). This is only an abstract bound on the proof method, not an Ising example.

## Average in the actual plane measure

Let \(b=\mathbb E[\sigma_B\mid\eta]\). The native identity \(c_f=(1-b^2)\Delta_f/2\), the finite-energy lower bound on \(1-b^2\), and the extra derivative in [the exact conditional mean bound](reflected-plaquette-variance-ceiling.md) imply
\[
 D_R:=\mathbb E\Delta\le C\chi_R/(R A_R).
\]
Use the same sufficiently large reflection-symmetric free box at each fixed \(R\) as in that mean estimate. Jensen's inequality for the concave continuous extension of \(x\sqrt{\log(e/x)}\) on \(0<x\le1\), continued as a constant for \(x\ge1\), gives
\[
 \mathbb E_\eta |k_+-k_-|
 \le C\,D_R\sqrt{\log(e/D_R)}
 \le C\,\frac{\sqrt{\chi_R}}{R^{5/2}}\sqrt{\log R}.
 \tag{2}
\]
For the last inequality use the upper bound on \(D_R\), the susceptibility infrared upper bound to ensure the argument is small, and \(\chi_R\ge c>0\) for the logarithm when evaluating at the upper bound. For signed smooth \(f,g\), decompose each into a difference of nonnegative smooth tests with fixed positive buffers and apply the bilinear bound to each pair.

For the unpinned \(k=\operatorname{Cov}(Y,Z\mid\eta)\), the exact single-spin decomposition gives \(k=\bar k+c_fc_g/(1-b^2)\), with \(\bar k\) the mixture of \(k_\pm\) over \(\sigma_B\). Thus (2) and the existing product ceiling yield
\[
 \mathbb E|k_{\sigma_B}-k|
 \ \le\ C\left(\frac{\sqrt{\chi_R}}{R^{5/2}}\sqrt{\log R}
                     +\frac{\chi_R}{R^4}\right).
\]
The same bound, with modified constants, controls the change of its covariance with the original bounded plaquette shear \(S\). This is an actual stability estimate on the genuine conditioned graph, not an assumption of Gaussianity. The constants are uniform over a fixed physical patch with the same source buffers. But on one \(O(R^2)\) diagonal layer with bounded strain, the first bound sums to \(O(\sqrt{\chi_R/R}\sqrt{\log R})\). That does not even tend to zero in general on \(\chi_R/R^2\to0\). In particular replacing every pinned covariance by its unpinned value by an absolute error budget does not currently close the signed Ward comparison. A cancellation particular to the original plaquette or a different use of the separating-plane geometry is still required.

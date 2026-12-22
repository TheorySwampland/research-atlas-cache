# Mesoscopic lattice stress with translation contacts on a Coulomb tangent

This gives a local lattice construction in the **Coulomb Gaussian branch**, with one stress insertion and arbitrarily many magnetic insertions. It works as a mixed distribution, including coincidences with a magnetic insertion. It neither assumes that the bare microscopic shear has the right coefficient nor claims that the actual Ising tangent is Coulomb. The [native signed shear comparison](fixed-target-averaged-ward-test.md) remains the task outside this branch.

## Construction from the original lattice

Suppose a sequence of exact-critical, zero-field free-lattice magnetization fields \(X_a\) converges in mixed moments to a centered Gaussian field with covariance \(C(x)=c/(4\pi|x|)\), \(c>0\). Use the moment distribution topology and compact-test seminorm bounds of the [field interface](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md). No quantitative convergence rate is needed. Let \(\rho_\ell\) be a smooth even unit-mass mollifier supported in the radius-\(\ell\) ball and put \(\phi_{a,\ell}(x)=X_a(\rho_\ell(x-\cdot))\). In the formula below colons mean subtract the original expectation of each product, at the same \(a,\ell\):
\[
 T^{a,\ell}_{\mu\nu}=\frac1c\left[
 :\partial_\mu\phi_{a,\ell}\partial_\nu\phi_{a,\ell}:
 -\frac12\delta_{\mu\nu}\!\sum_k:(\partial_k\phi_{a,\ell})^2:
 +\frac18(\delta_{\mu\nu}\Delta-\partial_\mu\partial_\nu)
                      :\phi_{a,\ell}^2:
 \right].
\]
The last derivatives are in the location of the mollifier. This is an explicit quadratic of original Ising spins within distance \(\ell\) of \(x\), with no exterior projection or path change. It has one coefficient \(1/c\) for all tests. At fixed \(\ell\), its mixed moment with \(n\) additional magnetic fields converges to the analogous Gaussian moment by convergence at orders \(n+2\), \(n\) and \(2\), including the vacuum subtraction.

## Removal of the mollifier and the contact coefficient

Write \(C_i=C(x-y_i)\) and \(W_{\widehat{ij}}\) for the Gaussian magnetic moment with \(i,j\) omitted. In the single stress insertion all Wick terms are of the following form, summed over \(i\ne j\) with weight \(W_{\widehat{ij}}/c\):
\[
 \partial_\mu C_i\,\partial_\nu C_j
 -\frac12\delta_{\mu\nu}\sum_k\partial_k C_i\,\partial_k C_j
 +\frac18(\delta_{\mu\nu}\Delta-\partial_\mu\partial_\nu)(C_i C_j).
\]
The differentiated Green function is locally integrable in three dimensions. The two legs here have different external variables \(y_i,y_j\); after changing variables to those differences and the disjoint remaining Wick pair differences, the products converge in local \(L^1\) before the exterior improvement derivatives. Thus the expression defines a distribution jointly in **all** positions, without first excluding contacts. The same coordinate argument justifies the distributional product rules below: the factors are tensor products in the independent differences, not products of distributions in the same variable.

Divergence in \(x\) kills the improvement term. The mixed derivative terms of the canonical part cancel by exchanging \(i,j\), leaving \(\sum_{i\ne j}(\Delta C_i)\partial_\nu C_j\,W_{\widehat{ij}}/c\). Since \(-\Delta C=c\delta\), the identities for the limiting mixed distributions are
\[
 \begin{split}
 \partial_{x_\mu}\langle T_{\mu\nu}(x)\prod_i\Phi(y_i)\rangle
    &=-\sum_i \delta(x-y_i)\,\partial_{y_{i,\nu}} W_n(y),\\
 \sum_\mu\langle T_{\mu\mu}(x)\prod_i\Phi(y_i)\rangle
    &=-\frac12\sum_i\delta(x-y_i)\, W_n(y).
 \end{split}
\]
In the trace, the \(-\tfrac12\) gradient term cancels the gradient part of \(\tfrac14\Delta(C_iC_j)\); the remaining two Laplacians give the displayed contact. Both right sides are distributions in the original \(y\)'s and \(x\), with delta attached by setting \(x=y_i\). In particular the bulk trace is zero and the translation charge and its sign are fixed by the covariance, for every magnetic moment, not fitted to one planar test. Smearing the translation vector to equal a constant on one region and zero across a collar recovers the closed Ward flux on all fixed buffered probes.

## One diagonal sequence of genuine local lattice insertions

Choose \(\ell_m\downarrow0\). The fixed-\(\ell_m\) lattice limits can be used on successively longer tails of the given mesh sequence, while the Gaussian removal just proved is independent of the tails. For a precise common selection, exhaust compact supports and magnetic orders and use a negative Sobolev norm on each compact box. At fixed \(\ell\), distributional convergence can be taken in such a norm: smooth Fourier modes on a larger periodic box give pointwise convergence of the corresponding coefficients and a polynomial bound uniform in \(a\) by the original moment seminorm bound. The degree can be chosen independently of \(\ell\): derivatives of the two mollifiers only change the constant at fixed \(\ell\), and the improvement costs at most two derivatives of the test. Choose the negative Sobolev index larger than this degree plus half the total dimension. For the Gaussian mollifier limit the local \(L^1\) convergence before improvement gives convergence in the same norm after increasing the index if needed. Choose thresholds in \(a\) to make the fixed-\(\ell_m\) error at most \(1/m\) on the first \(m\) compact/order tests in their norms and impose \(a/\ell_m\le1/m\) there. The resulting \(\ell(a)\) tends to zero with \(a/\ell(a)\to0\). One obtains the displayed Ward identities for the original lattice stress family in the full one-stress magnetic mixed-distribution topology.

This pays for the normalization, locality in the shrinking physical support sense, closed magnetic tests and their contacts **if the tangent is Coulomb Gaussian**. It does not prove tightness of a random Euclidean stress field, convergence of multiple stress insertions, or matching by a fixed microscopic bond combination. It leaves open construction on a non-Coulomb tangent, where the free Green equation used to compute the contacts is unavailable.

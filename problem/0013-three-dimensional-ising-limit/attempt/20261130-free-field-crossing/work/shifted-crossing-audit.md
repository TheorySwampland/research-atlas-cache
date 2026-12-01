# Audit of the tensor-paper bridge

## Source and distinction

The source is *Euclidean geometry in the asymptotic spectrum of tensors*,
24 November 2026, specifically its [crossing appendix](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex)
and [curvature section](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex).
The commit pins the exact source inspected in this attempt.

The paper's algebraic crossing construction already uses a free field:
a **chiral fermion**, not the three-dimensional scalar used below. It obtains
an integral pairing by extracting a formal coefficient of a multiplied
supercommutator. Two operator orders give two intermediate-state cutoffs,
\(E+H+s\) and \(E+H-s\). A unimodular change of basis turns the pairing into
an identity. The chiral state-counting law then gives the quadratic
asymptotic rank tradeoff.

Those statements concern unrestricted linear tensor restrictions. A
transfer to norm-sensitive CFT data must additionally control the pairing,
its inverse, intermediate propagators, and discarded tails. The following
two calculations are checks of these additional requirements, derived here.
They are not objections to the paper's algebraic theorem.

## An exact inverse-pairing cost

In the one-fermion block, retain modes \(0,\ldots,N\). Up to a diagonal
matrix of signs, the pairing used in the source is

\[
 B_N=(\tbinom{i+j}{i})_{0\le i,j\le N}=P_NP_N^{\mathsf T},
 \qquad (P_N)_{ij}=\tbinom{i}{j}\mathbf1_{j\le i}.
\]

This matrix is unimodular. Let \(S_{ii}=(-1)^i\). The binomial inverse
identity gives

\[
 P_N^{-1}=S P_N S.
\]

In the coefficient Euclidean norm, \(S\) is orthogonal, so
\(\|P_N^{-1}\|_2=\|P_N\|_2\). Consequently

\[
 \boxed{\|B_N^{-1}\|_2
 =\|P_N^{-1}\|_2^2=\|P_N\|_2^2
 \ge\sum_{j=0}^N\binom Nj^2
 =\binom{2N}{N}.}
\]

The inequality uses the Euclidean norm of the last row. Multiplying
\(B_N\) by the row-sign matrix in the source does not change its singular
values. Stirling's formula gives growth at least
\(4^N/\sqrt{\pi N}\). For example, at \(N=20\) the lower bound is
\(137846528820\).

Thus an exactly invertible, determinant-one pairing need not have a
cutoff-independent inverse norm. This calculation does not exclude a
different weighted metric or a different factorization. It says that such
a replacement has to be specified and estimated. The proof in the source
is allowed to ignore this cost because its tensor preorder allows all
local linear maps.

The damping/sewing counterexample in [the Wick tensor note](wick-tensor.md)
is a second manifestation of the same issue: after a basis rescaling,
the internal contraction metric must transform too. Making a coefficient
tensor Hilbert-Schmidt does not make the compensating inverse metric
bounded.

## The state-counting exponent changes in three dimensions

For the ordinary conformal scalar on the unit \(S^2\), a one-particle
mode has energy \(\ell+1/2\) and degeneracy \(2\ell+1\). This follows
directly by applying symmetric traceless derivatives to the scalar
primary: traces vanish by the free equation of motion. Bosonic Fock
occupation then gives, with vacuum energy set to zero,

\[
 Z_{3d}(\beta)=\prod_{\ell\ge0}
 (1-e^{-\beta(\ell+1/2)})^{-(2\ell+1)}.
\]

Expanding the logarithm and summing the angular modes,

\[
 \log Z_{3d}(\beta)
 =\sum_{m\ge1}\frac1m
 \frac{e^{-m\beta/2}(1+e^{-m\beta})}{(1-e^{-m\beta})^2}
 \sim\frac{2\zeta(3)}{\beta^2}.
\]

For example, multiply each summand by \(\beta^2\). The remaining function
of \(m\beta\) is bounded on the positive axis and tends to two at zero;
dominated convergence against \(m^{-3}\) proves the displayed limit.
Differentiating the convergent positive series, or applying the same
mode-sum estimate to energy moments, gives

\[
 \mathbb E_\beta E\sim4\zeta(3)\beta^{-3},\qquad
 \operatorname{Var}_\beta E\sim12\zeta(3)\beta^{-4}.
\]

Let \(D_{3d}(L)\) count all states of energy at most \(L\). The canonical
upper bound is \(D_{3d}(L)\le e^{\beta L}Z_{3d}(\beta)\). Optimizing
\(\beta\) gives the upper exponential rate. For the lower bound, choose
the canonical mean slightly below \(L\); the relative variance tends to
zero, so Chebyshev places probability \(1-o(1)\) in a narrow energy
interval below \(L\). Counting that interval and then shrinking its
relative width gives the matching rate:

\[
 \boxed{\log D_{3d}(L)\sim
 3\left(\frac{\zeta(3)}2\right)^{1/3} L^{2/3}.}
\]

By comparison, the chiral fermion construction in the source has
\(\log D_{\rm chiral}(L)\sim\pi\sqrt{L/3}\). This counting difference
is separate from the existence of any crossing identity.

To see its effect, **suppose hypothetically** that a physical construction
factored through states below \(E+H\pm s\), with only polynomial overhead,
and \(\log_2D(L)\sim cL^\alpha\). Setting the two external logarithmic
dimensions to \(nt,nu\) would give internal exponents

\[
 \left(t^{1/\alpha}+u^{1/\alpha}\pm\delta\right)^\alpha.
\]

Here the shifts must scale so that
\(\delta=\lim_{n\to\infty}c^{1/\alpha}s_n/n^{1/\alpha}\) exists.
The displayed formula applies with both shifted arguments positive;
strict positivity avoids a separate boundary-scale counting analysis.

For the chiral fermion, \(\alpha=1/2\) gives the square root in the tensor
paper. For the full three-dimensional scalar Fock space,
\(\alpha=2/3\) would instead give

\[
 \left(t^{3/2}+u^{3/2}\pm\delta\right)^{2/3}.
\]

This is a conditional dimensional audit, **not** a three-dimensional
shifted-crossing theorem. No suitable central coefficient identity,
complete intermediate-state factorization, or norm control for that
physical construction has been proved here. In particular, neither the
paper's parallelogram rigidity nor its CAT(0) conclusion can simply be
assigned to the space of three-dimensional CFTs.

## Concrete continuation

The free scalar test supports retaining the following objects:

1. A fixed positive radial Hilbert pairing and explicit external-field
   normalization.
2. Positive matrix-valued measures in energy and primary-resolving
   generators, so that a decoupling statement specifies a channel.
3. A finite atom inequality with an honest crossing feasible set;
   [the moment note](spectral-atom.md) gives its exact formulation.
4. Quantitative sewing errors or inverse-metric estimates whenever
   a tensor regulator or an intermediate cutoff is introduced.

What would count as the next advance is an actual certified crossing
bound on an unknown atom or interval, or a controlled sewing estimate
that improves an existing finite relaxation. Reproducing the free-field
formula, asserting tensor equivalence, or observing a small Gram
eigenvalue alone would not establish such an advance.

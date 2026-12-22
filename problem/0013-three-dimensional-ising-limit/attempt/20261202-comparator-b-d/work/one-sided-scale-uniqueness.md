# One-sided scale averaging would force uniqueness on the marginal branch

**Result.** Under the original power-window amplitude hypothesis,
a one-sided inequality for one explicit scalar average of the
actual axial two-point function is enough for comparator C, D
and E. The estimate need not be two-sided, and no candidate
tangent law or putative exponent has to be identified separately.
Conversely, if C fails on this branch, that same comparison has
an order-one violation of **each** sign on unbounded original
scales. Neither the amplitude hypothesis nor either eventual
one-sided comparison is proved here.

## The single original-scale observable

Let \(q(r)=G(0,\lfloor r\rfloor e_1)\) for \(r>0\), and
\(W(r)=r^{3/2}q(r)\). Work in the exact critical zero-field
infinite free law. Assume the cache's
[power-window hypothesis (10)](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md#两点振幅在相邻幂尺度可比时容许振荡):
there is one \(K<\infty\) such that the ratio of the largest
to the smallest \(W(r)\) on \([\sqrt R,R^2]\) is at most \(K\)
for all sufficiently large real \(R\). Use its consequences
\(W(r)\ge c\) at large \(r\), the two-sided polynomial
comparison (12) in logarithmic radius, and the vanishing
normalized fourth defect (11) on every fixed positive probe.
In particular the hypothesis does *not* imply
\(W(tR)/W(R)\to1\) at fixed \(t\).

Fix one variance \(\sigma^2>0\) in logarithmic radius and let
\(p(s)=(2\pi\sigma^2)^{-1/2}e^{-s^2/(2\sigma^2)}\).
The proposed sufficient test is either one of
\[
 \begin{split}
 \liminf_{R\to\infty}{\cal A}_R\ge0
 \quad\text{or}\quad
 \limsup_{R\to\infty}{\cal A}_R\le0,\qquad
 {\cal A}_R=\int_{\mathbb R}p(s)\frac{W(Re^s)}{W(R)}\,ds-1 .        \tag{1}
 \end{split}
\]
One sign alone suffices. The scale average has fixed width
and uses the original Ising correlations, not an average of
continuum laws offered as a new tangent. Its sign is not
dictated by positivity of \(G\).

## Compact log profiles in the same lattice law

From any \(R_j\to\infty\), the functions
\(u_j(t)=W(R_je^t)/W(R_j)\) have a locally uniform
subsequence limit \(u\) on the full real line.
To see this despite the floor in \(q\), apply the
[quantitative lattice-to-radial comparison](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)
to approximate \(W(r)\) by \(r^{3/2}K_*(r)\), where
\(K_*\) is the positive Yukawa reference of the same lattice
law. The comparison error is \(O(r^{-1/2+\delta})\) at
integer radii for each \(0<\delta<1/2\). For the interpolation,
\(rK_*(r)\) is a positive Laplace transform; its negative
logarithmic derivative is at most
\(2\log[(r/2)K_*(r/2)/(rK_*(r))]/r\), by log-convexity.
The ratio inside the logarithm is bounded at integer
or comparable radii by the power-window hypothesis,
using monotonicity to bound between integer radii.
Consequently replacing \(r\) by \(\lfloor r\rfloor\)
makes a uniformly vanishing relative error, and these
reference log profiles are equicontinuous on all fixed
\(t\)-compacts. The power-window assumption gives
\(K^{-1}\le u(t)\le K\) for *all* \(t\), after first letting
\(j\to\infty\) at fixed \(t\), and \(u(0)=1\).

For passing to the Gaussian convolution there is a common
polynomial envelope \(u_j(t)\le C(1+|t|)^b\), now with
an exponent \(b\) from the cache's log-radius comparison (12). Indeed if \(b=\log R_j\) and \(b+t\)
is bounded below by a fixed positive number, both of the
ratios \(b/(b+t)\) and \((b+t)/b\) are bounded by a
constant times \(1+|t|\). If \(Re^t\) is smaller than
the large-radius threshold, the original \(W\) is bounded
and the denominator bounded below. This proves uniform
integrability under every fixed translate of the Gaussian
convolution.

## Why a sign forces a flat profile

Apply the assumed sign in (1) at \(R_je^t\) for each fixed
\(t\), and use the above envelope and compact convergence.
Then the bounded continuous limit satisfies either \(Pu\ge u\)
everywhere or \(Pu\le u\) everywhere, where \(P\) is
convolution with the centered Gaussian of variance \(\sigma^2\).
In the second case put \(v=u\), and in the first case
put \(v=-u\). In either case \(d=v-Pv\ge0\).
If \(d\) is nonzero then it is bounded below by a positive
number on some interval of positive length. The \(n\)-fold
Gaussian convolution of its indicator is at least
\(c_x n^{-1/2}\) at any fixed \(x\), for all sufficiently
large \(n\). Thus \(\sum_{n=0}^{N-1}P^nd(x)\) would diverge,
whereas this sum telescopes to \(v(x)-P^Nv(x)\), bounded
by \(2\|v\|_\infty\). Hence \(Pu=u\) identically. Iterating,
\[
 |u(x)-u(y)|\le\|u\|_\infty
    \|p_{N\sigma^2}(\cdot-x)-p_{N\sigma^2}(\cdot-y)\|_1
       \longrightarrow0 ,
\]
where \(p_{N\sigma^2}\) denotes the Gaussian density of
that variance. This uses recurrence of the scale average
in one logarithmic dimension; a generic bounded
subsolution of an averaging equation need not be constant
without the centered one-dimensional averaging input.

Thus every extracted \(u\) is identically one. Compactness
now gives \(W(tR)/W(R)\to1\) for every fixed \(t>0\)
(and locally uniformly for \(t\) away from zero), through
all positive real \(R\). Failure of uniqueness on this
branch therefore requires \(\liminf{\cal A}_R<0<
\limsup{\cal A}_R\), not just a detectable nonflat
derivative on selected scales.

## Return to the full Ising field, not just the axial covariance

In units \(q(R)\), the same radial comparison now gives
\(G(\lfloor R x\rfloor)/q(R)\to |x|^{-3/2}\)
locally uniformly for \(x\ne0\). No rotation or conformal
axiom is used here. The bound for log-amplitude ratios also
gives an arbitrary small-power loss uniformly for large
\(r,R\) (take the power to dominate the polynomial in
\(|\log(r/R)|\)). For finitely small distances the same
bound follows by increasing its constant, since \(W(R)\ge c\).
Thus for \(0<|x|\le1\) one can use
\(C|x|^{-3/2-\epsilon}\), \(\epsilon<3/2\), for the
near-diagonal lattice covariance sums; more precisely use
\((1+|z|)/R\) in the bound at lattice displacement \(z\),
which also pays \(z=0\). At large rescaled distances the
same bounds pay Schwartz tails. The covariance converges
for every pair of Schwartz sources in the corresponding
spatial variance units.

Finally the cache's same-law fourth-defect upper bound
(11) gives \(O(1/\log R)\) for each nonnegative smooth
compactly supported probe in variance units under the
power-window hypothesis. For several signed compact
probes, their absolute values are bounded by a single
positive smooth compact probe; the original Ising
fourth connected kernel has one sign. The original
all-order Wick-defect envelopes then give Gaussian
limiting moments on this dense class of probes, and the
uniform Schwartz moment bounds extend this statement to
all Schwartz probes. Existing law tightness and moment
convergence identify the full Gaussian limit. Its
covariance is proportional to \(|x|^{-3/2}\), of field
dimension \(3/4\). For any alternative deterministic
normalization of a nonzero weak limit, tightness and a
nondegenerate reference Gaussian probe force the ratio
of the two normalizations to converge to a finite
positive scalar (test each scalar cluster point on that
probe). This is comparator C across all real meshes and
field units. The same Gaussian limit gives D/E by its
positive Yukawa representation, nonzero reflected norm,
and the conformal transformation of its Riesz covariance.
This deduction is conditional entirely on the original
power-window and the additional one-sided scale estimate;
it does not prove either for Ising.

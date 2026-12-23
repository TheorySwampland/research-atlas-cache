# A two-point spectral criterion for B or D and E

Use the actual zero-field critical free-box nearest-neighbor model. Suppose
one variance-normalized lattice tangent has covariance measure
\[
 C(dx)=a\delta_0(dx)+\frac{F(|x|)}{4\pi|x|}\,dx,\qquad
 F(s)=\int_{[0,\infty)} e^{-sm}\,\eta(dm),\qquad
 H(M)=\eta([0,M]).
\]
Here \(a\ge0\), the density is locally integrable, \(\eta\) is positive,
and \(F(s)<\infty\) for \(s>0\). No Gaussian assumption is imposed on
this tangent. Either of the following spectral conditions, for some
\(0\le\alpha<2\), suffices:

* \(H(M)\) is regularly varying at infinity with index \(\alpha\),
  and \(a=0\).
* \(H(M)\) is positive at arbitrarily small positive \(M\) and regularly
  varying at zero with index \(\alpha\). Here \(a\) is arbitrary.

Then the lattice law has an actual tangent with covariance
\(c|x|^{-1-\alpha}\), \(c>0\). If \(\alpha>0\), this tangent either has a
separated four-point witness for B or is Gaussian and gives D and E.
At \(\alpha=0\) the existing Ising Coulomb rigidity identifies it as
Gaussian, giving D and E. In particular, if B is false, either spectral
condition alone would imply D and E. We do not assert that one of the
spectral conditions holds for the model.

## Selecting the covariance

For scale factor \(t>0\), the shape of the rescaled off-origin density
is
\[
 K_t(x)=\frac{F(t|x|)}{4\pi |x|F(t)}.
\]
The relative coefficient of \(\delta_0\) is \(a t^{-2}/F(t)\).
The ultraviolet case \(t\downarrow0\), with no contact term, is the
covariance argument in [the spectral selector](spectral-tangent-selector.md);
it uses no Gaussian input.

In the infrared case \(t\to\infty\), the zero-end [Laplace–Stieltjes
theorem](https://doi.org/10.1017/prm.2023.128) gives
\(F(t)\sim\Gamma(1+\alpha)H(1/t)\). The possible high-mass tail does
not interfere: its part beyond any fixed \(m_0>0\) is at most
\(e^{-(t-t_*)m_0}F(t_*)\) for \(t\ge t_*>0\), exponentially small
compared with a regularly varying \(H(1/t)\). Thus \(F(t)\) varies
regularly at infinity with index \(-\alpha\).
For \(0<|x|\le1\) and \(t|x|\ge t_0\) with \(t_0\) fixed large,
Potter's bound gives \(F(t|x|)/F(t)\le C|x|^{-\alpha-\epsilon}\)
for any fixed \(0<\epsilon<2-\alpha\). For \(|x|\ge1\) the ratio
is at most one. The region \(t|x|<t_0\) contributes at most a
constant depending on \(t_0\) and the supremum of the test times
\(t^{-2}/F(t)\); this follows by change of variables and local
integrability of the original density. Both this contribution and
the relative contact coefficient vanish, since \(\alpha<2\).
Consequently \(K_t\,dx+(a t^{-2}/F(t))\delta_0\) converges as a tempered
distribution to \(dx/(4\pi|x|^{1+\alpha})\).

At each fixed \(t\), apply the exact lattice dilation identity on the
original subsequence before changing \(t\). Normalize by the positive
variance of the same probe. Choose an appropriate \(t_i\to0\) or
\(t_i\to\infty\), and then a lattice scale \(R_{j_i}\) so far along the
original sequence that \(t_iR_{j_i}\ge i\) and the first \(i\) covariance
tests on a countable dense Schwartz family are within \(1/i\) of the
fixed-\(t_i\) values. Compactness gives an actual tangent along a further
subsequence, with convergence of all mixed moments. Its covariance is
the indicated Riesz kernel with the positive normalization constant.
No claim about convergence of the dilated higher moments before
extracting this subsequence is needed.

## Checking the alternatives

When \(\alpha=0\), apply the [Coulomb rigidity
lemma](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#coulomb-covariance-forces-a-gaussian-ising-tangent).
When \(0<\alpha<2\), the exact power \(1+\alpha\) is strictly between
1 and 3 and gives a summable radial envelope at infinity. Thus the
[extended point-insertion
lemma](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#the-point-insertion-lemma-permits-ultraviolet-exponents-below-three)
applies to this Ising tangent and gives Euclidean invariance of the
whole moment hierarchy, using the Ising pairing and polynomial
reflection-positivity inputs. Clustering is the compact-test
consequence of Ising association and two-point decay from the
[compactness construction](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/compactness-route.md).
A nonnegative, nonzero probe strictly at positive times has positive
one-field OS norm by the strict positivity of the Riesz kernel.

For the joint-test OS II growth, not just a bound on elementary tensor
tests, fix \(s=6\), \(w(x)=(1+|x|^2)^{-s/2}\). For any joint Schwartz
test \(f\) of arity \(n\),
\[
 |f(x_1,\ldots,x_n)|\le \|f\|_{ns}\prod_{i=1}^n w(x_i),
\]
where \(\|f\|_{ns}\) is the comparator growth seminorm. Its
zeroth-derivative term suffices because
\(\prod_i(1+|x_i|^2)\le(1+\sum_i |x_i|^2)^n\).
Under Wick domination each pairing then costs only
\((\iint w(x)C(x-y)w(y)\,dx\,dy)^{n/2}\) and there are
\((n-1)!!\) pairings for even \(n\). The integral is finite by
\(\alpha<2\) at coincidences and \(w\in L^1\) at infinity. Odd moments
vanish. This gives the required single linear seminorm rate and
factorial bound for all joint tests, hence also for tests flat on the
coincidence diagonals.

Since the entire covariance is a function and pairing products in
disjoint variables are locally integrable, Wick domination excludes
any fourth-moment mass on diagonals. If B does not hold on this tangent,
the fourth cumulant vanishes off the diagonals, by testing with
products of disjoint compact probes covering that open set. Hence it
vanishes everywhere as a distribution. The [Ising all-order Wick-defect
inequality, equation (33)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)
forces all even moments to equal their pairings. Together with
spin-flip symmetry and moment determinacy this is the Gaussian law.
If instead a separated fourth cumulant is nonzero, the same tangent
already supplies all the OS requirements above and gives B.

On the Gaussian outcome the full field has the power-law dilation
covariance at \(\Delta=(1+\alpha)/2\). Each distinct-point Wick term
transforms under inversion and similarities by one conformal factor at
each insertion, so D and E both follow. In the non-Gaussian outcome
there is no inference of higher-point scale or conformal covariance
from the homogeneous two-point kernel.

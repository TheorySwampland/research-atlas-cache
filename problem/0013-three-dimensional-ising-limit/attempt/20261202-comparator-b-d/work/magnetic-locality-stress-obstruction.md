# Locality of the magnetic quadratic kernel forces finite stress matching

**Result.** On an infinite-mass Gaussian SQ tangent, the finite-jet
[stress obstruction](finite-jet-stress-obstruction.md) also covers
every jointly stationary, square-integrable stress candidate that is
measurable from the magnetization in arbitrarily small neighborhoods
of its smearing support. No bound on the degree of the candidate as a
function of the field, or bound on the derivative order of the
approximants, is assumed. More generally Euclidean square integrability
of the stress itself is unnecessary if its mixed, magnetically
deconvolved two-source kernel is a local tempered distribution. This
leaves a concrete locality condition to test on the actual Ising
joint limit; the condition does not follow from microscopic locality.

## 1. Recover the quadratic kernel without a polynomial ansatz

Let the magnetic field be the contact-free Gaussian field with the
positive Yukawa covariance from the preceding obstruction. Write
\(F(|p|^2)=\widehat K(p)\). The Gaussian one-field Hilbert space
\(\mathscr H\) is the completion of real Schwartz functions under
\(\langle f,g\rangle_K=\int\overline{\widehat f}\widehat g\,F\,dp\).
Let \(\mathscr H_U\) be the closed subspace from smooth probes
compactly supported in an open \(U\).

For a tensor component \(T_{ij}(h)\) with
\(T_{ij}:\mathcal S\to L^2\) continuous, take its orthogonal
projection onto the second chaos of \(\Phi\), on the full probability
space if there are extra variables. Write this projection
\(I_2(q_{ij}(h))\), with \(q_{ij}(h)\in\mathscr H^{\odot2}\) and
\(\mathbb E I_2(q)I_2(v)=2\langle q,v\rangle\). Thus
\[
 \operatorname{Cov}(T_{ij}(h),\Phi(f)\Phi(g))
   =2\langle q_{ij}(h),f\odot g\rangle_{K\otimes K}.                 \tag{1}
\]
Higher chaoses and extra independent noise cannot help this
particular Ward test.

A nonzero finite mass interval has positive measure, whence
\(F(|p|^2)\ge c/(1+|p|^2)\). Therefore \(\mathscr H^{\odot2}\)
embeds continuously and injectively in tempered distributions on the
two spatial variables, with the explicit control
\[
 \int\frac{|\widehat q(p,q')|^2}
              {(1+|p|^2)(1+|q'|^2)}\,dp\,dq'
       \le C\|q\|_{\mathscr H^{\otimes2}}^2.                         \tag{2}
\]
The left side is a weighted Fourier norm, not a new physical
normalization. In particular limits of quadratic kernels formed
with probes in \(U\) have distributional support in
\(\overline U\times\overline U\).

If \(T_{ij}(h)\) is measurable with respect to \(\Phi|_U\),
then its second-chaos kernel is in \(\mathscr H_U^{\odot2}\).
To see this, decompose the Gaussian Hilbert space into
\(\mathscr H_U\oplus\mathscr H_U^\perp\); the two generated
Gaussian families are independent. Conditioning a Wick product
onto \(\Phi|_U\) projects both legs onto \(\mathscr H_U\).
The same conclusion about the second chaos suffices by itself;
it does not require measurability of the other components of \(T\).
If the property holds for every neighborhood \(U\) of
\(\operatorname{supp}h\), the support of \(q_{ij}(h)\) is contained
in \((\operatorname{supp}h)^2\).

## 2. Stationarity and support in each magnetic leg

The Schwartz kernel theorem makes \(h\mapsto q_{ij}(h)\) a
tempered distribution in \((x;y,z)\), where \(x\) is the tensor
insertion. Its support lies on \(x=y=z\): any triplet outside
that set has a product neighborhood in which at least one
magnetic variable is outside the closure of the \(x\) neighborhood,
and the support conclusion for all \(h\) there makes the
distribution zero in that product neighborhood.

Joint translation covariance makes the distribution in
\((x,u=y-x,v=z-x)\) invariant under translation in \(x\). It
therefore equals \(dx\otimes Q_{ij}(u,v)\). For example testing
with separated factors, every \(x\)-derivative of the distribution
is zero, so the \(x\) pairing depends only on the integral of
the \(x\) test. The distribution \(Q_{ij}\) is supported at a
single point, so it is a finite sum of derivatives of the delta
function there. This follows from finite distribution order on
a compact neighborhood of the point and Taylor subtraction
through that order. In particular **no sum of increasing local
derivative orders can evade the finite-jet hypothesis while
remaining a distribution with this joint support**.

Equivalently one can begin with a symmetric deconvolved tempered
kernel for the actual mixed response, without assuming the existence
of a Euclidean \(L^2\) tensor random variable. Require its support
to be on \(x=y=z\), translation invariance, and that undoing the
two inverse covariance operators recovers the response at
separated insertions. Undoing them on the finite delta derivatives
then gives a finite polynomial in derivatives of \(K(x-y)K(x-z)\).
This is exactly the separated form of (1) in the preceding
[finite-jet result](finite-jet-stress-obstruction.md). Its
distributional conservation implies zero flux against a collar
translation test, including with arbitrary contact additions that
vanish on the collar. The normalized Ward value on that test is
nonzero. No tracelessness, scale covariance, or conformal
operator spectrum was used.

## 3. What this tests in the original critical model

Fix an actual SQ subsequence with no Coulomb tangent and an
admissible magnetic limit in the comparator sense. The real SQ
spectral bounds in the [finite-jet result](finite-jet-stress-obstruction.md)
then give infinite Yukawa support if that magnetic law is Gaussian.
Consequently a nonzero normalized translation Ward response of a
joint local tensor **and** the diagonal support of its deconvolved
quadratic magnetic kernel would exclude the Gaussian alternative.
With the original SQ moment bounds and separated-defect criterion,
a non-Gaussian law on that same subsequence would give B. The
statement is conditional; neither the necessary Ward limit nor the
kernel support is proved for the microscopic candidate.

A useful diagnostic is to amputate **both** separated magnetic legs
rather than guess a finite magnetic differential expression. One
sufficient support test for a genuine deconvolved response \(q\) is
\[
 \langle q_{ij}(h),f\otimes g\rangle=0
 \quad\text{if either }\operatorname{supp}f\text{ or }
       \operatorname{supp}g\text{ is disjoint from }\operatorname{supp}h.
                                                                  \tag{3}
\]
This tests the *deconvolved* kernel; equivalently it tests the raw
mixed response against inverse-covariance probes when those tests
and the contact prescription are justified. The raw mixed response
itself certainly need not vanish outside \(\operatorname{supp}h\).
An actual mild route to (3) would be distributional convergence,
for each \(h\), of kernels supported in shrinking macroscopic
neighborhoods of \(\operatorname{supp}h\) in both legs. There is
no constraint on the microscopic polynomial degree or jet width
except for that shrinking support and convergence. Conversely a
contact renormalization may not be chosen on the basis of (3)
unless it leaves the fixed separated collar data unchanged.

For the axial/plaquette tensor in the cache, the microscopic
formula indeed uses local spins, but the limit of such observables
need not be a measurable function of the limiting \(\Phi|_U\).
Microscopic information lost by the magnetic limit can survive
jointly in a stress candidate; conditioning on it or integrating it
out can give an extended kernel. A bare lattice support check, a
norm bound on a renormalized stress, or the vanishing of the bare
Wick contribution is not a proof of (3). This is why conservation
and localization of the *amputated* mixed response must be checked
separately from the
[complete-source collar cancellation](https://github.com/TheorySwampland/ising-model-cache/blob/8c9114efc22798ec06b00f92844666e56538d376/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/complete-source-stress-collars.md).
A relatively local density with singular mass-diagonal weights,
as in [Dütsch–Rehren, §3](https://arxiv.org/abs/math-ph/0209035),
is not covered by mere Euclidean magnetic locality here; their
divergent density fluctuations cannot be taken as the \(L^2\)
hypothesis. The distributional version above requires the
actual double-diagonal support, not relative commutativity.

## 4. Consistency check on the square-integrable formulation

The \(L^2\) version is deliberately stronger than a local OS/Wightman
stress field. For example its Fourier norm (2) even excludes a
smeared free massless stress in three dimensions made of local
quadratics with two relative derivatives. For a point-local kernel
the Fourier expression is
\(\widehat h(p+q')\,P(p,q')\). Fix total momentum \(k=p+q'\).
If the polynomial \(P(p,k-p)\) has positive degree \(m\) in \(p\)
on a nonempty open set of \(k\), it grows as \(|p|^m\) in an open
cone and (2) requires the convergence of
\(\int^\infty r^{2m-2}\,dr\), which fails for every \(m\ge1\).
Thus the \(L^2\) formulation in three dimensions only allows
total derivatives of the local Wick square in the quadratic
channel (they might still fail the stronger covariance norm in
a rougher model). This is an ultraviolet check on the hypotheses,
not a no-stress result for a free massless scalar with the usual
OS/Wightman meaning. For the Ising application the distributional
support test is the pertinent statement.

## 5. The exact tail demanded by the full Ward identity

There is an independent Fourier check if the joint response \(R\)
has the fully fixed translation contacts, not just a collar value.
Choose the sign convention
\[
 \sum_i\partial_{x_i}R_{ij}(x;y,z)
   =\delta(x-y)\partial_{y_j}K(y-z)
    +\delta(x-z)\partial_{z_j}K(z-y).
\]
Take Fourier transforms in the relative variables \(u=y-x,v=z-x\)
with \(e^{-i(pu+qv)}\). Define the amputated response \(\widehat A\)
by dividing \(\widehat R\) by \(F(|p|^2)F(|q|^2)\) on the open region
\(p,q\ne0\), where these factors are smooth and positive. Then
\[
 \sum_i(p_i+q_i)\widehat A_{ij}(p,q)
    = q_j\ell(p)+p_j\ell(q),\qquad
 \ell(p)=1/F(|p|^2).                                               \tag{4}
\]
Indeed the derivative in \(x\) at fixed \(y,z\) has multiplier
\(-i(p_i+q_i)\), and the two contact terms transform into
\(-iq_j F(|q|^2)\) and \(-ip_j F(|p|^2)\).
No contact division at zero momentum was used.

For an infinite mass support, \(\ell\) is not polynomial: otherwise
\(F\) would be rational and Stieltjes inversion would give finite
support. The right side of (4) cannot even agree with a polynomial
on \(p,q\ne0\), as one sees by fixing a \(q\) with \(q_j\ne0\) and
varying \(p\). The natural tempered extension of the right side is
well defined since \(0\le\ell(p)\le C(1+|p|^2)\). In position space,
up to the common Fourier factor \(i\), it is the sum of
\(\ell^\vee(u)\partial_j\delta(v)\) and
\(\partial_j\delta(u)\ell^\vee(v)\). Thus with the fully fixed
translation contacts the demanded precision-kernel tail is in one
magnetic leg at a time, not a failure of the unamputated correlator
to have compact support. The spectral formula (4) is the assertion
independent of extensions at \(p=0\) or \(q=0\). Contact conventions
different from this full Ward identity must not be used to infer
this precise formula, whereas the separated collar contradiction
in Section 2 did not need the full contact identity.

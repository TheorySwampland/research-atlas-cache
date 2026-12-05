# No finite magnetic jet can carry the stress Ward charge on an infinite-mass Gaussian tangent

The [two-derivative calculation](two-derivative-stress-obstruction.md)
has an arbitrary-finite-order extension when the Yukawa mass measure
has **infinite support**. This includes every original SQ covariance
when the Coulomb tangent is absent. No rotation, scale or conformal
covariance of the candidate tensor is needed for the obstruction.
Moreover, for each fixed derivative cutoff a finite, common family of
separated conservation tests quantitatively controls its Ward flux
over the whole actual SQ limit family. This is about matching by
finitely many magnetic derivatives, not existence of stress tensors
in an enlarged operator algebra.

## Derivatives of the covariance are linearly independent away from zero

Let
\[
 K(x)=\int_{[0,\infty)} \frac{e^{-m|x|}}{4\pi|x|}\eta(dm),\qquad
 F(w)=\int_{[0,\infty)}\frac{\eta(dm)}{w+m^2},
 \qquad \int(1+m^2)^{-1}\eta(dm)<\infty .
\]
Take the locally integrable, contact-free \(K\). This integrability
also follows here by integrating Yukawa kernels against a positive
radial Schwartz majorant and applying the displayed mass bound.
With the same Fourier convention for every mass, \(\widehat K(p)=
F(|p|^2)\) off \(p=0\). For example truncate the mass integral,
use the screened Green function Fourier transform, and pass to
Schwartz tests. Near \(p=0\) the low-mass denominators are bounded
by \(|p|^{-2}\), locally integrable; at high mass the displayed
integral controls each test.

If a constant-coefficient differential polynomial \(P(\partial)\)
annihilates \(K\) off \(0\), its distribution is supported at one
point, hence a finite linear combination of delta derivatives.
Therefore
\[
 P(ip)\,F(|p|^2)=Q(p)\qquad(p\ne0)
\]
for a polynomial \(Q\). If \(P\ne0\), choose a unit vector \(e\)
for which \(P(ite)\) is not the zero polynomial. On this line
\(F(t^2)=Q(te)/P(ite)\) away from finitely many points.
The rational function is even (test both signs of \(t\) and
use the polynomial identity), hence is rational in \(t^2\).
It follows by holomorphic uniqueness that the Stieltjes function
\(F(w)\) is rational.

For completeness such a rational \(F\) forces finite mass support.
The pushforward \(\nu\) of \(\eta\) by \(m\mapsto m^2\) obeys
\(\int(1+s)^{-1}\nu(ds)<\infty\).
On a compact interval of the negative real axis avoiding the
finitely many rational poles, \(F\) extends analytically and its
boundary value is real, since \(F\) is real on the positive axis.
For a smooth compact test on the opposite positive interval use
\[
 -\frac1\pi\Im F(-s+i\epsilon)
 = \int \frac{\epsilon}{\pi((u-s)^2+\epsilon^2)}\,\nu(du).
\]
On a bounded range of \(u\) the Poisson kernel is an approximate
identity, and for the complementary large \(u\) the tested
contribution is bounded by \(O(\epsilon)\int(1+u)^{-1}\nu(du)\).
The measure on the interval is thus zero. This excludes everything
except the finitely many inverted poles and possibly \(0\).
Hence for infinite support the original \(P\) must be zero.
Equivalently every finite list of distinct Cartesian derivatives
of \(K\) is linearly independent as functions on the punctured
space. They are real-analytic there, so independence holds
even on any nonempty open subset of that space.

## A finite jet and its separated Ward flux

For a Gaussian magnetic field, the separated two-magnetic-source
response of a finite sum of local Wick monomials in magnetic
derivatives is entirely its quadratic sector. All such tensor
components have the form
\[
 T_{ij}(x;y,z)=Q_{ij}(\partial_u,\partial_v)
                     [K(u)K(v)],\qquad u=x-y,\quad v=x-z,
 \tag{1}
\]
for fixed polynomials; every exchange of the two sources can
be absorbed in \(Q_{ij}\). The translation divergence polynomial is
\[
 H_j(s,t)=\sum_i(s_i+t_i)Q_{ij}(s,t).
\]
Separated conservation says \(H_j(\partial_u,\partial_v)[K(u)K(v)]=0\)
for \(u,v\ne0,\ u\ne v\). By continuity on the independent punctured
factors this also holds when \(u=v\ne0\). For each \(v\) the
one-variable independence forces all coefficients of the
\(\partial_u^\alpha K(u)\)'s to vanish. Applying independence in
\(v\) to each of them gives \(H_j\equiv0\).
This is an identity of polynomials, not an equation of motion of
the generalized free field.

For fixed \(y\ne z\), \(K(x-y)K(x-z)\) is locally integrable:
only one factor is singular at each point. The expression (1)
can also be defined by distributional derivatives of a product
of two separately translated covariances. In a neighborhood of
either point the other factor is smooth, so distributing the
derivatives onto the appropriate singular factor is unambiguous.
Distributional differentiation satisfies the same Leibniz rule
there and away from the two points. Therefore \(H_j\equiv0\)
makes this extension divergence-free everywhere. Fix a compact
vector test \(w\) constant near \(y\), zero near \(z\), and with
\(w(y)\cdot\nabla_y K(y-z)\ne0\). The extension has zero stress
pairing against \(\partial_iw_j\). Every contact-supported
alternative extension also has zero pairing. A genuine normalized
translation Ward identity has nonzero right side
\(\pm w(y)\cdot\nabla_y K(y-z)\). This contradiction proves the
obstruction. Replace \(y,z\) by small disjoint smooth source balls,
chosen within the regions where \(w\) is constant, to get ordinary
fixed separated probe tests.

Infinite support is necessary for this finite-jet claim.
For finitely many distinct masses \(m_l\) with weights \(w_l>0\),
polynomials satisfying \(L_l(m_j^2)=\mathbf1_{j=l}\)
isolate \(L_l(\Delta)K=w_l e^{-m_l r}/(4\pi r)\) away
from coincidence. In the separated mixed kernel, the sum of
the standard massive free stress bilinears in these projected
fields, weighted by \(1/w_l\), gives the correct charge.
The original two-derivative argument could already exclude
multiple masses at that particular degree, while arbitrary
finite order distinguishes finite from infinite support.

## A fixed finite family of conservation tests on the SQ branch

Fix the finite degree bound \(N\) for \(Q_{ij}\) and a nonempty
open set of separated triplets in a bounded region. At every
contact-free infinite-support \(K\), evaluation of the
\(H_j\) responses on this open set detects every nonzero
coefficient vector of \(H\), by the analytic independence
proved above on a product neighborhood.
For a compact family of such covariances, finitely many
separated evaluations can bound the Euclidean coefficient norm
of \(H\) with a common constant. Indeed, for each pair
\((K,H)\) in the product of the compact covariance family with
the unit sphere of coefficient vectors there is a nonzero
evaluation. Continuity and compactness give a finite subcover,
and a positive lower bound for the maximum of the absolute
selected evaluations. Point evaluations may instead be
replaced by sufficiently small fixed smooth probes on those
same separated neighborhoods. The relevant continuity is
local convergence of finitely many derivatives of \(K\).

This applies to the actual SQ covariance family: the
[real critical spectral bounds](nonlinear-plane-rank.md) ensure
infinite support if there is no Coulomb tangent, and bound the
high-mass cumulative measure by \(CM^{1/2}\). Compactness in the
kernel topology comes from actual SQ extraction. Convergence of
every fixed finite derivative off zero follows from the uniform
bounds on differentiating \(\int e^{-rm}\eta(dm)\) on compact
positive radii and compactness followed by uniqueness of the
derivative limit (or directly by Laplace normal-family bounds).
Thus both the finite probes and the positive lower bound can
be chosen across all actual limit kernels.

For any fixed separated Ward collar, the flux functional on
\(Q\) vanishes on the kernel of the linear map \(Q\mapsto H\)
by the preceding distributional argument. It therefore factors
through the finite-dimensional image of that map. Choose a
fixed linear right inverse there; continuity of the collar
kernel gives a uniform bound on its norm over the compact SQ
family. Combining, the absolute flux of any such finite-jet
matching is bounded by a common constant times the maximum
separated conservation defect on the above finite probe family.
This includes radius-dependent coefficient vectors of arbitrary
size, at this fixed jet cutoff, whenever the matching error
in those responses and in the desired flux tends to zero.

The original lattice task is now sharper: a successful
two-source translation Ward response on a Gaussian non-Coulomb
SQ branch cannot be reproduced by any fixed-degree magnetic
jet even with growing coefficients and with local endpoint
counterterms. A nonvanishing actual signed root response is
still unproved. The argument provides neither the uniform
fusion estimate needed to conclude B nor a prohibition on
nonpolynomial mass-resolved expressions (such as the singular
density in [Dütsch–Rehren](https://arxiv.org/abs/math-ph/0209035)).

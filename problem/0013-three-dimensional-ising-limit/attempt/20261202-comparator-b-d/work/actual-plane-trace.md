# Select an actual critical tangent with a microscopic plane trace

The plane-trace premise of the boundary Markov route can be met on
one actual critical sequence, without assuming a critical exponent,
a pure-power limit, or Gaussianity. At the chosen scales the bulk
field and the properly normalized spins on a microscopic coordinate
plane converge jointly in all mixed moments to the bulk field and
its ordinary \(L^2\) trace. If a Coulomb tangent is absent, this
particular tangent has infinitely many Yukawa masses. If it is
Gaussian, its two half-spaces are not conditionally independent
given the trace. The remaining step for B on this route is to
show that the **full microscopic** separating plane has no such
surviving extra prediction power in the Gaussian alternative.

## Select scales with an actual ultraviolet envelope

Write \(\chi_R=\sum_{|x|_\infty\le R}G(x)\) for the susceptibility at
the exact critical coupling. There is a sequence of integer \(R\to
\infty\) on which, for all integers \(1\le r\le R\),
\[
 \chi_r/\chi_R\le C(r/R)^{3/2},\qquad
 \chi_R\ge cR^{3/2}.
 \tag{1}
\]
To see this, let \(q_R=\chi_R/R^{3/2}\). If it is unbounded, take
its successive record scales. If it is bounded, the exact-model
axial inequality and MMS comparison give \(q_R\ge c>0\) eventually;
see [the finite-limsup proof](nonsummable-tangent.md#keeping-the-critical-susceptibility-amplitude-on-the-same-sequence).
Then (1) follows on every sufficiently large scale. The bounded
case argument uses only the existing critical axial inequality,
not a two-sided power-law premise for the model.

Normalize the lattice field by \(A_R=(R^3\chi_R)^{1/2}\) on
unnormalized bulk sums. Let \(g_R(x)=R^3G(x)/\chi_R\).
By MMS and (1), at \(|x|_\infty\le R\),
\[
 g_R(x)\le C\left(\frac{1+|x|_\infty}{R}\right)^{-3/2}.
 \tag{2}
\]
For \(x=0\), use \(G(0)=1\) and the second part of (1).
In particular the covariance limit has no contact mass: the
scaled mass of a cube of radius \(r\) about zero is \(O(r^{3/2})\).
The [arbitrary tangent covariance theorem](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md)
and its [separated lattice hierarchy](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)
apply after extracting a compactness subsequence. Its covariance
is a nonzero radial Yukawa kernel \(K\), with \(K(r)\le C r^{-3/2}\)
at \(r\le1\). On any fixed macroscopic annulus the rescaled lattice
two-point functions converge locally uniformly to \(K\).
If Coulomb occurs the D/E alternative is already achieved.
Otherwise all tangents are Euclidean by the repository's
[contact rotation theorem](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/contact-rotation-extension.md).
The chosen contact-free tangent has positive reflected one-field
norm by positivity of its Yukawa kernel. The moment bounds,
clustering and joint-test OS II estimate follow as in
[the spectral dichotomy](spectral-tail-dichotomy.md#checking-the-alternatives):
the only required covariance integrability there is local
integrability and boundedness at infinity.

## Trace convergence, including all mixed moments

For \(h\in C_c^\infty(\mathbb R^2)\) put
\[
 T_R(h)=\frac R{A_R}\sum_{z\in\mathbb Z^2}h(z/R)\sigma_{(0,z)} .
\]
In the two-point expectation of two such traces the displacement
kernel is \(g_R\), with \(R^{-2}\) per tangential variable.
Its contribution per fixed anchor from
\(|z-w|_\infty\le\delta R\) has bound
\[
 R^{-2}\sum_{|u|_\infty\le\delta R}
     C\left(\frac{1+|u|_\infty}{R}\right)^{-3/2}
 \le C'(\delta+R^{-1})^{1/2}.
 \tag{3}
\]
The same bound, with the same constants, holds if the two planes
are separated by any normal offset whose size is at most \(R/2\):
the displacement's sup norm is at least the tangential displacement;
for larger offsets the near-coincidence term is absent. Away
from the diagonal use local uniform covariance convergence and
Riemann sums. This proves convergence of trace-trace covariances
to restriction of \(K\) and of bulk-trace covariances to the mixed
restriction. The latter mixed Riemann sum can also be viewed as
averaging the parallel-plane bound over the normal variable of
the bulk test.

Choose a nonnegative smooth normal approximate identity
\(\rho_\epsilon\) supported in \(|t|\le\epsilon\).
Let \(J_R(\epsilon,h)\) be the usual normalized bulk smear against
\(\rho_\epsilon(t)h(z)\). The same covariance passage shows
\[
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
 \mathbb E|T_R(h)-J_R(\epsilon,h)|^2=0 .
 \tag{4}
\]
Indeed the limiting three terms are integrations of the same
continuous-in-normal-offset tangentially tested covariance;
its continuity at zero follows from (3) and dominated convergence
off the diagonal. Riemann sums of \(\rho_\epsilon\) have limit
one at each fixed \(\epsilon\); no limit of (4) with \(\epsilon\)
depending on \(R\) is needed. In the bulk tangent the same
argument constructs the \(L^2\) limit \(T(h)\) of the mollified
plane smears.

For signed \(h\), each smear has uniform even moments on the
large mesh sequence by Ising pairing bounds with \(|h|\), and
the same holds for the mollified smear as \(\epsilon\downarrow0\)
in the iterated limit, since its absolute-test variance stays
bounded. Higher moments of the difference are bounded by the
two summands' higher moments. Interpolation with (4) gives
convergence of the difference in every fixed \(L^p\) in the same
iterated limit. A telescoping product and Hölder now give joint
mixed-moment convergence of any finite family of \(T_R\)'s
and ordinary bulk smears to \((T,\Phi)\). This also identifies
joint finite-dimensional laws by the moment bounds, or directly
by (4) and approximation. No microscopic trace assumed in
advance is used to get the bulk field.

## What the trace can and cannot screen

Absent a Coulomb tangent, the selected contact-free covariance's
Yukawa measure \(\eta\) has infinitely many support masses, as in
[the boundary-rank argument](reflected-boundary-rank.md). The
new envelope gives \(F(r)=4\pi rK(r)\le Cr^{-1/2}\) at small
\(r\); hence \(\eta([0,M])\le eF(1/M)\le C'M^{1/2}\) for large
\(M\). At a fixed nonzero tangential momentum of length \(q\),
\[
 \nu_q(dm)=\frac{\eta(dm)}{2\sqrt{q^2+m^2}}
\]
is therefore positive and finite, by dyadic summation at
infinite mass and local finiteness at small mass. If the tangent
is Gaussian then its boundary trace and bulk fields are jointly
Gaussian by (4). At this momentum the trace regression leaves
for reflected time heights \(t,u>0\) the covariance
\[
 \nu_q([0,\infty))\operatorname{Cov}_{\nu_q/\nu_q([0,\infty))}
      \!\left(e^{-t\sqrt{q^2+m^2}},e^{-u\sqrt{q^2+m^2}}\right)>0 .
\]
Both functions are strictly monotone in mass, and two disjoint
positive-mass intervals are enough for strictness. This is the
[trace screening calculation](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md#riesz-field-fails-trace-screening)
with an arbitrary actual multi-mass tangent instead of a pure
Riesz power. For example take a real transverse test with Fourier
support in a compact set away from zero, a nonzero nonnegative
time profile, and reflect it. The same expression is strictly
positive after smearing. One can use compact spatial probes as
well: compact approximations converge in the bulk \(L^2\) norm,
and orthogonal projection onto the trace sigma-field is a
contraction in that norm.

In the non-Gaussian alternative the same actual contact-free OS
tangent supplies B by the all-order Wick-defect inequality, as in
[the spectral dichotomy](spectral-tail-dichotomy.md#checking-the-alternatives).
On the Gaussian alternative this proves failure of screening only
by the limiting trace. Lattice Gibbs locality refers to all
microscopic plane spins. Neither the ultraviolet estimate (2)
nor joint trace convergence (4) bounds the error of projecting
the full lattice conditional mean onto bounded-degree polynomials
in finitely many coarse plane observations. That uniform
approximation, not plane-trace existence, is now the gap on
this selected sequence.

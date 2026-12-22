# A two-source Ward obstruction for local quadratic stress matching

**Result.** On any contact-free Gaussian Yukawa mixture in three
dimensions with at least two support masses, the parity-even
rotationally covariant local quadratic tensor with at most two
derivatives can be conserved in its separated two-magnetic-source
response only if that response is a scalar improvement. Its flux
then cannot generate translations. No pure-power limit or conformal
Ward identity is assumed. The test applies to a proposed matching of
the actual Ising stress, not to all possible tensors in a Gaussian
theory; a nonpolynomial bilinear in independent spectral-mass modes
is not in this class.

## The classification at separated points

Suppose the magnetic field \(\varphi\) has Gaussian law and
\[
 K(x)=K(r)=\frac{1}{4\pi r}\int_{[0,\infty)}e^{-rm}\eta(dm),
 \qquad r=|x|>0,
\]
where \(\eta\ne0\) is positive and the integral is finite for every
\(r>0\). Write \(D(r)=\Delta K(r)\) off the origin, where in three
dimensions
\[
 D(r)=\frac{1}{4\pi r}\int m^2e^{-rm}\eta(dm).
\]
All derivatives below exist off the origin by exponential
domination; \(K'(r)<0\).
Modulo terms with zero separated response to two \(\varphi\)'s,
the proposed matching class is
\[
 T_{ij}=a:\partial_i\varphi\,\partial_j\varphi:
 +b\delta_{ij}:|\nabla\varphi|^2:
 +c:\varphi\partial_i\partial_j\varphi:
 +d\delta_{ij}:\varphi\Delta\varphi:
 +e\delta_{ij}:\varphi^2: .
 \tag{1}
\]
This is the full symmetric \(O(3)\)-covariant scalar bilinear basis
with at most two derivatives, allowing derivatives on either
constituent. Equation (1) can be read as an assertion only about
the separated \(T\varphi\varphi\) kernel: no existence of each
coincident Wick product as an operator is needed.

Set \(A=a+d,\ B=c+d,\ C=(a+c)/2+b,\ E=e\). The formal divergence,
evaluated away from the two magnetic points, is
\[
 A:\Delta\varphi\,\partial_j\varphi:
 +B:\varphi\partial_j\Delta\varphi:
 +C\,\partial_j:|\nabla\varphi|^2:
 +E\,\partial_j:\varphi^2: .
\]
Let \(u=x-y,\ v=x-z\) be the two displacement vectors, with lengths
\(r,s>0\) and \(u\ne v\). Wick contraction gives the first and
second pairs \(A(D(u)\nabla K(v)+D(v)\nabla K(u))\) and
\(B(K(u)\nabla D(v)+K(v)\nabla D(u))\), and the last pair
\(2E(K(u)\nabla K(v)+K(v)\nabla K(u))\).
The gradient-square divergence contributes
\[
 2C\bigl[ \operatorname{Hess}K(u)\nabla K(v)
           +\operatorname{Hess}K(v)\nabla K(u)\bigr].
\]
For nonparallel \(u,v\), expand in the independent unit vectors
\(\hat u,\hat v\) and vary their angle at fixed \(r,s\).
The coefficient of \(\hat u\) is affine in the cosine, with
linear coefficient \(2C\,[K''(r)-K'(r)/r]K'(s)\).
Every positive Yukawa mixture has \(K''(r)>0\) and \(K'(s)<0\).
Thus zero separated divergence gives \(C=0\). Its remaining
\(\hat u\) coefficient, divided by \(K(s)K'(r)\), gives
\[
 A\,\frac{D(s)}{K(s)}
 +B\,\frac{D'(r)}{K'(r)}+2E=0
 \qquad(r,s>0). \tag{2}
\]

With more than one support mass both ratios in (2) are strictly
decreasing functions of their radius. The first is the mean
of \(m^2\) under weight \(e^{-sm}\), with derivative
\(-\operatorname{Cov}(m^2,m)\). The second is the mean of \(m^2\)
under weight \((1+rm)e^{-rm}\), with derivative
\(-r\operatorname{Cov}(m^2,m^2/(1+rm))\).
Each covariance is strictly positive: the two functions of
\(m\) are strictly increasing on the nonnegative axis, and the
measure is not concentrated at one point. Vary \(r,s\) independently
in (2); it follows that \(A=B=E=0\). The remaining tensor
coefficients satisfy \(d=-a,\ c=a,\ b=-a\), giving exactly
\[
 \frac a2(\partial_i\partial_j-\delta_{ij}\Delta):\varphi^2: . \tag{3}
\]
For a single mass \(m_0\) both ratios instead equal \(m_0^2\).
The argument correctly leaves the standard massive free
tensor, including the massless Coulomb case.

## Why contact counterterms do not supply the missing charge

Take distinct points \(y,z\) and a compact vector test \(w\) equal
to a nonzero constant \(v_0\) near \(y\) and zero near \(z\),
with derivative supported away from both. Choose \(v_0\) such that
\(v_0\cdot\nabla_y K(y-z)\ne0\). The normalized translation Ward
identity pairs \(T_{ij}\) against \(\partial_i w_j\); its prescribed
right side, up to a global sign convention, is the nonzero derivative
just written. This uses only stress insertions separated from both
sources. Equivalently it is the stress flux through a collar around
one source.

For each \(y\ne z\), the Wick-square mixed kernel is
\(2K(x-y)K(x-z)\), locally integrable in \(x\) in the contact-free
SQ envelope (and also for any locally integrable Yukawa covariance
with smooth separated values). Define (3) by distributional
derivatives of that kernel. Its divergence is identically zero,
by commutation of distributional derivatives. Its pairing with
\(\partial_i w_j\) is therefore zero. Any alternative extension
at the two contact points differs by distributions supported
there; they annihilate this test since it is identically zero on
neighborhoods of both points. Hence finite counterterms at the
magnetic contact points cannot turn the improvement into a
translation generator. The same result for ordinary separated
smooth sources follows by mollifying \(y,z\) in disjoint small
balls where \(w\) has its two constant values.

## Interface with the original nearest-neighbor Ising response

On an actual SQ covariance limit, if the Coulomb tangent is absent,
the [critical spectral comparison](nonlinear-plane-rank.md#a-fixed-set-of-positive-probes)
already rules out finitely many support masses. Thus if this same
magnetic law is Gaussian, stress matching of the form (1) cannot
close even the two-source translation Ward test. This result
does not require a conformal transformation of \(T\), or a
scale-invariant Gaussian law.

For the actual axial/plaquette stress, the cache's
[two-source current decomposition](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/two-source-current-stress.md)
already separates a Wick-gradient term of size
\(O(\chi_R/R^2)\) from a signed connected root-difference response.
Take the one-bump susceptibility units \(b_R^2\asymp(R^3\chi_R)^{-1}\)
so its bounded-variance premise holds. Absence of Coulomb gives
an eventual relative exponent strictly below two by
[the exact critical endpoint criterion](https://github.com/TheorySwampland/ising-model/blob/630af4621a963fd27f70395b9d32efe4236cde1f/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md#strict-upper-growth-is-exactly-the-absence-of-a-coulomb-tangent).
The unamplified raw Wick term therefore tends to zero, without
inserting a critical exponent. The test with separated
\(\partial w\) removes literal magnetic endpoint collisions.
A Ward-normalized response for the raw tensor on this branch must
then come from the signed root-difference term; for renormalized
tensors any added nontrivial projection must be accounted for.
An improvement alone never pays it.

This identifies a finite operator-matching class to rule out,
not a completed Ising Ward identity or a B witness. In particular
the stress pair has microscopic separation despite the stress
collar being separated from the magnetic probes. The existing
vanishing of a fourth cumulant at four fixed separated magnetic
points cannot be passed through that fusion. To use the stress
route for B still requires either a Ward matching outside the
obstructed Gaussian class plus a rigidity estimate, or an
actual uniform-in-fusion estimate transferring the signed
response to a fixed positive separation ratio.

For context, [Dütsch–Rehren](https://arxiv.org/abs/math-ph/0209035)
construct a singular generalized-free stress density using
independent spectral-mass modes. The calculation here neither
assumes nor excludes such singular densities; it classifies (1)
with a translation-charge test on a general Yukawa covariance.

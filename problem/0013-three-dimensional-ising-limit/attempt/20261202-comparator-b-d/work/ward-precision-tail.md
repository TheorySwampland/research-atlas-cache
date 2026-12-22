# A fixed signed precision tail required by translation Ward

**Result.** If the true critical model has no Coulomb tangent,
the inverse of every original SQ covariance has a strictly
negative off-origin kernel, with a common nonzero lower bound
in absolute value on each prescribed annulus. This is quantitative:
two fixed positive mass windows already pay a compact band of
jump masses of the inverse covariance. With the normalized
translation contacts, this gives a single signed test, common to
all those tangents, that the divergence of the amputated stress
response must pass. It does not construct the stress response.

## Two original magnetic mass windows give strict inverse curvature

Write the radial Yukawa covariance and precision symbol as
\[
 \widehat K(p)=F(|p|^2),\qquad
 F(w)=\int\frac{\eta(dm)}{w+m^2},\qquad L(w)=\frac1{F(w)} .
\]
Use the [real SQ spectral bounds](nonlinear-plane-rank.md#inputs-and-uniform-spectral-windows).
On the no-Coulomb branch they give two disjoint bounded
positive-mass intervals \(I_1,I_2\), with positive separation
and \(\eta(I_i)\ge1\) for every actual SQ covariance in the
common variance units. They also give
\(\eta([0,M])\le C(1+M)^{1/2}\); thus \(c\le F(1)\le C\),
and \(F(w)\) and its first two derivatives are well defined in
any positive compact \(w\)-interval. The lower bound follows
already from one window; the upper bound follows by summing
dyadic mass tails. No small-mass regular variation is assumed.

For \(a_m=(w+m^2)^{-1}\) and \(U_k=\int a_m^k\,\eta(dm)\),
differentiation and symmetrization give the exact identity
\[
 -L''(w)=\frac{2(U_1 U_3-U_2^2)}{I_1^3}
   =\frac{\iint a_m a_n(a_m-a_n)^2\,\eta(dm)\eta(dn)}{F(w)^3}.
                                                                  \tag{1}
\]
On the two different mass windows the
integrand has a uniform positive lower bound for \(w\) in any
fixed compact interval. In particular \(-L''(1)\ge c_0>0\).
Consequently the same three squared wave numbers, for instance
\(1,3/2,2\), give a uniformly strictly positive midpoint
concavity gap for \(L\). This part can be tested in the original
critical two-point function, without dividing at zero momentum.
The [all-angle lattice Fourier comparison](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)
bounds the error between the original symbol and its positive
Stieltjes reference by \(C/|k|\) at low lattice momentum. At
\(k=p/R\) with fixed \(p\ne0\), this is \(O(R)/\chi_R=o(1)\)
in the SQ covariance units, and their normalized Stieltjes
symbols converge on every extracted SQ covariance sequence.
The latter follows by vague mass convergence, the SQ mass tail
bound and the same normal family argument used for the
[finite-jet compactness](finite-jet-stress-obstruction.md).
Finite positive \(F(w)\) makes inversion continuous at the
three fixed frequencies. No uniform all-momentum lattice
approximation is needed for that three-frequency check.

## The displayed sign is at nonzero separation

By the reciprocal relation between Stieltjes and complete Bernstein
functions ([Schilling–Song–Vondraček, Theorems 6.2 and 7.3](https://www.degruyterbrill.com/document/doi/10.1515/9783110269338/html)),
\[
 L(w)=a+bw+\int_{(0,\infty)} \frac{w}{w+s}\,\rho(ds),
 \qquad a,b\ge0,\quad
 \int(1+s)^{-1}\rho(ds)\le L(1)\le C.
\]
Thus \( -L''(1)=2\int s/(1+s)^3\,\rho(ds)\).
The \(s\le\delta\) and \(s\ge M\) portions together are
bounded by \(2C(\delta+1/M)\). Choose fixed \(\delta>0\) small
and \(M\) large so this is less than \(c_0/2\). The integral over
\([\delta,M]\) then has a uniform positive lower bound, and
therefore
\[
                      \rho([\delta,M])\ge c_1>0.                 \tag{2}
\]
This step transfers curvature to a fixed interval of the
precision's own mass distribution; that distribution is not
the two-point Yukawa measure \(\eta\).

Let \(\ell^\vee\) be the spatial distribution with multiplier
\(L(|p|^2)\). Off the origin,
\[
          -\ell^\vee(x)=\int_{(0,\infty)}
                 \frac{s e^{-\sqrt s |x|}}{4\pi |x|}\,\rho(ds).
                                                                  \tag{3}
\]
Indeed \(w/(w+s)=1-s/(w+s)\), and the polynomial terms and
the constant for each mass are supported at the origin. To
justify this for unbounded \(\rho\), first truncate the mass
integral. On the Fourier side each truncated integral is
bounded by \(C(1+|p|^2)\) since
\((1+s)w/(w+s)\le \max(1,w)\). On a compact set away from
zero the position-space integral is dominated uniformly by
a multiple of \((1+s)^{-1}\); test against a smooth compact
function there and pass to the limit. The same domination
works for each fixed derivative in \(x\) there.

Equations (2)–(3) imply
\[
 \inf_{\substack{\text{actual SQ covariances}\\r_0\le |x|\le r_1}}
                    [-\ell^\vee(x)]\ge c(r_0,r_1)>0
 \quad (0<r_0<r_1<\infty).
\]
For a single Yukawa mass the curvature vanishes, and the
precision is exactly local. This includes the free Coulomb
control. The signed test distinguishes the mixed spectral
measure, not just failure of canonical scaling.

## A fixed separated probe with the full Ward contact prescription

Under the full normalized translation contacts, the previous
[Ward identity](magnetic-locality-stress-obstruction.md#5-the-exact-tail-demanded-by-the-full-ward-identity)
requires, in the relative source variables \((u,v)\), the
amputated contact flux
\[
 {\cal W}_j =
       \ell^\vee(u)\partial_j\delta(v)
          + \partial_j\delta(u)\ell^\vee(v)
\]
up to the common Ward sign convention. Here take the
canonical extension given by this Fourier multiplier; there
is no supplemental zero-momentum distribution. In position
space choose a fixed nonnegative nonzero \(g(u)\) supported in
the annulus and a fixed smooth \(h(v)\) supported around zero
with \(\partial_j h(0)=1\). The second term vanishes and,
with the sign as written,
\[
 \langle{\cal W}_j,g\otimes h\rangle
       =-\int \ell^\vee(u)g(u)\,du
       \ge c(r_0,r_1)\int g>0 .
\]
A kernel supported on the double diagonal before taking the
divergence gives zero on the same test. There is only one close
source in this test. It is a probe of the **canonically
amputated** identity, not an unamputated separated correlator.

A concrete next comparison in the original model is between
this fixed-sign contribution and the signed exterior of the
[complete-source lattice collar](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/complete-source-stress-collars.md)
evaluated on magnetic inputs with the propagators removed.
For matching the contact functional, the test above can be
approximated by smooth Fourier cutoffs to
\(\varepsilon<|p|,|q|<1/\varepsilon\): use the uniform
polynomial bound for \(L\) and Schwartz domination, so the
error tends to zero uniformly over all the actual SQ
covariances. On each such band division uses only smooth
positive covariance, with lower bound from one fixed mass
window. Passing to the fixed spatial probe in the actual
mixed stress response would still need the contact/low
momentum control of that response. The lower bound on the
required Ward value uses only the two-point sector; a Ward
limit, cancellation inside the lattice tail, and locality of
the actual candidate remain open.

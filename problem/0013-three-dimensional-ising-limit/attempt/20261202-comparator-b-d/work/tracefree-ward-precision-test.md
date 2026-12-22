# A trace-free test of the signed exterior stress response

**Result.** The precision-tail Ward test can be chosen to be
divergence-free as a translation vector field. Its strain is
then trace-free, so the actual axial/plaquette tensor's scalar
magnetic contact cancels before taking a limit. On the
non-Coulomb SQ branch the actual two-source Wick part also goes
to zero. Thus this test asks for a nonzero **signed connected
exterior** response from the original lattice tensor; neither
the scalar subtraction nor the disconnected part can pay it.
The signed connected lower bound itself is not established.

## Curl test and sign

Use the sign convention and full normalized contact
prescription in the [precision-tail note](ward-precision-tail.md).
The amputated Ward distribution in the relative variables
\(u=y-x,v=z-x\), up to a common sign, is
\[
 {\cal W}_j(u,v)=
      \ell^\vee(u)\partial_j\delta(v)
     +\partial_j\delta(u)\ell^\vee(v).
\]
Let \(L(r)=\ell^\vee(x)\) at \(|x|=r>0\). The previous positive
mass-window estimate on the precision's own Lévy measure
also supplies a lower bound on the **derivative** on every
fixed annulus:
\[
 L'(r)=\int_{(0,\infty)}\frac{s\,e^{-\sqrt s r}}{4\pi}
             \left(\frac{\sqrt s}{r}+\frac1{r^2}\right)\rho(ds)
        \ \ge\ c(r_0,r_1)>0
       \qquad(r_0\le r\le r_1).                                    \tag{1}
\]
This follows by keeping the same compact positive mass
interval; differentiating the rest is justified by the
uniform exponential domination away from \(r=0\).

Choose \(d=e_2\), \(b=e_3\), and a nonnegative nonzero
\(g\in C_c^\infty\) supported in a small ball in the annulus
with \(u_1/|u|\ge1/2\). Take \(h\) supported in a small
ball about the origin disjoint from that ball and
\(\nabla h(0)=d\). Let \(\psi\in C_c^\infty(\mathbb R^3)\)
have integral one and set
\[
 w(x;y,z)=\nabla_x\times[\,b\,\psi(x)g(y-x)h(z-x)\,],
\]
where the derivative is at fixed \(y,z\). Its divergence in
\(x\) vanishes identically. After applying the \(x\)-translation
invariant kernel and integrating the anchor \(x\), the
\(\nabla\psi\) term integrates to zero. The resulting
relative vector is
\[
 \bar w(u,v)=-
  [\,(\nabla g)(u)h(v)+g(u)(\nabla h)(v)\,]\times b.
\]
On this probe the term \(\partial_j\delta(u)\ell^\vee(v)\)
is zero. For the other term, integration by parts in \(v\)
gives \(d\cdot(\nabla g\times b)\), since
the contraction of the Hessian of \(h\) is zero.
As \(b\times d=-e_1\), integration by parts in \(u\) gives
\[
 \sum_j\langle{\cal W}_j,\bar w_j\rangle
      =\int \partial_1\ell^\vee(u)\,g(u)\,du
      \ \ge\ \tfrac12 c(r_0,r_1)\int g>0 .                          \tag{2}
\]
Choosing the opposite Ward sign or opposite polarization
reverses the displayed sign but not the gap. In particular
one does not need an unconstrained vector test to detect
the precision tail. The test is separated in the far
magnetic leg, and deliberately probes the near Ward contact
in the other.

## Implement with ordinary lattice magnetic probes

First approximate the test for the **target Ward value** in
(2) by cutting both magnetic Fourier variables to smooth
bands \(\epsilon<|p|,|q|<1/\epsilon\).
The uniform polynomial precision bound and Schwartz
domination make the cutoff error vanish uniformly on
the SQ family. Cutoffs in \(y,z\) commute with \(x\)-curl,
so the vector remains divergence-free. When undoing
amputation in the stress correlator, apply the inverse
continuum covariance multipliers in \(y,z\) to the cut
probe. At each fixed band these operations produce a
Schwartz test and again commute with \(x\)-curl. The
covariance on a fixed band is smooth and bounded away
from zero, uniformly over SQ, by one positive mass
window. Its derivatives on a fixed band are also uniformly
bounded by the same Stieltjes estimates, so the inverses
form an equicontinuous bounded family there.

A test of the resulting form can be approximated in
Schwartz seminorms by finite sums of tensor products
\(A(x)f(y)k(z)\) **inside** the curl. For example use
the Schwartz kernel theorem and Hermite tensor expansions
with the usual rapid coefficient bounds. Each term gives
one ordinary stress smear of
\[
 t_{ij}(x)=\tfrac12(\partial_i w_j+\partial_j w_i)(x)
\]
against two ordinary fixed magnetic smears; each \(t\)
is trace-free before evaluating on the lattice grids.
The target Ward value is continuous for this approximation
in the known contact kernel. For any extracted covariance,
fix the finite test family after making its target value
bounded away from zero. This avoids assuming uniformity
of the as-yet uncontrolled lattice mixed response on a
growing test family. Statements below are for each such
fixed finite sum.

For the actual lattice tensor the cache's
[complete-source collar identity, CS2–CS6](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/complete-source-stress-collars.md)
has scalar term \(\mathscr A_a(\operatorname{tr}t;H)=0\)
for these tests. This uses the exact leading trace in
that identity after evaluating the correct staggered
tensor, not an assertion that arbitrary lattice component
coincidences cancel separately. At each fixed source
collar width the remaining two-source error is \(o(1)\).
So the actual stress response equals the actual
two-source exterior response plus \(o(1)\), without
choosing a scalar energy counterterm.

The **full** two-source disconnected Wick term of that
same lattice response is \(O(\chi_R/R^2)=o(1)\) on the
no-Coulomb branch by
[CW12–CW14](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/two-source-current-stress.md#31-a-paid-bound-for-the-wick-part)
and the existing endpoint comparison. This holds for the
fixed deamputated Schwartz smears, signed as needed,
since the bound moves differences onto the smooth
source. Hence the net fixed-test limit required in (2)
must come from a genuinely connected contribution.

The Wick term *inside the exterior formula* is the
one with source masks at each pair collar; a source mask
cannot simply be differentiated as if it were smooth.
For the present fixed-collar limit this causes no ambiguity:
define the connected exterior for this test by subtracting
the **full**, unmasked Wick term from the exact exterior.
By the collar identity and trace-free condition this
agrees with the full connected stress response to \(o(1)\).
No separate uniform estimate for a masked Wick term or
growing collar size is asserted.

## Remaining estimate

For the fixed finite sum of trace-free inverse-propagator
tests above, compare the original two-current exterior
to the nonzero calibrated Ward functional in (2).
An estimate of definite sign and order one would show
that the actual signed connected response passes this
particular normalized Ward test; vanishing would
contradict the full candidate Ward limit in this
normalization. The curl reduction removes two known
pieces of the verification, not the required lattice
signed estimate. Band approximation was used only
to select finite probes from the known target functional;
no continuity of the unknown limiting stress was assumed.

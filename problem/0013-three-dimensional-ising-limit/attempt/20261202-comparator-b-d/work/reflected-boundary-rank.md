# Boundary prediction rank at one tangential momentum

There is an exact-model alternative. Either the critical lattice has a
Coulomb tangent, which gives D and E, or on one sequence of critical
scales, at any prescribed nonzero tangential momentum and for every
fixed \(m\), \(m\) normal profiles have a strictly positive reflected
Gram determinant. These profiles can be implemented by real compact
bulk probes, with Fourier width as small as desired. Their reflected
Gram matrices are the covariance matrices of the **actual** conditional
predictions from the whole microscopic separating plane. In particular,
fewer than \(m\) chosen scalar boundary statistics cannot linearly
capture all \(m\) predictions with vanishing error. The statistics may
themselves be arbitrary nonlinear functions and vary with the scale.
This is a lower bound on prediction rank, not a proof that the
microscopic predictions reduce to the continuum spin trace.

## Why one actual tangent has enough masses

Use the [nonsummable tangent selection](nonsummable-tangent.md) to take
one actual nonzero OS tangent with radial noncontact covariance
\(C_0(r)=(4\pi r)^{-1}\int e^{-mr}\eta(dm)\), \(\eta\ne0\). Assume
the Coulomb tangent does not occur. Then \(\eta\) must have infinite
total mass: finite nonzero mass gives
\(M(r)/r^2\to C_\eta>0\) at small radius on a contact-free tangent,
and the [Coulomb saturation test](certificates.md#d-two-ways-to-qualify-for-coulomb-saturation)
gives an actual Coulomb tangent. The selected nonsummable tangent in
the non-Coulomb branch is contact free. Local finiteness of \(\eta\)
follows from finiteness of its Laplace transform at positive argument.
In particular it has infinitely many distinct mass values in its
support. No critical exponent is used in what follows.

## A determinant in a single momentum packet

Let \(q>0\) be the magnitude of a momentum in the separating plane.
For a mass \(m\), let \(\omega_q(m)=\sqrt{q^2+m^2}\).
The transverse Fourier transform of its Yukawa kernel at positive
normal separation \(t\) is \(e^{-t\omega_q(m)}/(2\omega_q(m))\), by
integrating the normal Fourier momentum against its resolvent.
Choose \(a>0\), \(h>0\), and a nonzero nonnegative smooth time bump
\(\rho\) compactly supported in \((0,\infty)\). The profiles are
\(\rho(t-a-jh)\) for \(j=0,\ldots,m_*-1\), where \(m_*\) is the desired
rank, to distinguish that integer from mass \(m\). Put
\[
 L_\rho(u)=\int_0^\infty e^{-ut}\rho(t)\,dt,\qquad
 d\nu_q(m)=\frac{e^{-2a\omega_q(m)} L_\rho(\omega_q(m))^2}
                    {2\omega_q(m)}\,d\eta(m),\qquad
 v_q(m)=e^{-h\omega_q(m)} .
\]
The reflected moment matrix at momentum \(q\) has entries
\(H_{ij}(q)=\int v_q^{\,i+j}d\nu_q\). The measure is finite and
positive, with the same support as \(\eta\). The matrix is positive
definite whenever the support has at least \(m_*\) points. Indeed,
a nonzero polynomial of degree \(<m_*\) cannot vanish on that support.
More quantitatively,
\[
 \det H(q)=\frac1{m_*!}\int\prod_{i<j}
     (v_q(m_i)-v_q(m_j))^2\,\prod_{i=1}^{m_*}d\nu_q(m_i).
\]
This follows by expanding the two Vandermonde determinants and
integrating. Any selection of \(m_*\) disjoint compact mass intervals
with positive mass and positive intervening gaps gives an explicit
positive lower bound by integrating over one interval per variable
and over its permutations. The bound is uniform on compact \(q\)-sets
bounded away from zero. For a single-mass covariance this matrix
instead has rank one, so narrowing the same momentum packet does not
create spurious mass ranks from variation in the transverse momentum.

To make continuum probes, take a real transverse Schwartz function
whose Fourier transform is supported in two small neighborhoods of
the desired opposite momenta, with unit squared integral in the
Fourier convention. Multiply by the chosen time profiles. The reflected
matrix integrates \(H(|k|)\) against the squared Fourier transform
and retains uniform positivity. The contact term, were one present,
would not enter because the supports in time are strictly separated.
Approximate these Schwartz probes by compact probes in the Schwartz
topology; continuity of the moment distributions preserves the lower
eigenvalue bound, with arbitrarily small error in momentum localization.

## Passing to the full microscopic plane

For a symmetric finite free lattice box the two half-box laws
conditioned on the whole ceiling plane are independent and reflections
of one another. Let \(X_i\) be the normalized bulk smears on the positive
side, \(\theta X_i\) their reflections, and \(p_i\) their conditional
means given all plane spins. Then exactly
\[
 E[X_i\,\theta X_j]=E[p_i p_j].
\]
This identity does not condition on any coarse boundary summaries.
At each chosen mesh take a sufficiently large finite symmetric free
box so that these finitely many bilinear moments differ from their
infinite-volume free-state values by a prescribed error tending to
zero. For compact probes this uses only ordinary finite-support
free-box exhaustion. The full conditional prediction Gram therefore
has the same positive lower eigenvalue bound in the limit along the
selected true-lattice tangent sequence.

If \(V\) is the span of fewer than \(m_*\) chosen scalar observables
of that plane, the map \(b\mapsto P_V\sum_i b_i p_i\) has a unit vector
in its kernel. For such a vector, the missed variance is at least the
smallest eigenvalue of the reflected Gram. Equivalently the
sum of missed variances of the \(m_*\) profiles is at least that
eigenvalue. This holds uniformly over the choice of \(V\), including
scale-dependent nonlinear observables. If one instead takes a fixed
collection of \(k\) scalar inputs and projects onto all polynomials
of degree \(\le d\), its dimension is at most \(\binom{k+d}{d}\);
taking \(m_*\) larger gives the same obstruction. No Gaussian
hypothesis on the selected tangent is needed, and the tangent sequence
is independent of the later finite choice of profiles.

The rank test does not bound what all frequencies of one continuum
trace can capture, nor what happens if the number or degree of boundary
observables grows with the mesh. To certify B from boundary locality,
one would still need an Ising-specific restriction on the microscopic
predictor space, rather than the mere fact that it is generated by
one layer of lattice spins.

# A local Gaussian-shell test for a scale-fixed Ising tangent

**Result.** A vanishing log-curvature test on one fixed, arbitrarily
short interval of Gaussian widths on an actual critical SQ sequence
suffices for comparator B or both D and E. This does not require
comparison of different lattice scales, a critical exponent, or
regular variation of an entire mass tail. The required curvature
estimate is not proved here.

Use the original zero-field critical infinite free law, with lattice
covariance \(G\). On the original unbounded SQ list (the list in
the [sharp-trace theorem](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/sharp-time-trace.md))
define at real \(\lambda>0\)
\[
 H_R(\lambda)=\sum_{z\in\mathbb Z^3}G(z)e^{-\lambda |z|^2/R^2},\quad
 \mathbb P_{\lambda,R}(z)=\frac{G(z)e^{-\lambda |z|^2/R^2}}{H_R(\lambda)},
 \quad U=\lambda |z|^2/R^2.
\]
Fix any closed interval \(I\) of positive length in \((0,\infty)\).
An explicit sufficient condition on the unchanged lattice weights is
\[
 \liminf_{\substack{R\to\infty\\R\in{\rm SQ}}}
 \int_I\left(\operatorname{Var}_{\lambda,R}(U)-
                    \mathbb E_{\lambda,R}U\right)^2\frac{d\lambda}{\lambda}
 =0. \tag{1}
\]
Equivalently, if B, D and E all fail, there is a strictly positive
eventual lower bound in (1), for every such interval. No such
alternative is asserted for an individual radius. The square matters:
a signed curvature integral can vanish by cancellation.

## From the lattice curvature to an actual homogeneous covariance

Write \(\Psi_R(\lambda)=H_R(\lambda)/H_R(1)\).
Differentiation of the Gaussian lattice sum gives the exact identity
\[
  (\lambda\partial_\lambda)^2\log\Psi_R
     =-\mathbb E_{\lambda,R}U+\operatorname{Var}_{\lambda,R}(U).
 \tag{2}
\]
There is no derivative of a field or a temperature in this identity.
Choose a sequence achieving the liminf zero in (1). Normalize the
displacement covariance by \(H_R(1)\), i.e.
\[
 C_R=H_R(1)^{-1}\sum_zG(z)\delta_{z/R}.
\]
The original SQ normalization is comparable and differs along a
further subsequence by a convergent, finite, nonzero scalar (indeed
the pair Gaussian variance is, up to quadrature and a constant,
\(R^3H_R(1)\)). Use the actual compactness and covariance theorem,
as in [the trace selector](actual-plane-trace.md), to extract an Ising
law with this displacement covariance limit \(C\), Euclidean radial
and contact-free. The passage needs only the shared SQ local
envelope \(C(r)\lesssim r^{-3/2}\) at small \(r\), the polynomial
growth of covariance mass and the existing moment compactness.
One can also obtain the uniform growth directly from
\(\sum_{|z|\le bR}G(z)\lesssim b^3\chi_R\) for \(b\ge1\)
by MMS and \(H_R(1)\gtrsim\chi_R\). In the Gaussian pair
normalization statement the exact theta sum
\(\sum_x e^{-t|x-z/2|^2/R^2}\) divided by \(R^3\) converges
uniformly in the translate \(z/2\) for every fixed \(t>0\), by
Riemann sums on one unit shift cell.

The first two \(\lambda\)-derivatives of \(\Psi_R\) converge uniformly
on compact subintervals of \((0,\infty)\) to those of
\[
 \Psi(\lambda)=\int_{\mathbb R^3}e^{-\lambda |x|^2}C(dx).
\]
This follows from vague convergence and uniform Gaussian tails for
the integrands and their derivatives (also for one more derivative,
for equicontinuity). The limit is positive, with \(\Psi(1)=1\).
It extends holomorphically to \(\Re\lambda>0\) by the same Gaussian
domination. Equation (1) and uniform convergence in (2) force zero
curvature everywhere on the interior of \(I\). Hence
\(\Psi(\lambda)=c\lambda^{-q}\) there. Both sides are analytic on
the right half-plane, so \(\Psi(\lambda)=\lambda^{-q}\) on
all \(\lambda>0\).

Radiality is needed here: the Laplace transform recovers the pushforward
of \(C\) by \(x\mapsto |x|^2\), and that pushforward determines a
radial measure uniquely. With \(q>0\), inverse Laplace transform
gives \(s^{q-1}ds/\Gamma(q)\), and consequently
\(C(dx)=c_q|x|^{-3+2q}dx\) for \(c_q>0\). Positivity and decay
at large \(\lambda\) (no contact) give \(q>0\); the SQ ultraviolet
bound gives \(2q\ge3/2\). The radial positive Yukawa representation
makes \(rC(r)\) nonincreasing, so for a pure power \(2q\le2\).
Thus \(3/4\le q\le1\).

## The original B/D alternative and a finite-width implementation

If \(q=1\), the existing Coulomb rigidity gives the Gaussian
Coulomb tangent and D/E. Otherwise the exact exponent \(3-2q\)
of the actual tangent lies in \((1,3/2]\). The reasoning in
[the two-point spectral criterion](spectral-tail-dichotomy.md#checking-the-alternatives)
applies to this covariance: the same extracted law has positive
one-field OS norm and the required moment bounds. A nonzero
separated fourth defect gives B. If none occurs, the all-order
Ising Wick-defect bound makes this same law Gaussian, giving D/E
for \(\Delta=(3-2q)/2\). This argument does not first discard
a non-Gaussian possibility by fitting only two-point data.

The quantity in (1) is equicontinuous uniformly on each prescribed
\(I\), since the Gaussian-tail argument controls a third derivative
and denominators uniformly from below. For example it is sufficient
to find arbitrarily late actual SQ radii with maximum absolute
curvature tending to zero on width grids of mesh tending to zero
in that single \(I\). Normalization, one fitted slope, or zero
curvature at just one width is not sufficient. Unlike the earlier
[scale drift test](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/scale-drift.md),
this uses determinacy by the Gaussian radial Laplace kernel and
only asks for a locally flat scale response through one extracted
sequence. The open model estimate is precisely (1), not an
asymptotic fit of the susceptibility exponent.

# Spectral selection of an actual scale-covariant tangent

## Conditional result

Suppose a variance-normalized tangent of the **actual critical Ising law**
is centered Gaussian and has purely Yukawa covariance in three
dimensions, with no contact term:
\[
K(x)=\frac{F(|x|)}{4\pi |x|},\qquad
F(t)=\int_{[0,\infty)}e^{-tm}\,\eta(dm).
\]
Here \(\eta\) is positive, \(F(t)<\infty\) for \(t>0\), and the covariance
distribution is represented by this locally integrable kernel. Put
\(H(M)=\eta([0,M])\). Suppose \(H\) is regularly varying at infinity, of
index \(0\le\alpha<2\); that is, \(H(uM)/H(M)\to u^\alpha\) for every
\(u>0\).

Then the **same lattice Gibbs law** has a Gaussian tangent with
covariance \(c|x|^{-1-\alpha}\), \(c>0\). It satisfies D and E of the
comparator with \(\Delta=(1+\alpha)/2\). In particular the premise need not
be checked on an already homogeneous field. The starting spectral mass
can be infinite, and the slowly varying factor need not converge to a
constant. For \(\alpha>0\) the output is a generalized free field of
dimension above \(1/2\), outside the preceding Coulomb selection
argument. In the previously considered all-Gaussian branch this is a
test on the two-point function of just one actual tangent.

## Proof

By Tonelli,
\[
 F(t)=\int_0^\infty e^{-u}H(u/t)\,du.
\]
Dividing by \(H(1/t)\), regular variation gives the integrand limit
\(e^{-u}u^\alpha\). For \(u\le1\) use monotonicity of \(H\); for
\(u\ge1\) use the uniform bound \(H(u/t)/H(1/t)\le C u^{\alpha+1}\)
from Potter's bound (see [Langer–Woracek, Appendix A](https://doi.org/10.1017/prm.2023.128)).
This proves \(F(t)/H(1/t)\to\Gamma(1+\alpha)\), including an
atom at mass zero. In particular \(F(tr)/F(t)\to r^{-\alpha}\)
for every \(r>0\). Use
\(0<\epsilon<2-\alpha\). Potter's bound gives
\(F(tr)/F(t)\le C r^{-\alpha-\epsilon}\) for \(0<r\le1\), uniformly
for sufficiently small \(t\); for \(r\ge1\) the quotient is at most 1
by positivity of \(\eta\). Thus
\[
 K_t(x)=\frac{t K(tx)}{F(t)}
 \ \longrightarrow\ \frac{1}{4\pi |x|^{1+\alpha}}
\]
when integrated against every Schwartz test, by dominated convergence.
The integrable majorant at the origin excludes a newly formed contact
term. The same argument applied to convolutions of tests gives
convergence of all smeared covariances. Since these laws are Gaussian,
Wick's rule gives mixed moment convergence. The uniform covariance
bound by Schwartz seminorms and the nuclear-space continuity theorem
give convergence in law; alternatively one can use the lattice
compactness and the diagonal argument below. Normalizing all laws at a
fixed nonzero nonnegative bump \(p\) divides each covariance by its
\(p\)-variance, which has a strictly positive finite limit.

To identify the result as an actual lattice tangent, write
\(\Phi_R(f)=S_R(f)/A_R\) and \(D_t f=f(\cdot/t)\), where
\(A_R^2=E[S_R(p)^2]\). For each fixed \(t>0\),
\[
 \Phi_{tR}(f)=\Phi_R(D_t f)/
       \sqrt{E[\Phi_R(D_t p)^2]} .
\]
On the original tangent sequence \(R_j\), the denominator converges
to the positive standard deviation given by the Yukawa kernel.
The normalized limit law at scale \(tR_j\) is therefore exactly the
Gaussian law with normalized covariance obtained from \(K_t\),
including mixed moments. Take any \(t_i\downarrow0\), then choose
\(j_i\) large enough that \(t_iR_{j_i}\ge i\) and the finitely many
mixed moments up to order \(i\) on the first \(i\) members of a
countable dense Schwartz family agree within \(1/i\) with their
fixed-\(t_i\) limits. Lattice compactness and moment passage for the
positive-probe normalization give an actual subsequential tangent
along these meshes. Its moments on the dense family are Gaussian
and determine every finite-dimensional Gaussian marginal;
continuity extends identification to all Schwartz probes. No
average of tangent laws is taken.

The limiting power covariance is itself a positive Yukawa mixture:
for \(\alpha>0\) use density \(m^{\alpha-1}/\Gamma(\alpha)\), and for
\(\alpha=0\) use a mass at zero. This gives reflection positivity;
a nonnegative test strictly inside the positive time half-space
has strictly positive reflected norm. The Gaussian Wick family
has the scalar OS axioms and the OS II growth bound (each two-point
pairing is bounded by a fixed Schwartz seminorm on each leg, and
there are \((n-1)!!\) pairings at order \(n\)). Homogeneity gives D.
Off the diagonals the Wick kernels are smooth. Under inversion
each pair acquires one factor of \(\Omega^{-\Delta}\) for each
end, so all distinct-point Wick kernels satisfy E as well.

## Missing input

No part of this argument proves regular variation of an Ising
spectral tail. The [log-periodic Gaussian test](gaussian-spectral-cycle.md)
shows why knowing just a power exponent, even together with two-sided
power bounds for \(H\), is insufficient. The new condition isolates
the interior Gaussian branch without assuming a power normalization of
the entire lattice sequence. It gives no route by itself to B.

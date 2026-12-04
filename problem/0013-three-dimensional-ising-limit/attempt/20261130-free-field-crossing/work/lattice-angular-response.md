# An anisotropic bond response for four positive lattice windows

There is a finite-lattice angular test using only the original two-point
function, its response to an ordinary nearest-neighbor coupling
perturbation, and a bond susceptibility. It applies to the zero-field
nearest-neighbor ferromagnetic Ising model on a reflection-symmetric
slab with the plane reflection positivity of the usual Gibbs measure.
Translation and square symmetry are used in the two transverse
directions. The infinite-volume free state inherits the finite-support
inequalities by exhaustion. The result uses thick packets at a single
scale and does not require radial quantization for the lattice test.

## A projected angular contrast

Take the reflection plane to be perpendicular to the third lattice
axis and write \((U,V)_\Theta=\langle U\,\Theta V\rangle\) for the
positive semidefinite real inner product on observables supported on
one side. Its positivity for reflection in a bond plane follows by
factoring the Gibbs weight into the reflected halves and crossing
kernels \(e^{J\sigma\sigma'}\). Each two-spin kernel has nonnegative
eigenvalues \(2\cosh J,2\sinh J\); products and integration against
the two identical half-weights preserve positivity.

Fix a nonnegative compact packet \(f\) symmetric under transverse
square rotations and reflections, wholly in the lower half. Let
\(X_z=\sum_x f(x-z)\sigma_x\) be its translate by a transverse
lattice vector \(z\), and write
\[
 P_x=X_{ae_1}X_{-ae_1},\qquad P_y=X_{ae_2}X_{-ae_2},
 \qquad Q=P_x-P_y .
\]
Take integer \(a>0\) and choose the packet widths so the two packets
in either \(P\) are disjoint. Define \(S_\parallel=(P_x,P_x)_\Theta\)
and \(S_\perp=(P_x,P_y)_\Theta\). Their Wick sums \(W_\parallel,W_\perp\)
use the actual Gibbs two-point function, and \(D_i=W_i-S_i\ge0\) by
Lebowitz. The upper pair consists of the reflected packets. With
\(g(z)=(X_0,X_z)_\Theta\) and \(p=\langle P_x\rangle\), one has
\[
 \begin{split}
 W_\parallel&=p^2+g(0)^2+g(2ae_1)^2,\qquad
 W_\perp=p^2+2g(ae_1+ae_2)^2,\\
 M_W&=2(W_\parallel-W_\perp),\qquad
 (Q,Q)_\Theta-M_W=2(D_\perp-D_\parallel).
 \end{split}                                                         \tag{1}
\]
In fact \(M_W\ge0\). The kernel \(g(z-z')\) is positive definite
by reflection positivity and translations. Its square is positive
definite by the Schur product theorem. Write \(g(z)^2=\int e^{ikz}
d\nu(k)\), a finite positive transverse spectral measure (a discrete
transform on a torus). Square symmetry gives exactly
\[
 M_W=2\int \big[\cos(a k_1)-\cos(a k_2)\big]^2\,d\nu(k).             \tag{2}
\]
The spectral background is therefore computable using the three
cross-plane covariance values in (1), even on a finite lattice with
the stated transverse symmetry.

Let \(B_i\) be any finite collection of lower-half observables odd
under the exchange of transverse axes, and form the measured numbers
\(R_i=(Q,B_i)_\Theta,\ H_{ij}=(B_i,B_j)_\Theta\). Gram positivity
implies \(R\) lies in the range of \(H\); optimizing over real linear
combinations of the \(B_i\) gives
\[
 \boxed{\quad
 \frac{D_\perp}{W_\perp}
 \ \ge\ \frac{[R^{\mathsf T}H^+R-M_W]_+}{2W_\perp}.
 \quad}                                                              \tag{3}
\]
Here \(H^+\) is the Moore–Penrose inverse and \(W_\perp>0\).
Indeed the residual squared norm of \(Q-\sum_i c_i B_i\) is
\((Q,Q)_\Theta-2c^TR+c^THc\). Its infimum is nonnegative, and the
only discarded four-window deficit in (1) is \(D_\parallel\ge0\).
The left side uses the original four positive windows and their Wick
normalization. A uniformly positive right side along infinitely many
scales supplies a normalized four-point deficit there.

## Coupling derivatives in place of four-window moments

Choose \(B=\sum_e c_e\sigma_{u_e}\sigma_{v_e}\) on ordinary
nearest-neighbor edges, with the coefficients changing sign under the
axis exchange. They can be supported on a different depth or spread
across many layers. Then \(\langle B\rangle=0\) and
\[
 (Q,B)_\Theta
 = 2\left.\frac{d}{dt}\langle P_x\rangle_{J+t\,\Theta c}\right|_{t=0}.
                                                                        \tag{4}
\]
Only bonds in the reflected probe region are varied. This follows by
differentiating the *normalized* Gibbs expectation and using the
rotation to exchange \(P_x,P_y\). Similarly \(H_{ij}\) is the mixed
derivative of \(\log Z\) with perturbations on the \(i\)-th lower
bond region and the \(j\)-th reflected region. These formulas do
not require measuring either of \(S_\parallel,S_\perp\).

For one probe, a weaker variant needs no bond-bond susceptibility
measurement. Griffiths' second inequality and Lebowitz imply for
two bonds \(uv,wx\) that their covariance lies between zero and
\(G(u,w)G(v,x)+G(u,x)G(v,w)\), with \(G\) the original two-point
function. Thus
\[
 H_{BB}\ \le\
 \sum_{e,e'}|c_e c_{e'}|\,
 [G(u_e,\Theta u_{e'})G(v_e,\Theta v_{e'})
 +G(u_e,\Theta v_{e'})G(v_e,\Theta u_{e'})] .
\]
Inserting this explicit positive upper bound in the denominator
of \(R_B^2/H_{BB}\) gives another sufficient test. Its loss can
be substantial because it discards the angular cancellations within
the true bond susceptibility.

For a fixed-window scaling test choose \(a\asymp L\), centers at
depth \(s/2\asymp L\), and smooth lattice translates of width
\(\epsilon a\) with a small fixed \(\epsilon>0\). Normalize the
packets by any common positive factor. Equations (1)–(4) are exact
before any continuum limit. No bound on this mixed nearest-neighbor
response relative to the Wick background at the three-dimensional
critical point is assumed or established.

## A scalar response that bounds the missing contribution

Put \(S=P_x+P_y-2p\) and \(g_d=g(ae_1+ae_2)\). Expanding the
two squares, using \(\langle P_x\rangle=\langle P_y\rangle=p\), gives
\[
 D_\perp=2g_d^2+\tfrac14\big[(Q,Q)_\Theta-(S,S)_\Theta\big].          \tag{6}
\]
For any real lower-half observables the second quadratic form
\[
 [A,B]_-=\langle AB\rangle-(A,B)_\Theta
 =\tfrac12\langle(A-\Theta A)(B-\Theta B)\rangle
\]
is positive semidefinite by ordinary covariance positivity and reflection
invariance. For scalar probes \(E_i\) invariant under exchange of the
transverse axes, define \(J_{ij}=[E_i,E_j]_-\), \(w_i=[S,E_i]_-\).
Ordinary least squares in this form gives \([S,S]_-\ge w^T J^+ w\).
Consequently every accessible upper bound \(V\ge\langle S^2\rangle\)
gives, together with the quadrupole fit,
\[
 \boxed{\displaystyle
 \frac{D_\perp}{W_\perp}\ \ge\
 \frac{[\,2g_d^2+(R^T H^+R+w^T J^+ w-V)/4\,]_+}{W_\perp}.}        \tag{7}
\]
Both pseudoinverses allow redundant probes. The positive part uses
Lebowitz and positive packet weights. For \(E_i\) a sum of ordinary
nearest-neighbor bond energies, \(w_i\) equals twice the difference between
the derivatives of \(\langle P_x\rangle\) under the same profile of
coupling changes on the near and the reflected sides. The subtracted
disconnected terms agree by reflection symmetry. Similarly \(J\) is the
difference of two bond susceptibility matrices, one with both sources on
the same side and one with a reflected source.

The tightest of the following inputs can be used as \(V\).

* Directly use the same-half observable
  \(\langle(P_x+P_y)^2\rangle-4p^2\). This requires a four-spin
  measurement entirely on the lower side.
* Write \(m=\sum_x f(x)\), \(h_0=\langle X_0^2\rangle\).
  Since \(|P_x+P_y|\le\tfrac12\sum_z X_z^2\le 2m^2\), with \(z\)
  running over the four centers, one gets
  \(V_{\rm spin}=4m^2h_0-4p^2\).
* Let \(h_d=\langle X_{ae_1}X_{ae_2}\rangle\). Applying the
  same-half Lebowitz inequality to both squares and the mixed term
  gives \(V_{\rm Wick}=2(h_0^2+p^2+2h_d^2)\). In particular the
  two-point choice \(V=\min(V_{\rm spin},V_{\rm Wick})\) requires
  only the two-point function in addition to the coupling responses
  and susceptibilities. None of these inputs uses \(S_\perp\) or
  \(S_\parallel\).

At mesh \(\ell\), consider nonnegative fixed smooth compact windows with
weights \(\alpha_x=\ell^{3-\delta} f(\ell x)\), and make the same
assumption for the other smeared spins. Suppose their second moments
stay bounded. For any two weights
\(\sum_x\alpha_x\beta_x=O(\ell^{3-2\delta})\). Restrict a four-point
sum to the diagonal where the corresponding sites coincide. Because
\(\sigma_x^2=1\), the remaining expectation is the bounded two-point
function of the other smeared spins. In a Wick sum, pairings through
\(x\) instead give products of \(\langle\sigma_x X\rangle\), each
bounded by \(\sqrt{\langle X^2\rangle}\) uniformly in \(x\).
Nonnegative weights and ferromagnetic spin correlations allow a union
bound over the six pair diagonals. Thus all exact duplicate-site terms
in either moment vanish as \(O(\ell^{3-2\delta})\) for \(\delta<3/2\).
This statement covers the repeated windows in the same-half variance.
It controls exact coincidences only. The Wick cap stays bounded under
these hypotheses, while \(m\asymp\ell^{-\delta}\) for a nonzero
window. If \(h_0\) has a positive finite limit and \(\delta>0\),
the unnormalized spin cap grows as \(\ell^{-2\delta}\). Positive
finite-slab bounds from that cap therefore give no uniform bound in
this fixed-window normalization.

## Continuum normalization with an actual stress tensor

For a conditional calibration take a three-dimensional scalar of
dimension \(\delta>1/2\) with unit two-point function, a
Ward-visible stress tensor, and Lebowitz positivity. In the same
planar geometry put the lower pair at depth \(s/2\) and take
the lower probe \(B=T_{11}-T_{22}\) at depth \(b/2>0\) on the
central axis. For point insertions \(P_x=\sigma(ae_1,-s/2)
\sigma(-ae_1,-s/2)\), use the normalization
\(C_{\sigma\sigma T}=-3\delta/(8\pi)\) and the standard \(C_T\)
of [the radial estimate](angular-wick-gap.md). The conformal
three-point tensor uses the traceless square of
\((x_1-z)/|x_1-z|^2-(x_2-z)/|x_2-z|^2\).
For \(z\) reflected across the plane at vertical distance
\((s+b)/2\) from the pair, this vector equals
\(2a e_1/[a^2+(s+b)^2/4]\). Therefore
\[
 R=2 C_{\sigma\sigma T}(2a)^{3-2\delta}
             [a^2+(s+b)^2/4]^{-3},\qquad H=2 C_T b^{-6}.
\]
The transverse components of \(T\) have positive reflection parity.
The maximizing probe separation for \(R^2/H\) is
\(b=\sqrt{s^2+4a^2}\), obtained by differentiating
\(b/[a^2+(s+b)^2/4]\).

Write \(\xi=a/s,\ p=2\delta\). At this optimizing depth, (3) gives
the explicit unnormalized deficit estimate
\[
 (2a)^{4\delta}D_\perp\ \ge\
 \frac{C_{\sigma\sigma T}^2}{C_T}
 \left[\frac{4\xi}{1+\sqrt{1+4\xi^2}}\right]^6
 -(2\xi)^{4\delta}
   [1+(1+4\xi^2)^{-p}-2(1+2\xi^2)^{-p}].                             \tag{5}
\]
The bracket is a nonnegative second finite difference. It is at most
\(4p(p+1)\xi^4\), by the supremum of the second derivative of
\((1+t)^{-p}\) on \(t\ge0\). The stress term has order \(\xi^6\);
the subtracted term is \(O_\delta(\xi^{4\delta+4})\). Thus some
fixed positive \(\xi\) gives a strict margin. Smooth separated
correlators allow replacement of all point packets by sufficiently
narrow positive bumps of fixed relative width, and the tensor probe
by a transverse quadrupole smeared in a fifth separated region.
The stress calibration justifies this response test in its continuum
setting. Identifying a lattice anisotropic bond probe with this
stress component is a further physical input.

## Exact finite example

The [verifier](../script/verify_lattice_angular_response.py)
evaluates a nearest-neighbor \(3\times3\times4\) slab with periodic
transverse directions and open time. The packets have positive
weights one and two on the two lower time layers, and the upper ones
are their reflections. Lower axial antipodes are ordinary transverse
nearest-neighbor bonds on a period-three torus. At each lower depth the
axis difference of these bonds is a quadrupole probe and their sum is a
scalar probe. The transfer matrices compute the normalized mixed coupling
derivatives, both susceptibility matrices and all packet moments over
the same Gibbs measure. The table gives ratios to \(W_\perp\). The
first column contains the equal-to-unequal edge weight ratios for
in-plane and vertical edges, respectively.

| Edge ratios | No probe, two-point cap | Both probes, two-point cap | Both probes, measured same-side variance | Measured \(D_\perp/W_\perp\) |
|---|---:|---:|---:|---:|
| \(2,2\) | 0.560604 | 0.591242 | 0.647377 | 0.651636 |
| \(2,3\) | 0.628572 | 0.640734 | 0.664292 | 0.664967 |
| \(3,2\) | 0.652509 | 0.655994 | 0.662944 | 0.663726 |
| \(3/2,5/2\) | 0 | 0.156206 | 0.552667 | 0.574789 |
| \(5/3,7/4\) | 0 | 0.008194 | 0.480435 | 0.528482 |

In each example the one-sided test (3) gives zero. In the fourth row
including only the quadrupole still gives zero with the two-point cap;
the scalar probes alone give \(0.123272\). In the last row either
channel alone gives zero with that cap. The first three rows already
have a positive bound from the spin-amplitude estimate alone. In all
five rows the spin-amplitude cap is tighter and using the Wick cap
alone in (7) gives zero. The last table column was evaluated separately
to check (7); each of the bounds can be computed without it. Exact
fractions and the single-channel checks appear in the
[verification record](../output/lattice-angular-response-verification.json).

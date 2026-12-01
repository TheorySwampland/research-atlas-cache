# Finite spectral atom certificate and a free scalar check

## Status

The usable advance is an exact finite moment inequality, not a new theorem about Ising: introduce the possible spectral atom itself as a PSD variable. This removes the previous need for a theory-independent polynomial approximation to an ideal primary projector. The construction is the standard Christoffel-function variational principle applied to the joint CFT spectral measure. Its adaptation and the free-field verification are derived below. No assertion of novelty for Christoffel theory is intended.

## Scalar atom

Let \(\mu\) be a finite positive measure on \(x=(E,a)\), with all required moments, and let \(v_N(x)\) be any linearly independent list of polynomial functions including the constant. Define
\[
H_N=\int v_N(x)v_N(x)^\dagger\,d\mu(x),\qquad v_*=v_N(x_*).
\]
An actual atom \(w=\mu(\{x_*\})\) obeys the exact inequality
\[
\boxed{H_N-wv_*v_*^\dagger\succeq0.}\tag{1}
\]
Equivalently, every polynomial \(p=c^\dagger v_N\) with \(p(x_*)=1\) gives
\[
w\le\int|p|^2d\mu=c^\dagger H_Nc.
\]
The optimal bound is
\[
\lambda_N(x_*)=\inf_{c^\dagger v_*=1}c^\dagger H_Nc
=\begin{cases}
(v_*^\dagger H_N^+v_*)^{-1},&v_*\in\operatorname{Ran}H_N,\\
0,&v_*\notin\operatorname{Ran}H_N.
\end{cases}\tag{2}
\]
The second case is essential: a kernel polynomial nonzero at the test point proves that atom absent. Merely substituting a pseudoinverse in the first line without its range condition can give a false positive bound. Formula (1) is equivalent to \(0\le w\le\lambda_N\).

Proof: subtract the point mass from the positive measure. If the evaluation vector has a component in \(\ker H_N\), a rescaled kernel vector is an admissible zero-norm polynomial. Otherwise Cauchy–Schwarz in the positive spectral subspace proves (2), with equality at a multiple of \(H_N^+v_*\).

The value is invariant under invertible changes of the polynomial basis; it preserves the physical size of the measure. Rescaling the prepared CFT state by \(s\) multiplies both the atom and its bound by \(|s|^2\).

## Matrix atom

For an \(m\times m\) PSD matrix-valued measure \(M\), set
\[
H_N=\int v_Nv_N^\dagger\otimes dM,\qquad E_*=v_*\otimes I_m,
\quad W=M(\{x_*\}).
\]
Then
\[
\boxed{H_N-E_*WE_*^\dagger\succeq0,\qquad W\succeq0.}\tag{3}
\]
If \(H_N\) is invertible, (3) is equivalent to
\[
0\preceq W\preceq\mathcal K_N,
\qquad \mathcal K_N=(E_*^\dagger H_N^{-1}E_*)^{-1}.\tag{4}
\]
For singular \(H_N\), let
\[
S=\{u\in\mathbb C^m:E_*u\in\operatorname{Ran}H_N\}
\]
and let the columns of \(V\) be an orthonormal basis of \(S\). The correct upper matrix is
\[
\mathcal K_N=V\big[V^\dagger E_*^\dagger H_N^+E_*V\big]^{-1}V^\dagger,
\tag{5}
\]
with \(\mathcal K_N=0\) if \(S=0\). Any admissible \(W\) must have range contained in \(S\); whitening on \(\operatorname{Ran}H_N\) then proves (5). Equivalently, for every \(u\),
\[
u^\dagger\mathcal K_Nu=\inf_{E_*^\dagger c=u}c^\dagger H_Nc.
\]
A zero certified \(\sigma\sigma\) diagonal of \(W\) also forces its mixed \(\sigma\epsilon\) entry to vanish by \(W\succeq0\), without requiring an independent bound on the other diagonal for this exact-zero statement.

## Crossing optimization

At fixed external dimensions, let \(\mathcal C_N\) be a convex outer relaxation of admissible moment arrays, containing the finite Ward identities, crossing identities, normalizations and positivity constraints actually imposed. The proposed finite program is
\[
U_N(x_*)=\sup\{w:H\in\mathcal C_N,\ w\ge0,\ H_N-wv_*v_*^\dagger\succeq0\}.
\tag{6}
\]
Every genuine CFT in the candidate class has atom \(\le U_N\). The mixed version replaces \(w\) by \(W\succeq0\) and maximizes a selected diagonal or a fixed linear functional of \(W\).

This statement is uniform over the feasible set because the supremum includes the unknown moments. It does not select a measure-dependent approximation polynomial and then silently reuse it on other CFTs. Conversely, computing (2) from known free-field moments is only a spectroscopic validation of (6); it does not itself optimize crossing. Finiteness, sharpness, or convergence of (6) over an entire candidate CFT family has not been proved here.

A dual certificate can take the concrete form of a fixed polynomial \(p(x_*)=1\) and a proven uniform bound \(\int|p|^2d\mu\le\varepsilon\), or more generally an SOS test matrix combined with valid crossing functionals. Finite moment PSD alone is an outer relaxation and does not assert that all feasible arrays extend to a local CFT. A fixed point certificate does not exclude an interval of unknown operator dimensions; an interval requires a polynomial/SOS majorant at every point of that interval.

In the prior crossing notation \(a=A_2\), and \(x_*=(\Delta_*,0)\) selects a spin-2 primary atom. The spectral assumptions identifying \(A_2=0\) with such primaries remain necessary. Formula (3) itself needs no approximation to the spectral projector.

## Completeness for one measure

Suppose \(\nu=\operatorname{tr}M\) is supported on \(E,a\ge0\),
\[
a\le C(1+E^r),\qquad\int e^{\epsilon E}d\nu<\infty.
\tag{7}
\]
Then joint polynomials are dense in \(L^2(\nu)\). No pure-point assumption on \(D\) is needed.

Proof: use probability disintegration \(d\nu(E,a)=d\nu_D(E)\,d\nu_E(a)\). If \(f\) is orthogonal to all polynomials, each signed measure
\[
d\eta_n(E)=\left(\int a^nf(E,a)d\nu_E(a)\right)d\nu_D(E)
\]
has an exponential moment and all ordinary \(E\)-moments zero. Uniqueness of its analytic Laplace transform gives \(\eta_n=0\). For almost every \(E\), all \(a\)-moments of \(f(E,\cdot)d\nu_E\) vanish; its support is compact by (7), and polynomial density on a compact interval gives \(f=0\).

The same argument applies to \(\nu+\delta_{x_*}\), after enlarging \(C\) if necessary. The augmented measure is the right way to handle a test point with zero original mass: it supplies polynomials approaching the indicator of the added point, with value tending to one there and vanishing in \(L^2\) elsewhere. After normalizing the point value,
\[
\lambda_N(x_*)\downarrow\mu(\{x_*\}),\qquad
\mathcal K_N(x_*)\downarrow M(\{x_*\})
\]
for nested polynomial spaces exhausting all polynomials. This is a completeness result for each fixed measure. It gives neither a common convergence rate nor an exchange of the degree limit and the supremum over CFTs in (6).

## Actual free scalar radial measure

Take the three-dimensional free scalar with \(\langle\phi(x)\phi(y)\rangle=|x-y|^{-1}\), and the vacuum-subtracted normalized antipodal pair
\[
\Psi(r,n)=2r\,\phi(rn)\phi(-rn)|0\rangle-|0\rangle.
\]
For two radial preparations, \(q=r_1r_2\in(0,1)\) and \(c=n_1\cdot n_2\), Wick contraction gives
\[
K(q,c)=\frac{4q}{1+q^2-2qc}+\frac{4q}{1+q^2+2qc}.
\]
Write \(K(q,c)=\sum_j K_j(q)P_j(c)\), with spherical-harmonic smearing chosen so that its spin-\(j\) norm equals \(K_j\). The \(j=2\) coefficient is
\[
\boxed{K_2(q)=8\sum_{E=3,5,7,\ldots}\frac{5(E^2-1)}{E(E^2-4)}q^E
=(15q^2+10+15/q^2)\operatorname{atanh}q-15(q+q^{-1}).}\tag{8}
\]
Derivation: expand \((1-2qc+q^2)^{-1}=\sum_{n\ge0}U_n(c)q^n\). Only even \(n\) remain. For odd \(E=n+1\ge3\),
\[
\frac52\int_{-1}^1 U_{E-1}(c)P_2(c)dc
=\frac{5(E^2-1)}{E(E^2-4)}.
\]
The partial fractions in this rational coefficient sum using \(\operatorname{atanh}q=\sum_{j\ge0}q^{2j+1}/(2j+1)\).

Thus the energy measure of this actual pair state has positive weight at every odd energy \(E\ge3\). Its leading weight is \((64/3)q^3\), which includes both the stress primary and scalar \(\phi^2\) descendants. It must not be labeled the stress-primary weight. Joint \((D,A_2)\) moments are needed to separate those contributions.

Normalize (8) to mass one, set \(q=1/4\), and use \(k=(E-3)/2\). Exact normalization is \(K_2(1/4)=0.34265248188914353344\ldots\); the energy atom at \(E=3\) is \(0.97280291534901190993\ldots\). The following finite-degree Christoffel values are high-precision numerical checks:

| Degree | Existing energy \(E=3\) | Missing energy \(E=7/2\) |
|---:|---:|---:|
| 0 | 1 | 1 |
| 2 | 0.9728558339395 | 0.08407910585183 |
| 4 | 0.9728030566496 | 0.001487181857477 |
| 6 | 0.9728029157700 | 0.00001256693817967 |
| 8 | 0.9728029153503 | \(8.175372139667\times10^{-8}\) |
| 10 | 0.9728029153490 | \(4.679777598803\times10^{-10}\) |

All finite-degree bounds are strictly positive, even at the absent energy: an infinite positive support cannot be annihilated by a nonzero univariate polynomial. Their limits correctly distinguish an existing atom from an absent one. This is the expected behavior, not a numerical defect.

## Exact rational verification

A degree-eight polynomial witness was recovered numerically and then rounded to rational coefficients, with its constant coefficient adjusted so that \(p(1/4)=1\) exactly. The separate witness data and verifier use only integer and rational arithmetic to prove
\[
\mu_{q=1/4}(\{E=7/2\})<8.17538\times10^{-8}.\tag{9}
\]
This bound is deliberately a finite certificate, even though exact absence follows already from the known free spectrum.

Let \(p(k)=\sum_{i=0}^8c_i k^i\), \(C=\sum|c_i|\). For \(k\ge80\),
\[
|p(k)|\le Ck^8,\quad
w_k=\frac{40((3+2k)^2-1)}{(3+2k)((3+2k)^2-4)4^{3+2k}}
\le\tfrac13\,16^{-k}.
\]
Hence, with \(R=(81/80)^{16}/16<1\),
\[
\sum_{k\ge80}w_k|p(k)|^2
\le\frac{C^2\,80^{16}}{3\,16^{80}(1-R)}.
\]
Divide the finite exact sum plus this exact upper tail by the finite exact normalization lower bound \(\sum_{k<80}w_k\). The resulting rational number is strictly smaller than \(817538/10^{13}\). The moment inversion is used only to propose the witness; its floating-point conditioning cannot invalidate the later rational check.

This certificate calibrates the finite moment machinery on known free-field data. It is not an interacting CFT exclusion, a proof of a primary gap, or a new result about the lattice limit in problem #13.

## Source

The Christoffel-function/moment-matrix method is established mathematics. An accessible primary research source is Pauwels–Putinar–Lasserre, *Data analysis from empirical moments and the Christoffel function*, [arXiv:1810.08480](https://arxiv.org/abs/1810.08480). The CFT application, singular-case statements, completeness proof under (7), radial formula (8), and rational witness check are explicitly derived above and should be credited as this attempt's calculations, without claiming literature novelty.

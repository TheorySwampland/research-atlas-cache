# Free-field crossing result

## Outcome

The proposed tensor-to-crossing route now has an exact free-field test.
It identifies a sound finite spectral constraint and two failures that a
future interacting construction must avoid. The transferable structure
is a **positive pairing with its norm and sewing metric retained**. The
unrestricted tensor-restriction invariant alone does not contain those
data.

The result is a calibrated method, not a new solution or exclusion bound
for the three-dimensional Ising CFT. All quantitative values below either
have an explicit analytic proof in the work notes or are clearly labeled
numerical checks. Standard Wick, Gaussian-state and Christoffel-function
facts are used without a claim of literature novelty.

## Exact mixed-channel test

Take the ordinary three-dimensional free scalar,
\(\langle\phi(x)\phi(y)\rangle=|x-y|^{-1}\), and
\(\epsilon=:\phi^2:/\sqrt2\). For normalized antipodal pair states, Wick
decomposition gives

\[
 v_\epsilon=2v_\phi+w_4,
 \qquad
 K=\begin{pmatrix}A&2A\\2A&4A+B\end{pmatrix},\qquad A,B\succeq0.
\]

Here \(v_\phi\) lies in the two-particle sector and \(w_4\) lies in the
orthogonal four-particle sector. For two configurations,
\(q=r_i r_j\), \(c=n_i\cdot n_j\), set

\[
 s=\frac{4q}{1+q^2-2qc},\qquad
 t=\frac{4q}{1+q^2+2qc}.
\]

Then \(A=s+t\), \(B=s^2+t^2+4st\), for arbitrary noncollinear directions.
The complete reduced four-point functions and their mixed crossing
prefactor are written and checked in [the kernel note](../work/wick-gram.md).

Every bilinear primary has mixed species direction \((1,2)\), so
\((-2,1)\) kills all its residues. Nonetheless
\(\|v_\epsilon-2v_\phi\|^2=B>0\). This is an exact example in which
channel decoupling does not imply an operator identity.

The same fixed free theory also produces arbitrarily small normalized
Gram eigenvalues merely by moving the probes toward the origin:

\[
 1-\frac{\langle v_\phi,v_\epsilon\rangle}
 {\|v_\phi\|\|v_\epsilon\|}
 =\frac32r^2+O(r^4).
\]

Therefore a proposed rigidity diagnostic must fix, or quantitatively
account for, the probe geometry and normalization.

## Primary resolution and a positive control

Energy and rotation spin do not resolve conformal primaries. In the
explicit radial/Legendre normalization, the low-energy coefficients split
as follows:

| Probe sector | Energy and spin | Total coefficient | Scalar descendant | Spin-two primary |
|---|---|---:|---:|---:|
| Ordinary free scalar, two particles | \(E=3,j=2\) | \(64/3\) | \(16/3\) | \(16\) |
| Ordinary free scalar, four particles | \(E=4,j=2\) | \(1280/3\) | \(256/3\) | \(1024/3\) |
| Generalized free scalar, \(\Delta_\phi=3/4\) | \(E=7/2,j=2\) | \(80\) | \(64/5\) | \(336/5\) |

These are residues of explicitly normalized prepared-state kernels, not
OPE coefficients quoted in an unstated conformal-block convention.
Finite Casimir polynomials separate the two multiplicities at each stated
energy; no global bounded-projector claim is made for those polynomials.

For the ordinary free scalar, the even pair-probe spin-two primary
spectrum has stress at dimension three and a four-particle primary at
dimension four. It has no primary in \((3,4)\). **The full theory is not
empty there:** the odd operator \(:\phi T_{\mu\nu}:\) is a primary at
dimension \(7/2\) and can couple to \(\phi\times\epsilon\).

The generalized-free control has a strictly positive even spin-two atom
at \(7/2\), despite obeying the same Wick Gram decomposition. It checks
that a method detects an actual atom instead of enforcing the desired
absence by construction. Generalized free correlators have crossing and
positivity; for \(\Delta_\phi>1/2\), they do not supply the ordinary local
stress tensor assumed in an Ising CFT candidate. They are a control for
the correlator method, not a claimed alternative within that full
local-stress-tensor candidate class.

## Exact tensor spectrum and the sewing failure

The normalized free scalar powers \(\mathcal O_n=:\phi^n:/\sqrt{n!}\)
have three-point coefficients

\[
 C_{abc}=\frac{\sqrt{a!b!c!}}{r!s!t!},
 \qquad r=(a+b-c)/2,\ s=(a+c-b)/2,\ t=(b+c-a)/2,
\]

with zero coefficient unless \(r,s,t\) are nonnegative integers. Dressing
each leg by \(e^{-\tau D}\) gives
\((T_q)_{abc}=q^{(a+b+c)/2}C_{abc}\), \(q=e^{-\tau}\).
The exact Hilbert norm is

\[
 Z(q)=\|T_q\|^2=\frac1{(1-q^2)\sqrt{1-4q^2}},\qquad q<\tfrac12.
\]

At or above \(q=1/2\) this tensor has infinite Hilbert norm. For the
one-leg versus two-leg flattening, all squared Schmidt coefficients are

\[
 s_n^2=Z(q)(1-\zeta)\zeta^n,
 \quad \zeta=\frac{\kappa-1}{\kappa+1},
 \quad \kappa^2=\frac{1+3q^2+4q^4}{(1-q^2)(1-4q^2)}.
\]

Thus the best bipartite rank-\(R\) relative squared error is exactly
\(\zeta^R\). At every fixed coefficient cutoff, all positive \(q\) are
related by invertible diagonal maps, while these norm and error data
change. This explicitly separates unrestricted restriction invariants
from amplitude-sensitive data.

There is a more consequential check. Contracting two dressed tensors
with the ordinary metric puts an extra \(q^N\) on the internal state.
For external degrees \((1,1,2,2)\), two contractions differ by

\[
 S_q-U_q=q^3(1-q)(3q^2-q+1)>0\qquad(0<q<1).
\]

This failure is present before truncation. Recovering the original
Gaussian algebraic sewing requires the inverse internal metric
\(q^{-N}\), which is unbounded, or a derived geometric sewing rule.
Even with the correct undamped metric, an incomplete intermediate cutoff
can fail: cutoff two gives channel values five and two; the omitted
degree-three contribution is three.

These are Gaussian polynomial-algebra checks using genuine CFT
scalar-power coefficients. Derivative operators, descendants and spacetime
block dependence are not included in that small algebra. No violation of
the actual free-field CFT crossing equation is claimed. The corresponding
positive tail estimate and a rigorous coefficient-cutoff bound are given
in [the tensor note](../work/wick-tensor.md).

The source paper's crossing argument has an additional metric issue:
its one-fermion pairing is unimodular, but its inverse norm in the natural
coefficient metric grows at least as \(\binom{2N}{N}\). Its chiral
\(E^{1/2}\) state-counting entropy is also different from the full
three-dimensional scalar \(E^{2/3}\) law. The exact derivation and the
limits of this comparison are in [the source audit](../work/shifted-crossing-audit.md).

## A finite constraint that avoids projector approximation

For a positive measure on energy and a primary-resolving variable
\(x=(E,a)\), define the polynomial moment matrix
\(H_N=\int v_Nv_N^\dagger\,d\mu\). An atom of mass \(w\) at \(x_*\)
satisfies

\[
 \boxed{H_N-wv_N(x_*)v_N(x_*)^\dagger\succeq0.}
\]

For mixed species, use a positive matrix atom \(W\) and replace the
rank-one subtraction by
\((v_N(x_*)\otimes I)W(v_N(x_*)\otimes I)^\dagger\).
This can be optimized jointly with the unknown moments in a crossing
outer relaxation. No theory-dependent approximation polynomial has to be
reused across different CFTs. The scalar and matrix singular cases, the
range condition, and fixed-measure completeness are proved in
[the moment note](../work/spectral-atom.md).

The primary-resolving choice is

\[
 Q=\sum_\mu K_\mu^\dagger K_\mu
 =D(D-3)+J^2-C_2,
 \qquad A_2=Q+(J^2-6)^2.
\]

In a unitary radial representation, \(A_2\ge0\) and its zero space is
the spin-two primary space. Energy and \(A_2\) strongly commute on the
usual conformal spectral decomposition. Joint polynomial probes therefore
use the atom \(x_*=(\Delta_*,0)\). The construction presupposes the actual
representation and required moment domains; arbitrary finite PSD arrays
are only an outer relaxation of them.

The completed finite certificate uses a simpler **energy** measure from
the ordinary free scalar's actual total-rotation spin-two pair state:

\[
 K_2(q)=8\sum_{E=3,5,\ldots}
 \frac{5(E^2-1)}{E(E^2-4)}q^E.
\]

At \(q=1/4\), normalize this measure to one. A degree-eight rational
polynomial, verified with integer arithmetic and an explicit infinite
tail bound, proves

\[
 \mu_{1/4}(\{E=7/2\})<8.17538\times10^{-8}.
\]

Exact absence was already known from the free spectrum; the point of this
calculation is to validate a finite certificate without assuming a
perfect spectral filter. The existing energy-three mass is approximately
\(0.9728029153490119\), and the same hierarchy converges to that nonzero
value. It includes the scalar descendant and is not a pure stress mass.

The remaining distinction is essential: this is a bound from **known
free-field moments**. A uniform interacting exclusion requires maximizing
the candidate atom over an actually defined crossing feasible set, then
certifying that optimization. A point bound at \(7/2\) also does not
exclude a branch at an unknown nearby dimension.

## Verification and next step

The independent Wick enumerator reproduces the mixed kernels and external
prefactors. Four noncollinear configurations agree with the closed Gram
form to \(7.2\times10^{-15}\). Exact symbolic calculations verify the
low-energy splits, the first eleven spin-two angular coefficients, full
Hermite sewing for degrees zero through three, and the stated failure
under incomplete cutoff. A 30-per-leg tensor truncation checks the first
eight squared Schmidt coefficients at \(q=0.1,0.25,0.4\), with maximum
absolute discrepancy below \(1.9\times10^{-13}\). These are numerical
cross-checks of analytic formulas. The atom certificate is separately
verified with exact rational arithmetic.

The next mathematical task is to build a finite mixed crossing
relaxation whose entries are the required joint \((D,A_2)\) moments at
fixed, separated radial configurations. It must pass the ordinary-free
negative control and the generalized-free positive control under their
respective external dimensions, preserve the specified internal metric,
and include any approximation tails. Only after that construction can
one ask for a certified bound on an Ising spin-two atom or interval.

This attempt has not constructed the Ising scaling limit, proved its
non-Gaussianity, or established Ising rigidity.

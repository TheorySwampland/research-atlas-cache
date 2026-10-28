# Shrinking fast tubes and a rank-explicit binary charge source

**Goal.** Continue problem 0070 for the original relative SU(N) BFSS realization: determine whether exact positive square-integrable eigenvalues can have a finite strictly positive accumulation value under the scaling 2N epsilon.

**Route.** Turn the preceding global quartic and Cartesian derivative estimates into a shrinking transverse tube with a strong Hamiltonian cutoff source; keep the fast coordinate inside the exact binary slow-derivative remainder and estimate its mixed moment directly.

**Status.** Two forward analytical derivations are complete on the stated inherited interfaces. No separate independent review has been commissioned. The original point-spectrum target remains unresolved.

**One-sentence conclusion.** A single logarithmically widened shrinking fast tube now pays every fixed radial weight of the original Hamiltonian cutoff source, and the complete binary first-order charge defect is O_B(N^5/R), hence smaller than the mass-window charge scale at R>>N^(11/2), without discarding fast levels.

## 1. A spatially shrinking gate with its full second-order source

The [tube theorem](work/shrinking-fast-tube.md) uses the actual ordered binary split and the complete spectral range P_E of the original Hamiltonian, including continuous packets. Set

\[
\rho=(1+r^2)^{1/2},\qquad
C=4\sqrt{2N(N^2-1)}+E+\tfrac1{32},\qquad T=8C/3.
\]

For the parent ordered-root frame, let tau_j be the actual off-block radius and A=1024N^3. The gap geometry gives rho tau_j^2/A<=V/rho on the exterior r>=1. With a fixed smooth profile F and L>=0 define

\[
\Theta=T+L+(\log\rho)^2,
\qquad \chi_j=F\!\left(\frac{\rho\tau_j^2}{A\Theta}\right),
\]

where F=1 below one and F=0 above two. The retained width is

\[
\boxed{\tau_j^2<2A\{T+L+(\log\rho)^2\}/\rho.}
\]

It tends to zero at infinity at fixed rank: its radial order is (1+log rho)/sqrt(rho). The rank prefactor is a conservative bound, not an optimal Gaussian width claim.

For the actual scalar frame a_j, let sum |a_j|^2<=1 and sum |nabla a_j|^2<=K^2/rho^2. The parent smooth spectral-cut frame has K=O(N^(3/2)); D<=9(N^2-1) is the physical kinetic dimension. The same gate simultaneously gives, for every fixed s>=0,

\[
\boxed{\|(\rho^s(1-\chi_j)a_jP_E)_j\|
\le\sqrt2e^{s^2}e^{-L/4},}
\]
\[
\boxed{\|(\rho^s[Q_\alpha,\chi_j]a_jP_E)_j\|
\le128e^{(s+1)^2}e^{-L/4},}
\]
\[
\boxed{\|(\rho^s[H,\chi_j]a_jP_E)_j\|
\le1024e^{(s+1)^2}(D+K+\sqrt C)e^{-L/4}.}
\]

The last line includes the derivative of the frame a_j as well as both derivatives of the moving spectral projection in the fast gate. It is a strong original-domain Hamiltonian source, not a formal derivative of a charge error. There is no position moment, label-count factor, or fast-vacuum premise.

At E=B/(2N), choosing L=4(M+2) log N makes the new Hamiltonian source O_{B,s}(N^{-M}) for every fixed s. The square-logarithmic width is what permits one and the same gate to pay all fixed radial weights; constants are not uniform as s tends to infinity.

The exact order is retained:

\[
H^\oplus(\chi A_R)-(\chi A_R)H
=\chi(H^\oplus A_R-A_RH)+([H,\chi_j]a_j)_j.
\]

The root-frame source remains. The changed coefficient is not asserted to preserve exact spectral support. The proof also supplies the corresponding spectator-adapted active-child version, always on a genuine low spectral subspace of the complete product.

## 2. The actual binary charge remainder is smaller

The [binary source theorem](work/binary-charge-source.md) retains the original exact slice identity

\[
U_jQ_\alpha U_j^{-1}=E_{j,\alpha}(b)+D^s_{j,\alpha}+\mathcal R_{j,\alpha}.
\]

Here E is the full fast differential expression, including its missing momentum in the original noncommuting order; D^s contains the interacting block charges and the free relative center. No frozen oscillator state is selected.

The new fast moment is

\[
\|(\tau_j^2\chi_ja_jP_E)_j\|\le\sqrt2 AT/R.
\]

It directly controls the fourth fast moment instead of replacing tau^4 by a fixed multiple of tau^2. More importantly, the slow-derivative coefficient retains its actual tau factor. With the original Cartesian gradient the proof obtains

\[
\left\|(\tfrac{\tau_j}{r}\nabla(\chi_ja_ju))_j\right\|
\le c\left\{\frac{\sqrt{ACT}}R
+\frac{K\sqrt{AT}}{R^{5/2}}+e^{-L/4}\right\}\|u\|.
\]

This mixed moment, the actual quadratic fast curvature, and the unchanged spin-density term give the full first-order source bound on the input mass window:

\[
\boxed{\|(
\mathcal T^{\mathrm{lin}}_\alpha\mathcal A_{R,L}
-\mathcal A_{R,L}Q_{N,\alpha})P_{N,B}\|
\le c_B\left\{\frac{N^5}R
+\frac{N^{23/4}}{R^{5/2}}+N^2e^{-L/4}\right\}.}
\]

This holds for every original charge label. The left map is the same for all sixteen labels and retains all original physical symmetry sectors.

At R=N^(11/2) ell_N, ell_N tending to infinity, and L=16 log N, the right side is

\[
c_B\{N^{-1/2}\ell_N^{-1}+N^{-8}\ell_N^{-5/2}+N^{-2}\}
=o(N^{-1/2}).
\]

Existing exterior norm is retained with debit at most 2N^{-8}. The strong original Hamiltonian cutoff source in Section 1 is separately O_B(N^{-2}) at this choice.

## Meaning of the new scale

The N^(11/2) scale belongs to the complete **binary first-order defect with fast variables retained**. It does not replace the old sufficient N^(23/2) scale for separate slow-energy control and subsequent fast-line concentration. A small value of (E+D^s)v can still contain cancellation between its two terms. Squaring the new identity would also require additional differentiated-source and operator-domain estimates that are not asserted here.

The root-core obstruction remains: capture of existing exterior norm is not proof that a hypothetical eigenstate has nonzero norm there. The remaining work is a genuine coercive or dynamical estimate for the retained fast/slow sum, together with control of core versus channel mass. The original exact positive point-spectrum accumulation problem is not solved.

## Record

The [source ledger](source.md) pins the actual source maps and separates inherited inputs from the two new derivations. Only this attempt directory is written. No matrix example, rank scan, routine arithmetic certificate, or independent audit was added. The conclusions are research derivations, not independently certified theorems.

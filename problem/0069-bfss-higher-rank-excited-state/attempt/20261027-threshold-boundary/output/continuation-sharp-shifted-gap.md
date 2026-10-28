# Sharp shifted gap and actual Yukawa transition continuation

Date: 2026-10-28. Continue this attempt after the energy-shifted-fast-gap commit `8898a329c499c8f92636f2f8083da94c92b058f3`. The initial current-main snapshot was `386a3fb62ed8ad79b9be146f568d22519fbe0d0f`. Source BFSS main was checked at `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is modified.

**The original all-rank unbounded positive point-spectrum problem remains unresolved.** This continuation advances the previous nonsharp baseline gap in two different ways: an all-vector local gap centered at the sharp threshold, and an explicit natural-scale gap on the properly supported image of an actual coupling source. Neither is a global reducing complementary inverse.

## 1. The sharp quantum threshold can now be subtracted

The [charged-child bridge](../work/su2-charged-threshold-bridge.md) proves that the sharp SU(2) semiclassical lower bound survives in color representations whose spin tau grows as o(k), while the ordinary angular scale is k. The proof keeps the actual gauge Casimir, which implies that the scaled Gauss moment tends to zero; it does not replace a charged child by a singlet at finite k.

At fast grade j, the full parent gauge and rotation constraints imply

\[
\mu_i\ge\rho_{i+1}-j-2\quad(i=1,2,3),\qquad\tau\le j/2.
\]

Combining the sharp charged-child lower limit on every grade j<=floor(sqrt(k)) with ambient nonnegativity and the oscillator cost on all higher grades yields the following result. Suppose rho^(k)/k tends to (a,b,c,d), c>0, and E_k/k^(4/3) tends to F(b,c,d). Then there are radii

\[
\boxed{k^{1/3}=o(R_k),\qquad R_k=o(k^{4/3})}
\]

such that the entire constrained local scalar-fast-ground complement satisfies

\[
\boxed{q_3[\Psi]\ge(E_k+\sqrt{3/2}R_k)\|\Psi\|^2.}
\]

Under the already identified sharp **full-operator ordinary-sector** exterior theorem, E_k may be the actual sector essential threshold. This closes the preceding O(k^(4/3)) gap between the explicit comparison energy E_rho and the sharp threshold, at a larger but subenergy separation radius.

The proof gives a radius formula in terms of the low-grade spectral deficit D_k and proves D_k=o(k^(4/3)); no explicit convergence rate for D_k is claimed. Thus it is not a theorem that the entire complement already has a sharp-threshold gap at R proportional to k^(1/3). All fast grades and all compensating child colors remain in the estimate.

## 2. An actual original coupling has a fully evaluated transfer budget

The [mixed-Yukawa proof](../work/su3-mixed-yukawa-energy-transfer.md) treats the full term V_Y linear in the off-block position Y. If chi_0(C) is the scalar fast vacuum and omega=sqrt(3/2)|C|, its source is

\[
S_C\psi=V_Y(\chi_0(C)\otimes\psi),\qquad J_C=\sqrt{\omega/192}\,S_C.
\]

A complete bosonic/fermionic contraction, including child and center Clifford directions, gives

\[
\boxed{S_C^*S_C=192I/\omega,\qquad J_C^*J_C=I,\qquad\mathcal N_fJ_C=2J_C.}
\]

This scalar normalization is known exactly, not supplied by a hypothetical Gram lower bound. With h=h_2^amb acting on every child color output and h psi=e psi,

\[
\boxed{J_C^*hJ_C=h-V_{F,2}/24,\qquad
\|(h-e)J_C\psi\|^2=\tfrac23\langle |B|^2\rangle_\psi.}
\]

The exact source eigenstate radius budget is also evaluated:

\[
\langle1+|B|^2\rangle\le
(1+e/\beta_\mu)^2+(8\beta_\mu)^{-1},\qquad
\beta_\mu=\sqrt{3/8}(\mu_2-16\sqrt2+2)>0.
\]

Consequently the downward spectral weight is bounded explicitly by 2 mathfrak M/(3 Delta squared). Uniform weighted graph estimates strengthen this, on mu_2>=c_0 k and e<=E_0 k^(4/3), to

\[
\boxed{\|\mathbf1_{\{h\le e-\Delta\}}J_C\psi\|^2
\le C_N\left(k^{1/3}/\Delta\right)^{2N}}
\]

for every fixed N. The entire charged spectrum, including any continuum, is retained. No exponential bound or uniformity as N tends to infinity is asserted.

## 3. A natural-scale full physical gap on that source image

Radial fast truncation preserves the exact source Gram up to one explicit positive scalar, so it can be normalized exactly. Its fast-vacuum orthogonality is still exact: its fast fermion occupation is one and its bosonic function remains odd. The child spatial cutoff is also paid by the actual eigenfunction localization identity.

For the resulting physical fields in the original scalar-normal chart, including its true density and all derivatives, one obtains

\[
\boxed{q_3[\Psi]\ge(e+\sqrt{3/2}R_0)\|\Psi\|^2,\qquad
R_0\ge\max\{2^{20},4e/(2^{-12}\beta_\mu)\}.}
\]

Here e is the **actual** source child eigenenergy. The radius is O(k^(1/3)) in the stated high-angular energy family, with explicit constants. This estimate is for the complete mixed-Yukawa source image, not for the entire complement. The distinction separates a genuinely evaluated transition result from an unjustified inverse theorem.

The same source algebra also constructs finite polynomial responses to h+omega N_f-e whose error is O_N((k^(1/3)/omega)^N), with no child spectral denominator. This is not yet a response for all terms of the original parent Hamiltonian.

## Research boundary

The two results solve different parts of the downward-transition problem. The all-vector theorem shifts to the sharp threshold at a proven subenergy radius, but has no quantitative radius rate. The actual source theorem has a finer, explicit natural-scale energy width and a full physical source-image gap, but covers one primitive vertex rather than all repeated couplings and returns.

A small transition weight does not exclude a small spectral denominator. The local orthogonality constraint is not a global reducing projection. Ground-graph comparison, projection boundary currents, other shape regions and the complete signed ground-channel interaction remain open. No new parent eigenstate, global exclusion interval or resolution of the all-rank assertion is claimed.

All new work is analytic. Necessary internal checks concerned the full charged Casimir, uniformity over unbounded child labels, exact Clifford/oscillator factors, eigenfunction moment localization, graph-domain powers and the properly supported source normalization. No numerical example, toy spectral model, independent audit, new research script, formal verification or subagent execution is claimed. The prior entry is archived by its exact blob, and earlier proof files remain unchanged. Publication uses an expected-SHA fast-forward of main, without a temporary branch; old branch cleanup remains unexecuted. Provenance is in [source-sharp-shifted-gap.json](../input/source-sharp-shifted-gap.json).

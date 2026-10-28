# Energy-shifted fast-gap continuation

Date: 2026-10-28. Continue the same attempt from `af25b8c402fe12d8b5dd1e74718458ae5aa9d911`. Source main remains `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is modified; the former entry is archived byte-for-byte using its existing Git blob.

**The original all-rank positive point-spectrum assertion remains unresolved.** This continuation proves a local full-operator comparison which keeps the entire child energy with coefficient one. It does not compute a signed interaction on the fast-ground channel or a new eigenvalue.

## Full physical comparison, not merely a tube-position estimate

The [scalar-normal proof](../work/su3-scalar-normal-kinetic-split.md) uses X_i=C_i H_p+B_i+Y_i with C dot Y=0, R=|C|>2^20, |B|<2^-12 R and |Y|<1. Its flag is unique on this region. This scalar-center normal equation is different from the source's full-child true-normal equation and from the preceding covariance projector; the three charts are not silently identified.

The exact moving-slice density is

\[
j=\omega^4\det_{\mathbb R^4}\left(I-\frac{\mathcal B_n}{\sqrt{3/2}R}-\frac{\sum_i|Y_i\rangle\langle Y_i|}{R^2}\right),
\qquad \omega=\sqrt{3/2}R.
\]

The Y-dependent term is retained. Completing the full gauge-metric inverse into positive squares preserves all 27 child derivatives and all 32 transverse derivatives. Only nonnegative center and gauge squares are dropped; the flat-density scalar cost is explicitly bounded by 512/R^2.

Let phi be the actual unitary flat pullback and N_f the complete scalar-center fast occupation. For tube-supported physical fields whose fast component is orthogonal to the scalar-center ground line at each C,B, the original form satisfies

\[
\boxed{q_3[\Psi]\ge\langle\phi,h_2^{amb}\phi\rangle+
\frac34\langle\omega N_f\rangle-2^{15}\langle R^{-2}\rangle.}
\]

Here h_2^amb is the full color-charged child Hamiltonian, not only its gauge-singlet restriction. Its nonnegativity follows from averaging all sixteen child supercharge squares; a single-charge square on a charged child would have an extra gauge term. A fast excitation may carry SU(2) color and require a charged child to compensate it, so retaining these sectors is essential.

The proof keeps the exact quartic block expansion, the entire fast fermion module, the mixed Yukawa multiplier and every oscillator grade. Residual central neutrality makes a nonzero total fast grade at least two. The positive bound is therefore a genuine spectral-vacuum-orthogonality estimate, not a statement that being outside a position tube is equivalent to being in a spectral complement.

## An explicit angular redistribution budget

The [angular proof](../work/su3-angular-fast-gap.md) extends the color-averaged coercivity to all child colors and obtains the smooth envelope

\[
h_2^{amb}|_\mu\ge\frac{3^{4/3}}4(\mu_2-16\sqrt2+2)_+^{4/3}.
\]

For an ordinary parent type rho, fast grade j can lower the necessary child angular coordinate by at most j+2: mu_2>=rho_3-j-2. All fast bosonic and fermionic creation weights and the center Clifford factor are retained. Thus, with

\[
t=(\rho_3-16\sqrt2)_+,\quad E_\rho=\frac{3^{4/3}}4t^{4/3},\quad v_\rho=(3t)^{1/3},
\]

one has, in the same full physical constrained tube,

\[
\boxed{q_3[\Psi]\ge E_\rho\|\Psi\|^2+
\langle(3\omega/4-v_\rho)N_f\rangle-2^{15}\langle R^{-2}\rangle.}
\]

At R>=R_0>=max{2^20,8v_rho/[3 sqrt(3/2)]}, this is at least

\[
\left(E_\rho+\tfrac12\sqrt{3/2}R_0\right)\|\Psi\|^2.
\]

The relevant power in this explicit-baseline gap is R_0 of order rho_3^(1/3), not the absolute child energy of order rho_3^(4/3). No quantum exterior-threshold theorem or unknown whole-band moment constant enters this bound.

## What remains genuinely open

E_rho is an explicit lower comparison energy, not the actual eigenvalue e of a selected child or the sharp sector threshold. For arbitrary e the proved gap still contains e-E_rho. The stronger operator-valued inequality instead pays only the *actual downward child-energy budget*, when such a budget has independently been established. No such bound is assumed for all input vectors.

The vacuum condition is imposed on zero-extended fields. Its closure defines a constrained local Dirichlet form, not a reducing part of the full parent Hamiltonian. Applying the vacuum projection to a localized vector can create tails and boundary currents; these must still be paid before a global Feshbach inverse is available. Nor is the scalar-center ground projection identified with the interacting corrected ground graph.

The fixed-window source already contains a fifth-order normal form and response; it is not repeated here. The next task is to control downward transitions of the complete charged child spectrum uniformly in the high-energy window and combine that control with the actual ground graph, chart currents and other shape regions. The sign of the remaining quantum binding correction is still unknown.

This is analytic exploration with necessary internal algebra and domain checks, not an independent audit. No numerical example, quantum diagonalization, new research script, formal verification or subagent execution is claimed. Previous reports and proofs remain unchanged. No temporary branch is created and no deletion of the previously pending branches is claimed. Provenance is in [source-energy-shifted-fast-gap.json](../input/source-energy-shifted-fast-gap.json).

# Uncompressed force repulsion continuation

Date: 2026-10-28. Continue this attempt after `a45554581d009f8aefe8dfa4358499d362c9d39c`. Initial remote main was `7b6a3310fb9d36d07a3cd8be5a0e9bc171b434f1`; the source BFSS main was checked and remains `104716666422a5bb310d009b335baf713fea58a5`. Only this attempt is changed.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved.** This continuation settles an uncompressed sign problem for the complete fifth-order force Hamiltonian in a high-angular regime. It does not transfer that lower bound to the full parent Hamiltonian or construct a new eigenstate.

## 1. An instantaneous uncertainty inequality, without stationarity

The [coherent force proof](../work/su2-coherent-force-coercivity.md) retains the complete physical or color-charged SU(2) child. On the sum of ordinary types mu_2>=ell>14, set

\[
\begin{gathered}
L_\ell=8+\max\{0,\lceil\ell-6\rceil\},\qquad
D_\ell=625/4+(\sqrt{2\ell^2+12\ell}-\sqrt{78})_+^2,\\
\chi_\ell=1-256/L_\ell^2,\qquad
K_\ell=(3L_\ell^2D_\ell\chi_\ell^2/32)^{3/2}.
\end{gathered}
\]

Optimizing the color-averaged transverse oscillator estimate before adding Yukawa, then using the independent angular/radial inverse-square bound, gives for every normalized coherent vector

\[
\boxed{\langle U\rangle\langle T\rangle^2\ge3L_\ell^2D_\ell/32,
\qquad \langle T\rangle\le\langle h\rangle/\chi_\ell.}
\]

The exact force polynomial and the full Clifford Yukawa norm consequently imply

\[
\boxed{\langle\mathcal M\rangle\ge
K_\ell/\langle h\rangle^3-24,
\qquad \mathcal M=(|\nabla U|^2+V_F(\nabla U))/4.}
\]

There is no eigenstate equation, virial identity or time averaging here. It controls actual cross-energy coherence, and also allows arbitrary compensating child color. The earlier same-energy and finite-time force-sign theorems are preserved with their different scopes.

## 2. The entire complementary child spectrum is paid by energy

Taking the tangent to the convex scalar function E^{-3} yields, for every Lambda>0, the linear **full-space** form inequality

\[
\boxed{\mathcal M+\frac{3K_\ell}{\Lambda^4}h
\ge\left(\frac{4K_\ell}{\Lambda^3}-24\right)I.}
\]

This is the crucial additional step. An instantaneous low-window compression alone would still leave uncontrolled leakage. The displayed inequality has no window projection at all: arbitrarily high child energies, every off-energy matrix element and all returns through those states are retained.

## 3. A complete-model repulsive barrier at the lowest channel energy

The [uncompressed-model proof](../work/su3-uncompressed-force-repulsion.md) considers

\[
\mathsf H_a=T_C+h+a(C)\mathcal M,
\qquad a\ge0.
\]

Let e_* be the lowest allowed child-channel energy, choose Lambda>=e_*, and put

\[
\nu=3K_\ell/\Lambda^4,\qquad\gamma=K_\ell/\Lambda^3-24.
\]

Whenever gamma>0 and nu a<=1, the exact closed model form satisfies

\[
\boxed{\mathsf H_a\ge T_C+e_*+\gamma a(C).}
\]

No center kinetic energy is lost and no center connection is introduced. In particular the complete model has no subthreshold spectrum and no L2 eigenvalue at e_*. This is not a point-spectrum exclusion interval for the original SU(3) operator, and it says nothing about embedded levels above e_*.

For the entire ordinary-parent ground-channel coefficient sector, the necessary child constraint mu_2>=rho_3-2 supplies ell. The identification of e_* with the parent essential threshold retains the pinned full-operator exterior theorem as a separate premise; the model estimate itself does not require it.

On a fixed positive-threshold ray rho/k->(a,b,c,d), c>0, choose Lambda=E_0 k^{4/3} above the channel bottom. Then gamma is of order k^2 and nu is of order k^{2/3}. At the actual outer coefficient a(C)=(sqrt(3/2)R)^{-5} and separated radius R=k^{1/3}L,

\[
\boxed{\nu a=O(k^{-1}L^{-5}),\qquad
\gamma a\asymp k^{1/3}L^{-5}.}
\]

All finite-weight constants are displayed in the proof. The model-only sufficient radius is R>=nu^{1/5}/sqrt(3/2); the larger physical chart and normal-form validity requirements must still be imposed. A selected higher child eigenenergy cannot replace the lowest allowed e_* in this statement.

## Boundary and research decision

Within the complete fifth-order force Hamiltonian, the possibility that coherent or repeated child transitions reverse the repulsive lower-threshold sign has been removed in the specified high-angular regime. This does not eliminate fast excitations from the original parent or supply a global Feshbach inverse. The actual order-six remainder is still only controlled on its stated finite-source class, not by a uniform relative-form bound at the positive scale k^2 R^{-5}. The corrected fast graph, projection and chart currents, and other configuration regions remain separate obligations.

The useful next target is that **physical relative remainder**, rather than another finite-window averaging construction or another small-denominator estimate within this force model. The previously obtained charged sharp-threshold gap and the actual mixed-Yukawa transfer identities remain complementary ingredients; neither is silently promoted to a global inverse here.

The proof is analytic and adds no numerical example, spectrum sampling, research script, independent audit, formal verification or unavailable subagent execution. Necessary internal checks concern the kinetic normalization, the unrestricted oscillator parameter, tangent direction, closure of the full forms and the distinction between the complete coefficient model and the original parent. Prior proof files and reports are unchanged; the previous entry is archived by its existing blob. Provenance is in [source-uncompressed-force-repulsion.json](../input/source-uncompressed-force-repulsion.json). Publication uses an expected-SHA main update, creates no temporary branch and makes no claim of deleting the old pending branches.

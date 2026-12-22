# Uncompressed repulsion for the complete fifth-order binary force model

Date: 2026-10-28. Continuation after the sharp shifted-gap and actual Yukawa-transition results.

**Scope:** an exact lower bound for the full-child moving-force Hamiltonian, with every child energy and every off-energy matrix element retained. It is stronger than positivity of a selected point-window matrix or a positive time average. The force Hamiltonian is the specified fifth-order normal-form model, not the original SU(3) parent operator. The latter still has higher-order, fast-graph and chart-current obligations.

## 1. Full coefficient space and theorem

Let h be the original SU(2) child Hamiltonian, physical or ambient as appropriate, with the complete child Clifford carrier and the full center Clifford spectator. Write

\[
\mathcal M=\tfrac14\bigl(|\nabla U|^2+V_F(\nabla U)\bigr),\qquad
\mathsf H_a=-\tfrac12\Delta_C+h+a(C)\mathcal M.
\tag{1}
\]

a is a bounded, nonnegative radial scalar. It may be the actual coefficient (sqrt(3/2)|C|)^{-5} outside an inner smoothing. Because M>=-12I, (1) is defined by the closed sum of the nonnegative forms of T_C+h and a(M+12), minus the bounded multiplier 12a. No child energy window is removed in this definition.

Choose a nonzero closed coefficient subspace satisfying the following properties: it is preserved by h, M and radial center multipliers; its child angular support consists entirely of ordinary labels mu_2>=ell>14; and

\[
h\ge e_*I,\qquad 0<e_*\le\Lambda.
\tag{2}
\]

Here e_* can be the exact bottom of the allowed child channels and Lambda is any certified upper bound for it. The application below uses the entire ordinary-parent coefficient sector, not a finite set of child eigenstates. The lower bound (2) is understood on that coefficient space; multiplication by radial functions preserves it.

Use the explicit constants L_ell,D_ell,chi_ell,K_ell from [instantaneous coherent force coercivity](su2-coherent-force-coercivity.md), equation (4), and set

\[
\nu=\frac{3K_\ell}{\Lambda^4},\qquad
\gamma=\frac{K_\ell}{\Lambda^3}-24.
\tag{3}
\]

Assume

\[
\boxed{\gamma>0,\qquad 0\le\nu a(C)\le1\quad\text{a.e.}}
\tag{4}
\]

Then the complete moving-force form obeys

\[
\boxed{\mathsf H_a\ge T_C+e_*+\gamma a(C).}
\tag{5}
\]

In particular it has no spectrum below e_*, and e_* itself is not an L2 eigenvalue on the full center space (or on an exterior center domain with Dirichlet boundary). This is an assertion about (1), not a physical-parent spectral exclusion interval. No assertion about embedded point spectrum above e_* is made.

### Proof with all child returns included

The companion proves the full form inequality

\[
\mathcal M+\nu h\ge\left(\frac{4K_\ell}{\Lambda^3}-24\right)I.
\tag{6}
\]

Multiply by a(C), which commutes with child differentiation, and retain the original center kinetic term unchanged:

\[
\mathsf H_a\ge T_C+(1-\nu a)h+
 a\left(\frac{4K_\ell}{\Lambda^3}-24\right).
\tag{7}
\]

Since 1-nu a is nonnegative and preserves the selected constraints, (2) can be applied to its square-root-weighted field. Thus the right side is at least

\[
T_C+e_*+a\left[\left(4-3e_*/\Lambda\right)
K_\ell/\Lambda^3-24\right]\ge T_C+e_*+\gamma a.
\]

This proves (5). It does not estimate or discard P_W M(1-P_W); there is no P_W anywhere in (6)--(7). High-energy components pay for any negative force expectation through the same h appearing with coefficient 1-nu a. Arbitrarily repeated transitions among the retained child energies are therefore already covered by a lower bound on the complete operator, rather than a perturbative series in their resolvents.

The passage to the closed form follows from the companion's common-core argument, or directly by closing the nonnegative sums after adding bounded constants. For an eigenvector at e_*, (5) would force its complete center gradient to vanish. A center-constant function cannot be nonzero in L2 over R9; the same conclusion holds on an exterior Dirichlet domain. Hence the threshold point is not an eigenvalue of this model. This last observation does not exclude positive-energy parent states elsewhere.

## 2. Instantaneous spectral compression is also controlled

As a simpler consequence, if P_{<=Lambda} is the exact low-energy spectral projection of h within the high-angular subspace, then

\[
\boxed{P_{\le\Lambda}\mathcal M P_{\le\Lambda}
\ge\gamma P_{\le\Lambda}}
\tag{8}
\]

as a form. This includes all cross-energy coherence and does not require the projection to have finite rank. The proof uses the companion's mean-energy inequality. Unlike the older finite-time averaging result, no dilation norm, averaging time or inverse spacing is used.

Equation (8) alone would not justify (5): deleting its complementary output would leave the old leakage problem. The extra content is the uncompressed affine inequality (6), which controls that output with child energy. Neither (5) nor (8) removes any fermion parity or charged sector allowed in the chosen space.

## 3. Actual ordinary-parent channel and its threshold

For the scalar-fast-ground binary channel, take the complete coefficient Hilbert space

\[
L^2(\mathbb R_C^9)\otimes\mathscr H_{2,phys}\otimes F_{16,cen}
\]

and its ordinary Spin(9) isotypic component rho. The entire physical singlet child is used here because the scalar fast ground is a residual-gauge singlet; the companion's ambient extension remains available when a charged spectator is separately specified. h and M are child rotation scalars, so this ordinary component and its center-radial localizations are reducing for the model.

The previously recorded Spin(9) to Spin(8) branching and the complete center Clifford weights give the necessary condition

\[
\mu_i\ge\rho_{i+1}-2\quad(i=1,2,3)
\tag{9}
\]

for every participating child ordinary type. Thus ell=rho_3-2 is a valid uniform choice whenever rho_3>16. Condition (4), not that angular condition alone, determines when the new force bound is positive.

Define tau_rho to be the infimum of the spectra of h over the exact allowed coefficient channels. This is a definition within the reference Hilbert space, retaining all radial child excitation and every allowed representation. For the model, e_*=tau_rho in (2) needs no parent exterior theorem.

The pinned source's [sharp ordinary-sector threshold theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md), equation (4), and its full-operator exterior premises additionally identify this channel infimum with the actual parent essential bottom in the specified high ordinary sectors. That identification is a substantive inherited research premise, not a consequence of the force-model inequality. Ordinary labels are not re-labelled as superspin.

Consider a fixed positive-threshold ray

\[
\rho^{(k)}/k\longrightarrow(a,b,c,d),\quad c>0.
\]

The source threshold result gives tau_rho/k^{4/3}->F(b,c,d). Choose any fixed E_0>F(b,c,d) and Lambda_k=E_0 k^{4/3}; this is an upper comparison for tau_rho for all sufficiently large k. The new constants obey

\[
\begin{aligned}
K_{\ell_k}&=\frac{3\sqrt3}{64}c^6k^6(1+o(1)),\\
\gamma_k&=\frac{3\sqrt3 c^6}{64E_0^3}k^2(1+o(1)),\\
\nu_k&=\frac{9\sqrt3 c^6}{64E_0^4}k^{2/3}(1+o(1)).
\end{aligned}
\tag{10}
\]

The finite-k constants remain exactly (3), so no unspecified rate is needed once an upper comparison Lambda is supplied. A quantitative finite-k upper bound for tau is a separate input; its asymptotic availability is not advertised as an explicit convergence rate.

## 4. The physical outer coefficient and scale

Put s=sqrt(3/2). On an exterior center domain R=|C|>R_0 take a(C)=(sR)^{-5}. Condition (4) is guaranteed by the explicit radius requirement

\[
\boxed{R_0\ge s^{-1}\nu^{1/5}.}
\tag{11}
\]

For a globally defined model one may instead choose a nonnegative smooth radial coefficient which is zero for R<=R_0, agrees with (sR)^{-5} for R>=2R_0 and is bounded by (sR_0)^{-5} in between. The same sufficient radius works, and all derivatives of the smoothing are irrelevant to (5) because no center-dependent unitary transformation is made.

In the regime (10), the lower-bound requirement (11) grows only as k^{2/15}. This is a sufficient condition for the **force model**, not a claimed radius of validity for the physical normal form. The latter still needs separated clusters, so one should impose its larger geometric conditions as well.

In particular, at the natural child radius times a fixed or increasing separation factor,

\[
R=k^{1/3}L,
\]

one has

\[
\boxed{\nu_k a(C)=O(k^{-1}L^{-5}),\qquad
\gamma_k a(C)\asymp k^{1/3}L^{-5}.}
\tag{12}
\]

Thus the complete force model has a positive energy shift on the expected subleading scale while the energy fraction paying for all child mixing is only O(k^{-1}L^{-5}). A natural-scale conclusion here does not require the slower, presently unquantified sharp-threshold deficit from the fast-complement theorem: it is a different estimate on a different operator.

## 5. What changed, and what did not

The inherited [fifth-order normal form](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-fifth-order-normal-form.md), equation (15), leaves T_C+h+m^{-5}M with an order-six finite-source remainder. The older [outer-average theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-window-outer-average.md) controlled a prepared finite point window and explicitly charged its off-window output to a negative complementary term. Its propagated version controlled a fixed prepared window by a regularized response. All those results are preserved.

The present deduction changes the sign argument: in a high-angular regime it needs neither stationarity nor time averaging, and the exact model inequality retains the whole child Hilbert space from the outset. Within that model, repeated child transitions cannot overturn the displayed lower threshold and repulsive term. A near-degenerate child level is not a special case, because no child spectral denominator occurs.

This does not settle the sign of the original parent's complete effective energy. The fifth-order source comparison is not an unrestricted relative-form estimate uniform over all high-energy coefficient fields, and its order-six remainder has not here been bounded below by a small fraction of gamma_k a. The physical corrected fast graph, its complementary states, the chart and projection currents, and other shape regions still require a joint estimate. They are not included in (1) merely by referring to it as a normal form.

Also, e_* is the **lowest allowed channel energy**, not an arbitrary selected higher child eigenvalue. Formula (5) cannot be used to create a positive complementary inverse at an arbitrary excited e>e_*. Nor does absence of subthreshold spectrum in the model exclude embedded point spectrum above its threshold, fixed-label high-radial states, or another gauge rank.

## Research consequence and evidence

The open force-model leakage condition has been removed in the stated high-angular regime by a full form bound, not replaced by an unknown small-denominator estimate. The remaining parent-level task can now be stated more narrowly: control the actual normal-form remainder and ground/complement coupling relative to the explicit positive scale k^2R^{-5}. The already obtained sharp local fast-complement gap and exact Yukawa-transfer identity remain complementary inputs, not silently combined into a global inverse.

This is an analytic deduction from the companion's explicit angular uncertainty inequality and the pinned normal-form coefficient. No numerical example, extra quantum diagonalization, new research script, independent audit or unavailable subagent execution was used. Previous proof files and reports are unchanged. The original fixed-rank, all-rank positive point-spectrum assertion remains unresolved.

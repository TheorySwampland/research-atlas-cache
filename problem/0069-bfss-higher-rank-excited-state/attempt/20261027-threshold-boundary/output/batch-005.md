# Batch 005: frozen physical preparation and energy/rank selection

Date: 2026-10-28. This continues the same attempt after [batch 004](batch-004.md), merged at [b75706edfd24015461bc140dfbe498524b037dce](https://github.com/TheorySwampland/research-atlas-cache/commit/b75706edfd24015461bc140dfbe498524b037dce). Source BFSS main was checked again and remains `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. All changes are inside this attempt.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved.** The new estimate concerns a large, spectrally selected physical input subspace and selected energies. It does not cover the entire preceding fixed zero-average space, all test energies, or the physical source-input complement.

## Main change

The preceding batch strongly suppressed the nominal free radiation but left the actual physical comparison open. This batch obtains an actual full-physical estimate by a different route: freeze one compact preparation, verify that it remains admitted over a small observation-energy interval, and apply the positive energy integral of the full resolvent. No wave-operator convergence rate, absence of parent atoms, or higher-rank eigenfunction decay estimate is needed for this deduction.

The central bridge is the uniform admission of the *same* physical input while the observation energy changes. Averaging the old moving preparation directly would be invalid; the full note includes an explicit moving-input counterexample.

## Precise theorem

The [proof](../work/frozen-preparation-energy-selection.md) retains the original parameters

\[
p=1+M,\quad M\ge1,\quad L=2^{4835}p,\quad
s=2^{40}+8\log(2p),\quad
\zeta=2^{-19500}\sqrt M\,p^{-5},\quad
\kappa_*=2^{-14672}p^{-4}.
\]

Freeze the original complete cube maps \(U_*,T_*\) at carrier energy \(E_*=3M/4\). Their input dimension is \(d=2^{15}N^{18}\ge2^{51}\). The physical correction and full positive Gram are also frozen. The actual first-order charge bound improves, before coarse rounding, to

\[
\|(Q-\sqrt{E_*})U_*\|<\frac{\sqrt s}{384L}.
\]

For the interval \(J_M\) centered at \(E_*\) with length

\[
\Gamma=\frac{\sqrt s\sqrt M}{64L},
\]

the same input satisfies the original charge-admission budget at every observation energy. The original weak and central sources remain non-small on it, and the full-physical source-response error is still below \(\kappa_*/256\).

The finite positive response matrix is

\[
\mathsf A(E)=U_*^*B_E^*B_EU_*+T_*^*G_E^*G_ET_*,
\quad B_E=\zeta(H_3-E-i\zeta)^{-1},\quad
G_E=\zeta(K-E-i\zeta)^{-1}.
\]

Standard spectral calculus gives \(\int_{\mathbb R}\mathsf A(E)dE=2\pi\zeta I\), including all physical point and continuous spectrum. At the fixed parameters, \(\zeta/(\Gamma\kappa_*)\le1/128\). Consequently, on a measurable set occupying more than \(57/112\) of \(J_M\), the matrix spectral cut \(P_E=\mathbf1_{[0,\kappa_*/5]}(\mathsf A(E))\) has rank at least \(d/2\ge2^{50}\) and obeys

\[
\boxed{\|B_E(U_*-W_{\rm C}T_*)P_E\|^2\le\frac25\kappa_*<\frac{49}{100}\kappa_*.}
\]

This proves a full physical comparison bound on the selected directions, not just a bound on the free component. Both positive terms of the previous comparison decomposition are retained.

Normalizing the original weak- and central-source images of these inputs gives physical isometries of rank at least \(2^{50}\) with

\[
\boxed{\|B_EV_{\rm weak}(E)\|<\frac{83}{160}\sqrt{\kappa_*},\qquad
\|B_EV_0(E)\|<\frac{389}{640}\sqrt{\kappa_*}.}
\]

Both squared bounds are strictly below the original half-margin \(\kappa_*/2\). Source Grams are normalized on their actual selected ranges, not commuted through coefficient restrictions.

## Fixed-subspace interval and certification route

A good energy can be chosen in the middle half of \(J_M\). Holding its coefficient projection fixed, the comparison and complete source bounds persist throughout an interval of explicit half-width

\[
h_M=\frac{\zeta\sqrt{\kappa_*}}{64}
=2^{-26842}\sqrt M\,p^{-7}.
\]

The fixed-subspace comparison norm there is below \(109\sqrt{\kappa_*}/160<7\sqrt{\kappa_*}/10\). The location of this interval has not been computed.

The note also supplies a nonreal-resolvent residual test for a chosen energy and subspace. If global-domain approximate resolvent columns have stacked residual norm at most \(\eta\), then their normalized stacked responses differ from the true ones by at most \(\eta\). If the computed response has norm at most \(a_0\), its Gram error is at most \(2a_0\eta+\eta^2\), plus finite integration error. This gives a finite sufficient matrix test without constructing the physical wave operator numerically. Full residual bounds, including any boundary or discretization defect, remain necessary.

## Validation and limitation

The standard-library [exact script](../script/check-energy-selection.py) was run with `uv run --offline`; [its output](energy-selection-certificate.json) checks the charge margin, interval inclusion, energy-measure/rank budgets, normalized-source constants, stable interval constants and a synthetic eight-dimensional diagonal residual certificate. The uploaded script blob equals the locally executed script blob. These are arithmetic and algebra checks, not BFSS numerical spectral computation or an independent audit of the inherited physical estimates.

The good energy and projection involve genuine full-operator data and have not been numerically exhibited. The selected directions need not form full supersymmetry multiplets or a reducing Hamiltonian sector. Bad energies and discarded directions can contain every actual parent eigenstate; a positive-measure good set cannot settle point-spectrum existence or absence. The original prescribed-energy fixed-space comparison, discarded prepared directions, full source-input complement, core-tail nonzero margin and allowed threshold-flux blocks remain open.

The immediate next task is either to locate and certify an actual selected interval using full residual data, or to control the discarded directions in a way tied to the original spectral question. Re-optimizing the already tiny nominal free-radiation constant is not the missing step.

# A nonvanishing local charge budget and a low-energy Gram bound

## Result

The new [extensive off-diagonal estimate](local-singlet-offdiagonal.md) removes the rank loss in the preceding finite-window charge diagnostic. At fixed rank multiplier and fixed extensive Fock cutoff, a state with energy density below the local-singlet gap must carry a **strictly positive, rank-independent probability outside local singlet support**. This holds for arbitrary joint states, including target physical singlets.

It also gives an explicit one-sided joint inequality for the Gram matrix and projected energy of an actual target Gauss projection. This is a lower constraint, not the upper transported-energy comparison required for a successful amplification. The result does not exclude a genuinely charge-coupled rank map.

All finite-window conclusions below hold for `m>=0`. The passage to the full physical spectrum or Gibbs state requires a fixed `0<m<=1` and the earlier high-number/Fock approximation. No mass-uniform or massless continuum conclusion is inferred.

## Finite-window theorem

Use the notation of the companion note: `M=qn`, `n,q>=2`, `L=ceil(KM^2)`, `K>=1`, `K_L=mathsf P_L H_(M,m)^amb mathsf P_L`, and the local product-singlet projection `P`, restricted to this finite ambient space. Put `Q=I-P` and
\[
\kappa=\kappa_q=\frac{27}{4}e^{-6}(1-q^{-2})q^{-4/3},
\qquad \Lambda=\Lambda_{q,K}
=144q^2(q^2+1)^4(2K+10)^2+8\sqrt{K+5}.
\tag{1}
\]
The three inputs are
\[
K_L\succeq0,\qquad PK_LP\succeq\kappa M^2P,
\qquad \|QK_LP\|\le\Lambda M^2.
\tag{2}
\]
The middle input is the eighth-batch [local singlet tensor gap](local-singlet-tensor-gap.md). Finite Hermite local-singlet vectors belong to its closed form domain, including the stated massless Friedrichs realization: multiply them by local-invariant radial smooth cutoffs to approximate them in the polynomial form norm. The last input is the new companion theorem; unlike the old `O(M^3)` bound, it concerns only the off-diagonal block. Ambient positivity is the spin-traced BFSS supercharge identity, with the positive scalar mass retained.

For any scalar `a` with `0<a<kappa`, define
\[
d_a=\Lambda^2/a,\qquad c_a=\kappa-a+d_a>0.
\]
Cauchy--Schwarz and `2 Lambda uv<=a u^2+(Lambda^2/a)v^2` in the `P,Q` decomposition prove the operator inequality
\[
\boxed{\frac{K_L}{M^2}\succeq (\kappa-a)P-d_aQ
=c_aP-d_aI.}
\tag{3}
\]
The `QK_LQ` term is nonnegative, and has not been replaced by an assumed small operator. Thus (3) remains valid in high-dimensional windows with large diagonal energy.

For any normalized density matrix `tau` in this window, set
\[
e_\tau=M^{-2}\operatorname{Tr}(K_L\tau),\qquad
w_\tau=\operatorname{Tr}(Q\tau).
\]
Equation (3) gives
\[
\boxed{w_\tau\ge\frac{(\kappa-a-e_\tau)_+}{c_a}.}
\tag{4}
\]
In particular, if `0<=e_tau<=e<kappa`, choose `a=(kappa-e)/2` and obtain
\[
\boxed{
w_\tau\ge\delta_{q,K}(e),\qquad
\delta_{q,K}(e)=\frac{(\kappa-e)^2}{\kappa^2-e^2+4\Lambda^2}>0.
}
\tag{5}
\]
All constants are explicit and independent of `n,m`. They are conservative and depend strongly on `q,K`. This improves the eighth-batch `O(M^{-2})` necessary weight to a nonvanishing bound at fixed `q,K,e`.

The word charge refers to the **local source-copy gauge representations** under the tensor coordinate map. It is not charge under the target Gauss law. The inequality is entirely compatible with `tau` being a target `SU(M)` singlet. Nor does it imply that a positive fraction of color degrees of freedom are charged, or that a charge Casimir has a specified extensive scale.

## Marginal separation

Pull `tau` back through the tensor coordinate identification and let `tau_mu` be its source-copy marginals, with the auxiliary factor unrestricted. Write
\[
w_\mu=\operatorname{Tr}[(1-\Pi_{n,\mu}^s)\tau_\mu].
\]
The local projections commute, so their union bound gives
\[
w_\tau\le\sum_{\mu=0}^{q^2-1}w_\mu.
\]
For any singlet-supported comparison densities `sigma_mu`, the two-outcome measurement by `Pi_(n,mu)^s` gives
\[
\|\tau_\mu-\sigma_\mu\|_1\ge2w_\mu.
\]
Consequently, in the regime of (5),
\[
\boxed{
\sum_\mu\|\tau_\mu-\sigma_\mu\|_1\ge2\delta_{q,K}(e),
\qquad
\max_\mu\|\tau_\mu-\sigma_\mu\|_1
\ge\frac{2\delta_{q,K}(e)}{q^2}.
}
\tag{6}
\]
This quantitatively strengthens the previous exact-support obstruction: low-energy target states cannot even have *all* their source-copy marginals approach singlet-supported states in trace norm. The statement allows arbitrary correlations and arbitrary auxiliary states. It does not identify which copy has the requisite weight or prohibit invariant marginals containing charged irreducible representations.

## The whole low-energy space and its filtered Gram matrix

Let `Pi=Pi_M^s` be the target singlet projection restricted to the window. It commutes with `K_L`. For `e<kappa`, define the actual finite physical low-energy projection
\[
S_e^L=\Pi\,\mathbf1_{[0,eM^2]}(K_L).
\tag{7}
\]
Compress (3) to `S_e^L` and choose the value of `a` used in (5). Then
\[
\boxed{S_e^L P S_e^L\preceq(1-\delta_{q,K}(e))S_e^L.}
\tag{8}
\]
This is an operator statement on the entire low-energy subspace, without an eigenvector count or a gap between adjacent low-energy levels. If that subspace is zero the assertion is vacuous.

The nonzero singular values of `P S_e^L` and its adjoint coincide, so (8) implies
\[
P S_e^L P\preceq(1-\delta_{q,K}(e))P.
\]
For any isometry `J:E -> P mathscr E_L`, the energy-filtered target-singlet Gram matrix therefore satisfies
\[
\boxed{G_e:=J^*\Pi\,\mathbf1_{[0,eM^2]}(K_L)\Pi J
\preceq(1-\delta_{q,K}(e))I_E.}
\tag{9}
\]
The unfiltered Gram matrix `J^*Pi J` need not obey this bound: its image may contain high-energy local singlets. In particular, (9) is not a lower success-probability bound and gives no condition number or kernel-dimension estimate.

## A joint Gram/energy form inequality

In the same finite window, take any isometry `J:E -> P mathscr E_L` and define exactly as in the preceding [transport target](charged-tensor-transport-budget.md#exact-target-singlet-compression-target)
\[
G=J^*\Pi J,\qquad A=J^*\Pi K_L\Pi J.
\tag{10}
\]
Let `E_0=(ker G)^perp`. The polar isometry and its transported Hamiltonian are
\[
U=\Pi JG^{-1/2},\qquad
\widetilde H=U^*K_LU=G^{-1/2}AG^{-1/2}.
\tag{11}
\]
All inverses are confined to `E_0`. The range of `J` lies in `P`, hence `P>=JJ^*`. Moreover
\[
J^*U=G^{1/2},\qquad U^*PU\succeq U^*JJ^*U=G|_{E_0}.
\tag{12}
\]
Conjugating (3) by `U`, and using `c_a>0`, yields
\[
\boxed{\frac{\widetilde H}{M^2}\succeq c_a G-d_aI_{E_0}.}
\tag{13}
\]
Equivalently, on the full finite source space,
\[
\boxed{\quad A\succeq M^2(c_aG^2-d_aG),\qquad0<a<\kappa.\quad}
\tag{14}
\]
The extension to `ker G` is exact: `Pi J` vanishes there, so both `A` and `G` vanish on that kernel. This is a genuine joint inequality for the actual Gauss Gram matrix and the actual projected interaction, not an inequality for `J^*K_LJ` substituted for them.

For any source density `sigma` supported on `E_0`, (13) implies
\[
\operatorname{Tr}(G\sigma)
\le\frac{M^{-2}\operatorname{Tr}(\widetilde H\sigma)+d_a}{c_a}.
\]
Thus an output energy density at most `e<kappa` forces
\[
\boxed{\operatorname{Tr}(G\sigma)\le1-\delta_{q,K}(e).}
\tag{15}
\]
If the energy upper bound holds as a form on an entire source subspace, the corresponding compression of `G` has the same upper bound. There is no assumption that `G` commutes with the reference source Hamiltonian.

Equations (13)--(15) do **not** close the amplification problem. The needed energy upper inequality remains
\[
A\preceq G^{1/2}(H_{\rm ref}+o(M^2))G^{1/2},
\tag{16}
\]
with the correct reference entropy amplification and thermal control of the discarded kernel. Nothing above proves (16). A fixed loss of projection probability only has a bounded logarithm and can be negligible after division by `M^2`; it cannot by itself rule out thermodynamically efficient postselection. The new lower constraint states that such postselection must genuinely change local charge support and cannot be close to an identity map on the low-energy part.

## Full positive-mass low-energy space

There is a continuum consequence independent of thermal heat estimates. Fix `q`, `0<m<=1`, and `e<kappa`. Let
\[
S_e=\mathbf1_{[0,eM^2]}(H_{M,m}^{s})
\]
be the full physical spectral projection, extended to the ambient space. The sixth-batch [high-number spectral tail](high-number-spectral-tail.md#guard-band-ritz-comparison) supplies a sufficient fixed `K=K(m,e)>=1` and, for all sufficiently large `M`, an isometry
\[
V_L:S_e\mathcal H_M^s\longrightarrow\mathsf P_L\mathcal H_M^s
\]
with
\[
\|V_L-\iota_{S_e}\|\le\varepsilon_M,\qquad
M^{-2}\|V_L^*K_LV_L-H_{M,m}|_{S_e\mathcal H_M^s}\|\le\varepsilon_M,
\qquad \varepsilon_M\le C e^{-cM^{3/2}}.
\tag{17}
\]
A one-time increase of the fixed cutoff coefficient absorbs the earlier four-level guard band and rounding. Equation (17) follows from that result's polar-map estimate, not from a sum of individual eigenvector tails.

Use (4) with fixed `a=(kappa-e)/2` on `V_L psi`, for any unit vector `psi` in `S_e`. Its energy density is at most `e+epsilon_M`. The expectation of the bounded projection `Q` changes by at most `2epsilon_M` between `psi` and `V_L psi`. Therefore
\[
\langle\psi,Q\psi\rangle
\ge\delta_{q,K}(e)-(2+c_a^{-1})\varepsilon_M,
\]
\[
\boxed{S_ePS_e\preceq
[1-\delta_{q,K}(e)+C'e^{-cM^{3/2}}]S_e.}
\tag{18}
\]
This also proves, for any isometry `J` with locally singlet range (without a number cutoff on that range),
\[
\boxed{J^*S_eJ\preceq
[1-\delta_{q,K}(e)+C'e^{-cM^{3/2}}]I.}
\tag{19}
\]
There is no nonemptiness assertion for a particular low-energy window. The result is uniform on the whole window when it exists, including degeneracies. It uses the prior positive-mass spectral-tail theorem and the local gap, but not the extensive heat-covering or dilute-block pressure theorem. The cutoff and the final positive constant depend on the fixed mass; no continuum version at `m=0` is obtained here.

## Full physical Gibbs state

Fix `q`, `0<m<=1`, and a compact positive inverse-temperature interval `I`. Choose one sufficient fixed `K=K(m,I)` from [finite Fock rank reduction](finite-fock-rank-reduction.md). Let `rho_M` be the exact physical Gibbs state and `rho_M^L` its exact physical finite-window Gibbs approximation, extended by zero. The earlier theorem gives, uniformly for `beta in I`,
\[
\|\rho_M-\rho_M^L\|_1
+\left|M^{-2}\langle H_{M,m}\rangle_{\rho_M}
       -M^{-2}\langle K_L\rangle_{\rho_M^L}\right|
\le C e^{-cM^{3/2}}.
\tag{20}
\]
Both states are target singlets. The local projection is bounded, so (4) and (20) prove, for every fixed `0<a<kappa`,
\[
\boxed{
\operatorname{Tr}[(1-P)\rho_M]
\ge\frac{(\kappa-a-e_M(\beta,m))_+}{c_a}
-C' e^{-cM^{3/2}},
\quad e_M=M^{-2}\langle H_{M,m}\rangle_{\rho_M}.
}
\tag{21}
\]
In particular, any uniform upper bound `e_M<=e_0<kappa` gives
\[
\liminf_{n\to\infty}\operatorname{Tr}[(1-P)\rho_{qn,\beta,m}]
\ge\delta_{q,K}(e_0)>0.
\tag{22}
\]
This is a statement along the target ranks `M=qn` appropriate to the fixed tensor multiplier. It neither assumes nor proves an energy limit. Formula (21) is unconditional relative to the earlier fixed-mass Fock theorem, which uses elementary oscillator heat bounds; when its numerator vanishes it is simply uninformative.

To realize the small-energy hypothesis in the prescribed low-temperature, small-mass order, one may additionally use exactly the inherited two source inequalities in [charged transport budget, equation (10)](charged-tensor-transport-budget.md#optional-ordered-low-temperature-application). With their constant `C_1`, take
\[
\beta\ge\max\{2,8(C_1+1)/\kappa_q\}.
\]
The dilute-block lower bound and the heat upper bound then imply, for every sufficiently small fixed positive mass, eventually `e_M<=kappa_q/2`, by the same temperature-secant argument recorded there. In this conditional application,
\[
\liminf_{n\to\infty}\operatorname{Tr}[(1-P)\rho_{qn,\beta,m}]
\ge\delta_{q,K}(\kappa_q/2)>0.
\tag{23}
\]
The two long source inputs keep their previously stated research-record status and are not independently re-certified. Neither (23) nor the present constant is uniform as `m` tends to zero. No diagonal mass path or change of limit order is asserted.

## Evidence and next gap

The core new estimate is the Haar-averaged `O(M^2)` off-diagonal column in the companion note. The finite-window weight, marginal, spectral-angle and joint Gram inequalities are its direct consequences together with the eighth-batch local gap. The continuum statements inherit the sixth-batch spectral/thermal compression, and only the optional ordered low-temperature assertion (23) uses the long heat/dilute-block chain.

This batch is analytic. No example, parameter sweep, numerical calibration, old-script rerun, independent subagent audit or formal verification was performed. The result strengthens a previously vanishing diagnostic to a fixed charge-support requirement and gives a lower joint Gram/energy bound. It does not construct the needed upper comparison, bound the thermal Gram kernel, prove full-sequence planar energy convergence, remove the regulator in energy, or derive the `t^{14/5}` coefficient.

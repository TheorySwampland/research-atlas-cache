# Charged tensor transport budget

## What the new gap changes

The [correlated local-singlet gap](local-singlet-tensor-gap.md) applies to arbitrary source-copy correlations, not just a product state. This note turns it into a free-entropy obstruction with the auxiliary factor treated exactly. It then states the support change and the joint Gram/energy estimate that a target singlet projection would have to address.

The conclusions are specific to the tensor coordinate map and local-singlet support in the companion note. They do not exclude a successful map with locally charged source marginals, and do not prove a lower bound on the target physical energy. No numerical example is needed.

## Arbitrary correlated source and auxiliary state

Use `M=qn`, `q,n>=2`, the local projection `P`, and the exact closed-core decomposition
\[
K_{{\rm loc},m}=\sum_{\mu=0}^{q^2-1}h_{\mu,m}+H_{{\rm aux},m}+P\mathcal R P,
\quad \mathcal R\ge0,
\tag{1}
\]
where all terms on the right are nonnegative. Their local contribution has the lower bound
\[
\sum_\mu h_{\mu,m}\succeq\Gamma_{n,q}(s)I\succeq\kappa_q M^2I,
\quad
\kappa_q=\frac{27}{4}e^{-6}(1-q^{-2})q^{-4/3}>0.
\tag{2}
\]

Fix `m,beta>0`. Let `omega` be any density matrix supported on the local tensor-singlet space, with finite target energy. Denote its source marginals by `sigma_mu`, its auxiliary marginal by `xi`, and its total correlation by
\[
\mathcal I(\omega)=\sum_\mu S(\sigma_\mu)+S(\xi)-S(\omega)
=D\!\left(\omega\middle\|\bigotimes_\mu\sigma_\mu\otimes\xi\right)\ge0.
\tag{3}
\]
The usual tensor realization of the graded Fock product is used for this entropy identity. The local gauge projectors are even; parity strings in odd operators do not change these density-matrix entropies or the preceding form calculation.

At positive mass all the required entropy and component-energy quantities are finite whenever the stated target energy is finite. This follows from (1), the positive-mass component estimates and the elementary heat bounds below; alternatively finite-energy approximation gives the same inequality whenever the left side is well defined. No fixed bosonic cutoff is assumed in (1)--(3).

Define the ambient target free-entropy functional
\[
\mathcal F_{M,\beta}(\omega)=S(\omega)-\beta\operatorname{Tr}(\omega H_{M,m}^{\rm amb}).
\]
This notation evaluates a state; it does not identify its value with the physical target pressure.

## Auxiliary entropy cannot hide an extensive gain

The auxiliary Hamiltonian is
\[
H_{{\rm aux},m}=n^{-1}T_q+V_q+n^{-1/2}F_q+nm^2W_q,
\qquad d_q=q^2-1.
\tag{4}
\]
The original full-fermion pointwise estimate is `||F_q(B)||^2<=64 d_q W_q(B)`. Scalar square completion gives
\[
|n^{-1/2}F_q(B)|\le\frac{nm^2}{2}W_q(B)+\frac{32d_q}{n^2m^2}.
\]
Consequently
\[
H_{{\rm aux},m}\succeq
n^{-1}T_q+\frac{nm^2}{2}W_q-\frac{32d_q}{n^2m^2}.
\tag{5}
\]
The comparison oscillator has kinetic mass `qn`, frequency `m/sqrt(2)` and `9d_q` real coordinates. Its entire auxiliary fermion space has dimension `2^(8d_q)`. Min--max and its exact heat trace yield
\[
\boxed{
Z_{\rm aux}(\beta):=\operatorname{Tr}_{\mathscr L_q}e^{-\beta H_{{\rm aux},m}}
\le2^{8d_q}e^{32\beta d_q/(n^2m^2)}
[2\sinh(\beta m/(2\sqrt2))]^{-9d_q}.
}
\tag{6}
\]
This is an ambient trace, so it does not assume that the auxiliary marginal is a singlet. At fixed `q,m` and on a compact positive inverse-temperature interval, the logarithm of the right side is bounded above independently of `n`.

Apply the Gibbs variational principle to the actual auxiliary marginal, not to an auxiliary vacuum:
\[
S(\xi)-\beta\langle H_{{\rm aux},m}\rangle_\xi\le\log Z_{\rm aux}(\beta).
\tag{7}
\]
Thus the auxiliary factor cannot contribute an extensive free-entropy compensation even if it is mixed, excited and entangled with every source. Its entropy alone need not be uniformly bounded, which is why retaining its energy in (7) matters.

## Fixed-marginal free-entropy theorem

Combine (1), (3) and (7), retaining the nonnegative total correlation. The exact general estimate is
\[
\boxed{
\mathcal F_{M,\beta}(\omega)
\le\sum_\mu\left[S(\sigma_\mu)-\beta\langle h_{\mu,m}\rangle_{\sigma_\mu}\right]
+\log Z_{\rm aux}(\beta)-\mathcal I(\omega).
}
\tag{8}
\]
No factorization of the mixed quartic expectation is used; it is simply nonnegative after the local compression.

Suppose now that every source marginal equals the same physical state `sigma`. Relative to the original rank-`n` Gibbs state `rho_n`, write
\[
p_n=n^{-2}\log Z_{n,m}(\beta),\qquad
e_\sigma=n^{-2}\langle H_{n,m}\rangle_\sigma,
\qquad
\delta_\sigma=n^{-2}D(\sigma\|\rho_n).
\]
The source Gibbs variational identity is
`S(sigma)/n^2=p_n+beta e_sigma-delta_sigma`. Using (2) in (8) gives
\[
\boxed{
\frac{\mathcal F_{M,\beta}(\omega)}{M^2}
\le p_n-\beta(\kappa_q-e_\sigma)-\delta_\sigma
-\frac{\mathcal I(\omega)}{M^2}
+\frac{\log Z_{\rm aux}(\beta)}{M^2}.
}
\tag{9}
\]
For actual Gibbs marginals `delta_sigma=0`. If `e_sigma<=kappa_q/2`, every such correlated tensor state loses at least `beta kappa_q/2-O_(q,m,beta)(n^{-2})` in normalized free entropy relative to the source pressure. Adding correlations does not create entropy: their explicit cost in (9) is `mathcal I`.

The condition on source energy is stated, not assumed to follow from the desired BFSS coefficient. A sufficient fixed Fock Gibbs marginal has the same conclusion when its energy and specific relative entropy are controlled by the sixth-batch approximation. The new inequality itself does not use that approximation, the long extensive heat-covering proof, or the dilute-block construction.

For unequal marginals, (8) remains the applicable statement. It does not impose that each local state be a thermal equilibrium state or be invariant under `Spin(9)`.

## Optional ordered low-temperature application

To place the small-source-energy condition in the prescribed rank-first low-temperature regime, one may additionally adopt exactly the two recorded source inequalities used in the seventh batch:
\[
\log Z_{n,m}(\gamma)\le C_1n^2+9(n-1)\log(1/m),
\qquad \gamma\ge1,\quad0<m\le1,
\]
\[
\liminf_{m\downarrow0}\liminf_{n\to\infty}p_{n,m}(\beta)
\ge\frac{16}{531441}\beta^{-6}>0,\qquad\beta\ge2/9.
\tag{10}
\]
Their provenance and conditional research-record status remain those in [source.md](source.md) and [low-temperature extreme weight](low-temperature-extreme-weight.md).

Fix `q` and any
\[
\beta\ge\max\{2,8(C_1+1)/\kappa_q\}.
\]
The second inequality in (10) supplies `m_0(beta)>0` such that every fixed `0<m<m_0(beta)` eventually has `p_(n,m)(beta)>=0`. A temperature secant and the first inequality give
\[
0\le e_{n,m}(\beta)
\le\frac{2C_1}{\beta}
+\frac{18(n-1)}{\beta n^2}\log(1/m)
\le\frac{\kappa_q}{2}
\tag{11}
\]
for sufficiently large `n`, with `m` fixed first. Thus (9) has a fixed negative deficit throughout that ordered regime, conditional on (10). No uniform diagonal mass statement or planar energy-limit existence is inferred. The core gap and (6)--(9) remain independent of (10).

## Singlet support, not merely invariance

A positive joint density with source marginals supported in their singlet subspaces automatically satisfies `omega=P omega P`. Indeed `Tr omega(1-P_mu)=0` implies `(1-P_mu)omega^(1/2)=0`; apply this to all commuting local projections. Therefore using exactly the original physical Gibbs marginals is incompatible with escaping (2), regardless of the amount of entanglement.

In contrast, an invariant marginal can be a mixture of charged irreducible representations. Such marginals are outside this theorem. A potentially successful target singlet projection can change source marginals from singlet support to locally charged support, with the charges coupled by the global target constraint. This is the concrete distinction that an improved rank construction must address.

The auxiliary bound does not rule out changes of the tensor map, source-dependent fermion mode transformations, or a charge-coupled target state. It rules out arbitrary correlations and arbitrary auxiliary states **within the fixed map and local-singlet support**.

## Finite-window support-change bound

There is a limited quantitative consequence, with its weakness stated explicitly. In the target frequency-one oscillator variables, the total boson number is exactly the sum of the source-copy numbers and the auxiliary number. Hence `P` commutes with its finite cutoff `P_L`. It is not necessary that `P` preserve the full uncut Hamiltonian form domain to use this finite-dimensional statement.

Put `K_L=P_L H_(M,m)^amb P_L` and restrict the local projector to this finite space. For `0<m<=1`, the complete-column estimate already derived in [high-number spectral tail](high-number-spectral-tail.md) gives
\[
0\le K_L,\qquad \|K_L\|\le B_L:=128(L+M^2)^2/M.
\tag{12}
\]
The new gap implies `P K_L P>=kappa_q M^2 P`. For a finite-window state `tau`, set
\[
w=\operatorname{Tr}[(1-P)\tau],\qquad e_\tau=\operatorname{Tr}(K_L\tau)/M^2.
\]
When `w<1`, the normalized local postselection `tau_P=P tau P/(1-w)` has energy at least `kappa_q M^2`. A projected purification gives fidelity at least `sqrt(1-w)`, and hence `||tau-tau_P||_1<=2sqrt(w)`. Therefore
\[
\boxed{
w\ge\left[\frac{M^2(\kappa_q-e_\tau)_+}{2B_L}\right]^2.
}
\tag{13}
\]
The case `w=1` satisfies the same weak bound. For `L=O(M^2)` and a fixed positive energy-density deficit, its right side is only of order `M^{-2}`. It does **not** prove a nonzero limiting charged fraction or a Gibbs-probability suppression theorem. The projection is tied to the chosen tensor decomposition, not asserted to be a target gauge-invariant observable.

## Exact target-singlet compression target

The following finite-window identity records where the gap argument stops. Let `J:E -> P_L L_M` be an isometry with range in the local tensor-singlet subspace, and let `Pi=Pi_M^s` be the true target singlet projection. It commutes with `P_L` and `K_L`, but need not preserve the range of `J`.

Define on `E`
\[
G=J^*\Pi J,\qquad A=J^*\Pi K_L\Pi J.
\tag{14}
\]
On `E_0=(ker G)^perp`, the polar map and transported Hamiltonian are exactly
\[
U=\Pi JG^{-1/2},\quad U^*U=I_{E_0},\qquad
\boxed{U^*K_LU=G^{-1/2}AG^{-1/2}.}
\tag{15}
\]
The inverse is only on the surviving subspace. This identity is not a claim that `G` has a rank-uniform lower bound, that its kernel is thermally negligible, or that the polar map preserves source marginals.

Although the new theorem gives `J^*K_LJ>=kappa_q M^2`, it does not give the same lower bound for (15). Indeed
\[
J^*K_LJ=A+J^*(1-\Pi)K_L(1-\Pi)J,
\tag{16}
\]
and the second term is nonnegative but can contain the energy responsible for that floor. Postselection followed by Gram normalization can thus evade the locally singlet bound.

For a proposed reference source-energy operator `H_ref` on `E_0`, a sufficient upper energy estimate would be the joint form inequality
\[
A\preceq G^{1/2}(H_{\rm ref}+\varepsilon_M M^2I)G^{1/2},
\qquad \varepsilon_M\longrightarrow0,
\tag{17}
\]
together with a thermal control of the discarded kernel and the entropy bookkeeping required for rank amplification. Equation (17) is an **unproved target**, not a consequence of (14). Controlling the Gram matrix or singlet success probability alone does not prove it. Equations (14)--(17) are elementary exact projection identities, included to keep the still-missing charge-coupled interaction estimate explicit, not claimed as a new general projection theorem.

## Evidence boundary

The all-correlation floor uses the companion core decomposition and the previously established full-scalar bosonic gap. The auxiliary bound is an elementary oscillator comparison, and the entropy step is subadditivity plus the Gibbs variational identity. Its complete constants and applicability are displayed above. The finite-window diagnostic additionally adopts the stated complete-column estimate from the sixth batch. Only the optional conclusion (11) inherits the source heat/dilute-block inputs.

No numeric or finite-rank model example has been computed for this batch. No independent subagent audit or formal verification was performed. None of the arguments constructs the missing successful cross-rank map, proves the full-sequence energy limits, removes the mass in energy, or computes the low-temperature exponent and coefficient.

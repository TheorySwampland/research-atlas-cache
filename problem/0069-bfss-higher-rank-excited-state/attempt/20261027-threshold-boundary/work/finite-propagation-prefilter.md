# A finite-time prefilter controlling the exact superspin filter

Date: 2026-10-28. Cache batch: 013. Status: explicit analytic support and energy-form error bounds. This does not evaluate a physical spectral band weight or produce a subthreshold BFSS trial.

## The actual amplification to control

The batch-010 polynomial filter is Z = H^8 E on the extended physical map space. It produces the exact positive superspin label, but its unbounded H^8 multiplier favors high energies. The corresponding raw Rayleigh quotient is a ratio of the seventeenth and sixteenth spectral moments. A small error before filtering is not automatically a small error afterward.

This note replaces an unchecked inverse-energy compensation by a specified even scalar prefilter of one original charge. Compact support in charge time gives exact finite spatial propagation; derivatives of an explicit scalar Fourier tail bound the complete filtered error in norm and energy form. Both intermediate Clifford characters and all physical output remain in the actual computation. The nonlocal projection E appears only in the proof of the resulting multiplier identity.

Use the canonical algebra and the exact polynomial identity from [local superspin filtering](local-superspin-filter.md). The charge speed, smoothing, and high-order core are proved in [the core note](superspin-filter-core.md). No eigenstate moment bound, existence claim, or sector threshold is used in the estimates up to the final conditional application.

## A scalar design fixed independently of any unknown state

Choose numbers 0 < delta < Lambda and a real function b in C_c^infinity((delta,Lambda)), with 0 <= b <= 1. Define an even smooth compactly supported function of a real charge variable by

\[
f(q)=q^{-16}b(q^2)\quad(q\ne0),\qquad f(0)=0.
\tag{1}
\]

It vanishes on a neighborhood of zero, so the apparent inverse power in (1) is nonsingular. This is a known scalar function, not an unbounded inverse of the unknown physical Hamiltonian.

Fix the Fourier convention

\[
k(t)=\frac1{2\pi}\int f(q)e^{-itq}\,dq,
\qquad f(q)=\int k(t)e^{itq}\,dt.
\tag{2}
\]

Then k is real, even, and Schwartz. Let chi be real and even, 0 <= chi <= 1, smooth, supported in [-1,1], and equal to one on [-1/2,1/2]. For T > 0 set

\[
k_T(t)=\chi(t/T)k(t),\qquad
f_T(q)=\int k_T(t)e^{itq}\,dt.
\tag{3}
\]

The compact-time function k_T is smooth, so f_T is Schwartz on the real axis. It is even and real, though it need not be nonnegative. Its bounded physical operator is the Bochner integral

\[
f_T(Q)=\int_{-T}^{T}k_T(t)e^{itQ}\,dt.
\tag{4}
\]

The evenness makes f_T(Q) a scalar function of H=Q^2 on the physical space. It consequently commutes with physical rotations, every physical supercharge, and the constant right auxiliary action. An odd or arbitrary one-charge time kernel would not have all these covariance properties.

## Uniform full-output error, including the energy weight

Put h_T(t) = (chi(t/T)-1)k(t) and define known scalar quantities

\[
r_j(T)=\|\partial_t^j h_T\|_{L^1(\mathbb R)},
\qquad j=16,17.
\tag{5}
\]

Integration by parts j times gives

\[
\sup_{q\in\mathbb R}|q^j(f_T(q)-f(q))|\le r_j(T).
\tag{6}
\]

On the extended space define B_T = Z f_T(Q), with Q acting on each physical column. The smoothing in (4) puts its range in every charge power domain, so this composition has its literal polynomial meaning on compact input fields and its bounded spectral meaning on all L2 fields. Since f_T is even, it commutes with E, and

\[
\mathcal B_T=\mathbb H^8 f_T(\sqrt{\mathbb H})\mathcal E,
\qquad
\mathbb H^8 f(\sqrt{\mathbb H})\mathcal E=b(\mathbb H)\mathcal E.
\tag{7}
\]

The zero-energy contribution of both expressions is zero. Thus (6) proves the dimension-independent, full-Hilbert-space bounds

\[
\boxed{
\|\mathcal B_T-b(\mathbb H)\mathcal E\|\le r_{16}(T),\qquad
\|\mathbb H^{1/2}(\mathcal B_T-b(\mathbb H)\mathcal E)\|
\le r_{17}(T).
}
\tag{8}
\]

In particular B_T is a bounded map into the energy form domain, with norm at most 1+r_16 and energy-square-root norm at most sqrt(Lambda)+r_17. This is a uniform control of the H^8 amplification, not an estimate on a selected eigenvector or only on a retained asymptotic channel. It also does not say that Z by itself is bounded.

The exact range of B_T remains in E, not merely close to it. A seed with a fixed local diagonal label and auxiliary chirality therefore produces the exact physical superspin label after B_T. Approximate spectral localization and exact Clifford/rotation matching are distinct assertions.

## Explicit scalar tail bound

Leibniz' rule makes (5) fully explicit:

\[
\begin{split}
r_j(T)\le{}&\int_{|t|\ge T/2}|k^{(j)}(t)|\,dt\\
&+\sum_{\ell=1}^{j}\binom j\ell T^{-\ell}
\|\chi^{(\ell)}\|_\infty
\int_{|t|\ge T/2}|k^{(j-\ell)}(t)|\,dt.
\end{split}
\tag{9}
\]

No oscillatory tail is silently discarded. For an integer s >= 2 define

\[
L_{r,s}=\|\partial_q^s(q^r f(q))\|_{L^1(\mathbb R)},
\qquad d_0=1,\quad d_\ell=\|\chi^{(\ell)}\|_\infty\ (\ell\ge1).
\]

Integration by parts in (2), followed by integration of |t|^(-s), gives

\[
\boxed{
r_j(T)\le\frac{2^{s-1}}{\pi(s-1)}
\sum_{\ell=0}^{j}\binom j\ell d_\ell L_{j-\ell,s}
T^{1-s-\ell}.}
\tag{10}
\]

All constants on the right are scalar cutoff derivative norms and integrals of the prescribed f. In particular each fixed r_j decreases faster than any prescribed inverse power in the sense r_j(T)=O_s(T^(1-s)) for T >= 1. No monotonicity of r_j itself is asserted.

The constants can grow severely if the band approaches zero or its transition intervals narrow. The support radius and scalar derivative cost must be retained; the result is not a cheap way of applying H^(-8).

## Exact spatial support

If the physical columns of a seed U are supported in B_R, finite propagation at speed 1/sqrt(2) and (4) imply

\[
\operatorname{supp}f_T(Q)U\subset B_{R+T/\sqrt2}.
\tag{11}
\]

The smoothed field is C_c^infinity by local ellipticity. Z is a polynomial differential operator, so it cannot enlarge this support:

\[
\boxed{\operatorname{supp}\mathcal B_TU\subset B_{R+T/\sqrt2}.}
\tag{12}
\]

This supplies smooth global-domain fields, not Dirichlet fields with an unestimated boundary defect. The compact support conclusion requires compact initial support; it is not asserted for an arbitrary finite Hermite seed, whose support is global. The operator estimates (8) remain valid for general inputs.

An exactly localized spectral band would not in general have finite propagation. Here the time cutoff preserves compact spatial support while the spectral-band error is explicitly paid by (8). E is never applied as an independent support-preserving map.

## Finite Hermite realization and a strict energy bound

Let S:C^r -> X be an isometry with compactly supported physical columns, a chosen exact diagonal label, and one fixed auxiliary chirality. Let V_T=f_T(Q)S. Its columns are smooth and compactly supported. Define the finite-output trial

\[
\Phi_{T,m}=\mathcal ZP_mV_T.
\tag{13}
\]

The complete Hermite projection preserves the local diagonal label and chirality. It need not preserve E; the final Z restores exact matching. The output is contained in occupation <= m+32, and the full energy-form charge outputs in <= m+34, as in batch 010.

Let epsilon_0 and epsilon_1 be genuine bounds on

\[
\|\mathcal Z(P_m-1)V_T\|\le\epsilon_0,
\qquad
\|\mathbb H^{1/2}\mathcal Z(P_m-1)V_T\|\le\epsilon_1.
\tag{14}
\]

They may be obtained from the explicit oscillator graph bounds in the core note, applied to V_T. All required high seed seminorms or alternate full-output error bounds must actually be supplied. Mere L2 error in V_T is not sufficient after Z. Errors in a numerical time propagator or quadrature are likewise subject to these weighted output requirements, unless an equivalent scalar multiplier derivative bound is certified.

Set d_0^*=r_16+epsilon_0 and d_1^*=r_17+epsilon_1. Equations (8) and (14) bound Phi_(T,m) against the ideal C=b(H)E S in norm and energy-square-root norm by these constants. Suppose its actual normalization is certified by

\[
\Phi_{T,m}^*\Phi_{T,m}\succeq g^2I,\qquad g>0.
\tag{15}
\]

For every coefficient y, the ideal range has energy at most Lambda, and hence

\[
\begin{split}
\|\mathbb H^{1/2}\Phi_{T,m}y\|
&\le\sqrt\Lambda\|Cy\|+d_1^*\|y\|\\
&\le\sqrt\Lambda\|\Phi_{T,m}y\|
+(\sqrt\Lambda d_0^*+d_1^*)\|y\|.
\end{split}
\]

Using (15) gives the full variational upper bound

\[
\boxed{\mathcal R(\Phi_{T,m})\le
\left(\sqrt\Lambda+
\frac{\sqrt\Lambda d_0^*+d_1^*}{g}\right)^2.}
\tag{16}
\]

If an independently valid full-operator superspin threshold T_lambda satisfies T_lambda > Lambda, the strict sufficient inequality is

\[
\sqrt\Lambda d_0^*+d_1^*
<g(\sqrt{T_\lambda}-\sqrt\Lambda).
\tag{17}
\]

It implies the positive-eigenstate conclusion of [filtered binding](filtered-binding-form.md), with at least 256r physical states below T_lambda. In this statement r is the full multiplicity-space trial dimension, not an assumed rotational multiplicity.

Equations (15) and (17) are not automatic. In particular if the chosen sector has no spectrum in the support of b, then C=0 and (8), (14) force the actual norm of Phi_(T,m) to be at most d_0^*. Thus there is no asserted positive lower normalization margin. If the sector has no spectrum anywhere in (0,T_lambda), the spectral theorem gives ||H^(1/2)Phi y|| >= sqrt(T_lambda)||Phi y||, so no valid bounds can satisfy (17). The unresolved physical band weight is not removed by calling b a prefilter.

## Consequence for the research route

This construction supplies a controlled way to address the high-energy amplification identified in batch 010: band compensation is designed at the scalar level, all Fourier-tail errors survive the H^8 factor, and the finite physical support is explicit. It also explains the new form-core theorem without presuming eigenstate spatial moments.

It does not compute the physical propagator, the normalization Gram, the scalar derivative constants for a particular chosen band, or an actual sector threshold. No physical or synthetic example is run. The finite propagation and Fourier tail mechanism is standard; the specific deduction is its compatibility with the exact local BFSS superspin filter, including powers 16 and 17, strict normalization, and complete output. Independent review remains outstanding. The original all-rank positive point-spectrum question remains unresolved.

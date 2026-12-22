# Form completeness of the local superspin filter

Date: 2026-10-28. Cache batch: 013. Status: analytic continuation of batch 010. The filtered finite Hermite spaces are proved to be an energy-form core of the intended positive superspin sector. No subthreshold trial inequality or new BFSS eigenvalue is established.

## Question resolved and input

The preceding [local filter](local-superspin-filter.md) supplied overlap with every positive eigenmultiplet, but explicitly did not prove form density. Overlap alone does not imply that a trial Rayleigh quotient approaches an eigenvalue. The existing [batch-012 audit](../output/batch-012.md) also singled out D(H^(17/2)) as the necessary sufficient graph norm for this argument. This note proves that core property and closes the specific approximation gap.

Fix any rank N >= 2. On the full gauge-singlet Hilbert space retain the canonical self-adjoint supercharges, both parities and every physical Clifford component. For one fixed unit-spinor charge Q,

\[
Q^2=H,\qquad Q=Q_{\rm kin}+V_Q(X),\qquad
\sigma_Q(\xi)^2=|\xi|^2I/2.
\tag{1}
\]

The smooth Hermitian quadratic potential commutes with scalar position multipliers. The self-adjoint/maximal-domain realization and the principal symbol are from the [pinned canonical algebra](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains` and `alg:symbol`. No inherited eigenstate moment or higher-rank threshold theorem is needed for the core assertion.

On the extended space X = HS(F,H_phys), dim F = 256, retain the exact batch-010 identity

\[
\mathcal Z=\mathbb H^8\mathcal E,
\tag{2}
\]

on physical Schwartz maps. Here E is zero on the physical ground contribution and projects onto the two extreme Clifford characters on the positive contribution. Fix one auxiliary chirality U Gamma = epsilon U and a local diagonal Spin(9) isotypic label lambda. In this component, the matched range of E is one copy of the actual positive-energy superspin multiplicity space M_N[lambda]. Write h_lambda for H in this copy. Neither E nor superspin is assumed to commute with Hermite or position cutoffs.

Finite propagation and cores for powers of first-order operators are established mechanisms, not new universal theorems. Background is P. R. Chernoff, *Essential self-adjointness of powers of generators of hyperbolic equations*, JFA 12 (1973), 401–414, [DOI](https://doi.org/10.1016/0022-1236(73)90003-7), and L. Bandara–H. Saratchandran, *Essential self-adjointness of powers of first-order differential operators on non-compact manifolds with low-regularity metrics*, JFA 273 (2017), 3719–3758, [arXiv:1606.06190](https://arxiv.org/abs/1606.06190), Section 3.4. The argument needed for this smooth BFSS operator is given below rather than inferred from a general theorem with unchecked hypotheses.

## Finite propagation with the actual charge speed

The principal symbol gives, for a real bounded Lipschitz scalar phi,

\[
[Q,\phi]=-i\sigma_Q(\nabla\phi),\qquad
\|[Q,\phi](X)\|=|\nabla\phi(X)|/\sqrt2.
\tag{3}
\]

In particular the unitary group exp(itQ) has propagation speed at most c = 1/sqrt(2). For a vector supported in B_R,

\[
\operatorname{supp}e^{itQ}u\subset B_{R+|t|/\sqrt2}.
\tag{4}
\]

Here is a domain-compatible proof. Take a bounded radial Lipschitz approximation phi to the distance from B_R, with gradient norm at most one. Multiplication by exp(s phi) preserves D(Q) by the maximal-domain product rule. Its conjugation changes Q by a bounded matrix of norm at most s/sqrt(2). The unitary evolution equation and Gronwall therefore give

\[
\|e^{s\phi}e^{itQ}e^{-s\phi}\|\le e^{s|t|/\sqrt2}.
\]

If the observation region has distance d > |t|/sqrt(2) from B_R, restrict to that region and let s tend to infinity. The resulting norm is at most exp(-s(d-|t|/sqrt(2))) and hence zero. Bounded distance truncations and smooth approximations justify the multipliers; L2 density removes the initial D(Q) restriction. Radial choices preserve the physical gauge condition. The unbounded zero-order potential causes no extra speed because it commutes with these multipliers.

## A common core for every fixed charge power

Choose a real, even, nonnegative rho in C_c^infinity((-1,1)) with integral one. Define

\[
f_\epsilon(q)=\int\rho(t)e^{i\epsilon tq}\,dt,
\qquad S_\epsilon=f_\epsilon(Q),\quad\epsilon>0.
\tag{5}
\]

For each fixed epsilon, f_epsilon is Schwartz, so Q^j S_epsilon is bounded for every nonnegative integer j. Also |f_epsilon| <= 1 and f_epsilon(q) -> 1 pointwise. Thus for u in D(Q^j), S_epsilon u -> u in the Q^j graph norm as epsilon decreases to zero.

If v is merely L2 and compactly supported, S_epsilon v has compact support by (4) and belongs to every D(Q^j). The constant elliptic principal symbol and smooth coefficients imply successively H^j_local regularity for every j. It is consequently a globally smooth compactly supported physical vector, not a zero-extended boundary approximation.

Now fix u in D(Q^j), first choose epsilon, and let chi_R be a smooth radial compact cutoff tending to one. For fixed epsilon,

\[
\|Q^\ell S_\epsilon(\chi_Ru-u)\|
\le\sup_q|q^\ell f_\epsilon(q)|\,\|\chi_Ru-u\|
\longrightarrow0,\qquad 0\le\ell\le j.
\tag{6}
\]

Taking a diagonal sequence in epsilon and R proves that physical C_c^infinity is a graph core for the spectral power Q^j, for every fixed j. This argument does not apply high derivatives directly to an unknown cutoff eigenvector.

The evenness in (5) is important: S_epsilon is a scalar function of H = Q^2. It therefore commutes with physical Spin(9), the local diagonal action on X, and the constant right-chirality operator. Radial chi_R has the same compact-symmetry covariance. Thus the entire construction preserves any chosen diagonal isotypic label and auxiliary chirality, even though a single Q generally does not preserve that label.

Every smooth compactly supported vector is Schwartz. Its full physical Hermite expansion converges in every oscillator graph norm; polynomial differential operators are continuous from sufficiently high oscillator graph norm to L2. Therefore the union of finite physical Hermite spaces is also a graph core for every fixed Q^j. The exact label and chirality remain preserved by the Hermite projectors.

In particular, the seeds used below are dense in D(H^(17/2)), with the same label and chirality. The power 17 is not a typographical substitute for a one-charge form estimate: eight powers of H followed by an energy square root require this higher graph norm.

## Explicit Hermite graph error for a known smooth seed

An explicit version follows from the [complete charge-block estimate](charge-occupation-localization.md),

\[
\|QE_q\|\le(D+1)(q+2),\qquad E_rQE_q=0\quad(|r-q|>2),
\quad D=9(N^2-1).
\]

For j >= 1 set

\[
c_{D,j}=\max\{1/2,2j/(D+1)\},\qquad
C_{N,j}=\sqrt{4j+1}\,[\sqrt5(D+1)c_{D,j}]^j.
\tag{7}
\]

Then on the physical Schwartz space,

\[
\|Q^jv\|\le C_{N,j}\|\mathcal O^jv\|,
\qquad\mathcal O=2\mathcal N+D+1.
\tag{8}
\]

Indeed, on inputs of occupation at most s, the five possible output shifts and Cauchy–Schwarz bound Q by sqrt(5)(D+1)(s+2). Iterating on E_q gives
\(\|Q^jE_q\|\le[\sqrt5(D+1)]^j\prod_{r=1}^j(q+2r)\).
At a fixed final output grade, at most 4j+1 initial grades contribute. Sum their squared norms and use q+2j <= c_(D,j)(2q+D+1), proving (8). No scalar or Clifford component is discarded.

For a known smooth compact seed V, P_m the complete physical Hermite cutoff, and an integer b >= 0, put ell_m = 2m+D+3. Equations (2), (8) and commutation of E with H give

\[
\begin{aligned}
\|\mathcal Z(1-P_m)V\|
&\le C_{N,16}\,\ell_m^{-b}\|\mathcal O^{16+b}V\|,\\
\|\mathbb H^{1/2}\mathcal Z(1-P_m)V\|
&\le C_{N,17}\,\ell_m^{-b}\|\mathcal O^{17+b}V\|.
\end{aligned}
\tag{9}
\]

Norms on map-valued seeds are Hilbert–Schmidt norms; the same bounds apply to a finite input operator with its corresponding oscillator graph norm. The higher seed seminorms in (9) must actually be bounded to use it numerically. This is not a uniform rate for unknown eigenfunctions. In deriving (9), E is commuted only with H, never with P_m.

## Filtered finite spaces form the target energy-form core

Let S_m be the full finite physical Hermite seed space through occupation m with the chosen diagonal label and auxiliary chirality. Define the nested finite spaces

\[
\mathscr Y_m=\mathcal Z\mathscr S_m
\subset\iota_\epsilon(\mathcal M_N[\lambda]).
\tag{10}
\]

Zero images are discarded; the normalization Gram can have a kernel. Under the unitary iota_epsilon of batch 010, write Y_m for the corresponding multiplicity-space image.

**Theorem.** The union of Y_m is dense in D(h_lambda^(1/2)) in the energy form norm. More generally it is dense in every fixed graph space D(h_lambda^s), s >= 0.

To prove the form statement, take Psi in the matched range with finite energy form. Let

\[
\Psi_{\delta,L}=\mathbf1_{[\delta,L]}(\mathbb H)\Psi,
\qquad V_{\delta,L}=\mathbb H^{-8}\Psi_{\delta,L},
\quad 0<\delta<L<\infty.
\tag{11}
\]

The inverse in (11) is used solely to prove density on a strict positive compact spectral band. It is not applied to an unrestricted numerical trial. There is no physical ground component in Psi, so Psi_(delta,L) -> Psi in the energy form norm as delta -> 0 and L -> infinity. The seed V_(delta,L) has the same exact diagonal label and chirality, belongs to every power domain, and Z V_(delta,L) = Psi_(delta,L).

Approximate V_(delta,L) by finite Hermite seeds V_j in the Q^17 graph norm, using the preceding construction. For w = V_j-V_(delta,L),

\[
\|\mathcal Zw\|^2+\|\mathbb H^{1/2}\mathcal Zw\|^2
\le\|Q^{16}w\|^2+\|Q^{17}w\|^2\longrightarrow0.
\tag{12}
\]

Convergence in the highest graph norm includes the lower power by spectral calculus. A second diagonal approximation over the bands proves the theorem. For D(h_lambda^s), use the same band inverse and a sufficiently high fixed charge power, at least 2s+16, with an integer power rounded upward if necessary.

No spatial moment premise for Psi was used. The scalar cutoff and Hermite steps can break matching; the final Z restores it exactly. This is why the proof does not insert a nonlocal matching projection into a finite cutoff.

As a related domain consequence, the polynomial Z on the full finite Hermite seed span is essentially self-adjoint with closure H^8 E on its natural spectral domain. Indeed D(H^8) is a core for H^8 E by joint spectral truncation, and the Hermite span is a core for H^8. Its approximation controls the smaller H^8 E graph norm. This identifies the higher-order closure that batch 010 had deliberately left unclaimed.

## Variational consequence and its exact boundary

Let theta_(m,k) be the k-th generalized Rayleigh value of the full-output Gram pair from [filtered binding](filtered-binding-form.md), after quotienting its exact normalization kernel. Equivalently it is the energy min–max value on Y_m. For every k below the essential spectrum of h_lambda,

\[
\boxed{\theta_{m,k}\downarrow e_k(h_\lambda).}
\tag{13}
\]

This is the ordinary Rayleigh–Ritz consequence of the proved form core, not an assumed spectral approximation property. For any actual eigenlevel e_k < T below a valid full-operator essential lower threshold T, a strict finite trial bound theta_(m,k) < T eventually occurs. Conversely any such certified bound gives the genuine positive eigenstates already specified in batch 010. A strict counting threshold q < inf sigma_ess(h_lambda) eventually gives the exact finite multiplicity count below q; multiply this multiplicity-space count by 256 for physical Hamiltonian states.

If there is no subthreshold state, form density does not create one. The theorem neither provides a numerical T nor proves e_k < T. No useful upper bound on the required m has been obtained from the existence argument. At ranks or labels with no positive essential threshold, convergence of trial quotients does not certify embedded point spectrum.

For a normalized target frame V with energy form at most E_0 I, an approximating filtered frame Phi with norm error at most delta_0 < 1 and energy-square-root error at most delta_1 has

\[
\Phi^*\Phi\succeq(1-\delta_0)^2 I,
\qquad
\mathcal R(\Phi)\le
\left(\frac{\sqrt{E_0}+\delta_1}{1-\delta_0}\right)^2.
\tag{14}
\]

This records the strict margin needed to transfer an already established subthreshold upper bound; it is not a computed BFSS trial.

The [finite-time prefilter](finite-propagation-prefilter.md) supplies a separate operator-norm way to control the filter's high-energy amplification on a prescribed scalar spectral band. The original all-rank question, quantitative sector threshold and successful physical trial inequality remain unresolved. No example, simulation, or numerical verification is added in this batch; the proofs have only been internally checked.

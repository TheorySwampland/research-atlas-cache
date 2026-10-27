# Quantitative inertia, Ward flux, and Hamiltonian graph regularity

**Goal.** Continue problem 0070: determine whether exact positive point eigenvalues of the canonical relative BFSS operators can have a finite positive limit of $2N\epsilon_N$ along increasing ranks.

**Route.** Quantify the preceding Hardy endpoint, use it to pay the derivatives of an actual all-child inertia gate, extend inverse-inertia control to the original operator graph, and test whether the retained intrinsic conditions force positivity of the existing gauge comparison.

**Status.** Four new derivations have passed independent cross-review and exact algebraic checks. The original point-spectrum existence/exclusion question remains unresolved.

**One-sentence conclusion.** Explicit polynomial Hardy constants now permit a global Ward-controlled scalar source operation with the original residual order; a separate Hamiltonian-graph estimate reaches the second reciprocal inertia moment, while a full-nine balanced fiber shows why the surviving geometric conditions still do not yield pointwise coercivity.

## Result

The canonical physical operators, all Spin(9) sectors, both fermion parities, full pattern measures and original source errors are retained. Current statements remain conditional on the source's exact-witness reduction. Nothing here assumes that a positive eigenvector exists.

### Explicit Hardy and Rellich constant

The [quantitative geometric proof](work/quantitative-hardy.md) replaces the preceding unknown rank-dependent Hardy constant by

$$
\boxed{
\kappa_n\le2592\,n(n^2-1)^3\log\!\left(144(n^2-1)^2\right)
<2^{14}n^8,\qquad n\ge2.
}
$$

The proof applies a singular-algebraic tube theorem uniformly in the center of every ambient ball, saturates its probability bound at one, and derives a positive-kernel Schur estimate. It includes the entire reducible cone, its singular intersections and all block centers. No boundary condition is imposed at that cone.

With $h_n=(n^2-1)^{-1}$ and $\sigma=\sqrt{1+|y|^2}$, the explicit threshold

$$
\Gamma_n^{\rm P}=2^{-14}n^{-16}\sigma^{-3}
$$

therefore satisfies, on every original physical form vector,

$$
\int\sigma^2\frac{\Gamma_n^{\rm P}}{g_n}|u|^2
\le h_n^2q_{L_n}[u]
+\left(8\sqrt2h_n^2+\frac{h_n^4}{2}\right)\|u\|^2.
$$

This is a full first reciprocal moment at all radii. The same geometric argument with the biharmonic kernel gives

$$
\int g_n^{-2}|v|^2\le\nu_n\|\Delta v\|^2,
\qquad \nu_n<2^{22}n^{15}.
$$

The second estimate costs two derivatives; its physical transfer is proved separately below.

### Actual scalar gate and its Ward flux

The [logarithmic-gate theorem](work/global-inertia-gate.md) addresses the derivative cost left open by the preceding termwise indicator restriction. For parent rank $N$, child rank $n\ge2$, and $s_n^2=(n^2-1)n^{-1/3}$, choose

$$
a_N=N^{-4},\quad
\lambda_{N,n}=\frac{a_N^2n^2s_n^2h_n^2}{600\pi^2\sqrt2},
\quad
t_{N,n}=\lambda_{N,n}^{1/\beta_n},
\quad
\beta_n=\frac{8(n-1)}{9n-8},
$$

$$
K_{N,n}=2^{10}\pi N^4n^{20/3}.
$$

The good scalar mask equals one above
$\Omega_{N,n}=t_{N,n}2^{-14}n^{-9/4}\sigma^{-3}$ and vanishes below

$$
\omega_{N,n}=\Omega_{N,n}\exp[-K_{N,n}\sigma^2].
$$

Its logarithmic transition is locally Lipschitz, including at inertia-eigenvalue crossings. The price is a much smaller inner threshold. No optimality is asserted.

On the unchanged actual hard vectors $C_a\eta_\pi$, summing every nontrivial child gives

$$
|\mathcal J_{\rm removed}|=O(N^{-7}),\qquad
\sum_{\pi,a}|R_{\zeta_a,\alpha}[C_a\eta_\pi\Gamma_\alpha,C_a\eta_\pi]|
=O(N^{-3}).
$$

Since $q\asymp N^{-1/2}$, the relative debits are respectively $O(N^{-13/2})$ and $O(N^{-5/2})$. The original termwise current retains its inherited $q/3+o(q)$ pairing. The Ward form is absolutely integrable at all radii through weighted kinetic and inverse-inertia control.

There is also a genuine simultaneous operation on the original coefficient. Let $\Phi_{N,\pi}$ be the product of all good child masks and set $\eta'_\pi=\Phi_{N,\pi}\eta_\pi$. Then

$$
\|\eta-\eta'\|^2=O(N^{-7}),\qquad
\|[T_\alpha,\Phi_N]\eta\|=O(N^{-7/2}),
$$

$$
T_\alpha\eta'=q\eta'\Gamma_\alpha+e'_\alpha,\qquad
\|e'_\alpha\|\le r_N+O(N^{-7/2})=O(N^{-13/4}).
$$

Thus $\eta'$ has simultaneous inner-good support and retains the original first-order source-floor order. Its IMS debit is $O(N^{-7})$. The argument needs no upper position moment or derivative of the residual.

The distinction between these conclusions is essential. The original current is estimated on $C_a\eta$, whereas the product support belongs to $\Phi_N\eta$ before compact projection. A noncommuting $C_a$ can destroy that support. The leading $q/3$ pairing has not been transferred automatically to the product coefficient. Also, a controlled Ward form does not make the unbounded primitive $\zeta B_\alpha$ a bounded source test.

### Second reciprocal inertia moment on the actual operator domain

The [graph-regularity theorem](work/graph-regularity.md) derives the exact identity
$\Delta(2U_n)=32(n^2-1)|y|^2$ and uses the original compact smooth operator core. For

$$
\mathcal R_n[u]=6\|L_nu\|^2+48h_n^2q_{L_n}[u]+400\|u\|^2,
$$

it proves

$$
h_n^4\|\Delta(\sigma^{-1}u)\|^2+
\|2U_n\sigma^{-1}u\|^2
\le\mathcal R_n[u],\qquad u\in D(L_n).
$$

No radius moment is assumed. Combining this with the explicit Rellich constant gives

$$
\boxed{
\int\sigma^2\left(\frac{\Gamma_n^{(2)}}{g_n}\right)^2|u|^2
\le h_n^2\mathcal R_n[u],\qquad
\Gamma_n^{(2)}=2^{-11}n^{-27/2}\sigma^{-2}.
}
$$

The result applies to the whole actual bounded spectral subspace, including its continuous part, to bounded graph-source maps, and to the stated noncommuting compact responses. It does not apply to an arbitrary first-order forced coefficient without the stronger graph hypothesis.

The same estimate controls the derivative of the mechanical connection. For the ordinary native-coordinate connection $\mathcal A_y$, the directional bound is $\|D\mathcal A_y\|_{\rm op}\le4n/g_n$; the normalized orbit map carries the separate factor $\sqrt n$ recorded in the proof. A coordinate derivative sum carries an explicit additional ambient-dimension factor. For $n\ge32$, the preceding Jordan inequality also yields the full reciprocal-defect observation with
$\Delta_n^{(2)}=2^{-60}n^{-27}\sigma^{-4}$.

### A surviving full-nine comparison fiber

The [full-nine construction](work/surviving-nine-field.md) tests whether these geometric gains already force a positive pointwise comparison. At every sufficiently large rank divisible by four, a deterministic native tuple and an actual full-Fock vector can satisfy

$$
g_N\ge\frac{157}{80},\qquad
G_N\longrightarrow\operatorname{diag}\!\left(\frac{157}{400}I_8,\frac1{10}\right),
\qquad
F_N\longrightarrow\frac1{10},\qquad
J_N\longrightarrow\frac{26269}{5000}>5.
$$

The radius tends to $9/5$, the native matrix cap stays below two, and the existing harmonic-Gram exclusion threshold is passed. Retargeting an actual chiral occupation and controlling the ninth-direction variance gives

$$
\|(\Phi_N^{\rm Y}+2U_N)\psi_N\|^2
\le\frac45h_N+\frac{5024}{25}h_N^2.
$$

This multiplier residual is $O(h_N^{1/2})$, within the existing packet allowance. Nevertheless the jointly optimized gauge-comparison multiplication potential has limiting expectation strictly below $-7/4$. The same negative comparison remains below $-5/3$ throughout a fixed native-cap neighborhood of width $10^{-3}$. Only the centers have the vanishing balance residual.

This is an actual fiber obstruction to pointwise positivity under the explicitly checked intrinsic conditions. It is not a low-energy spatial state, heat contribution or source-capture result. The orbit kinetic debit is retained, and no survival of every previously deleted parametrized tube is asserted. Spatial derivatives and actual source/current occupation remain decisive.

## Verification

| File | Role |
| --- | --- |
| [quantitative-hardy.md](work/quantitative-hardy.md) | Singular algebraic geometry, explicit Hardy and Rellich constants, first-form transfer |
| [global-inertia-gate.md](work/global-inertia-gate.md) | All-radius Ward flux, physical charge debit, simultaneous product source |
| [graph-regularity.md](work/graph-regularity.md) | Original operator-domain estimate, second reciprocal weight, connection derivative |
| [surviving-nine-field.md](work/surviving-nine-field.md) | Full-nine noncentral actual fiber, balance residual and negative optimized comparison |
| [source.md](source.md) | Pinned dependency, external theorem and verification boundary |
| [polynomial_hardy_certificate.py](check/polynomial_hardy_certificate.py) | Exact geometric and graph constants; symbolic inequalities for every $n\ge2$ |
| [logarithmic_gate_certificate.py](check/logarithmic_gate_certificate.py) | Ward/charge coefficients, product induction and source powers |
| [noncentral_well_certificate.py](check/noncentral_well_certificate.py) | Exact ninth-direction limits and strict comparison margins |
| [polynomial-hardy-certificate.json](output/polynomial-hardy-certificate.json) | Reproducible Hardy/Rellich/graph check output |
| [logarithmic-gate-certificate.json](output/logarithmic-gate-certificate.json) | Reproducible Ward and product-source check output |
| [noncentral-well-certificate.json](output/noncentral-well-certificate.json) | Reproducible actual-fiber check output |

All **96 named check groups** pass, together with **9,207 exact rational rank inequalities**. The product certificate checks the polynomial identities underlying induction for an arbitrary finite number of children. The analytic proofs, external theorem hypotheses, physical domains and fermion normalizations were reviewed separately.

From this attempt directory, reproduce the committed outputs with:

~~~bash
uv run --offline --no-project check/polynomial_hardy_certificate.py --output output/polynomial-hardy-certificate.json
uv run --offline --no-project check/logarithmic_gate_certificate.py --output output/logarithmic-gate-certificate.json
uv run --offline --no-project check/noncentral_well_certificate.py --output output/noncentral-well-certificate.json
~~~

The certificates use exact standard-library rational arithmetic. They verify displayed algebra, constants and rank powers; they are not formal proofs of the analytic statements and are not numerical evidence for BFSS point spectrum.

## Frontier

The earlier unquantified Hardy constant and unpaid inertia-gate derivative have been resolved at the stated scope. The next unresolved step is dynamical: control the surviving current on the retained good-inertia region, or transfer the original leading pairing to an actual jointly restricted source with all noncommuting compact responses and unbounded primitives justified. The full-nine construction shows why the listed intrinsic conditions alone do not complete that step.

Neither a positive finite-mass point atom nor eventual massive-window exclusion is established.

# Normalized mass-window sources, whole-product Ward forms, and all-radius observation

**Goal.** Continue problem 0070: determine whether exact positive point eigenvalues of the canonical relative SU(N) BFSS operators can have a finite, strictly positive accumulation value of $2N\varepsilon_N$ along increasing ranks.

**Route.** Recover the existing near-isometric capture of the actual forest, use the fixed-rank charge-scale curvature envelope to regularize at the natural mass window, pay the full Ward derivative of a common-width product gate, and sum radius-dependent commuting-pair observations on the original form domain.

**Status.** Four conditional source and original-operator estimates have been proved and independently checked at their stated scope. The finite-mass positive point-spectrum problem remains open.

**One-sentence conclusion.** The complete actual source can be normalized and regularized at the natural $N^{-1}$ energy scale; a redesigned whole-product gate has its full Ward flux paid, and explicitly shrinking commuting-pair tubes can be deleted from the actual hard current at every radius without a position-moment assumption.

## 1. A correction to the preceding norm-capture frontier

The [norm-capture note](work/norm-capture.md) verifies that the original adaptive forest already has the required estimate

$$
\|f\|^2-\|F_Nf\|^2
\le C\frac{N^{11/2}}R q_{H_N}[f]
+C\left(\frac{N^{11/2}}R+\frac{N^{11}}{R^2}
+\frac{N^{83/2}}{R^3}\right)\|f\|^2.
$$

The later retained-source corrections and soft-current decomposition use this same analysis map. They do not replace the complete forest coefficient.

Consequently, at precisely the preceding batch's already paid floor and graph-gate parameters,

$$
1-\|v_N\|^2
=O_B(\mathfrak K_N^{-1}N^{-166/7}).
$$

Normalization therefore preserves its joint good-inertia support and gives relative charge and Hamiltonian residuals

$$
O_{A,B}(\mathfrak K_N^{-1}N^{-239/14}),
\qquad
O_{A,B}(\mathfrak K_N^{-1/2}N^{-43/14}),
$$

respectively, with hard current $q/3+o(q)$.

This explicitly supersedes the preceding interpretation that lower norm capture of the complete forest was still missing. The earlier source and current estimates remain valid. The correction is recorded here; the earlier attempt is not edited.

The capture applies to the complete forest, retaining all sectors, centers, patterns, and continuous labels. It supplies no near-unit norm for a particular hard child, hard row, or selected terminal family.

## 2. The spectral cutoff can be placed at the natural mass scale

The [natural-window source theorem](work/natural-mass-window-source.md) uses the original fixed-rank signed curvature bound

$$
|M_n[u,w]|
\le2C_n\left(
\sqrt{q_{H_n}[u]q_{H_n}[w]}
+\sqrt{q_{H_n}[u]}\|w\|
+\|u\|\sqrt{q_{H_n}[w]}
\right).
$$

No rank-uniform bound for $C_n$ is assumed. Summing it over the actual graded forest costs only

$$
\widehat C_N=2\sqrt N\max_{2\le n\le N}C_n.
$$

Let $\mathfrak S_N$ bound the actual compact-soft curvature and $\mathfrak D_N$ the original soft primitive. These quantities are fixed before the external floor. Set

$$
G_N=1+\widehat C_N+\mathfrak S_N+\mathfrak D_N,\qquad
C_*(N)\ge G_NN^2,\qquad
\mathfrak R_N=C_*(N)N^{227/14}.
$$

The complete original source then obeys

$$
r_N\le C_B\left(G_N^{-7/4}N^{-5}
+G_N^{-1}N^{-46/7}\right)
=O_B(G_N^{-1}N^{-5}).
$$

Both terms are kept. Because $G_N$ has no rank upper bound, no uniform dominance of the first term is inferred.

For the prescribed physical mass window $q^2\in[A/(2N),B/(2N)]$, use

$$
\Lambda_N=2B/N,\qquad \zeta_N=G_N^{-1}N^{-6},\qquad
v_N=\Phi_N\mathbf1_{[0,\Lambda_N]}(H_{\rm tot})\eta.
$$

Here $\Phi_N$ is the previously established smooth own-child graph-gate product, with the note's explicit child accuracies. The order matters. The spectral step first puts the actual coefficient in the Hamiltonian domain; the scalar product is then applied using its proved graph-domain theorem.

For $\psi_N=v_N/\|v_N\|$,

$$
\boxed{
\|\psi_N\|=1,\qquad \psi_N\in D(H_{\rm tot}),\qquad
\max_\alpha\frac{\|T_\alpha\psi_N-q\psi_N\Gamma_\alpha\|}{q}
+\frac{\|(H_{\rm tot}-q^2)\psi_N\|}{q^2}
=O_{A,B}(G_N^{-1}N^{-9/2}).
}
$$

The actual unweighted hard current has additional relative transfer error $O_{A,B}(N^{-4})$, and its inherited leading value remains $q/3+o(q)$. The complete norm deficit is

$$
1-\|v_N\|^2
=O_B(G_N^{-1}N^{-89/7}+G_N^{-2}N^{-9}).
$$

All children have simultaneous inner-good inertia support. Exact spectral support is not preserved by the graph gate, but the resulting squared mass above the prescribed natural cutoff is only

$$
\|\mathbf1_{(\Lambda_N,\infty)}(H_{\rm tot})\psi_N\|^2
=O_B(G_N^{-4}N^{-24}).
$$

The bounded soft-curvature term has been paid at its correct cost
$\mathfrak S_Nr_N/q^2$, not at the smaller charge-scale cost. No derivative of the original source residual is taken. The uncontrolled growth of the intrinsic constants remains part of the floor; the displayed $N^{255/14}$ power does not make the full floor polynomial in rank.

## 3. The entire product mask now has a full Ward identity

The [whole-product Ward note](work/product-inertia-ward.md) concerns a different gate. It uses the common radius

$$
\mathscr R^2=1+|Z_{\rm center}|^2+\sum_a|X_a|^2
$$

in every logarithmic width $K_{n_a}\mathscr R^2$. The center coordinates are normalized by the original canonical kinetic metric. The outer threshold retains the earlier spectator-radius construction, including the centers as arbitrary spectators; the inner threshold is now
$\omega_a=\Omega_a\exp(-K_{n_a}\mathscr R^2)$.

For $F=\Phi^2=\prod_a\cos^2\theta_a$, the universal finite-product inequality

$$
|\nabla F|^2
\le4F(1-F)\sum_a|\nabla\theta_a|^2
\le\sum_a|\nabla\theta_a|^2
$$

avoids an extra number-of-children factor. The common denominator leaves the cross-gap weight
$(\mathscr R g_a)^{-1}\le(\sigma_ag_a)^{-1}$, which is paid by the existing physical Hardy theorem.

The full flux divided by $q$ is $O(\epsilon N^{7/4})$ for the total primitive and $O(\epsilon N^{11/4})$ for the complete actual hard row. At $\epsilon\le N^{-4}$, both tend to zero. The ordinary hard projections retain their order:

$$
Y_F^{\rm hard}=F B_c+\sum_aC_aF B_aC_a.
$$

The resulting actual source identity is

$$
\boxed{
3\mathfrak J_F^{\rm hard}
=q\|\eta\|^2
-i[H_{\rm tot},Y_F^{\rm hard}]_{\rm weak}
[\eta\Gamma_\alpha,\eta]+o(q).
}
$$

The soft-charge square-sum, every product derivative, and every Hamiltonian projection correction are included in the displayed error budgets in the proof.

The good primitive remains unbounded. Its commutator is a continuous weak form; the theorem does not assert $Y_F^{\rm hard}\eta\in L^2$ or justify cancelling that term by pairing an unbounded operator with a small residual. Combining the already known leading current with the separately verified full-forest capture does show that this particular weak pairing is $o(q)$. That consequence is not an independent source cancellation or a sign estimate for the surviving current.

## 4. Commuting-pair current deletion now covers every radius

The [all-radius theorem](work/all-radius-commuting-pairs.md) uses the complete commuting-pair family inside the ball $|y|\le R$. It retains the full finite-rank entropy codimension

$$
\gamma_{n,k}=\frac{kn^2-2kn-81}{n^2-1},
\qquad n\ge400,\qquad k\in\{1,4\}.
$$

For $R_j=2^j$, free parameters $\mathcal E\ge1$ and $0<\vartheta\le1$, the absolute tube width is

$$
w_j=\epsilon_k\,
\vartheta^{1/(\gamma_{n,k}d)}
\mathcal E^{-9/(2\gamma_{n,k})}
R_j^{\,1-(18+64/d)/\gamma_{n,k}}
(1+j)^{-9/\gamma_{n,k}},
\qquad d=n^2-1.
$$

Here $(\epsilon_4,c_4)=(1/2000,1)$ and
$(\epsilon_1,c_1)=(2^{-48},5)$. The specified shell portions of these tubes form $\mathcal B_{n,k}(\mathcal E,\vartheta)$. On the entire original physical form domain,

$$
\boxed{
\int(1+r^2)\mathbf1_{\mathcal B_{n,k}}|u|^2
\le \frac{40}{\mathcal E}q_{L_n}[u]
+\frac{160}{3}\vartheta e^{-c_kd}\|u\|^2.
}
$$

The proof splits each shell at its actual spectral energy
$E_j=\mathcal E R_j^2(1+j)^2$. The low part has exponentially small spatial observation; the high part is paid by the original energy. The two series converge. Monotone convergence proves the weighted integral finite without assuming a position moment.

This also gives actual Dirichlet gaps $>g_kE_j$, whole low-spectrum and exact scalar-right-action observations, an original shifted-resolvent bound, and buffered weighted gradient estimates. The compact-response transfer retains a uniform condition-number factor; it does not preserve every displayed numerical constant.

For the unchanged actual hard current, choose

$$
\vartheta_N=N^{-4},\qquad n_a\ge400.
$$

The relative absolute deletion cost for all such children at once is

$$
\boxed{
O_{A,B}\left(
\mathcal E^{-1}N^{-1/2}
+\mathcal E^{-1}N^{-3/2}
+N^{-5/2}\right)=o(1).
}
$$

The original coefficient and its forced equation are not changed. This is an absolutely integrable scalar restriction of the current, not a new sharp-cutoff source or an unproved geometric Ward identity. The previous intrinsic paired-commutator and spatial-Gram criteria extend shell by shell to these all-radius regions.

## What remains

All source constructions above are conditional on an original exact positive physical eigenstate. A normalized canonical quasimode still does not establish original point spectrum.

The geometric tube shrinks with radius; a fixed angular-defect condition at arbitrarily large radius is not proved. The complementary configurations and children below the stated onset remain. No sign or coercivity estimate for their surviving hard current is obtained.

The smooth graph gate and the common-width Ward gate are separate constructions. Their results do not automatically combine into a new single coefficient with all properties simultaneously.

The next substantive obstruction is a dynamical or signed-current estimate on the retained complement, with the complete original source and weak domains preserved. Norm loss, the large auxiliary spectral cutoff, and the fixed-radius ceiling are no longer the same obstacles they were in the preceding notes.

## Files and reproducibility

| General proof | Exact arithmetic or symbolic check | Output |
| --- | --- | --- |
| [Forest capture](work/norm-capture.md) | [24 checks](check/norm_capture_certificate.py) | [JSON](output/norm-capture-certificate.json) |
| [Natural mass window](work/natural-mass-window-source.md) | [18 checks](check/natural_window_certificate.py) | [JSON](output/natural-window-certificate.json) |
| [Whole-product Ward form](work/product-inertia-ward.md) | [31 checks](check/product_ward_certificate.py) | [JSON](output/product-ward-certificate.json) |
| [All-radius geometry](work/all-radius-commuting-pairs.md) | [42 checks](check/all_radius_commuting_pairs_certificate.py) | [JSON](output/all-radius-certificate.json) |

From this attempt directory:

~~~bash
uv run --offline --no-project check/norm_capture_certificate.py --output output/norm-capture-certificate.json
uv run --offline --no-project check/natural_window_certificate.py --output output/natural-window-certificate.json
uv run --offline --no-project check/product_ward_certificate.py --output output/product-ward-certificate.json
uv run --offline --no-project check/all_radius_commuting_pairs_certificate.py --output output/all-radius-certificate.json
~~~

These are exact coefficient and symbolic checks, not numerical physics experiments or formal verification of the analytic inputs. No rank scan, sampled matrix configuration, or new example was used in this attempt. Source pins, the correction history, independent review, and the distinctions between the four results are recorded in [source.md](source.md).

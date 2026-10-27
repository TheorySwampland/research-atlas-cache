# Full coupled Ward, actual graph sources, and commuting-pair exclusion

**Goal.** Continue problem 0070: decide whether exact positive point eigenvalues of the canonical relative SU(N) BFSS operators can satisfy $2N_j\epsilon_j\to\mu^2\in(0,\infty)$ along increasing ranks.

**Route.** Pay the spectator derivatives of the published coupled inertia gate, upgrade the actual forced coefficient to the Hamiltonian graph at an explicit larger external floor, and exclude broader spatial families by an ambient covering argument and a constructive commutator approximation.

**Status.** New original-operator Ward, source-domain and spatial-observation estimates; the finite-mass positive point-spectrum question remains unresolved.

**One-sentence conclusion.** The coupled gate now has a paid full Hamiltonian Ward form; an explicitly regenerated graph source retains the leading unweighted hard current, while fixed neighborhoods of arbitrary commuting pairs, and specified near-commutator and spatial-Gram sublevels, have actual spectral and current exclusion bounds.

## 1. The omitted full Hamiltonian Ward term is now controlled

The [full coupled Ward theorem](work/full-coupled-ward.md) retains exactly the preceding gate, including its spectator-dependent outer threshold, its inner threshold and its source floor. Write

$$
\mathscr R^2=1+\sum_{a:n_a\ge2}|X_a|^2,\qquad
\zeta_a=\sin^2\theta_a.
$$

The full derivative has the exact form

$$
\nabla\zeta_a
=D_a^{\rm loc}\zeta_a
-\frac{\pi\sin(2\theta_a)}
{\beta_{n_a}K_{n_a}\sigma_a^2\mathscr R^2}X_{\rm int}.
$$

The second term is a common-radius direction. The original total Hamiltonian, including all centers in its energy budget, gives

$$
\int\mathscr R^{-1}|\nabla_{\rm int}u|^2
\le4\left[q_{H_{\rm tot}}[u]
+(4\sqrt2N^{3/2}+1)\|u\|^2\right].
$$

Combining this with the already proved bad-region observation gives, on the actual hard columns $u_a=C_a\eta$,

$$
\boxed{
\frac{\sum_{\pi,a}|R^{\rm tot}_a[u_a\Gamma_\alpha,u_a]|}{q}
\le C_{A,B}\left(\epsilon N^{3/2}+\epsilon^2N^{9/4}\right).
}
$$

For the preceding $\epsilon\le N^{-4}$, the old child-local term is $O(N^{-5/2})$ and the newly paid total-radius term is $O(N^{-23/4})$. No additional rank cutoff or position moment is needed.

The actual compact-response equation also pays the noncommuting hard-projection correction for $Y_a=\zeta_aB_a$:

$$
\left\|i\bigl([H_{\rm tot},C_a]Y_aC_a+
C_aY_a[H_{\rm tot},C_a]\bigr)\right\|
\le C\tau_a/R_{n_a}.
$$

At $\tau_a=N^{-3}$ its total pairing is $O(N^{-3/2})$ relative to $q$. The exact compressed identity is retained:

$$
3C_a\zeta_aM_aC_a
=\frac12C_a\{\zeta_a,Q_a\}C_a
-i[H_{\rm tot},C_aY_aC_a]
+C_aR^{\rm tot}_aC_a+i\mathcal F_a.
$$

Here the Hamiltonian commutator is its continuous extension from the original physical core to the charge graph. The unbounded primitive is not declared to be a bounded generator or to preserve the charge domain. A Ward form with an arbitrary additional weight, or an entire product mask multiplying an arbitrary child primitive, has different derivative terms and is not included automatically.

## 2. A genuine graph source now carries the unweighted hard current

The [graph-source theorem](work/graph-source-regularization.md) addresses a separate domain mismatch. The original first-order source does not automatically lie in the Hamiltonian graph. Its existing residual order also does not pay a naive spectral deletion under the available polynomial curvature-form bound.

The new construction explicitly regenerates the actual forest coefficient at a larger, already admissible floor. Put

$$
\mathfrak K_N=
1+A_{\rm M}+B_{\rm M}+\mathfrak S_N+\mathfrak D_N,
\qquad
C_*(N)\ge N^{13}\mathfrak K_N,
\qquad
\mathfrak R_N=C_*(N)N^{227/14}.
$$

The curvature constants and intrinsic soft-response constants in $\mathfrak K_N$ are selected before this external floor. Their full size is retained; no polynomial upper bound for them is assumed.

Use the prescribed linear map

$$
u_N=\mathbf1_{[0,\Lambda_N]}(H_{\rm tot})\eta,\qquad
v_N=\Phi_Nu_N,\qquad
\Lambda_N=\mathfrak K_NN^{27},
$$

where $\Phi_N$ is a product of the preceding smooth child graph gates, with explicit accuracies depending on $N,n$ and $\mathfrak K_N$. It is a different product from the spectator-coupled first-form gate.

The resulting actual coefficient satisfies

$$
\boxed{
v_N\in D(H_{\rm tot}),\quad \|v_N\|\le1,\quad
\max_\alpha\|T_\alpha v_N-qv_N\Gamma_\alpha\|
=O_{A,B}(\mathfrak K_N^{-1}N^{-123/7}),
}
$$

$$
\boxed{
\|(H_{\rm tot}-q^2)v_N\|
=O_{A,B}(\mathfrak K_N^{-1/2}N^{-57/14}),
\qquad
\|H_{\rm tot}v_N\|=O_{A,B}(N^{-1}).
}
$$

Every nontrivial child has simultaneous regular-inertia support at the note's explicit new thresholds. The actual noncommuting hard projections are retained, and

$$
\boxed{
\frac{|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm hard}(v_N)|}{q}
=O_{A,B}(N^{-18/7}),\qquad
\mathcal J_{\rm hard}(v_N)=q/3+o(q).
}
$$

This is an unweighted hard-current conclusion, conditional on the original exact-witness reduction. It does not assert a corresponding global form bound for an arbitrary scalar-weighted current.

The two original source terms are both paid. At the new floor the second one dominates:

$$
r_N\le C_B\left(
\mathfrak K_N^{-7/4}N^{-97/4}
+\mathfrak K_N^{-1}N^{-123/7}\right).
$$

The construction uses no derivative of the original residual. It does not reuse the earlier coefficient while simply assigning it a smaller residual.

There is also a separate jointly supported graph hard row $\Phi_\pi C_au_\pi$. Its additional relative current error is $O(N^{-9/2})$, its first-order row residual is $O(N^{-1})$, and its Hamiltonian row residual is $O(N^{-5/2})$. These larger row errors retain the compact-projection commutators and are not confused with the single-coefficient estimates.

The graph observations from the preceding batch, including the second reciprocal inertia and native-connection derivative bounds, now apply to the constructed source. No rank-uniform lower norm capture is obtained; normalization of this source could amplify its residual.

## 3. Spatial exclusion now includes one commuting pair and seven free fields

The [commuting-pair theorem](work/commuting-pair-spatial-exclusion.md) replaces the former four-unitary/fixed-spectrum family by

$$
\mathcal F_{n,k}
=SO(9)\cdot\left\{y\in\mathfrak h_0(n)^9:
|y|\le9/5,\quad
[y_{2j-1},y_{2j}]=0\ (1\le j\le k)\right\}.
$$

The paired joint spectra and amplitudes vary freely, and the remaining $9-2k$ matrices are arbitrary. There is no operator-norm cap.

A net in operator norm for the diagonalizing unitaries controls their conjugation of arbitrary Hilbert--Schmidt bounded matrices. The complete covering cost has leading dimension $(9-k)n^2$, and includes the lower-order spectral parameters and all spatial rotations. It is a full ambient spatial-volume estimate, without a quotient-volume or fermion-dimension replacement.

For $d=n^2-1$ and every integer $n\ge400$:

| Family | Tube width | Original native Dirichlet gap | Whole $[0,1]$ squared spectral observation |
| --- | ---: | ---: | ---: |
| Four commuting pairs | $1/2000$ | $>35$ | $\le4e^{-d}$ |
| Four commuting pairs | $1/4000$ | $>80$ | $\le4e^{-29d/8}$ |
| One commuting pair, seven free matrices | $2^{-48}$ | $>120$ | $\le4e^{-5d}$ |
| One commuting pair, seven free matrices | $2^{-49}$ | $>140$ | $\le4e^{-45d/8}$ |

The observer includes the complete low spectral space and needs no interior margin. The buffered outer tubes transfer their exponents to the exact compact response, the noncommuting hard columns and local physical gradients.

With $m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\}$ and the already existing source order $r_N=O(N^{-13/4})$, the relative current and own-mask Ward debits are

$$
\begin{array}{ll}
k=4:&O(N^{-5/2}(1+\log N)^{1/3})+O(N^{-10/3}),\\
k=1:&O(N^{-37/2}(1+\log N)^{1/3})+O(N^{-10/3}).
\end{array}
$$

Constants depend on the displayed fixed widths. In particular the one-pair width is very small; the theorem does not turn its asymptotic source estimate into a practical finite-rank onset.

The enlargement is explicit. One family of full-nine irreducible centers lies more than $1/6$ from the old central family. A second family uses the previous actual Haar/chiral inputs with ninth amplitude squared $3/20$, rather than $1/10$. It has positive full inertia, lies more than $7/100$ from the old family in the limit, exceeds the old deep-potential threshold, and retains the actual finite-Fock balance estimate

$$
\|(\Phi_n(y)+2U_n(y))\psi_n\|^2
\le\frac6{5d}+\frac{4944}{25d^2}.
$$

No new optimized negative-comparison claim is needed. The spatial theorem applies to every parameter in the enlarged family and to its full stated tube.

## 4. The excluded sets have intrinsic commutator and Gram criteria

The [constructive commutator theorem](work/algebraic-commutator-observation.md) makes the family observation usable without fitting a spectral ansatz. Let

$$
\mathcal C_{k,n}(y)=
\min_{O\in SO(9)}
\left(n\sum_{j=1}^k
\|[y^O_{2j-1},y^O_{2j}]\|_{\rm HS}^2\right)^{1/2}.
$$

A randomly shifted spectral-bin construction yields commuting approximants that preserve trace and decrease each matrix norm. It gives the uniform estimate

$$
\boxed{
\operatorname{dist}(y,\mathcal F_{n,k})^3
\le\sqrt{\frac{27}{32}}\,\sqrt{k}\,\frac95\,
\mathcal C_{k,n}(y),\qquad |y|\le9/5.
}
$$

No external approximate-commuting-matrix theorem or operator cap is used. For the spatial Gram matrix $G_{ij}=\operatorname{Tr}(y_iy_j)$, there is also

$$
\operatorname{dist}(y,\mathcal F_{n,k})^2
\le\lambda_1(G)+\cdots+\lambda_k(G).
$$

Consequently the table's inner observations and current deletion apply to either of the actual regions

$$
|y|\le R,\qquad
\mathcal C_{k,n}(y)\le\frac{\delta_k^3}{R\sqrt{k}}
\quad\text{or}\quad
\lambda_1(G)+\cdots+\lambda_k(G)\le\delta_k^2,
$$

where $R=9/5$, $\delta_1=2^{-49}$ and $\delta_4=1/4000$. Both alternatives are contained in the same tube, so their union incurs no extra observation factor.

Only the selected paired commutators are constrained. The cross-pair commutators and other matrices remain free; this is not an assertion that the total bosonic potential is small. The exact conversion back to physical coordinates is included in the note.

## Files, checks and continuation

| Proof | Reproducible certificate |
| --- | --- |
| [Full coupled Ward](work/full-coupled-ward.md) | [Script](check/full_coupled_ward_certificate.py), [output](output/full-coupled-ward-certificate.json) |
| [Actual graph source](work/graph-source-regularization.md) | [Script](check/graph_source_certificate.py), [output](output/graph-source-certificate.json) |
| [Commuting-pair spatial exclusion](work/commuting-pair-spatial-exclusion.md) | [Script](check/commuting_pair_spatial_certificate.py), [output](output/commuting-pair-spatial-certificate.json) |
| [Algebraic commutator observation](work/algebraic-commutator-observation.md) | [Script](check/commutator_distance_certificate.py), [output](output/commutator-distance-certificate.json) |

All source pins, review scope and remaining limitations are recorded in [source.md](source.md). From this attempt directory:

~~~bash
uv run --offline --no-project check/full_coupled_ward_certificate.py --output output/full-coupled-ward-certificate.json
uv run --offline --no-project check/graph_source_certificate.py --output output/graph-source-certificate.json
uv run --offline --no-project check/commuting_pair_spatial_certificate.py --output output/commuting-pair-spatial-certificate.json
uv run --offline --no-project check/commutator_distance_certificate.py --output output/commutator-distance-certificate.json
~~~

All four certificates pass. They contain **142 named primary checks**: 35 non-rank Ward checks, 31 graph-source checks, 70 spatial checks and 6 commuting-approximation groups. The Ward script additionally executes **10,230 rational rank inequalities** at ranks 2 through 1024; its counter is incremented by the actual assertion calls. The last script executes **4,939 assertions**, including 165 rational matrix/width cases over 707 exact shift intervals.

The certificates check exact algebra, finite rational exponential bounds, source powers and the explicit spectral-bin construction. Pure analytic inputs are kept separate from executed checks; none of these scripts formally verifies an analytic theorem or computes a BFSS point eigenvalue.

The remaining current lies outside the stated geometric deletions. No theorem forces that complementary geometry to have a small commutator defect, supplies a favorable sign for its good-inertia current, or proves sufficient norm capture. The graph source gives access to stronger domain estimates, and the coupled Ward omission is paid, but neither positive finite-mass point-spectrum accumulation nor eventual massive-window exclusion has been proved.

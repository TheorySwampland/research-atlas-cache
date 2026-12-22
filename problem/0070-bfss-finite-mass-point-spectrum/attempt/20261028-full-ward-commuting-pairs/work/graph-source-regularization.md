# Actual Hamiltonian-graph sources with joint regular support

## Result and the price of the upgrade

A sufficiently accurate original first-order forest source can be replaced by a genuine Hamiltonian-graph source while retaining its leading **unweighted hard current** and simultaneous good-inertia support. The proof does not differentiate the original residual. It first applies a bounded total-energy spectral projection, then a product of the smooth child graph gates from the preceding batch.

The original $O(N^{-13/4})$ source bound is not sufficient for the current estimate used here. The following theorem explicitly pays a larger external forest floor. Its inner inertia threshold also differs from the preceding coupled first-form gate. Neither cost is suppressed.

Fix a positive parent mass window

$$
q^2\in[A/(2N),B/(2N)],\qquad 0<A<B.
$$

The original canonical source and all sixteen equations are

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad T_\alpha^2=H=H_c+\sum_aH_a\ge0,
\qquad \|\eta\|\le1,\quad \max_\alpha\|e_\alpha\|\le r_N.
\tag{1}
$$

All norms are the original normalized column norms, with the full terminal-pattern and continuous-label measures. Only nontrivial children $n_a\ge2$ are indexed; their ranks sum to at most $N$.

Let $A_{\rm M},B_{\rm M}$ be the rank-independent constants in the pinned polynomial weak-curvature theorem. Let $\mathfrak S_N$ bound the actual total soft-curvature operator from the preceding batch, and let $\mathfrak D_N$ be the source's soft Ward-primitive bound. Set

$$
\mathfrak K_N=1+A_{\rm M}+B_{\rm M}+\mathfrak S_N+\mathfrak D_N.
\tag{2}
$$

These constants are fixed before the external forest floor. Choose

$$
C_*(N)\ge N^{13}\mathfrak K_N,
\qquad
\mathfrak R_N=C_*(N)N^{227/14},
\tag{3}
$$

also keeping any already required larger floor. Apply the original forest construction at this floor; the symbol $\eta$ below denotes that actual coefficient, not the coefficient at an earlier floor with a reassigned error bound.

For all sufficiently large parent ranks, there is a concrete modified coefficient $v_N$ with

$$
v_N\in D(H),\qquad \|v_N\|\le1,
\tag{4}
$$
$$
\boxed{
\max_\alpha\|T_\alpha v_N-qv_N\Gamma_\alpha\|
=O_{A,B}\!\left(\mathfrak K_N^{-1}N^{-123/7}\right),
}
\tag{5}
$$
$$
\boxed{
\|(H-q^2)v_N\|
=O_{A,B}\!\left(\mathfrak K_N^{-1/2}N^{-57/14}\right),
\qquad \|Hv_N\|=O_{A,B}(N^{-1}).
}
\tag{6}
$$

It has simultaneous inner-good support in every nontrivial child, at the explicit thresholds in (25) below. For the same actual noncommuting hard projections $C_a=I-P_{n_a,N^{-3}}$,

$$
\boxed{
\frac{|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm hard}(v_N)|}{q}
=O_{A,B}(N^{-18/7}),
\qquad
\mathcal J_{\rm hard}(v_N)=q/3+o(q).
}
\tag{7}
$$

The last assertion is conditional on the inherited canonical reduction of an actual massive-window witness. No witness is asserted to exist. All parameters are fixed by the parent rank and intrinsic child operators before the witness is chosen: the construction is the linear map $\Phi_N\Pi_{\Lambda_N}$ applied to the regenerated actual coefficient, not a choice of an unrelated trial vector. This proves a source-domain upgrade, not a spectral-existence or exclusion statement.

The normalization in (4) is an upper bound in the inherited column norm. No rank-uniform lower norm capture is proved. Dividing by the norm of the new coefficient could enlarge its residuals, so (5)--(6) are not presented as a new normalized quasimode construction.

There is also a jointly supported Hamiltonian-graph hard row, described below. Its larger compact-projection residual remains explicit. None of the spectral projections, hard projections, or scalar gates is commuted past another without a proved identity.

## Pinned source and the admissible floor

The source unit is read-only at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The immediate predecessor is the published [joint-inertia-source attempt](https://github.com/TheorySwampland/research-atlas-cache/tree/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source), at commit 6875c8ac9e4de5343936e4f452acbb5583e2fe98.

The [pinned soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md#paying-the-source-at-all-ranks), equations (23)--(25), gives the actual complete source budget

$$
r_N\le C_B\left(
C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}
\right).
\tag{8}
$$

That source explicitly states that the intrinsic choices $R_n$, the compact response, and the selected projections precede the external floor, and that the floor can be enlarged further. Its original fast-and-current error remains $o(q)$ when $C_*(N)\to\infty$. The [hard-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md), equation (21), records the same two-term source budget. The [family-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md) likewise retains any already required larger floor.

The preceding [compact-current transfer](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/compact-current-transfer.md) supplies

$$
\mathcal M_{\rm hard}=\mathcal M_{\rm bare}-\mathcal S,
\qquad \|\mathcal S\|\le\mathfrak S_N,
\qquad
\mathfrak S_N=3c_2N\max_{2\le n\le N}R_n^2
\tag{9}
$$

as a permissible bound. Both $\mathfrak S_N$ and $\mathfrak D_N$ depend only on those already selected intrinsic child responses, uniformly in $0\le\tau\le1/2$. Neither depends on the new external floor. Thus (2)--(3) are not self-referential.

Substituting (3) into the **two** terms of (8) gives

$$
\boxed{
r_N\le C_B\left(
\mathfrak K_N^{-7/4}N^{-97/4}
+\mathfrak K_N^{-1}N^{-123/7}\right)
=O_B(\mathfrak K_N^{-1}N^{-123/7}).
}
\tag{10}
$$

The second term dominates at this enlarged floor. Retaining only the faster first term would give an incorrect source order. The displayed minimum new external power is $\mathfrak K_NN^{409/14}$, rather than the preceding $N^{241/14}$ factor with its earlier intrinsic calibration. No polynomial upper bound for $\mathfrak K_N$ or the intrinsic onset radii is asserted.

The soft Ward source term remains paid because $\mathfrak D_N\le\mathfrak K_N$ and $\mathfrak D_Nr_N/q=O_{A,B}(N^{-239/14})$. With $\tau_a=N^{-3}$ and $R_n\ge1$, the soft-width budget is still $O(N^{-2})$. Therefore the unweighted hard current at the regenerated source has the inherited $q/3+o(q)$ value.

## A total physical curvature-form envelope

The [pinned polynomial curvature theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-polynomial-curvature-form.md), equations (1) and (18), proves

$$
|M_n[u,u]|\le A_{\rm M}t n q_{H_n}[u]
+B_{\rm M}t^{-4}n^{28}\|u\|^2,
\qquad 0<t\le1,
\tag{11}
$$

with its form-sandwich bilinear interpretation. We use **only $t=1$**. Tensoring with the actual spectators and retaining the graded child multipliers gives

$$
|\mathcal M_{\rm bare}[u,u]|
\le A_{\rm M}Nq_H[u]+B_{\rm M}N^{28}\|u\|^2.
$$

Here $\sum_an_aq_{H_a}\le Nq_H$, $\sum_an_a^{28}\le N^{28}$, and the centers add nonnegative energy but no curvature. These inequalities remain valid on the actual direct sum and normalized column space. Equation (9) therefore gives the positive envelope

$$
F_N=A_{\rm M}NH+(B_{\rm M}N^{28}+\mathfrak S_N)I,
\qquad
F_N[u]\le\mathfrak K_N\left(Nq_H[u]+N^{28}\|u\|^2\right),
\tag{12}
$$
$$
|\mathcal M_{\rm hard}[u,w]|
\le F_N[u]^{1/2}F_N[w]^{1/2}.
\tag{13}
$$

The form is the original signed weak form. It is not the absolute curvature multiplier. Right Clifford multiplication commutes with $F_N$ and preserves its norm. Consequently

$$
|\mathcal J_{\rm hard}(u)-\mathcal J_{\rm hard}(w)|
\le F_N[u-w]^{1/2}\left(F_N[u]^{1/2}+F_N[w]^{1/2}\right).
\tag{14}
$$

This controls the actual hard current including every compact-soft cross leg. Arbitrary measurable scalar weights do not inherit (11), and no such weighted transfer is claimed here.

## Spectral regularization: the parameterized theorem

For any $\Lambda>q^2$, let

$$
\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(H),\qquad
u=\Pi_\Lambda\eta,\qquad w=(I-\Pi_\Lambda)\eta.
$$

Every $T_\alpha$ commutes strongly with $\Pi_\Lambda$, because $H=T_\alpha^2$. The right $\Gamma_\alpha$ also commutes with it. The original equation thus implies

$$
T_\alpha u=qu\Gamma_\alpha+\Pi_\Lambda e_\alpha,
\tag{15}
$$
$$
\boxed{
\|w\|\le\frac{r_N}{\sqrt\Lambda-q},
\qquad
\|T_\alpha w\|\le
\frac{\sqrt\Lambda}{\sqrt\Lambda-q}r_N.
}
\tag{16}
$$

Indeed, on the high sector the commuting operators $T_\alpha$ and right $\Gamma_\alpha$ have $|T_\alpha-q\Gamma_\alpha|\ge\sqrt\Lambda-q$, and the ratio $|T_\alpha|/|T_\alpha-q\Gamma_\alpha|$ is at most $\sqrt\Lambda/(\sqrt\Lambda-q)$.

The vector $u$ belongs to every bounded-energy operator graph. Applying $T_\alpha+q\Gamma_\alpha$ to (15) is legitimate on the spectral range and gives

$$
\boxed{
\|(H-q^2)u\|\le(\sqrt\Lambda+q)r_N.
}
\tag{17}
$$

This differentiates the spectrally regularized residual, not the original residual.

Set $a_N=A_{\rm M}N$, $b_N=B_{\rm M}N^{28}+\mathfrak S_N$, and $F_0=F_N[\eta]$. Since the spectral projection contracts the $F_N$ form, (14)--(16) give the explicit current bound

$$
\boxed{
|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm hard}(u)|
\le2r_N\sqrt{F_0}\,
\frac{\sqrt{a_N\Lambda+b_N}}{\sqrt\Lambda-q}.
}
\tag{18}
$$

For $\Lambda\ge4q^2$ this is at most
$4r_N\sqrt{F_0}\sqrt{a_N+b_N/\Lambda}$. Even as $\Lambda\to\infty$, this bound retains a term of size $r_N\sqrt{F_0a_N}$. At the old source order, its polynomial estimate is of order $r_NN^{29/2}$ before division by $q$, which is not small. Merely raising the cutoff does not solve that debit. Taking $t>1$ in (11) would not be an available remedy.

### The enlarged-floor calibration

Choose

$$
\Lambda_N=\mathfrak K_NN^{27}.
\tag{19}
$$

For the fixed mass window and all sufficiently large $N$, $\Lambda_N\ge4q^2$. Since $q_H[\eta]\le(q+r_N)^2=O_B(N^{-1})$,

$$
F_0=O_B(\mathfrak K_NN^{28}),\qquad
F_N[w]\le8\mathfrak K_NNr_N^2.
$$

Thus (10), (17), and (18) imply

$$
\frac{|\mathcal J_{\rm hard}(\eta)-\mathcal J_{\rm hard}(u)|}{q}
\le C_{A,B}\mathfrak K_Nr_NN^{15}
=O_{A,B}(N^{-18/7}),
\tag{20}
$$
$$
\nu_N:=\|(H-q^2)u\|
=O_B(\mathfrak K_N^{-1/2}N^{-57/14}),
\qquad
G:=\|Hu\|\le q^2+\nu_N=O_B(N^{-1}).
\tag{21}
$$

The cutoff is high, but the retained vector's actual Hamiltonian norm is small. This follows from the original first-order equation and its paid residual, rather than the crude norm bound $\|Hu\|\le\Lambda_N\|u\|$.

## A joint smooth product on the total Hamiltonian graph

The preceding [smooth graph-core theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/smooth-graph-core.md) applies at every child rank. Use

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
\alpha_n=\frac2{d_nn^{1/3}},\quad L_n=\alpha_nH_n,
\quad \sigma_n=(1+|y_n|^2)^{1/2}.
$$

For a common parameter $0<\zeta\le1$, choose the child gate accuracy

$$
\epsilon_{N,n}=\zeta\alpha_n\frac nN,
\qquad
\Phi_\pi=\prod_{a\in\pi}\chi_{\epsilon_{N,n_a}}(y_a).
\tag{22}
$$

The gates depend on their own child coordinates. They are globally smooth and invariant. This is a new product; it is not identified with the preceding spectator-coupled first-form gate.

For $v\in D(H)$ define

$$
S[v]=3\|Hv\|+7q_H[v]^{1/2}+20\|v\|,
\qquad c=59/128,\quad m=2^{-31}.
$$

The commuting nonnegative component Hamiltonians satisfy $\|H_av\|\le\|Hv\|$ and $q_{H_a}[v]\le q_H[v]$. The child graph quantity obeys

$$
\mathcal R_{n_a}[v]^{1/2}
\le\sqrt6\alpha_{n_a}\|H_av\|
+\sqrt{48}h_{n_a}\sqrt{\alpha_{n_a}}q_{H_a}[v]^{1/2}
+20\|v\|\le S[v],
$$

since $\alpha_n\le1$ and $h_n\sqrt{\alpha_n}\le1$. Rank conservation gives the complete product bounds

$$
\boxed{
\|[H,\Phi]v\|\le c\zeta S[v],
\qquad
\|(1-\Phi)v\|\le m\zeta^2S[v].
}
\tag{23}
$$

For the first inequality, expand the differential commutator. All other-child gates commute with its $a$-th term and are contractions. The child contribution is at most
$c\epsilon_{N,n_a}\alpha_{n_a}^{-1}\mathcal R_{n_a}[v]^{1/2}$; summing uses $\sum_an_a/N\le1$. For the second inequality, telescope the product and use the child norm error
$2^{-31}\epsilon_{N,n_a}^2n_a^{-3/2}h_{n_a}\mathcal R_{n_a}[v]^{1/2}$. Its sum is at most the displayed value because $\sum_a\epsilon_{N,n_a}^2\le\zeta^2$.

There are no cross-coordinate Laplacian terms for this product of disjoint-coordinate gates. The estimates first hold on product operator cores and extend by graph closure, proving $\Phi D(H)\subset D(H)$. Actual direct sums satisfy the same estimates by Minkowski's inequality for the pattern norms.

Put $v_N=\Phi u$ and $z=(I-\Phi)u$. Equations (23), positivity of $H$, and Cauchy--Schwarz give

$$
\|z\|\le m\zeta^2S[u],\qquad
\|Hz\|\le G+c\zeta S[u],
$$
$$
\boxed{
q_H[z]\le m\zeta^2S[u](G+c\zeta S[u]).
}
\tag{24}
$$

Every nonzero output has simultaneous inner-good support. Precisely, put

$$
\delta_{N,n}=2^{-42}\epsilon_{N,n}^2n^{-15},\qquad
K_{N,n}=2^{22}\epsilon_{N,n}^{-1}n^{19/2}.
$$

Then $\Phi=0$ if any nontrivial child satisfies

$$
\boxed{
g_n(y_n)\le
\frac{\delta_{N,n}}{d_n}\sigma_n^{-2}
\exp[-K_{N,n}\sigma_n].
}
\tag{25}
$$

Only the change from the new spectral projection to this product gate is used; no support property of the spectral projection itself is assumed.

## Completing the source and current estimates

Choose

$$
\zeta_N=\mathfrak K_N^{-1}N^{-20}.
\tag{26}
$$

By (21), $G=O_B(N^{-1})$, $q_H[u]=O_B(N^{-1})$, and $S[u]=O_B(1)$. Since $\zeta_N\le N^{-1}$, (24) proves

$$
\|z\|=O_B(\zeta_N^2),\qquad
q_H[z]=O_B(\zeta_N^2/N).
\tag{27}
$$

For every charge, use $v_N=u-z$ in (15). This gives the direct first-order residual estimate

$$
\|T_\alpha v_N-qv_N\Gamma_\alpha\|
\le r_N+q_H[z]^{1/2}+q\|z\|
\le r_N+C_B\zeta_NN^{-1/2}.
\tag{28}
$$

This proves (5), since the added term is $O_B(\mathfrak K_N^{-1}N^{-41/2})$. The Hamiltonian product rule gives

$$
\|(H-q^2)v_N\|
\le\nu_N+c\zeta_NS[u],
\tag{29}
$$

which proves (6). No derivative of any original $e_\alpha$ is required at either step.

For the current, (12) and (27) imply

$$
F_N[z]=O_B\left(\mathfrak K_N
(\zeta_N^2+N^{28}\zeta_N^4)\right)
=O_B(\mathfrak K_N\zeta_N^2),
\tag{30}
$$

while $F_N[u]=O_B(\mathfrak K_NN^{28})$. Applying (14) and the triangle inequality in the $F_N$ norm yields

$$
\frac{|\mathcal J_{\rm hard}(u)-\mathcal J_{\rm hard}(v_N)|}{q}
=O_{A,B}(\mathfrak K_N\zeta_NN^{29/2})
=O_{A,B}(N^{-11/2}).
\tag{31}
$$

Together with (20), this proves (7). The finite intrinsic soft operator is retained throughout (12)--(14); this is not a bare-current statement masquerading as a hard-current statement.

The norm loss is also explicit:

$$
\|\eta-v_N\|
\le\frac{r_N}{\sqrt{\Lambda_N}-q}+C_B\zeta_N^2
=O_B(\mathfrak K_N^{-3/2}N^{-435/14}
+\mathfrak K_N^{-2}N^{-40}).
\tag{32}
$$

The original normalized column convention is retained; no multiplet-dimension factor enters these estimates. The improved source also retains the already paid soft Ward budget. This does not establish the full coupled Ward identity of a different gate or preserve every previously weighted current without its own envelope.

## Jointly supported hard outputs, with their own residuals

The hard outputs $C_av_N$ need not retain (25). To obtain outputs that do, define the different actual row

$$
v_{N,\pi,a}^{\rm joint}=\Phi_\pi C_a u_\pi.
\tag{33}
$$

All entries lie in $D(H)$ and have the joint support (25). For the domain assertion, the pinned response bounds give

$$
d_a^{\rm Q}=\|Q_aP_a\|\le C\sqrt{\tau_a}/R_{n_a},\qquad
h_a^{\rm H}=\|H_aP_a\|\le C\tau_a/R_{n_a}^2.
$$

The bounded adjoint of $H_aP_a$ extends $P_aH_a$, so $C_a$ preserves the total Hamiltonian domain and

$$
\|[H,C_a]\|\le2h_a^{\rm H},\qquad
\|[T_\alpha,C_a]\|\le2d_a^{\rm Q}.
\tag{34}
$$

Other component Hamiltonians commute with this even projection. To keep the actual pattern measures, use direct-sum budgets rather than a pointwise bound on a continuous label. Let $\mathbf u=(C_au_\pi)_{\pi,a}$ and define

$$
\mathcal B_Q[u]=\sum_\pi\|u_\pi\|^2\sum_a(d_a^{\rm Q})^2
=O(N^{-2}),\qquad
\mathcal B_H[u]=\sum_\pi\|u_\pi\|^2\sum_a(h_a^{\rm H})^2
=O(N^{-5}).
$$

The bounds in (34) imply

$$
\begin{aligned}
\|\mathbf u\|^2&\le(N/2)\|u\|^2=O(N),\\
q_{H_{\rm row}}[\mathbf u]&\le Nq_H[u]+8\mathcal B_Q[u]=O_B(1),\\
\|H_{\rm row}\mathbf u\|^2&\le N\|Hu\|^2+8\mathcal B_H[u]=O_B(N^{-1}).
\end{aligned}
\tag{34a}
$$

Here $H_{\rm row}$ applies the same actual total Hamiltonian in each outgoing row. By Minkowski, the $L^2$ sum of $S[C_au_\pi]$ is $O_B(\sqrt N)$. Applying (23)--(24) rowwise therefore gives, for $\mathbf z=\mathbf u-\Phi\mathbf u$,

$$
\|\mathbf z\|=O_B(\zeta_N^2\sqrt N),\qquad
q_{H_{\rm row}}[\mathbf z]=O_B(\zeta_N^2).
\tag{34b}
$$

The direct sum of the individual bare child curvature forms has the envelope
$\mathfrak K_N(NH_{\rm row}+N^{28}I)$. Its values on $\mathbf u$ and $\mathbf z$ are at most $O_B(\mathfrak K_NN^{29})$ and $O_B(\mathfrak K_NN\zeta_N^2)$ respectively. The bilinear bound proves

$$
\boxed{
\frac{\left|\mathcal J_{\rm hard}(u)
-\operatorname{Re}\sum_{\pi,a}
M_a[v_{N,\pi,a}^{\rm joint}\Gamma_\alpha,
v_{N,\pi,a}^{\rm joint}]\right|}{q}
=O_{A,B}(N^{-9/2}).
}
\tag{35}
$$

The same leading current therefore also exists on a jointly supported Hamiltonian-graph hard row. It is not identified with the row $C_a\Phi_\pi u_\pi$, nor is membership in $\operatorname{Ran}C_a$ asserted after scalar multiplication.

For clarity, its direct-sum residuals retain the projection errors. The parameterized spectral residual is $\nu_N$ from (21). The direct-sum triangle inequality and (34b) give

$$
\begin{aligned}
\|\mathbf e_{\rm joint,\alpha}^{(1)}\|
&\le\sqrt{N/2}\,r_N+2\sqrt{\mathcal B_Q[u]}
+O_B(\zeta_N),\\
\|\mathbf e_{\rm joint}^{(2)}\|
&\le\sqrt{N/2}\,\nu_N+2\sqrt{\mathcal B_H[u]}
+O_B(\sqrt N\,\zeta_N).
\end{aligned}
\tag{36}
$$

The row therefore has first-order residual $O_B(N^{-1})$ and Hamiltonian residual $O_B(N^{-5/2})$. These are distinct from (5)--(6) for the single coefficient. The latter new Hamiltonian-domain assertion is paid; it is not inferred from the row's first-order residual.

## What the graph upgrade now permits

For the single coefficient, nonnegative component energies give
$\|H_av_N\|\le\|Hv_N\|=O_B(N^{-1})$ and
$q_{H_a}[v_N]\le q_H[v_N]=O_B(N^{-1})$.
The preceding graph observer may therefore be applied to its actual child columns, with all spectators retained:

$$
\int\sigma_n^2
\left(\frac{2^{-11}n^{-27/2}\sigma_n^{-2}}{g_n}\right)^2
|v_N|^2
\le h_n^2\left[
6\alpha_n^2\|H_av_N\|^2
+48h_n^2\alpha_nq_{H_a}[v_N]+400\|v_N\|^2
\right].
\tag{37}
$$

Its observed native-connection derivative has the same graph bound with the required $16n^2$ normalization, or $16n^2D_n$ for a sum of coordinate derivative norms. These are now valid statements about a constructed actual canonical source with the retained leading current; they are not assumptions about the original first-form coefficient.

The construction has paid the previous domain mismatch, at the enlarged floor and the new small thresholds. It has not obtained a rank-uniform positive inertia gap, a favorable sign of the good-inertia current, a uniform sum of all small-child inverse moments, or a positive point eigenvalue. The original finite-mass point-spectrum problem remains open.

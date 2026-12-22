# Recovering forest norm capture and normalizing the graph source

## Result and correction of the previous scope statement

The graph source from the preceding batch can already be normalized with no additional enlargement of its paid external forest floor. The needed rank-uniform norm capture is an existing theorem for the same original forest map. It was not invoked in the preceding graph-source note. Combining that theorem with the previously proved spectral and scalar-gate losses gives a norm tending to one, rather than only a polynomial lower bound obtained from the signed current.

More precisely, suppose that an actual normalized physical eigenmultiplet exists at parent rank $N$, with

$$
Q_{N,\alpha}\Psi=q\Psi\Gamma_\alpha,
\qquad \|\Psi\|=1,
\qquad q^2\in[A/(2N),B/(2N)],
\quad 0<A<B.
\tag{1}
$$

Norms are the original normalized Hilbert--Schmidt column norms. All terminal patterns, continuous frame labels, physical child sectors, and free centers remain included. The right matrices $\Gamma_\alpha$ are the original Hermitian Clifford involutions. No eigenmultiplet is asserted to exist.

Retain the preceding batch's constants and calibration:

$$
\begin{aligned}
\mathfrak K_N&=1+A_{\rm M}+B_{\rm M}+\mathfrak S_N+\mathfrak D_N\ge1,\\
C_*(N)&\ge\mathfrak K_NN^{13},\qquad
\mathfrak R_N=C_*(N)N^{227/14},\\
\Lambda_N&=\mathfrak K_NN^{27},\qquad
\zeta_N=\mathfrak K_N^{-1}N^{-20}.
\end{aligned}
\tag{2}
$$

Any previously required larger external floor is retained. The intrinsic soft-response constants in $\mathfrak K_N$ are fixed before that floor; no polynomial upper bound for them is assumed. Let $F_N$ be the original adaptive forest map at the floor $\mathfrak R_N$, and define exactly the preceding graph source

$$
\eta=F_N\Psi,\qquad
u=\mathbf1_{[0,\Lambda_N]}(H)\eta,\qquad
v_N=\Phi_Nu,
\qquad H=T_\alpha^2=H_c+\sum_aH_a\ge0.
\tag{3}
$$

Here $\Phi_N$ is the preceding smooth own-child graph-gate product, applied **after** the spectral projection. For all sufficiently large $N$,

$$
\boxed{\quad
1-C_B\mathfrak K_N^{-1}N^{-166/7}
\le\|v_N\|^2\le1.
\quad}
\tag{4}
$$

Consequently $\widehat v_N=v_N/\|v_N\|$ is a normalized actual Hamiltonian-graph source with the same joint good-inertia support. It satisfies

$$
\boxed{
\begin{aligned}
\max_\alpha
\frac{\|T_\alpha\widehat v_N-q\widehat v_N\Gamma_\alpha\|}{q}
&=O_{A,B}\!\left(\mathfrak K_N^{-1}N^{-239/14}\right),\\
\frac{\|(H-q^2)\widehat v_N\|}{q^2}
&=O_{A,B}\!\left(\mathfrak K_N^{-1/2}N^{-43/14}\right),\\
\mathcal J_{\rm hard}(\widehat v_N)/q&=1/3+o(1).
\end{aligned}}
\tag{5}
$$

The conclusion is conditional on the exact physical witness (1). It constructs a normalized quasimode for the actual canonical total Hamiltonian, carrying the inherited unweighted hard current. It does not turn that quasimode into a point eigenstate or construct an original physical witness.

The preceding [graph-source note](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/graph-source-regularization.md) stated that no rank-uniform lower capture had been proved there and therefore withheld normalization. Its displayed source, current, and domain estimates remain valid. The present note supplements that derivation with the already available forest theorem. Any interpretation of the previous frontier as saying that norm capture of the complete original forest was still unavailable is superseded by (4). No older file is modified.

## The existing capture theorem applies to the same map

All original-source references in this note are pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum).

The [adaptive forest theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/adaptive-forest-frame.md#ordinary-graph-estimate), equation (15), proves for **every** original physical form vector $f$ and $R\ge C_0N^{27/2}$ that

$$
\boxed{
0\le\|f\|^2-\|F_Nf\|^2
\le\frac{CN^{11/2}}R\,q_{H_N}[f]+
C\left(
\frac{N^{11/2}}R+
\frac{N^{11}}{R^2}+
\frac{N^{83/2}}{R^3}
\right)\|f\|^2.
}
\tag{6}
$$

Its map is the contraction obtained by processing one active physical child per component, with moving cutoff
$R_{\rm child}(z)=(R^2+|z|^2/(64N))^{1/2}$, retaining the stopped core and all spectators. Identity padding gives at most $N-1$ nontrivial stages, and the bound uses summed Hilbert norms rather than counting forest labels.

This is the map used in (3), for three independent reasons already present in the source chain. The [full physical-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/forest-physical-current.md) explicitly keeps the original moving floor, common band, fast gate, and stopping rule. The [recursive eigenstate-source theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/recursive-eigenstate-source.md), equations (1)--(3), uses the same maps $G_j$ and $F_N$; its refined retained-correction convention changes the source decomposition, not the analyzed coefficient. Finally, the [soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md#insertion-on-the-original-forced-multiplet), equation (19), defines $\eta=F_N\Psi$ with that original forest and the complete canonical residual. Soft cancellation changes an observable, not the state.

The [stopped-child current note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md#internal-and-free-energy-alternative), equations (24)--(25), also explicitly combines this norm capture with the canonical source. Thus (6) is not inferred from the latest leading-current statement and does not need a new polynomial-form lower-bound argument.

For a normalized input in the entire original physical band $[A/(2N),B/(2N)]$, (6) gives

$$
\begin{aligned}
d_{F,N}:=1-\|F_N\Psi\|^2
\le C_B\bigl(&
\mathfrak K_N^{-1}N^{-173/7}+
\mathfrak K_N^{-1}N^{-166/7}\\
&+\mathfrak K_N^{-2}N^{-332/7}+
\mathfrak K_N^{-3}N^{-323/7}\bigr),
\end{aligned}
\tag{7}
$$

because $\mathfrak R_N\ge\mathfrak K_NN^{409/14}$. In particular,

$$
d_{F,N}\le\Delta_{F,N}:=
C_B\left(
\mathfrak K_N^{-1}N^{-166/7}+
\mathfrak K_N^{-2}N^{-332/7}+
\mathfrak K_N^{-3}N^{-323/7}\right)
=O_B(\mathfrak K_N^{-1}N^{-166/7}).
\tag{8}
$$

This is an operator-level capture statement on the original band: if $P_N^{\rm phys}$ is its spectral projection, then

$$
(1-\Delta_{F,N})P_N^{\rm phys}
\le P_N^{\rm phys}F_N^*F_NP_N^{\rm phys}
\le P_N^{\rm phys}.
\tag{9}
$$

Equation (9) follows directly from the all-form estimate (6); it does not assert that $F_N^*F_N$ preserves the physical band. The later graph-source statements will only use the actual exact-witness equation (1).

## Paying the two subsequent norm losses

The preceding graph-source theorem, equations (10), (16), and (21)--(27), supplies

$$
\begin{aligned}
r_N&\le C_B\left(
\mathfrak K_N^{-7/4}N^{-97/4}+
\mathfrak K_N^{-1}N^{-123/7}\right),\\
\|(I-\mathbf1_{[0,\Lambda_N]}(H))\eta\|
&\le\frac{r_N}{\sqrt{\Lambda_N}-q},\\
S[u]&:=3\|Hu\|+7q_H[u]^{1/2}+20\|u\|=O_B(1),\\
\|(1-\Phi_N)u\|&\le 2^{-31}\zeta_N^2S[u],
\qquad 0\le\Phi_N\le1.
\end{aligned}
\tag{10}
$$

The two terms in $r_N$ are retained: at the enlarged floor, the slower second term dominates. No Hamiltonian derivative of the original first-order residual is taken.

The spectral projection is orthogonal, so

$$
\|\eta\|^2-\|u\|^2
\le\left(\frac{r_N}{\sqrt{\Lambda_N}-q}\right)^2.
\tag{11}
$$

For the scalar gate, $1-\Phi_N^2=(1-\Phi_N)(1+\Phi_N)$ and $0\le1+\Phi_N\le2$. Hence

$$
\begin{aligned}
0\le\|u\|^2-\|\Phi_Nu\|^2
&\le2\langle u,(1-\Phi_N)u\rangle\\
&\le2\|u\|\,\|(1-\Phi_N)u\|
\le2^{-30}\zeta_N^2S[u].
\end{aligned}
\tag{12}
$$

This argument keeps the actual order $\Phi_N\mathbf1_{[0,\Lambda_N]}(H)$; it never commutes those operators. Combining (8), (11), and (12) gives the parameterized bound

$$
\boxed{
0\le1-\|v_N\|^2\le
\Delta_{F,N}
+\left(\frac{r_N}{\sqrt{\Lambda_N}-q}\right)^2
+2^{-30}\zeta_N^2S[u].
}
\tag{13}
$$

For large $N$, $\sqrt{\Lambda_N}\ge2q$. The last two terms are respectively

$$
O_B(\mathfrak K_N^{-3}N^{-435/7}),
\qquad
O_B(\mathfrak K_N^{-2}N^{-40}).
\tag{14}
$$

Both are smaller than the leading term in (8). Let $\Delta_N$ denote the right side of (13), or its resulting upper bound $C_B\mathfrak K_N^{-1}N^{-166/7}$. This proves (4). For sufficiently large $N$, $\Delta_N\le1/2$, so

$$
\mu_N:=\|v_N\|\ge\sqrt{1-\Delta_N},\qquad
\mu_N^{-1}\le\sqrt2,\qquad
0\le\mu_N^{-2}-1\le2\Delta_N.
\tag{15}
$$

No new floor, new source construction, or new gate parameter is required for this step.

## Normalized charge, energy, and current

The previously proved unnormalized residuals are

$$
\begin{aligned}
\epsilon_N^{(1)}&:=\max_\alpha
\|T_\alpha v_N-qv_N\Gamma_\alpha\|
\le C_{A,B}\mathfrak K_N^{-1}N^{-123/7},\\
\epsilon_N^{(2)}&:=\|(H-q^2)v_N\|
\le C_{A,B}\mathfrak K_N^{-1/2}N^{-57/14}.
\end{aligned}
\tag{16}
$$

Dividing the vector by the single positive scalar $\mu_N$ divides both residuals by $\mu_N$ and leaves all right Clifford matrices unchanged. The lower mass-window endpoint and (15) give the two relative bounds in (5). They also give

$$
\widehat v_N\in D(H),\quad\|\widehat v_N\|=1,
\qquad \|H\widehat v_N\|=O_{A,B}(N^{-1}).
\tag{17}
$$

The Rayleigh energy has the stronger estimate coming from the first-order equation itself. For any one of the sixteen charges, write
$T_\alpha\widehat v_N=q\widehat v_N\Gamma_\alpha+\widehat e_\alpha$.
Then

$$
\left|q_H[\widehat v_N]-q^2\right|
\le2q\|\widehat e_\alpha\|+\|\widehat e_\alpha\|^2,
$$
$$
\boxed{\quad
\left|\frac{q_H[\widehat v_N]}{q^2}-1\right|
=O_{A,B}(\mathfrak K_N^{-1}N^{-239/14}).
\quad}
\tag{18}
$$

For the current, let $\varepsilon_{{\rm cur},N}\to0$ denote the inherited actual-witness bound

$$
\left|\mathcal J_{\rm hard}(\eta)/q-1/3\right|
\le\varepsilon_{{\rm cur},N}.
$$

The preceding transfer theorem gives
$|\mathcal J_{\rm hard}(v_N)-\mathcal J_{\rm hard}(\eta)|/q
\le C_{A,B}N^{-18/7}$.
The original signed weak form is homogeneous of degree two, so

$$
\mathcal J_{\rm hard}(\widehat v_N)
=\mu_N^{-2}\mathcal J_{\rm hard}(v_N).
$$

Consequently the precise normalized current estimate is

$$
\boxed{
\left|\frac{\mathcal J_{\rm hard}(\widehat v_N)}q-\frac13\right|
\le\frac{\varepsilon_{{\rm cur},N}
+C_{A,B}N^{-18/7}+\Delta_N/3}{1-\Delta_N}.
}
\tag{19}
$$

This proves the last part of (5). It uses the already paid unweighted hard-current transfer, including the compact-soft cross legs. It assigns no new form envelope to arbitrary measurable weighted currents.

## Joint support and the precise spectral interpretation

Keep the preceding child definitions

$$
d_n=n^2-1,\qquad
\alpha_n=\frac2{d_nn^{1/3}},\qquad
\sigma_n=(1+|y_n|^2)^{1/2},\qquad
\epsilon_{N,n}=\zeta_N\alpha_n\frac nN,
$$
$$
\delta_{N,n}=2^{-42}\epsilon_{N,n}^2n^{-15},
\qquad K_{N,n}=2^{22}\epsilon_{N,n}^{-1}n^{19/2}.
\tag{20}
$$

The scalar normalization changes no zero set. Thus $\widehat v_N$ vanishes whenever any nontrivial child satisfies

$$
g_n(y_n)\le
\frac{\delta_{N,n}}{d_n}\sigma_n^{-2}
\exp[-K_{N,n}\sigma_n].
\tag{21}
$$

This is simultaneous support in the explicit joint regular locus, at exactly the previous graph-source thresholds. It is not a rank-uniform positive lower bound on the inertia everywhere in the support.

For a direct spectral statement, put $b_N=2Nq^2\in[A,B]$. Equations (16)--(17) imply

$$
\|(2NH-b_N)\widehat v_N\|
=O_{A,B}(\mathfrak K_N^{-1/2}N^{-43/14}).
\tag{22}
$$

For every positive width $w_N$, the spectral theorem therefore gives

$$
\boxed{
\left\|\mathbf1_{\{|2NH-b_N|\ge w_N\}}\widehat v_N\right\|^2
\le C_{A,B}w_N^{-2}\mathfrak K_N^{-1}N^{-43/7}.
}
\tag{23}
$$

This is an observation of the constructed vector's spectral measure. No final spectral projection is applied to $\widehat v_N$, since such an operation need not preserve (21). The Hamiltonian and its canonical coefficient space vary with $N$; (22)--(23) supply no point-spectrum conclusion for a fixed Hamiltonian.

## What is captured and what remains separate

The norm in (4) belongs to the entire original forest coefficient, followed by the actual spectral and graph-gate operations. All stopped physical cores, all free centers, and all soft, zero, and hard child sectors remain in that space. The bound is uniform over normalized actual witnesses in the fixed parent mass window, including their terminal-pattern and continuous-label sums. The absence of a polynomial upper bound for $\mathfrak K_N$ does not impair the lower capture, because $\mathfrak K_N\ge1$ occurs with a negative power in (4).

Neither (6) nor (4) implies a uniform lower norm for an individual hard child, a row of hard projections, a specified terminal family, or the completely broken sector. In particular, the preceding jointly supported row $\bigl(\Phi_\pi C_au_\pi\bigr)_{\pi,a}$ has different residuals and need not be near-isometric. Its current and row-energy statements remain separate from (5).

The construction still pays the preceding enlarged floor and its small graph-gate thresholds. Norm capture removes the normalization obstruction for this already constructed whole coefficient; it does not remove the surviving current, establish a favorable sign or coercivity on the good-inertia region, identify different terminal products, or show that a normalized quasimode is a point eigenstate. The finite-mass point-spectrum question remains unresolved.

## Verification boundary

The companion certificate performs only exact rational and symbolic identities for the displayed powers, loss comparison, normalization, current rescaling, and energy scaling. It runs no rank scan or matrix example. The original forest-capture theorem, the actual-map identification, and the preceding graph-source theorem are analytic inputs checked by the pinned proof chain; they are not counted as executable checks.

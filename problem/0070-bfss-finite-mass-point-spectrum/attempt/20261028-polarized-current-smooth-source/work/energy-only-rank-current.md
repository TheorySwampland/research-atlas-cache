# An energy-only rank calibration for the actual hard current

## Result and relation to the existing rank calibration

The bounded hard-current normal form gives an all-rank observation that involves actual internal energy only. Its necessary lower bound has no regularizing count term. The ordinary compact projections, every child zero eigenspace, arbitrary entangled terminal coefficients, the complete sixteen right-Clifford equations and all free centers are retained.

Fix the original finite-rank normal forms once. For each $\delta>0$, let $c_n(\delta)$ be a finite relative-energy calibration of their remainder, defined precisely below. On an actual terminal forest define

$$
\mathcal W_\delta[u]
=\sum_{\pi}\sum_{a\in\pi}
c_{n_a}(\delta)^2 q_{H_{n_a}}[u_\pi].
\tag{1}
$$

There is no contribution from a child of exactly zero internal energy. Rank-one leaves have zero curvature and are omitted.

For every hypothetical normalized massive-window point sequence, the original forest can be regenerated at an explicitly calibrated larger external floor. If $q_N^2$ is its physical energy, $c>1$ is fixed and

$$
u_{N,c}=\mathbf1_{[0,c^2q_N^2]}(H_{\rm tot})\eta_N,
$$

then

$$
\boxed{\displaystyle
\liminf_{N\to\infty}\mathcal W_\delta[u_{N,c}]
\ge c^{-2}\left(\frac13-\delta\right)_+^2.
}
\tag{2}
$$

The full actual coefficient also obeys

$$
\boxed{\displaystyle
\liminf_{N\to\infty}\mathcal W_\delta[\eta_N]
\ge\left(\frac13-\delta\right)_+^2.
}
\tag{3}
$$

The new floor pays the calibration-weighted high-energy tail as well, so (2) is an observation on genuine low-window internal energy, not an uncontrolled weighted source tail.

The source already has an all-rank calibrated observation in
[rank-calibrated-mass-current.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-calibrated-mass-current.md), equations (12)--(14). Its observable is
$\sum_n k_n(\delta)^2(\mathfrak e_N(n)+e_N^2\mathfrak p_N(n))$.
The result here removes the entire count debit and uses only the remainder calibrations, after paying the bounded-current terms against the actual source. It does not reprove the already established deletion of fixed bounded ranks or the existence of an unspecified slow diagonal cutoff. It supplies no polynomial or logarithmic growth estimate for $c_n(\delta)$.

## Source version and exact normal form

The source `main` branch was checked again for this batch and still equals
`104716666422a5bb310d009b335baf713fea58a5`. Only the same research unit is used.

The pinned
[fixed-rank normal form](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-four-regularized-square.md), equations (19)--(25), proves

$$
M_{n,\alpha}=i[Q_{n,\alpha},D_{n,\alpha}]+R_{n,\alpha}.
\tag{4}
$$

Here $D_{n,\alpha}$ is bounded, self-adjoint and even. The signed self-adjoint odd remainder vanishes on either leg of the whole zero kernel and satisfies

$$
|R_{n,\alpha}[v,z]|
\le\left(\delta\|v\|+c_n(\delta)\|H_n^{1/2}v\|\right)
\|H_n^{1/2}z\|.
\tag{5}
$$

The adjoint orientation holds as well. To avoid an arbitrary inflation of the observable, one may define $c_n(\delta)$ to be one plus the infimum of the nonnegative constants for which (5) holds for every form vector and all sixteen charges. The source theorem makes it finite. All intrinsic floors and the operators in (4) are fixed before the external parent forest is chosen.

For the actual compact-response projection $P_{n,\tau}$ and $C_{n,\tau}=I-P_{n,\tau}$, the exact
[compact-soft Ward identity](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md) gives the hard normal form established in the preceding attempt:

$$
\begin{split}
C_{n,\tau}M_{n,\alpha}C_{n,\tau}
&=i[Q_{n,\alpha},D_{n,\alpha}^{\rm hard}]
+R_{n,\alpha}-\frac13L_{n,\alpha}^{\rm soft},\\
D_{n,\alpha}^{\rm hard}
&=D_{n,\alpha}+\frac13D_{n,\alpha}^{\rm soft},\\
\|L_{n,\alpha}^{\rm soft}\|
&\le C\sqrt\tau/R_n^{\rm ext}.
\end{split}
\tag{6}
$$

The radius $R_n^{\rm ext}\ge1$ is the original intrinsic compact-response radius. The even $D^{\rm soft}$ and $D^{\rm hard}$ are bounded at each rank, uniformly for $0\le\tau\le1/2$. The odd $L^{\rm soft}$ includes the actual $[H_n,P_{n,\tau}]$ correction. No compact projection is commuted through $H_n$.

For the detailed derivation and domain statement see
[hard-current-dynamics.md](https://github.com/TheorySwampland/research-atlas-cache/blob/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current/work/hard-current-dynamics.md).
All currents below use the original signed charge-graph forms. No absolute multiplication bound for $|M|$ is inferred.

## An all-rank weighted operator column

The following statement allows real scalar weights $w_a$ with $|w_a|\le1$, constant in the physical coordinates on each terminal pattern. They may depend on the rank and inert direct-integral labels. Spatial masks are outside this statement because they introduce additional charge commutators.

Write

$$
\begin{gathered}
H_w=\sum_a w_a^2H_{n_a},\qquad
W_{\delta,w}=\sum_a w_a^2c_{n_a}(\delta)^2H_{n_a},\\
\mathcal R_{w,\alpha}=\sum_a w_a\widetilde R_{n_a,\alpha},\qquad
\Pi_e=\mathbf1_{[0,e]}(H_{\rm tot}).
\end{gathered}
\tag{7}
$$

Tildes denote the original odd grading strings. These sums include the actual pattern direct sum and all spectators. The operators $H_w$ and $W_{\delta,w}$ are positive commuting sums of child Hamiltonians; they strongly commute with $H_{\rm tot}$ and all total physical charges.

On an individual child low interval, (5) gives the bounded extension

$$
\left\|P_n(e)R_{n,\alpha}P_n(e)
H_n^{-1/2}P_{+,n}\right\|
\le\delta+c_n(\delta)\sqrt e.
$$

The whole zero legs vanish. Consequently

$$
\bigl(P_n(e)R_{n,\alpha}P_n(e)\bigr)^2
\le\bigl(\delta+c_n(\delta)\sqrt e\bigr)^2H_n
\quad\text{on }\operatorname{Ran}P_n(e).
\tag{8}
$$

First take the graded square on the product of these individual intervals. Distinct odd factors anticommute there, so the square is the sum of their squares. The triangle inequality in the direct sum of the child energy spaces then gives

$$
\boxed{\displaystyle
\|\Pi_e\mathcal R_{w,\alpha}\Pi_e u\|
\le\delta\|H_w^{1/2}\Pi_eu\|
+\sqrt e\,\|W_{\delta,w}^{1/2}\Pi_eu\|.
}
\tag{9}
$$

Indeed the square before total compression is bounded by
$\sum_aw_a^2(\delta+c_{n_a}\sqrt e)^2H_{n_a}$.
Nonnegativity of all child and center energies puts $\Pi_e$ inside the product of the individual cutoffs. Its final compression is a contraction. This is not an assertion that $\Pi_e$ preserves the graded anticommutators, and no remainder is moved through $\Pi_e$.

Equation (9) remains valid after a further orthogonal compression inside $\operatorname{Ran}\Pi_e$ that commutes with $H_w$ and $W_{\delta,w}$. In particular it is compatible with the common right-Clifford sign projection and a true total-energy annulus. There is no rank maximum in its right side and no identity term at any rank.

## Actual sixteen-row current estimate

Let $u=\Pi_eu$ satisfy the full source

$$
T_\alpha u=qu\Gamma_\alpha+f_\alpha,\qquad
r=\left(\frac1{16}\sum_\alpha\|f_\alpha\|^2\right)^{1/2},
\qquad A=\|u\|.
\tag{10}
$$

Sum (6) with the same scalar weights. Put

$$
\begin{gathered}
\mathcal D_{w,\alpha}^{\rm hard}=\sum_aw_aD_{n_a,\alpha}^{\rm hard},\qquad
D_w=\max_\alpha\|\mathcal D_{w,\alpha}^{\rm hard}\|,\\
b_{\tau,w}(\pi)=\sum_{a\in\pi}
w_a^2\frac{\tau_a}{(R_{n_a}^{\rm ext})^2}.
\end{gathered}
$$

Even corrections are summed without odd grading strings; their cross-child and free-center commutators vanish. For a bounded even correction the two $q$ terms in its weak charge commutator cancel exactly, leaving at most $2D_wA\|f_\alpha\|$. This requires no derivative of $f_\alpha$ and no claim that the bounded correction preserves the charge domain.

The odd soft remainders square before total compression to at most $C^2b_{\tau,w}$. Therefore the actual weighted hard currents satisfy

$$
\boxed{\displaystyle
\|\mathfrak j_w(u)\|_{\rm rms}
\le 2D_wAr
+\delta A\|H_w^{1/2}u\|
+\sqrt e\,A\|W_{\delta,w}^{1/2}u\|
+\frac C3A\|b_{\tau,w}^{1/2}u\|.
}
\tag{11}
$$

Here
$\mathfrak j_{w,\alpha}(u)=\operatorname{Re}\sum_aw_a
(C_aM_{n_a,\alpha}C_a)[u\Gamma_\alpha,u]$.
All norms use the normalized column convention. There is no multiplet-dimension or terminal-label factor.

For $|w_a|\le1$, the exact source also gives

$$
\|H_w^{1/2}u\|
\le\|H_{\rm tot}^{1/2}u\|
\le qA+r.
\tag{12}
$$

The last inequality is Minkowski in the sixteen-row direct sum. It improves the $\delta$ term over the estimate from spectral support alone.

## Paying every rank at a new actual forest floor

Fix $\delta>0$. At parent rank $N$ define the finite intrinsic quantities

$$
\begin{split}
\bar c_N&=\max_{2\le n\le N}c_n(\delta),\\
d_N&=1+\max_{\substack{2\le n\le N,\,\alpha\\0\le\tau\le1/2}}
\bigl(\|D_{n,\alpha}\|+\|D_{n,\alpha}^{\rm soft}\|\bigr).
\end{split}
\tag{13}
$$

Let $\mathcal E_N$ be a finite signed charge-graph envelope constant for the full actual hard-child sum on every terminal pattern at parent rank $N$. Such a constant follows from the original physical form envelope, (6), and the bounded soft correction. It is independent of the external parent floor. Let $G_N^{\rm prior}\ge1$ retain all intrinsic constants needed by the preceding source/current construction.

Choose

$$
\begin{gathered}
G_N=1+G_N^{\rm prior}+\mathcal E_N+d_N+\bar c_N,\\
C_*^{\rm new}(N)
=\max\{C_*^{\rm prior}(N),N^2G_N\},\qquad
\mathfrak R_N=C_*^{\rm new}(N)N^{227/14}.
\end{gathered}
\tag{14}
$$

This means **regenerating the original actual forest at that larger floor**. It does not change the source assignment for a previously constructed coefficient. The finite-rank operators (4), the compact $P_{n,\tau}$ and their intrinsic radii were fixed first; they are not altered by (14).

The complete original source estimate, as used in the pinned rank-calibration theorem, is

$$
r_N\le C_{A,B}\left[
(C_*^{\rm new})^{-7/4}N^{-3/2}
+(C_*^{\rm new})^{-1}N^{-32/7}\right].
$$

Hence (14) gives

$$
\boxed{\displaystyle
r_N\le C_{A,B}\left[
G_N^{-7/4}N^{-5}+G_N^{-1}N^{-46/7}\right].
}
\tag{15}
$$

Here the mass window is $A/(2N)\le q_N^2\le B/(2N)$, with $0<A<B<\infty$. All sixteen equations and the complete original connection/source are retained. The actual coefficient satisfies $\|\eta_N\|\le1$.

For $e=c^2q_N^2$ with any fixed $c>1$, let $v=(I-\Pi_e)\eta_N$. The source spectral estimate gives

$$
\|v\|\le\frac{r_N}{(c-1)q_N},\qquad
\|H_{\rm tot}^{1/2}v\|\le\frac c{c-1}r_N.
\tag{16}
$$

For completeness, the positive-operator inequality
$(\sqrt{H_{\rm tot}}-q)^2\le(T_\alpha\mathsf R_\alpha-q)^2$
holds by the joint calculus of the charge and the commuting right involution. Average it over the sixteen labels, then use
$\sqrt H\ge cq$ on the high interval to obtain (16).

Since $W_{\delta,1}\le\bar c_N^2H_{\rm int}\le\bar c_N^2H_{\rm tot}$ and it commutes with $\Pi_e$, the calibration-weighted tail has the explicit bound

$$
\boxed{\displaystyle
0\le\mathcal W_\delta[\eta_N]
-\mathcal W_\delta[u_{N,c}]
\le\frac{c^2}{(c-1)^2}\bar c_N^2r_N^2
=O_{A,B,c}(N^{-10}).
}
\tag{17}
$$

Thus the observation is insensitive to the paid high-energy source error even when the rank calibration grows without any known rate.

The same source bounds pay all the other needed terms. For $|w_a|\le1$, at most $N/2$ interacting leaves give $D_w\le Nd_N/2$. Consequently

$$
\frac{D_wr_N}{q_N}=O_{A,B}(N^{-7/2}).
\tag{18}
$$

The graph envelope and (16) bound the change of the hard signed current under $\Pi_e$, relative to $q_N$, by

$$
C_{A,B,c}\mathcal E_N
\left(Nr_N+N^{3/2}r_N^2\right)
=O_{A,B,c}(N^{-4}).
\tag{19}
$$

Choose the original soft width $\tau_a=N^{-3}$. Then
$b_{\tau,1}\le N^{-2}/2$, and its contribution to (11), relative to $q_N$, is $O_{A,B}(N^{-1/2})$.
The exact soft Ward identity has its bounded even source term paid by the same $d_N$ in (18). Therefore the original leading current transfers to the actual hard current and its true total-energy cutoff:

$$
\mathfrak j_{1,\alpha}(u_{N,c})
=\frac{q_N}{3}+o_{A,B,c}(q_N).
\tag{20}
$$

Equation (20) is conditional on the original exact-point witness and its proved forest reduction. It is not an existence assertion. The original physical-current error remains its proved $o(q_N)$; (18)--(19) and the soft width are additional explicit errors, not substitutes for that error.

## Necessary calibration-energy tail

Apply (11) with $w_a=1$, $A\le1$, $e=c^2q_N^2$ and (12). Equations (18)--(20) give

$$
\frac13\le\delta
+c\sqrt{\mathcal W_\delta[u_{N,c}]}+o(1),
$$

which proves (2). For any fixed $c>1$, (17) transfers the same lower bound to $\eta_N$. The same regenerated forest (14) is valid for every fixed $c>1$; its floor does not depend on $c$. Taking the supremum of those lower bounds as $c\downarrow1$ proves (3). No simultaneous limit with an uncontrolled $1/(c-1)$ is taken.

The information can be localized to a genuine all-rank energy tail. Let
$\mathfrak e_{N,c}(n)$ be the summed rank-$n$ internal energy of $u_{N,c}$, and define

$$
\mu_{N,c}(n)=\frac{\mathfrak e_{N,c}(n)}{q_N^2},\qquad
\xi_N(n)=q_Nc_n(\delta).
\tag{21}
$$

Equation (12) implies $\sum_n\mu_{N,c}(n)\le1+o(1)$. Moreover
$\mathcal W_\delta[u_{N,c}]=\sum_n\xi_N(n)^2\mu_{N,c}(n)$.
For every fixed
$0<t<c^{-1}(1/3-\delta)$, subtract the part where $\xi_N(n)\le t$ to obtain

$$
\boxed{\displaystyle
\liminf_{N\to\infty}
\sum_{q_Nc_n(\delta)>t}
c_n(\delta)^2\mathfrak e_{N,c}(n)
\ge c^{-2}\left(\frac13-\delta\right)^2-t^2>0.
}
\tag{22}
$$

This tail is in actual low-window internal energy. Since each fixed $c_n(\delta)$ is finite and $q_N\to0$, its rank indices leave every fixed finite set. The threshold is expressed in intrinsic calibration, not an unproved explicit rank-growth law.

If, on the displayed tail, one has an additional bound
$q_Nc_n(\delta)\le K_N$, then (22) also gives the quantitative unweighted energy-fraction constraint

$$
\liminf_{N\to\infty}
K_N^2\sum_{q_Nc_n(\delta)>t}\mu_{N,c}(n)
\ge c^{-2}\left(\frac13-\delta\right)^2-t^2.
\tag{23}
$$

One may always take $K_N=q_N\bar c_N$, but its size is not controlled. A uniform bound on $K_N$ would force a positive fraction of internal energy in that tail. Without such a bound, (22) is the unconditional calibrated-energy conclusion.

For complementary currents the useful exact criterion is (11): after paying its bounded-current and original soft errors, any sequence of rank or label weights with
$\delta_N\to0$ and
$\mathcal W_{\delta_N,w_N}[u_{N,c}]=o(1)$ has an $o(q_N)$ weighted hard current. Formula (14) can use the finite numbers $c_n(\delta_N)$ at each parent rank. Unlike the older regularized-square criterion, this test has no additional count budget. It remains a condition on an actual observed energy distribution, not a claim that this distribution vanishes.

## What the reduced primitive still leaves unpaid

The source's exact second-primitive recursion is

$$
J_n=J_n^0+P_{+,n}F_n^*J_sF_nP_{+,n},\qquad
J_n^0=\frac{Q_nf_nP_{0,n}-P_{0,n}f_nQ_n}{3i}.
\tag{24}
$$

Thus $P_{+,n}J_n^0P_{+,n}=0$: the positive-positive primitive in the exact cubic endpoint comes entirely from proper-child pullbacks. Unrolling the finite recursion writes it as a sum of actual prefix pullbacks of the finite whole-kernel operators $J_r^0$. The prefixes retain their original maps and $P_+$ factors; a forced descendant is not assigned parent spectral support.

This gives a precise sufficient missing row. For any such prefix $Z$, put
$P_e^+=\mathbf1_{(0,e]}(H_n)$. The existing allocation supplies
$\|Q_rZP_e^+\|=O_n(\sqrt e)$. If one could improve its fixed positive-energy tail to

$$
\|\mathbf1_{(h,\infty)}(H_r)Q_rZP_e^+\|
=o_n(\sqrt e)
\quad\text{for every fixed }h>0,
\tag{25}
$$

then splitting the finite column at $h$ would prove the exact cubic endpoint. Indeed the low part costs
$O_n(\sqrt e)\|\mathbf1_{(0,h]}(H_r)f_rP_{0,r}\|$; the latter norm tends to zero by the whole-kernel compactness argument. The high part costs the left side of (25) times the finite norm of $f_rP_{0,r}Z$. Sum the finitely many prefix terms, send $e\downarrow0$ first, and then $h\downarrow0$. The result would be
$e^{-1/2}\|P_e^+J_nP_e^+\|\to0$.

The proved allocation alone gives only $O_n(\sqrt e)$ in (25), not its strict version. Small high-energy descendant mass is insufficient: the needed quantity is its charge row divided by $\sqrt e$. No source theorem located in this continuation supplies that strict row for all actual prefixes. Accordingly the exact cubic endpoint is not claimed here. The all-rank result (2)--(23) does not depend on that endpoint or on any new estimate for $J_n$.

## Symbolic and scope check

All verification in this note is analytic and universal. The floor powers are the exact substitutions

$$
\begin{gathered}
2\cdot\frac74+\frac32=5,\qquad
2+\frac{32}{7}=\frac{46}{7},\\
5-\frac32=\frac72,\qquad
5-1=4,\qquad 2\cdot5=10.
\end{gathered}
$$

The hard normal-form signs are fixed by
$CMC=M-\mathcal T_P(M)$ and
$3\mathcal T_P(M)=-i[Q,D^{\rm soft}]+L^{\rm soft}$.
The graded square is taken before spectral compression. The whole-zero remainder legs vanish exactly. All rank calibration, graph-envelope and bounded-current constants remain explicit in the new source floor or in the positive energy observable.

No example, rank scan or numerical spectrum is used. The argument does not replace a signed form by $|M|$, does not commute an ordinary compact projection with a Hamiltonian, and does not apply its rank/label-weight theorem to spatial gates. It proves a stronger necessary energy observation for every hypothetical massive point sequence. The original positive-point existence question remains unresolved.

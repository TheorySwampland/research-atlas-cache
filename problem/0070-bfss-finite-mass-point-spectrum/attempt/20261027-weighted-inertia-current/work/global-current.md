# Global singular-inertia control of the actual stopped curvature current

## Result

The weighted full-inertia observation theorem has a direct dynamical consequence. On the region of sufficiently small full color inertia, the **actual curvature multiplier**, even amplified by an inverse square-root inertia factor, has a global physical form bound

$$
Z_n|M_{n,\alpha}|
\preceq Cn^{-2/3}H_n+Cn^{-7/3}I.
\tag{1}
$$

All radii are included. There is no upper position-moment hypothesis and no radial damping of the curvature current. The original noncommuting hard projection and complete forced source can be inserted into this form bound.

For the unchanged source floor, the actual current carried by these bad-inertia regions in children of rank $n\ge m$ is bounded, relative to the parent charge, by

$$
C_{A,B}\left[N^{-1/2}m^{-2/3}+N^{3/2}m^{-10/3}\right].
\tag{2}
$$

In particular $m=\max\{3,\lceil\sqrt N\rceil\}$ gives $O(N^{-1/6})$. Removing that scalar part of the original hard current preserves its leading pairing $q/3+o(q)$. The stronger amplified estimate controls a singular inverse-inertia response, but it is the ordinary indicator mask that is used in the remaining-current decomposition.

The result does not remove the smaller children or the complementary good-inertia current. It does not imply mass-window point-spectrum exclusion, a bound on derivatives of the global mask, or a complete squared mechanical-connection estimate.

## Native and physical convention

For child rank $n\ge3$, write

$$
d_n=n^2-1,\qquad h_n=d_n^{-1},\qquad
s_n=\sqrt{d_n}\,n^{-1/6},\qquad
\alpha_n=\frac2{d_nn^{1/3}},\qquad X=s_ny,
$$

$$
L_n=\alpha_nH_n=-h_n^2\Delta_y+2U_n+2\Phi_n,
\qquad U_n\ge0,\quad \|\Phi_n(y)\|\le4\sqrt2|y|.
\tag{3}
$$

The unitary coordinate dilation is implicit whenever a physical vector is written in native coordinates. In particular its norm is unchanged and $q_{L_n}=\alpha_nq_{H_n}$.

Put $\rho_n(y)=\max\{1,|y|\}$, $Y_i=\sqrt n\,y_i$, and

$$
g_n(y)=\inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\\|A\|_{\rm HS}=1}}
\sum_i\|[A,Y_i]\|_{\rm HS}^2.
$$

This is the least eigenvalue of the complete traceless color inertia. Zero eigenvalues are not discarded.

## The weighted tail and its singular consequence

The companion [weighted-inertia derivation](weighted-inertia.md) proves, for every original physical form vector and every $0<t\le1$,

$$
\int\rho_n^2\mathbf1_{\{g_n<t\Gamma_n^{\rm w}\}}|u|^2
\le t^{\beta_n}
\left[8q_{L_n}[u]+\delta_n^{\rm w}\|u\|^2\right],
\tag{4}
$$

where

$$
\Gamma_n^{\rm w}(y)=2^{-14}n^{-9/4}\rho_n(y)^{-3},\qquad
\beta_n=\frac{8(n-1)}{9n-8}\ge\frac{16}{19},
$$

$$
\delta_n^{\rm w}=2^{-20n}+c_\chi d_n^{-2},\qquad
c_\chi=\frac{2\pi^2}{(\log2)^2}.
\tag{5}
$$

Its proof uses a logarithmic sine/cosine annular partition, auxiliary cutoff energy $F_R=R^2$, the complete flag cover, and the new pointwise cut estimate $f_{\rm all}^2\le ng_n/4$. The weighted partition pays the original form energy once. In particular (4) does not require $\rho_nu\in L^2$.

For $0<p<\beta_n$, define

$$
Z_{n,p}(y)=
\mathbf1_{\{g_n<\Gamma_n^{\rm w}\}}
\left(\frac{\Gamma_n^{\rm w}}{g_n}\right)^p.
$$

The nonnegative multiplication form is defined by monotone truncation. Equation (4) implies that its zero-gap set has zero mass for every form vector. The elementary layer-cake identity

$$
x^{-p}\mathbf1_{\{x<1\}}
=\mathbf1_{\{x<1\}}+
\int_0^1p\,t^{-p-1}\mathbf1_{\{x<t\}}\,dt
$$

therefore yields

$$
\boxed{
\int\rho_n^2 Z_{n,p}|u|^2
\le\frac{\beta_n}{\beta_n-p}
\left[8q_{L_n}[u]+\delta_n^{\rm w}\|u\|^2\right].
}
\tag{6}
$$

The half-power is admissible at every $n\ge3$. From now on set $Z_n=Z_{n,1/2}$. Since $\beta/(\beta-1/2)$ decreases with $\beta$,

$$
\boxed{
\rho_n^2Z_n
\preceq\frac{32}{13}\left(8L_n+\delta_n^{\rm w}I\right).
}
\tag{7}
$$

This includes the full bad-region indicator, because $Z_n\ge\mathbf1_{\{g_n<\Gamma_n^{\rm w}\}}$. It also controls arbitrarily small positive inertia within that region; no lower cutoff in $g_n$ is introduced.

## The actual curvature multiplier

The source [physical hard-current identity](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) retains

$$
M_{n,\alpha}^2=V_{{\rm bos},n}I,
\qquad
V_{{\rm bos},n}=\frac12\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2.
$$

The elementary bound $\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}$ gives $V_{{\rm bos},n}\le|X|^4$. Consequently

$$
|M_{n,\alpha}(X)|\le|X|^2I
\le s_n^2\rho_n(y)^2I.
\tag{8}
$$

The scalar $Z_n$ commutes with this pointwise matrix multiplier. Combining (7)--(8), and using the exact identity $s_n^2\alpha_n=2n^{-2/3}$, proves the explicit physical inequality

$$
\boxed{
\langle u,Z_n|M_{n,\alpha}|u\rangle
\le\frac{512}{13}n^{-2/3}q_{H_n}[u]
+\frac{32}{13}s_n^2\delta_n^{\rm w}\|u\|^2.
}
\tag{9}
$$

Since $d_n\ge(8/9)n^2$ for $n\ge3$ and $n^4\le2^{20n}$,

$$
s_n^2\delta_n^{\rm w}
\le\left(1+\frac98c_\chi\right)n^{-7/3}.
\tag{10}
$$

Thus (1) follows with universal explicit constants. This controls the full actual multiplication operator on the observed region, not a model block potential or a scalar average of its sign.

More generally, let $b_n$ be any nonnegative measurable scalar with $b_n\le Z_n$, and let $0\le w_n\le1$ be any previously retained scalar weight. For a column vector $u$ and a unitary right Clifford generator $\Gamma_\alpha$,

$$
|\langle u\Gamma_\alpha,w_nb_nM_{n,\alpha}u\rangle|
\le\langle u,Z_n|M_{n,\alpha}|u\rangle.
\tag{11}
$$

The global form bound defines this pairing by closure even when the full unweighted $|X|^2$ moment is unknown. No derivative of $w_n$, $b_n$ or $Z_n$ is used.

## Complete hard coefficient and source

Use the original compact soft projection $P_a=P_{n_a,\tau_a}$ and hard complement $C_a=1-P_a$ of the pinned [hard-energy theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). Keep the unchanged forced canonical coefficient

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,
\qquad\|\eta\|\le1,\quad\|e_\alpha\|\le r_N,
\qquad q^2\in[A/(2N),B/(2N)].
\tag{12}
$$

All sums below include the original discrete patterns and continuous frame-label measures. For a set $I(\pi)$ of selected children, the actual hard energy and soft debit are

$$
\mathcal E_I=
\sum_\pi\sum_{a\in I(\pi)}\|Q_aC_a\eta_\pi\|^2,
\qquad
\mathcal B=
\sum_\pi\|\eta_\pi\|^2
\sum_{a\in\pi}\frac{\tau_a}{R_{n_a}^2}.
$$

The source's already proved noncommuting-projection estimate is

$$
\sqrt{\mathcal E_I}
\le q\|\eta\|+r_N+C\sqrt{\mathcal B}.
\tag{13}
$$

It retains the commutators $[Q_a,C_a]$, all spectators and the entire first-order residual. No child spectral projection is inferred from the parent energy shell.

For $I=\{a:n_a\ge m\}$, with $m\ge3$, insert (9)--(11) into the original curvature pairing. Rank conservation and $\|C_a\|\le1$ give

$$
\begin{aligned}
|\mathcal J_{I,b}|&:=
\left|\operatorname{Re}\sum_\pi\sum_{a\in I(\pi)}
\langle C_a\eta_\pi\Gamma_\alpha,
w_ab_aM_{a,\alpha}C_a\eta_\pi\rangle\right|\\
&\le C\left[
m^{-2/3}\mathcal E_I+Nm^{-10/3}\|\eta\|^2\right].
\end{aligned}
\tag{14}
$$

The second term uses $\sum_{a:n_a\ge m}n_a^{-7/3}\le Nm^{-10/3}$ in each pattern. Absolute integrability of the multiplier pairing follows from the same positive form bound, so the pattern integral and the spatial limit are legitimate.

Take the existing all-rank soft widths $\tau_a=N^{-3}$ and the same authorized external floor as the source. Then $R_{n_a}\ge1$ gives $\mathcal B\le N^{-2}$ and the original source satisfies $r_N=O(N^{-13/4})$. Thus $\mathcal E_I=O_{A,B}(N^{-1})$ by (13), and

$$
\boxed{
\frac{|\mathcal J_{I,b}|}{q}
\le C_{A,B}\left[
N^{-1/2}m^{-2/3}+N^{3/2}m^{-10/3}\right].
}
\tag{15}
$$

This estimate applies even to the amplified choice $b_a=Z_{n_a}$. It therefore applies in particular to the bounded mask

$$
b_a=\mathbf1_{\{g_{n_a}<\Gamma_{n_a}^{\rm w}\}}.
$$

Any choice $m=N^{9/20}\ell_N$ with $\ell_N\to\infty$ makes the right side tend to zero. A concrete simpler choice is

$$
\boxed{
m=\max\{3,\lceil\sqrt N\rceil\},\qquad
|\mathcal J_{I,b}|/q=O_{A,B}(N^{-1/6}).
}
\tag{16}
$$

The smaller term in this case is $O(N^{-5/6})$. No enlargement of the existing source floor has been used, and no derivative of the source has been introduced.

## Restriction of the leading actual current

The preceding stopped-current decomposition has scalar weights $w_{N,n}\in[0,1]$ and retains the leading pairing $q/3+o(q)$ after its soft-leg payment. For children $n\ge\max\{3,\lceil\sqrt N\rceil\}$, make the exact multiplication split

$$
w_{N,n}=w_{N,n}\mathbf1_{\{g_n<\Gamma_n^{\rm w}\}}
+w_{N,n}\mathbf1_{\{g_n\ge\Gamma_n^{\rm w}\}}.
$$

The first actual curvature sum is absolutely convergent and $o(q)$ by (16). Keep every smaller child's weight unchanged, and restrict the larger-child weight to the displayed good-inertia set. Interpret the retained current through the inherited finite-cutoff/form limit minus this absolutely convergent bad form; no unweighted $|M|$ moment is presupposed. The resulting original hard-current pairing is still

$$
\boxed{q/3+o(q).}
\tag{17}
$$

This restriction is global in radius. The remaining current has full color inertia at least $2^{-14}n^{-9/4}\rho_n^{-3}$ on every retained large-child multiplier, in addition to every previous restriction. Neither the coefficient nor its physical projection is replaced by a model state. The cutoff is used as a curvature observation only; no claim about its charge commutator or Ward derivative is made.

## Actual compact response and connection magnitude

The same singular form estimate controls the entire nonreducing compact soft space. The source proves

$$
\|Q_nP_{n,\tau}\|^2\le C\tau/R_n^2,
\qquad0\le\tau\le\tfrac12.
$$

Equation (7) therefore gives

$$
\boxed{
\|\rho_nZ_n^{1/2}P_{n,\tau}\|^2
\le C\left[\alpha_n\tau/R_n^2+\delta_n^{\rm w}\right].
}
\tag{18}
$$

There is no compact-cluster dimension or upper bound on $R_n$ in this estimate. It includes the whole zero kernel at $\tau=0$. For an arbitrary actual source map $S$ with $\|S\|\le A_0$ and $q_{L_n}[Sf]\le e_n\|f\|^2$, the operator Gram bound is

$$
\boxed{
S^*\rho_n^2Z_nS
\preceq\frac{32}{13}\left(8e_n+\delta_n^{\rm w}A_0^2\right)I.
}
\tag{19}
$$

Thus every original $o(h_n)$ form source has $o(h_n)$ Gram even after this singular all-radius observation; all cross columns are retained by the operator inequality.

For a direct connection interpretation, define the infinitesimal color action

$$
\mathcal C_y A=(i[A,Y_i])_{i=1}^{9},\qquad
\mathcal I_y=\mathcal C_y^*\mathcal C_y,
\qquad\mathcal K_y=\mathcal I_y^{-1}\mathcal C_y^*
$$

on the traceless color space wherever $g_n>0$. Then $\|\mathcal K_y\|_{\rm op}=g_n(y)^{-1/2}$, and on the bad region

$$
\rho_n^2 Z_n
=2^{-7}n^{-9/8}\rho_n^{1/2}
\|\mathcal K_y\|_{\rm op}
\mathbf1_{\{g_n<\Gamma_n^{\rm w}\}}.
\tag{20}
$$

Thus (18)--(19) bound an actual inverse-inertia connection magnitude on the compact response and source, with a growing $\rho_n^{1/2}$ weight on its ill-conditioned region. No identification with a full connection-current derivative is inferred from this scalar magnitude bound.

The companion unweighted tail uses the stronger threshold $\Gamma_n=2^{-10}n^{-9/4}\rho_n^{-3/2}$. Its half-power excess obeys

$$
\left[\left(\Gamma_n/g_n\right)^{1/2}-1\right]_+
\preceq\frac{19}{13}(4L_n+\delta_nI),
\qquad\delta_n=2^{-20n}+\frac{\pi^2}{7d_n^2}.
$$

This also bounds the full-radius first weighted connection magnitude on every form source, including outside the weighted bad region. The two thresholds serve different purposes and are not interchanged in the current proof.

Explicitly, adding the harmless baseline $1$ to the last excess estimate gives

$$
2^{-5}n^{-9/8}\int\rho_n^{-3/4}
\|\mathcal K_y\|_{\rm op}|u(y)|^2\,dy
\le \|u\|^2+\frac{19}{13}
\left(4q_{L_n}[u]+\delta_n\|u\|^2\right).
$$

This full first-magnitude bound has the displayed baseline norm term; the $o(h_n)$ statement in (19) is instead for the weighted bad-region singular observation.

## Exact remaining limitation

The current removal above is undamped, but it concerns the specified shrinking-inertia set. The leading current may still be carried by smaller children or by genuinely nondegenerate interacting configurations. Equation (17) records that surviving alternative rather than discarding it.

The proved tail exponent is $\beta_n<1$. Accordingly it does not by itself control the first inverse-inertia moment $g_n^{-1}$, which is the squared operator norm of $\mathcal K_y$. This is a real endpoint limitation: a nonnegative scalar variable with tail proportional to $s^{-\beta_n}$ has all moments below $\beta_n$ and an infinite first moment. Such a measure is compatible with the tail inequality alone. It is not a claimed BFSS state or a counterexample to a possible stronger dynamical theorem.

Similarly, no derivative bound for the global inertia mask follows from (4). Further control of the surviving good-inertia current or an independent connection/virial estimate remains necessary to decide the original positive point-spectrum accumulation problem.

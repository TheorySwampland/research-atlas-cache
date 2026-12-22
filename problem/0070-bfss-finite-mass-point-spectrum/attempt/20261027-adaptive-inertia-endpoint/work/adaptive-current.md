# Adaptive inertia gates for every actual child current

## Result

Under the canonical stopped-source reduction of an exact positive point-spectrum witness, the small-child exception in the preceding all-radius current theorem can be removed. This is a conditional necessary restriction; it does not assert that such a witness exists. The threshold must decrease with the parent rank when the child rank stays fixed. Every relative nonabelian child, including rank two, can be treated while retaining the original compact projections, complete forced source, source floor and undamped curvature multiplier.

Write

$$
\rho_n(y)=\max\{1,|y|\},\qquad
\beta_n=\frac{8(n-1)}{9n-8},\qquad
\Gamma_n(y)=2^{-14}n^{-9/4}\rho_n(y)^{-3}.
$$

For a parent rank $N$, a positive transition scale $m$, and every child rank $n\ge2$, set

$$
\lambda_{n,m}^{\rm C}=\min\{1,(n/m)^{10/3}\},\qquad
t_{n,m}^{\rm C}=(\lambda_{n,m}^{\rm C})^{1/\beta_n}.
\tag{1}
$$

The original current on the actual bad set

$$
g_n(y)<t_{n,m}^{\rm C}\Gamma_n(y)
\tag{2}
$$

is negligible after summing **all** child ranks, with the same bound that previously applied only to $n\ge m$:

$$
\boxed{
\frac{|\mathcal J_{\rm bad}|}{q}
\le C_{A,B}\left[N^{-1/2}m^{-2/3}+N^{3/2}m^{-10/3}\right].
}
\tag{3}
$$

In particular $m=\sqrt N$ gives $O(N^{-1/6})$. For $n<m$, the explicitly retained inertia threshold is

$$
2^{-14}n^{-9/4}\rho_n^{-3}
\left(\frac n m\right)^{\frac{5(9n-8)}{12(n-1)}}.
\tag{4}
$$

For $n\ge m$ the preceding full polynomial threshold is retained. Rank-one curvature is zero.

A second explicit profile gives an $o(h_N)$ Gram loss as well, where $h_N=(N^2-1)^{-1}$. Put

$$
L_N^{\log}=\log(N+2),\qquad
m_{\rm G}=(N^3L_N^{\log})^{1/5},\qquad
\lambda_{N,n}^{\rm G}
=\min\left\{1,\frac{n^5}{N^3L_N^{\log}}\right\},\qquad
t_{N,n}^{\rm G}=(\lambda_{N,n}^{\rm G})^{1/\beta_n}.
\tag{5}
$$

This gates every nontrivial child's own current, and gives

$$
\boxed{
\frac{|\mathcal J_{\rm bad}|}{q}
\le C_{A,B}\left[
N^{-9/10}(L_N^{\log})^{-2/15}
+N^{-1/2}(L_N^{\log})^{-2/3}
\right],
}
\tag{6}
$$

together with the direct-sum singular observation estimate

$$
\boxed{
\sum_{\pi,a}
\left\|\rho_{n_a}
Z_{n_a,t_{N,n_a}^{\rm G},1/2}^{1/2}
C_a\eta_\pi\right\|^2
\le C_{A,B}\left[
N^{-12/5}(L_N^{\log})^{-7/15}
+\frac{N^{-2}}{L_N^{\log}}
\right]
=o(h_N).
}
\tag{7}
$$

Here $Z_{n,t,p}=\mathbf1_{\{g_n<t\Gamma_n\}}(t\Gamma_n/g_n)^p$; the precise source and projection conventions are retained below. The estimates are global in the child radius and require no upper position moment.

A convenient choice involving only rational powers is the same fifth-power profile with

$$
m=\max\{2,\lceil N^{2/3}\rceil\}.
$$

It gives

$$
\boxed{
|\mathcal J_{\rm bad}|/q=O(N^{-13/18}),\qquad
\sum_{\pi,a}\|\rho_{n_a}Z_{n_a,t_{n_a},1/2}^{1/2}C_a\eta_\pi\|^2
=O(N^{-7/3})=o(h_N).
}
\tag{7a}
$$

## Inputs and unchanged source

The baseline is [the published global current theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/b6db53c6b9f9dbbb7621414f2dac079a1417160f/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-weighted-inertia-current/work/global-current.md). The companion [all-rank tail note](all-rank-tail.md) proves its weighted input at every $n\ge2$, with the exact exponential remainder

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
s_n^2=d_nn^{-1/3},\quad
\alpha_n=\frac2{d_nn^{1/3}},\quad
X=s_ny,\quad L_n=\alpha_nH_n,
$$

$$
\widetilde\delta_n=2^{46-41n}+c_\chi d_n^{-2},
\qquad c_\chi=\frac{2\pi^2}{(\log2)^2}.
$$

For every original physical form vector,

$$
\rho_n^2\mathbf1_{\{g_n<t\Gamma_n\}}
\preceq t^{\beta_n}(8L_n+\widetilde\delta_n I),
\qquad 0<t\le1,\quad n\ge2.
\tag{8}
$$

This retains the full inertia, including its zeros. At rank two, $\beta_2=4/5$ and the exponential remainder is $2^{-36}$. The sole former restriction $n\ge3$ came from replacing $2^{46-41n}$ by $2^{-20n}$.

Use precisely the physical compact soft projection $P_a=P_{n_a,\tau_a}$ and $C_a=1-P_a$ from the [pinned hard-current source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). They need not commute with $H_a$, $Q_a$ or the scalar inertia gate. The complete coefficient obeys

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\quad \|e_\alpha\|\le r_N,\qquad
q^2\in[A/(2N),B/(2N)].
$$

The actual pattern sums and continuous frame-label integrals satisfy

$$
\mathcal E=\sum_{\pi,a:n_a\ge2}\|Q_aC_a\eta_\pi\|^2,\qquad
\mathcal B=\sum_\pi\|\eta_\pi\|^2
\sum_{a\in\pi}\frac{\tau_a}{R_{n_a}^2},
$$

$$
\boxed{\sqrt{\mathcal E}\le q\|\eta\|+r_N+C\sqrt{\mathcal B}.}
\tag{9}
$$

Every commutator and spectator is retained in this input. Take the same widths $\tau_a=N^{-3}$ and the same external floor as in the source. Then $R_{n_a}\ge1$ gives $\mathcal B\le N^{-2}$, the original source has $r_N=O(N^{-13/4})$, and $\mathcal E=O_{A,B}(N^{-1})$. No new source payment is introduced.

## Scaled singular weight and uniform physical coefficients

For $0<p<\beta_n$, layer cake applied to (8) at $ts$ gives

$$
\rho_n^2Z_{n,t,p}\preceq
\frac{\beta_n}{\beta_n-p}\,t^{\beta_n}
(8L_n+\widetilde\delta_n I).
\tag{10}
$$

The zero-gap set has zero mass for every form vector. Singular weights and their pairings are defined by monotone truncation. At $p=1/2$,

$$
k_n:=\frac{\beta_n}{\beta_n-1/2}
=\frac{16(n-1)}{7n-8}\le\frac83.
$$

The source identity $M_{n,\alpha}^2=V_{{\rm bos},n}I$ gives $|M_{n,\alpha}|\le s_n^2\rho_n^2 I$. Also

$$
s_n^2\alpha_n=2n^{-2/3},\qquad
d_n\ge\frac34n^2,\qquad
n^4\le2^{41n-46}.
$$

Consequently

$$
s_n^2\widetilde\delta_n\le
\left(1+\frac43c_\chi\right)n^{-7/3},\quad
\alpha_n\le\frac83n^{-7/3},\quad
\widetilde\delta_n\le
\left(1+\frac{16}9c_\chi\right)n^{-4}.
$$

Define explicit universal constants

$$
A_{\rm C}=\frac{128}{3},\qquad
B_{\rm C}=\frac83\left(1+\frac43c_\chi\right),\qquad
A_{\rm G}=\frac{512}{9},\qquad
B_{\rm G}=\frac83\left(1+\frac{16}9c_\chi\right).
$$

For $\lambda=t^{\beta_n}$, the two forms needed below are

$$
\boxed{
Z_{n,t,1/2}|M_{n,\alpha}|
\preceq\lambda
\left(A_{\rm C}n^{-2/3}H_n+
B_{\rm C}n^{-7/3}I\right),
}
\tag{11}
$$

$$
\boxed{
\rho_n^2Z_{n,t,1/2}
\preceq\lambda
\left(A_{\rm G}n^{-7/3}H_n+
B_{\rm G}n^{-4}I\right).
}
\tag{12}
$$

These also bound the ordinary indicator because $Z_{n,t,1/2}\ge\mathbf1_{\{g_n<t\Gamma_n\}}$.

## Rank-envelope lemma

Let $0<\lambda_n\le1$ be predetermined from the parent and child ranks, and put $t_n=\lambda_n^{1/\beta_n}$. Define

$$
U_a=\rho_{n_a}Z_{n_a,t_{n_a},1/2}^{1/2}C_a.
$$

For any retained scalar weights $0\le w_a\le1$ and any $0\le b_a\le Z_{n_a,t_{n_a},1/2}$,

$$
\mathcal J_b=\operatorname{Re}\sum_{\pi,a}
\langle C_a\eta_\pi\Gamma_\alpha,\,
w_ab_aM_{a,\alpha}C_a\eta_\pi\rangle
$$

has the absolutely convergent bound

$$
\boxed{
|\mathcal J_b|
\le A_{\rm C}\left(\sup_{2\le n\le N}\lambda_nn^{-2/3}\right)\mathcal E
+B_{\rm C}N\left(\sup_{2\le n\le N}\lambda_nn^{-10/3}\right)\|\eta\|^2.
}
\tag{13}
$$

The weighted direct-sum Gram satisfies

$$
\boxed{
\sum_{\pi,a}\|U_a\eta_\pi\|^2
\le A_{\rm G}\left(\sup_{2\le n\le N}\lambda_nn^{-7/3}\right)\mathcal E
+B_{\rm G}N\left(\sup_{2\le n\le N}\lambda_nn^{-5}\right)\|\eta\|^2.
}
\tag{14}
$$

To prove (13), right multiplication by $\Gamma_\alpha$ preserves pointwise column norm, and $M^2=V_{\rm bos}I$ makes the absolute current bounded by the positive form (11). Then apply (11) to the unchanged vector $C_a\eta_\pi$. For the norm term use

$$
\sum_a\lambda_{n_a}n_a^{-7/3}\|C_a\eta_\pi\|^2
\le \left(\sup_n\lambda_nn^{-10/3}\right)
\sum_an_a\,\|\eta_\pi\|^2
\le N\left(\sup_n\lambda_nn^{-10/3}\right)\|\eta_\pi\|^2.
$$

Equation (14) follows identically from (12). Both arguments keep $C_a$ on its original side of every multiplier; no projection is commuted. The positive majorants justify the spatial limits and all frame-label integrals.

Equivalently, (14) is a form inequality for the direct-sum observer:

$$
\sum_aU_a^*U_a
\preceq
A_{\rm G}\left(\sup_n\lambda_nn^{-7/3}\right)
\sum_aC_aH_aC_a
+B_{\rm G}N\left(\sup_n\lambda_nn^{-5}\right)I.
\tag{15}
$$

It can therefore be sandwiched by any bounded source map with an operator hard-energy budget, preserving every cross column without a parameter-dimension factor.

## The maximal profile for a prescribed current norm budget

For positive $n,m$ and $0\le a\le k$,

$$
\min\{1,(n/m)^k\}\,n^{-a}\le m^{-a}.
\tag{16}
$$

For $n\le m$ this is $(n/m)^{k-a}\le1$; for $n\ge m$ it is $(n/m)^{-a}\le1$.

The profile (1) is componentwise maximal among all $0\le\lambda_n\le1$ satisfying the normalized current norm constraint

$$
\sup_n\lambda_nn^{-10/3}\le m^{-10/3}.
\tag{17}
$$

Indeed (17) forces $\lambda_n\le(n/m)^{10/3}$ for each $n$, and the profile saturates that constraint whenever $n<m$. Its energy envelope automatically obeys $\sup_n\lambda_nn^{-2/3}\le m^{-2/3}$.

This is a precise optimality statement for the rank-envelope certificate. It does not assert optimality among all estimates on the BFSS dynamics or among actual correlated child-energy allocations.

Equations (9), (13) give the full source-dependent estimate

$$
\boxed{
\frac{|\mathcal J_b|}{q}\le
A_{\rm C}m^{-2/3}\frac{(q+r_N+C\sqrt{\mathcal B})^2}{q}
+B_{\rm C}\frac{Nm^{-10/3}}q.
}
\tag{18}
$$

Thus every original source term, including its cross terms, remains visible. Writing $D_N=r_N+C\sqrt{\mathcal B}$, the first factor is exactly $q+2D_N+D_N^2/q$. With the unchanged widths and source floor, (18) is (3).

For any chosen $\epsilon_N\downarrow0$, the evaluated choice

$$
m=N^{9/20}\epsilon_N^{-3/10},\qquad
\lambda_n=\min\{1,\epsilon_N n^{10/3}N^{-3/2}\}
$$

gives

$$
\frac{|\mathcal J_b|}{q}
\le C_{A,B}\left[\epsilon_N+
N^{-4/5}\epsilon_N^{1/5}\right].
\tag{19}
$$

All nontrivial ranks occur in the sum. In particular the ordinary bounded mask $b_a=\mathbf1_{\{g_{n_a}<t_{n_a}\Gamma_{n_a}\}}$ removes an explicit neighborhood even for fixed $n_a$ and for $n_a$ of order $\log N$.

The same profile gives the Gram estimate

$$
\sum_{\pi,a}\|U_a\eta_\pi\|^2
\le A_{\rm G}m^{-7/3}\mathcal E
+2^{-5/3}B_{\rm G}Nm^{-10/3}\|\eta\|^2.
\tag{20}
$$

Here $\lambda_nn^{-5}=(\lambda_nn^{-10/3})n^{-5/3}\le2^{-5/3}m^{-10/3}$. At $m=\sqrt N$, this is $O(N^{-2/3})$; an $o(h_N)$ claim requires a stronger choice.

## A maximal Gram profile and an evaluated joint choice

For

$$
\lambda_n^{\rm G}=\min\{1,(n/m)^5\},\qquad
t_n^{\rm G}=(\lambda_n^{\rm G})^{1/\beta_n},
$$

equation (16) still gives exactly the same current estimate (18), while (14) becomes

$$
\boxed{
\sum_{\pi,a}\|U_a\eta_\pi\|^2
\le A_{\rm G}m^{-7/3}\mathcal E+
B_{\rm G}Nm^{-5}\|\eta\|^2.
}
\tag{21}
$$

This fifth-power profile is componentwise maximal under the normalized Gram norm constraint $\sup_n\lambda_nn^{-5}\le m^{-5}$. Its stronger suppression at low rank is what pays the simultaneous Gram estimate.

Taking the explicit $m=m_{\rm G}$ in (5), (18) and (21) give (6)--(7). Thus the current gate and its singular direct-sum observation are simultaneously small at the stated scales, with the full preceding threshold retained for every child $n\ge m_{\rm G}$.

For the simpler polynomial choice in (7a), the two relative current terms have orders $N^{-17/18}$ and $N^{-13/18}$; the two Gram terms have orders $N^{-23/9}$ and $N^{-7/3}$. This proves every exponent in (7a) without a logarithmic calibration.

The exact pointwise envelope optimum can also be specified without the polynomial relaxations. With

$$
u_n=16k_nn^{-2/3},\quad
v_n=k_ns_n^2\widetilde\delta_n,\quad
w_n=8k_n\alpha_n,\quad z_n=k_n\widetilde\delta_n,
$$

and prescribed positive coefficient budgets $a_{\rm C},b_{\rm C},a_{\rm G},b_{\rm G}$, it is

$$
\lambda_n^*=\min\left\{
1,\frac{a_{\rm C}}{u_n},\frac{nb_{\rm C}}{v_n},
\frac{a_{\rm G}}{w_n},\frac{nb_{\rm G}}{z_n}
\right\}.
\tag{22}
$$

It certifies $|\mathcal J|\le a_{\rm C}\mathcal E+Nb_{\rm C}\|\eta\|^2$ and Gram $\le a_{\rm G}\mathcal E+Nb_{\rm G}\|\eta\|^2$. Each entry is forced by the corresponding coefficient constraint, so no other admissible profile can be larger at any rank. Equations (1) and (5) supply evaluated choices and rates; (22) states the exact envelope optimization they implement up to the displayed uniform bounds.

## Actual compact response, source Gram and retained current

For each original compact projection, the pinned estimate $\|Q_nP_{n,\tau}\|^2\le C\tau/R_n^2$ and (10) give

$$
\boxed{
\|\rho_nZ_{n,t_n,1/2}^{1/2}P_{n,\tau}\|^2
\le k_n\lambda_n
\left(C\alpha_n\tau/R_n^2+\widetilde\delta_n\right).
}
\tag{23}
$$

This includes $\tau=0$, the entire zero kernel, and the nonreducing compact soft space. There is no upper bound on $R_n$ and no cluster-multiplicity factor.

For a source map $S$ with $\|S\|\le A_0$ and

$$
\sum_{\pi,a}S_\pi^*C_aH_aC_aS_\pi\preceq E_N I,
$$

the fifth-power profile gives the operator Gram bound

$$
\sum_{\pi,a}S_\pi^*U_a^*U_aS_\pi
\preceq
\left(A_{\rm G}m^{-7/3}E_N+B_{\rm G}Nm^{-5}A_0^2\right)I.
\tag{24}
$$

In particular (5) gives $o(h_N)I$ whenever $A_0$ is bounded and $E_N=O(N^{-1})$. The full coefficient also obeys the corresponding inequality with $C_a=I$, using $\sum_aH_a\le T_\alpha^2$ and the original source equation, without the compact commutator debit.

For the ordinary indicator current, split each existing weight exactly as

$$
w_a=w_a\mathbf1_{\{g_{n_a}<t_{n_a}\Gamma_{n_a}\}}
+w_a\mathbf1_{\{g_{n_a}\ge t_{n_a}\Gamma_{n_a}\}}.
$$

The removed sum is $o(q)$ by (3) or (6). Conditional on the exact-witness canonical stopped-source reduction, the inherited leading actual hard-curvature pairing therefore remains

$$
\boxed{q/3+o(q)}
\tag{25}
$$

after restricting **every nonzero child summand to its own good-inertia set**. Define the retained pairing as the inherited finite-cutoff/form limit minus the absolutely convergent bad form. No unweighted curvature moment is presupposed.

There is an essential distinction between the current and Gram conclusions. The unprojected coefficient's union-of-bad-children norm is bounded by the corresponding direct-sum Gram, since a union indicator is at most the sum of the individual indicators. But an $M_a$ current on another child's bad set carries an uncontrolled cross-radius weight. The theorem does not replace the entire coefficient by a simultaneous product of good-set indicators, and it does not infer a charge-form bound for such a sharp product.

## Scope

The small-child exception is removed from this current restriction. The retained threshold at fixed child rank decreases as the parent rank grows; no fixed positive inertia lower bound is claimed. The surviving good-inertia current can still carry $q/3+o(q)$.

The singular weight in (10) has half-power inverse inertia. The full first-reciprocal endpoint requires the separate intrinsic Hardy normalization described in the following corollary; it must not be inferred at the explicit polynomial threshold from the fractional tail.

The original finite-mass positive point-spectrum problem remains open.

## Corollary: the separate intrinsic first-reciprocal endpoint

The companion [Hardy theorem](endpoint-hardy.md) proves that the scalar constant

$$
\kappa_n=\sup_{0\ne v\in C_c^\infty}
\frac{\int g_n(y)^{-1}|v(y)|^2\,dy}
{\int|\nabla v(y)|^2\,dy}
$$

is finite and positive at every $n\ge2$. Its proof uses the codimension of the complete reducible cone and a thin-set Hardy inequality. This is a geometric constant, independent of a positive physical spectral gap; no computable uniform bound on its rank dependence is supplied.

Let

$$
\sigma_n(y)=\sqrt{1+|y|^2},\qquad
\gamma_n^{\rm H}=
\min\left\{\frac{h_n^4}{\kappa_n},\,2^{-14}n^{-9/4}\right\},\qquad
\Gamma_n^{\rm H}(y)=\gamma_n^{\rm H}\sigma_n(y)^{-3}.
$$

The original physical form satisfies

$$
\boxed{
\sigma_n^2\frac{\Gamma_n^{\rm H}}{g_n}
\preceq h_n^2L_n+
\left(8\sqrt2h_n^2+\frac{h_n^4}{2}\right)I.
}
\tag{26}
$$

This controls the full reciprocal weight, including the good region; there is no indicator in (26). For any of the rank profiles $\lambda_n$ above, set

$$
W_{N,n}^{\rm H}=\lambda_n\frac{\Gamma_n^{\rm H}}{g_n}.
$$

Because $|M_{n,\alpha}|\le s_n^2\sigma_n^2I$, the resulting physical curvature and Gram forms have the bounds

$$
W_{N,n}^{\rm H}|M_{n,\alpha}|
\preceq\lambda_n
\left(A_{\rm H}n^{-14/3}H_n+B_{\rm H}n^{-7/3}I\right),
\tag{27}
$$

$$
\sigma_n^2W_{N,n}^{\rm H}
\preceq\lambda_n
\left(D_{\rm H}n^{-19/3}H_n+E_{\rm H}n^{-4}I\right),
\tag{28}
$$

where one may take

$$
A_{\rm H}=\frac{32}{9},\quad
B_{\rm H}=\frac43\left(8\sqrt2+\frac1{18}\right),\quad
D_{\rm H}=\frac{128}{27},\quad
E_{\rm H}=\frac{16}{9}\left(8\sqrt2+\frac1{18}\right).
$$

For example, the exact energy coefficient in (27) is $2n^{-2/3}h_n^2$. These constants use only $d_n\ge3n^2/4$ and $h_n^2\le1/9$.

For the current-optimal profile $\lambda_n=\min\{1,(n/m)^{10/3}\}$, the unchanged actual hard coefficient therefore obeys

$$
|\mathcal J_{\rm H}|
\le A_{\rm H}2^{-4/3}m^{-10/3}\mathcal E+
B_{\rm H}Nm^{-10/3}\|\eta\|^2,
\tag{29}
$$

where the current may carry the full weight $W_{N,n}^{\rm H}$ or any smaller nonnegative weight. The corresponding full endpoint Gram is bounded by

$$
D_{\rm H}2^{-3}m^{-10/3}\mathcal E+
E_{\rm H}2^{-5/3}Nm^{-10/3}\|\eta\|^2.
\tag{30}
$$

For the fifth-power profile, these sharpen to

$$
|\mathcal J_{\rm H}|
\le A_{\rm H}m^{-14/3}\mathcal E+
B_{\rm H}Nm^{-10/3}\|\eta\|^2,
\tag{31}
$$

$$
\boxed{
\sum_{\pi,a}
\|\sigma_{n_a}(W_{N,n_a}^{\rm H})^{1/2}C_a\eta_\pi\|^2
\le D_{\rm H}2^{-4/3}m^{-5}\mathcal E+
E_{\rm H}Nm^{-5}\|\eta\|^2.
}
\tag{32}
$$

To verify these powers, apply (16) where its exponent condition holds, and use $n\ge2$ for the remaining factor. For example,
$\lambda_n^{\rm G}n^{-19/3}
=(\lambda_n^{\rm G}n^{-5})n^{-4/3}\le2^{-4/3}m^{-5}$.
The same operator-Gram interpretation as (15) and (24) applies.

The ordinary indicator

$$
\mathbf1_{\{g_n<\lambda_n\Gamma_n^{\rm H}\}}
\le W_{N,n}^{\rm H}
$$

therefore gives another all-rank, all-radius actual-current restriction with the same or better budgets. Its threshold contains $\lambda_n$ rather than $\lambda_n^{1/\beta_n}$. It is distinct from the explicit polynomial threshold because $\Gamma_n^{\rm H}$ contains the unknown $\kappa_n$.

For each fixed child rank, this improves the power of the parent-rank shrinkage. Indeed

$$
\frac{\lambda_n\Gamma_n^{\rm H}}
{\lambda_n^{1/\beta_n}\Gamma_n}
=
\frac{\gamma_n^{\rm H}}{2^{-14}n^{-9/4}}
\left(\frac{\rho_n}{\sigma_n}\right)^3
\lambda_n^{1-1/\beta_n},
$$

and $1\le\sigma_n/\rho_n\le\sqrt2$. If $\lambda_n\to0$ at fixed $n$, the ratio tends to infinity uniformly in radius because $\beta_n<1$. The onset depends on $\kappa_n$, so this is not a computable comparison uniform in the child rank.

Finally one may use the larger ordinary threshold

$$
\Gamma_{N,n}^{\rm union}
=\max\left\{\lambda_n^{1/\beta_n}\Gamma_n,\,
\lambda_n\Gamma_n^{\rm H}\right\}.
\tag{33}
$$

Its bad indicator is bounded by the sum of the two individually controlled indicators. Thus its removed current is still $o(q)$, and the inherited leading pairing remains (25) with every child's own gate (33). The corresponding bad-region Gram is bounded by the sum of (21) and (32).

The two singular weights remain separate: the polynomial branch has the proved half-power $Z_{n,t,1/2}$, while the intrinsic branch has the full first reciprocal $W_{N,n}^{\rm H}$. No uniform full first-reciprocal bound at the maximum threshold (33) follows from their union.

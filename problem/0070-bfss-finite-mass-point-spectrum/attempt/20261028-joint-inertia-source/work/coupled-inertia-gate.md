# A coupled radius gate that transfers the actual leading current

## Result

A logarithmic gate whose outer threshold depends on the complete interacting-child radius controls the cross-child radius factor missing from the preceding product construction. It yields two distinct current transfers:

1. The single coefficient $\eta^\Phi=\Phi\eta$ has simultaneous good-inertia support and the original first-order source scale. Its actual noncommuting hard current retains $q/3+o(q)$ after calibrating the gate against the already finite compact-soft moment constants.
2. The observed hard columns $u_a^\Phi=\Phi C_a\eta$ all have simultaneous good-inertia support. Their summed current retains $q/3+o(q)$ with a fully explicit polynomial gate parameter, without the compact-soft moment calibration.

The two families are not identified: $C_a\Phi\eta$ and $\Phi C_a\eta$ need not coincide. The latter columns need not lie in $\operatorname{Ran}C_a$ after scalar multiplication.

For every terminal pattern, write

$$
\mathscr R_\pi^2=1+\sum_{a:n_a\ge2}|X_a|^2,
\qquad X_a=s_{n_a}y_a,\qquad
\sigma_a=\sqrt{1+|y_a|^2}.
\tag{1}
$$

Free centers contribute no curvature and do not enter this radius. All pattern and continuous-label measures remain the original ones.

For a parameter $0<\epsilon\le1$, define

$$
\lambda_n=\frac{\epsilon^2n^2s_n^2h_n^2}{1536\pi^2\sqrt2},
\quad
t_n=\lambda_n^{1/\beta_n},
\quad
K_n=2^{10}\pi\epsilon^{-1}n^{20/3},
\qquad
\beta_n=\frac{8(n-1)}{9n-8}.
\tag{2}
$$

The outer and inner coupled thresholds are

$$
\Omega_a=t_{n_a}\,2^{-14}n_a^{-9/4}
\sigma_a^{-3}\mathscr R_\pi^{-2/\beta_{n_a}},
\qquad
\omega_a=\Omega_a e^{-K_{n_a}\sigma_a^2}.
\tag{3}
$$

The scalar product gate $\Phi_\pi$ constructed below vanishes whenever any nontrivial child has $g_{n_a}\le\omega_a$, and equals one when every child has $g_{n_a}\ge\Omega_a$.

Its new weighted approximation theorem is

$$
\boxed{
\int\mathscr R_\pi^2(1-\Phi_\pi^2)|v|^2
\le\epsilon^2
\left(32q_{H_{\rm tot}}[v]+2C_{\rm M}N\|v\|^2\right),
\qquad
C_{\rm M}=1+\frac43c_\chi.
}
\tag{4}
$$

Here $c_\chi=2\pi^2/(\log2)^2$. Equation (4) holds on the original physical form domain, without an upper radius moment. It is stronger than an unweighted Gram approximation and is the input that transfers the unbounded signed curvature.

With $\epsilon=N^{-4}$, the observed hard-column current has relative error $O(N^{-11/2})$. For the single modified coefficient, let $\mathfrak S_N$ bound the total bounded compact-soft curvature operator and let $\mathfrak D_N$ be the source's existing soft Ward constant. The choice

$$
\boxed{\epsilon_N=\frac{N^{-4}}{1+\mathfrak S_N+\mathfrak D_N}}
\tag{5}
$$

gives relative hard-current error $O(N^{-3})$ and additional first-order source norm $O(N^{-7/2})$. The existing source floor is unchanged.

These are conditional consequences of the canonical reduction of an exact positive point-spectrum witness. They do not assert the existence or exclusion of such a witness.

## Original inputs and conventions

The native constants and operator are

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
s_n^2=d_nn^{-1/3},\quad
\alpha_n=\frac2{d_nn^{1/3}},\quad L_n=\alpha_nH_n.
$$

The [preceding attempt](https://github.com/TheorySwampland/research-atlas-cache/tree/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity) supplies, at every $n\ge2$,

$$
\rho_n^2\mathbf1_{\{g_n<t\Gamma_n\}}
\preceq t^{\beta_n}(8L_n+\widetilde\delta_nI),
\quad
\rho_n=\max\{1,|y|\},\quad
\Gamma_n=2^{-14}n^{-9/4}\rho_n^{-3},
$$

$$
\widetilde\delta_n=2^{46-41n}+c_\chi d_n^{-2},
\qquad
\int\frac{|u|^2}{\sigma_ng_n}
\le\kappa_nh_n^{-2}\mathcal H_n[u],
\quad
\kappa_n\le2^{14}n^8,
$$

$$
\mathcal H_n[u]=q_{L_n}[u]+c_0\|u\|^2,\qquad
c_0=8\sqrt2+\frac1{18}.
\tag{6}
$$

We use $\widetilde\delta_n<16$, $c_0<13$, $s_n^2\alpha_n=2n^{-2/3}$ and
$s_n^2\widetilde\delta_n\le C_{\rm M}n^{-7/3}$.

The complete canonical coefficient satisfies

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\quad
\|\eta\|\le1,\quad \|e_\alpha\|\le r_N,\quad
q^2\in[A/(2N),B/(2N)],
$$

$$
E_0:=q_{H_{\rm tot}}[\eta]=\|T_\alpha\eta\|^2
\le(q\|\eta\|+r_N)^2.
\tag{7}
$$

Here $H_{\rm tot}$ includes all free-center and child energies. The source is the entire original residual. With the existing floor, $r_N=O(N^{-13/4})$ and $E_0=O_{A,B}(N^{-1})$.

The physical compact projections remain
$P_a=P_{n_a,\tau_a}$, $C_a=1-P_a$, with $\tau_a=N^{-3}$ and the source's intrinsic $R_n\ge1$. The [pinned hard-current input](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) gives

$$
d_a^{\rm Q}:=\|Q_aP_a\|\le C\sqrt{\tau_a}/R_{n_a},
\qquad
\|[T_\alpha,C_a]\|\le2d_a^{\rm Q}.
\tag{8}
$$

The even projection commutes with charges of other children and the centers; it is not assumed to commute with its own charge, Hamiltonian, scalar gate or spectral projections.

All current forms retain the original signed weak interpretation. At fixed rank, [the weak-curvature theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-virial-domain.md) extends the signed multiplier continuously from the compact physical core to the charge graph. Its extension to the actual canonical product is stated at equation (8) of [the stopped-child current note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md). No new spatial-truncation definition of the original current is imposed here.

## The spectator-dependent tail

Fix a child $a$ and all other coordinates. Set

$$
\mathscr R_{-a}^2=1+\sum_{b\ne a}|X_b|^2.
$$

On the set $\mathcal B_a=\{g_{n_a}<\Omega_a\}$, the inequality
$\mathscr R_\pi\ge\mathscr R_{-a}$ and $\sigma_a\ge\rho_a$ imply

$$
g_{n_a}<
t_{n_a}\mathscr R_{-a}^{-2/\beta_{n_a}}\Gamma_{n_a}.
$$

Apply (6) in the child variable with the spectators fixed. Since the effective tail power is
$\lambda_{n_a}\mathscr R_{-a}^{-2}$, multiplying the resulting inequality by $\mathscr R_{-a}^2$ gives

$$
\boxed{
\int\mathscr R_{-a}^2\rho_a^2
\mathbf1_{\mathcal B_a}|v|^2
\le\lambda_{n_a}
\left(8\alpha_{n_a}q_{H_a}[v]
+\widetilde\delta_{n_a}\|v\|^2\right).
}
\tag{9}
$$

The displayed form is after integration over the spectator coordinates. No radius multiplier is applied to the state or to its child energy; the spectator weight cancels the parameter before integration. Physical form decomposition and approximation justify the fiberwise statement with arbitrary spectator Hilbert spaces.

Pointwise,

$$
\mathscr R_\pi^2=\mathscr R_{-a}^2+s_{n_a}^2|y_a|^2
\le(1+s_{n_a}^2)\mathscr R_{-a}^2\rho_a^2
\le2s_{n_a}^2\mathscr R_{-a}^2\rho_a^2,
$$

because $s_n^2\ge1$ for $n\ge2$. Consequently

$$
\boxed{
\int\mathscr R_\pi^2\mathbf1_{\mathcal B_a}|v|^2
\le\lambda_{n_a}
\left(32n_a^{-2/3}q_{H_a}[v]
+2C_{\rm M}n_a^{-7/3}\|v\|^2\right).
}
\tag{10}
$$

This is the cross-child estimate absent from the uncoupled gate.

## Coupled logarithmic angles

Define

$$
z_a=\frac{\log(\Omega_a/g_{n_a})}{K_{n_a}\sigma_a^2},
\quad
\theta_a=\frac\pi2\min\{1,\max\{0,z_a\}\},
\quad
\chi_a=\cos\theta_a,\quad
\zeta_a=\sin^2\theta_a,
$$

$$
\Phi_\pi=\prod_{a:n_a\ge2}\chi_a.
\tag{11}
$$

Set $\theta_a=\pi/2$ on $g_{n_a}=0$. The angles and gates are locally Lipschitz in all physical coordinates. They are constant near the zero-gap set on each compact set, and the least-singular-value estimate
$|\nabla_y\log g_n|\le4\sqrt{n/g_n}$ holds almost everywhere where $g_n>0$. The construction is gauge invariant and preserves the original physical sectors.

The new derivative is the spectator-radius term. On $0<z_a<1$,

$$
|\nabla_Xz_a|
\le
\frac{4\sqrt{n_a}}{s_{n_a}K_{n_a}\sigma_a^2\sqrt{g_{n_a}}}
+\frac5{s_{n_a}\sigma_a}
+\frac{2/\beta_{n_a}}{K_{n_a}\sigma_a^2\mathscr R_\pi}.
$$

Here $\nabla_X$ includes every interacting child coordinate. Since
$2/\beta_n\le5/2$ and $K_n\ge s_n$, the two radial terms sum to at most $8/(s_n\sigma_a)$. Thus

$$
\boxed{
|\nabla_X\theta_a|^2\le
\left[
\frac{8\pi^2n_a}
{s_{n_a}^2K_{n_a}^2\sigma_a^4g_{n_a}}
+\frac{32\pi^2}{s_{n_a}^2\sigma_a^2}
\right]\mathbf1_{\mathcal B_a}.
}
\tag{12}
$$

The original Hardy estimate, the unweighted version of (6), and the choices in (2) imply

$$
\begin{aligned}
\frac12\int|\nabla_X\theta_a|^2|v|^2
&\le
\left[
\frac{4\pi^2n_a\kappa_{n_a}}
{s_{n_a}^2K_{n_a}^2h_{n_a}^2}
+\frac{128\pi^2\lambda_{n_a}}{s_{n_a}^2}
\right]\mathcal H_{n_a}[v]\\
&\le
\frac{\epsilon^2n_a^2h_{n_a}^2}{6}\mathcal H_{n_a}[v].
\end{aligned}
\tag{13}
$$

The two last-step coefficients are bounded by
$\epsilon^2n_a^2h_{n_a}^2/12$ and
$\epsilon^2n_a^2h_{n_a}^2/(12\sqrt2)$.
The gap estimate uses
$K_n^2\ge48\pi^2\epsilon^{-2}\kappa_nd_n^3n^{-2/3}$.
These are full physical gradients, not just derivatives in child $a$.

## Product IMS with coupled angles

Although every angle now depends on several children, the product partition still has no child-count loss. Let $f_{a,0}=\cos\theta_a$ and $f_{a,1}=\sin\theta_a$. Then

$$
\sum_{\varepsilon}\prod_af_{a,\varepsilon_a}^2=1,
\qquad
\sum_{\varepsilon}
\left|\nabla_X\prod_af_{a,\varepsilon_a}\right|^2
=\sum_a|\nabla_X\theta_a|^2.
\tag{14}
$$

The cross terms cancel because
$\sum_{j=0}^1f_{a,j}\nabla_X f_{a,j}=0$.
Thus (14) does not require disjoint coordinate dependence. The squared norm of the all-cosine cell's gradient is bounded by the right side.

Using (13), $n^2h_n^2\alpha_n\le8/27$, $nh_n^2\le2/9$, and rank conservation gives, for every canonical physical form vector,

$$
\boxed{
\|[T_\alpha,\Phi]v\|^2
\le\epsilon^2
\left(\frac4{81}q_{H_{\rm tot}}[v]
+\frac{c_0}{27}N\|v\|^2\right)
\le\epsilon^2\left(q_{H_{\rm tot}}[v]+N\|v\|^2\right).
}
\tag{15}
$$

This holds for all sixteen charges. Nonnegativity of the other physical partition cells also gives

$$
q_{H_{\rm tot}}[\Phi v]
\le q_{H_{\rm tot}}[v]
+\epsilon^2(q_{H_{\rm tot}}[v]+N\|v\|^2).
\tag{16}
$$

Since $\lambda_n\le\epsilon^2$, the ordinary outer-tail union bound gives

$$
\boxed{
0\le\|v\|^2-\|\Phi v\|^2
\le\epsilon^2(6q_{H_{\rm tot}}[v]+8N\|v\|^2).
}
\tag{17}
$$

It also bounds $\|(1-\Phi)v\|^2$. Finally,
$1-\Phi^2\le\sum_a\zeta_a\le\sum_a\mathbf1_{\mathcal B_a}$,
so summing (10) proves the weighted statement (4). In particular
$\|\mathscr R_\pi(1-\Phi)v\|^2$ is finite and obeys (4).

All multiplier, product and IMS identities first hold on the physical core and extend by the displayed relative form bounds. No second Hamiltonian-graph assumption is used.

## Transfer of the original signed unprojected current

For real scalar weights $0\le w_a\le1$, put $A_a=w_aM_{a,\alpha}$. Pointwise

$$
\left\|\sum_aA_a\right\|
\le\sum_a|X_a|^2\le\mathscr R_\pi^2.
$$

For compact physical tests, scalar commutation gives

$$
\mathcal J_0(v)-\mathcal J_0(\Phi v)
=\operatorname{Re}\sum_a
\langle v\Gamma_\alpha,(1-\Phi^2)A_av\rangle.
\tag{18}
$$

The removed expression is absolutely integrable and, by (4), satisfies

$$
\boxed{
|\mathcal J_0(v)-\mathcal J_0(\Phi v)|
\le\epsilon^2
\left(32q_{H_{\rm tot}}[v]+2C_{\rm M}N\|v\|^2\right).
}
\tag{19}
$$

For the unweighted original current, the signed-current charge-graph continuity and the bounded form multiplier (15)--(16) extend (18) from the physical core. The removed form is continuous by its positive majorant (4). Thus the equality uses the original weak current, without presupposing an absolutely convergent unweighted curvature integral.

The same argument applies to prior weighted current forms at their already established domain scope, including those defined by subtraction of controlled bad-current forms. An arbitrary measurable scalar weight is not newly declared to preserve a charge domain. The unweighted original current is the main unconditional instance of this step.

Applied to the actual coefficient, (19) is $O_{A,B}(\epsilon^2N)$. The cross-child weight is now paid, so this really transfers the current to the simultaneous product coefficient; it is not merely a sum of separate child-mask statements.

## Bounded compact-soft legs and the actual hard current

The companion [compact-current transfer note](compact-current-transfer.md) proves the bounded soft-leg input and its weak-form extension in full. The following application records the precise constants required by this coupled gate.

The source [compact-response moment theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md), equations (3) and (7), gives

$$
\||X_n|^2P_{n,\tau}\|\le C_2R_n^2,
\qquad 0\le\tau\le\tfrac12.
\tag{20}
$$

Indeed the response has moment $\|r^2Uf\|\le C_2R_n^3\|f\|$, while the selected range norm is at least $cR_n\|f\|$. This uses $2<9/4$, includes the whole zero endpoint, and requires no intrinsic compact spectral gap.

Consequently $A_aP_a$ and its adjoint are bounded with norm at most $C_2R_{n_a}^2$. The exact soft-leg operator

$$
\mathcal T_{P_a}(A_a)=P_aA_a+A_aP_a-P_aA_aP_a
$$

has norm at most $3C_2R_{n_a}^2$. Let

$$
\mathfrak S_N\ge
\sup_\pi\sum_{a\in\pi}3C_2R_{n_a}^2.
\tag{21}
$$

This is finite and intrinsic at each parent rank. A sufficient value is
$3C_2N\max_{2\le n\le N}R_n^2/n$.
All statements retain the noncommuting projection.

With the original signed-form interpretation,

$$
\mathcal J_{\rm H}(v)
=\operatorname{Re}\sum_a
\langle C_av\Gamma_\alpha,A_aC_av\rangle
=\mathcal J_0(v)-
\operatorname{Re}\langle v\Gamma_\alpha,
\sum_a\mathcal T_{P_a}(A_a)v\rangle.
\tag{22}
$$

The compact-core algebra extends by the original weak current and the bounded soft-leg operator. Equations (17), (19) and (22) therefore prove

$$
\boxed{
\begin{aligned}
|\mathcal J_{\rm H}(\eta)-\mathcal J_{\rm H}(\Phi\eta)|
\le{}&
\epsilon^2(32E_0+2C_{\rm M}N\|\eta\|^2)\\
&+2\mathfrak S_N\|\eta\|\,
\epsilon\sqrt{6E_0+8N\|\eta\|^2}.
\end{aligned}
}
\tag{23}
$$

There is no commutation of $\Phi$ with $C_a$. For $\|\eta\|\le1$ and the mass-window source, division by $q$ gives

$$
\frac{|\mathcal J_{\rm H}(\eta)-\mathcal J_{\rm H}(\Phi\eta)|}{q}
\le C_{A,B}\left(\epsilon^2N^{3/2}
+\mathfrak S_N\epsilon N\right).
\tag{24}
$$

Choose (5). Then the right side is $O(N^{-3})$.
Since the original actual hard current carries $q/3+o(q)$, the actual hard current of the single simultaneous-good coefficient satisfies

$$
\boxed{\mathcal J_{\rm H}(\eta^\Phi)=q/3+o(q).}
\tag{25}
$$

The coefficient $\eta^\Phi$ has joint support, while its hard projections $C_a\eta^\Phi$ need not. Equation (25) is the same hard-current operator evaluated on the new coefficient, rather than a substituted model observable.

## The modified complete source

The product multiplier gives the exact identity

$$
T_\alpha\eta^\Phi=q\eta^\Phi\Gamma_\alpha+
\Phi e_\alpha+[T_\alpha,\Phi]\eta.
$$

Hence

$$
\boxed{
\|e_\alpha^\Phi\|
\le r_N+\epsilon\sqrt{E_0+N\|\eta\|^2}.
}
\tag{26}
$$

With (5), the added source is $O(N^{-7/2})$, so the original $O(N^{-13/4})$ first-order scale is retained. Also the additional normalized soft-source payment obeys

$$
\frac{\mathfrak D_N\|[T_\alpha,\Phi]\eta\|}{q}
\le C_{A,B}\mathfrak D_N\epsilon N
=O(N^{-3}).
\tag{27}
$$

Thus the source's original soft cancellation may also be tested on $\eta^\Phi$ with its complete residual. No source derivative or new external floor is needed. The smaller gate parameter pays the finite intrinsic moment constants; it does not turn them into a rank-uniform spectral estimate.

The operator-Gram versions of (4), (15) and (17) follow by sandwiching any bounded source map with an operator total-form budget. They keep all cross columns and introduce no multiplet-dimension factor.

## Jointly supported observed hard columns

There is a second, simpler transfer that does not require $\mathfrak S_N$ or $\mathfrak D_N$ in the gate parameter. Define

$$
u^\Phi_{\pi,a}=\Phi_\pi C_a\eta_\pi,\qquad
\mathcal J_{\rm joint}
=\operatorname{Re}\sum_{\pi,a}
\langle u^\Phi_{\pi,a}\Gamma_\alpha,
w_aM_{a,\alpha}u^\Phi_{\pi,a}\rangle.
$$

Every output column has simultaneous inner-good support. Let

$$
\mathcal B_d=
\sum_\pi\|\eta_\pi\|^2\sum_{a\in\pi}(d_a^{\rm Q})^2
\le C\sum_\pi\|\eta_\pi\|^2
\sum_a\tau_a/R_{n_a}^2
=O(N^{-2}).
$$

The total charge product rule and (8) give

$$
\sum_{\pi,a}\|T_\alpha C_a\eta_\pi\|^2
\le NE_0+8\mathcal B_d,\qquad
\sum_{\pi,a}\|C_a\eta_\pi\|^2
\le\frac N2\|\eta\|^2.
\tag{28}
$$

Apply the total-radius form (4) separately to every unchanged $C_a\eta_\pi$.
For its current, the factor $|M_a|$ is at most $\mathscr R_\pi^2$.
Thus

$$
\boxed{
|\mathcal J_{\rm H}(\eta)-\mathcal J_{\rm joint}|
\le\epsilon^2
\left(32NE_0+256\mathcal B_d+C_{\rm M}N^2\|\eta\|^2\right).
}
\tag{29}
$$

In particular the fully explicit choice $\epsilon=N^{-4}$ gives

$$
\boxed{
\frac{|\mathcal J_{\rm H}(\eta)-\mathcal J_{\rm joint}|}{q}
=O_{A,B}(N^{-11/2}),\qquad
\mathcal J_{\rm joint}=q/3+o(q).
}
\tag{30}
$$

This is a simultaneous support restriction of every observed hard column, with the original $C_a$ still on its input side.

For completeness the exact outgoing row equation is

$$
T_\alpha(\Phi C_a\eta)
=q(\Phi C_a\eta)\Gamma_\alpha+
\Phi C_ae_\alpha+
\Phi[T_\alpha,C_a]\eta+
[T_\alpha,\Phi]C_a\eta.
$$

Taking its direct-sum norm and using (15), (28) gives

$$
\boxed{
\|e_{\rm row}^\Phi\|
\le
\sqrt{N/2}\,r_N+2\sqrt{\mathcal B_d}
+\epsilon
\sqrt{NE_0+8\mathcal B_d+\tfrac12N^2\|\eta\|^2}.
}
\tag{31}
$$

This row has the inherited compact-projection commutator error. With $\epsilon=N^{-4}$, the new gate part is $O(N^{-3})$, while the total row residual is generally $O(N^{-1})$ because $\sqrt{\mathcal B_d}=O(N^{-1})$. It is not identified with the smaller residual (26) of the single product coefficient.

## Scope and remaining dynamics

The total-radius factor closes the previous leading-current transfer gap. It gives both an actual simultaneous-good coefficient with the same first-order source scale and an actual jointly supported observed hard-column current.

The thresholds remain very small: the inner condition includes
$e^{-K_n\sigma_a^2}$ and the additional spectator factor
$\mathscr R_\pi^{-2/\beta_n}$. No fixed positive full-inertia lower bound, global position moment, mass capture, or positive spectral atom is inferred.

The masks are coupled. A child-coordinate Ward form, holding spectators fixed, can still be estimated by the preceding argument. The full $H_{\rm tot}$ Ward form of $\zeta_aB_a$ also contains spectator derivatives of the state, and the old child-weighted kinetic estimate does not automatically bound them. This note does not assert the previous total Ward constants for the coupled masks and does not use an unbounded dilation primitive to obtain (25) or (30).

The surviving joint-good current retains its nonzero leading value. No sign or coercive estimate on that surviving current has been established. The original finite-mass positive point-spectrum problem remains unresolved.

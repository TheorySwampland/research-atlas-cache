# The full Hamiltonian Ward form of the coupled inertia gate

## Result

The coupled logarithmic gate from the [preceding attempt](https://github.com/TheorySwampland/research-atlas-cache/tree/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source) has a controlled **full** Hamiltonian Ward form, including derivatives in the other interacting children. No change to its outer threshold, inner threshold, source calibration or inherited floor is needed.

The extra derivatives have a special common-radius direction. A weighted kinetic estimate for the full original Hamiltonian pays this direction, while the existing bad-region observation supplies an additional factor of the gate parameter. For the actual hard columns $u_a=C_a\eta$, the result is

$$
\frac{\sum_{\pi,a}
 |R^{\rm tot}_{a}[u_a\Gamma_\alpha,u_a]|}{q}
\le C_{A,B}\left(
\epsilon N^{3/2}+\epsilon^2N^{9/4}\right).
\tag{1}
$$

All patterns and continuous labels have their original measures. The first term is the child-local flux; the second is the newly controlled derivative of the common radius. With the preceding choice $\epsilon\le N^{-4}$, these terms are respectively $O(N^{-5/2})$ and $O(N^{-23/4})$.

The actual noncommuting compact projections also admit an all-radius Hamiltonian correction:

$$
\left\|i\left(
[H_{\rm tot},C_a]Y_aC_a+
C_aY_a[H_{\rm tot},C_a]\right)\right\|
\le C\frac{\tau_a}{R_{n_a}},
\qquad Y_a=\zeta_aB_{a,\alpha}.
\tag{2}
$$

At the existing $\tau_a=N^{-3}$, its total size is $O(N^{-2})$, or $O(N^{-3/2})$ relative to $q$. This bound uses the actual compact-source equation. It does not commute $C_a$ through the gate or Hamiltonian.

Consequently the full compressed Hamiltonian Ward commutator has a continuous weak-form interpretation and a negligible actual-source pairing; see (34)--(36). This assertion concerns the original charge graph. It does not claim that the unbounded multiplier $Y_a$ is a bounded generator, that it preserves the charge domain, or that an unbounded source test is justified merely by a small residual.

The surviving good-inertia current still has the inherited $q/3+o(q)$ value, conditional on the canonical reduction of an exact positive point-spectrum witness. Its sign has not been controlled, and the positive-point question remains open.

## Fixed conventions and previously proved inputs

For a nontrivial child of rank $n\ge2$, put

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
s_n^2=d_nn^{-1/3},\quad
\alpha_n=\frac{2}{d_nn^{1/3}},\quad
X=s_ny,\quad L_n=\alpha_nH_n.
\tag{3}
$$

The physical operator and primitive are

$$
H_n=-\frac12\Delta_X+V_{{\rm bos},n}+F_n\ge0,\qquad
Q_{n,\alpha}^2=H_n,
$$

$$
\|F_n(X)\|\le b_n|X|,\quad
b_n=4\sqrt{2n(n^2-1)},\qquad
B_{n,\alpha}=i[Q_{n,\alpha},|X|^2/2],\quad
B_{n,\alpha}^2=\frac{|X|^2}{2}I.
\tag{4}
$$

These are the original normalizations of the [pinned soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md), equations (8)--(11). In particular, on the physical compact core,

$$
3M_{n,\alpha}=Q_{n,\alpha}-i[H_n,B_{n,\alpha}],
\qquad M_{n,\alpha}^2=V_{{\rm bos},n}I,\qquad
|M_{n,\alpha}|\le |X|^2I.
\tag{5}
$$

For one terminal pattern, let

$$
H_{\rm tot}=H_{\rm c}+\sum_aH_{n_a}=T_\alpha^2,\qquad
\sum_an_a\le N,\qquad H_{\rm c}\ge0.
$$

All sums below run over $n_a\ge2$. A rank-one child has zero curvature. Free-center coordinates do not enter the gates, but their nonnegative energy remains in $H_{\rm tot}$.

Write

$$
\rho_a=\max(1,|y_a|),\quad
\sigma_a=\sqrt{1+|y_a|^2},\quad
\mathscr R=\sqrt{1+\sum_b|X_b|^2},\quad
\beta_n=\frac{8(n-1)}{9n-8}.
$$

The full inertia gap $g_n$ includes all traceless commutants, not only a majority subspace. The preceding attempt supplies the following original-form estimates, with arbitrary spectator Hilbert spaces:

$$
\begin{split}
\rho_n^2\mathbf1_{\{g_n<t\Gamma_n\}}
&\preceq t^{\beta_n}(8L_n+\widetilde\delta_nI),\\
\Gamma_n&=2^{-14}n^{-9/4}\rho_n^{-3},\\
\widetilde\delta_n&=2^{46-41n}+c_\chi d_n^{-2},
\qquad c_\chi=\frac{2\pi^2}{(\log2)^2},\\
\int\frac{|u|^2}{\sigma_ng_n}
&\le\kappa_nh_n^{-2}\mathcal H_n[u],
\qquad \kappa_n\le2^{14}n^8,\\
\int\sigma_n^{-1}|\nabla_Xu|^2
&\le \frac{3}{s_n^2h_n^2}\mathcal H_n[u],
\qquad
\mathcal H_n[u]=q_{L_n}[u]+c_0\|u\|^2,
\quad c_0=8\sqrt2+\frac1{18}.
\end{split}
\tag{6}
$$

Here $4/5\le\beta_n<8/9$, $\widetilde\delta_n<16$, and $8<c_0<13$. When applied to a child of a product state, $\mathcal H_a[u]$ means $\alpha_{n_a}q_{H_a}[u]+c_0\|u\|^2$, with all other variables integrated.

Retain exactly the preceding gate parameterization:

$$
\lambda_n=\frac{\epsilon^2n^2s_n^2h_n^2}
 {1536\pi^2\sqrt2},\qquad
t_n=\lambda_n^{1/\beta_n},\qquad
K_n=2^{10}\pi\epsilon^{-1}n^{20/3},
\quad 0<\epsilon\le1,
\tag{7}
$$

$$
\begin{split}
\Omega_a&=t_{n_a}2^{-14}n_a^{-9/4}
 \sigma_a^{-3}\mathscr R^{-2/\beta_{n_a}},\\
z_a&=\frac{\log(\Omega_a/g_{n_a})}{K_{n_a}\sigma_a^2},\\
\theta_a&=\frac\pi2\min\{1,\max\{0,z_a\}\},\\
\zeta_a&=\sin^2\theta_a,\qquad
\chi_a=\cos\theta_a,\qquad
\Phi=\prod_a\chi_a.
\end{split}
\tag{8}
$$

At $g_{n_a}=0$, set $\theta_a=\pi/2$. These are locally Lipschitz masks, including at eigenvalue crossings. They are constant near the zero-gap set on each compact set. Their derivatives below are almost-everywhere derivatives. The inner threshold remains
$\omega_a=\Omega_a\exp(-K_{n_a}\sigma_a^2)$.

Set $\mathcal B_a=\{g_{n_a}<\Omega_a\}$. The already proved spectator-parameter tail gives

$$
\begin{split}
\int \rho_a^2\mathbf1_{\mathcal B_a}|u|^2
&\le8\lambda_{n_a}\mathcal H_a[u],\\
\int \mathscr R^2\mathbf1_{\mathcal B_a}|u|^2
&\le\lambda_{n_a}\left(
32n_a^{-2/3}q_{H_a}[u]
 +2C_{\rm M}n_a^{-7/3}\|u\|^2\right),\\
C_{\rm M}&=1+\frac43c_\chi.
\end{split}
\tag{9}
$$

The second line is obtained by fixing the other coordinates, applying the tail with parameter $t_{n_a}\mathscr R_{-a}^{-2/\beta_{n_a}}$, and cancelling $\mathscr R_{-a}^2=1+\sum_{b\ne a}|X_b|^2$. Neither (6) nor (9) presupposes a position moment.

## A full-product weighted kinetic estimate

Let $\nabla_{\rm int}$ denote all interacting-child derivatives, in physical coordinates. The full Yukawa multiplier obeys

$$
\|F_{\rm tot}(X)\|
\le\sum_ab_{n_a}|X_a|
\le\left(\sum_ab_{n_a}^2\right)^{1/2}
\left(\sum_a|X_a|^2\right)^{1/2}
\le B_N\mathscr R,\qquad
B_N=4\sqrt2\,N^{3/2}.
\tag{10}
$$

Indeed, $\sum_ab_{n_a}^2=32\sum_a(n_a^3-n_a)\le32N^3$. The free centers add no Yukawa multiplier.

Define

$$
\mathcal G_N[u]=q_{H_{\rm tot}}[u]+(B_N+1)\|u\|^2.
$$

Then every vector in the original total form domain satisfies

$$
\boxed{\displaystyle
\int\mathscr R^{-1}|\nabla_{\rm int}u|^2
\le4\mathcal G_N[u].
}
\tag{11}
$$

To prove this, use the scalar partition

$$
m=\mathscr R^{-1/2},\qquad
\widetilde m=\sqrt{1-\mathscr R^{-1}}.
$$

It satisfies

$$
m^2+\widetilde m^2=1,\qquad
|\nabla m|^2+|\nabla\widetilde m|^2
=\frac{\mathscr R+1}{4\mathscr R^4}\le\frac12.
\tag{12}
$$

The companion is Lipschitz at $\mathscr R=1$; scalar form closure suffices there. The physical kinetic coefficient is $1/2$, so IMS and $H_{\rm tot}\ge0$ imply

$$
q_{H_{\rm tot}}[mu]\le q_{H_{\rm tot}}[u]+\frac14\|u\|^2.
$$

The bosonic potential and center energy are nonnegative, and
$\mathscr Rm^2=1$. Equation (10) therefore yields

$$
\frac12\|\nabla_{\rm int}(mu)\|^2
\le q_{H_{\rm tot}}[u]+(B_N+1/4)\|u\|^2.
$$

Finally,
$\|m\nabla u\|^2\le2\|\nabla(mu)\|^2+
2\|u\nabla m\|^2$ and $|\nabla m|^2\le1/4$
give (11). Bounded scalar truncations prove these formulas first on the physical core; lower semicontinuity and form closure give the stated result. No estimate for the unweighted total kinetic energy is used.

## The exact derivative split

The state derivatives in a full Hamiltonian Ward form cannot be estimated by the child kinetic form alone. Here the additional derivatives can be separated exactly.

In differentiating (8), put all derivatives of the explicit factor
$-2\log\mathscr R/\beta_{n_a}$ into one vector field. Denote the rest, supported in the $X_a$ coordinates, by $D_a^{\rm loc}\zeta_a$. This field includes the derivatives of $g_{n_a}$, $\sigma_a^{-3}$ and the denominator $K_{n_a}\sigma_a^2$. Then

$$
\boxed{\displaystyle
\nabla_{\rm int}\zeta_a
=D_a^{\rm loc}\zeta_a
-\frac{\pi\sin(2\theta_a)}
 {\beta_{n_a}K_{n_a}\sigma_a^2\mathscr R^2}
 X_{\rm int}.
}
\tag{13}
$$

The last term includes its $X_a$ component as well as the spectator components; no radius derivative is counted twice. The field $D_a^{\rm loc}\zeta_a$ need not be a separate scalar gradient. The Ward form is linear in the derivative field, so this causes no difficulty.

The estimate $|\nabla_y\sqrt{g_n}|\le2\sqrt n$ and $0<z_a<1$ on the transition give

$$
|D_a^{\rm loc}\theta_a|
\le\frac\pi2\left[
\frac{4\sqrt{n_a}}{s_{n_a}K_{n_a}\sigma_a^2\sqrt{g_{n_a}}}
+\frac5{s_{n_a}\sigma_a}
\right]\mathbf1_{\mathcal B_a}.
\tag{14}
$$

Here $3/(K_n\sigma_a^2)+2z_a\le5$. Also
$D_a^{\rm loc}\zeta_a=\sin(2\theta_a)D_a^{\rm loc}\theta_a$.
The second field in (13), denoted $D_a^{\rm rad}\zeta_a$, satisfies

$$
|D_a^{\rm rad}\zeta_a|
\le\frac{\pi}{\beta_{n_a}K_{n_a}\sigma_a^2\mathscr R}
 \mathbf1_{\mathcal B_a}.
\tag{15}
$$

## The full Hamiltonian Ward estimate

Suppress the charge index on $B_a$. The full form is

$$
R^{\rm tot}_a[u,v]=\frac i2\int\left[
(\nabla_{\rm int}u)^*\!\cdot\nabla_{\rm int}\zeta_a\,B_av
-u^*B_a\nabla_{\rm int}\zeta_a\!\cdot\nabla_{\rm int}v
\right].
\tag{16}
$$

On the compact physical core it is
$(i/2)\{[H_{\rm tot},\zeta_a],B_a\}$.
The center derivatives vanish because the mask is independent of those coordinates. This is the same first-derivative form as equation (6) of the [pinned family-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md), now with the entire interacting gradient.

For right Clifford multiplication $\Gamma_\alpha$, which is unitary and commutes with all left physical forms, the local contribution obeys

$$
\begin{split}
|R^{\rm loc}_a[u\Gamma_\alpha,u]|
&\le
\left(\int\sigma_a^{-1}|\nabla_{X_a}u|^2\right)^{1/2}
\left(\int\sigma_a\|B_aD_a^{\rm loc}\zeta_a\|^2|u|^2\right)^{1/2}\\
&\le\left[
\frac{2\pi\sqrt{3n_a\kappa_{n_a}}}
 {K_{n_a}s_{n_a}h_{n_a}^2}
+
\frac{\sqrt{150\pi^2\sqrt2\,\lambda_{n_a}}}
 {s_{n_a}h_{n_a}}
\right]\mathcal H_a[u]\\
&\le\frac{13}{16}\epsilon n_a\mathcal H_a[u].
\end{split}
\tag{17}
$$

For clarity, after multiplying the square of (14) by
$\sigma_aB_a^2$, the two observation terms are
$4\pi^2n_a/(K_{n_a}^2\sigma_ag_{n_a})$ and
$25\pi^2\sigma_a/4$. The first uses Hardy; the second uses
$\sigma_a\le\sqrt2\rho_a^2$ and (9). The first coefficient in the second line of (17) is at most $\epsilon n_a/2$, because

$$
K_n^2\ge
48\pi^2\epsilon^{-2}\kappa_nd_n^3n^{-2/3}.
$$

The second coefficient is exactly $5\epsilon n_a/16$, since
$150/1536=25/256$. This calculation uses the published, narrower value of $\lambda_n$, not a newly enlarged transition.

For the common-radius term, weighted Cauchy uses (11), rather than the child kinetic estimate:

$$
|R^{\rm rad}_a[u\Gamma_\alpha,u]|
\le
\left(\int\mathscr R^{-1}|\nabla_{\rm int}u|^2\right)^{1/2}
\left(\int\mathscr R\|B_aD_a^{\rm rad}\zeta_a\|^2|u|^2\right)^{1/2}.
\tag{18}
$$

Since $|X_a|^2\le s_{n_a}^2\sigma_a^2$, equations (9), (13) and $\mathscr R\ge1$ imply

$$
\begin{split}
\int\mathscr R\|B_aD_a^{\rm rad}\zeta_a\|^2|u|^2
&\le
\frac{\pi^2s_{n_a}^2}{2\beta_{n_a}^2K_{n_a}^2}
\int\mathbf1_{\mathcal B_a}|u|^2\\
&\le
\frac{4\pi^2s_{n_a}^2\lambda_{n_a}}
 {\beta_{n_a}^2K_{n_a}^2}\mathcal H_a[u].
\end{split}
$$

Hence

$$
\begin{split}
|R^{\rm rad}_a[u\Gamma_\alpha,u]|
&\le
\frac{4\pi s_{n_a}\sqrt{\lambda_{n_a}}}
 {\beta_{n_a}K_{n_a}}
\sqrt{\mathcal G_N[u]\mathcal H_a[u]}\\
&=
\frac{\epsilon^2n_a^{-6}}
 {256\beta_{n_a}\sqrt{1536}\,\pi\,2^{1/4}}
\sqrt{\mathcal G_N[u]\mathcal H_a[u]}\\
&\le\epsilon^2n_a^{-6}
\sqrt{\mathcal G_N[u]\mathcal H_a[u]}.
\end{split}
\tag{19}
$$

This proves the all-form statement

$$
\boxed{\displaystyle
|R^{\rm tot}_a[u\Gamma_\alpha,u]|
\le
\epsilon n_a\mathcal H_a[u]
+
\epsilon^2n_a^{-6}
\sqrt{\mathcal G_N[u]\mathcal H_a[u]}.
}
\tag{20}
$$

Both pieces are absolutely convergent. More generally the local bound is a constant times
$\sqrt{\mathcal H_a[u]\mathcal H_a[v]}$;
the radial bound is at most
$$
\frac{\epsilon^2n_a^{-6}}2
\left(\sqrt{\mathcal G_N[u]\mathcal H_a[v]}+
\sqrt{\mathcal H_a[u]\mathcal G_N[v]}\right).
$$
Thus (16) is a continuous sesquilinear form on the original total form domain. Compact physical approximation and locally Lipschitz multiplier approximation give its unique extension. No second derivative of the least inertia eigenvalue is required.

## Actual noncommuting hard columns and all-rank summation

The complete source remains

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\quad \|e_\alpha\|\le r_N,\qquad
q^2\in[A/(2N),B/(2N)].
\tag{21}
$$

The source is the entire canonical residual, with the existing
$r_N=O(N^{-13/4})$. Write

$$
A_0^2=\|\eta\|^2,\qquad
E_0=q_{H_{\rm tot}}[\eta]\le(qA_0+r_N)^2.
$$

Let $P_a=P_{n_a,\tau_a}$, $C_a=1-P_a$, $\tau_a=N^{-3}$, and retain the source's intrinsic radii $R_n\ge1$. Set

$$
d_a^{\rm Q}=\|Q_aP_a\|,\qquad
\mathcal B_d=\sum_\pi\|\eta_\pi\|^2\sum_a(d_a^{\rm Q})^2,\qquad
\mathcal E_{\rm hard}=\sum_{\pi,a}q_{H_a}[C_a\eta_\pi].
$$

The original [hard-current energy estimate](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) gives

$$
d_a^{\rm Q}\le C\sqrt{\tau_a}/R_{n_a},\quad
\|[T_\alpha,C_a]\|\le2d_a^{\rm Q},\quad
\mathcal B_d=O(N^{-2}),\quad
\mathcal E_{\rm hard}=O_{A,B}(N^{-1}).
\tag{22}
$$

The last bound uses the complete source, not a homogeneous child eigenvalue equation. In particular $C_a$ is not presumed to reduce $H_a$.

There are at most $N/2$ nontrivial children. From
$T_\alpha C_a=C_aT_\alpha+[T_\alpha,C_a]$,

$$
\begin{split}
\sum_{\pi,a}q_{H_{\rm tot}}[C_a\eta_\pi]
&\le NE_0+8\mathcal B_d,\\
\sum_{\pi,a}\|C_a\eta_\pi\|^2&\le(N/2)A_0^2.
\end{split}
\tag{23}
$$

Define the explicit totals

$$
\begin{split}
G_{\rm row}&=NE_0+8\mathcal B_d
 +(B_N+1)(N/2)A_0^2,\\
H_{\rm row}&=(2/3)\mathcal E_{\rm hard}
 +c_0(N/2)A_0^2.
\end{split}
\tag{24}
$$

They bound the sums of $\mathcal G_N[C_a\eta]$ and
$\mathcal H_a[C_a\eta]$, since $\alpha_n\le2/3$.
Also $n\alpha_n\le2$, $\sum_an_a\le N$, and $n^{-6}\le1/64$. Summing (20) gives

$$
\boxed{\displaystyle
\sum_{\pi,a}|R^{\rm tot}_a[C_a\eta_\pi\Gamma_\alpha,C_a\eta_\pi]|
\le
\epsilon(2\mathcal E_{\rm hard}+c_0NA_0^2)
+
\frac{\epsilon^2}{64}\sqrt{G_{\rm row}H_{\rm row}}.
}
\tag{25}
$$

Here $G_{\rm row}=O_{A,B}(N^{5/2})$ and
$H_{\rm row}=O_{A,B}(N)$. Equations (21)--(25) prove (1), at every nontrivial rank, without a threshold excluding small children or an upper position moment.

The result also applies to the actual hard columns
$C_a\eta^\Phi$, where $\eta^\Phi=\Phi\eta$ is the preceding jointly good coefficient. Its source norm and energy have the same orders, while $\mathcal B_d$ remains bounded by the original value. It applies separately to the observed joint-support rows $\Phi C_a\eta$: the previously proved product IMS bound gives total row energy $O(1)$, which is still sufficient for the two orders in (1). These two families are not identified.

## The full Ward identity and its hard-projection correction

On compact physical tests, $B_a$ commutes with the Hamiltonians of other children and the free centers. Therefore (5) becomes

$$
3\zeta_aM_a
=\frac12\{\zeta_a,Q_a\}
-i[H_{\rm tot},Y_a]+R^{\rm tot}_a,
\qquad Y_a=\zeta_aB_a.
\tag{26}
$$

The exact algebra is

$$
2[H_{\rm tot},\zeta_aB_a]
=\{\zeta_a,[H_{\rm tot},B_a]\}
 +\{[H_{\rm tot},\zeta_a],B_a\}.
$$

Thus the spectator part in (16) is genuinely required by (26); replacing it by only the $a$-coordinate gradient would omit a term.

There is a useful domain improvement, but it has a precise scope. Equation (9) gives

$$
\|Y_au\|^2
\le\lambda_{n_a}\left(
16n_a^{-2/3}q_{H_a}[u]
+C_{\rm M}n_a^{-7/3}\|u\|^2\right).
\tag{27}
$$

Hence $Y_a$ maps the original form domain continuously into $L^2$. The curvature in (26) is absolutely form-bounded because it is supported in $\mathcal B_a$; the charge anticommutator has its usual charge-form meaning; and (20) controls the full flux. Consequently the compact-core commutator in (26) has a unique continuous extension to the original charge graph. This is the weak commutator used here. It is not a claim that $Y_aD(T_\alpha)\subset D(T_\alpha)$, or a $C^1(Y_a)$ statement.

To insert the actual hard projection, use the original compact-response identities at equations (3)--(4) and (9) of the pinned soft-current theorem:

$$
\|H_aP_a\|\le C\tau_a/R_{n_a}^2,\qquad
\|B_aP_a\|\le CR_{n_a},\qquad
\operatorname{Ran}(H_aP_a)\subset
\{v:\operatorname{supp}_{X_a}v\subset\{|X_a|\le3R_{n_a}\}\}.
\tag{28}
$$

The support statement follows directly from
$H_aU_a=V_a^{1/2}(1-K_a)$, where $V_a$ is supported in the radius-$3R_{n_a}$ ball. It remains true after tensoring with arbitrary spectators.

Although $\zeta_a$ depends on other children, its absolute value is at most one and it commutes with $B_a$. Thus

$$
\begin{split}
\|Y_aP_a\|&\le\|B_aP_a\|\le CR_{n_a},\\
\|Y_aH_aP_a\|&\le
(3R_{n_a}/\sqrt2)\|H_aP_a\|,\\
P_aY_a&=(Y_aP_a)^*,\qquad
P_aH_aY_a=(Y_aH_aP_a)^*,\\
H_aP_aY_a&=(H_aP_a)(P_aY_a).
\end{split}
\tag{29}
$$

The equalities mean the indicated bounded extensions. Since
$[H_{\rm tot},C_a]=[H_a,C_a]$, all four terms in

$$
\mathcal F_a:=
[H_{\rm tot},C_a]Y_aC_a+
C_aY_a[H_{\rm tot},C_a]
\tag{30}
$$

are bounded by $CR_{n_a}\|H_aP_a\|$. This proves (2). In particular, there is no derivative of the spectator-dependent mask in this projection correction. At $\tau_a=0$, it vanishes exactly.

The compressed Ward identity is

$$
\boxed{\displaystyle
3C_a\zeta_aM_aC_a
=\frac12C_a\{\zeta_a,Q_a\}C_a
-i[H_{\rm tot},C_aY_aC_a]
+C_aR^{\rm tot}_aC_a+i\mathcal F_a.
}
\tag{31}
$$

It follows from
$$
C_a[H_{\rm tot},Y_a]C_a
=[H_{\rm tot},C_aY_aC_a]-\mathcal F_a.
$$
The equality is an identity of the continuous weak forms just described, obtained by the compact-core identity and bounded extensions (28)--(30). Where stronger domains allow the ordinary Hamiltonian commutator, it has the same value. The construction does not require the actual source $\eta$ to lie in $D(H_{\rm tot})$.

More explicitly, $H_aP_a$ is bounded and $P_aH_a=(H_aP_a)^*$ has its bounded extension, so $C_a$ preserves $D(H_{\rm tot})$. On that operator domain, (27) makes
$\langle H_{\rm tot}u,Y_av\rangle-\langle Y_au,H_{\rm tot}v\rangle$
well defined. Approximation by the original Hamiltonian operator core in its graph norm identifies this pairing with (26): Hamiltonian graph convergence also gives charge-graph convergence, and hence convergence after $Y_a$ by (27). Apply this to $C_au,C_av$, then use (30) to obtain (31). Finally the already proved form bounds extend the identity to $D(T_\alpha)$. Thus the argument does not assume that $C_a$ preserves compact support.

For completeness, all terms on the actual source have explicit budgets. The inequalities $\lambda_n\le\epsilon^2$, $\lambda_nc_0\le\epsilon^2$, $\alpha_n\le2/3$, and (9) give

$$
\begin{split}
\sum_{\pi,a}
 |\langle u_a\Gamma_\alpha,\zeta_aM_au_a\rangle|
&\le\epsilon^2
(32\mathcal E_{\rm hard}+2C_{\rm M}NA_0^2),\\
\sum_{\pi,a}\|\zeta_au_a\|^2
&\le\epsilon^2(6\mathcal E_{\rm hard}+8NA_0^2).
\end{split}
\tag{32}
$$

The curvature estimate also holds with every previous real scalar weight of absolute value at most one. The Ward assertion remains for $\zeta_a$ itself.

The weak symmetrized charge term obeys

$$
\sum_{\pi,a}
\left|\frac12\langle u_a\Gamma_\alpha,
\{\zeta_a,Q_a\}u_a\rangle\right|
\le
\epsilon\sqrt{\mathcal E_{\rm hard}
(6\mathcal E_{\rm hard}+8NA_0^2)}.
\tag{33}
$$

This uses the adjoint interpretation of the anticommutator and
$|\langle \zeta_au_a\Gamma_\alpha,Q_au_a\rangle|
\le\|\zeta_au_a\|\|Q_au_a\|$; it does not differentiate the residual.

Let $\mathfrak D_a$ denote the weak form
$-i[H_{\rm tot},C_aY_aC_a]$ in (31). Then

$$
\begin{split}
\sum_{\pi,a}|\mathfrak D_a[\eta_\pi\Gamma_\alpha,\eta_\pi]|
\le{}&
3\epsilon^2(32\mathcal E_{\rm hard}+2C_{\rm M}NA_0^2)\\
&+\epsilon\sqrt{\mathcal E_{\rm hard}
(6\mathcal E_{\rm hard}+8NA_0^2)}\\
&+\epsilon(2\mathcal E_{\rm hard}+c_0NA_0^2)
+\frac{\epsilon^2}{64}\sqrt{G_{\rm row}H_{\rm row}}\\
&+C\sum_\pi\|\eta_\pi\|^2
\sum_a\frac{\tau_a}{R_{n_a}}.
\end{split}
\tag{34}
$$

The last term is the retained noncommuting hard-projection contribution. With $\tau_a=N^{-3}$ and $R_{n_a}\ge1$,

$$
\sum_\pi\|\eta_\pi\|^2\sum_a\frac{\tau_a}{R_{n_a}}
\le\frac12N^{-2}A_0^2.
\tag{35}
$$

Consequently

$$
\boxed{\displaystyle
\frac{\sum_{\pi,a}|\mathfrak D_a[\eta_\pi\Gamma_\alpha,\eta_\pi]|}{q}
\le C_{A,B}\left[
\epsilon N^{3/2}+\epsilon^2N^{9/4}+N^{-3/2}\right].
}
\tag{36}
$$

For $\epsilon\le N^{-4}$, the full compressed weak Ward pairing is
$O_{A,B}(N^{-3/2})$ relative to $q$. No additional floor enlargement or loss of the original first-order source scale occurs.

## What is and is not closed

The preceding coupled gate had already transferred the $q/3+o(q)$ current to the jointly good coefficient and, separately, to the jointly supported observed hard rows. This note closes its omitted **total-Hamiltonian flux**: the spectator derivatives are paid by the exact common-radius vector field, the full weighted kinetic form, and the pre-existing tail estimate. It also gives the all-radius noncommuting compact-projection correction.

The original signed curvature remains the charge-graph extension proved in [physical-virial-domain.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-virial-domain.md) and used by [stopped-child-current.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md). Only the removed bad piece is newly represented by an absolutely integrable curvature pairing. No unproved absolute moment of the uncut current is introduced.

The estimate for the complementary mask $1-\zeta_a=\chi_a^2$ has the opposite Ward flux. A further arbitrary prior scalar weight $w_a$ would introduce derivatives of $w_a$; a full product mask multiplying an arbitrary primitive introduces other gap directions. Those different Ward forms are not claimed here. Nor is the continuous commutator form in (31) a bounded source-cancellation theorem for the unbounded primitive.

All geometric and operator estimates hold at each finite rank. The mass-window conclusions are conditional consequences of the accepted canonical exact-witness reduction, with all actual $P_a,C_a$, center charges, label measures and original residual terms retained. They do not settle the remaining good-inertia current or the finite-mass point-spectrum question.

## Reproducible checks

The companion exact certificate checks the radial partition identity, positive polynomial inequality behind (12), normalization and local-flux constants, rank exponents in (19), noncommutative Ward compression algebra, finite rank stress tests, and the final mass-window exponents. Every reported check executes an assertion. The universal analytic conclusions follow from the arguments above; the certificate does not substitute finite tests for Hardy, form closure or the source theorems.

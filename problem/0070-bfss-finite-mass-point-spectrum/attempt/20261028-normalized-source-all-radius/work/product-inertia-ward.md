# A common-width product inertia gate and its full Ward identity

## Result and scope

The whole product mask can be inserted into the total-curvature Hamiltonian Ward identity. The required change is to make every logarithmic width depend on the **same total physical radius**. This radius includes the free centers in canonical kinetic coordinates. The gap derivatives then have the Hardy weight already proved for each child, even when the primitive belongs to a different child or to a center.

Write $F=\Phi^2$ for the complete good product mask constructed below. For the actual source and the genuine unweighted total curvature, its full Ward flux satisfies

$$
\frac{|R_{F,B_{\rm all}}[\eta\Gamma_\alpha,\eta]|}{q}
\le C_{A,B}\epsilon N^{7/4}.
\tag{1}
$$

For the actual noncommuting hard columns, include the center primitive and retain every projection in its original order:

$$
Y_F^{\rm hard}
=F B_c+\sum_a C_aF B_aC_a.
\tag{2}
$$

Its complete Ward flux, including every cross-gap direction, obeys

$$
\frac{|R_{F,B_c}[\eta\Gamma_\alpha,\eta]|
+\sum_{\pi,a}|R_{F,B_a}[C_a\eta_\pi\Gamma_\alpha,C_a\eta_\pi]|}{q}
\le C_{A,B}\epsilon N^{11/4}.
\tag{3}
$$

Thus $\epsilon\le N^{-4}$ gives relative errors $O(N^{-9/4})$ in (1) and $O(N^{-5/4})$ in (3). The gate preserves the earlier radius-weighted current approximation, first-order source budget and all-rank compact-projection correction.

The actual source gives the following usable identity:

$$
\boxed{\displaystyle
3\mathfrak J_F^{\rm hard}
=q\|\eta\|^2+
\mathfrak D_F^{\rm hard}[\eta\Gamma_\alpha,\eta]
+\mathcal E_F,
}
\qquad
\mathfrak D_F^{\rm hard}
:=-i[H_{\rm tot},Y_F^{\rm hard}]_{\rm weak},
\tag{4}
$$

where all terms in $\mathcal E_F$ are explicitly bounded in (34). With the original source floor and $\epsilon\le N^{-4}$, $\mathcal E_F=o(q)$.

**The weak Hamiltonian commutator in (4) remains present.** The good primitive is unbounded, and this construction does not turn it into a bounded source test. Its charge-graph extension is a weak form, not a proof that $Y_F^{\rm hard}\eta$ belongs to $L^2$ or that the commutator vanishes. The bad primitive has a stronger, tail-supported domain property; these two assertions are distinguished below.

The theorem concerns the actual unweighted graded sum of child curvatures in the pinned canonical source. No $1/n_a$ weight, unrelated prior scalar weight or different leading-current normalization is silently inserted. The product mask itself is the only new current weight.

## Canonical coordinates, the total primitive and inherited inputs

On a terminal pattern choose orthonormal coordinates for the constant canonical kinetic metric. Keep the physical child coordinates $X_a$ and denote the remaining normalized free-center translation coordinates by $Z$. If the centers were initially written with reduced masses, the fixed linear change to $Z$ includes the corresponding square roots of those masses. Thus

$$
T_\alpha=Q_{c,\alpha}+\sum_aQ_{a,\alpha},\qquad
H_{\rm tot}=T_\alpha^2
=-\frac12\Delta_{Z,X}+V_{\rm bos}+F_{\rm Yuk},
\tag{5}
$$

with $V_{\rm bos}=\sum_aV_{{\rm bos},a}\ge0$ and no center Yukawa term. These are the ordinary graded center and child charges in [the pinned soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md), equations (16)--(19), and [the canonical stopped-current decomposition](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md), equations (2)--(5).

The coordinate normalization changes neither the canonical source nor its norm. It is made pattern by pattern and acts unitarily on the original direct sum and continuous-label measure. It is not a restriction of the center Clifford fiber.

Set

$$
\mathscr R^2=1+|Z|^2+\sum_a|X_a|^2,\qquad
B_{\rm all}=i[T_\alpha,(\mathscr R^2-1)/2]
=B_c+\sum_aB_a.
$$

The kinetic Clifford symbol and graded orthogonality give

$$
B_{\rm all}^2=\frac{\mathscr R^2-1}{2}I,\qquad
B_c^2=\frac{|Z|^2}{2}I,\qquad
B_a^2=\frac{|X_a|^2}{2}I.
\tag{6}
$$

Since centers have zero curvature, the original differential identity is

$$
3M_{\rm tot}=T_\alpha-i[H_{\rm tot},B_{\rm all}],
\qquad M_{\rm tot}=\sum_aM_a.
\tag{7}
$$

All sums are over $n_a\ge2$, with $\sum_an_a\le N$; rank-one children have zero internal curvature. If a pattern has no nontrivial child, the product mask below is one and its added flux is zero.

Use the unchanged native normalization

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
s_n^2=d_nn^{-1/3},\quad
\alpha_n=\frac2{d_nn^{1/3}},\quad
X_a=s_{n_a}y_a,\quad L_n=\alpha_nH_n.
$$

Write $\rho_n=\max(1,|y|)$, $\sigma_n=\sqrt{1+|y|^2}$ and
$\beta_n=8(n-1)/(9n-8)$. The [preceding full-Ward attempt](https://github.com/TheorySwampland/research-atlas-cache/tree/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs) retains, for every $n\ge2$,

$$
\begin{split}
\rho_n^2\mathbf1_{\{g_n<t\Gamma_n\}}
&\preceq t^{\beta_n}(8L_n+\widetilde\delta_nI),\\
\Gamma_n&=2^{-14}n^{-9/4}\rho_n^{-3},\qquad
\widetilde\delta_n=2^{46-41n}+c_\chi d_n^{-2},\\
c_\chi&=\frac{2\pi^2}{(\log2)^2},\qquad
C_{\rm M}=1+\frac43c_\chi,\\
\int\frac{|u|^2}{\sigma_ng_n}
&\le\kappa_nh_n^{-2}\mathcal H_n[u],\qquad
\kappa_n\le2^{14}n^8,\\
\mathcal H_n[u]&=q_{L_n}[u]+c_0\|u\|^2,\qquad
c_0=8\sqrt2+\frac1{18}.
\end{split}
\tag{8}
$$

Here $g_n$ is the full traceless inertia gap. The bounds
$4/5\le\beta_n<8/9$, $\widetilde\delta_n<16$, $c_0<13$,
$s_n\ge1$, $d_n\ge3n^2/4$ and
$s_n^2\widetilde\delta_n\le C_{\rm M}n^{-7/3}$ will be used.
All inequalities tensor with arbitrary spectator Hilbert spaces.

The physical Yukawa bound is
$\|F_n(X)\|\le4\sqrt{2n(n^2-1)}|X|$. It gives, with the full radius above,

$$
\|F_{\rm Yuk}\|\le B_N\mathscr R,\qquad
B_N=4\sqrt2\,N^{3/2}.
$$

The same two-function scalar IMS argument as in the preceding note, now including the free-center derivatives, proves

$$
\boxed{\displaystyle
\int\mathscr R^{-1}|\nabla_{Z,X}u|^2
\le4\mathcal G_N[u],\qquad
\mathcal G_N[u]=q_{H_{\rm tot}}[u]+(B_N+1)\|u\|^2.
}
\tag{9}
$$

For completeness, use $m=\mathscr R^{-1/2}$ and
$\widetilde m=\sqrt{1-\mathscr R^{-1}}$. Their squared derivative sum is
$(\mathscr R+1)/(4\mathscr R^4)\le1/2$; the physical IMS debit is at most $\|u\|^2/4$. Nonnegativity of the complementary physical form and
$\mathscr Rm^2=1$ control the Yukawa term. Finally
$\|m\nabla u\|^2\le2\|\nabla(mu)\|^2+2\|u\nabla m\|^2$
gives (9). No center position moment is introduced.

## The common-width gate

For $0<\epsilon\le1$, retain the same polynomial parameters

$$
\lambda_n=\frac{\epsilon^2n^2s_n^2h_n^2}{1536\pi^2\sqrt2},
\qquad
t_n=\lambda_n^{1/\beta_n},\qquad
K_n=2^{10}\pi\epsilon^{-1}n^{20/3}.
\tag{10}
$$

Use the full radius also in the outer threshold:

$$
\Omega_a=t_{n_a}2^{-14}n_a^{-9/4}
\sigma_a^{-3}\mathscr R^{-2/\beta_{n_a}}.
$$

The new logarithmic width is $K_{n_a}\mathscr R^2$:

$$
\begin{split}
z_a&=\frac{\log(\Omega_a/g_{n_a})}{K_{n_a}\mathscr R^2},\\
\theta_a&=\frac\pi2\min\{1,\max\{0,z_a\}\},\\
\chi_a&=\cos\theta_a,\qquad
\Phi=\prod_a\chi_a,\qquad F=\Phi^2,\qquad Z_F=1-F.
\end{split}
\tag{11}
$$

Set $\theta_a=\pi/2$ on $g_{n_a}=0$. The inner boundary is now

$$
\omega_a=\Omega_a\exp(-K_{n_a}\mathscr R^2).
\tag{12}
$$

The masks are locally Lipschitz and gauge invariant. On each compact coordinate set they are constant near the reducible locus. The product vanishes if any $g_{n_a}\le\omega_a$ and is one if every $g_{n_a}\ge\Omega_a$. Its inner threshold is explicitly smaller than that of a gate with width $K_{n_a}\sigma_a^2$.

Let $\mathcal B_a=\{g_{n_a}<\Omega_a\}$. Fix all variables other than $X_a$, including $Z$, and put

$$
\mathscr R_{-a}^2=1+|Z|^2+\sum_{b\ne a}|X_b|^2.
$$

The fiberwise tail in (8), with parameter
$t_{n_a}\mathscr R_{-a}^{-2/\beta_{n_a}}$, gives exactly the previous estimates:

$$
\begin{split}
\int\rho_a^2\mathbf1_{\mathcal B_a}|u|^2
&\le8\lambda_{n_a}\mathcal H_a[u],\\
\int\mathscr R^2\mathbf1_{\mathcal B_a}|u|^2
&\le\lambda_{n_a}\left(
32n_a^{-2/3}q_{H_a}[u]
+2C_{\rm M}n_a^{-7/3}\|u\|^2\right).
\end{split}
\tag{13}
$$

The proof only uses
$\mathscr R^2\le2s_{n_a}^2\mathscr R_{-a}^2\rho_a^2$.
The other coordinates are parameters for this application, so a free-center moment is unnecessary.

In particular, since $Z_F\le\sum_a\mathbf1_{\mathcal B_a}$,

$$
\boxed{\displaystyle
\int\mathscr R^2 Z_F|u|^2
\le W_\epsilon[u]
:=\epsilon^2\left(
32q_{H_{\rm tot}}[u]+2C_{\rm M}N\|u\|^2\right).
}
\tag{14}
$$

This is the same radius-weighted approximation needed for current transfer.

## A product derivative inequality without a child-count loss

For any finite number of angles, not necessarily functions of disjoint coordinates, let $x_a=\cos^2\theta_a$. Then

$$
F=\prod_ax_a,\qquad
\sum_a|\partial_{\theta_a}F|^2
=4F\sum_a(1-x_a)\prod_{b\ne a}x_b
\le4F(1-F)\le1.
\tag{15}
$$

The middle sum is the probability of exactly one failure in the elementary product expansion; algebraically it is a sub-sum of
$1-\prod_ax_a$ with all coefficients nonnegative. Thus this is a universal finite-product identity, not a fixed-child-count check. The formula remains valid when some $x_a$ are zero by polynomial continuity.

The chain rule and Cauchy give the pointwise inequality

$$
\boxed{\displaystyle
|\nabla F|^2\le
4F(1-F)\sum_a|\nabla\theta_a|^2
\le\sum_a|\nabla\theta_a|^2.
}
\tag{16}
$$

For the source multiplier $\Phi$, the full tensor sine/cosine partition gives
$|\nabla\Phi|^2\le\sum_a|\nabla\theta_a|^2$ and

$$
\sum_{\boldsymbol e}
\left|\nabla\prod_af_{a,e_a}\right|^2
=\sum_a|\nabla\theta_a|^2,\qquad
f_{a,0}=\cos\theta_a,\quad f_{a,1}=\sin\theta_a.
\tag{17}
$$

All cross terms cancel because
$\sum_{e_a}f_{a,e_a}\nabla f_{a,e_a}=0$.
These statements apply to the common-coordinate dependence in (11).

## Paying every cross-gap direction

On the transition $0<z_a<1$, differentiation of (11) gives the exact vector field

$$
\nabla\theta_a
=-\frac\pi2\left[
\frac{\nabla\log g_{n_a}}{K_{n_a}\mathscr R^2}
+\frac{3\nabla\log\sigma_a}{K_{n_a}\mathscr R^2}
+\left(\frac2{\beta_{n_a}K_{n_a}\mathscr R^2}+2z_a\right)
\nabla\log\mathscr R
\right].
\tag{18}
$$

The first two derivatives act only in $X_a$. The third acts in all center and child coordinates. Unlike a width $K_{n_a}\sigma_a^2$, the new denominator does not contribute a term $2z_a\nabla\log\sigma_a$. This is the reason a primitive from another child is now affordable.

Use

$$
|\nabla_X\log g_n|\le\frac{4\sqrt n}{s_n\sqrt{g_n}},
\qquad
|\nabla_X\log\sigma_n|\le\frac1{s_n\sigma_n},
\qquad
|\nabla\log\mathscr R|\le\mathscr R^{-1}.
$$

Also $K_n\ge2/\beta_n$, so the coefficient of
$\nabla\log\mathscr R$ in (18) is at most three.
Applying the square-of-three-terms inequality and (6) yields

$$
\begin{split}
J_a[u]&:=
\int\mathscr R\|B_{\rm all}\nabla\theta_a\|^2|u|^2\\
&\le
\frac{6\pi^2n_a}{s_{n_a}^2K_{n_a}^2}
\int\frac{|u|^2}{\mathscr Rg_{n_a}}
+\frac{27\pi^2}{8s_{n_a}^2K_{n_a}^2}
\int\mathbf1_{\mathcal B_a}|u|^2
+\frac{27\pi^2}{8}
\int\mathscr R\mathbf1_{\mathcal B_a}|u|^2.
\end{split}
\tag{19}
$$

The crucial first weight satisfies
$1/(\mathscr Rg_{n_a})\le1/(\sigma_ag_{n_a})$ because
$s_{n_a}\ge1$ and $\mathscr R\ge\sigma_a$.
There is no remaining spectator-radius factor multiplying the inverse gap.
Use Hardy for that term and (13) for the last two. Direct substitution of (10) gives

$$
\begin{split}
J_a[u]\le{}&
\frac{\epsilon^2}{8}n_a^{-2}\mathcal H_a[u]\\
&+\frac{3\epsilon^2}{32\sqrt2}n_a^{-1}q_{H_a}[u]
+\frac{3C_{\rm M}\epsilon^2}{512\sqrt2}
n_a^{-8/3}\|u\|^2\\
\le{}&
\epsilon^2\left(
n_a^{-1}q_{H_a}[u]
+C_{\rm W}n_a^{-2}\|u\|^2\right),
\qquad C_{\rm W}=c_0+C_{\rm M}.
\end{split}
\tag{20}
$$

Here the first Hardy coefficient is at most
$(3/32)\epsilon^2n_a^{-2}$ and the second observation coefficient is at most
$(1/32)\epsilon^2n_a^{-2}$, both multiplying $\mathcal H_a$.
These follow from $\kappa_n\le2^{14}n^8$, $d_n\le n^2$,
$d_n\ge3n^2/4$ and
$\lambda_n\le\epsilon^2n^{-1/3}/(1152\pi^2\sqrt2)$.
Thus every constant in (20) is rank uniform.

Define

$$
\mathcal K_N[u]=q_{H_{\rm tot}}[u]+C_{\rm W}N\|u\|^2.
$$

Summing (20), using (16), $n_a^{-1}\le1$ and
$\sum_an_a^{-2}\le N/8$, gives

$$
\int\mathscr R\|B_{\rm all}\nabla F\|^2|u|^2
\le\epsilon^2\mathcal K_N[u].
\tag{21}
$$

The same estimate holds with $B_{\rm all}$ replaced by any one $B_a$ or by $B_c$, since their squared pointwise norms are smaller.

## Source and current approximation are retained

The same calculation before multiplication by $\mathscr R B_{\rm all}^2$ gives

$$
\frac12\int|\nabla\theta_a|^2|u|^2
\le\epsilon^2\left(
\frac18n_a^{-2}+\frac1{32}n_a^{-1/3}\right)\mathcal H_a[u]
\le\frac{\epsilon^2}{16}\mathcal H_a[u].
\tag{22}
$$

Consequently the tensor partition (17), original physical nonnegativity, and the scalar charge symbol give

$$
\begin{split}
\|[T_\alpha,\Phi]u\|^2
&\le\epsilon^2(q_{H_{\rm tot}}[u]+N\|u\|^2),\\
q_{H_{\rm tot}}[\Phi u]
&\le(1+\epsilon^2)q_{H_{\rm tot}}[u]
+\epsilon^2N\|u\|^2.
\end{split}
\tag{23}
$$

Local Lipschitz approximation and form closure justify these statements on the original charge domain. The full product does not require commutation with $P_a$.

For the actual source

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
A_0^2=\|\eta\|^2\le1,\quad \|e_\alpha\|\le r_N,\qquad
q^2\in[A/(2N),B/(2N)],
$$

the product coefficient obeys

$$
T_\alpha(\Phi\eta)=q(\Phi\eta)\Gamma_\alpha+
\Phi e_\alpha+[T_\alpha,\Phi]\eta,\qquad
\|\Phi e_\alpha+[T_\alpha,\Phi]\eta\|
\le r_N+\epsilon(E_0+NA_0^2)^{1/2},
\tag{24}
$$

where $E_0=\|T_\alpha\eta\|^2\le(qA_0+r_N)^2$.
With $\epsilon\le N^{-4}$, the new error is $O(N^{-7/2})$ and stays below the inherited $r_N=O(N^{-13/4})$ scale.

Equation (14) is exactly the input used in the preceding bounded compact-soft comparison. Therefore the same choice
$\epsilon=N^{-4}/(1+\mathfrak S_N+\mathfrak D_N)$ retains the actual hard current on the single modified coefficient $C_a\Phi\eta$ with the previous relative $O(N^{-3})$ loss. The observed jointly supported hard rows $\Phi C_a\eta$ retain the previous fully explicit relative $O(N^{-11/2})$ current loss with $\epsilon=N^{-4}$. The two orderings remain distinct. This paragraph uses only the already proved current-transfer argument with (14), (23); it does not identify them.

## The full product Ward form

For $B=B_{\rm all}$, $B_a$ or $B_c$, define

$$
R_{F,B}[u,v]=\frac i2\int\left[
(\nabla u)^*\!\cdot\nabla F\,Bv
-u^*B\nabla F\!\cdot\nabla v
\right],
\tag{25}
$$

where $\nabla$ includes the normalized centers and every interacting child.
Equations (9), (21) and weighted Cauchy prove

$$
\boxed{\displaystyle
|R_{F,B}[u\Gamma_\alpha,u]|
\le2\epsilon\sqrt{\mathcal G_N[u]\mathcal K_N[u]}.
}
\tag{26}
$$

This is an absolutely convergent form. Polarization of the same weighted Cauchy estimate gives its continuous extension on the original charge graph. It is the actual full derivative of the complete product, not a sum of independent-child Ward assertions.

On the compact physical core,

$$
3F M_{\rm tot}
=\frac12\{F,T_\alpha\}
-i[H_{\rm tot},F B_{\rm all}]+R_{F,B_{\rm all}}.
\tag{27}
$$

The signed curvature term means
$M_{\rm tot}[\Phi u,\Phi v]$ on the charge graph. This is well defined by (23) and the original signed-curvature theorem. It need not be an absolutely convergent integral on the retained good region.

In particular, the complete source makes the charge term explicit:

$$
3M_{\rm tot}[\Phi\eta\Gamma_\alpha,\Phi\eta]
=q\|\Phi\eta\|^2+
\operatorname{Re}\langle F\eta\Gamma_\alpha,e_\alpha\rangle
-i[H_{\rm tot},F B_{\rm all}]_{\rm weak}
[\eta\Gamma_\alpha,\eta]
+R_{F,B_{\rm all}}[\eta\Gamma_\alpha,\eta].
\tag{28}
$$

The residual pairing is bounded by $A_0r_N$. Since
$\mathcal G_N[\eta]=O(N^{3/2})$ and
$\mathcal K_N[\eta]=O(N)$, equation (26) proves (1).

## Actual hard columns, the center term and all source errors

Retain $P_a=P_{n_a,\tau_a}$, $C_a=1-P_a$,
$\tau_a=N^{-3}$ and the original intrinsic $R_{n_a}\ge1$.
Set $u_a=C_a\eta$ and

$$
\begin{split}
d_a&=\|Q_aP_a\|\le C\sqrt{\tau_a}/R_{n_a},\\
\mathcal B_d&=\sum_\pi\|\eta_\pi\|^2\sum_ad_a^2=O(N^{-2}),\\
E_{\rm h}&=\sum_{\pi,a}\|Q_au_a\|^2=O(N^{-1}),\\
E_{\rm c}&=\|Q_c\eta\|^2\le E_0.
\end{split}
$$

The complete-source proof of the hard-energy bound is equation (8) of
[the pinned hard-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). In particular, it retains the full $e_\alpha$ and does not replace $u_a$ by a homogeneous child eigenvector.

For the enlarged row containing $u_0=\eta$ for the centers and $u_a=C_a\eta$ for each child, define

$$
\begin{split}
A_*^2&=A_0^2+\sum_{\pi,a}\|u_a\|^2
\le(1+N/2)A_0^2,\\
E_*&=E_0+\sum_{\pi,a}q_{H_{\rm tot}}[u_a]
\le(N+1)E_0+8\mathcal B_d,\\
G_*&=E_*+(B_N+1)A_*^2,\qquad
K_*=E_*+C_{\rm W}NA_*^2,\\
L_*&=\epsilon^2(32E_*+2C_{\rm M}NA_*^2).
\end{split}
\tag{29}
$$

The energy inequality uses the actual
$[T_\alpha,C_a]$ bound $2d_a$; it does not commute a projection with its Hamiltonian. Summing (26) by Cauchy gives

$$
|R_{F,B_c}[\eta\Gamma_\alpha,\eta]|
+\sum_{\pi,a}|R_{F,B_a}[u_a\Gamma_\alpha,u_a]|
\le2\epsilon\sqrt{G_*K_*}.
\tag{30}
$$

Here $G_*=O(N^{5/2})$ and $K_*=O(N^2)$, proving (3).

Let

$$
\begin{split}
\mathfrak J_F^{\rm hard}
&=\operatorname{Re}\sum_{\pi,a}
M_a[\Phi u_a\Gamma_\alpha,\Phi u_a],\\
S_F^{\rm hard}
&=\frac12\operatorname{Re}
\langle\eta\Gamma_\alpha,\{F,Q_c\}\eta\rangle
+\frac12\operatorname{Re}\sum_{\pi,a}
\langle u_a\Gamma_\alpha,\{F,Q_a\}u_a\rangle.
\end{split}
$$

The identity
$\frac12\{F,Q_b\}=\Phi Q_b\Phi$ holds on the physical core for every child or center charge, and extends as a form. No projection is moved through $\Phi$.

The soft charge operators
$\mathcal T_{P_a}(Q_a)=P_aQ_a+Q_aP_a-P_aQ_aP_a$
are bounded self-adjoint odd operators, with norm at most $3d_a$.
Their distinct graded embeddings anticommute, so their sum has norm at most
$3(\sum_ad_a^2)^{1/2}$ on each pattern.
Also $Z_F^2\le Z_F$ and (14) imply

$$
\|Z_F\eta\|^2+\sum_{\pi,a}\|Z_Fu_a\|^2\le L_*.
$$

The full source and a single Cauchy estimate therefore give

$$
\boxed{\displaystyle
|S_F^{\rm hard}-qA_0^2|
\le A_0r_N+3A_0\sqrt{\mathcal B_d}
+\sqrt{E_{\rm c}+E_{\rm h}}\sqrt{L_*}.
}
\tag{31}
$$

This is an actual source calculation. The soft charge correction is not dropped, and its graded square-sum does not produce a number-of-children loss.

For the Hamiltonian correction, the actual compact response gives

$$
\|H_aP_a\|\le C\tau_a/R_{n_a}^2,\qquad
\|B_aP_a\|\le CR_{n_a},\qquad
\operatorname{supp}_{X_a}(H_aP_av)\subset\{|X_a|\le3R_{n_a}\}.
$$

Consequently, for this bounded scalar $F$ even though it depends on all coordinates,

$$
\begin{split}
\mathcal F_a(F)&=
[H_{\rm tot},C_a]F B_aC_a+
C_aF B_a[H_{\rm tot},C_a],\\
\|\mathcal F_a(F)\|&\le C\tau_a/R_{n_a}.
\end{split}
\tag{32}
$$

This is the same all-radius bounded extension proved in the preceding full-Ward note. Its proof uses $[H_{\rm tot},C_a]=[H_a,C_a]$, the compact support of $H_aP_a$, and adjoints of $F B_aP_a$ and $F B_aH_aP_a$. No derivative of $F$ enters this correction.

Summing the exact child identities and the zero-curvature center identity gives

$$
\begin{split}
3\sum_a C_aF M_aC_a
={}&\frac12\{F,Q_c\}
+\frac12\sum_aC_a\{F,Q_a\}C_a
-i[H_{\rm tot},Y_F^{\rm hard}]_{\rm weak}\\
&+R_{F,B_c}+\sum_aC_aR_{F,B_a}C_a
+i\sum_a\mathcal F_a(F).
\end{split}
\tag{33}
$$

The sign of the last term is positive:
$C[H,Y]C=[H,CYC]-[H,C]YC-CY[H,C]$.
Equations (30)--(33) prove (4), with

$$
\boxed{\displaystyle
|\mathcal E_F|
\le A_0r_N+3A_0\sqrt{\mathcal B_d}
+\sqrt{E_{\rm c}+E_{\rm h}}\sqrt{L_*}
+2\epsilon\sqrt{G_*K_*}
+C\sum_\pi\|\eta_\pi\|^2\sum_a\frac{\tau_a}{R_{n_a}}.
}
\tag{34}
$$

The last sum is at most $\frac12N^{-2}A_0^2$. In the original mass window,

$$
\frac{|\mathcal E_F|}{q}
\le C_{A,B}\left(
\frac{r_N}{q}+N^{-1/2}
+\epsilon N+\epsilon N^{11/4}+N^{-3/2}\right)
=o(1)
\tag{35}
$$

for $\epsilon\le N^{-4}$ and the unchanged $r_N=O(N^{-13/4})$.
The $N^{-1/2}$ term is the explicitly retained soft-charge width; it is not confused with the smaller Hamiltonian projection correction.

The current on the observed hard rows has its earlier direct bound

$$
|\mathfrak J_F^{\rm hard}-\mathfrak J_1^{\rm hard}|
\le \sum_{\pi,a}W_\epsilon[u_a]\le L_*.
\tag{36}
$$

Thus any inherited unweighted $q/3+o(q)$ hard pairing retains that value on $\Phi C_a\eta$. Equation (4) keeps the factor $A_0^2$ exact. For the actual full forest coefficient, the companion [norm-capture theorem](norm-capture.md), particularly its original all-form input (6), establishes $A_0^2=1+o(1)$ at the retained floor. Combining that established capture with (4) and the inherited leading current gives
$\mathfrak D_F^{\rm hard}[\eta\Gamma_\alpha,\eta]=o(q)$.
If one does not insert the capture estimate, the exact information remains
$\mathfrak D_F^{\rm hard}=q(1-A_0^2)+o(q)$.
The small commutator pairing here is inferred using the already known leading current and capture. It is not an independent source-cancellation theorem and does not justify setting the weak commutator to zero before the current identity is used.

## Domain distinctions and the remaining dynamical term

The form definition is essential. In general,

$$
u\in D(T_\alpha)\quad\not\Longrightarrow\quad
B_{\rm all}u\in L^2.
$$

The retained good primitive $F B_{\rm all}$ and its hard analogue in (2) therefore are not asserted to map the charge domain into $L^2$.

The removed primitive has a different property. By (6), (14) and
$Z_F^2\le Z_F$,

$$
\boxed{\displaystyle
\|Z_F B_{\rm all}u\|^2
\le\frac12W_\epsilon[u].
}
\tag{37}
$$

The same holds for $Z_FB_a$ and $Z_FB_c$. These bad multipliers do map the original form domain continuously into $L^2$. This is a tail-supported statement, not a position moment for the source.

On the physical compact core, (27) and (33) are differential identities. The signed-curvature theorem makes their unweighted curvature forms charge-graph continuous. Multiplication by $\Phi$ preserves that graph by (23), and the complete product flux is continuous by (26). Hence their good-primitive commutators have unique continuous **weak-form extensions**.

One can also organize the extension as baseline minus bad part. The unweighted hard primitive is

$$
B_c+\sum_aC_aB_aC_a
=B_{\rm all}-\sum_a\mathcal T_{P_a}(B_a).
$$

The second term is the bounded original compact-soft primitive, with its established charge-graph regularity. Subtracting
$Z_FB_c+\sum_aC_aZ_FB_aC_a$ gives (2). The bad terms have (37); each $C_a$ preserves the charge domain by the actual bounded commutator estimate. On $D(H_{\rm tot})$, the associated bad Hamiltonian pairings can be identified through the original operator-core approximation, as in the preceding full-Ward proof. The baseline and good terms retain their signed weak-form meaning. This decomposition does not upgrade $Y_F^{\rm hard}u$ to an $L^2$ vector.

In particular, the proof does not establish boundedness of
$\{T_\alpha,Y_F^{\rm hard}\}$, a $C^1(Y_F^{\rm hard})$ generator theorem, or a valid residual pairing with that unbounded anticommutator. Those are precisely the additional assertions that would be needed for an independent source cancellation of the commutator in (4). A Hamiltonian graph regularization alone does not supply an unproved upper position moment.

The new theorem closes the whole product's geometric Ward flux and all compact-projection terms while preserving the earlier source and current approximations. It leaves the honest weak Hamiltonian dynamical term explicit. It supplies neither a sign for the retained curvature nor an exclusion or construction of finite-mass positive point states.

## Verification

Only necessary universal symbolic checks accompany this note: the common-width normalization coefficients, the finite-product derivative identity by algebraic induction, the noncommutative Ward compression signs, and the mass-window exponents. There is no rank sweep, numerical example or sampled configuration. The general form and source statements are proved above, using the pinned physical operators and previously established Hardy and tail inequalities.

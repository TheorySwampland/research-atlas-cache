# A cubic logarithmic regularizer for the physical curvature column

## Result and relation to the existing threshold theorems

At every fixed physical child rank, the original signed curvature admits a stronger inverse-input estimate than the published square with regularizer $e^2$. The regularizer can be reduced to

$$
\rho(e)=e^3\log(2/e).
$$

For $P_n(e)=\mathbf1_{[0,e]}(H_n)$ and
$B_{n,\alpha}(e)=P_n(e)M_{n,\alpha}P_n(e)$, there is a fixed-rank modulus
$\widetilde\eta_n(e)\to0$, uniform over the sixteen physical charges, such that

$$
\boxed{\displaystyle
\|B_{n,\alpha}(e)(H_n+\rho(e))^{-1/2}P_n(e)\|
\le\widetilde\eta_n(e),\qquad
B_{n,\alpha}(e)^2
\le\widetilde\eta_n(e)^2(H_n+\rho(e))
}
\tag{1}
$$

on the whole low spectral interval, including the entire zero kernel.

The source already proves $o(\sqrt e)$ compression at every fixed rank, the square with $H_n+e^2$, and removal of every fixed bounded-rank leaf set from the actual massive current. Those are **inputs**, not new claims of this note. The improvement in (1) is the smaller energy regularizer and hence the stronger ordered column and norm-count debit. A separate [hard-current dynamics note](hard-current-dynamics.md) uses the same exact normal form to expose a bounded-current temporal and actual-source interface.

No rank-uniform modulus is established. The new result does not turn a canonical quasimode into a point state and does not decide the increasing-rank positive-point problem.

## Precise source inputs

All source-repository citations are pinned to
[104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum).

The general signed form is the charge-graph extension in
[physical-charge-form-envelope.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-charge-form-envelope.md). The stronger input used here is the exact fixed-rank normal form from
[rank-four-regularized-square.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-four-regularized-square.md), equations (19)--(25):

$$
M_\alpha=i[Q_\alpha,D_\alpha]+R_\alpha,\qquad
D_\alpha=A_\alpha+\{Q_\alpha,J_\alpha\}+S_\alpha.
\tag{2}
$$

The rank is fixed in this section. Here $D_\alpha,A_\alpha$ are bounded self-adjoint even operators, $J_\alpha$ is bounded self-adjoint and odd, and $S_\alpha$ is a self-adjoint charge-graph form; its Hilbert-space boundedness is not assumed. The signed remainder obeys
$R_\alpha=P_+R_\alpha P_+$, where
$P_+=I-P_0$ and $P_0=\mathbf1_{\{0\}}(H)$ is the whole zero kernel.

For $a_u=\|H^{1/2}u\|$ and $n_u=\|u\|$, the source proves

$$
\begin{split}
|A_\alpha[u,v]|
&\le C_n\left(
a_u(a_vn_v)^{1/2}+(a_un_u)^{1/2}a_v\right),\\
|\langle u,J_\alpha u\rangle|&\le C_n a_un_u,\\
|S_\alpha[u,v]|&\le C_n(a_u+n_u)a_v,\\
|R_\alpha[u,v]|&\le
(\delta n_u+C_{n,\delta}a_u)a_v
\quad\text{for every }\delta>0,
\end{split}
\tag{3}
$$

and the adjoint bounds. Constants are uniform over the finite charge labels. These statements retain the original recursive physical maps, finite ground repairs, complete mixed connection and source; no new threshold model is substituted for them.

Define the remainder modulus

$$
\vartheta_n(e)
=\inf_{0<\delta\le1}
\left(\delta+C_{n,\delta}\sqrt e\right).
\tag{4}
$$

It tends to zero as $e\downarrow0$. The ordered positive-input consequence of (3) is

$$
\|P_n(e)R_\alpha\mathbf1_{(0,h]}(H)H^{-1/2}\|
\le\vartheta_n(e),\qquad 0<h\le e.
\tag{5}
$$

The inverse is defined by bounded extension from intervals separated from zero. Its zero output is absent because $P_0R_\alpha=0$.

## General regularizer calculation

Let $0<e\le1$ and $0<\rho\le e$, and put

$$
P=\mathbf1_{(0,e]}(H),\qquad
G_\rho=P(H+\rho)^{-1/2}.
$$

Its input bounds are

$$
(a,n)\le(\sqrt e,1)\quad\text{on }P,\qquad
(a,n)\le(1,\rho^{-1/2})\quad\text{on }G_\rho.
\tag{6}
$$

Only spectral functions of the original Hamiltonian are commuted with the original charge.

The first line of (3) gives

$$
\|PA_\alpha P\|\le C_ne^{3/4},\qquad
\|PA_\alpha G_\rho\|
\le C_n\left(\sqrt e\,\rho^{-1/4}+e^{1/4}\right).
$$

Consequently the two ordered orientations of the charge commutator satisfy

$$
\|P\,i[Q_\alpha,A_\alpha]G_\rho\|
\le C_n\left(e\rho^{-1/4}+e^{3/4}\right).
\tag{7}
$$

For the odd second primitive, put

$$
j_n(e)=
e^{-1/2}\max_\alpha\|P J_\alpha P\|\le C_n.
\tag{8}
$$

On these bounded spectral compressions,
$[Q_\alpha,\{Q_\alpha,J_\alpha\}]=[H,J_\alpha]$.
Since $\|HG_\rho\|\le\sqrt e$,

$$
\|P\,i[H,J_\alpha]G_\rho\|
\le j_n(e)\left(e^{3/2}\rho^{-1/2}+e\right).
\tag{9}
$$

The $S_\alpha$ form is handled in its original orientation:

$$
\|PS_\alpha G_\rho\|\le C_n(1+\sqrt e),\qquad
\|PS_\alpha P\|\le C_n(\sqrt e+e).
$$

It follows that

$$
\|P\,i[Q_\alpha,S_\alpha]G_\rho\|\le C_n\sqrt e.
\tag{10}
$$

This uses bounded spectral compressions of a form, not boundedness of $S_\alpha$ on the full Hilbert space. Equation (5) applies to $G_\rho$, because
$\|H^{1/2}G_\rho\|\le1$.
Combining (2), (7), (9), (10) and (5) proves

$$
\boxed{\displaystyle
\|P M_\alpha G_\rho\|
\le\vartheta_n(e)+
C_n\left(\sqrt e+e\rho^{-1/4}\right)
+j_n(e)\left(e^{3/2}\rho^{-1/2}+e\right).
}
\tag{11}
$$

No positive position weight, parent point-state equation or pure inverse column for $M_\alpha$ is used.

## The whole zero kernel has a strict cubic cross debit

The full-kernel quadratic Ward identity from
[point-quadratic-ward-resonance.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/point-quadratic-ward-resonance.md), equation (27), is

$$
M_\alpha P_0=\frac13Q_\alpha H fP_0,\qquad
P_0M_\alpha P_0=0,\qquad f=|X|^2/2.
\tag{12}
$$

The source's whole-kernel moment theorem makes $fP_0$ a bounded finite-rank operator. Thus

$$
\kappa_n(e):=\|P fP_0\|\longrightarrow0
\quad(e\downarrow0),
\tag{13}
$$

because $P=\mathbf1_{(0,e]}(H)\to0$ strongly and a strongly convergent uniformly bounded family converges in norm after a compact factor. This uses the entire zero eigenspace and does not assume uniqueness.

The two ground orientations now obey

$$
\boxed{\displaystyle
\begin{split}
\|P_n(e)M_\alpha P_0\|
&\le\frac13e^{3/2}\kappa_n(e)=o(e^{3/2}),\\
\|P_0M_\alpha P H^{-1/2}\|
&\le\frac13e\,\kappa_n(e).
\end{split}}
\tag{14}
$$

For the second bound, take the adjoint before inserting the inverse, and use the bounded charge-sign operator on the positive-energy subspace. All products are the closed-domain products already established for the quadratic Ward primitive.

Combining (11) and (14), with harmless fixed-rank constants absorbed, gives the full-column estimate

$$
\begin{split}
\|B_{n,\alpha}(e)(H+\rho)^{-1/2}P_n(e)\|
\le{}&\vartheta_n(e)
+C_n\left(\sqrt e+e\rho^{-1/4}\right)\\
&+j_n(e)\left(e^{3/2}\rho^{-1/2}+e\right)
+\frac{\kappa_n(e)}3
\left(e^{3/2}\rho^{-1/2}+e\right).
\end{split}
\tag{15}
$$

In particular, the whole-parent zero input is already strict at the cubic scale. It is not the remaining obstruction described below.

## Cubic logarithmic square and the precise endpoint

Choose $\rho(e)=e^3\log(2/e)$. It satisfies $0<\rho(e)\le e$ for $0<e\le1$, since
$\log(2/e)\le2/e-1$ and $2e-e^2\le1$.
The two potentially dangerous factors in (15) become

$$
e\rho(e)^{-1/4}
=e^{1/4}\log(2/e)^{-1/4},\qquad
e^{3/2}\rho(e)^{-1/2}
=\log(2/e)^{-1/2}.
\tag{16}
$$

Every term in (15) tends to zero. This proves the first statement of (1), with an explicit permissible modulus obtained from its right side. Conjugating the squared bounded column by $(H+\rho(e))^{1/2}$ on the low interval proves the square inequality in (1).

More generally the same proof works whenever

$$
0<\rho(e)\le e,\qquad
\frac{e^3}{\rho(e)}\longrightarrow0.
\tag{17}
$$

At the exact endpoint $\rho(e)=e^3$, the $A_\alpha$, $S_\alpha$, remainder and whole-parent zero terms all vanish. The still unproved input is precisely

$$
j_n(e)=e^{-1/2}\max_\alpha
\|\mathbf1_{(0,e]}(H_n)J_\alpha\mathbf1_{(0,e]}(H_n)\|
\longrightarrow0.
\tag{18}
$$

The source only supplies boundedness of this quantity for the recursively transported odd primitive. If (18) is proved, the same calculation gives (1) with $e^3$ itself. This is the exact unpaid term in this method, not a proof that the endpoint is false for BFSS.

There is a stronger rank-two statement, using its already established pure positive-input column from
[rank-two-curvature-energy-column.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-two-curvature-energy-column.md), equation (2).
Set

$$
\rho_2(e)=e^3(e+\kappa_2(e))=o(e^3).
$$

For sufficiently small $e$, that column and (14) give

$$
\|B_{2,\alpha}(e)(H_2+\rho_2(e))^{-1/2}P_2(e)\|
\le C_2\sqrt e+\frac13\sqrt{\kappa_2(e)}
\longrightarrow0.
\tag{19}
$$

Indeed the positive input is bounded by the pure column, while the zero input costs
$\kappa_2(e)/(3\sqrt{e+\kappa_2(e)})\le\sqrt{\kappa_2(e)}/3$.
This includes the case of a trivial zero kernel. The modulus is intrinsic and qualitative; no rate for $\kappa_2(e)$ or rank-uniform ground-state moment is asserted.

## What the smaller floor changes in a full product

On any actual product of selected physical children, first compress each child individually to $P_{n_a}(e)$ and form its graded odd curvature operator. The distinct lifts anticommute before any total-energy compression. Therefore (1) gives

$$
S_\alpha(e)^2
\le\sum_a\widetilde\eta_{n_a}(e)^2
\left(H_{n_a}+\rho(e)\right).
\tag{20}
$$

If the selected ranks are at most fixed $m$, let
$\widetilde\eta_{\le m}(e)=\max_{2\le n\le m}\widetilde\eta_n(e)$.
For $H_I=\sum_{a\in I}H_{n_a}$, $p_I=|I|$, and a total-energy projection
$\Pi_e=\mathbf1_{[0,e]}(H_{\rm tot})$, nonnegativity implies
$\Pi_e\le\bigotimes_{a\in I}P_{n_a}(e)$. Consequently

$$
\|\Pi_e M_{I,\alpha}\Pi_e u\|
\le
\widetilde\eta_{\le m}(e)
\left(q_{H_I}[\Pi_e u]
+p_I e^3\log(2/e)\|\Pi_e u\|^2\right)^{1/2}.
\tag{21}
$$

For a direct sum of patterns, $p_I$ is the corresponding diagonal count observable. Equation (20) also permits heterogeneous rank moduli without taking a maximum.
No commutation of a curvature with its energy, or preservation of graded anticommutators by $\Pi_e$, is assumed. The square is taken on the individual-cutoff product first; only then is it compressed.

The previous $e^2$ theorem already removed every fixed-rank leaf set at $e\asymp N^{-1}$ and $p_I\le N/2$. The new difference is

$$
p_I e^2=O(N^{-1})
\quad\longrightarrow\quad
p_I e^3\log(2/e)=O(N^{-2}\log N).
\tag{22}
$$

Thus the norm-count term is now strictly below the natural energy budget, rather than of the same order. More generally it is $o(e)$ whenever
$p_I=o(e^{-2}/\log(2/e))$.
This is a stronger operator column available for heterogeneous rows or very small retained energy allocations; it does not supply the missing growth control of
$\widetilde\eta_n(e)$ when $n$ itself increases.

All assertions concern the signed compressed form. No bound for the absolute multiplication form $|M|$, no new point eigenvalue, and no positive-point exclusion are inferred.

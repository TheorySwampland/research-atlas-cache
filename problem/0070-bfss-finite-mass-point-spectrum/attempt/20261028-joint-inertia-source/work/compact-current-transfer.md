# Compact response and current transfer through a joint inertia gate

## Result

The simultaneous source gate from the preceding batch did not automatically preserve the leading hard current: the compact projections are noncommuting, and an unweighted norm error does not control the unbounded curvature multiplier. The new [coupled-radius gate](coupled-inertia-gate.md) supplies the missing radius-weighted observation. A further consequence of the actual compact-response moment theorem controls every soft curvature leg as a bounded operator.

Together these facts transfer the leading current to the actual product-modified coefficient, with the original first-order residual order. They also compare that current with one whose every hard output has simultaneous good-inertia support. The compact projections are never commuted through a scalar gate.

For a terminal pattern let

$$
T_\alpha=Q_{c,\alpha}+\sum_aQ_{a,\alpha},\qquad
T_\alpha^2=H_{\rm tot},\qquad C_a=I-P_a,
$$

and retain the actual complete source

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\qquad \|e_\alpha\|\le r_N,\qquad
q^2\in[A/(2N),B/(2N)].
\tag{1}
$$

All norms are the original normalized column norms, including all terminal patterns and continuous frame labels. Only children with $n_a\ge2$ are indexed; rank-one curvature is zero.

For real scalar curvature weights $0\le w_a\le1$ whose original signed forms have an established continuous charge-graph interpretation, write

$$
\mathfrak J_w^{\rm hard}[\eta]
=\operatorname{Re}\sum_{\pi,a}
\langle C_a\eta_\pi\Gamma_\alpha,w_aM_{a,\alpha}C_a\eta_\pi\rangle.
\tag{2}
$$

This notation uses the original signed weak current, not an assumed absolutely convergent full multiplier integral. It includes the unweighted case $w_a=1$ and masks whose forms are already defined by subtraction of controlled bad-current forms. The bound $0\le w_a\le1$ alone is not a new domain theorem for arbitrary measurable weights.

There is a finite intrinsic constant $\mathfrak S_N$ depending only on the selected compact child responses, such that the coupled gate $\Phi_N$ with parameter $0<a\le1$ satisfies

$$
\boxed{
|\mathfrak J_w^{\rm hard}[\eta]-\mathfrak J_w^{\rm hard}[\Phi_N\eta]|
\le W_a[\eta]+2\mathfrak S_N L_a[\eta]^{1/2}.
}
\tag{3}
$$

Here, with $E_0=q_{H_{\rm tot}}[\eta]=\|T_\alpha\eta\|^2$,

$$
W_a[\eta]=a^2\left(32E_0+2C_{\rm M}N\|\eta\|^2\right),\qquad
L_a[\eta]=a^2\left(6E_0+8N\|\eta\|^2\right),
\tag{4}
$$

and $C_{\rm M}=1+4c_\chi/3$, $c_\chi=2\pi^2/(\log2)^2$, is the inherited tail constant.

Let $\mathfrak D_N$ be the already paid intrinsic soft Ward-primitive bound from the source. A deterministic choice is

$$
\boxed{
a_N=\frac{N^{-4}}{1+\mathfrak S_N+\mathfrak D_N}.
}
\tag{5}
$$

Then the loss in (3) is $O(N^{-7/2})=O(qN^{-3})$. Thus every inherited hard pairing $q/3+o(q)$ remains $q/3+o(q)$ on $\Phi_N\eta$. The entire coefficient $\Phi_N\eta$ has joint inner-good support and retains
$r'_N=O(N^{-13/4})$ in its actual first-order equation.

The current in (2) still applies $C_a$ after that coefficient, so its individual $C_a\Phi_N\eta$ columns need not retain the support. A separate estimate below proves that the jointly supported columns $\Phi_NC_a\eta$ also carry the same leading current. Their direct-sum source has its explicitly retained compact-projection residual.

## Actual response moment and bounded soft curvature

The [pinned soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md), equations (3) and (7), proves

$$
\||X|^p U_nf\|\le C_pR_n^{p+1}\|f\|,
\qquad 0\le p<\frac94,
$$

$$
\|U_nf\|\ge\frac{(1-\tau)R_n}{\sqrt\beta}\|f\|,
\qquad f\in\operatorname{Ran}E_{n,\tau},\quad 0\le\tau\le\frac12.
\tag{6}
$$

The onset $R_n\ge1$ is fixed intrinsically before the external forest floor. The constants $C_p$ and $\beta$ in (6) are rank independent for each fixed $p$. The ordinary projection is onto the actual range $U_nE_{n,\tau}$, including the whole zero kernel.

Dividing the two bounds gives the operator moment

$$
\boxed{
\||X|^pP_{n,\tau}\|\le c_pR_n^p,\qquad 0\le p<\frac94.
}
\tag{7}
$$

In particular $p=2$ is allowed. Since the actual curvature satisfies
$M_{n,\alpha}^2=V_{{\rm bos},n}I$ and
$\|M_{n,\alpha}(X)\|\le |X|^2$, one obtains

$$
\boxed{
\|M_{n,\alpha}P_{n,\tau}\|\le c_2R_n^2.
}
\tag{8}
$$

This is a consequence for the selected finite compact-response range. It is not a bound for $M$ on a general first-order physical form vector, and does not require an inverse of the child Hamiltonian or a positive spectral endpoint.

For $B_a=w_aM_{a,\alpha}$, multiplication by $w_a$ is a contraction and commutes pointwise with $M_a$. Thus $\|B_aP_a\|\le c_2R_{n_a}^2$; its bounded adjoint extends $P_aB_a$. The operator

$$
\mathcal S_{w,a}=P_aB_a+B_aP_a-P_aB_aP_a
\tag{9}
$$

is bounded and self-adjoint, with norm at most $3c_2R_{n_a}^2$. This remains true if a scalar weight has other-coordinate parameters: no cross-child commutation is needed for the following triangle bound. On the full pattern direct sum,

$$
\left\|\sum_a\mathcal S_{w,a}\right\|
\le\mathfrak S_N,\qquad
\mathfrak S_N=3c_2N\max_{2\le n\le N}\frac{R_n^2}{n}
\tag{10}
$$

is one sufficient uniform choice. It is deliberately coarse and independent of the source vector and the external forest floor. No polynomial upper bound on the intrinsic $R_n$ is assumed.

For completeness, (7) with $p=17/8$ also controls a spatial regularization of these bounded legs:

$$
\|\mathbf1_{\{|X|>L\}}M_{n,\alpha}P_{n,\tau}\|
\le c_{17/8}R_n^{17/8}L^{-1/8}.
\tag{11}
$$

Thus any such auxiliary tail cutoff converges in operator norm on every soft curvature leg. Equation (11) does not redefine the original full signed current.

## Current domain and the scalar product identity

The original [physical weak-multiplier theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-virial-domain.md) gives a continuous signed curvature form on the physical charge graph at each fixed rank. The [stopped-child current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md) extends it to the actual products and spectators. The pointwise integral of the uncut multiplier need not be absolutely integrable.

The coupled-gate theorem proves that $\Phi_N$ preserves the charge domain and that, with
$\mathsf R_\pi^2=1+\sum_a|X_a|^2$,

$$
\int\mathsf R_\pi^2(1-\Phi_{N,\pi}^2)|v_\pi|^2
\quad\text{summed over }\pi
\le W_a[v].
\tag{12}
$$

It also proves $\|(1-\Phi_N)v\|^2\le L_a[v]$. These are original first-form inequalities for arbitrary physical product vectors, not only for the particular source.

On compact physical tests, the scalar gate commutes with every $w_aM_a$ and with the right Clifford action. Since $\sum_a\|M_a(X_a)\|\le\mathsf R_\pi^2$, the deleted multiplier has the absolute estimate

$$
\left|\sum_{\pi,a}\int(1-\Phi_{N,\pi}^2)
\langle v_\pi\Gamma_\alpha,w_aM_av_\pi\rangle\right|
\le W_a[v].
\tag{13}
$$

Polarization and weighted Cauchy make this deleted multiplier a continuous form on the original charge domain. Consequently the compact-test scalar identity extends by the already established signed-current closure. This proves

$$
|\mathfrak J_w^{\rm bare}[v]-\mathfrak J_w^{\rm bare}[\Phi_Nv]|
\le W_a[v]
\tag{14}
$$

whenever the original weighted current is one of the established forms. The unweighted signed multiplier is always included. No insertion of an unbounded dilation primitive into a first-order source equation occurs.

The exact bounded-soft decomposition is

$$
\mathfrak J_w^{\rm hard}[v]
=\mathfrak J_w^{\rm bare}[v]
-\operatorname{Re}\langle v\Gamma_\alpha,\mathcal S_wv\rangle,
\qquad \mathcal S_w=\sum_a\mathcal S_{w,a}.
\tag{15}
$$

Indeed $C_aB_aC_a=B_a-\mathcal S_{w,a}$ on the compact core; (8) and the original weak-form closure extend it. To identify a weak soft leg with its bounded extension, approximate a vector in $\operatorname{Ran}P_a$ simultaneously in the charge graph and in the strong multiplication graph of $M_a$. Radial truncation converges in both norms because $Q_aP_a$ and $M_aP_a$ are bounded; local smoothing and compact gauge averaging then give physical smooth tests. Thus the continuous weak soft form equals the ordinary pairing with $M_aP_a$ and its adjoint. The projection itself preserves the charge domain because $Q_aP_a$ is bounded.

For $\xi=\Phi_N\eta$, $\|\xi\|\le\|\eta\|\le1$, boundedness of $\mathcal S_w$ gives

$$
|\langle\eta\Gamma_\alpha,\mathcal S_w\eta\rangle
-\langle\xi\Gamma_\alpha,\mathcal S_w\xi\rangle|
\le\mathfrak S_N(\|\eta\|+\|\xi\|)\|\eta-\xi\|
\le2\mathfrak S_NL_a[\eta]^{1/2}.
$$

Combining this with (14) proves (3). The same argument retains all source columns and their cross correlations, with no dimension factor.

## Source calibration and the original soft cancellation

The coupled gate also satisfies

$$
\|[T_\alpha,\Phi_N]\eta\|^2
\le a^2(E_0+N\|\eta\|^2).
\tag{16}
$$

Therefore the actual product coefficient has the exact equation

$$
T_\alpha(\Phi_N\eta)
=q(\Phi_N\eta)\Gamma_\alpha
+\Phi_Ne_\alpha+[T_\alpha,\Phi_N]\eta,
$$

$$
r'_N\le r_N+a(E_0+N\|\eta\|^2)^{1/2}.
\tag{17}
$$

The original source gives $E_0\le(q+r_N)^2=O(N^{-1})$. Under (5),
$r'_N\le r_N+O(N^{-7/2})=O(N^{-13/4})$.
Equations (3)–(4) give

$$
\frac{|\mathfrak J_w^{\rm hard}[\eta]
-\mathfrak J_w^{\rm hard}[\Phi_N\eta]|}{q}
=O_{A,B}(N^{-3}).
\tag{18}
$$

This estimate does not hide an uncontrolled $\mathfrak S_N$: its full size appears in the chosen $a_N$. The cost is a smaller good-inertia threshold. It supplies no new position moment for $\eta$.

The extra factor $\mathfrak D_N$ in (5) also permits the original soft Ward argument on the new coefficient. Its source contribution changes by at most

$$
\frac{\mathfrak D_N a_N(E_0+N)^{1/2}}q
=O_{A,B}(N^{-3}).
\tag{19}
$$

The original $\mathfrak D_Nr_N/q=o(1)$ was already paid by the external floor. Moreover the soft-width budget cannot increase when $\eta_\pi$ is replaced by the contraction $\Phi_{N,\pi}\eta_\pi$. Thus no enlargement of that floor is required. This source insertion uses the bounded soft primitive from the pinned theorem, not an unbounded primitive of the coupled gate.

The original unweighted bare current and its hard part both retain their leading $q/3+o(q)$ values. For previously weighted remaining currents, (18) directly transfers the established hard pairing; it does not claim a separate soft cancellation for every arbitrary scalar weight.

## A current whose hard output has joint good support

Set

$$
\mathcal B_d[\eta]
=\sum_\pi\|\eta_\pi\|^2\sum_{a\in\pi}d_a^2,\qquad
d_a=\|Q_aP_a\|.
$$

The bounded commutator obeys $\|[T_\alpha,C_a]\|\le2d_a$. There are at most $N/2$ nontrivial children in a pattern, so

$$
\sum_{\pi,a}\|T_\alpha C_a\eta_\pi\|^2
\le N E_0+8\mathcal B_d[\eta],\qquad
\sum_{\pi,a}\|C_a\eta_\pi\|^2\le\frac N2\|\eta\|^2.
\tag{20}
$$

Apply (12) separately to each actual vector $C_a\eta_\pi$. This proves the explicit absolute error

$$
\boxed{
|\mathfrak J_w^{\rm hard}[\eta]-\mathfrak J_w^{\rm joint}[\eta]|
\le
a^2\left(32NE_0+256\mathcal B_d+C_{\rm M}N^2\|\eta\|^2\right),
}
\tag{21}
$$

where

$$
\mathfrak J_w^{\rm joint}[\eta]
=\operatorname{Re}\sum_{\pi,a}
\langle\Phi_{N,\pi}C_a\eta_\pi\Gamma_\alpha,
w_aM_a\Phi_{N,\pi}C_a\eta_\pi\rangle.
\tag{22}
$$

Every output in (22) has simultaneous inner-good support in every nontrivial child. This is an actual scalar multiplication of the hard vectors, not a projection onto an independent model space.

With the unchanged $\tau_a=N^{-3}$ and $R_{n_a}\ge1$,
$\mathcal B_d=O(N^{-2})$. Already the purely polynomial choice $a=N^{-4}$ gives an absolute error $O(N^{-6})$ in (21), or relative error $O(N^{-11/2})$. The smaller choice (5) only improves it.

Equations (3) and (21) also control the effect of changing the order of the compact projection and the gate:

$$
|\mathfrak J_w^{\rm hard}[\Phi_N\eta]
-\mathfrak J_w^{\rm joint}[\eta]|
\le W_a[\eta]+2\mathfrak S_NL_a[\eta]^{1/2}
+a^2(32NE_0+256\mathcal B_d+C_{\rm M}N^2\|\eta\|^2).
\tag{23}
$$

Thus both orders carry the same leading current under (5), although they are different vectors and only the second order has the asserted hard-output support. Equation (23) bounds their current difference; it does not assert an operator commutation or an unweighted norm bound for their curvature images.

## The actual outgoing hard row

For completeness let $\mathbf u=(C_a\eta_\pi)_{\pi,a}$ and
$\mathbf u'=(\Phi_{N,\pi}C_a\eta_\pi)_{\pi,a}$, with the ordinary direct-sum norm. Its exact first-order residual is

$$
T_\alpha u'_{\pi,a}-q u'_{\pi,a}\Gamma_\alpha
=\Phi_{N,\pi}C_ae_{\alpha,\pi}
+\Phi_{N,\pi}[T_\alpha,C_a]\eta_\pi
+[T_\alpha,\Phi_{N,\pi}]C_a\eta_\pi.
$$

Using (16) and (20),

$$
\boxed{
\|\mathbf e'_\alpha\|
\le\sqrt{\frac N2}\,r_N+2\sqrt{\mathcal B_d}
+a\left(NE_0+8\mathcal B_d+\frac{N^2}{2}\|\eta\|^2\right)^{1/2}.
}
\tag{24}
$$

The gate contributes only $O(N^{-3})$ when $a\le N^{-4}$. The already present projection residual is $O(N^{-1})$ and dominates. The direct-sum hard row therefore is not described as having the original single-coefficient $O(N^{-13/4})$ residual.

Its norm change is also explicit:

$$
\|\mathbf u-\mathbf u'\|^2
\le a^2\left(6NE_0+48\mathcal B_d+4N^2\|\eta\|^2\right).
\tag{25}
$$

All of these statements concern the actual canonical source, including its original feedback and connection terms. They require only the first physical form.

## Remaining issue

The earlier mismatch between a joint-good coefficient and its leading current is resolved at the displayed scope. There is also a jointly supported hard row, with its actual projection residual and the current-ordering error quantified.

The good-inertia current itself has not been shown to vanish or to have a sign incompatible with a massive witness. The coupled gate depends on spectator radii, so its total-Hamiltonian Ward form has cross-coordinate derivatives; the old child-coordinate Ward bound alone does not pay that different form. No such full coupled Ward identity is used in the transfer proved here.

The original positive finite-mass point-spectrum problem remains unresolved.

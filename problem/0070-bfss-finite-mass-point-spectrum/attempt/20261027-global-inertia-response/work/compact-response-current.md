# Whole-family observation of the actual compact response and stopped hard current

## Result

The full-volume observation bound extends to the actual compact Birman--Schwinger response, although its range is not a spectral subspace of the BFSS Hamiltonian. The extension has no parameter-dimension factor and no intrinsic-core-radius loss. Applying it to the whole wider four-unitary family from source batch 100 improves the large-child current exponent from order $n^{3/2}$ to order $n^2$.

With the same complete source and external floor as source batch 100, the entire wider family contributes $o(q)$ to the actual hard curvature current for child ranks

$$
m_N=\left\lceil4\sqrt{\log N}\right\rceil.
$$

A smooth family Ward flux satisfies the same estimate. The noncommuting hard projection, all spectators, the full zero sector and every prior scalar curvature weight are retained. The original finite-mass point-spectrum question remains unresolved on the geometric complement and smaller children.

The same actual-current argument now also covers the previously constructed full nine-component polynomial family. Its entire Euclidean $1/200$-tube has the stronger exponent $21(n^2-1)/8$ for every child rank $n\ge400$. Consequently its current is negligible already for $m_N=\max\{400,\lceil\sqrt{\log N}\rceil\}$, with relative bound $O(N^{-9/8}(\log N)^{1/3})+O(N^{-10/3})$. This extension reaches full-nine centers for which the preceding attempt had established spectral and form-source observation but no stopped hard-current statement.

This is a new exact bounded-right-action argument plus its evaluated physical application. It does not assume a small arbitrary inhomogeneous second-order source. The actual first-order forest residual is handled by the established total-energy split, exactly as in the pinned source current theorem.

## A dimension-free observation lemma for a bounded right action

Let

$$
L=-h^2\Delta+V(y)
$$

be a self-adjoint matrix Schrödinger operator on $L^2(\mathbb R^D;\mathcal F)$. Suppose $V(y)\ge-WI$ for $|y-x|<s$ and every $x\in S\subset B_D(R)$. Let $T:\mathcal A\to L^2(\mathbb R^D;\mathcal F)$ be a bounded map into the Hamiltonian graph satisfying the exact equation

$$
LT=v(y)T\mu,
\qquad \|v\|_\infty\le b,
\qquad \|\mu\|\le M.
\tag{1}
$$

Here $v$ is a scalar multiplier and $\mu$ acts on the parameter Hilbert space $\mathcal A$. No invariance of $\operatorname{Ran}T$ under $L$, and no commutation of its localized Gram operator with $\mu$, is assumed. The proof only needs the norm bound on $\mu$.

For every $0<\theta<1$, one has

$$
\boxed{
\|\mathbf1_ST\|^2
\le\frac{2}{1-\theta^2}\frac{|S|}{|B_D(s)|}
\exp\left[\frac{2(W+bM/\theta)s^2}{h^2(D+6)}\right]\|T\|^2.
}
\tag{2}
$$

The bound includes arbitrary finite or infinite parameter multiplicity. If $M=0$, the proof uses only the zeroth component below and the prefactor can be improved to two, with $bM/\theta=0$.

### Hilbert orbit lift

For $M>0$, set $a=\theta/M$. For a fixed parameter vector $f$, define an auxiliary sequence-valued function

$$
Z_f(y)=\bigl(a^kT(y)\mu^kf\bigr)_{k\ge0}
\in\ell^2(\mathbb N_0;\mathcal F).
$$

The geometric series gives

$$
\|Z_f\|_{L^2}^2
\le\frac{\|T\|^2\|f\|^2}{1-\theta^2}.
\tag{3}
$$

Let $S_+$ be the backward unilateral shift on the sequence fiber, $(S_+z)_k=z_{k+1}$; its norm is one. Componentwise equation (1) becomes

$$
\Delta Z_f=h^{-2}\left[V(y)Z_f-\frac{v(y)}aS_+Z_f\right].
\tag{4}
$$

The operator inside brackets need not be self-adjoint. Its real quadratic form is bounded below by $-(W+b/a)I$. The Hilbert-valued Kato inequality therefore gives

$$
\Delta\|Z_f\|\ge-\frac{W+bM/\theta}{h^2}\|Z_f\|.
\tag{5}
$$

Convergence holds in the local elliptic graph as well as $L^2$: (1) bounds $LT\mu^kf$ by $b\|T\|M^{k+1}\|f\|$, and $aM=\theta<1$. Local elliptic regularity and regularization of the fiber norm justify (4)--(5). The construction does not form a trace over the parameter space.

Put $B=W+bM/\theta$ and lift once more by

$$
w(y,z)=e^{\sqrt B z/h}\|Z_f(y)\|.
$$

It is nonnegative and subharmonic in $D+1$ variables. At $(x,0)$ its value is at least $\|T(x)f\|$.

### One-variable mean-value integral

The ball mean-value inequality and Cauchy--Schwarz in the $y$ slice yield

$$
\|T(x)f\|
\le\frac{\sqrt{v_D}}{v_{D+1}s^{D+1}}
\int_{-s}^s(s^2-z^2)^{D/4}e^{\sqrt B z/h}\,dz\,
\|Z_f\|_2,
$$

where $v_D=|B_D(1)|$. Normalize the density proportional to $(1-z^2)^{D/4}$ on $[-1,1]$. Its even moments give

$$
\mathbb E e^{Az}
=\sum_{j\ge0}\frac{(A^2/4)^j}{j!(D/4+3/2)_j}
\le e^{A^2/(D+6)}.
\tag{6}
$$

The remaining dimensional prefactor, relative to $|B_D(s)|^{-1/2}$, is

$$
k_D=
\frac{\Gamma((D+3)/2)\Gamma(D/4+1)}
{\Gamma(D/2+1)\Gamma(D/4+3/2)}
\le\sqrt2.
$$

For the inequality, gamma log-convexity bounds the first ratio by $\sqrt{D/2+1}$ and the reciprocal second ratio by $\sqrt{D/4+3/2}/(D/4+1)$. Their product squared is $2-[2(D/4+1)^2]^{-1}<2$. Combining this with (3) and (6), integrating over $S$, and taking the supremum over $\|f\|=1$ proves (2).

## Evaluation on the original wider family

Use the source native child normalization

$$
d_n=n^2-1,\quad D_n=9d_n,\quad h_n=d_n^{-1},\quad
s_n=\sqrt{d_n}\,n^{-1/6},\quad
\alpha_n=\frac2{d_nn^{1/3}},\quad
\mathscr L_n=\alpha_nH_n.
$$

Its actual potential obeys

$$
\mathscr L_n=-h_n^2\Delta_y+2U_n^{\rm bos}+2\Phi_n,
\qquad U_n^{\rm bos}\ge0,\quad
\|\Phi_n(y)\|\le4\sqrt2|y|.
$$

Let $\mathcal S_n=\{\rho_n<1/100\}$ be the entire good four-unitary family neighborhood, saturated under all spatial rotations, from the pinned [family-source theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-fiber-family-source.md). Its already paid geometry is

$$
\mathcal S_n\subset B_{D_n}(2),\qquad
\operatorname{Lip}(\rho_n)\le\sqrt n,\qquad
\frac{|\mathcal S_n|}{|B_{D_n}(2)|}\le e^{-\kappa_nd_n},
\qquad \lim\kappa_n=13.3196607908\ldots>13.
\tag{7}
$$

Choose $R=2$, $s=3/4$, $\theta=1/2$. On the needed ball, $W=22\sqrt2$. Whenever $2bM\le1$, (2) gives

$$
\|\mathbf1_{\mathcal S_n}T\|^2
\le\frac83
\exp\left\{d_n\left[-\kappa_n+
9\log(8/3)+\frac{1+22\sqrt2}{8}\right]\right\}\|T\|^2.
$$

The same rational calibration as the preceding published volume theorem gives

$$
9\log(8/3)+\frac{1+22\sqrt2}{8}<\frac{103}{8}.
$$

The exact rational certificate [response_orbit_certificate.py](../check/response_orbit_certificate.py) proves $\kappa_n>13$ for every $n\ge400$ by monotone finite-rank error bounds. Therefore, at that finite onset,

$$
\boxed{
\|\mathbf1_{\mathcal S_n}T\|^2
\le\frac83 e^{-d_n/8}\|T\|^2.
}
\tag{8}
$$

This observes the entire neighborhood, including points arbitrarily close to its boundary. There is no distance-to-the-complement factor in the exponent.

## The actual compact soft projection

Let $R_n\ge1$ be any certified intrinsic exterior onset and use the original compact response from the pinned [hard-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md). In its notation,

$$
T_n=U_nE_{n,\tau},\quad 0\le\tau\le\tfrac12,\quad
\mu_n=(K_n^{-1}-1)E_{n,\tau},\quad0\le\mu_n\le1,
$$

and the actual identities and norm bounds are

$$
H_nT_n=V_nT_n\mu_n,\quad
\|V_n\|\le\beta,\quad
\|T_n\|\le C R_n,\quad
\|T_nf\|\ge\frac{R_n}{2\sqrt\beta}\|f\|,
\quad\beta=\frac{81}{32}+\frac{\pi^2}{8}.
\tag{9}
$$

The displayed multiplier bound is exactly the bound stated by the pinned hard-current theorem; no stronger dependence on $R_n$ is needed. Apply (8) to $\mathscr L_nT_n=(\alpha_nV_n)T_n\mu_n$. Its condition is $2\alpha_n\beta\le1$, valid for $n\ge4$. Let $P_{n,\tau}$ be the ordinary orthogonal projection onto $\operatorname{Ran}T_n$. The two $R_n$ factors in (9) cancel when passing to that range, yielding

$$
\boxed{
\|\mathbf1_{\mathcal S_n}P_{n,\tau}\|^2
\le C e^{-d_n/8},\qquad 0\le\tau\le\tfrac12.
}
\tag{10}
$$

The constant is independent of $R_n$, the dimension of the compact cluster and $\tau$. Its endpoint $\tau=0$ retains the whole zero kernel. No approximate Dirichlet ground state is substituted for the actual compact response.

On a genuine total product low-energy projection $\Pi_\Lambda$, nonnegative commuting component energies imply $H_n\le\Lambda$ on its range. Equation (8) also applies to this inclusion with $v=1$ and $M\le\alpha_n\Lambda$, provided $2\alpha_n\Lambda\le1$. Let $C_n=1-P_{n,\tau}$. Subtracting the two controlled families gives

$$
\boxed{
\|\mathbf1_{\mathcal S_n}C_n\Pi_\Lambda\|^2
\le C e^{-d_n/8}.
}
\tag{11}
$$

There is no commutation of $C_n$ with $\Pi_\Lambda$. The entire argument remains valid after tensoring with all spectator spaces, because the fiber norm and operator norm were retained throughout.

## The local gradient has the same exponent

Choose a scalar cutoff $\xi_n$ supported in $\mathcal S_n$, equal to one for $\rho_n\le3/400$, and with $|\nabla_y\xi_n|\le C\sqrt n$. On its support the potential is bounded below by $-16\sqrt2$. Scalar IMS and (1), tested on a norm-approaching sequence of parameter vectors, imply

$$
h_n^2\|\nabla_y(\xi_nT)\|^2
\le\left(16\sqrt2+bM+h_n^2\|\nabla\xi_n\|_\infty^2\right)
\|\mathbf1_{\mathcal S_n}T\|^2.
$$

The right-action term is bounded by $b\|\xi_nT\|\|\xi_nT\mu\|\le bM\|\xi_nT\|^2$; no Gram commutation is used. Since $h_n^2n=O(n^{-3})$, (8)--(11) prove

$$
\boxed{
\|\mathbf1_{\{\rho_n\le3/400\}}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2
\|\mathbf1_{\{\rho_n\le3/400\}}\nabla_XC_n\Pi_\Lambda\|^2
\le C e^{-d_n/8}.
}
\tag{12}
$$

The derivative margin is used only for this bounded Caccioppoli factor. It no longer sets the exponential decay scale.

## Actual current with the unchanged source

Retain the full forced multiplet and residual of the pinned [family-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md):

$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\quad
\|\eta\|\le1,\quad\|e_\alpha\|\le r_N,\quad
q^2\in[A/(2N),B/(2N)].
$$

Set $\Lambda_N=2B/N$. The established total-energy split keeps all original connections and discarded-vector feedback, and gives

$$
\|\eta_{\rm hi}\|\le C_B\sqrt N\,r_N,\qquad
\sum_{\pi,j}\|Q_jC_j\eta_{{\rm hi},\pi}\|^2
\le C_BN^2r_N^2.
\tag{13}
$$

For curvature, any measurable scalar $0\le w_n\le1$ can be retained, and the entire wider-family contribution can be observed with $\mathbf1_{\mathcal S_n}$. On that set, $|X|\le2s_n$ and the original identity $M_{n,\alpha}^2=V_n^{\rm bos}I$ gives $\|M_{n,\alpha}(X)\|\le Cn^{5/3}$.

For a Ward statement, choose a Lipschitz scalar $\chi_n$ equal to one on $\rho_n\le1/200$ and zero for $\rho_n\ge3/400$. Then $\|\nabla_y\chi_n\|\le C\sqrt n$, and the unchanged physical Ward form satisfies

$$
|R_{\chi_n,\alpha}[u\Gamma_\alpha,u]|
\le C\left[n^{5/3}\|\mathbf1_{\{\rho_n\le3/400\}}u\|^2
+n^{-2/3}\|\mathbf1_{\{\rho_n\le3/400\}}\nabla_Xu\|^2\right].
\tag{14}
$$

This is the same $\sqrt n$ derivative cost paid in the source batch. The Ward claim concerns $\chi_n$ itself; no derivative estimate is assumed for a previously retained weight $w_n$.

Insert (11)--(14), retain both low/high mixed orientations by the quadratic bound, and sum children of rank $n_j\ge m$ with the original pattern and continuous-label weights. Rank conservation and monotonicity of $n^{2/3}e^{-(n^2-1)/8}$ give the evaluated bound

$$
\boxed{
\frac{|\text{whole wider-family curvature current}|
+|\text{family Ward flux}|}{q}
\le C_{A,B}\left[
N^{3/2}m^{2/3}e^{-(m^2-1)/8}
+N^{19/6}r_N^2\right].
}
\tag{15}
$$

For the low part, $n^{-2/3}(s_nh_n)^{-2}=O(n^{5/3})$, so the gradient and curvature weights agree. The high mass contribution before division by $q$ remains $O(N^{8/3}r_N^2)$ and the high gradient-energy term is at most $O(N^2r_N^2)$, as in the source. The orbit lift adds no residual derivative or new source debit.

The original authorized floor supplies $r_N=O(N^{-13/4})$. Taking $m=\lceil4\sqrt{\log N}\rceil$ in (15) gives the explicit asymptotic bound

$$
\boxed{
\frac{|\text{whole wider-family curvature current}|
+|\text{family Ward flux}|}{q}
=O\left(N^{-1/2}(\log N)^{1/3}\right)+O(N^{-10/3}).
}
\tag{16}
$$

The explicit source-geometry onset here is $n\ge400$. For a threshold valid before $4\sqrt{\log N}$ reaches 400, take $m_N=\max\{400,\lceil4\sqrt{\log N}\rceil\}$; the displayed asymptotic remains unchanged. The entire wider family can therefore be deleted from the curvature observable at $o(q)$ cost by the exact scalar split $w=w\mathbf1_{\mathcal S_n}+w\mathbf1_{\mathcal S_n^c}$. If smooth remaining weights are required, the split $w=w\chi_n+w(1-\chi_n)$ instead deletes $\rho_n\le1/200$ and retains the same estimate. Both preserve the leading original current $q/3+o(q)$ after the prior soft-leg payment; all smaller children and complementary geometry remain.

## Actual current of the full-nine polynomial family

Let $\mathcal F_n$ be the compact $SO(9)$-saturated full nine-component polynomial family of the preceding attempt's [polynomial-family theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/polynomial-family.md), at its published fivefold wider calibration. Use a new distance symbol to keep it distinct from the source cap distance:

$$
\ell_n(y)=\operatorname{dist}_{\rm Eucl}(y,\mathcal F_n),\qquad
\varepsilon=1/200,\qquad
\mathcal S_n^{\rm pol}=\{\ell_n<\varepsilon\}.
$$

The established finite-rank bounds are

$$
\mathcal S_n^{\rm pol}\subset B_{9d_n}(2),\qquad
\operatorname{Lip}(\ell_n)\le1,\qquad
\frac{|\mathcal S_n^{\rm pol}|}{|B_{9d_n}(2)|}
\le e^{-\kappa_n^{\rm pol}d_n},\qquad
\kappa_n^{\rm pol}>\frac{31}{2}\quad(n\ge400).
\tag{17}
$$

This input pays every unitary, coefficient and spatial-rotation parameter. No new family-cover or spectral assumption is made here. The family includes full spatial-rank-nine, irreducible centers, as proved in that preceding construction.

With exactly the parameters used in (8), the present right-action observation lemma now gives

$$
\|\mathbf1_{\mathcal S_n^{\rm pol}}T\|^2
\le\frac83
e^{-(31/2-103/8)d_n}\|T\|^2
=\frac83e^{-21d_n/8}\|T\|^2,
\qquad n\ge400,
\tag{18}
$$

whenever $2bM\le1$. Applying it to the exact compact response (9), cancelling the two range norms, and then subtracting the actual total low spectral family proves

$$
\boxed{
\|\mathbf1_{\mathcal S_n^{\rm pol}}P_{n,\tau}\|^2
+\|\mathbf1_{\mathcal S_n^{\rm pol}}C_n\Pi_\Lambda\|^2
\le C e^{-21d_n/8}.
}
\tag{19}
$$

Here $0\le\tau\le1/2$ and $2\alpha_n\Lambda\le1$, with all onset radii, multiplicities and spectators still unrestricted. As before, the subtraction does not commute the hard projection with the energy projection.

Choose a scalar cutoff $\chi_n^{\rm pol}$ equal to one on $\ell_n\le\varepsilon/2$ and zero on $\ell_n\ge3\varepsilon/4$. It has a rank-independent native derivative bound $C/\varepsilon$. A second cutoff equal to one on its support and supported strictly inside $\mathcal S_n^{\rm pol}$ has the same property. The previous Caccioppoli proof therefore gives

$$
\|\mathbf1_{\{\ell_n\le3\varepsilon/4\}}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2
\|\mathbf1_{\{\ell_n\le3\varepsilon/4\}}
\nabla_XC_n\Pi_\Lambda\|^2
\le C_\varepsilon e^{-21d_n/8}.
\tag{20}
$$

The potential lower bound and curvature multiplier are unchanged because the whole tube lies in native radius two. The physical Ward coefficient now obeys $\|B_\alpha\nabla_X\chi_n^{\rm pol}\|\le C_\varepsilon$, so it incurs no larger derivative cost than (14). In particular, the same $n^{5/3}$ mass and $n^{-2/3}$ gradient weights remain valid and suffice for the original source budget.

For every prior measurable scalar curvature weight $0\le w_n\le1$, observe the whole tube by $\mathbf1_{\mathcal S_n^{\rm pol}}$; use $\chi_n^{\rm pol}$ for the Ward form. The identical original total-energy split (13), with no further source term, gives

$$
\boxed{
\frac{|\text{full-nine polynomial-family curvature current}|
+|\text{polynomial-family Ward flux}|}{q}
\le C_{A,B,\varepsilon}\left[
N^{3/2}m^{2/3}e^{-21(m^2-1)/8}
+N^{19/6}r_N^2\right],\qquad m\ge400.
}
\tag{21}
$$

For the unchanged source floor $r_N=O(N^{-13/4})$, take

$$
m_N=\max\{400,\lceil\sqrt{\log N}\rceil\}.
$$

The result, as $N\to\infty$, is

$$
\boxed{
\frac{|\text{full-nine polynomial-family curvature current}|
+|\text{polynomial-family Ward flux}|}{q}
=O\left(N^{-9/8}(\log N)^{1/3}\right)+O(N^{-10/3}).
}
\tag{22}
$$

Indeed $m_N^2\ge\log N$, so the exponential supplies $N^{-21/8}$, and the prefactor supplies $N^{3/2}m_N^{2/3}$. If $m_N>N$, the selected child sum is empty. The finite rank onset is explicitly incorporated rather than hidden in the asymptotic notation.

The entire open $1/200$-tube may therefore be removed from the actual curvature observable at $o(q)$ cost. A smooth remaining weight instead deletes $\ell_n\le1/400$ and transitions before $\ell_n=3/800$, with the same paid Ward flux. The preceding source-family result (15)--(16) remains available at its original wider cap neighborhood and rank threshold. Neither result asserts that these two neighborhoods exhaust the interacting core.

## Boundary and optional orbit gain

The evaluated result above uses only the complete scalar volume bound (7). For a physical intertwiner $T$, every component $T\mu^kf$ is gauge equivariant, so the lifted norm $\|Z_f(y)\|$ is gauge invariant. Any independently proved gauge-orbit averaging improvement of the scalar mean-value kernel can therefore be inserted before the same Cauchy--Schwarz step, still without a parameter-rank factor. No such additional gain is needed for (16).

An arbitrary inhomogeneous equation $LT-vT\mu=F$ with only an $L^2$ operator-norm bound on $F$ is outside (2); at high dimension that error does not automatically have a pointwise mean-value estimate. The current application avoids this issue: the compact-response equation is exact, and the original first-order forest residual remains in (13). The result is a new actual current restriction, not an exact-eigenvalue construction or a complete mass-window exclusion theorem.

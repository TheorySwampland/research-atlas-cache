# A normalized source at the natural mass window

## Result

The actual forest source can be regularized using a total-energy cutoff of order $N^{-1}$, while preserving its leading unweighted hard current, its norm, and all sixteen charge equations. A subsequent smooth product gate gives simultaneous good-inertia support and an actual Hamiltonian graph vector. This strengthens the large-cutoff construction in the preceding attempt by using the original fixed-rank charge-scale form envelope.

There is a distinct price: the finite charge-envelope constants are included in the external forest floor. No bound on their rank growth is asserted. Thus a smaller displayed power of $N$ is not a polynomial upper bound on the complete required floor.

Fix $0<A<B$, and suppose an original normalized exact physical witness has
$$
q^2\in[A/(2N),B/(2N)].
\tag{1}
$$
The same original construction, regenerated at the floor specified below, gives the full canonical coefficient $\eta$ and
$$
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
T_\alpha^2=H=H_c+\sum_aH_a\ge0,\qquad
\max_\alpha\|e_\alpha\|\le r_N,\qquad \|\eta\|\le1.
\tag{2}
$$
All norms are the original normalized column norms, including every terminal pattern and continuous label. The right Clifford involutions commute with every scalar gate and spectral projection used below. Nontrivial children satisfy $n_a\ge2$ and $\sum_an_a\le N$. The free centers contribute nonnegative energy and no curvature.

For each child rank let $C_n$ be any finite constant in the pinned charge-scale bilinear envelope (6) below. Retain the already selected compact soft projections and let $\mathfrak S_N$ and $\mathfrak D_N$ be their total soft-curvature and soft Ward-primitive bounds. Define
$$
\widehat C_N=2\sqrt N\max_{2\le n\le N}C_n,\qquad
G_N=1+\widehat C_N+\mathfrak S_N+\mathfrak D_N.
\tag{3}
$$
Choose the external forest floor and the two new regularization parameters by
$$
C_*(N)\ge G_NN^2,\qquad
\mathfrak R_N=C_*(N)N^{227/14},\qquad
\Lambda_N=2B/N,\qquad \zeta_N=G_N^{-1}N^{-6}.
\tag{4}
$$
Any already required larger floor is retained. All intrinsic quantities in (3) are fixed before $C_*$. The cutoff $\Lambda_N$ depends only on the prescribed window, not on the witness's eigenvalue.

Let $\Pi_N=\mathbf1_{[0,\Lambda_N]}(H)$, and let $\Phi_N$ be the smooth child product defined in (19). For all sufficiently large $N$, the explicitly ordered vector
$$
v_N=\Phi_N\Pi_N\eta,\qquad
\psi_N=v_N/\|v_N\|
\tag{5}
$$
is well defined and satisfies:

* $\|\psi_N\|=1$, $\psi_N\in D(H)$, with simultaneous inner-good inertia support in every nontrivial child.
* Both $\max_\alpha\|T_\alpha\psi_N-q\psi_N\Gamma_\alpha\|/q$ and $\|(H-q^2)\psi_N\|/q^2$ are $O_{A,B}(G_N^{-1}N^{-9/2})$.
* The leading unweighted hard current remains $q/3+o(q)$. Before normalization the extra current change is $O_{A,B}(qN^{-4})$.
* $1-\|v_N\|^2=O_B(G_N^{-1}N^{-89/7}+G_N^{-2}N^{-9})$.
* The graph gate does not preserve exact spectral support. Its leakage above the prescribed natural cutoff nevertheless obeys $\|\mathbf1_{(\Lambda_N,\infty)}(H)\psi_N\|^2=O_B(G_N^{-4}N^{-24})$.

This is conditional on an actual exact physical witness and on the cited source theorems. It is a reduction to normalized approximate sources for the canonical forest Hamiltonian; it neither constructs nor excludes a positive physical point eigenvalue.

## Inputs and their scope

The original unit is pinned at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). Three different inputs must not be conflated.

First, the [physical charge-scale form envelope](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-charge-form-envelope.md), equation (3), gives
$$
|M_{n,\alpha}[u,w]|
\le2C_n\left(
q_{H_n}[u]^{1/2}q_{H_n}[w]^{1/2}
+q_{H_n}[u]^{1/2}\|w\|
+\|u\|q_{H_n}[w]^{1/2}
\right).
\tag{6}
$$
This is a signed weak form bound, uniform in the sixteen charges at fixed rank. It is not an estimate for multiplication by $|M_{n,\alpha}|$. The pinned derivation uses the full-kernel reduced Hardy theorem and zero-mode graph norms; those are analytic inputs, not proved again by the arithmetic check accompanying this attempt.

Second, the actual hard form is
$$
\mathcal M_{\mathrm{hard},\alpha}
=\mathcal M_{\mathrm{bare},\alpha}-\mathcal S_\alpha,
\qquad \|\mathcal S_\alpha\|\le\mathfrak S_N.
\tag{7}
$$
This is the bounded compact-soft transfer from the [joint-inertia-source attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/compact-current-transfer.md). The ordinary hard projections $C_a=1-P_{n_a,N^{-3}}$ need not commute with $H$, $\Pi_N$, or $\Phi_N$. Equation (7) is a form identity on the whole canonical form domain, so those commutations are unnecessary.

Third, the [soft-current cancellation theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md#paying-the-source-at-all-ranks) supplies the complete source budget
$$
r_N\le C_B\left(C_*^{-7/4}N^{-3/2}
+C_*^{-1}N^{-32/7}\right).
\tag{8}
$$
It explicitly fixes the intrinsic child responses before the external floor and permits further enlargement. It also supplies the leading hard current, after its full soft and source debts are paid. The same forest has the near-isometric capture proved below. No term from the inherited connection or discarded-channel feedback is removed from (8).

## Summing the charge-scale envelope over the actual forest

Put $E[u]=q_H[u]$. Tensor (6) with the actual spectators and retain the graded child curvature operators. The grading operators are unitary and commute with the component Hamiltonians, so they preserve the norms in (6). For a pattern with $k\le N/2$ children, Cauchy--Schwarz gives
$$
\sum_aq_{H_a}[u]^{1/2}q_{H_a}[w]^{1/2}
\le E[u]^{1/2}E[w]^{1/2},
$$
$$
\sum_aq_{H_a}[u]^{1/2}\|w\|
\le\sqrt k\,E[u]^{1/2}\|w\|.
$$
Applying Cauchy--Schwarz once more to the direct sum and label integral gives the same inequalities with the full norms. Consequently,
$$
|\mathcal M_{\mathrm{bare},\alpha}[u,w]|
\le\widehat C_N\left(
E[u]^{1/2}E[w]^{1/2}
+E[u]^{1/2}\|w\|+\|u\|E[w]^{1/2}
\right).
\tag{9}
$$
There is no column-count factor and no dependence on a particular pattern.

The hard current is
$$
\mathcal J_\alpha(u)=
\operatorname{Re}\mathcal M_{\mathrm{hard},\alpha}[u\Gamma_\alpha,u].
\tag{10}
$$
The same bounds apply after the original charge average, if that convention is used. In particular, if $u-w=z$, bilinearity gives two mixed terms controlled by (9), together with a soft debit at most
$$
\mathfrak S_N\|z\|(\|u\|+\|w\|).
\tag{11}
$$
Right Clifford multiplication preserves all norms in these estimates. This is why a signed current can be transferred without estimating its absolute multiplication density.

## The natural-window spectral step

For any $\Lambda\ge4q^2$, set $u=\Pi_\Lambda\eta$ and $w=(1-\Pi_\Lambda)\eta$. Strong commutation of $T_\alpha$ with $H=T_\alpha^2$, and commutation with the right action, give
$$
T_\alpha u=qu\Gamma_\alpha+\Pi_\Lambda e_\alpha.
\tag{12}
$$
On the high spectral subspace,
$$
|T_\alpha-q\Gamma_\alpha|\ge\sqrt\Lambda-q\ge q,
\qquad
\frac{|T_\alpha|}{|T_\alpha-q\Gamma_\alpha|}
\le\frac{\sqrt\Lambda}{\sqrt\Lambda-q}\le2.
$$
Thus
$$
\|w\|\le r_N/q,\qquad E[w]^{1/2}\le2r_N,\qquad
E[u]^{1/2}\le E[\eta]^{1/2}\le q+r_N.
\tag{13}
$$
For sufficiently large $N$, $r_N\le q$ and $q\le1$. Applying (9)--(11) to the two mixed current terms yields
$$
\boxed{
\frac{|\mathcal J_\alpha(\eta)-\mathcal J_\alpha(u)|}{q}
\le C\left(\widehat C_N\frac{r_N}{q}
+\mathfrak S_N\frac{r_N}{q^2}\right).
}
\tag{14}
$$
The extra factor $q^{-1}$ in the soft term is retained. Omitting it would incorrectly apply a charge-scale estimate to a merely bounded operator.

On the bounded spectral range, (12) can be multiplied by $T_\alpha+q\Gamma_\alpha$; this does not differentiate the original residual. Therefore
$$
\|(H-q^2)u\|\le(\sqrt\Lambda+q)r_N,\qquad
u\in D(H),\qquad \|Hu\|\le\Lambda\|u\|.
\tag{15}
$$
For $\Lambda_N=2B/N$, the original window ensures
$$
4q^2\le\Lambda_N\le(4B/A)q^2.
\tag{16}
$$
Hence (15) is $O_{A,B}(qr_N)$, rather than an error with a growing spectral-cutoff factor.

Substituting the actual floor (4) into both terms of (8) gives
$$
r_N\le C_B\left(
G_N^{-7/4}N^{-5}+G_N^{-1}N^{-46/7}\right)
=O_B(G_N^{-1}N^{-5}).
\tag{17}
$$
Since $\widehat C_N,\mathfrak S_N,\mathfrak D_N\le G_N$, equations (14) and (17) give
$$
\frac{|\mathcal J_\alpha(\eta)-\mathcal J_\alpha(u)|}{q}
=O_{A,B}(N^{-4}).
\tag{18}
$$
The original soft Ward source debt $\mathfrak D_Nr_N/q$ also tends to zero. The complete hard-current theorem therefore still applies at this regenerated floor.

## The graph gate, applied after the spectral step

Use the product theorem already proved in the [preceding graph-source construction](https://github.com/TheorySwampland/research-atlas-cache/blob/cba923a5636356a5f0438e3a6fdda3e0636e457b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-full-ward-commuting-pairs/work/graph-source-regularization.md#a-joint-smooth-product-on-the-total-hamiltonian-graph). Write
$$
d_n=n^2-1,\quad \alpha_n=\frac2{d_nn^{1/3}},\quad
\sigma_n=(1+|y_n|^2)^{1/2},\quad
\epsilon_{N,n}=\zeta_N\alpha_n n/N,\qquad
\Phi_\pi=\prod_{a\in\pi}\chi_{\epsilon_{N,n_a}}(y_a).
\tag{19}
$$
These gates depend only on their own child coordinates. They are different from the coupled product Ward gate in the companion note.

For $f\in D(H)$, define
$$
S[f]=3\|Hf\|+7E[f]^{1/2}+20\|f\|.
$$
The established product estimates are
$$
\Phi D(H)\subset D(H),\qquad
\|[H,\Phi]f\|\le(59/128)\zeta_NS[f],\qquad
\|(1-\Phi)f\|\le2^{-31}\zeta_N^2S[f].
\tag{20}
$$
No component Hamiltonian is commuted through its own gate. The disjoint-coordinate product has no mixed-coordinate Laplacian term.

For $u=\Pi_N\eta$, equations (13), (15), and (16) give $S[u]=O_{A,B}(1)$. Put $z=(1-\Phi)u$. Positivity of $H$ gives
$$
\|z\|=O_{A,B}(\zeta_N^2),\qquad
E[z]\le \|z\|\|Hz\|
\le2^{-31}\zeta_N^2S[u]
\left(\|Hu\|+(59/128)\zeta_NS[u]\right).
\tag{21}
$$
As $\zeta_N\le C_Aq^2$ for sufficiently large $N$,
$$
E[z]^{1/2}=O_{A,B}(\zeta_Nq),\qquad
E[\Phi u]^{1/2}=O_{A,B}(q).
\tag{22}
$$
The charge equation for $u-z$ and the Hamiltonian product rule now give
$$
\max_\alpha\|T_\alpha v_N-qv_N\Gamma_\alpha\|
\le r_N+C_{A,B}\zeta_Nq,
\tag{23}
$$
$$
\|(H-q^2)v_N\|
\le C_{A,B}(qr_N+\zeta_N).
\tag{24}
$$
Equations (4) and (17) show that both relative errors in (23)--(24) are
$$
O_{A,B}(G_N^{-1}N^{-9/2}).
\tag{25}
$$
In particular, the Hamiltonian estimate does not rely on $\eta$ initially belonging to $D(H)$.

Applying (9)--(11) with (21)--(22) gives the additional gate-current error
$$
\frac{|\mathcal J_\alpha(u)-\mathcal J_\alpha(v_N)|}{q}
\le C_{A,B}\left(\widehat C_N\zeta_N
+\mathfrak S_N\zeta_N^2/q\right)
=O_{A,B}(N^{-6}).
\tag{26}
$$
Combining (18) and (26) proves the asserted current transfer.

For precision, let $g_n$ be the full inertia minimum, including zero, and set
$$
\delta_{N,n}=2^{-42}\epsilon_{N,n}^2n^{-15},\qquad
K_{N,n}=2^{22}\epsilon_{N,n}^{-1}n^{19/2}.
$$
The scalar product vanishes whenever any child satisfies
$$
g_n(y_n)\le
\frac{\delta_{N,n}}{d_n}\sigma_n^{-2}
\exp[-K_{N,n}\sigma_n].
\tag{27}
$$
This gives simultaneous inner-good support without commuting a spectral projection through a position cutoff.

## Norm capture and normalization

The [original adaptive forest estimate](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/adaptive-forest-frame.md#ordinary-graph-estimate), equation (15), states
$$
\|f\|^2-\|F_Nf\|^2
\le C\frac{N^{11/2}}{\mathfrak R_N}q_{H_N}[f]
+C\left(
\frac{N^{11/2}}{\mathfrak R_N}
+\frac{N^{11}}{\mathfrak R_N^2}
+\frac{N^{83/2}}{\mathfrak R_N^3}
\right)\|f\|^2.
\tag{28}
$$
The companion [norm-capture correction](norm-capture.md) verifies that this is the very same full forest used in (2); later current corrections did not replace its analysis map.

Apply (28) to the normalized original physical columns, with their exact energy $q^2$. At the present floor $\mathfrak R_N\ge G_NN^{255/14}$, one gets
$$
1-\|\eta\|^2
\le C_B\left(
G_N^{-1}N^{-89/7}
+G_N^{-2}N^{-178/7}
+G_N^{-3}N^{-92/7}\right)
\le C_BG_N^{-1}N^{-89/7}.
\tag{29}
$$
The energy-bearing term is smaller than the first term displayed.

The spectral projection is orthogonal, so its squared norm loss is $\|w\|^2$, not merely $2\|w\|$. For the norm estimates one can use $\|w\|\le2r_N/\sqrt{\Lambda_N}$ instead of the weaker bound in (13). Also $\|Hu\|\le\Lambda_N$ and $E[u]\le\Lambda_N$ imply $S[u]=O_B(1)$. Thus the constants in the norm loss and spectral leakage do not require the lower window endpoint $A$. The scalar graph gate is a contraction and
$$
\|u\|^2-\|\Phi u\|^2
=\langle u,(1-\Phi^2)u\rangle
\le2\|u\|\|(1-\Phi)u\|.
$$
Equations (13), (17), (21), and (29) consequently give
$$
\boxed{
1-\|v_N\|^2
\le C_B\left(G_N^{-1}N^{-89/7}
+G_N^{-2}N^{-9}+G_N^{-2}N^{-12}\right).
}
\tag{30}
$$
This tends to zero even if the intrinsic constants grow faster than every power of $N$. In particular $\|v_N\|\ge1/2$ eventually. Dividing (23)--(24) by this norm preserves (25).

The current is quadratic, so
$$
\mathcal J_\alpha(\psi_N)
=\mathcal J_\alpha(v_N)/\|v_N\|^2
=q/3+o(q).
\tag{31}
$$
The normalization uses the capture of the entire forest. It gives no lower bound for an individual hard child, a chosen terminal pattern, or a prescribed family of patterns.

Finally, $\Pi_Nu=u$, while $v_N-u=-z$. Hence
$$
\|\mathbf1_{(\Lambda_N,\infty)}(H)\psi_N\|
\le\|z\|/\|v_N\|
=O_B(G_N^{-2}N^{-12}),
\tag{32}
$$
which proves the squared leakage claim. This estimate is made after gating; no final spectral projection is applied.

## What this changes in the remaining problem

The large auxiliary cutoff in the previous graph-source construction is not intrinsic. Paying the fixed-rank charge-envelope constant in the original external floor allows one to work inside the physical parent mass scale before the joint scalar gate. The complete canonical coefficient has asymptotically full norm, so normalization does not consume the source errors.

The normalized vectors still arise only under the hypothesis of an original exact positive physical eigenstate. A first-order or Hamiltonian residual, however small, cannot turn them into exact point spectrum. Also, the scalar gate need not preserve a sharply bounded spectral subspace, and the natural spectral projection need not preserve spatial support; the ordered construction and leakage estimate are essential.

No position moment has been added. In particular, a small Hamiltonian graph residual does not by itself control a weak commutator against an unbounded linear-radius primitive. That remaining term is displayed explicitly in the companion whole-product Ward calculation.

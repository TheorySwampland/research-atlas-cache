# A common-radius quartic graph gate with complete linear-source control

## Result

The preceding smooth quartic gate controlled the charge and Hamiltonian graphs, but its independent child widths did not pay a linear primitive belonging to a different child or a free center. A common physical radius resolves that problem. The new estimates simultaneously control the full Hamiltonian commutator with one radius, the charge commutator with three half powers of the radius, and the deleted vector with two radii. No position moment is assumed.

On any terminal pattern let

$$
T_\alpha^2=H=H_c+\sum_aH_a
=-\frac12\Delta+V+W\ge0,
\qquad \sum_an_a\le N,\quad n_a\ge2.
\tag{1}
$$

The coordinates are the original physical child coordinates $X_a$ and the free-center coordinates $Z$ normalized for the constant canonical kinetic metric. Put

$$
\rho^2=1+|Z|^2+\sum_a|X_a|^2,
\qquad B_N=4\sqrt2N^{3/2},
$$
$$
\mathcal G_N[u]=q_H[u]+(B_N+1)\|u\|^2,
$$
$$
\mathcal D_N[u]^2
=24\|Hu\|^2+96q_H[u]+768N^4\|u\|^2.
\tag{2}
$$

For each child retain the original native normalization

$$
d_n=n^2-1,\quad s_n^2=d_nn^{-1/3},\quad X_a=s_{n_a}y_a,
\qquad p_a=\frac{U_{n_a}(y_a)}{|y_a|^2},
\tag{3}
$$

with $p_a(0)=0$. The scalar $p_a$ is continuous and homogeneous of degree two; no smoothness at the child origin is assumed.

For every $0<\epsilon\le1$ there is a scalar globally smooth multiplier $0\le\Phi_\epsilon\le1$, invariant under the original color actions and spatial rotations, such that

$$
\boxed{
\begin{aligned}
\|\rho[H,\Phi_\epsilon]u\|
&\le\frac\epsilon6\mathcal D_N[u],
&&u\in D(H),\\
\|\rho^{3/2}[T_\alpha,\Phi_\epsilon]u\|
&\le\frac\epsilon{16}\mathcal G_N[u]^{1/2},
&&u\in Q(H),\\
\|\rho^2(1-\Phi_\epsilon)u\|
&\le2^{-15}\frac{\epsilon^2}{N^2}\mathcal D_N[u],
&&u\in D(H).
\end{aligned}}
\tag{4}
$$

The multiplier preserves both original domains. The form-level radius approximation is

$$
\boxed{
\int\rho^2(1-\Phi_\epsilon^2)|u|^2
\le2^{-15}\frac{\epsilon^2}{N^2}\mathcal G_N[u].
}
\tag{5}
$$

These estimates include every child rank $n\ge2$, the full direct sum and continuous label integrations, and unrestricted free-center positions. They do not use an operator-norm cap or a spatial radius cutoff.

Here is the exact support. Set

$$
\eta_a=\epsilon\sqrt{n_a/N},\qquad
\delta_a=2^{-16}\frac{\eta_a^2}{N^2},\qquad
K_a=2^{12}\frac{n_a}{\eta_a}.
\tag{6}
$$

Then $\Phi_\epsilon=1$ if every $p_a\ge\delta_a\rho^{-3}$, while

$$
\boxed{
\Phi_\epsilon=0\quad\hbox{if any}\quad
p_a\le\delta_a\rho^{-3}\exp(-K_a\rho^2).
}
\tag{7}
$$

The exponential width is the cost of simultaneously paying the entire linear primitive and the original graph source. It is not a claim that the entire retained region has a uniform positive quartic lower bound.

## Pinned inputs and the original domain

The source remains the same unit at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The [published smooth quartic theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source/work/smooth-quartic-source-gate.md), equations (8), (11), and (19)--(21), proves

$$
\int p_n^{-1}|v|^2\le d_n^{-1}\|\nabla_yv\|^2,
\qquad
\int p_n^{-2}|v|^2\le\frac{25}{18d_n^2}\|\Delta_yv\|^2,
\tag{8}
$$
$$
|\nabla_y\log p_n|^2\le\frac{8d_n}{np_n},
\qquad |\Delta_y\log p_n|\le\frac{10nd_n}{p_n}.
\tag{9}
$$

The Euclidean estimates in (8) hold for arbitrary Hilbert-valued multiplicity, before imposing physical constraints. The energy and graph upgrades below use the original physical nonnegativity in (1). Compact smooth physical vectors are an operator core for the original realization. No boundary condition is added at the commuting cone.

The original canonical decomposition and its total primitive are those in [stopped-child-current.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-child-current.md) and [stopped-soft-current-cancellation.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md). The full-radius normalization and two-function IMS estimate were already used in the [common-radius inertia Ward theorem](https://github.com/TheorySwampland/research-atlas-cache/tree/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius). We derive the stronger graph estimate needed here explicitly.

## 1. Full physical graph damping, including the centers

Let $D$ be the number of actual kinetic coordinates. A terminal reduction has $D\le9(N^2-1)$. The full physical Yukawa bound is

$$
\|W(X,Z)\|
\le4\sqrt2\sum_a\sqrt{n_a(n_a^2-1)}\,|X_a|
\le B_N\rho.
\tag{10}
$$

The original scalar quartic satisfies

$$
\Delta_{X_a}V_a=16n_a|X_a|^2,
\qquad \Delta V\le16N\rho^2.
\tag{11}
$$

Indeed $V_a=d_nn^{1/3}U_n$, $\Delta_yU_n=16d_n|y|^2$, and $s_n^2=d_nn^{-1/3}$. The coordinate change gives exactly (11), including its physical factor $n$.

The scalar sine/cosine partition with $m_0=\rho^{-1/2}$ gives

$$
\|\nabla(m_0u)\|^2\le2\mathcal G_N[u],
\qquad
\int\rho^{-1}|\nabla u|^2\le4\mathcal G_N[u].
\tag{12}
$$

For completeness, the squared derivative sum of $m_0$ and $\sqrt{1-m_0^2}$ is $(\rho+1)/(4\rho^4)\le1/2$, so the physical IMS debit is at most $\|u\|^2/4$. Physical nonnegativity of the complementary localized vector and $\|W\|/\rho\le B_N$ prove the first inequality. Expanding $m_0\nabla u$ proves the second. Neither assertion requires an undamped kinetic norm.

For $H_b=-\Delta/2+V$, integration by parts on the compact physical core gives

$$
\|H_bv\|^2
=\frac14\|\Delta v\|^2+\|Vv\|^2
+\int V|\nabla v|^2-\frac12\int(\Delta V)|v|^2.
$$

Using $H_b=H-W$, (10)--(11), and $V\ge0$ yields

$$
\frac14\|\Delta v\|^2+\|Vv\|^2
\le2\|Hv\|^2+(2B_N^2+8N)\|\rho v\|^2.
\tag{13}
$$

Put $m=\rho^{-1}$. The actual canonical kinetic dimension is either zero or at least nine; in the zero-dimensional case all derivative assertions are trivial. Otherwise

$$
|\nabla m|\le\rho^{-2},\qquad |\Delta m|\le D\rho^{-3},
$$
$$
H(mu)=mHu-\nabla m\cdot\nabla u-\tfrac12(\Delta m)u.
$$

Equation (12) and the three-term square inequality give

$$
\|H(mu)\|^2
\le3\|Hu\|^2+12q_H[u]
+[12(B_N+1)+3D^2/4]\|u\|^2.
$$

Apply (13) to $mu$. The resulting coefficient of $\|u\|^2$ is

$$
96(B_N+1)+6D^2+8B_N^2+32N\le768N^4.
$$

This last bound follows for all $N\ge2$ from $B_N\le6N^2$, $B_N^2=32N^3$, and $D\le9N^2$:

$$
6D^2+8B_N^2+96B_N+32N+96
\le(486+128+144+4+6)N^4.
$$

Consequently

$$
\boxed{
\|\Delta(\rho^{-1}u)\|^2
+4\|V\rho^{-1}u\|^2
\le\mathcal D_N[u]^2.
}
\tag{14}
$$

This is proved first on the original compact operator core. Applying the estimate to graph-Cauchy differences and using distributional limits extends it to all $D(H)$. In particular it supplies the missing full-coordinate graph control without first assuming $\rho u\in L^2$.

## 2. Mixed transverse moments in physical coordinates

After the change $X_a=s_ny_a$, (8) becomes

$$
\int p_a^{-1}|v|^2\le n^{-1/3}\|\nabla_{X_a}v\|^2,
\qquad
\int p_a^{-2}|v|^2\le\frac{25}{18}n^{-2/3}\|\Delta_{X_a}v\|^2.
\tag{15}
$$

These estimates can be applied to every component of the **full** gradient of $v$, including other children and centers. The frozen-anchor proof differentiates only the child variables in the right side; it never differentiates a spectral projector in an anchor variable. Fourier transformation in all physical coordinates gives

$$
\sum_j\|\nabla_{X_a}\partial_jv\|^2\le\|\Delta v\|^2,
\qquad \|\Delta_{X_a}v\|\le\|\Delta v\|.
\tag{16}
$$

In particular (12), (14)--(16) imply

$$
\boxed{
\begin{aligned}
\int\frac{|u|^2}{\rho p_a}
&\le2n_a^{-1/3}\mathcal G_N[u],\\
\int\frac{|u|^2}{\rho^2p_a^2}
&\le2n_a^{-2/3}\mathcal D_N[u]^2,\\
\int\frac{|\nabla u|^2}{\rho^2p_a}
&\le3n_a^{-1/3}\mathcal D_N[u]^2.
\end{aligned}}
\tag{17}
$$

For the last inequality use $v=\rho^{-1}u$ and

$$
p_a\le\frac{d_n}{2n}|y_a|^2
=\frac{|X_a|^2}{2n^{2/3}},\qquad
\frac{p_a}{\rho^2}\le\frac1{2n^{2/3}}.
$$

Expanding $\rho^{-1}\nabla u=\nabla v-u\nabla(\rho^{-1})$ gives the coefficient

$$
2n^{-1/3}+\frac{25}{18}n^{-4/3}
\le\frac{97}{36}n^{-1/3}<3n^{-1/3}.
$$

The first line of (17) is a form-domain assertion. The other two use the original operator graph. All singular multipliers are interpreted by monotone truncation, followed by the core closure just described.

## 3. The common-radius smooth product

Choose a fixed smooth nondecreasing $f:\mathbb R\to[0,1]$ equal to zero on $(-\infty,0]$ and one on $[1,\infty)$, with $|f'|\le4$, $|f''|\le24$. For $p_a>0$ put

$$
z_a=\frac{\log(\delta_a\rho^{-3}/p_a)}{K_a\rho^2},
\quad \theta_a=\frac\pi2 f(z_a),
\quad \chi_a=\cos\theta_a,
\quad \Phi=\prod_a\chi_a.
\tag{18}
$$

Set $\theta_a=\pi/2$ where $p_a=0$. At each point of this zero set the inner threshold in (7) is positive on a neighborhood. Thus $\chi_a$ is identically zero nearby, including at $X_a=0$. Every factor and the product are globally smooth despite the possible directional nonsmoothness of $p_a$ at zero. The empty product is one.

Write $b=\log p_a$ and $\ell=\log\rho$. Since $p_a$ is homogeneous of degree two in its physical child coordinates,

$$
\nabla\ell\cdot\nabla b=2/\rho^2.
\tag{19}
$$

Equations (9) in physical variables read

$$
|\nabla b|^2\le\frac{8n^{-2/3}}{p_a},
\qquad |\Delta b|\le\frac{10n^{4/3}}{p_a}.
$$

On the transition $0<z_a<1$, where $p_a<\delta_a\rho^{-3}$,

$$
\nabla z_a
=-\frac{\nabla b}{K_a\rho^2}
-\left(\frac3{K_a\rho^2}+2z_a\right)\nabla\ell.
$$

As $K_a\ge3$, define

$$
b_a=\frac{\sqrt8\,n_a^{-1/3}}{K_a}+3\sqrt{\delta_a}.
$$

The radial term is paid using the actual transition condition, giving

$$
|\nabla\theta_a|\le\frac{8b_a}{\rho^2\sqrt{p_a}}.
\tag{20}
$$

The exact differentiated logarithmic width is

$$
\Delta z_a
=-\frac{\Delta b}{K_a\rho^2}
-\left(\frac3{K_a\rho^2}+2z_a\right)\Delta\ell
+\left(\frac{12}{K_a\rho^2}+4z_a\right)|\nabla\ell|^2
+\frac8{K_a\rho^4}.
$$

Using $|\Delta\ell|\le D/\rho^2$ and $|\nabla\ell|\le\rho^{-1}$ shows

$$
|\Delta\theta_a|\le\frac{c_a}{\rho^2p_a},
\quad
c_a=\frac{80n_a^{4/3}}{K_a}
+240N^2\delta_a+48b_a^2.
\tag{21}
$$

Here $8(3D+12)\le240N^2$, and $p_a\le\delta_a$ converts the radial remainder into the same reciprocal weight. Thus every center derivative and every cross-child derivative has been retained.

The parameters (6) have the two uniform calibrations

$$
\boxed{
b_an_a^{-1/6}\le\eta_a/128,
\qquad c_an_a^{-1/3}\le\eta_a/32,
\qquad \sum_a\eta_a^2\le\epsilon^2.
}
\tag{22}
$$

For the first, $n\ge2$ gives $\sqrt8n^{-3/2}\le1$, so its coefficient is at most

$$
\frac1{4096}+\frac3{512}=\frac{25}{4096}<\frac1{128}.
$$

For the second, the three terms in (21) are at most

$$
\left(\frac{80}{4096}+\frac{15}{4096}
+\frac{12}{4096}\right)\eta_a
=\frac{107}{4096}\eta_a<\frac1{32}\eta_a.
$$

We used only $0<\eta_a\le1$ and $\sum_an_a\le N$. There is no rank scan.

## 4. Product Hessian control without a child-count loss

For $P(\theta)=\prod_a\cos\theta_a$, $0\le\theta_a\le\pi/2$, the exact product identities give

$$
|DP|^2\le1,
\qquad \|D^2P\|_{\rm op}\le1+\sqrt2<5/2.
\tag{23}
$$

The first squared norm is the sum of the products representing exactly one failed factor, hence at most one. The Hessian diagonal is $-P I$. The squared Frobenius norm of its off-diagonal part is

$$
2\sum_{a<b}\sin^2\theta_a\sin^2\theta_b
\prod_{c\ne a,b}\cos^2\theta_c\le2,
$$

the corresponding exactly-two-failure sum. This proves the second estimate. Both are finite-product identities for arbitrary numbers of children.

The chain rule remains valid when all angles share $\rho$. It gives

$$
|\nabla\Phi|^2\le\sum_a|\nabla\theta_a|^2,
\quad
|\Delta\Phi|\le
\left(\sum_a|\Delta\theta_a|^2\right)^{1/2}
+\frac52\sum_a|\nabla\theta_a|^2.
\tag{24}
$$

Define $B=\sum_ab_a^2n_a^{-1/3}$ and $C=\sum_ac_a^2n_a^{-2/3}$. Equations (17), (20)--(24) give

$$
\frac{\|\rho[H,\Phi]u\|}{\mathcal D_N[u]}
\le8\sqrt3\sqrt B+\frac{\sqrt2}{2}\sqrt C+80\sqrt2 B.
$$

The three terms respectively pay the full first derivative, the angle Laplacians, and the mixed angle Hessian. From (22), $B\le\epsilon^2/128^2$ and $C\le\epsilon^2/32^2$. Therefore

$$
8\sqrt3\sqrt B+\frac{\sqrt2}{2}\sqrt C+80\sqrt2 B
\le\left(\frac18+\frac3{128}+\frac{15}{2048}\right)\epsilon
=\frac{319}{2048}\epsilon<\frac\epsilon6.
\tag{25}
$$

This proves the graph commutator in (4). The first line of (17) and the exact physical charge symbol give

$$
\begin{aligned}
\|\rho^{3/2}[T_\alpha,\Phi]u\|^2
&=\frac12\int\rho^3|\nabla\Phi|^2|u|^2\\
&\le64B\mathcal G_N[u]
\le\frac{\epsilon^2}{256}\mathcal G_N[u].
\end{aligned}
\tag{26}
$$

On the bad set of child $a$,

$$
\rho^2\le\frac{\delta_a}{\rho p_a},
\qquad \rho^4\le\frac{\delta_a^2}{\rho^2p_a^2}.
$$

Since $1-\Phi^2$ and $(1-\Phi)^2$ are bounded by the sum of the bad-set indicators, (17) gives (5) and

$$
\|\rho^2(1-\Phi)u\|^2
\le2\sum_a\delta_a^2n_a^{-2/3}\mathcal D_N[u]^2
\le2^{-31}\frac{\epsilon^4}{N^4}\mathcal D_N[u]^2.
$$

This is slightly stronger than the last line of (4). All estimates are initially core calculations. Graph or charge-core approximation, closedness of multiplication by $\rho$, and the original closed realizations extend them to their displayed domains. No differentiation of a source residual is involved.

## 5. The complete linear Ward flux is paid

The actual total radial Clifford primitive is

$$
Y_\alpha=i[T_\alpha,(\rho^2-1)/2],
\qquad Y_\alpha^2=(\rho^2-1)I/2.
\tag{27}
$$

It includes every interacting child and every free center, with the original graded convention. Let $F=\Phi^2$. The finite-product identity

$$
|D_\theta F|^2\le4F(1-F)\le1
$$

implies the same gradient estimate as in (24). For any original linear primitive $B$ with $B^2\preceq\rho^2I/2$, including the total $Y_\alpha$, each child primitive, and the center primitive,

$$
\int\rho\|B\nabla F\|^2|u|^2
\le\frac{\epsilon^2}{256}\mathcal G_N[u].
\tag{28}
$$

The original full Ward flux is

$$
R_{F,B}[u,v]=\frac i2\int
\left[(\nabla u)^*\!\cdot\nabla F\,Bv
-u^*B\nabla F\!\cdot\nabla v\right].
$$

Weighted Cauchy--Schwarz with (12), (28) proves the absolutely convergent form bound

$$
\boxed{
|R_{F,B}[u,v]|
\le\frac\epsilon8\mathcal G_N[u]^{1/2}\mathcal G_N[v]^{1/2}.
}
\tag{29}
$$

This is the full product flux. It is not a collection of independent-child statements with unpaid cross derivatives. For an actual normalized low-energy coefficient with $q_H[u]=O(N^{-1})$, (29) is $O(\epsilon N^{3/2})$, hence $O(\epsilon N^2)$ relative to a mass-window charge $q\asymp N^{-1/2}$. It also applies to each actual hard row after its actual charge debit is included; no projection is commuted through the multiplier.

Equation (29) does not make the retained good primitive bounded. The Hamiltonian Ward form remains present unless it is independently paid by the actual source argument. The next section states exactly what the new graph and radius bounds add to such an argument.

## 6. Ordered transfer of the actual charge and Hamiltonian sources

Suppose an actual coefficient $u\in D(H)$ obeys

$$
T_\alpha u=uQ_\alpha^{\rm in}+e_\alpha,
\qquad Hu=uK^{\rm in}+h,
\tag{30}
$$

where the right actions are unchanged and commute with scalar multiplication in the canonical coordinates. This includes original finite Clifford multiplets and maps from a whole input spectral band. For $u'=\Phi u$, the exact ordered sources are

$$
e_\alpha'=\Phi e_\alpha+[T_\alpha,\Phi]u,
\qquad h'=\Phi h+[H,\Phi]u.
\tag{31}
$$

Consequently the added source errors have the actual weights

$$
\|\rho^{3/2}(e_\alpha'-\Phi e_\alpha)\|
\le\frac\epsilon{16}\mathcal G_N[u]^{1/2},
\qquad
\|\rho(h'-\Phi h)\|
\le\frac\epsilon6\mathcal D_N[u].
\tag{32}
$$

The inherited residuals have not been removed, differentiated, or replaced by homogeneous child eigen-equations.

The full linear primitive commutes with the scalar gate. Suppose its original residual pairing is defined by the actual weighted source module, as in the [published complete radial primitive theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source/work/weighted-canonical-gram.md#7-the-total-radial-clifford-primitive-is-a-controlled-exception). Then the new pairing is defined by the same weighted duality and

$$
\begin{aligned}
\langle Yu',e_\alpha'\rangle_{\rm dual}
-\langle Yu,e_\alpha\rangle_{\rm dual}
={}&-\langle Y(1-\Phi^2)u,e_\alpha\rangle\\
&+\langle\rho^{-1}Y\Phi u,
\rho[T_\alpha,\Phi]u\rangle.
\end{aligned}
\tag{33}
$$

The first term on the right is an ordinary $L^2$ pairing, because the deleted vector has the two-radius bound in (4). The second is a legitimate weighted pairing on ordinary input vectors. In particular

$$
\boxed{
\begin{aligned}
|\langle Yu',e_\alpha'\rangle_{\rm dual}
-\langle Yu,e_\alpha\rangle_{\rm dual}|
\le{}&2^{-14}\frac{\epsilon^2}{N^2}
\mathcal D_N[u]\,\|e_\alpha\|\\
&+\frac\epsilon{16\sqrt2}\|u\|\mathcal G_N[u]^{1/2}.
\end{aligned}}
\tag{34}
$$

Right Clifford factors of norm one can be included without changing the estimate. Replacing $e_\alpha$ and $[T_\alpha,\Phi]$ by $h$ and $[H,\Phi]$ gives the stronger-domain Hamiltonian-source transfer

$$
\boxed{
\begin{aligned}
|\langle Yu',h'\rangle_{\rm dual}
-\langle Yu,h\rangle_{\rm dual}|
\le{}&2^{-14}\frac{\epsilon^2}{N^2}
\mathcal D_N[u]\,\|h\|\\
&+\frac\epsilon{6\sqrt2}\|u\|\mathcal D_N[u].
\end{aligned}}
\tag{35}
$$

This second statement applies when the original Hamiltonian residual pairing has actually been constructed; it is not obtained by differentiating a first-order forced source. The new content is that the same exact quartic support (7), the original graph source, and the complete linear-source pairing can now be retained together.

## 7. A genuine whole-band source operation

Let $J$ be an actual map from an original physical band into the canonical $D(H)$, with $\|J\|\le1$ and $\|HJ\|=O_B(N^{-1})$. The published quartic graph isometry is one such input; the smoothly filtered weighted canonical module is another after its actual Hamiltonian defect is paid. Apply the multiplier **after** that fixed input map:

$$
Z_\epsilon=\Phi_\epsilon J.
\tag{36}
$$

The estimates above hold in operator norm with
$\mathcal D_N[J]=O_B(N^2)$ and $\mathcal G_N[J]^{1/2}=O_B(N^{3/4})$. Hence

$$
\boxed{
\begin{aligned}
\|\rho^2(Z_\epsilon-J)\|&=O_B(\epsilon^2),\\
\|\rho(HZ_\epsilon-Z_\epsilon K^{\rm in}-\Phi h_J)\|
&=O_B(\epsilon N^2),\\
\max_\alpha\|\rho^{3/2}(T_\alpha Z_\epsilon
-Z_\epsilon Q_\alpha^{\rm in}-\Phi e_{J,\alpha})\|
&=O_B(\epsilon N^{3/4}).
\end{aligned}}
\tag{37}
$$

The Gram loss relative to the input map is $O_B(\epsilon^2)$. For example, the symbolic parameter choice

$$
\epsilon_N=G_N^{-1}N^{-8},\qquad G_N\ge1,
\tag{38}
$$

gives respective new weighted errors

$$
O_B(G_N^{-2}N^{-16}),\qquad
O_B(G_N^{-1}N^{-6}),\qquad
O_B(G_N^{-1}N^{-29/4}).
\tag{39}
$$

These are uniform whole-band estimates, not estimates on selected columns. On the published graph isometry they preserve the already proved unweighted charge and Hamiltonian intertwining rates. On an actual weighted source module they also preserve the complete radial residual pairing, with the explicitly paid changes (34)--(35). A fixed near-normalized point witness therefore acquires (7) while retaining whichever full-root Ward source comparison was genuinely available before this operation.

No new band polar normalization is inserted in (36). An unweighted Gram inverse can fail to preserve the linear-primitive pairing, so this note does not infer that additional property for such an inverse. The nearly isometric map is itself the concrete source operation proved here. The prior spatial support is retained under multiplication, while an ensuing spectral purification would need its own support argument.

## 8. An absolute total-curvature change on the original graph

For a fixed original charge label, the exact curvature square is $M_{a,\alpha}^2=V_aI$, as in [physical-virial-domain.md](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-virial-domain.md). The odd child curvatures anticommute in the actual graded tensor product. Thus the complete unprojected curvature obeys

$$
M_{{\rm tot},\alpha}^2=VI.
$$

Writing $w=1-\Phi^2$, equations (4), (14) give a direct bound on its absolute deleted density:

$$
\begin{aligned}
\int w\sqrt V\,|u|^2
&\le\|\sqrt{V/\rho}\,u\|\,
\|\rho^{1/2}wu\|\\
&\le(\|V\rho^{-1}u\|\,\|u\|)^{1/2}
\,2\|\rho^2(1-\Phi)u\|.
\end{aligned}
$$

Consequently

$$
\boxed{
\int(1-\Phi^2)
\big|\langle u\Gamma_\alpha,M_{{\rm tot},\alpha}u\rangle\big|
\le\frac{2^{-14}}{\sqrt2}\frac{\epsilon^2}{N^2}
\mathcal D_N[u]^{3/2}\|u\|^{1/2}.
}
\tag{40}
$$

The same statement holds for any extra scalar density weight in $[0,1]$. Core approximation identifies this absolutely convergent local difference with the difference of the two original signed curvature forms on $u$ and $\Phi u$. This argument does not require the retained full curvature integral to converge absolutely.

On a normalized original graph-band coefficient, (40) is $O_B(\epsilon^2N)$, or $O_B(\epsilon^2N^{3/2})$ relative to $q\asymp N^{-1/2}$. In particular (38) gives the explicit relative error $O_B(G_N^{-2}N^{-29/2})$. This is a total-curvature transfer with an evaluated polynomial rank cost. It is not an identification of $\Phi C_a u$ with $C_a\Phi u$, nor an automatic replacement of $M_{{\rm tot},\alpha}$ by the nonlocal hard compression $\sum_aC_aM_{a,\alpha}C_a$.

## What remains open

The theorem supplies a globally smooth, all-rank quartic source cut with complete radial derivative payments. It does not prove that the remaining quartic region is empty, that it is spatially compact, or that a positive-energy point state is excluded. The retained inner threshold still decays with the full radius, and the unbounded good primitive must be handled by the actual full-root source mechanism. The explicit bounds above close the previous incompatibility between the quartic graph cut and that mechanism; they do not replace the latter by a pointwise potential comparison.

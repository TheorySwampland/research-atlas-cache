# Smooth quartic gates on the original form, graph, and whole-band source

## Result

The transverse quartic observer can be promoted to a genuine smooth source multiplier. The new ingredient is a second reciprocal moment proved by the same frozen-matrix geometry. It pays the full Hamiltonian commutator, at every rank and radius, with substantially smaller explicit rank factors than the earlier general-inertia gate.

For $n\ge2$, write

$$
d=n^2-1,\quad h=d^{-1},\quad D=9d,\quad
r=|y|,\quad\sigma=(1+r^2)^{1/2},
$$
$$
L_n=-h^2\Delta+2U_n+2\Phi_n\ge0,
\qquad U_n=\frac d{2n}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad \|\Phi_n(y)\|\le4\sqrt2r.
$$

The normalized quartic function is

$$
p_n(y)=U_n(y)/r^2\quad(r>0),\qquad p_n(0)=0.
\tag{1}
$$

It is continuous and homogeneous of degree two. It is smooth away from the origin, but smoothness of $p_n$ at the origin is not assumed. Define the original physical form and graph budgets

$$
\mathcal H_n[u]=q_{L_n}[u]+B_n\|u\|^2,
\qquad B_n=8\sqrt2+h^2/2<13,
$$
$$
\mathcal R_n[u]
=6\|L_nu\|^2+48h^2q_{L_n}[u]+400\|u\|^2.
\tag{2}
$$

Fix $0<\epsilon\le1$ and a radial exponent $1\le a\le2$. Set

$$
\delta=2^{-12}\epsilon^2/d,
\qquad K=2^{10}n/\epsilon.
\tag{3}
$$

There is a scalar $C^\infty$ multiplier $0\le\chi_{n,\epsilon,a}\le1$, invariant under color conjugation and $SO(9)$, with

$$
\boxed{
\begin{aligned}
\chi_{n,\epsilon,a}=1
&\quad\text{if }p_n\ge\delta\sigma^{-a},\\
\chi_{n,\epsilon,a}=0
&\quad\text{if }p_n\le
\delta\sigma^{-a}\exp(-K\sigma).
\end{aligned}}
\tag{4}
$$

It preserves the original physical Hamiltonian domain and satisfies

$$
\boxed{
\|[L_n,\chi_{n,\epsilon,a}]u\|
\le\frac38\epsilon\,\mathcal R_n[u]^{1/2},
\qquad u\in D(L_n),
}
\tag{5}
$$
$$
\boxed{
\|\sigma^{a-1}(1-\chi_{n,\epsilon,a})u\|
\le2^{-12}\sqrt2\,\epsilon^2\mathcal R_n[u]^{1/2}.
}
\tag{6}
$$

The parameter $a=1$ gives an unweighted graph approximation with outer potential condition $U_n\lesssim\delta r$ at large radius. The choice $a=2$ pays a full native radius weight in (6). These are two endpoints of the same proven family, not an assertion that the source lies in a fixed-radius ball.

There are also original-form estimates, including for a first-order forced source that is not known to belong to the Hamiltonian graph. For the original physical charge $Q_{n,\alpha}$ and the physical/native scaling

$$
X=s_ny,\quad s_n^2=dn^{-1/3},\qquad
L_n=\alpha_nH_n,\quad\alpha_n=\frac2{dn^{1/3}},
$$

one has

$$
\boxed{
\begin{aligned}
\|(1-\chi_{n,\epsilon,a})u\|^2
&\le2^{-12}\epsilon^2\mathcal H_n[u],\\
\|[Q_{n,\alpha},\chi_{n,\epsilon,a}]u\|^2
&\le\frac{\epsilon^2}{128n^{2/3}}\mathcal H_n[u].
\end{aligned}}
\tag{7}
$$

Thus (4) is an actual source cut, with a paid derivative, not a reinterpretation of the preceding bad-region current deletion.

## Pinned inputs

The source unit is unchanged at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The preceding [transverse quartic theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current/work/transverse-commutator-current.md) gives the frozen spectral cut and its exact harmonic variance coefficient. Its Euclidean, pre-energy estimate is

$$
\int p_n^{-1}|v|^2\le d^{-1}\|\nabla v\|^2.
\tag{8}
$$

The following physical estimates retain their already proved original domains:

$$
h^2\|\nabla(\sigma^{-1/2}u)\|^2\le\mathcal H_n[u],
\qquad u\in Q(L_n),
\tag{9}
$$
$$
h^4\|\Delta(\sigma^{-1}u)\|^2\le\mathcal R_n[u],
\qquad u\in D(L_n).
\tag{10}
$$

Equation (9) is the physical two-function IMS globalization. Equation (10) is the [original quartic graph regularity theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity/work/graph-regularity.md). It uses the original scalar quartic and full matrix Yukawa bound and does not require an upper position moment. Compact smooth physical vectors form the original operator core.

For the final whole-band application, the input is the [published compatible graph range](https://github.com/TheorySwampland/research-atlas-cache/blob/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current/work/compatible-graph-range.md). The new quartic multiplication is applied after that specific isometry. No spectral or Gram operator is commuted through a spatial multiplier.

## A second reciprocal quartic moment by transverse Rellich

The new Euclidean estimate is

$$
\boxed{
\int p_n^{-2}|v|^2
\le\frac{25}{18d^2}\|\Delta v\|^2
<\frac2{d^2}\|\Delta v\|^2,
\qquad v\in C_c^\infty(\mathbb R^{9d}).
}
\tag{11}
$$

All Euclidean estimates in this section hold for arbitrary Hilbert-valued multiplicity, before imposing any gauge condition.

Recall the exact cut from the preceding theorem. For a nonzero traceless Hermitian anchor $A$, with ordered eigenvalues $\lambda_j$, choose $k$ maximizing

$$
w_k(\lambda_{k+1}-\lambda_k),\qquad w_k=k(n-k).
$$

If $g=\lambda_{k+1}-\lambda_k>0$ and $w=w_k$, then

$$
\|A\|^2\le S_n w^2g^2,
\qquad
S_n=\frac2nH_{n-1}^{(2)}-\frac2{n^2}H_{n-1}
<\frac{10}{3n}.
\tag{12}
$$

Freeze $A$ and use the off-block entries of its eight partners as the normal variable $Z$. This normal space has real dimension $c=16w\ge16$. If
$S_A=\sum_{j=1}^8\|[A,B_j]\|^2$, then

$$
S_A\ge g^2|Z|^2.
$$

The ordinary Rellich inequality in $\mathbb R^c$, $c>4$, is

$$
\int |Z|^{-4}|v|^2
\le\frac{16}{c^2(c-4)^2}\int|\Delta_Zv|^2.
\tag{13}
$$

For completeness, weighted Hardy gives
$\int |Z|^{-2}|\nabla v|^2\ge(c-4)^2\int|Z|^{-4}|v|^2/4$.
Integration by parts then gives

$$
-\operatorname{Re}\int\Delta v\,\frac{\bar v}{|Z|^2}
=\int\frac{|\nabla v|^2}{|Z|^2}
+(c-4)\int\frac{|v|^2}{|Z|^4}
\ge\frac{c(c-4)}4\int\frac{|v|^2}{|Z|^4}.
$$

Cauchy--Schwarz proves (13). Shrinking a cutoff around $Z=0$ has vanishing second-derivative error because $c>4$, so compact smooth input need not vanish on the normal zero set.

Equations (12)--(13) imply

$$
\int\frac{\|A\|^4}{S_A^2}|v|^2
\le b_n\|\Delta_{B_1,\ldots,B_8}v\|^2,
\qquad
b_n=\frac{S_n^2}{256(4-1/(n-1))^2}.
\tag{14}
$$

Indeed the coefficient before the normal Laplacian is at most
$16S_n^2w^4/[c^2(c-4)^2]
=S_n^2/[256(4-1/w)^2]\le b_n$.
At each frozen anchor, Fourier transformation in all eight partner variables gives
$\|\Delta_Zv\|\le\|\Delta_{B_1,\ldots,B_8}v\|$.
The normal projection depends on the frozen anchor only; it is never differentiated.

Write $S=\sum_{i<j}\|[y_i,y_j]\|^2$ and
$S_i=\sum_{j\ne i}\|[y_i,y_j]\|^2$. Since $S_i\le S$,

$$
p_n^{-1}=\frac{2n}{d}\frac{r^2}{S}
\le\frac{2n}{d}\sum_{i=1}^9\frac{\|y_i\|^2}{S_i},
$$
$$
p_n^{-2}\le\frac{36n^2}{d^2}
\sum_{i=1}^9\frac{\|y_i\|^4}{S_i^2}.
\tag{15}
$$

The last coefficient is the ordinary nine-term Cauchy--Schwarz factor. The partner Laplacians obey

$$
\sum_{i=1}^9\|\Delta_{y_{\ne i}}v\|^2
\le8\|\Delta v\|^2.
\tag{16}
$$

To verify this, write the nine Fourier squared lengths as $t_i\ge0$ and $t=\sum_it_i$. Their symbols have squared sum
$\sum_i(t-t_i)^2=7t^2+\sum_it_i^2\le8t^2$.
Fubini, (14)--(16), and $nS_n<10/3$ now give

$$
\int p_n^{-2}|v|^2
\le\frac{288n^2b_n}{d^2}\|\Delta v\|^2
\le\frac{288(10/3)^2}{256\cdot9\,d^2}\|\Delta v\|^2
=\frac{25}{18d^2}\|\Delta v\|^2.
$$

This is a single all-rank estimate, with no rank scan or unevaluated geometric constant. The singular multiplier is interpreted by monotone truncation. The commuting locus is null, as already proved by the same frozen-anchor argument.

## Derivatives of the normalized original quartic

All derivatives in this section are taken where $r>0$, and logarithmic derivatives where $p_n>0$. The elementary Hermitian commutator inequality gives

$$
0\le U_n\le\frac d{2n}r^4,
\qquad 0\le p_n\le\frac d{2n}r^2.
\tag{17}
$$

Let $\mathcal F(y)=([y_i,y_j])_{i<j}$ in the real Hilbert--Schmidt product. One has
$\|D\mathcal F(y)z\|\le2r|z|$ and
$\|D^2\mathcal F(y)[z,z]\|\le2|z|^2$. Since
$U_n=d\|\mathcal F\|^2/(2n)$,

$$
|\nabla U_n|^2\le\frac{8d}{n}r^2U_n,
\qquad \|D^2U_n\|_{\rm op}\le\frac{6d}{n}r^2.
\tag{18}
$$

Homogeneity improves the normalization derivative: $\sqrt{U_n}$ has degree two, and

$$
|\nabla\sqrt{p_n}|^2
=r^{-2}|\nabla\sqrt{U_n}|^2-3U_n/r^4
\le\frac{2d}{n}.
$$

Consequently

$$
\boxed{
|\nabla\log p_n|^2\le\frac{8d}{np_n},
\qquad
\|D^2\log p_n\|_{\rm op}\le\frac{15d}{np_n}.
}
\tag{19}
$$

For the Hessian, (18) and the gradient bound give
$\|D^2\log U_n\|\le14d/(np_n)$; subtracting
$2D^2\log r$ adds at most $2/r^2\le d/(np_n)$.

The trace-normalized adjoint Casimir gives the exact quartic Laplacian
$\Delta U_n=16dr^2$. Since $D=9d$,

$$
\Delta p_n=16d-2(D+4)p_n/r^2,
$$
$$
\Delta\log p_n
=\frac{16d}{p_n}-\frac{2(D+4)}{r^2}
-|\nabla\log p_n|^2.
\tag{20}
$$

Its positive part is at most $16d/p_n$. By (17)--(19), its negative part is at most
$d(9n+3/n)/p_n\le10nd/p_n$. Thus

$$
\boxed{|\Delta\log p_n|\le\frac{10nd}{p_n}.}
\tag{21}
$$

Using this exact Laplacian avoids multiplying the directional Hessian bound by the full ambient dimension unnecessarily. No operator-norm cap is imposed on the matrices.

## The physical weighted graph moments

Let $m=\sigma^{-1}$. Applying (8) componentwise to $\nabla(mu)$, and (11) to $mu$, then using (10), gives

$$
\int p_n^{-1}|\nabla(mu)|^2
\le d^{-1}\|\Delta(mu)\|^2,
\qquad
\int\sigma^{-2}p_n^{-2}|u|^2
\le2d^{-2}h^{-4}\mathcal R_n[u].
$$

The Fourier identity $\|D^2(mu)\|^2=\|\Delta(mu)\|^2$ is used in the first estimate. Since
$p_nr^2\sigma^{-4}\le d/(2n)$, the identity
$m\nabla u=\nabla(mu)-(\nabla m)u$ yields

$$
\boxed{
\begin{aligned}
\int\sigma^{-2}p_n^{-1}|\nabla u|^2
&\le\frac3d\,h^{-4}\mathcal R_n[u],\\
\int\sigma^{-2}p_n^{-2}|u|^2
&\le\frac2{d^2}\,h^{-4}\mathcal R_n[u].
\end{aligned}}
\tag{22}
$$

The intermediate coefficient in the first line is
$2/d+2/(nd)\le3/d$. These are estimates for the original operator graph. Components of $\nabla(mu)$ need not themselves satisfy a gauge constraint, because (8) is an ambient Euclidean inequality. Approximation by the original core and monotone truncation justify every singular weight.

## Construction and complete derivative budget

Fix a smooth nonincreasing $F:\mathbb R\to[0,1]$ with

$$
F=1\text{ on }(-\infty,0],\qquad
F=0\text{ on }[1,\infty),\qquad
|F'|\le4,\quad |F''|\le24.
$$

Use the same fixed smooth profile as in the previous graph-gate theorem. For $p_n>0$ set

$$
z=\frac{\log(\delta\sigma^{-a}/p_n)}{K\sigma},
\qquad\chi=F(z),
\tag{23}
$$

and set $\chi=0$ where $p_n=0$. At every point of that zero set, the inner threshold in (4) is strictly positive and continuous. Therefore $\chi$ is identically zero on a neighborhood of that point. At the origin this also follows directly from $p_n\le dr^2/(2n)$. Thus $\chi$ is globally smooth even though $p_n$ itself need not be smooth at the origin. Its support statements are exactly (4).

All derivatives below are supported on $0<z<1$, where
$p_n<\delta\sigma^{-a}\le\delta$. Put $b=\log p_n$ and $\ell=\log\sigma$. Since $1\le a\le2$ and $K\ge2$,

$$
\nabla z=-\frac{\nabla b}{K\sigma}
-\left(\frac a{K\sigma}+z\right)\nabla\ell,
\qquad
\frac a{K\sigma}+z\le2.
\tag{24}
$$

Define

$$
\mathfrak b=\frac{\sqrt{8d/n}}K+2\sqrt\delta.
$$

Equations (19), (24), and $|\nabla\ell|\le\sigma^{-1}$ imply

$$
|\nabla z|\le\frac{\mathfrak b}{\sigma\sqrt{p_n}},
\qquad |\nabla\chi|\le\frac{4\mathfrak b}{\sigma\sqrt{p_n}}.
\tag{25}
$$

Here the radial term was absorbed using $p_n\le\delta$; it was not discarded. The selected parameters have both useful bounds

$$
\mathfrak b\le\frac{17}{512}\epsilon,
\qquad
\mathfrak b\le\frac{\epsilon}{32\sqrt n}.
\tag{26}
$$

For the first, use $d\le n^2$, $n\ge2$, and $\delta\le2^{-12}\epsilon^2$. For the second, use
$d\ge3n/2$, $\sqrt8<3$, and $\sqrt{2/3}<5/6$:

$$
\frac{\sqrt n\,\mathfrak b}{\epsilon}
\le\frac3{1024}+\frac5{192}
=\frac{89}{3072}<\frac1{32}.
$$

Homogeneity gives the exact cross term
$\nabla\ell\cdot\nabla b=2/\sigma^2$. Differentiating (23), using
$|\Delta\ell|\le D/\sigma^2$, gives

$$
\Delta z
=-\frac{\Delta b}{K\sigma}
-\left(\frac a{K\sigma}+z\right)\Delta\ell
+\left(\frac{2a}{K\sigma}+z\right)|\nabla\ell|^2
+\frac4{K\sigma^3}.
$$

Therefore

$$
|\Delta z|\le\frac{10nd}{K\sigma p_n}
+\frac{2D+5}{\sigma^2}
\le\frac{10nd}{K\sigma p_n}+\frac{20d}{\sigma^2}.
$$

On the transition, $\sigma^{-2}\le\delta/(\sigma p_n)$. The chain rule consequently gives

$$
\boxed{
|\Delta\chi|
\le\frac{40nd/K+80d\delta+24\mathfrak b^2}
{\sigma p_n}.
}
\tag{27}
$$

On the physical compact core,
$[L_n,\chi]u=-2h^2\nabla\chi\cdot\nabla u-h^2(\Delta\chi)u$.
Combining (22), (25), and (27) gives

$$
\frac{\|[L_n,\chi]u\|}{\mathcal R_n[u]^{1/2}}
\le8\sqrt{3/d}\,\mathfrak b
+\frac{40\sqrt2 n}K+80\sqrt2\delta
+\frac{24\sqrt2}d\mathfrak b^2.
\tag{28}
$$

Use $d\ge3$, $\sqrt2<3/2$, $\epsilon\le1$, and the first estimate in (26). The four terms in (28) are at most

$$
\left(\frac{17}{64}+\frac{30}{512}
+\frac{15}{512}+\frac{3468}{262144}\right)\epsilon
=\frac{24035}{65536}\epsilon
<\frac38\epsilon.
\tag{29}
$$

This proves (5). The graph moment (22) and $p_n<\delta\sigma^{-a}$ on the deleted set give

$$
\|\sigma^{a-1}(1-\chi)u\|^2
\le\delta^2\int\sigma^{-2}p_n^{-2}|u|^2
\le2\delta^2d^2\mathcal R_n[u],
$$

which is (6). Core approximation and closedness of the original $L_n$ prove that $\chi D(L_n)\subset D(L_n)$ and extend the differential commutator to that entire domain.

## The first-order source estimate has its own domain proof

The first reciprocal moment (8)--(9) is

$$
\int\frac{|u|^2}{\sigma p_n}\le d\,\mathcal H_n[u].
\tag{30}
$$

Since $a\ge1$, the deleted-set indicator is at most
$\delta/(\sigma p_n)$. This proves the first line of (7). From (25)--(26),

$$
|\nabla_y\chi|^2
\le\frac{\epsilon^2}{64n\sigma^2p_n}.
$$

The actual physical Clifford symbol satisfies
$\|[Q_{n,\alpha},\chi]u\|^2
=\frac12\int|\nabla_X\chi|^2|u|^2$.
As $\nabla_X=s_n^{-1}\nabla_y$ and $d/s_n^2=n^{1/3}$, (30) proves the second line of (7). Original physical core approximation in the charge graph proves domain preservation. No Hamiltonian-domain premise is used for this first-order conclusion.

## The complete child product with its actual rank costs

On each terminal pattern retain every nontrivial child $n_a\ge2$ and every free center. Let $H=H_c+\sum_aH_a\ge0$, with the original graded charge $T_\alpha^2=H$. For $0<\zeta\le1$, choose

$$
\epsilon_a=\zeta\alpha_{n_a}n_a/N,
\qquad
\Phi_\zeta=\prod_a\chi_{n_a,\epsilon_a,a_0},
\qquad 1\le a_0\le2.
\tag{31}
$$

The radial exponent $a_0$ is the same fixed parameter for all children. The empty product is one. Since $n\alpha_n\le4/3$ and $N\ge2$, every $\epsilon_a$ lies in $(0,1]$.

The factors depend on separate child coordinates. In particular their gradient cross terms vanish, and
$|\nabla\Phi_\zeta|^2\le\sum_a|\nabla\chi_a|^2$.
The inequalities $(n\alpha_n)^2\le16/9$, $\alpha_n\le1$, $B_n<13$, and at most $N/2$ nontrivial children yield the actual total form bounds

$$
\boxed{
\begin{aligned}
\|(1-\Phi_\zeta)u\|^2
&\le\zeta^2\left[
\frac{q_H[u]}{2304N^2}+\frac{13}{4608N}\|u\|^2\right],\\
\|[T_\alpha,\Phi_\zeta]u\|^2
&\le\zeta^2\left[
\frac{q_H[u]}{72N^2}+\frac{13}{144N}\|u\|^2\right].
\end{aligned}}
\tag{32}
$$

For the first line use $(1-\Phi_\zeta)^2\le\sum_a\mathbf1_{\{p_{n_a}<\delta_a\sigma_a^{-a_0}\}}$ and (7). For the second use the exact total Clifford symbol, retaining the physical $s_n$ factors already paid in (7). These statements include arbitrary auxiliary multiplicities and the complete direct sum and label integrals.

The same right side as the first line also bounds $\|u\|^2-\|\Phi_\zeta u\|^2$, because $1-\Phi_\zeta^2$ is bounded by that same sum of indicators.

Thus an original first-order source
$T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha$ gives the actual ordered source

$$
T_\alpha(\Phi_\zeta\eta)
=q\Phi_\zeta\eta\Gamma_\alpha
+\Phi_\zeta e_\alpha+[T_\alpha,\Phi_\zeta]\eta.
\tag{33}
$$

If $q_H[\eta]=O(N^{-1})$ and $\|\eta\|\le1$, the extra residual is $O(\zeta N^{-1/2})$ and the squared norm loss is $O(\zeta^2/N)$. No component of the inherited source is omitted.

For the Hamiltonian graph define

$$
\mathcal S[u]=3\|Hu\|+7\|H^{1/2}u\|+20\|u\|.
$$

The complete product obeys

$$
\boxed{
\|[H,\Phi_\zeta]u\|
\le\frac38\zeta\,\mathcal S[u],
\qquad
\|(1-\Phi_\zeta)u\|
\le\frac{\zeta^2}{3072N}\mathcal S[u].
}
\tag{34}
$$

Indeed, $[H,\Phi_\zeta]$ is the sum of the physical child commutators with the other factors in their original order. Equation (5) gives weights
$\epsilon_a/\alpha_{n_a}=\zeta n_a/N$. Moreover

$$
\mathcal R_{n_a}[u]^{1/2}
\le\sqrt6\alpha_{n_a}\|H_au\|
+\sqrt{48}h_{n_a}\sqrt{\alpha_{n_a}}\|H_a^{1/2}u\|
+20\|u\|.
$$

Nonnegative strongly commuting component energies, $\alpha_n\le1$, and $\sum_an_a\le N$ bound their weighted sum by $\mathcal S[u]$. For the norm loss, use (6), $\sqrt2<3/2$, and
$\sum_a(\alpha_{n_a}n_a)^2\le8N/9$; the coefficient is
$(3/2)2^{-12}(8/9)=1/3072$.
The product preserves $D(H)$ by the original core argument. The free centers introduce no derivative term because the gate does not depend on their coordinates.

## A new whole-band isometry with joint quartic support

Use the previously published isometry
$\mathcal U_0:\mathcal E_N\to D(H)$ from the entire original physical band. Write

$$
K_0=H_N|_{\mathcal E_N},\quad
Q_\alpha^{\rm b}=Q_{N,\alpha}|_{\mathcal E_N},\quad
q_+=\sqrt{B/(2N)},
$$
$$
e_0=\max_\alpha\|T_\alpha\mathcal U_0-\mathcal U_0Q_\alpha^{\rm b}\|
=O_B(G_N^{-1}N^{-5}),
$$
$$
\rho_0=\|H\mathcal U_0-\mathcal U_0K_0\|
=O_B(G_N^{-1}N^{-11/2}),\qquad
E_0=B/(2N)+\rho_0.
$$

Then $\|H\mathcal U_0\|\le E_0$ and
$\|H^{1/2}\mathcal U_0\|\le\sqrt{E_0}$. Put

$$
S_0=3E_0+7\sqrt{E_0}+20=O_B(1),
\qquad \zeta_N=G_N^{-1}N^{-6},
$$
$$
Z=\Phi_{\zeta_N}\mathcal U_0,
\quad a_N=\frac{\zeta_N^2S_0}{3072N},
\quad c_N=\frac38\zeta_NS_0.
\tag{35}
$$

The exact ordered construction gives

$$
\|(1-\Phi_{\zeta_N})\mathcal U_0\|\le a_N,
\qquad (1-2a_N)I\le Z^*Z\le I,
$$
$$
\|HZ-ZK_0\|\le\rho_0+c_N,
$$
$$
\max_\alpha\|T_\alpha Z-ZQ_\alpha^{\rm b}\|
\le e_0+
\zeta_N\sqrt{E_0/(72N^2)+13/(144N)}.
\tag{36}
$$

The last line is the actual source commutator (32), not a formal differentiation of the source residual. The same estimates hold on arbitrary normalized Clifford column spaces.

For sufficiently large $N$ the band Gram is invertible. Define, in this order,

$$
\boxed{
\mathcal U_{\rm q}=Z(Z^*Z)^{-1/2},
\qquad\mathcal P_{\rm q}=\mathcal U_{\rm q}\mathcal U_{\rm q}^*.
}
\tag{37}
$$

The already proved band-polar commutator lemma multiplies each error in (36) by at most five. Consequently

$$
\boxed{
\begin{aligned}
\mathcal U_{\rm q}^*\mathcal U_{\rm q}&=I,\qquad
\operatorname{Ran}\mathcal U_{\rm q}\subset D(H),\\
\max_\alpha\|T_\alpha\mathcal U_{\rm q}-
\mathcal U_{\rm q}Q_\alpha^{\rm b}\|
&=O_B(G_N^{-1}N^{-5}),\\
\|H\mathcal U_{\rm q}-\mathcal U_{\rm q}K_0\|
&=O_B(G_N^{-1}N^{-11/2}).
\end{aligned}}
\tag{38}
$$

The exact output range has both the previous simultaneous inertia support and the new quartic support (4), for every child. The polar correction acts on the input band and cannot remove either output support condition. In explicit parent/child parameters the new inner bound is

$$
\boxed{
p_{n_a}(y_a)>
\frac{2^{-10}G_N^{-2}N^{-14}n_a^{4/3}}{d_{n_a}^3}
\sigma_a^{-a_0}
\exp\!\left[-2^9G_NN^7d_{n_a}n_a^{1/3}\sigma_a\right]
}
\tag{39}
$$

wherever the output can be nonzero. Its strict form simply records that the gate is zero at and below the displayed boundary. This is a quantitative separation from the full commuting locus, with no matrix cap or fixed radius.

The orthogonal range projection has bounded charge and Hamiltonian commutators of the same respective orders as (38). The mass-scaled Duhamel comparison is still
$O_B(|t|G_N^{-1}N^{-9/2})$. These follow from the actual intertwiners exactly as in the preceding graph-range theorem; no new weighted inverse of a Gram operator is asserted.

### The leading signed hard current is retained

This conclusion uses the published charge-form envelope, rather than a multiplication-density estimate for the whole product mask. Let $Y=(1-\Phi_{\zeta_N})\mathcal U_0$. Equations (34)--(35) give

$$
\|Y\|\le a_N,
\qquad \|HY\|\le E_0+c_N.
$$

Positivity of the actual $H=T_\alpha^2$ implies
$\|T_\alpha Y\|\le\sqrt{a_N(E_0+c_N)}$.
The band polar correction has norm at most $4a_N$ for large $N$, and $\|T_\alpha Z\|=O_B(N^{-1/2})$. Consequently

$$
\boxed{
\|\mathcal U_{\rm q}-\mathcal U_0\|
=O_B(G_N^{-2}N^{-13}),
\qquad
\max_\alpha\|T_\alpha(\mathcal U_{\rm q}-\mathcal U_0)\|
=O_B(G_N^{-1}N^{-7}).
}
\tag{40}
$$

The [published whole-forest charge-form envelope](https://github.com/TheorySwampland/research-atlas-cache/blob/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius/work/natural-mass-window-source.md) has coefficient $\widehat C_N\le G_N$ for the genuine bare curvature, and the bounded compact-soft correction has norm $\mathfrak S_N\le G_N$. Apply it to the two mixed terms in the difference of the hard-curvature compressions, using (40). This proves the whole-band signed-form estimate

$$
\left\|
\mathcal U_{\rm q}^*\mathcal M_{{\rm hard},\alpha}\mathcal U_{\rm q}
-\mathcal U_0^*\mathcal M_{{\rm hard},\alpha}\mathcal U_0
\right\|=O_B(N^{-7}).
\tag{41}
$$

These are bounded compressed forms on the input band. Right Clifford factors preserve the bounds. For a genuine original massive-window witness, the new relative current change is $O_{A,B}(N^{-13/2})$; thus its already established leading hard current $q/3+o(q)$ is retained. No arbitrary additional scalar current weight is assigned the same signed envelope.

## Current and source boundaries

The construction above is a real change of the source, with derivative and graph costs (32)--(38). Its normalized quartic variable is $p_n=U_n/r^2$; the thresholds (4) are not the preceding current-only region
$p_n\le\epsilon^{4/3}n^{5/9}d^{-1}r^{-2/3}\sigma^{-2/3}$.

The retained signed current in (41) does not justify a total-radius weighted current transfer or a new Ward identity with an unbounded linear primitive. In particular, a product of own-child cutoffs does not control a center radius or another child's unbounded primitive on one child's transition. No full linear Ward flux estimate is claimed here.

The new whole-band statement keeps its specified order: the published compatible isometry, then the quartic multiplier, then its band polar normalization. A later spectral operation or different purification need not preserve the spatial support (39). The theorem concerns the original physical source and graph; it does not construct or exclude an exact positive point eigenstate.

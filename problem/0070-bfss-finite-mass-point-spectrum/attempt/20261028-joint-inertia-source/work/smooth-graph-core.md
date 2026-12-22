# Smooth inertia gates on the original Hamiltonian graph

## Result and scope

The complete reducible cone can be removed by globally smooth, invariant multipliers with a fully paid Hamiltonian commutator. The construction uses a harmonic inverse-trace gap, so it remains smooth when positive inertia eigenvalues cross. Its derivative bounds include all color directions. No minimum positive physical spectral gap, upper position moment, or gauge eigenframe is assumed.

Fix a rank $n\ge2$ and write

$$
d=n^2-1,\qquad D=9d,\qquad h=d^{-1},\qquad
\sigma(y)=\sqrt{1+|y|^2}.
$$

The original physical operator is

$$
L=-h^2\Delta+\mathscr V+W\ge0,\qquad
\mathscr V\ge0,\qquad \|W(y)\|\le8\sqrt2|y|.
$$

Retain the complete normalized inertia $g=g_n$, its zero cone $\mathcal S_n$, and

$$
\mathcal R[u]=6\|Lu\|^2+48h^2q_L[u]+400\|u\|^2,
\qquad u\in D(L).
\tag{1}
$$

For every $0<\epsilon\le1$, there is a scalar $C^\infty$ multiplier $0\le\chi_\epsilon\le1$, invariant under gauge conjugation and spatial rotations, with the following properties. Put

$$
\gamma_n=2^{-11}n^{-27/2},\qquad
t=2^{-31}\epsilon^2 n^{-3/2},\qquad
\delta=t\gamma_n=2^{-42}\epsilon^2n^{-15},\qquad
K=2^{22}\epsilon^{-1}n^{19/2}.
\tag{2}
$$

Then

$$
\chi_\epsilon=1\quad\text{if }g\ge\delta\sigma^{-2},
\qquad
\chi_\epsilon=0\quad\text{if }
g\le\frac\delta d\sigma^{-2}e^{-K\sigma}.
\tag{3}
$$

The multiplier preserves the entire original operator domain, and

$$
\boxed{
\|[L,\chi_\epsilon]u\|
\le\frac{59}{128}\epsilon\,\mathcal R[u]^{1/2},
\qquad
\|\sigma(1-\chi_\epsilon)u\|
\le t h\,\mathcal R[u]^{1/2}.
}
\tag{4}
$$

The second inequality controls the deleted part with a radius weight; it does not assume that the original $\sigma u$ is square-integrable. The commutator is the actual differential commutator, not a change of the physical form.

Consequences include:

- $\chi_\epsilon u\to u$ in the original operator graph for every fixed $u\in D(L)$ as $\epsilon\downarrow0$.
- Compact smooth physical vectors supported away from $\mathcal S_n$ form an operator core for $L$. No additional boundary condition at the reducible cone is needed.
- Whole bounded spectral spaces admit an explicit uniform graph approximation; arbitrary bounded graph-source maps preserve their graph bound and their second-order forced residual with the debit in (4).
- The native mechanical-connection coefficient has globally smooth regularizations whose derivative is controlled on those same graph sources. This removes its singular-stratum domain obstruction without choosing a global gauge chart.

The result does not assert uniform convergence on the full graph unit ball, convert a general first-order forced source into an operator-domain source, or trivialize the topology of the regular gauge-orbit bundle.

## Pinned inputs

The source unit remains read-only at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The preceding published batch is [2fd6668ae35eb3eb82d22bbbbabcd1818118060b](https://github.com/TheorySwampland/research-atlas-cache/tree/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity).

Its [quantitative Hardy theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity/work/quantitative-hardy.md) proves the ambient estimates

$$
\int g^{-1}|v|^2\le\bar\kappa_n\|\nabla v\|^2,
\qquad
\int g^{-2}|v|^2\le\bar\nu_n\|\Delta v\|^2,
\tag{5}
$$
$$
\bar\kappa_n=2^{14}n^8,\qquad
\bar\nu_n=2^{22}n^{15}.
$$

Its [original graph estimate](https://github.com/TheorySwampland/research-atlas-cache/blob/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity/work/graph-regularity.md) gives, with $m=\sigma^{-1}$,

$$
h^4\|\Delta(mu)\|^2+\|\mathscr Vmu\|^2\le\mathcal R[u],
\tag{6}
$$
$$
\int\sigma^2\left(\frac{\gamma_n\sigma^{-2}}g\right)^2|u|^2
\le h^2\mathcal R[u],
\tag{7}
$$

on the entire original operator domain. The source's compact smooth physical vectors are an operator core. All extensions below preserve this realization.

## A smooth gap without eigenvalue choices

Let $\mathfrak h_0(n)$ have its real Hilbert--Schmidt inner product and define

$$
\mathcal C_y A=(i[A,\sqrt n\,y_i])_{i=1}^9,
\qquad I_y=\mathcal C_y^*\mathcal C_y,
\qquad g(y)=\lambda_{\min}(I_y).
$$

On $\mathbb R^D\setminus\mathcal S_n$ put

$$
T(y)=\operatorname{Tr}_{\mathfrak h_0(n)}I_y^{-1},
\qquad b(y)=T(y)^{-1},
\tag{8}
$$

and set $b=0$ on $\mathcal S_n$. This is a scalar invariant, smooth on the full irreducible locus even at inertia eigenvalue crossings. It obeys

$$
\frac gd\le b\le g,\qquad
b(\lambda y)=\lambda^2b(y).
\tag{9}
$$

Only the $d$ color directions are traced in (8); no fermion or ambient-direction trace is present.

### First derivatives and a Casimir Laplacian bound

For a direction $z$, put $B=\mathcal C_z$ and $R=I_y^{-1}$. The elementary commutator estimate gives

$$
\|B\|\le2\sqrt n\,|z|,
\qquad I'[z]=\mathcal C_y^*B+B^*\mathcal C_y,
\qquad I''[z,z]=2B^*B.
$$

Differentiation under the finite trace yields

$$
T'[z]=-2\operatorname{Re}\operatorname{Tr}(B R^2\mathcal C_y^*).
$$

The trace norm of $R^2\mathcal C_y^*$ is $\operatorname{Tr}R^{3/2}$. Therefore

$$
|T'[z]|\le2\|B\|\operatorname{Tr}R^{3/2}
\le2\|B\|g^{-1/2}T,
\qquad
\boxed{|\nabla\log b|\le4\sqrt{n/g}.}
\tag{10}
$$

In particular, the inverse trace does not introduce a factor $d$ into the logarithmic derivative. Using instead $\operatorname{Tr}R^{3/2}\le T^{3/2}$ also proves $|\nabla\sqrt b|\le2\sqrt n$; its extension by zero is globally Lipschitz.

For an orthonormal native coordinate basis $e_\mu$, put $B_\mu=\mathcal C_{e_\mu}$. The exact adjoint Casimir gives

$$
\sum_{\mu=1}^D B_\mu^*B_\mu=18n^2I_d,
\qquad
\sum_{\mu=1}^D B_\mu B_\mu^*=2n^2I_D,
\qquad
\Delta I=36n^2I_d.
\tag{11}
$$

Indeed, $\sum_a\operatorname{ad}_{t_a}^*\operatorname{ad}_{t_a}=2nI_d$ in the trace-normalized basis; the first sum has nine copies, and the second is block diagonal in the nine spatial components.

Set $V=\mathcal C_yR^{1/2}$, so $V^*V=I_d$. Since

$$
R^{1/2}I_\mu R=V^*B_\mu R+R^{1/2}B_\mu^*VR^{1/2},
$$

equation (11) implies

$$
\begin{aligned}
\sum_\mu\operatorname{Tr}(RI_\mu RI_\mu R)
&=\sum_\mu\|R^{1/2}I_\mu R\|_{\rm HS}^2\\
&\le2\left(18n^2\operatorname{Tr}R^2+
\frac{2n^2}{g}\operatorname{Tr}R\right)
\le\frac{40n^2}{g}T.
\end{aligned}
\tag{12}
$$

Here the second term uses $R\preceq g^{-1}I$ before the second identity in (11). Consequently

$$
-\frac{36n^2}{g}\le\frac{\Delta T}{T}
\le\frac{80n^2}{g}.
$$

Combining this with (10),

$$
\Delta\log b=-\frac{\Delta T}{T}+\frac{|\nabla T|^2}{T^2},
\qquad
\boxed{|\Delta\log b|\le\frac{80n^2}{g}.}
\tag{13}
$$

The upper one-sided bound is at most $(36n^2+16n)/g\le44n^2/g$; the lower bound is $-80n^2/g$. Thus (13) has no additional ambient factor $D$. For an individual direction, differentiating the inverse twice gives $|T''|/T\le10\|B\|^2/g$, while $(T'/T)^2\le4\|B\|^2/g$. Since $\|B\|^2\le4n|z|^2$, this also proves $\|D^2\log b\|_{\rm op}\le56n/g$. The sharper trace calculation (13) is what the gate uses.

## A weighted derivative estimate for actual graph vectors

Apply the first inequality in (5) to every component of $\nabla(mu)$. It is an ambient scalar inequality, so those components need not individually satisfy the gauge constraint. By (6), $mu\in H^2$; the Fourier identity $\|D^2(mu)\|^2=\|\Delta(mu)\|^2$ gives

$$
\int g^{-1}|\nabla(mu)|^2
\le\bar\kappa_n\|\Delta(mu)\|^2.
$$

The trace of inertia gives the useful upper bound

$$
g\le\frac{2n^2}{d}|y|^2\le\frac83|y|^2.
$$

Since $\nabla m=-y\sigma^{-3}$,

$$
g|y|^2\sigma^{-4}\le\frac83.
$$

Using $m\nabla u=\nabla(mu)-(\nabla m)u$ and then the second inequality in (5) proves

$$
\boxed{
\int\sigma^{-2}g^{-1}|\nabla u|^2
\le\mathfrak G_n h^{-4}\mathcal R[u],
\qquad
\mathfrak G_n=2\bar\kappa_n+6\bar\nu_n\le8\bar\nu_n.
}
\tag{14}
$$

The intermediate coefficient is $2\bar\kappa_n+(16/3)\bar\nu_n$. Also

$$
\int\sigma^{-2}g^{-2}|u|^2
\le\bar\nu_nh^{-4}\mathcal R[u].
\tag{15}
$$

These estimates include Hilbert-valued spectators by componentwise approximation and Fubini. They require no separate global unweighted kinetic norm for $u$.

## The smooth gate and its commutator

Fix a nonincreasing $C^\infty$ function $F:\mathbb R\to[0,1]$ such that

$$
F=1\text{ on }(-\infty,0],\quad F=0\text{ on }[1,\infty),
\quad |F'|\le4,\quad |F''|\le24.
\tag{16}
$$

One explicit construction starts with $1-10s^3+15s^4-6s^5$ on $[0,1]$, constant outside, convolves it with any nonnegative smooth unit-mass mollifier supported in $[-1/4,1/4]$, and evaluates the result at $2s-1/2$. The unsmoothed first derivative has norm $15/8$ and the second derivative has norm $10/\sqrt3<6$, which gives (16).

Define on $g>0$

$$
\Omega(y)=\frac\delta d\sigma(y)^{-2},\qquad
z(y)=\frac{\log(\Omega(y)/b(y))}{K\sigma(y)},
\qquad \chi_\epsilon(y)=F(z(y)),
\tag{17}
$$

and set $\chi_\epsilon=0$ on $\mathcal S_n$. On any bounded neighborhood, $\Omega e^{-K\sigma}$ has a positive lower bound. Since $b\le g$ is continuous and vanishes on the cone, the multiplier is identically zero on a neighborhood of every cone point. It is therefore globally $C^\infty$, including the singular strata. Equation (9) proves both support assertions in (3). Moreover, $1-\chi_\epsilon$ and all gate derivatives are supported in

$$
\mathcal B=\{g<\delta\sigma^{-2}\}.
\tag{18}
$$

On the transition $0<z<1$, equations (10), (13), and the derivatives of $\sigma^{-1}$ give

$$
|\nabla z|\le\frac{4\sqrt n}{K\sigma\sqrt g}+\frac3\sigma
\le\frac{A}{\sigma\sqrt g},
\qquad A=\frac{4\sqrt n}{K}+3\sqrt\delta.
\tag{19}
$$

For the Laplacian write $\ell=\log(\Omega/b)$ and differentiate $z=\ell/(K\sigma)$. The bounds

$$
|\nabla\ell|\le4\sqrt{n/g}+2/\sigma,
\qquad
|\Delta\ell|\le80n^2/g+2D/\sigma^2,
\qquad
\frac{|\Delta\sigma^{-1}|}{\sigma^{-1}}\le D/\sigma^2
$$

give

$$
|\Delta z|\le\frac{B}{\sigma g},
\qquad B=\frac{84n^2}{K}+28n^2\delta.
\tag{20}
$$

For clarity, before the last simplification the coefficient is at most

$$
\frac{80n^2+8\sqrt{n\delta}}K+
\frac{(2D+4)\delta}K+D\delta.
$$

Use $K\ge1$, $\delta\le1$, $n\ge2$, $8\sqrt n\le4n^2$, and $3D+4\le28n^2$ to obtain (20). These bounds include the radial derivatives of the moving logarithmic width; none is discarded.

Equations (16), (19), and (20) imply

$$
|\nabla\chi_\epsilon|\le\frac{4A}{\sigma\sqrt g},
\qquad
|\Delta\chi_\epsilon|\le\frac{24A^2+4B}{\sigma g}.
\tag{21}
$$

On the original compact smooth physical core,

$$
[L,\chi_\epsilon]u
=-2h^2\nabla\chi_\epsilon\cdot\nabla u
-h^2(\Delta\chi_\epsilon)u.
$$

Equations (14)--(15) give

$$
\|[L,\chi_\epsilon]u\|
\le\left[8A\sqrt{\mathfrak G_n}
+(24A^2+4B)\sqrt{\bar\nu_n}\right]\mathcal R[u]^{1/2}.
\tag{22}
$$

The explicit choices (2) have $A\le1$ and $n^2\sqrt\delta\le1$. Since $\sqrt{\mathfrak G_n}\le3\sqrt{\bar\nu_n}$, the coefficient in brackets is at most

$$
\begin{aligned}
(48A+4B)\sqrt{\bar\nu_n}
&\le\left(\frac{432n^2}{K}+256\sqrt\delta\right)
\sqrt{\bar\nu_n}\\
&=\left(\frac{27}{128}+\frac14\right)\epsilon
=\frac{59}{128}\epsilon.
\end{aligned}
\tag{23}
$$

The weighted mass estimate in (4) follows from (7) and (18): on $\mathcal B$, $g<t\gamma_n\sigma^{-2}$, so

$$
\int\sigma^2\mathbf1_{\mathcal B}|u|^2
\le t^2h^2\mathcal R[u].
\tag{24}
$$

To extend the commutator, take a physical operator-core approximation $u_j\to u$ in graph norm. Nonnegativity gives $q_L[u_j-u_k]\le\|L(u_j-u_k)\|\|u_j-u_k\|$. Therefore (22)--(23) make $L(\chi_\epsilon u_j)$ Cauchy, while $\chi_\epsilon u_j\to\chi_\epsilon u$ in $L^2$. Closedness of $L$ proves domain preservation and (4). Distributional limits identify the displayed differential commutator. Fatou or closed multiplication gives (24) on the entire domain.

## Actual graph sources, whole spectral spaces, and dynamics

Let $S$ be any bounded source map into $D(L)$, with

$$
\|S\|\le A_0,\qquad \|LS\|\le G_0,
\qquad S^*LS\preceq E_0I,
\qquad
R_S^2=6G_0^2+48h^2E_0+400A_0^2.
$$

Then

$$
\|\sigma(1-\chi_\epsilon)S\|\le t hR_S,
\qquad
\|L\chi_\epsilon S\|\le G_0+\frac{59}{128}\epsilon R_S.
\tag{25}
$$

For every scalar spectral parameter $\lambda$, the actual residual obeys

$$
(L-\lambda)\chi_\epsilon S
=\chi_\epsilon(L-\lambda)S+[L,\chi_\epsilon]S.
\tag{26}
$$

Thus its norm increases by at most $(59/128)\epsilon R_S$. No commutation with a compact projection is needed to apply this statement to a source map already known to have a graph bound. The preceding graph note supplies precisely that hypothesis for the actual compact soft projection and for its noncommuting hard response to a bounded spectral space. A general first-order forced coefficient has no such hypothesis merely from its first-order residual.

For the whole physical $\Pi_E=\mathbf1_{[0,E]}(L)$, set

$$
R_E=(6E^2+48h^2E+400)^{1/2}.
$$

Since $L\Pi_E$ is again in the same spectral space, (4) also controls the deleted part of $L\Pi_E$. With graph norm $\|v\|_{\rm gr}=(\|v\|^2+\|Lv\|^2)^{1/2}$,

$$
\boxed{
\|(\chi_\epsilon-I)\Pi_E\|_{L^2\to D(L)}
\le R_E\left[\frac{59}{128}\epsilon+(1+E)t h\right].
}
\tag{27}
$$

In particular this is uniform over arbitrary spectral multiplicity and the continuous part. Duhamel's formula on $D(L)$ gives the dynamical statement

$$
\boxed{
\|[e^{-isL},\chi_\epsilon]\Pi_E\|
\le |s|\,\frac{59}{128}\epsilon R_E.
}
\tag{28}
$$

The deleted radius-weighted norm remains at most $t hR_E$ at every time because $e^{-isL}\Pi_E$ remains in the same spectral space. Physical time for $H=L/\alpha_n$ is obtained by replacing $s$ with $s/\alpha_n$; that scaling is not suppressed.

If an actual multiplication current has $\|M(y)\|\le C\sigma^2$, its scalar deleted part satisfies

$$
\left|\int(1-\chi_\epsilon^2)\langle u,M(y)u\rangle\,dy\right|
\le C t^2h^2\mathcal R[u].
\tag{29}
$$

This is meaningful even when the full uncut multiplier expectation has not been shown absolutely integrable. It pays the deleted current only; it does not replace a proof for the surviving good-inertia current.

## The reducible cone is removable for the original operator graph

For every fixed $y\notin\mathcal S_n$, $\delta\to0$ as $\epsilon\downarrow0$, so eventually $\chi_\epsilon(y)=1$. The cone has Lebesgue measure zero. For every fixed $u\in D(L)$, dominated convergence gives

$$
\|(1-\chi_\epsilon)Lu\|\longrightarrow0.
$$

Together with (4) and

$$
L(\chi_\epsilon u-u)
=(\chi_\epsilon-1)Lu+[L,\chi_\epsilon]u,
$$

this proves graph convergence. If $u$ is a compact smooth physical core vector, $\chi_\epsilon u$ is also compact smooth and its support is a positive distance from $\mathcal S_n$. A diagonal approximation consequently proves

$$
\boxed{
\overline{L\big|_{[C_c^\infty(\mathbb R^D\setminus\mathcal S_n)
\otimes F_n]^{SU(n)}}}=L.
}
\tag{30}
$$

This is the precise graph-capacity assertion. It removes a potential singular-stratum boundary obstruction when proving identities on regular gauge orbits and extending them in the original graph norm. It does not select a global gauge section or remove the curvature of the regular bundle.

There cannot be uniform convergence in (30) on the entire graph unit ball. At fixed rank, take a nonzero compact physical seed in an irreducible annulus and dilate it into the open region where a fixed $\chi_\epsilon$ is zero. Multiplying the normalized dilation by its radius squared and then normalizing in graph norm produces graph-unit vectors $u_a$ with $\chi_\epsilon u_a=0$, $\|u_a\|\to0$, and $\|Lu_a\|\to1$. Hence $\|(I-\chi_\epsilon)u_a\|_{\rm gr}=1$. This is compatible with (4), since the local differential commutator also vanishes on their support. The bounded spectral hypothesis in (27) supplies the additional control that excludes this concentration.

## A smooth regularization of the native connection coefficient

Let $\mathcal T_y=\mathcal C_y/\sqrt n$ and, on the regular locus,

$$
\mathcal A_y=(\mathcal T_y^*\mathcal T_y)^{-1}\mathcal T_y^*.
$$

This is the ordinary mechanical connection acting on native $y$ tangent vectors. The preceding graph note keeps its normalization explicitly:

$$
\|\mathcal A_y\|=\sqrt{n/g},
\qquad
\|D\mathcal A_y\|_{\rm op}\le4n/g.
\tag{31}
$$

Define $\mathcal A_y^{(\epsilon)}=\chi_\epsilon(y)\mathcal A_y$ on the regular locus and zero near the cone. This is a globally smooth equivariant coefficient, equal to the genuine native connection outside the deleted outer region. Within the transition it is a regularized coefficient, not a connection satisfying the exact vertical reproduction identity.

By (21),

$$
\|D\mathcal A^{(\epsilon)}\|_{\rm op}
\le\frac{4n}{g}+\frac{4A\sqrt n}{\sigma g}.
$$

Writing $\Gamma^{(2)}=\gamma_n\sigma^{-2}$, equation (7) yields

$$
\boxed{
\left\|\frac{\sigma\Gamma^{(2)}}{4n}
\|D\mathcal A^{(\epsilon)}\|_{\rm op}\,u\right\|
\le\left(1+\frac A{\sqrt n}\right)h\,\mathcal R[u]^{1/2}.
}
\tag{32}
$$

For each fixed graph vector, the weighted derivative of this regularized coefficient converges in $L^2$ to that of the genuine connection as $\epsilon\downarrow0$. The term $(1-\chi_\epsilon)D\mathcal A$ converges by dominated convergence using the preceding derivative observation, and the term $D\chi_\epsilon\otimes\mathcal A$ tends to zero by the explicit $A\to0$ bound. For a sum of coordinate derivative norms, multiply the squared right side and the associated coefficient bound by $D$; a directional norm is not substituted for that sum.

The theorem therefore supplies a smooth regular-locus approximation of actual graph sources and their observed connection derivatives. The remaining spectral question still requires control of the good-inertia dynamics or current. None of these estimates constructs a positive point eigenvalue or proves finite-mass point-spectrum exclusion.

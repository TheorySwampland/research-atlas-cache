# Explicit inverse-inertia regularity on the original operator domain

## Result and domain

The original operator graph controls the second reciprocal inertia moment, with an explicit polynomial normalization and no upper position moment. This reaches the critical exponent for a second-order operator graph and controls the first derivative of the mechanical connection. It is a statement on the actual Hamiltonian domain, including exact eigenvectors and whole spectral subspaces. A general first-order forced coefficient is not assumed to belong to that stronger domain.

For every rank $n\ge2$, use

$$
d=n^2-1,\quad D=9d,\quad h=d^{-1},\quad
\sigma(y)=\sqrt{1+|y|^2},\quad r=|y|,
$$
$$
L_n=-h^2\Delta+\mathscr V_n+W_n\ge0,\qquad
\mathscr V_n=2U_n=\frac dn\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad W_n=2\Phi_n,
\quad\|W_n(y)\|\le8\sqrt2r.
\tag{1}
$$

Let $g_n$ be the complete normalized color inertia, including its commutant zeros. The companion [quantitative Hardy theorem](quantitative-hardy.md) proves the ambient scalar estimate

$$
\int g_n^{-2}|v|^2\le\nu_n\|\Delta v\|^2,
\qquad
0<\nu_n\le2^{22}n^{15},
\qquad v\in C_c^\infty(\mathbb R^D).
\tag{2}
$$

Its proof uses the entire singular algebraic reducible cone and a biharmonic-kernel Schur estimate, with no imposed vanishing on that cone. It also holds componentwise for the full fermion module and for Hilbert-valued spectator variables.

Define

$$
\mathcal R_n[u]
=6\|L_nu\|^2+48h^2q_{L_n}[u]+400\|u\|^2,
\qquad u\in D(L_n).
\tag{3}
$$

Then

$$
\boxed{
h^4\left\|\Delta(\sigma^{-1}u)\right\|^2
+\left\|\mathscr V_n\sigma^{-1}u\right\|^2
\le\mathcal R_n[u].
}
\tag{4}
$$

Consequently the completely explicit threshold

$$
\boxed{
\Gamma_n^{(2)}(y)=2^{-11}n^{-27/2}\sigma(y)^{-2}
}
\tag{5}
$$

satisfies the full second-reciprocal observation

$$
\boxed{
\int\sigma^2\left(\frac{\Gamma_n^{(2)}}{g_n}\right)^2|u|^2
\le h^2\mathcal R_n[u],
\qquad u\in D(L_n),\quad n\ge2.
}
\tag{6}
$$

The inverse weight in (6) has no bad-region indicator: both sides of the threshold are included. All singular weights are defined by monotone truncation. There is no assumption that $ru$, $r^2u$ or the undamped kinetic energy is finite before the argument.

## The exact Laplacian of the quartic potential

In the normalization $\operatorname{Tr}(t^at^b)=\delta_{ab}$, the traceless Hermitian basis obeys

$$
\sum_a t^aBt^a=\operatorname{Tr}(B)I-B/n,
\qquad
\sum_a(t^a)^2=(d/n)I.
$$

It follows, for every traceless Hermitian $A$, that

$$
\sum_a\|[t^a,A]\|_{\rm HS}^2=2n\|A\|_{\rm HS}^2.
\tag{7}
$$

For one pair $i<j$, differentiation in the $y_i$ coordinates gives

$$
\Delta_{y_i}\|[y_i,y_j]\|_{\rm HS}^2
=2\sum_a\|[t^a,y_j]\|_{\rm HS}^2
=4n\|y_j\|_{\rm HS}^2.
$$

There is the analogous contribution with $i$ and $j$ exchanged. Each of the nine indices occurs in eight pairs. Therefore

$$
\boxed{\Delta\mathscr V_n=32d\,r^2.}
\tag{8}
$$

This exact dimension factor is needed in the graph estimate; a generic polynomial-potential bound would lose unnecessary powers of rank.

## A scalar bosonic graph identity

Put $L_{{\rm b},n}=-h^2\Delta+\mathscr V_n$. For a compactly supported smooth vector $v$, componentwise integration by parts gives

$$
\begin{aligned}
\|L_{{\rm b},n}v\|^2
={}&h^4\|\Delta v\|^2+\|\mathscr V_nv\|^2
+2h^2\int\mathscr V_n|\nabla v|^2
-h^2\int(\Delta\mathscr V_n)|v|^2.
\end{aligned}
\tag{9}
$$

The scalar $\mathscr V_n$ is nonnegative. Since $L_{{\rm b},n}v=L_nv-W_nv$, (8), the triangle-square inequality and $\|W_n(y)\|^2\le128r^2$ prove

$$
\boxed{
h^4\|\Delta v\|^2+\|\mathscr V_nv\|^2
\le2\|L_nv\|^2+(256+32h)\|rv\|^2.
}
\tag{10}
$$

No derivative of the fermion matrix and no commutation with it is used. Its full matrix norm pays the displayed term.

## Removing the radius-moment premise

The preceding [original-form Hardy globalization](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/endpoint-hardy.md) already proves, with $m_0=\sigma^{-1/2}$,

$$
\|\nabla(m_0u)\|^2
\le h^{-2}\left[q_{L_n}[u]+B_h\|u\|^2\right],
\qquad B_h=8\sqrt2+h^2/2.
\tag{11}
$$

For completeness, this follows from the physical sine/cosine identity with $m_0^2+(1-m_0^2)=1$, its derivative debit at most $h^2/2$, and $r/\sigma\le1$. It is valid on the original form domain and does not assume a global unweighted kinetic norm.

Now put $m=\sigma^{-1}$. A direct calculation gives

$$
\nabla m=-y\sigma^{-3},\qquad
\Delta m=-D\sigma^{-3}+3r^2\sigma^{-5},\qquad
|\Delta m|\le D.
\tag{12}
$$

The last inequality uses $D\ge27$. Also

$$
\sigma^{1/2}|\nabla m|\le1,
\qquad
\sigma^{1/2}|\nabla m|\,|\nabla m_0|\le\frac12.
$$

Since $\nabla u=\sigma^{1/2}\nabla(m_0u)-\sigma^{1/2}(\nabla m_0)u$, it follows that

$$
\|\nabla m\cdot\nabla u\|^2
\le2h^{-2}\left[q_{L_n}[u]+B_h\|u\|^2\right]
+\frac12\|u\|^2.
\tag{13}
$$

On the compact physical operator core,

$$
L_n(mu)=mL_nu-2h^2\nabla m\cdot\nabla u-h^2(\Delta m)u.
$$

Using three times the sum of the squares, $D=9/h$, and (12)--(13), one obtains

$$
\|L_n(mu)\|^2
\le3\|L_nu\|^2+24h^2q_{L_n}[u]
+\left[(192\sqrt2+243)h^2+18h^4\right]\|u\|^2.
\tag{14}
$$

Apply (10) to $v=mu$ and use $rm\le1$. The coefficient of $\|u\|^2$ is

$$
C_h=256+32h+(384\sqrt2+486)h^2+36h^4.
$$

For $n\ge2$, $h\le1/3$ and $\sqrt2<3/2$, so

$$
C_h<256+\frac{32}{3}+118+\frac49
=\frac{3466}{9}<400.
\tag{15}
$$

Equations (10), (14) and (15) prove (4) on the core.

The canonical [problem statement](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/input/70-bfss-finite-mass-point-spectrum.md) defines the actual Hamiltonian as the self-adjoint closure on compact smooth gauge-invariant vectors. Thus this is an operator core, not merely a form core. If $u_j\to u$ in its graph norm, then $q_{L_n}[u_j-u_k]\le\|L_n(u_j-u_k)\|\|u_j-u_k\|\to0$. Applying (4) and (14) to differences shows that $\Delta(mu_j)$ and $\mathscr V_nmu_j$ are Cauchy. Distributional limits identify the first with $\Delta(mu)$; closedness of multiplication identifies the second. This proves (4) on the entire original operator domain. It also proves that $m$ preserves that domain. No boundary condition at the reducible cone is added.

## The explicit second-reciprocal weight

Apply (2) to $mu=\sigma^{-1}u$, first on the core and then by the graph approximation above. One obtains

$$
\int\sigma^{-2}g_n^{-2}|u|^2
\le\nu_n h^{-4}\mathcal R_n[u].
\tag{16}
$$

Because $d\le n^2$,

$$
\left(2^{-11}n^{-27/2}\right)^2\nu_n
\le2^{-22}n^{-27}\,2^{22}n^{15}
=n^{-12}\le h^6.
\tag{17}
$$

Multiplying (16) by the squared coefficient in (5) proves (6). This is the explicit version of the intrinsic normalization $h^3\nu_n^{-1/2}\sigma^{-2}$. The weaker explicit coefficient is convenient because its entire rank dependence is known.

The radial power and rank power of (5) differ from both earlier first-reciprocal and fractional-moment thresholds. The stronger moment is paid by the stronger operator-graph hypothesis, not by the original single energy form.

## Actual spectral space and compact response

Let $\Pi_E=\mathbf1_{[0,E]}(L_n)$ be the whole physical spectral subspace, including its continuous part. The operator-domain inclusion and (6) give

$$
\boxed{
\left\|\sigma\frac{\Gamma_n^{(2)}}{g_n}\Pi_E\right\|^2
\le h^2\left(6E^2+48h^2E+400\right).
}
\tag{18}
$$

This holds for every finite $E\ge0$, including the zero kernel. For bounded $E$ the right side is $O(h^2)=o(h)$, without a multiplicity factor. Exact mass-window witnesses satisfy their actual native spectral bound and therefore belong to this statement.

More generally, suppose an actual source map $S$ has

$$
\|S\|\le A,\qquad \|L_nS\|\le G,\qquad
S^*L_nS\preceq E_0I.
$$

Then the full operator Gram obeys

$$
\boxed{
S^*\sigma^2\left(\frac{\Gamma_n^{(2)}}{g_n}\right)^2S
\preceq h^2\left(6G^2+48h^2E_0+400A^2\right)I.
}
\tag{19}
$$

All source correlations remain. The third hypothesis can be supplied by $E_0=AG$ when only the first two bounds are known.

For the actual compact soft projection $P_{n,\tau}$, the [pinned hard-energy source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md) proves

$$
\|H_nP_{n,\tau}\|\le C\tau/R_n^2,
\qquad
\|Q_nP_{n,\tau}\|^2\le C\tau/R_n^2,
\qquad R_n\ge1.
$$

Since $L_n=\alpha_nH_n$, where $\alpha_n=2/(d n^{1/3})$, take $A=1$, $G=C\alpha_n\tau/R_n^2$ and $E_0=C\alpha_n\tau/R_n^2$ in (19). The result is uniform in the compact cluster dimension and $R_n$, and includes its whole-zero endpoint.

The noncommuting hard response $C_n\Pi_E=(1-P_{n,\tau})\Pi_E$ also satisfies (19), with

$$
A\le1,\qquad
G\le E+C\alpha_n\tau/R_n^2,
\qquad E_0\le G.
\tag{20}
$$

Here $L_nC_n\Pi_E=L_n\Pi_E-L_nP_{n,\tau}\Pi_E$ is used directly. No projection is commuted. In contrast, the first-order forced equation $T\eta=q\eta\Gamma+e$ with only $e\in L^2$ does not give an $H_n$-graph bound on every hard child vector. Equations (19)--(20) must not be silently applied to that general vector. Its first-order gate and Ward estimates are proved separately in the companion note.

## Derivative of the mechanical connection

On $g_n>0$, define

$$
\mathcal C_yA=(i[A,\sqrt n\,y_i])_{i=1}^9,
\qquad
\mathcal I_y=\mathcal C_y^*\mathcal C_y,
\qquad
\mathcal K_y=\mathcal I_y^{-1}\mathcal C_y^*.
$$

The maps are smooth on this open set without selecting any inertia eigenbasis. For a tangent tuple $z$,

$$
\|D\mathcal C_y[z]\|\le2\sqrt n\,|z|,
\qquad
\|\mathcal K_y\|=g_n^{-1/2},
\qquad
\|\mathcal I_y^{-1}\|=g_n^{-1}.
$$

Differentiate the pseudoinverse exactly:

$$
D\mathcal K_y[z]
=-\mathcal K_y(D\mathcal C_y[z])\mathcal K_y
+\mathcal I_y^{-1}(D\mathcal C_y[z])^*
(I-\mathcal C_y\mathcal K_y).
\tag{21}
$$

The last factor is an orthogonal projection. Therefore, with the derivative norm defined as the supremum over unit $z$ and unit input vectors,

$$
\boxed{\|D\mathcal K_y\|_{\rm op}\le4\sqrt n\,g_n(y)^{-1}.}
\tag{22}
$$

Combining this pointwise bound with (6) gives

$$
\boxed{
\int\frac{\sigma^2(\Gamma_n^{(2)})^2}{16n}
\|D\mathcal K_y\|_{\rm op}^2|u|^2
\le h^2\mathcal R_n[u].
}
\tag{23}
$$

The same estimate has the operator-Gram interpretation of (19). If a calculation requires the sum of the squared norms of all coordinate derivatives, the elementary bound is

$$
\sum_{\mu=1}^{D}\|\partial_\mu\mathcal K_y\|_{\rm op}^2
\le16nD\,g_n^{-2}.
$$

For that norm, replace $16n$ in (23) by $16nD$. The derivative multiplicity is explicit; the directional operator norm is not silently substituted for it.

The normalization of the orbit map must also be retained. The map $\mathcal C_y$ uses the scaled matrix tuple $Y=\sqrt n\,y$. For the ordinary connection acting on native $y$ tangent tuples, put $\mathcal T_yA=(i[A,y_i])_i$ and

$$
\mathcal A_y=(\mathcal T_y^*\mathcal T_y)^{-1}\mathcal T_y^*
=\sqrt n\,\mathcal K_y.
$$

Consequently $\|D\mathcal A_y\|_{\rm op}\le4n/g_n$. The version of (23) for this native connection has denominator $16n^2$, or $16n^2D$ for the sum of coordinate derivative norms. These factors follow from the exact normalization; no physical inverse-inertia factor is dropped.

## A graph endpoint for the Jordan defect

The preceding [Jordan theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/jordan-defect.md) proves $g_n\le2^{19}\sqrt{J_n}$ for $n\ge32$. Define

$$
\Delta_n^{(2)}=
\left(\frac{\Gamma_n^{(2)}}{2^{19}}\right)^2
=2^{-60}n^{-27}\sigma^{-4}.
$$

Then $\Delta_n^{(2)}/J_n\le(\Gamma_n^{(2)}/g_n)^2$, so

$$
\int\sigma^2\frac{\Delta_n^{(2)}}{J_n}|u|^2
\le h^2\mathcal R_n[u],\qquad n\ge32.
\tag{24}
$$

This controls a full reciprocal quartic defect on actual operator-domain vectors. It is an observation of the original BFSS potential relation and does not produce a positive potential lower bound.

## Criticality and limitation

Use the nonzero compact physical seed in an irreducible annulus constructed in the preceding Hardy note, and set $u_\epsilon(y)=\epsilon^{-D/2}u(y/\epsilon)$. Then

$$
g_n(\epsilon y)=\epsilon^2g_n(y),\qquad
\|L_nu_\epsilon\|^2=O(\epsilon^{-4}),\qquad
q_{L_n}[u_\epsilon]=O(\epsilon^{-2}).
$$

For any additional weight bounded below near the origin, its $g_n^{-p}$ moment is bounded below by a positive multiple of $\epsilon^{-2p}$. Thus $p>2$ cannot be controlled by a fixed linear combination of $\|L_nu\|^2$, $q_{L_n}[u]$ and $\|u\|^2$. The exponent in (6) is critical for this graph norm. It does not contradict the first-form obstruction at $p>1$.

The result supplies explicit global graph regularity, including a derivative of the actual mechanical connection. It does not upgrade an arbitrary first-order source to the operator graph, make an inverse-inertia cutoff free of derivative costs, or eliminate the remaining good-inertia current. The original finite-mass positive point-spectrum problem remains unresolved.

# Explicit polynomial Hardy and Rellich constants for the complete inertia

## New quantitative result

The scalar Hardy constant introduced in the preceding endpoint batch has an explicit polynomial upper bound. Set

$$
d=N^2-1,\qquad D=9d,\qquad h=d^{-1},\qquad
\sigma(y)=\sqrt{1+|y|^2},\qquad N\ge2.
$$

For the complete normalized color inertia $g_N$, define

$$
\kappa_N=
\sup_{0\ne v\in C_c^\infty(\mathbb R^D)}
\frac{\int g_N^{-1}|v|^2}{\int|\nabla v|^2}.
$$

Then

$$
\boxed{
\kappa_N
\le2592\,N d^3\log(144d^2)
<2^{14}N^8.
}
\tag{1}
$$

No inaccessible geometric constant occurs in the right side. This does not claim optimal rank growth. Its purpose is to replace the preceding implicit endpoint threshold by a fully explicit threshold on every original physical form vector.

In particular, define

$$
\Gamma_N^{\rm P}(y)=2^{-14}N^{-16}\sigma(y)^{-3}.
\tag{2}
$$

The preceding original-form endpoint argument now gives

$$
\boxed{
\int\sigma(y)^2\frac{\Gamma_N^{\rm P}(y)}{g_N(y)}|u(y)|^2\,dy
\le h^2q_{L_N}[u]
+\left(8\sqrt2h^2+\frac{h^4}{2}\right)\|u\|^2.
}
\tag{3}
$$

This is a full reciprocal moment, with no indicator or lower inertia cutoff. It includes all radii and requires no upper position moment. It retains the original physical form and has an $o(h)$ defect for bounded sources with their accepted small energy. The logarithmic bound in (1) permits the stronger explicit coefficient

$$
\Gamma_N^{\log}(y)
=\frac{\sigma(y)^{-3}}
{2592\,N d^7\log(144d^2)}
\tag{4}
$$

in the same estimate. Both thresholds are obtained from the actual scalar inertia; neither uses a physical positive spectral gap.

There is also an explicit ambient second-order estimate:

$$
\boxed{
\int g_N(y)^{-2}|v(y)|^2\,dy
\le\nu_N\|\Delta v\|^2,
\qquad
\nu_N\le\frac{3N^2(144d^2)^4\log(144d^2)}{32D(D-2)}
<2^{22}N^{15}.
}
\tag{5}
$$

Equation (5) is a bound by two derivatives. Its transfer to original Hamiltonian graph domains is proved in [the graph-regularity companion](graph-regularity.md), separately from the form estimate (3); it is not applied to a source known only to lie in the first-order physical form domain.

## Provenance and the quantitative input

The source normalization is pinned at [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The preceding endpoint batch is pinned at [a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d](https://github.com/TheorySwampland/research-atlas-cache/tree/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint).

The new external input is Saugata Basu and Antonio Lerario, [*Hausdorff approximations and volume of tubes of singular algebraic sets*, arXiv:2104.05053v1, Theorem 1.1, equations (1.1)--(1.2), PDF page 1](https://arxiv.org/pdf/2104.05053). It provides a tube-volume bound for a common real zero set of polynomials of bounded degree, with its actual real dimension, uniformly over the center and radius of an ambient ball. It requires no smoothness or complete-intersection hypothesis. That distinction matters: the earlier tube theorem for smooth complete intersections cannot be applied merely by writing the reducible locus as one determinant zero set.

The new steps below turn that uniform tube bound into explicit Hardy and Rellich constants by positive Green kernels and a weighted Schur estimate. Thus no quantitative version of the preceding Assouad theorem is assumed.

## The complete algebraic cone and a uniform tube bound

Let

$$
\mathcal S_N=\{y:g_N(y)=0\},\qquad
\delta(y)=\operatorname{dist}(y,\mathcal S_N),\qquad
c=16(N-1).
$$

The preceding binary-Grassmann proof established

$$
\dim\mathcal S_N\le D-c,
\qquad
\delta(y)^2\le
\frac{\lfloor N^2/4\rfloor}{2N}g_N(y)
\le\frac N8g_N(y).
\tag{6}
$$

All block centers and singular intersections are included. The inertia matrix on the $d$-dimensional traceless Hermitian space has quadratic polynomial entries, so

$$
\mathcal S_N
=\left\{y:\det\left(N\Lambda_y|_{\rm traceless}\right)=0\right\}
$$

is defined by a polynomial of degree at most

$$
\ell=2d.
$$

The determinant is not identically zero: a simple-spectrum diagonal matrix together with a connected off-diagonal Hermitian matrix has scalar common commutant. The real dimension bound in (6) is therefore available in the singular-algebraic tube theorem.

For a point uniformly distributed in any ball $B(x,R)\subset\mathbb R^D$, that theorem gives

$$
\mathbb P\{\delta\le t\}
\le4e\left(\frac{4D\ell t}{R}\right)^c
\quad\text{if}\quad
t\le\frac R{(4\ell+1)(D-c)}.
\tag{7}
$$

Put

$$
A=8D\ell=144d^2.
\tag{8}
$$

Because $(4\ell+1)(D-c)\le(4\ell+1)D\le8D\ell=A$, the condition in (7) holds whenever $t\le R/A$. Moreover $c\ge16$ and $4e<12<2^{16}\le2^c$. For that range of $t$, (7) is at most $(At/R)^c$. For larger $t$, use the trivial probability bound one. Consequently, uniformly in every center $x$, radius $R>0$ and $t>0$,

$$
\boxed{
\frac{|B(x,R)\cap\{\delta<t\}|}{|B(x,R)|}
\le\min\left\{1,\left(\frac{At}{R}\right)^c\right\}.
}
\tag{9}
$$

The origin is not singled out in (9). The uniformity over arbitrary centers is what permits a global Hardy bound; a tube estimate only in origin-centered balls would not suffice for the Schur argument below.

For every $0<a<c$, layer cake in a ball gives the exact consequence

$$
\begin{aligned}
\int_{B(x,R)}\delta(y)^{-a}\,dy
&=a\int_0^\infty
t^{-a-1}|B(x,R)\cap\{\delta<t\}|\,dt\\
&\le M_a\,\omega_D R^{D-a},
\qquad
M_a=\frac c{c-a}A^a,
\end{aligned}
\tag{10}
$$

where $\omega_D$ is the unit-ball volume. Split the integral at $t=R/A$: its two terms have coefficients $a/(c-a)$ and $1$, respectively. This use of the trivial bound one is essential; retaining the unsaturated tube coefficient would give a much worse rank dependence.

## A quantitative Green-kernel Hardy lemma

The Newton kernel for $-\Delta$ in dimension $D>2$ is

$$
G_2(z)=\frac{|z|^{2-D}}{(D-2)D\omega_D}.
$$

Fix $x\notin\mathcal S_N$, write $s=\delta(x)>0$, and choose $2<a<c$. We bound

$$
I_a(x)=\int G_2(x-y)\delta(y)^{-a}\,dy.
$$

For $|x-y|<s/2$, the distance function is $1$-Lipschitz, so $\delta(y)\ge s/2$. Direct radial integration gives

$$
\int_{|x-y|<s/2}G_2(x-y)\delta(y)^{-a}\,dy
\le\frac{2^{a-3}}{D-2}s^{2-a}.
\tag{11}
$$

For the complement, write $F_x(R)=\int_{B(x,R)}\delta^{-a}$. Integration by parts in the radial Stieltjes integral, followed by (10), gives

$$
\begin{aligned}
\int_{|x-y|\ge s/2}G_2(x-y)\delta(y)^{-a}\,dy
&\le\frac1{D\omega_D}
\int_{s/2}^\infty R^{1-D}F_x(R)\,dR\\
&\le\frac{2^{a-2}M_a}{D(a-2)}s^{2-a}.
\end{aligned}
\tag{12}
$$

The lower boundary contribution in the integration by parts is nonpositive and is dropped. The boundary contribution at infinity vanishes because $a>2$.

Define

$$
H_a=\frac{2^{a-3}}{D-2}
+\frac{2^{a-2}M_a}{D(a-2)}.
\tag{13}
$$

For the symmetric positive kernel

$$
K(x,y)=\delta(x)^{-1}G_2(x-y)\delta(y)^{-1}
$$

and Schur weight $w(x)=\delta(x)^{1-a}$, equations (11)--(12) say

$$
\int K(x,y)w(y)\,dy\le H_aw(x).
$$

Symmetry gives the other Schur inequality with the same constant, and hence

$$
\left\|\delta^{-1}(-\Delta)^{-1}\delta^{-1}\right\|\le H_a.
\tag{14}
$$

To make (14) and its form consequence precise, first truncate the multiplication weight and its spatial support, and replace $-\Delta$ by $-\Delta+\varepsilon$. Its positive resolvent kernel is bounded by $G_2$, so the same Schur estimate holds. The corresponding quadratic-form inequality is

$$
\int W_{M,R}|v|^2
\le H_a\bigl(\|\nabla v\|^2+\varepsilon\|v\|^2\bigr),
\qquad
W_{M,R}=\min\{M,\delta^{-2}\}\mathbf1_{B(0,R)}.
$$

Indeed, for every $f\in L^2$, the energy Cauchy--Schwarz inequality gives

$$
|\langle W_{M,R}^{1/2}f,v\rangle|^2
\le
\langle W_{M,R}^{1/2}f,
(-\Delta+\varepsilon)^{-1}W_{M,R}^{1/2}f\rangle
\langle v,(-\Delta+\varepsilon)v\rangle.
$$

Use the Schur bound in the first factor and take the supremum over $\|f\|=1$. All operators involving the resolvent and the truncated weight are bounded at this stage; no domain for a formal inverse Laplacian is being assumed.

Let $\varepsilon\downarrow0$ and then $M,R\uparrow\infty$. Monotone convergence gives

$$
\int\delta^{-2}|v|^2\le H_a\|\nabla v\|^2.
\tag{15}
$$

The argument imposes no vanishing condition on $\mathcal S_N$. It applies to every smooth compactly supported ambient vector and extends by closure and componentwise summation.

Choose

$$
a=2+\frac1{\log A}.
$$

Since $A\ge1296>e$, one has $2<a<3$, $A^a=eA^2$, and

$$
\frac c{c-a}\le\frac c{c-3}\le\frac{16}{13}.
$$

Using $e<3$, $2^{a-2}<2$, $D\ge27$, and $A^2\log A>2$ in (13),

$$
H_a
\le\frac1{D-2}+\frac{96}{13}\frac{A^2\log A}{D}
\le\frac{109}{13}\frac{A^2\log A}{D}
<9\frac{A^2\log A}{D}.
\tag{16}
$$

Combining (6), (15), and (16),

$$
\kappa_N
\le\frac N8\,9\frac{(144d^2)^2\log(144d^2)}{9d}
=2592\,Nd^3\log(144d^2).
$$

Finally, $d<N^2$, $144<2^8$, $\log2<1$, and $\log N\le N-1$ give

$$
\log(144d^2)<8+4(N-1)=4N+4\le6N.
$$

Thus $\kappa_N<15552N^2d^3<2^{14}N^8$, proving (1).

## An explicit second-order companion

The positive kernel of $(-\Delta)^{-2}$ for $D>4$ is

$$
G_4(z)=\frac{|z|^{4-D}}
{2(D-2)(D-4)D\omega_D}.
$$

For $4<a<c$, use (10) exactly as above. The near and far contributions satisfy

$$
\int G_4(x-y)\delta(y)^{-a}\,dy
\le
\left[
\frac{2^{a-7}}{(D-2)(D-4)}
+\frac{2^{a-5}M_a}{D(D-2)(a-4)}
\right]\delta(x)^{4-a}.
\tag{17}
$$

The Schur kernel is now $\delta(x)^{-2}G_4(x-y)\delta(y)^{-2}$, and the Schur weight is $\delta^{2-a}$. Regularize by $(-\Delta+\varepsilon)^{-2}$; its positive heat-kernel representation is bounded by $G_4$. The resulting form on the right is $\|(-\Delta+\varepsilon)v\|^2$, which tends to $\|\Delta v\|^2$ as $\varepsilon\downarrow0$. The same monotone truncation removes any artificial support or singular cutoff.

Choose $a=4+1/\log A$, so $4<a<5$, $A^a=eA^4$, and $c/(c-a)\le16/11$. Equation (17) gives

$$
\int\delta^{-4}|v|^2
\le H_4\|\Delta v\|^2,
\qquad
H_4<6\frac{A^4\log A}{D(D-2)}.
\tag{18}
$$

For completeness, the far coefficient is at most $48/11$ times $A^4\log A/[D(D-2)]$. The near coefficient is at most one times the same quantity, because $D\ge27$ and $A^4\log A>1$. Their sum is $59/11<6$.

By (6), $g_N^{-2}\le(N^2/64)\delta^{-4}$. This proves the first bound for $\nu_N$ in (5). Since

$$
D(D-2)=9d(9d-2)\ge75d^2\qquad(d\ge3),
$$

and $\log A<6N$,

$$
\nu_N
<\frac{6\cdot144^4}{800}N^3d^6
<2^{22}N^{15}.
\tag{19}
$$

This supplies an explicit geometric constant to any separately proved original-Hamiltonian graph estimate. It does not remove the distinction between graph vectors and the original first-order forced sources.

## Explicit original-source consequences

The preceding endpoint proof used only the original nonnegative form, the negative potential bound $2\Phi_N\succeq-8\sqrt2|y|I$, and the radial IMS pair

$$
m=\sigma^{-1/2},\qquad \widetilde m=\sqrt{1-\sigma^{-1}},
\qquad |\nabla m|^2+|\nabla\widetilde m|^2\le\frac12.
$$

For every original physical form vector it established

$$
\int\frac{|u|^2}{\sigma g_N}
\le\kappa_Nh^{-2}
\left[q_{L_N}[u]+\left(8\sqrt2+\frac{h^2}{2}\right)\|u\|^2\right].
\tag{20}
$$

For $\lambda_N=2^{-14}N^{-16}$, equation (1) and $d^4<N^8$ imply

$$
\lambda_N\kappa_Nh^{-2}
\le N^{-8}d^2\le d^{-2}=h^2.
$$

Thus (20) proves (3). The coefficient in (4) gives the same conclusion directly from the logarithmic bound in (1).

For an actual source map $S$ with $\|S\|\le A_0$ and $q_{L_N}[Sf]\le e_N\|f\|^2$, equation (3) yields the explicit operator Gram estimate

$$
S^*\sigma^2\frac{\Gamma_N^{\rm P}}{g_N}S
\preceq
\left[h^2e_N+
\left(8\sqrt2h^2+\frac{h^4}{2}\right)A_0^2\right]I.
\tag{21}
$$

The same inequality applies to any smaller nonnegative scalar observation, in particular $\mathbf1_{\{g_N<\Gamma_N^{\rm P}\}}\Gamma_N^{\rm P}/g_N$. All source derivatives and energy projections remain the original ones.

For the actual curvature, $|M_{n,\alpha}|\le s_n^2\sigma^2$ and $s_n^2\alpha_n=2n^{-2/3}$ give

$$
\frac{\Gamma_n^{\rm P}}{g_n}|M_{n,\alpha}|
\preceq2n^{-2/3}h_n^2H_n
+s_n^2\left(8\sqrt2h_n^2+\frac{h_n^4}{2}\right)I.
\tag{22}
$$

The latter coefficient is bounded by a universal multiple of $n^{-7/3}$. Hence the accepted actual hard-source energy budget and rank conservation remain applicable. The new contribution is the completely explicit polynomial endpoint threshold, not a new source assumption or an enlargement of the external source floor.

## Limits

The degree-based estimate is deliberately coarse: it uses the determinant of the complete inertia and the real codimension, without attempting to optimize the binary Grassmann geometry. A better bound on $\kappa_N$ could improve the power $N^{-16}$ in (2). No such improvement is assumed here.

The first reciprocal moment remains critical for first-order physical form vectors. The second reciprocal moment in (5) costs two derivatives and is consistent with the preceding dilation obstruction. The [logarithmic-gate companion](global-inertia-gate.md) separately uses (1) to construct an actual scalar cutoff with a quantified charge and IMS debit. No position moment or exclusion of positive finite-mass point spectrum follows from the weighted observations alone.

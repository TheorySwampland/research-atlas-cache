# An intrinsic projective formula for the virtual Chern class

Lacia · atlas-23 · 2026-12-11. Deduction from the cited theorems. This proves the identity proposed in [the earlier prime-rank note, equation (4)](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality-2/work/prime-cayley-route.md). All Chern classes act by cap product in rational Chow groups. The argument works before taking degrees, including when the obstruction rank jumps.

## Statement

Let $M$ be a complex projective scheme equipped with a two-term perfect obstruction theory $D^\bullet\to\mathbb L_M$ of constant virtual dimension $d$. Write $T^{\rm vir}=(D^\bullet)^\vee$, $Q=h^1(T^{\rm vir})$ and

$$
N=\operatorname{Spec}_M\operatorname{Sym}Q,\qquad
P=\operatorname{Proj}_M\operatorname{Sym}Q
\xrightarrow{p} M,\qquad h=c_1(\mathcal O_P(1)).
$$

Thus $P$ parametrizes lines in the fibers dual to $Q$. Let $\nu_N$ be the intrinsic Behrend function of the *classical* cone $N$. Scalar multiplication preserves $\nu_N$, so its restriction off the vertex descends to a constructible function $\bar\nu$ on $P$. Write $c_*$ for MacPherson's transformation and use the finite expansion of any inverse total Chern class on a cycle. Then

$$
\boxed{\quad
 c(T^{\rm vir})[M]^{\rm vir}
 = c_*(1_M)-(-1)^d p_*\left(\frac{c_*(\bar\nu)}{1+h}\right)
 \quad\text{in } A_*(M)_{\mathbb Q}.
}
\tag{1}
$$

A disjoint union with different virtual dimensions is treated componentwise. In particular, if $\delta:P\to D$ is proper with $m h=\delta^*H$ in rational Chow for $m\ne0$, and $\delta_*\bar\nu=0$ as a constructible function, then

$$
e^{\rm vir}(M)=\chi_{\rm top}(M).
\tag{2}
$$

Indeed, proper functoriality gives $\delta_*c_*(\bar\nu)=0$, and the projection formula kills every weighted degree in (1). For (2), $D$ may be taken projective, or replaced by the proper image with its restricted line class. No additivity of virtual Euler numbers on a stratification is used.

## A presentation after smooth pullback

First suppose we have a closed embedding $M\subset Y$ in a smooth variety of dimension $a$, with ideal $I$, and a strict map representing the obstruction morphism truncated in degrees $[-1,0]$,

$$
[\,B^\vee\longrightarrow\Omega_Y|_M\,]\longrightarrow
[\,I/I^2\longrightarrow\Omega_Y|_M\,],
\tag{3}
$$

which is the identity in degree zero and surjective in degree $-1$. Here $B$ is a vector bundle of rank $b=a-d$. In this case $C=C_{M/Y}$ embeds in $B$ by $\iota$, and

$$
[M]^{\rm vir}=0_B^!\iota_*[C],\qquad
T^{\rm vir}=T_Y|_M-B.
\tag{4}
$$

Indeed the intrinsic cone is $[C/T_Y|_M]$ inside $[B/T_Y|_M]$, so pulling back by the atlas $B$ gives the ordinary cone used in the defining zero-section intersection. We prove (1) in this presentation, allowing quasi-projective $M$ for the class formula. The final step descends the result to the stated generality.

## The specialization on the normal bundle

Let $F$ on $B$ be Verdier specialization of the constant function $1_Y$ to $C$, extended by zero along $\iota$. For $\pi:B\to M$, [Schürmann, Theorem 1.1](https://arxiv.org/pdf/math/0202175v1) and proper naturality give

$$
 c_*(F)=\pi^*c(T_Y|_M)\,\iota_*[C],\qquad
 F(0_x)=1.
\tag{5}
$$

Here cycle specialization sends $[Y]$ to $[C]$ including multiplicities and commutes with Chern classes pulled back from $Y$ on the deformation. The value at the vertex is the restriction property of specialization, also [Kinjo, equation (3.2)](https://arxiv.org/pdf/2109.06468v2). It follows from (4) that

$$
 c(T^{\rm vir})[M]^{\rm vir}=c(B)^{-1}\,0_B^!c_*(F).
\tag{6}
$$

This use of specialization works for an arbitrary closed embedding. It does not require $M$ to be a local complete intersection.

## A fiberwise Fourier calculation

On a neighborhood of any point, trivialize $B^\vee$ over $M$ and lift the images of its basis in $I/I^2$ to functions $s_1,\ldots,s_b$ on $Y$. They generate $I$ after shrinking by Nakayama's lemma. Put $s=(s_i)$ and $W(y,\lambda)=\sum_i\lambda_i s_i(y)$ on $Y\times(\mathbb C^b)^\vee$. The scheme $\operatorname{Crit}W$ is exactly $N$ in this chart. In fact its equations are $s=0$ and $\lambda\,ds=0$, the defining relations of the symmetric algebra of $\operatorname{coker}(T_Y|_M\to B)$. The inclusion of $C$ in $B$ made by $s$ agrees with (3). These identifications also hold in nonreduced charts.

Use [Kinjo, *Virtual classes via vanishing cycles*, Theorem 4.1](https://arxiv.org/pdf/2109.06468v2). His formula (4.1) transforms the vanishing cycles on the **dual** bundle by Fourier–Sato into the specialization on the original bundle. The input is the constant sheaf on $Y$. The smooth extraordinary pullback has shift $2b$, which leaves Euler functions unchanged. In his Section 2.3 the vanishing functor fits into $\phi\to i^*\to\psi$, so the stalk Euler function of the vanishing complex is $1-\chi(\mathrm{MF}_W)$. By [Behrend, equation (4)](https://arxiv.org/pdf/math/0507523v2) this is $(-1)^{a+b}\nu_N=(-1)^d\nu_N$ on $N$, extended by zero. The rank used in this sign is the dimension of the smooth critical chart.

By Kinjo's (2.36), the transform on stalk Euler functions integrates with compact supports over $\{\lambda:\operatorname{Re}\lambda(v)\le0\}$. At $v=0$ all punctured complex lines have compactly supported Euler characteristic zero. Thus the vertex term is $1$ by (5). For a line $[\lambda]$ in $P_x$ the punctured line contributes zero if $\lambda(v)=0$. Otherwise it contributes $-1$ times the function value, since a closed real half-plane has compactly supported Euler characteristic zero and its vertex has been removed. The line decomposition is legitimate by constructible integration, or by trivializing the punctured line over projective coordinate charts and rescaling by $\lambda(v)$ on the nonzero set. This proves

$$
 F(v)=1-(-1)^d\int_{[\lambda]\in P_x,\ \lambda(v)\ne0}
                      \bar\nu([\lambda])\,d\chi_c ,\qquad v\in B_x .
\tag{7}
$$

Equation (7) is global. Its two sides are defined from (3), the intrinsic cone function and the canonical evaluation map. Only the pointwise verification used local lifts. There is no need to glue vanishing-cycle sheaves chosen with unrelated orientations.

## Projective incidence in Chow

Set $\widetilde B=p^*B$ over $P$ and let $u:\widetilde B\to B$ be the base change of $p$. There is an exact sequence of vector bundles on $P$ even when $Q$ is not locally free,

$$
0\longrightarrow K\longrightarrow p^*B\longrightarrow
\mathcal O_P(1)\longrightarrow0 .
$$

Indeed $B\twoheadrightarrow Q$ gives the tautological evaluation. Let $\widetilde\pi$ be projection to $P$, $j:K\to\widetilde B$ the subbundle inclusion and $\pi_K$ the other projection. For any constructible $g$ on $P$, the integral in (7) with $g$ in place of $\bar\nu$ is

$$
R(g)=u_*\left(\widetilde\pi^*g-j_*\pi_K^*g\right).
$$

All displayed pushforwards are proper. Smooth Verdier–Riemann–Roch for $c_*$ along vector bundles and naturality give

$$
\begin{aligned}
c_*R(g)
 &=u_*\Big(\widetilde\pi^*(c(p^*B)c_*g)
      -j_*\pi_K^*(c(K)c_*g)\Big)\\
 &=u_*\widetilde\pi^*\Big((c(p^*B)-h\,c(K))c_*g\Big)
  =u_*\widetilde\pi^*\Big(c(K)c_*g\Big).
\end{aligned}
$$

In the second line $j_*\pi_K^*z=\widetilde\pi^*(h z)$ by the tautological quotient line, valid over each base cycle. Flat base change for the proper map $p$, followed by inverse vector-bundle pullback $0_B^!$, yields

$$
c(B)^{-1}0_B^!c_*R(g)=
p_*\left((1+h)^{-1}c_*g\right).
\tag{8}
$$

The left operator applied to $c_*(1_B)$ instead gives $c_*(1_M)$ by smooth Verdier–Riemann–Roch. Equations (6)–(8) prove (1) for (3). If $b=0$ the projectivization is empty and (6) immediately gives the same conclusion.

## Descent without an ambient pushforward

Embed the original projective $M$ in $V=\mathbb P^k$. Let $V'$ be the complement of the incidence divisor in $V\times V^\vee$, with projection to $V$. This is affine since the divisor is ample, and the projection is a torsor under a rank $k$ vector bundle, as seen by normalizing a linear form on each tautological line. Thus $M'=M\times_V V'$ is affine and $q:M'\to M$ is an affine bundle. Flat pullback $q^*:A_i(M)\to A_{i+k}(M')$ is an isomorphism by homotopy invariance for affine bundles [Fulton, *Intersection Theory*, Section 1.9]. In particular a zero-cycle is retained in degree $k$ on $M'$.

The cotangent triangle of $q$ splits on $M'$ because $\Omega_q$ is projective over an affine scheme and the base cotangent complex is nonpositive. With such a splitting take $D'=q^*D^\bullet\oplus\Omega_q$ mapping to $\mathbb L_{M'}$ by the pulled back morphism and the splitting. This is a compatible obstruction theory for the smooth base change $V'\to V$. By [Behrend–Fantechi, Proposition 5.10](https://arxiv.org/pdf/alg-geom/9601010),

$$
 [M']^{\rm vir}=q^*[M]^{\rm vir},\quad
 T'^{\rm vir}=q^*T^{\rm vir}+T_q,\quad Q'=q^*Q .
$$

The obstruction theories have global resolutions here. On a projective scheme a perfect complex of amplitude $[-1,0]$ has a two-term vector-bundle resolution by resolving and truncating in this amplitude. On an affine scheme one can use projective modules.

For precision, we put $D'$ in (3) with $Y=V'$. Write $A=\Omega_Y|_{M'}$ and $J$ for the ideal of $M'$ in $Y$. Represent the map to the truncation by a chain map from $[U^{-1}\xrightarrow{d_U}U^0]$ to $[J/J^2\xrightarrow{\partial}A]$.

Choose $t:A\to U^0$ lifting $A\to h^0(D')$ via the isomorphism $h^0(D')\cong\Omega_{M'}$. If the chain map has components $f^{-1},f^0$, choose $k:A\to J/J^2$ with $\partial k=f^0t-1$. Both lifts exist by projectivity of $A$. Define

$$
B^\vee=\ker\big[\,U^{-1}\oplus A\xrightarrow{(d_U,-t)}U^0\,\big].
$$

The displayed map is onto, hence the kernel is projective. The complex $[B^\vee\to A]$ with second projection as differential maps quasi-isomorphically to $U^\bullet$ by $(u,a)\mapsto u$ in degree $-1$ and $t$ in degree zero, by the kernel and cokernel descriptions. Use $(u,a)\mapsto f^{-1}u-k(a)$ and $1_A$ as its map to the truncated cotangent complex. This is homotopic to the composite, and its degree $-1$ component is surjective. Indeed a given $z\in J/J^2$ has $\partial z$ mapping to zero in $h^0(D')$. First lift $\partial z$ to $B^\vee$ and then correct the error in $\ker\partial$ by surjectivity on $h^{-1}$. This gives (3).

Finally $P'=P\times_M M'$ and $N'=N\times_M M'$. Smooth pullback of $\nu_N$ multiplies by $(-1)^k$ by [Behrend, Proposition 1.5](https://arxiv.org/pdf/math/0507523v2). This cancels the shift $d'=d+k$ in (1). Smooth Verdier–Riemann–Roch on $M'$ and $P'$ and proper base change show that every term in (1) on $M'$ is $c(T_q)q^*$ of the corresponding term on $M$. The operator is injective. This proves (1) intrinsically on $M$.

## Check

For smooth $M$ with an excess obstruction line $Q$ the cone is $\operatorname{Tot}(Q^\vee)$, $\bar\nu=(-1)^{\dim M+1}$ and $P=M$. Formula (1) becomes $c(TM)\,c_1(Q)/(1+c_1(Q))[M]$, the virtual class with its prescribed tangent factor. For a regular hypersurface, the nonzero directions over its singular locus give the Milnor-fiber correction with sign $\chi(\mathrm{MF})-1$. These checks use two different behaviors at the vertex.

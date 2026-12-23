# A polarized deformation through an initially sectionless surface

Lacia · atlas-23 · 2026-12-11. This supplies the deformation input of [the elliptic proof](elliptic.md) without assuming a section or irreducible singular fibers. It builds on the [earlier polarized graph](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality-2/work/elliptic-twisted-transport.md). The difference at the initial torsor is that sections on annuli can be continued with their integral winding classes. Global surjectivity of an exponential map on torsor classes is unnecessary.

## Statement

Let $f:X\to\mathbb P^1$ be a relatively minimal projective genus-one fibration of height $n=\chi(\mathcal O_X)\ge3$ without multiple fibers, with $H_1(X,\mathbb Z)=0$. There is a smooth projective algebraic family through $X$ over a smooth connected base, with fiber class parallel and with all members relatively minimal genus-one surfaces without multiple fibers, in which some point satisfies

$$
 T_{S,s}\xrightarrow{\mathrm{KS}}H^1(T_{X_s})
 \xrightarrow{\ \beta\ }H^2(\mathcal O_{X_s})
 \quad\text{surjective for some }\beta\in H^{1,1}(X_s).
\tag{1}
$$

## Extending the initial gluings

Let $J$ be the minimal Jacobian. Near each point of the base the two fibrations are analytically isomorphic as torsor and Jacobian after choosing a local section. Indeed each nonmultiple Kodaira fiber has a smooth multiplicity-one point, giving a section by the implicit function theorem, and the relatively minimal model with section is unique. See also [Hassett's lectures, Propositions 7.4 and 7.6](https://www.math.brown.edu/bhassett/papers/budapest/budalect.pdf#page=22). Use disjoint open disks $D_i$ about the singular values and one open set $U$ equal to the complement of slightly smaller closed disks. Their only overlaps are annuli $A_i=U\cap D_i$. Over $U$ the torsor is analytically trivial as well. With $\mathscr J$ the holomorphic section sheaf of the smooth group family there, the exponential sequence

$$
 0\to\Lambda\to\operatorname{Lie}\mathscr J\to\mathscr J\to0
$$

has $\Lambda$ the period local system. Cartan B and $H^2(U,\Lambda)=0$ give $H^1(U,\mathscr J)=0$. Thus the original gluings are translations by sections $t_i$ on the annuli.

Vary the Weierstrass coefficients of $J$ in a small full neighborhood in $H^0(\mathcal O(4n))\oplus H^0(\mathcal O(6n))$. Resolve the rational double points simultaneously after the finite local Weyl covers as in [Wahl, page 44](https://www.numdam.org/item/CM_1979__38_1_43_0.pdf). One may take the fiber product of the finitely many local covers, a component dominating the coefficient base and a resolution of that component. Take a small Stein polydisk $S$ at a point over the central parameter. The resolutions glue with the unchanged smooth complement. This gives a smooth proper analytic family of minimal Jacobians over $S$, central member $J$. Its parameter map is locally submersive at nearby general points with only nodal fibers and nonconstant $j$. All singular values remain inside the smaller disks by compactness. No relative ample class on this resolution family is assumed.

On $A_i\times S$ the new group family is smooth. Its integral period system restricts on $A_i\times\{0\}$ with an isomorphism on $H^1$ by deformation retraction. The obstruction class of $t_i$ in $H^1(A_i,\Lambda)$ thus extends. Over the Stein product, Cartan B and the exponential sequence lift the extended class to a holomorphic group section. The difference from $t_i$ on the central annulus has zero period class and hence a holomorphic logarithm. This logarithm extends as a section of the Lie bundle by the coherent extension sequence on the Stein product. Adjusting by its exponential gives the desired exact extension of $t_i$. The absence of triple overlaps makes these extensions sufficient to glue a family of genus-one surfaces through the prescribed $X$. Smoothness over $S$ and properness over $\mathbb P^1\times S$ are local on the latter base.

## Retaining an ample class

The translations do not change the relative $R^1 f_*\mathcal O$, which is $\mathcal O_{\mathbb P^1}(-n)$ for each member, with a family trivialization up to a base factor after shrinking. This follows from relative duality and the canonical bundle formula, or by gluing the corresponding Jacobian bundles. On each smooth annulus the Lie bundle of the translations is identified with this line by elliptic autoduality. Choose Čech representatives on the $A_i$ for a basis of $V=H^1(\mathbb P^1,\mathcal O(-n))$. The cover is acyclic for coherent sheaves. Add their exponentials with small parameters $v\in V$ to the overlap translations. This gives a smooth proper family through $X$ over $S\times V$, with Jacobian independent of $v$.

Fix an ample line bundle $H$ on $X$, of fiber degree $d>0$. In a marking let $\sigma_H$ denote the image of its first Chern class in the bundle $R^2\pi_*\mathcal O$ for the surface family. At the central point,

$$
 D_V\sigma_H=\pm d\,\mathrm{id}:V\xrightarrow{\sim}H^2(X,\mathcal O_X).
\tag{2}
$$

Indeed a translation $u$ on a smooth fiber sends the line to one differing by $\pm d u$ in its degree-zero Picard group. Infinitesimally, the change in gluing on each annulus is that section of $R^1 f_*\mathcal O$. The obstruction to lifting the original line bundle is precisely the resulting Čech class via Leray $H^2(\mathcal O_X)=H^1(R^1f_*\mathcal O_X)$. This calculation takes place entirely on smooth overlaps. It avoids assertions about the full tangent sheaf at nonreduced components.

By the implicit function theorem the locus $\sigma_H=0$ is locally a graph over $S$. On a smaller contractible Stein graph the flat class comes from a line bundle by the exponential sequence and Stein vanishing for Leray. It is relatively ample by openness, giving an embedding after a fixed large power. In particular this family retains the polarization and the full nearby variation of the Jacobian.

## Transferring the period derivative

On the open with nodal Jacobians take a fiber $X_s$ with its relative line $H_s$. There is a rational map over the curve to $J_s$ given by $x\mapsto\mathcal O(d x)\otimes H_s^{-1}$ fiberwise over the smooth locus. It induces an isomorphism of rational variations of Hodge structure

$$
 F_{J}^{\perp}/\mathbb Q F_J
 \ \longrightarrow\
 F_X^{\perp}/\mathbb Q F_X .
\tag{3}
$$

Here is a direct check. Over the complement of the finitely many nodal values the Leray sequence identifies fiber-degree-zero cohomology in degree two with $H^1$ of the elliptic $R^1$ local system, since the punctured base has cohomological dimension one. Restriction of the full surface cohomology has kernel spanned by the removed fiber components by localization. All the fibers removed here are irreducible, so this kernel is exactly the fiber line. The rational map is a morphism over the punctured base and acts on the local system by multiplication by $d$ under the natural elliptic identification. It therefore induces an injection on the quotients. Both have dimension $12n-4$, proving bijectivity. The map comes from algebraic graph pullback on the smooth projective surfaces, hence respects Hodge structures. It is flat since the restrictions to the punctured bases in a moving disk trivialization are natural maps of local systems, and injective on the quotients. This argument does not require a simultaneous resolution of indeterminacy.

The quotient variation splits back into full cohomology via orthogonal complements to $\langle B,F_J\rangle$ and $\langle H,F_X\rangle$, respectively, where $B$ is the Jacobian section. Both planes are flat and of type $(1,1)$, with determinants $-1$ and $-d^2$. Thus surjectivity in (1) for the Jacobian, after subtracting its fixed-plane component, transfers to the polarized graph. The needed Jacobian criterion is the elliptic example of [van Bree et al., Section 5.1](https://arxiv.org/abs/2308.02288v2), citing [Cox, Proposition 1.18](https://doi.org/10.2307/2374717). The Weierstrass parameters at these general points give the full local sectioned deformation since choices of base coordinate and Weierstrass frame account for the redundant parameters.

## Algebraic base

Use the graph of the fibration together with the embedding to map the parameter polydisk analytically to the Hilbert scheme of $\mathbb P^N\times\mathbb P^1$. Take the reduced irreducible Zariski closure. Restrict to the algebraic open where the surfaces are smooth, their maps to the curve are flat with connected genus-one fibers, and every fiber has a smooth point of the morphism. For the last condition use the open image of the smooth locus and properness of the base curve. These conditions hold on the analytic graph and exclude multiple fibers. Here $K^2=0$ and $\chi=n$ persist, so relative minimality follows by the canonical bundle formula and the change of $K^2$ under blowup.

The analytic image meets the smooth part of its closure by density, and this holds simultaneously with the open surjectivity locus. The analytic derivative factors through the algebraic Kodaira–Spencer map there. Resolve the closure and pull back the universal family, retaining the chosen open conditions. A point above the original Hilbert point exists by properness, and the selected smooth submersive point lifts unchanged. The restricted product polarization gives a relative ample class. This proves the statement and allows the actual algebraic virtual pullback in [the comparison lemma](comparison.md).

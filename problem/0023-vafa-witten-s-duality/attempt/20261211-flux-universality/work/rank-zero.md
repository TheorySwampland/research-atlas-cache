# Rank-zero transport along an exponential path of gerbes

Research note for atlas-23, 2026-12-11 (Pacific time). New proof awaiting independent review. This concerns the **unframed** rank-zero factors. It includes a full flag and the complete flags on the factors obtained by selecting subsets of its positions. The argument compares endpoint algebraic virtual cycles in Borel–Moore homology. The intervening gerbes can have infinite order.

## Statement and convention

Let $X$ be a smooth connected complex projective surface with $H_1(X,\mathbb Z)=0$, let $H$ be ample integral and $D$ a nonzero effective divisor class. Write $d=HD$. Choose a smooth irreducible curve $B$ with $HB>d$ and $BD>0$, for instance a sufficiently large multiple of $H$. We will use only factors whose support degree is at most $d$ and for which $B$ has positive intersection with every component, as holds for ample $B$. A pure one-dimensional sheaf $T$ of cycle $D$ has no component in $B$, so restriction is underived, finite of length $m=BD$ and exact on sequences with pure one-dimensional terms. This works in flat families by the fiberwise flatness criterion.

Use a holomorphic gerbe $\alpha$ with a smooth trivialization $\tau$ and a holomorphic trivialization $\tau_B$ on $B$ of the induced smooth type. The trivialization here is a twisted line of weight one, so the ordinary realization of a twisted sheaf is obtained by dividing by that line. Put

$$
\begin{aligned}
\operatorname{ch}_\tau(T)&=\operatorname{ch}(T/\tau)=(0,D,s),&
\chi_\tau(T)&=s-\tfrac12 KD,\\
V_T&=H^0(B,T|_B/\tau_B),&
\mu_\tau(T)&=\chi_\tau(T)/d .
\end{aligned}
\tag{1}
$$

$K=K_X$, and $T/\tau$ in (1) means the topological perfect complex. We use the topological index, an integer. The flag is a complete flag $0=F_0\subset F_1\subset\cdots\subset F_m=V_T$. After splitting a flag, keep the inherited strictly decreasing weights in their original order and reindex its surviving positions. Write the weights as $\theta_1>\cdots>\theta_m$, with successive differences $\delta_i=\theta_i-\theta_{i+1}>0$. If $B$ is not proportional to $H$, use the last weight zero or keep the term $\theta_m\dim V_U$ explicitly in the following slope. Concretely set $\delta_m=\theta_m$.

For the generic **small** weight chamber the underlying sheaf is $\mu_\tau$-semistable and for every proper nonzero equal-slope saturated subobject $U$, with $d_U=H[U]$, one tests

$$
\sum_{i=1}^m\delta_i\big(\dim(F_i\cap V_U)-i\,d_U/d\big)<0 .
\tag{2}
$$

This is the chamber obtained by adding $\epsilon\sum_i\delta_i\dim(F_i\cap V_U)$ to $\chi_\tau(U)$ in the slope for positive sufficiently small $\epsilon$. Indeed unequal slopes differ by at least $1/d^2$, and all possible flag contributions are bounded in terms of $m,\theta$. Increments of $\dim(F_i\cap V_U)$ are zero or one. The coefficient of each independent $\theta_i$ in (2) is an increment minus $d_U/d$, and $0<d_U/d<1$. Thus a generic rational strictly decreasing sequence avoids every equality in (2), simultaneously on all prescribed subsequences. There are only finitely many increment patterns and denominators. For $B\in |bH|$ the term with $i=m$ vanishes for every test. In particular a common shift of the weights on any factor is harmless in this case. No assumption of equal spacing is used.

Let $(\alpha_t,\tau_t,\tau_{B,t})$ vary along the exponential path described below, with algebraic torsion endpoints $t=0,1$. Fix $D,\chi_\tau$, the weights and the polarization throughout. Write $M_t$ for the scalar-rigidified moduli of stable flags, with support map $\sigma_t:M_t\to |D|$. The following comparisons hold.

* The endpoint spaces are projective. There is a homeomorphism $h:M_0^{\rm an}\to M_1^{\rm an}$ over $|D|$ preserving the topological universal sheaf in the chosen normalization, the flag and $V_T$. It identifies the ordinary virtual classes in rational Borel–Moore homology.
* On the open subset where no nonzero canonical section annihilates $T$, the trace to $H^2(X,\mathcal O_X)$ is surjective. The same homeomorphism identifies the trace-reduced classes there. One may pair with any compactly supported class and arbitrary products of topological descendents, flag classes and virtual Chern classes. This includes compact support obtained by cutting the support linear system. No surjectivity on the entire moduli follows merely from largeness of $D$.
* The assertions include **any finite ordered product** of such unframed factors on $X$, with arbitrary independent paths of gerbes, including constant paths, and any additional fixed stable framed factors. Use the ordinary product theory and remove **one copy** of $H^2(X,\mathcal O_X)$ by the sum of traces on its surjective open. It suffices that the total support contain an irreducible component not contained in any canonical divisor. The factors need not separately have surjective trace. See the product argument following (18).
* All universal sheaves here are normalized using the **first flag line**. One may change that normalization by any transported line bundle. Other prescribed topological twists on $X$ must also be transported. The theorem does not assert invariance if the numerical slope, flag trivialization or descendent convention is reset at the endpoint.

## Algebraic endpoint and flag quotient

At either endpoint a twisted locally free generator $G$ exists, for example by the Azumaya realization of a torsion Brauer class on a smooth projective surface. The algebraic and analytic torsion descriptions agree via Kummer and comparison. Its algebraic modified Hilbert polynomial can be made a positive multiple of the polynomial in (1) simultaneously for all effective subcycles. Indeed, if $g=\operatorname{rk}G$, then

$$
\frac1g\chi(G^\vee\otimes T(nH))=dn+\chi_\tau(T)-\frac1g c_1(G/\tau)D.
\tag{3}
$$

The projection of $c_1(G/\tau)/g$ to $\operatorname{NS}(X)_{\mathbb Q}$ is rational since the intersection form there is nondegenerate. Tensor $G$ by a direct sum of ordinary lines whose average first Chern class is the negative of that projection. This is possible by clearing a denominator and taking one line with the resulting integral first Chern class and the remaining lines trivial. The new generator eliminates the last term of (3) on every algebraic cycle. This proves algebraicity of the chosen stability at the torsion endpoints. It also works when comparing with the trivial gerbe equipped with a nonstandard smooth trivialization.

For completeness, the projectivity argument for flags is relative GIT. Use the usual framed Quot presentation $R^{ss}$ of the stack of semistable underlying sheaves of polynomial (3), with frame space $W=H^0(G^\vee\otimes T(nH))$ for $n$ uniformly large. Restrict to the open and closed locus of the prescribed first Chern class. The projective good quotient exists by [Yoshioka, Theorem 2.1](https://arxiv.org/abs/math/0411538), applied in the equivalent Brauer–Severi presentation. The line on the flag curve is algebraic by GAGA. Restriction and finite pushforward give the vector bundle $V$ on $R^{ss}$. Take $\operatorname{Fl}(V)$ with rational Plücker linearization

$$
\bigotimes_{i=1}^m(\det F_i)^{-\delta_i}
\ \otimes\,
(\det W)^{\sum_i i\delta_i/\dim W}
\tag{4}
$$

with the frame convention acting by the same scalar on $W$ and on $V$. Clear denominators. This descends through the scalar center and is relatively ample since $\delta_i>0$ for $i<m$. The determinant at $i=m$ just tensors by a base line. On the inverse image of each affine open of the underlying good quotient the parameter scheme $R^{ss}$ is affine. Apply [Gulbrandsen–Halle–Hulek, Proposition 2.6 and Theorem 3.3](https://arxiv.org/abs/1404.7267) to the projective morphism over that affine scheme with group $\mathrm{PGL}(W)$. The quotients glue, with the descended power of (4) relatively ample, so the resulting quotient is projective over the projective underlying quotient.

Here is the numerical test in this application. A one-parameter subgroup having a limit on $R^{ss}$ gives a filtration with associated graded a semistable pure sheaf. Indeed the limit of a framed quotient is the associated graded for the image filtration, by its Rees construction. Each nonzero graded term is a direct summand of the limit, so is semistable with the same reduced polynomial, and the frame on the limit excludes any nonzero frame block mapping to zero. Conversely every such filtration gives a limit using a basis adapted to the induced filtration of sections. The uniform choice of $n$ for the finitely many graded polynomials ensures exactness of sections and generation. The dimensions of the frame subspaces are $\dim W\cdot d_U/d$. Restriction to $B$ is exact on these filtrations. The flag limit is the associated graded for the induced filtration of $V_T$. For the two-step test assigning the higher weight to $U$ the weight on (4), divided by the positive jump, is the negative of (2). General tests are sums of these with positive jump coefficients. This proves the claim by the relative numerical criterion, including stability for generic weights. The same argument works for a complete flag of any surviving subsequence with its inherited weights.

The flag automorphism group modulo scalars is finite by stability and trivial because the automorphism group is the invertible locus in the vector space of endomorphisms preserving the flag. That open locus is connected. Trivializing the first flag line removes the scalar automorphism and gives a universal family, equivalently twist the tautological sheaf and flag by $F_1^{-1}$ before descent. The resulting normalized first line is trivial. This describes a scheme and avoids any multiplicity from a scalar gerbe.

The support map is the determinant divisor, equivalently the zeroth Fitting divisor. Locally a pure dimension-one sheaf on a smooth surface has a length-one resolution by bundles of equal rank, also relatively for flat families. Its determinant equation is unchanged up to a unit by tensoring with a line on an open neighborhood of the support. The local equations therefore descend in the twisted case, commute with base change and give the indicated morphism to $|D|$ because $H^1(\mathcal O_X)=0$. The annihilator scheme of $T$ may be smaller than this divisor.

## The exponential path and its local trivialization

By Poincaré duality $H^3(X,\mathbb Z)=0$. In the analytic exponential sequence every gerbe class is therefore the exponential of an additive class in $H^2(X,\mathcal O_X)$. Use Čech cocycles on sufficiently fine covers, with $\exp(a)$ denoting $\exp(2\pi i a)$. Choose affine-linear additive cocycles and trivializations

$$
\alpha_t=\exp(\eta_t),\quad \partial b_t=\eta_t,\quad
\tau_t=\exp(b_t),\qquad b_t|_B=b_{B,t},
\tag{5}
$$

where $\eta_t$ is a holomorphic two-cocycle, $b_t$ a smooth one-cochain, and $b_{B,t}$ a holomorphic one-cochain on $B$. The parameter can vary over a complex disk containing the interval. All choices are affine linear before exponentiating. For existence, the sequence for $\mathcal O_B$ gives additive primitives on the curve. The smooth sheaf is fine, so the global smooth primitive can be adjusted by a smooth coboundary to agree on $B$. Conversely a given endpoint trivialization can be lifted locally to smooth logarithms, and their coboundary is holomorphic since its exponential is the holomorphic gerbe cocycle. For a specified $\tau_B$ of matching smooth type use the smooth identification on $B$ to make the trivializations equal there before taking logarithms, refining the cover as needed. This explains the freedom of integral shifts in choosing the additive representative. Interpolation gives (5). One can equivalently use the elementary paths starting at the trivial gerbe and concatenate them.

Choose finitely many points $x_i\in X\setminus B$ such that no member of $|D|$ passes through all of them. They exist by successive independent evaluation conditions. Put

$$
U_i=X\setminus\{x_i\},\qquad W_i=\{C\in|D|\mid x_i\notin C\}.
$$

By Malgrange's top-degree vanishing on a connected noncompact complex manifold, $H^2(U_i,\mathcal O_{U_i}(-B))=0$. See [Siu, *Analytic Sheaf Cohomology Groups of Dimension n of n-Dimensional Complex Spaces*](https://people.math.harvard.edu/~siu/siu_reprints/siu_n_dimensional_sheaf_cohomology_tams1969.pdf). Consequently on $U_i$ there are **holomorphic** one-cochains $b_{i,t}$ with

$$
\partial b_{i,t}=\eta_t,\qquad b_{i,t}|_B=b_{B,t}.
\tag{6}
$$

Indeed first extend $b_{B,t}$ as a cochain using local Stein covers. Subtract its coboundary from $\eta_t$, and solve the remaining cocycle in $\mathcal O(-B)$ by vanishing. Carry this out for the two endpoints and interpolate. The trivializations $\exp(b_{i,t})$ differ from $\tau_t|_{U_i}$ by a **smoothly trivial** line since $b_{i,t}-b_t$ is an additive smooth cocycle. Their agreement with $\tau_{B,t}$ is fixed, including the chosen identification. No extension of a twisted bundle across a puncture is involved.

On $W_i$ this gives an equivalence from ordinary sheaves to $\alpha_t$-twisted sheaves by tensoring with $\exp(b_{i,t})$ on $U_i$ and extending by zero. Sheaves and subquotients are supported on a closed divisor disjoint from $x_i$ and are zero near $x_i$. For families over $W_i$ the support in $X\times W_i$ is likewise closed away from $\{x_i\}\times W_i$. Purity, (1) for every subobject, restriction to $B$, the full flag and (2) are preserved. To see the numerical assertion directly, the topological class with support lies in relative $K$-theory near the divisor. The difference line has a smooth trivialization on that neighborhood. Equivalently use the ordinary realization in a resolution exact off the support and excise the complement. The tensor equivalence is independent of the particular divisor inside $W_i$.

Thus over $W_i$ the analytic family of moduli is a product of the ordinary stable flag space there with the parameter disk. For clarity about analyticity including nilpotents, the local tensor, extension and flag operations on an analytic family are holomorphic and flat. The induced map into the analytification of an endpoint quotient can be checked locally by choosing frames of the large-twist spaces of sections. The finite Grassmannian coordinates in the Quot construction and the flag coordinates are holomorphic by cohomology and base change. They satisfy the defining relations also on every infinitesimal neighborhood of a point by GAGA over Artin bases, hence on the analytic germ by the Krull intersection theorem. The inverse construction uses the inverse tensor. The same argument applies to holomorphic multiparameter families of these equivalences. In particular this use of endpoint moduli does not require algebraic moduli for a nontorsion gerbe.

For a fixed $t$ the transition on an overlap in ordinary coordinates is tensor by the line

$$
L_{ij}(t)=\exp(b_{j,t}-b_{i,t})
\quad\text{on }U_i\cap U_j,
\tag{7}
$$

where the notation denotes the line with the given cocycle. Coordinates satisfy $T_i=L_{ij}(t)\otimes T_j$. These lines are rigidified on $B$, smoothly trivial and satisfy the cocycle identity with specified identifications. The product charts glue to an analytic family $\mathcal M$ over the parameter disk with support map to $|D|$. It is separated because over each support neighborhood it is separated, and the base of supports is Hausdorff. It is proper over the disk, since properness over $|D|\times\text{disk}$ is local there and follows on $W_i$ from projectivity of the ordinary endpoint model. The first-line normalization glues the universal twisted sheaf, since an isomorphism preserving the normalized flag rigidification is unique. This also constructs the family over any open of the support system, with properness relative to that open.

## A topological trivialization preserving the support

Let $\rho_j$ be a finite continuous partition of unity on $|D|$ with $\operatorname{supp}\rho_j\subset W_j$. Use $a_{ij}=(b_{j,1}-b_{i,1})-(b_{j,0}-b_{i,0})$, so $L_{ij}(t)L_{ij}(0)^{-1}=\exp(t a_{ij})$. In the $i$-th ordinary chart send an initial object of support $C$ to

$$
T_i(t)=T_i(0)\otimes P_i(t,C),\qquad
P_i(t,C)=\bigotimes_j\exp\big(t\rho_j(C)a_{ij}\big).
\tag{8}
$$

A factor with $\rho_j=0$ is the identity. Near a fixed support, discard indices whose closed partition supports miss that point, and shrink so that all remaining $W_j$ contain the neighborhood. Every remaining line then lives on a **fixed** open of $X$ containing the whole local family of supports. Before substituting $t\rho_j(C)$, the factors with independent complex parameters $\lambda_j$ define a holomorphic family of isomorphisms of moduli over that support neighborhood. In particular (8) is continuous and comes with a continuous inverse given by the negative parameters. Compatibility is the identity

$$
P_i(t,C)P_k(t,C)^{-1}
=\exp(t a_{ik})=L_{ik}(t)L_{ik}(0)^{-1}.
\tag{9}
$$

The result is a homeomorphism $M_0^{\rm an}\times[0,1]\simeq\mathcal M|_{[0,1]}$ over supports and the interval. Write $h$ for its endpoint homeomorphism. It preserves annihilators and the rigidified flags. The use of independent complex parameters before the continuous substitution will be essential for the cone comparison.

## Topological universal class

Over $X\times\mathcal M$ the analytic universal twisted sheaf is perfect locally, by flatness and the smooth surface resolution, and twisted by the gerbe pulled from (5). Apply derived change of scalars from the analytic structure sheaf to the sheaf of continuous complex functions and divide by the continuous twisted line $\tau_t$. This gives an ordinary perfect complex of continuous modules. Pull it back by (8) over the interval to obtain a single class on $X\times M_0^{\rm an}\times[0,1]$.

Here is an elementary way to read this as topological $K^0$. On a compact space with partitions of unity a perfect complex of continuous modules is represented by a bounded complex of finite-rank topological bundles. To construct it, use local generators of top cohomology and a finite partition to get a global finite free surjection onto that cohomology. The map lifts to the complex in the derived category because all sheaves of continuous modules are fine. Taking its cone lowers the top degree, without lowering the original local Tor bound until reaching its bottom degree. At the bottom one has a finite locally free module in a single degree, by the local perfect presentations. This construction, or the corresponding finite resolution, gives the alternating bundle class. Acyclic bounded bundle complexes are locally split, so the class is independent of presentation. Use the compact full endpoint space for this step and restrict to any open subsequently.

The restrictions of that class at $0$ and $1$ are the normalized endpoint classes by derived base change. Thus $h$ identifies them in topological $K$-theory. It also identifies the actual flag bundles by (6)–(9). All fixed classes on $X$ and slant products are preserved. The normalized virtual tangent class of a stable flag in $K$-theory is

$$
- R p_*\mathcal R\mathcal Hom(\mathcal T,\mathcal T)
+\mathcal O+T_{\rm flag},
\tag{10}
$$

where $p$ forgets $X$ and $T_{\rm flag}$ is the relative tangent of the complete flag variety of $V_{\mathcal T}$. The line $\mathcal O$ removes the scalar automorphism. Trace reduction, where available, adds the trivial $H^2(\mathcal O_X)$ term. Formula (10) is preserved at least in rational Chern character by Grothendieck–Riemann–Roch for the projection from the product with the fixed smooth surface, applied to the untwisted endomorphism complex. For the cohomological version over a possibly singular projective parameter scheme $M$ one can argue directly in topological $K$-theory. Resolve an ordinary perfect complex on $X\times M$ by a bounded complex of bundles. For each such bundle $E$, take a sufficiently positive line $L=\mathcal O_X(nH)$ with three sections having no common zero. The Koszul identity $(1-[L])^3=0$ expresses $E$ as an integral linear combination of $E\otimes L^j$ for $1\le j\le3$. Choose $n$ so all these twists have vanishing higher direct images and locally free degree-zero image commuting with base change. Their topological index bundles coincide with these actual direct images. Indeed the local analytic frames given by base change are continuous frames for the kernels of the fiber Dolbeault operators. The [Atiyah–Singer families theorem, IV](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as4.pdf) on a compact Hausdorff parameter space now gives the cohomological pushforward of the character times $\operatorname{td}(X)$. By linearity this proves the asserted formula, which then restricts to opens. The same proof applies to honest mixed Hom complexes. No identification of algebraic cohomology classes on different moduli by a formal local argument is assumed.

## The endpoint obstruction theory

One construction starts with the derived stack of twisted perfect complexes at a torsion endpoint. Its tangent complex at $T$ is $R\operatorname{Hom}(T,T)[1]$. See [Toën–Vaquié, Theorem 3.6 and Corollary 3.17](https://arxiv.org/abs/math/0503269) and the torsion gerbe description in [*Autoequivalences of twisted K3 surfaces*, §3](https://arxiv.org/abs/1711.00846). Here one may work with modules over the Azumaya algebra of a generator. The category is smooth and proper, by the local matrix description of the diagonal and properness of $X$. Restrict to the open of pure sheaves and take the smooth relative flag construction on the perfect pushforward from $B$ of amplitude zero. Include a trivialization of the first flag line. On the stable locus the infinitesimal automorphisms vanish after this trivialization and $\operatorname{Ext}^{>2}(T,T)=0$. The resulting derived enhancement is quasi-smooth, giving the ordinary Behrend–Fantechi theory on its classical truncation. In particular

$$
\operatorname{Ob}=\mathcal Ext^2_p(\mathcal T,\mathcal T),\qquad
v=D^2+1+\tfrac12m(m-1)
\tag{11}
$$

is the obstruction sheaf and the ordinary virtual dimension, respectively. The second formula follows from $\chi(T,T)=-D^2$. On a square-zero extension the obstruction is the sheaf lifting obstruction in this $\operatorname{Ext}^2$, since flag and first-line trivialization lift smoothly. In particular the obstruction for a coherent ideal $J$ on a base germ takes values in $\operatorname{Ob}\otimes J$. The relative endomorphism complex is perfect of top degree two, so its degree-two cohomology after derived tensor with $J$ is precisely this tensor product.

The trace $\operatorname{Ob}\to H^2(\mathcal O_X)\otimes\mathcal O_M$ is dual on a fiber to multiplication

$$
H^0(K_X)\longrightarrow \operatorname{Hom}(T,T\otimes K_X).
\tag{12}
$$

This proves the asserted description of the surjective open $M^\circ$. The trace is compatible with the tensor equivalences on the support, also on nonreduced bases. Indeed the trace on $R\mathcal Hom(T,T)$ is the evaluation trace of the local perfect resolution. For the inclusion $j$ of a neighborhood of the closed support, restriction identifies maps from this complex to $\mathcal O$ with maps from its restriction to $\mathcal O$ there. To see this, apply derived Hom from the complex to the triangle of $\mathcal O\to Rj_*\mathcal O$. The cone is supported in the complement and the complex is perfect and exact there. On the neighborhood, the evaluation trace is unchanged by tensor with a line. This proves equality of the trace maps before relative pushforward.

To exhibit the reduced theory on $M^\circ$, take the derived determinant of the ordinary perfect complex $G^\vee\otimes\mathcal T$ and rigidify its value at any fixed point of $X$ by dividing by the line pulled back from that point. The target is the rigidified derived Picard component. Its truncation is a point since $H^1(\mathcal O_X)=0$, and its tangent is $H^2(\mathcal O_X)[-1]$. At each complex point the tangent map in obstruction degree is $g$ times the trace by [Schürg–Toën–Vezzosi, Proposition 3.2](https://arxiv.org/abs/1102.1150), with $g=\operatorname{rk}G$. The derived fiber over the point has unchanged classical truncation and is quasi-smooth where this trace is surjective. This gives the trace-reduced theory of virtual dimension $v+p_g(X)$. In a two-term vector bundle presentation of the ordinary virtual tangent complex $[A\to E]$, the reduced presentation on this open replaces $E$ by the algebraic kernel of the actual differential to the rigidified Picard target. As a topological complex vector bundle it is

$$
E^\circ=\ker\big(E\to\operatorname{Ob}\xrightarrow{\operatorname{tr}} H^2(\mathcal O_X)\otimes\mathcal O_M\big).
\tag{13}
$$

Indeed the map of complexes to the constant vector space in degree one factors canonically through the top cohomology in degree one. The map from the reduced theory to the ordinary virtual tangent complex matches the intrinsic cone of the same truncation with its inclusion in $E$. In fact one pulls back the same intrinsic cone stack along the two bundle presentations, with the same tangent translations, and the reduced inclusion is a closed immersion. The cone in the algebraic kernel therefore has the same scheme multiplicities after inclusion in $E$. For the Borel–Moore Gysin calculation the kernel on the underlying analytic space is enough. Equality of the bundle maps at complex points gives surjectivity by Nakayama and identifies the two kernels after passage to the reduced base. This avoids needing an identification of the differential on nilpotent thickenings in order to use (13). The support containment also follows from [Kiem–Li, Corollaries 4.5–4.6](https://arxiv.org/abs/1007.3085) applied to the coordinate cosections. This construction uses no choice of a splitting of the trace.

## Fixed-parameter tensor and the cone multiplicity

The proof compares the cones globally before applying the Gysin maps. Both endpoint schemes are projective, so represent their perfect virtual tangent complexes globally by bundles

$$
[A_i\xrightarrow{d_i} E_i],\qquad
q_i:E_i\twoheadrightarrow\operatorname{Ob}_i,\qquad i=0,1.
$$

The pullback of the intrinsic normal cone to $E_i$ is a closed cone $C_i$ of pure cycle dimension $\operatorname{rk}E_i+v$, invariant under translation by $d_i(A_i)$, and the virtual class is $0_{E_i}^![C_i]$. We use [Behrend–Fantechi, *The intrinsic normal cone*](https://arxiv.org/abs/alg-geom/9601010), in particular the presentation of the cone in a vector bundle stack. The analytification of the cone presentation is obtained by the same local equations, since analytification is flat and commutes with the normal cone construction. The ordinary homological image of the algebraic Gysin operation is inverse Thom isomorphism in Borel–Moore homology, by compatibility of cycle classes with the flat vector bundle pullback which it inverts.

Take a support neighborhood as in (8) and keep the tensor parameters $\lambda_j$ **independent** on a complex parameter open $\Lambda$. We have an analytic isomorphism $\Psi$ over $\Lambda$ and the support system between two opens in $M_0^{\rm an}\times\Lambda$ and $M_1^{\rm an}\times\Lambda$. Its value at the graph $\lambda_j=\rho_j(C)$ is $h$. It is tensor on a fixed open of $X$ with a holomorphic family of twisted lines, including the endpoint chart trivializations. The obstruction sheaves of the products relative to $\Lambda$ are identified by an analytic isomorphism $\alpha$ induced by the tensor. It respects actual lifting obstructions for every square-zero extension over $\Lambda$, including the first neighborhood of a smooth embedding. Here are details.

* The relative endomorphism complexes are computed on the open of $X$ containing the support. Their cohomology sheaves have closed support there, proper over the local base. Restriction, tensor by a fixed line over that open times $\Lambda$, and extension by zero give the claimed isomorphism. On a square-zero extension over $\Lambda$ the line is already defined on the thickened base. Applying the exact tensor equivalence to lifted local resolutions and their gluing data carries the obstruction to the obstruction for the tensor. The same holds for a twisted trivialization at either end. There is no extra obstruction from a choice of flag, and the first-line normalization is common.

Here is a precise comparison of the **obstruction elements** in the preceding assertion. This supplements the argument using the [separate local review, Local comparison](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/vafa-witten-cycle.md). Work over the common germ of the auxiliary complex parameter space $\Lambda$. Only the two algebraic torsion endpoints and the local holomorphic tensor between them are used.

1. For each augmented local derived Artin $\mathbb C$-algebra $S$ with a point in the chosen parameter germ, analytify perfect complexes on the **whole** $X_S$. The underlying classical space is proper over $\mathbb C$ and the derived object is locally almost of finite presentation. [Porta, Theorems 7.1–7.2 and Proposition 8.2](https://arxiv.org/pdf/1506.09042v3#page=30) compare the coherent complexes and identify the derived Artin tests on both sides. Perfectness is detected by bounded Tor amplitude, equivalently here on the residual fibers of the almost perfect complexes. One can apply the comparison to the finite-band endpoint gerbes, retaining the weight summand, or to the Azumaya module categories by transporting the actions of the finite locally free algebras under the monoidal comparison.
2. The support of an Artin deformation is topologically contained in the original closed support, by derived Nakayama. Restrict to the fixed neighborhood of that support, tensor by the indicated holomorphic line with parameters pulled back from $\Lambda$, then glue to the zero object on the complement of the closed support. The tensor functor in Azumaya notation is the corresponding local Morita equivalence. The result on the whole proper surface is perfect since this is local, and hence algebraizes. The inverse line gives the inverse equivalence, compatibly with changes of $S$, flags along $B$ and first-line trivializations. This compares the two **relative derived deformation functors** at the corresponding points and on ordinary tests induces the given map $\Psi$. There is no GAGA assertion on a punctured surface.
3. For a square-zero extension $S'\to S$ over $\Lambda$ with kernel $J_S$, the class of the lifting obstruction is represented by the difference of the two points over $S\oplus J_S[1]$ obtained using the zero and the classifying derivations. Both points and the tangent map on their difference are carried by the same natural equivalence. Its map on the sheaf endomorphism complex is precisely tensor by the given line, since the parameters are held fixed relatively to $\Lambda$. Smooth flag directions carry no obstruction. Hence it takes one obstruction class to the other, with the same sign, in $\operatorname{Ob}\otimes J_S$. For the identification of the difference with the sheaf obstruction see [Lieblich–Olsson, §§9.6–9.12, in particular Proposition 9.12](https://arxiv.org/pdf/2104.12736v2#page=28). This comparison takes place in the ambient surface deformation problem. An Ext group calculated on a finite thickening of the divisor could be different even for arbitrarily high thickenings.
4. Let $P$ now denote the local smooth ambient ring of the product germ, $I$ its defining ideal and $\mathfrak m$ the maximal ideal. For the first-neighborhood extension $P/I^2\to P/I$ put $J=I/I^2$. The Artin quotients $P/(I^2+\mathfrak m^s)\to P/(I+\mathfrak m^s)$ have kernels $J_s=I/(I^2+I\cap\mathfrak m^s)$. The universal obstruction elements map to the corresponding elements for those quotients by functoriality of the obstruction map. The filtration on $J$ is cofinal with its adic filtration by Artin–Rees. The top cohomology of the two-term tangent presentation commutes with tensor of coefficients by right exactness. Hence equality in all these quotients implies equality in $\operatorname{Ob}\otimes J$ by separation of that finite module.

In particular, with the presentations below the equation on the common analytic germ is
$$
 (\alpha\otimes1_J)(q_0\otimes1_J)\phi_0
     =(q_1\otimes1_J)\phi_1.
\tag{13a}
$$
The comparison with coefficients is what controls the scheme multiplicities in the next argument.

For precision about multiplicity, work locally over $\Lambda$ on the common source of $\Psi$. Choose a relatively smooth ambient germ $P$ with ideal $I$ for this product germ $M$. We may use a minimal smooth embedding of the $M_0$ germ times $\Lambda$. Cancel contractible summands of each two-term presentation at the point. In the resulting presentations the degree-zero tangent terms can both be taken to be $T_{P/\Lambda}|_M$. In fact the maps on the dual degree-zero bundles to $\Omega_{P/\Lambda}|_M$ are isomorphisms at the point by minimality of the embedding, cancellation and the isomorphism on $h^0$ of the cotangent theories. They stay invertible after shrinking. The two maps in degree minus one of the cotangent theories are now surjections

$$
E_i^\vee\longrightarrow I/I^2,\qquad
\phi_i\in E_i\otimes I/I^2 .
\tag{14}
$$

Surjectivity follows from the isomorphism in degree zero and the surjection on $h^{-1}$. For this paragraph notation refers to the canceled bundles. In these presentations $C_i$ is the ordinary normal cone $C_{M/P}$ embedded by (14). The image of $\phi_i$ in $\operatorname{Ob}_i\otimes I/I^2$ is the obstruction to lifting the identity over the first neighborhood $P/I^2$, with the same sign convention for both. This follows directly by representing the extension class by the projection of the two-term cotangent presentation $[I/I^2\to\Omega_{P/\Lambda}|_M]$ onto $(I/I^2)[1]$.

Locally lift $\alpha q_0$ to a bundle map $T:E_0\to E_1$. It is invertible after shrinking because the canceled $d_i$ vanish at the chosen point and $\alpha$ is an isomorphism. The equality of obstructions just established gives

$$
\phi_1-T\phi_0\in
\operatorname{im}\left(T_{P/\Lambda}|_M\otimes I/I^2
\xrightarrow{d_1\otimes 1} E_1\otimes I/I^2\right).
\tag{15}
$$

Viewed as linear maps on the ordinary normal sheaf $\operatorname{Spec}_M\operatorname{Sym}(I/I^2)$, the two maps on the left thus differ by a translation from the tangent action. As $C_1$ is invariant under that action **as a closed cone scheme**, (15) implies $T(C_0)\subset C_1$ scheme-theoretically. Apply the same proof to $T^{-1}$ to get equality. Restoring a contractible summand multiplies the pulled-back cone by the corresponding vector bundle. Therefore the two cones agree as cycles with their full scheme multiplicities upon pullback to the common sum presentation described next. This argument does not discard components lying over singular strata.


## Sum presentation and continuous substitution

On $M_0^{\rm an}$ put $E_\Sigma=E_0\oplus h^*E_1$. The obstruction-fiber identification $\alpha$ at the graph is globally specified by (8). Although the obstruction sheaves need not be bundles, there are continuous bundle maps

$$
T_{01}:E_0\longrightarrow h^*E_1,\qquad
T_{10}:h^*E_1\longrightarrow E_0
$$

inducing $\alpha$ and $\alpha^{-1}$ on the cokernel fibers. Indeed choose local holomorphic lifts over $\Lambda$ before substitution, restrict to the graph, then use a partition of unity to average. All lifts induce the same maps on the cokernels. On the common sum bundle consider the following closed set over the moduli:

$$
C_\Sigma=\{(e_0,e_1): e_1+T_{01}e_0\in h^* C_1\}
=\{(e_0,e_1): e_0+T_{10}e_1\in C_0\}.
\tag{16}
$$

The equality follows from the fixed-parameter comparison and translation invariance. Each presentation in (16) is a continuous complex-linear shear followed by projection, and displays $C_\Sigma$ as a vector bundle over the corresponding cone. Use the complex orientation of these vector bundles. The two resulting top-dimensional Borel–Moore cycles of $C_\Sigma$ agree. We detail this step because a bare homeomorphism of moduli spaces would not imply such an assertion.

1. Before parameter substitution, on the local product with $\Lambda$ the two presentations using holomorphic lifts give the **same analytic cone cycle** by (14)–(15). More explicitly, after cancellation the cones identify by $T$, and the two inverse images are related by the surjections $(e_0,e_1)\mapsto e_1+Te_0$ and $(e_0,e_1)\mapsto e_0+T^{-1}e_1$. The surjections differ by the invertible $T$. Restoring canceled summands adds free bundle variables. Changing any lift adds a map through the tangent action locally, so leaves the cone and its fundamental cycle unchanged. The product of this relative analytic calculation with the parameter orientation gives the absolute top cycle on the total cone.
2. On a support neighborhood $W$ small enough to use the common open of $X$, interpolate between the constant tensor and the chosen graph by $h_s=\Psi_{s\rho(\sigma)}$, $0\le s\le1$. Each is a homeomorphism over $W$, with inverse continuous jointly in the parameter, since tensor preserves the support. Choose continuous lifts over the interval by the same partition argument used in (16). The common cone (16) over this interval has two vector bundle presentations. The first has base $(C_0|_W)\times[0,1]$ with extra fiber $E_1|_{h_s(x)}$, and the second has base $(C_1|_W)\times[0,1]$ with extra fiber $E_0|_{h_s^{-1}(y)}$. Both additional complex bundles are isomorphic to pullbacks from $s=0$ by homotopy invariance for vector bundles on paracompact spaces. After these orientation-preserving identifications the transition is a homotopy of homeomorphisms between fixed spaces. It is proper, since its inverse is continuous jointly in $s$ and the parameter interval is compact. The induced maps on Borel–Moore homology therefore agree. At $s=0$ the fixed-parameter analytic comparison of the preceding step preserves the full cone cycle, including multiplicities. The same holds at $s=1$. This argument needs no differentiability of the chosen graph. The same construction applies inside the kernel bundles for the trace reduction, since the cokernel isomorphisms preserve trace at each parameter.
3. Any two continuous lifts of the same cokernel map are joined by the straight-line homotopy. Translation invariance makes the induced shear change an isotopy of the cone, preserving its top cycle. These homotopies are proper over compact time because the shear and its inverse form continuous families of homeomorphisms. This permits the averaged global lifts. Finally equality of **top** Borel–Moore classes on a cover detects global equality here. Via either shear, $C_\Sigma$ is a topological complex vector bundle over an analytic cone. Inverse bundle Thom isomorphism reduces the claim to the top homology of that analytic cone, detected on the regular dense parts of its top-dimensional reduced components. The singular intersections and lower-dimensional strata have real dimension at least two lower and hence no top Borel–Moore homology.

Write $p_\Sigma:E_\Sigma\to M_0^{\rm an}$ for the bundle projection. The common cycle in (16), pushed into $E_\Sigma$, is the Thom pullback of the first virtual class and also of the second transported by $h$. In fact a shear of the ambient sum bundle is isotopic to the identity, and a vector bundle pullback of $[C_i]$ followed by inverse Thom for $E_\Sigma$ is inverse Thom for $E_i$. Hence

$$
h_*[M_0]^{\rm vir}=[M_1]^{\rm vir}.
\tag{17}
$$

On the trace-surjective opens all lifts in (16) restrict to the kernel bundles (13) since they intertwine the trace on the quotients. Equivalently repeat the sum construction with those bundles. The same analytic comparison applies to the reduced cone cycles with their ordinary multiplicities, by the factorization through (13). It gives

$$
h_*[M_0^\circ]^{\rm red}=[M_1^\circ]^{\rm red}
\quad\text{in }H^{\rm BM}_{2(v+p_g)}(M_1^\circ,\mathbb Q).
\tag{18}
$$

All these uses of Borel–Moore homology concern the underlying locally compact analytic spaces with the multiplicities supplied by their algebraic cones. No virtual class for a general nonalgebraic compact analytic moduli space is an input.

## Product with one reduction

Let $a$ range over a finite ordered set. For each $a$ fix its support class $D_a$, numerical index and complete flag with generic small weights as above. One may use the subsequences of a common full flag partitioned among the factors. Write $D_{\rm tot}=\sum_a D_a$. Let each factor have its **own** path (5), with its own endpoint generators and curve trivializations. Any desired subset of the paths can be constant. At either end put

$$
P=\prod_a M_a,\qquad
\sigma_{\rm tot}:P\longrightarrow\prod_a |D_a|\longrightarrow |D_{\rm tot}|,
$$

with the second map addition of divisors. The ordinary product theory has obstruction sheaf $\bigoplus_a\operatorname{Ob}_a$ with pullbacks understood, and ordinary dimension $\sum_a v_a$. Consider

$$
\operatorname{tr}_\Sigma:\bigoplus_a\operatorname{Ob}_a\longrightarrow
H^2(X,\mathcal O_X)\otimes\mathcal O_P,\qquad
(u_a)\longmapsto \sum_a\operatorname{tr}_a(u_a).
$$

Its surjective open $P^\circ$ is the locus where no single nonzero canonical section kills **all** the factors. This follows by dualizing exactly as in (12). In particular one irreducible component of the total cycle that is contained in no canonical divisor suffices. It may occur in different factors at different points of the open.

For clarity the reduction is global on $P^\circ$. For chosen twisted generators $G_a$ of ranks $g_a$, let $l$ be a common multiple of the $g_a$. Use the map of the product derived moduli to the **single** rigidified derived Picard component given by rigidifying the ordinary line

$$
\bigotimes_a\det(G_a^\vee\otimes\mathcal T_a)^{\otimes l/g_a}.
$$

Its differential in obstruction degree at every complex point is $l\operatorname{tr}_\Sigma$. Again take the actual differential on the algebraic base and identify its kernel with the trace kernel on the reduced base. The argument of (13) now gives a quasi-smooth derived fiber on $P^\circ$ with unchanged truncation, dimension $\sum_a v_a+p_g(X)$, and cone the ordinary product cone in the single kernel bundle

$$
\ker\left(\bigoplus_a E_a\longrightarrow H^2(X,\mathcal O_X)\otimes\mathcal O_P\right).
$$

Here the ordinary cone is the exterior product since the normal cone of the product embedding is the product of normal cones, as also follows from the associated graded for the sum of ideals over a field. All ordinary endomorphism complexes are formed within a single factor, so no identification of the different holomorphic gerbes is needed.

The homeomorphism is $\prod_a h_a$ over $\prod_a |D_a|$. It identifies every summand of the obstruction quotient and its trace, hence their sum, even at points where individual trace ranks jump. Take the direct sums of the lifts in (16). Their restrictions act on the displayed kernel bundles. Before continuous substitution we have the product of the independent holomorphic families over $\prod_a\Lambda_a$, and the same cone comparison in the single kernel. The homotopy uses all the support functions $s\rho_{aj}(\sigma_a)$ simultaneously and preserves the total support at every $s$. The proof of (17)–(18) gives

$$
(\prod_a h_a)_*[P_0^\circ]^{\rm red,\Sigma}
=[P_1^\circ]^{\rm red,\Sigma}
\quad\text{in }H^{\rm BM}_{2(\sum_a v_a+p_g)}(P_1^\circ,\mathbb Q).
$$

In particular one never has to partition the open according to which individual trace is surjective. All normalized universal classes survive simultaneously, including any polynomial using several factors and the topological index on $X$ of a product of their transported classes. For a holomorphic mixed endomorphism complex at an endpoint one must express its index using the same smooth trivializations on the factors, including the relative line twists if these differ. The support cut below applies with $D_{\rm tot}$ for the sum reduction and with $\sigma_{\rm tot}$, which is proper on the full product.

### Fixed framed factor

One may multiply this comparison by any finite collection of **fixed stable framed factors** from [the pair wall calculation](frame-wall.md), with or without flags. Include the empty factor as a point. Only the unframed factors move between gerbes. The framed source, target problem, stability parameters, flags, gerbe, smooth trivialization and universal class all stay fixed. For a nonempty spectator with source $A$ locally free and target $T$ pure of dimension one, forgetting the map has relative tangent $R\operatorname{Hom}(A,T)$ of amplitude $[0,1]$. Consequently its obstruction sheaf surjects onto $\mathcal Ext^2_p(T,T)$, since $\operatorname{Ext}^2(A,T)=0$. A smooth flag or a smooth auxiliary line coordinate does not affect this surjectivity. Use its composition with the sheaf trace in $\operatorname{tr}_\Sigma$ and use the target in the determinant formula. The same dual annihilator criterion follows by injectivity of the dual of this surjection. Thus a large component contributed by a framed spectator is equally effective.

On each fixed projective stable framed chart the ordinary perfect theory supplies its own cone and vector bundle presentation. In all local products, use the identity on this chart, on its ordinary obstruction theory and on its supporting cone. The sum and graph proofs above apply verbatim because the product cone and total trace are preserved. This gives the comparison on the product with the once-reduced theory at its actual total virtual dimension, including the framed tangent terms. Compactly supported insertions may involve all factors. This assertion needs the algebraic stable framed spaces and their ordinary obstruction theories. It does not transport the framing map itself across gerbes and uses no GIT quotient for a nontorsion framed problem.

## Proper support for the reduced integral

A compactly supported cohomology class on the relevant open pairs with (18). In particular let $Z\subset |D|$ be a compact linear section all of whose divisors have an irreducible component $C$ with $HC>HK$. Any pure sheaf whose cycle contains such a component has surjective trace. Indeed a nonzero canonical section annihilating it would vanish generically on $C$, forcing $HC\le HK$. The condition applies also to any factor containing such a component. The set of divisors with all components of degree at most $HK$ is closed, as follows from the finite description below. Thus in a sufficiently small neighborhood $W$ of $Z$ the same condition holds. Represent the hyperplane product cutting $Z$ by its Thom class supported on $Z$ in $W$. Pull it back by the support map, proper over $W$, and extend by zero inside the trace-surjective open. This gives a compactly supported class transported by $h$. One may also use the refined linear-section operation on the algebraic virtual class restricted to $\sigma^{-1}(W)$ with $W$ Zariski open, followed by the cycle map. The resulting pairing agrees by compatibility with regular-embedding Gysin. For a split support, compactness must be checked on the whole cut domain. For example the addition of divisors on a product of projective linear systems is proper, and the same argument works if the chosen factor has surjective trace throughout the inverse image of the cut. For a fixed split where the large component can occur in different factors, surjectivity of the **total** trace follows, while reduction in a preassigned factor needs that factor's own condition.

Here is a dimension bound for existence of such a cut. Write $R=HK$ and assume $R\ge0$. There are only finitely many classes of integral curves $C$ with $1\le HC\le R$. Choose $a$ with $aH-K$ ample. Adjunction and nonnegative arithmetic genus give $C^2\ge-2-KC\ge -2-aR$. The bounded $H$ coordinate together with this lower bound bounds the negative-definite orthogonal coordinates by the Hodge index theorem. The integral lattice gives finiteness. Since $q=0$, the corresponding finitely many linear systems cover all such curves. Let $A_R$ be the maximum of their dimensions, or zero if empty. Sums of at most $d$ of these systems with total class $D$ form a finite union of proper images of projective products, of dimension at most $d A_R$. Their union is exactly the locus of divisors having only components of degree at most $R$, since an effective summand of degree at most $R$ has the same component bound. Therefore a general linear cut of codimension $k>d A_R$ avoids that locus. For $D=cH$ or $cH+D_0$ with $D_0$ fixed and $c$ large, $\dim|D|$ grows quadratically while $d$ grows linearly, so $k=\lceil\dim |D|/2\rceil$ works. If $R<0$, every positive-degree component suffices.

The annihilator condition cannot be replaced in general by $H^0(K-D)=0$. For instance $T=\mathcal O_C^{\oplus s}$ with $C$ contained in a canonical divisor has cycle $sC$ and is annihilated by that canonical section for every $s$. This example concerns the trace test itself, independently of a chosen flag stability condition.

## Integral period and change of convention

In (5) start at zero and take $\eta_t=t\lambda$ with $\lambda$ an integral Čech two-cocycle representing any integral cohomology class. The holomorphic gerbe at $t=1$ is trivial. Its smooth trivializing line is an ordinary topological line $L_\lambda$ of first Chern class $\lambda$, and its holomorphic flag line $L_B$ has degree $\lambda B$. Thus the identical transported data at the terminal ordinary sheaf $E$ read

$$
\begin{aligned}
\operatorname{ch}(E)&=e^\lambda\operatorname{ch}_\tau(E),&
\chi(E)&=\chi_\tau(E)+\lambda D,\\
\chi_\tau(U)&=\chi(U)-\lambda[U],&
V_E&=H^0(B,E|_B\otimes L_B^{-1}).
\end{aligned}
\tag{19}
$$

The same character rule holds for the normalized universal object on the product with moduli, with $\lambda$ pulled back from $X$. If $\lambda B=0$ we may take $L_B=\mathcal O_B$ by choosing an integral primitive on the curve. In general keep its degree and the line in (19). For any holomorphic line on $B$ of this degree one may arrange that endpoint by adding an additive holomorphic one-cocycle on $B$, using surjectivity onto $\operatorname{Pic}^0(B)$. The sufficiently small generic flag weights can be kept. The test always uses $\chi_\tau$ for every subobject, including after the loop. The comparison is valid for every fixed topological class in the integrand with that same convention and for every surviving complete subflag. It does not by itself identify a wall crossing with a framed insertion or remove the endpoint flag twist.

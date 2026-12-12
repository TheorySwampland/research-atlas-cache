# Reduction to Donaldson insertions by a point modification

Status on 2026-12-11 (Pacific time), atlas-23. New paper argument awaiting independent review. The coefficientwise reduction (1)–(5) and the direct exceptional calculation (7)–(9) have separate proofs. The proposed rank-two extension (15) combines (7) with high-charge gauge theory. No Hodge variation is needed in these arguments. Higher-rank terminal integrals and a closed evaluation of the resulting Euler series are separate problems.

| Equation | Result and boundary |
| --- | --- |
| (1)–(5) | Point-modification recursion for arbitrary ranks under the specified stability conditions. |
| (6) | Rank-two formula used for the remaining Donaldson data, known in the ordinary coprime case. |
| (7)–(9) | Two exact twisted exceptional moments from a relative Grassmannian, independent of gauge theory. See also the [arbitrary-rank argument](point.md). |
| (10)–(11) | Uniform large-charge bound and comparison of the algebraic and gauge counts on the auxiliary blowup. |
| (12)–(15) | Recovery from the high-degree tail, passage to all lifts and descent to each original twisted charge. |

## Scope

Fix the surface of [Atlas #23](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md), the rank $r$, a flux $w$ and a lift $\xi$. Denote by $M_n$ the fixed-determinant sheaf moduli with the virtual tangent $R\mathcal H om_\pi(\mathcal E,\mathcal E)_0[1]$, where the relative Hom is taken in the corresponding category. Use one of two hypotheses.

* The flux is nonalgebraic and $r$ is prime. Take exactly the twisted moduli of the entry. There is no condition on $wH$.
* The flux is algebraic and $\xi$ is algebraic with $\gcd(r,\xi H)=1$. Take the ordinary moduli, in the horizontal contribution. This part of the argument works for all ranks $r\ge2$.

Write

$$
\kappa_n=n-\frac{r-1}{2r}\xi^2,
\qquad
d_n=2r\kappa_n-(r^2-1)\chi(\mathcal O_X).
$$

For a fixed charge let $U_n$ denote the universal sheaf with its determinant removed in the rational Chern character. Thus $c_1(U_n)=0$, $\int_X c_2(U_n)=\kappa_n$, and $R\mathcal H om_\pi(U_n,U_n)=R\mathcal H om_\pi(\mathcal E,\mathcal E)$. The meaning of the notation for twisted sheaves is specified below.

**Proposition.** For any fixed $n$ one can reduce $e^{\rm vir}(M_n)$ by a finite recursion to integrals on $M_m$, $m\le n$ and $d_m\ge0$, of products of

$$
\mu_{i,m}(\beta)=(\pi_M)_*
\left(c_i(U_m)\cup\pi_X^*\beta\right),
\qquad 2\le i\le r,\quad \beta\in H^*(X,\mathbb Q).
\tag{1}
$$

All other inputs to the recursion are the cohomology algebra of $X$, its integration map, $K=c_1(K_X)$, $c_2(T_X)$, $r$ and $\kappa_n$. In rank two the only positive-degree terminal inputs are the usual Donaldson insertions of degree-two classes and points. This includes classes outside $\operatorname{NS}(X)_\mathbb Q$. In higher rank the proposition also needs the insertions of $c_3,\ldots,c_r$. Knowledge of the $\mu_{2,m}$ series alone would leave a gap there.

Here and below classes are in rational cohomology and integration against a virtual class includes the cycle class map. Virtual dimensions and variable degrees in the recursion are complex.

## Normalization of the sheaf

For ordinary moduli work on the stack of sheaves with a chosen determinant isomorphism. It is a $\mu_r$-gerbe over the coarse moduli. One can tensor with the inverse universal $r$th root of $\det\mathcal E$ on the root gerbe of $\mathcal O_X(\xi)$, or equivalently multiply $\operatorname{ch}(\mathcal E)$ by $\exp(-\xi/r)$.

In the twisted case choose the gerbe of lifts of the given projective bundle to $\mathrm{SL}_r$, with the band chosen so that the reference bundle $R$ of rank $r$ and determinant one represents $G$ under the usual equivalence. Work in its weight-one category. For example, étale locally on $X$ the twisted sheaf is a rank-$r$ sheaf $E$, the $Y$-sheaf has an extra relative line, and $\pi_{Y*}(F\otimes G^\vee)$ is $E\otimes R^\vee$, with the relative lines cancelling. The same cancellation holds in families for the endomorphism complexes and their trace. This is the Morita description in [Jiang–Kool, §2](https://arxiv.org/abs/2006.10368v2) and [van Bree–Gholampour–Jiang–Kool, §2](https://arxiv.org/abs/2308.02288v2). In rational cohomology on the gerbe, identified by pullback with that of the coarse surface,

$$
\operatorname{ch}(R^\vee)/\sqrt{\operatorname{ch}(\operatorname{End}R)}=1
$$

because $c_1(R)=0$ and the surface has complex dimension two. This identity only uses $R$ pulled back from the surface. It applies in all degrees to the family formula after multiplication by $\operatorname{ch}(E)$. Thus $\operatorname{ch}(E)=e^{-\xi/r}\operatorname{ch}^\xi_G(F)$, the determinant of $E$ is a line bundle on $X$ with zero first Chern class, and it is trivial since $\operatorname{Pic}^0(X)=0$. Again work on the determinant-oriented moduli gerbe. These conventions realize $U_n$ as an actual sheaf on a product of gerbes in both cases.

Use the gerbes to construct universal objects and to compute Chern classes. When integrating, transport classes along the rational cohomology isomorphism for finite gerbes and use the coarse degrees. Equivalently multiply the oriented moduli integrals by $r$ on both sides and use ordinary surface integration. For a twisted point quotient take an extra marked lift of the point on the surface gerbe on both sides. This extra gerbe has the same degree on both projections and cancels as well. The class of a weight-one skyscraper at a marked point is the pullback of the class of that point in this convention. In particular no factor $r$ occurs in the recursion.

## Derived correspondence

The universal sheaf has a two-term locally free resolution $[A_n\to B_n]$ in degrees $-1,0$ on the classical product. Indeed each fiber is torsion-free on a smooth surface, hence has homological dimension at most one. A relative evaluation by large twists of the fixed locally free generator gives the vector bundle surjecting onto the universal sheaf. Its kernel is flat over the moduli and locally free on every fiber, hence locally free. The same amplitude holds for the derived universal perfect complex by the fiber criterion.

Consider the stack of triangles with a marked point $x$ and a line $L$,

$$
U_n\longrightarrow U_{n-1}\longrightarrow i_{x*}L\longrightarrow U_n[1].
\tag{2}
$$

Here $i_{x*}L$ on a gerbe means the skyscraper on the residual gerbe with weight one and coefficient $L$ at the chosen lift. The classical truncation parametrizes exact sequences with a length-one quotient. Starting from $U_{n-1}$ every nonzero map to such a skyscraper is surjective and its kernel is torsion-free. Starting from $U_n$ every nonsplit extension has torsion-free middle term, since a torsion subsheaf would inject into the simple quotient and split it. The two torsion-free sheaves are slope-stable simultaneously. Indeed their saturated lower-rank subsheaves have identical sets of possible slopes up to taking intersections and saturations away from finitely many points. More directly, a destabilizing subsheaf in the larger sheaf intersects the smaller in a subsheaf of the same rank and first Chern class, and a destabilizing subsheaf in the smaller is already one in the larger. In the ordinary case the coprimality hypothesis identifies slope stability with Gieseker semistability. In the twisted case there are no proper positive lower ranks at all.

We explain the obstruction theory used with (2). Take the derived stack of perfect complexes on the surface, with fixed derived determinant, and restrict to the open of these stable sheaves. In the gerbe presentation the weight decomposition is exact and preserved under base change because the band is finite diagonalizable. The endomorphism complex in the fixed weight is the usual derived Hom on the gerbe, computed by taking the weight-zero descent. The determinant lands in the weight-zero Picard stack. The tangent of the fixed determinant fiber is the fiber of the trace on $R\operatorname{Hom}[1]$. By simplicity and dimension two this has amplitude $[0,1]$ at the sheaves in question. Its obstruction theory on the truncation is the trace-free Atiyah class construction used in the entry. Indeed the differential of the universal family is its Atiyah class, and the differential of determinant is trace. These are the standard derived determinant and obstruction theory constructions of [Schürg–Toën–Vezzosi](https://arxiv.org/abs/1102.1150). The weight-zero trace and the universal Atiyah class are preserved by the equivalence with $Y$-sheaves, as can also be checked by cancellation of the extra relative line and $R\pi_{Y*}\mathcal O_Y=\mathcal O_X$.

In (2) the quotient has a canonical trivial determinant. For the universal graph of the moving point with line parameter this follows from the acyclic trivialization off a codimension-two graph on the smooth universal parameter space (including the line stack). It extends uniquely over that graph. Pull this trivialization back to all derived test families. Additivity of determinant identifies the determinant choices on the other two vertices. Thus one determinant orientation suffices. The two projections of (2) have a common derived enhancement. Taking the fiber of the quotient map or taking the fiber of the connecting morphism gives mutually inverse descriptions by the universal property of exact triangles. The relevant open conditions on the classical fibers were checked above.

Write $\ell=c_1(L)$, $K_x$ for the pullback of $K$ from the marked point, and $h=-\ell-K_x$. Over the derived moduli with a point there are two presentations of the same correspondence.

* Over charge $n-1$, the maps are given by the derived restriction of $U_{n-1}$ to the marked point, mapping to $L$. On pulling the base back to its truncation the presentation is the derived zero locus on $\mathbb P_{\rm quot}(B_{n-1})$ of the map $A_{n-1}\to L$, with $\ell$ the quotient hyperplane class.
* Over charge $n$, the connecting maps come from
  $$
  R\operatorname{Hom}(i_{x*}L,U_n)[1]
  =L^\vee\otimes Li_x^*U_n\otimes K_x^{-1}[-1],
  $$
  by regular-immersion duality, where $K_x^{-1}$ here denotes the inverse canonical **line**. On pulling the base back to its truncation this is the derived zero locus on $\mathbb P_{\rm lines}(A_n)$ of the section of $B_n(1)$ induced by $A_n\to B_n$. The tautological subline of $A_n$ is $L\otimes K_X|_x$, with dual first Chern class $h$. Equivalently it is the image of $\operatorname{Tor}_2(i_{x*}L,k_x)$ in $\operatorname{Tor}_1(U_n,k_x)$.

Both projections are quasi-smooth, with relative virtual dimensions $r-1$ and $-r-1$ over their respective bases including the marked point. The absolute virtual dimensions agree since $d_n-d_{n-1}=2r$. More importantly the absolute virtual classes agree, since the derived stack is the same. By the cotangent triangles and functoriality of virtual pullback ([Manolache](https://arxiv.org/abs/0805.2065)), the absolute class is the relative virtual pullback of the base virtual class in either presentation. After base change to the truncated base one computes this operation by a projective bundle followed by the refined zero-section pullback for the displayed bundle. This uses the relative derived zero loci, so no regularity of their classical sections is required. The two-term presentation of a derived projectivization can also be obtained from [Jiang](https://arxiv.org/abs/2202.11636).

## The recursion

Use the notation $c_t(V)=\sum_{i\ge0}c_i(V)t^i$. For the two projections $p_n$ and $p_{n-1}$, suppressing the common gerbe conventions and writing $\mathcal H$ for (2), one obtains

$$
\begin{aligned}
(p_n)_*\bigl(h^j\cap[\mathcal H]^{\rm vir}\bigr)
&=c_{r+1+j}(U_n|_x)\cap[M_n\times X]^{\rm vir},
&&j\ge0,\\
(p_{n-1})_*\bigl(\ell^m\cap[\mathcal H]^{\rm vir}\bigr)
&=\left[t^{m-r+1}\right]c_t(U_{n-1}^\vee|_x)^{-1}\cap[M_{n-1}\times X]^{\rm vir},
&&m\ge0 .
\end{aligned}
\tag{3}
$$

A negative power in the coefficient extraction means zero. Indeed the first projective push is the push of $h^j c_{\operatorname{rk} B_n}(B_n(1))$ on the projective space of lines in $A_n$. Its series is $c_t(B_n)/c_t(A_n)$. The second is the push of $\ell^m c_{\operatorname{rk} A_{n-1}}(A_{n-1}^\vee\otimes L)$ on lines in $B_{n-1}^\vee$. Its series is $c_t(A_{n-1}^\vee)/c_t(B_{n-1}^\vee)$. These calculations fix the signs without choosing Chern roots of a nonexistent rank-$r$ vector bundle on the boundary.

For an integral on $M_n\times X^k$ containing the factor $c_{r+1+j}(U_n|_x)$ use the first equality of (3). Replace this factor by $(-\ell-K_x)^j$. In the rest of the integrand substitute, at every surface variable $y$,

$$
\operatorname{ch}(U_n|_y)
\longmapsto
\operatorname{ch}(U_{n-1}|_y)
-\Delta_{xy,*}\bigl(e^\ell\operatorname{td}(T_X)^{-1}\bigr).
\tag{4}
$$

This is graph Riemann–Roch for (2). For the same variable $y=x$, use derived restriction, so the diagonal push in (4) becomes $e^\ell c_2(T_X)$ on the marked factor by self-intersection. Equivalently expand into Künneth components of insertions first and use independent variables for each insertion. The rational diagonal on the gerbes in (4) is pulled back from the ordinary surface, since the graph object is the weight-one line on the inverse image of the coarse diagonal. Finally expand in $\ell$ and apply the second equality of (3). All expansions truncate in fixed degree.

For the Euler integral the starting polynomial is obtained from

$$
\operatorname{ch}(T^{\rm vir}_{M_n})=
(\pi_M)_*\!\left((1-\operatorname{ch}(U_n)^\vee\operatorname{ch}(U_n))\operatorname{td}(T_X)\right),
\qquad
c_t(T^{\rm vir})=\exp\!\sum_{j\ge1}(-1)^{j-1}(j-1)!\operatorname{ch}_j(T^{\rm vir})t^j .
\tag{5}
$$

Trace removal gives the $1$ in (5). The tensor product has weight zero, so (5) is ordinary Riemann–Roch on the surface. In every step use Newton identities to express characters in actual Chern classes of the perfect complex before testing for indices $>r$. A term with no such index reduces by Künneth to (1). Every other term goes down by one in $n$ and hence by $2r$ in virtual dimension. If $d_m<0$ the base virtual class is zero, even with additional free surface factors. This proves termination and the proposition.

## A sign check

For $r=2$ the push of $c_3(U_n|_x)$ alone vanishes by the negative power in (3). With no dependence on $U_n$ left in the other factors, $c_4(U_n|_x)$ gives $-1$ on the lower moduli times $X$, since $\ell$ pushes to $1$ and $1$ pushes to zero. Thus $\int_{[M_n]^{\rm vir}}c_4(U_n|_{x_0})=-\int_{[M_{n-1}]^{\rm vir}}1$ for a fixed point $x_0$ and $d_n=4$. The remaining indices $i\le2$ give only $c_2$, with $\mu_{2,m}(1)=\kappa_m$ and no odd cohomology by $H_1(X,\mathbb Z)=0$.

For ordinary coprime rank two, [Göttsche–Nakajima–Yoshioka, §§2, 4](https://arxiv.org/abs/1001.5024) and the explicit convention in [van Bree–Gholampour–Jiang–Kool, §5.3](https://arxiv.org/abs/2308.02288v2) give the terminal integrals by extracting the coefficient of $z^{d_m}$ from

$$
2^{2-\chi(\mathcal O_X)+K^2}
e^{z^2(L^2/2+2u)}
\sum_a(-1)^{a\cdot \xi}\operatorname{SW}(a)e^{-z(2a-K)\cdot L}
\tag{6}
$$

for the insertion $\exp(\mu_{2,m}(L)+u\mu_{2,m}(\mathrm{pt}))$. Polarization in $L$ recovers products. Formula (6) for twisted sheaves is supplied in that paper only under its comparison hypotheses. The recursion is a universal operator on these terminal integrals. Deriving a modular closed form for its output is an additional problem.

# A candidate extension of the rank-two Donaldson input

The rest of this note gives a proposed proof of (6) for every nonalgebraic $w$ when $r=2$. It is a separate argument from the recursion. We derive the two exceptional insertions by a direct relative Grassmannian calculation and compare gauge and sheaf cut-downs in the required uniform range. Neither extension is being attributed to the cited authors.

The proof uses $H_1(X,\mathbb Z)=0$ and $p_g>0$. Thus $b_1=0$, $b^+=1+2p_g$ is odd and greater than one, and $H^1(X,\mathbb Z/2)=0$. These hold on point blowups as well. Put $\chi=\chi(\mathcal O_X)$.

## Exceptional insertion on twisted moduli

Let $p:Y\to X$ be a blowup with exceptional curve $C$. Use the same gerbe on $X$ and its pullback to $Y$, now allowing a fixed determinant $D$ on $X$ for the weight-one object. A determinant $p^*D(kC)$ represents the original flux plus $kC$ modulo two. This follows from multiplying the normalized character by $e^{c_1(D)/2}$ and then by $e^{kC/2}$, or from the obstruction cocycle for projectivization. Use the invariant $\mu=\mu_2$ with the determinant removed. Let $D^{\rm alg}_{X,\xi}(z)$ denote the integral of a monomial $z$ in the surface and point insertions at its matching charge, zero if the dimension congruence fails. Write $C$ also for the corresponding insertion. The two formulas needed are

$$
D^{\rm alg}_{Y,p^*\xi}(z\,C^4)=-2D^{\rm alg}_{X,\xi}(z),
\qquad
D^{\rm alg}_{Y,p^*\xi+C}(z\,C)=-D^{\rm alg}_{X,\xi}(z).
\tag{7}
$$

Here $z$ is pulled back on $Y$ and $\xi$ is the original total lift including $c_1(D)$. The corresponding changes in $\kappa$ are $1$ and $1/4$. We work with a Brauer class of index two. To see the determinant convention in the moduli problem explicitly, pull the weight-one sheaf with determinant $D$ back to the product with the square-root gerbe of $D$ and tensor by its inverse tautological root. The diagonal $\mu_2$ acts trivially on this tensor, and descent to the contracted gerbe gives determinant one and changes the class by $c_1(D)\bmod2$. This equivalence has the inverse operation, preserves the trace-free endomorphism and Atiyah complexes, and multiplies the character by $e^{-c_1(D)/2}$. Thus it preserves $\Delta$ and $\mu$. The Brauer image is unchanged by adding the line class and stays nonzero on point blowup by restriction to the function field. Each contracted gerbe admits the degree-two reference of [Jiang–Kool, §2](https://arxiv.org/abs/2006.10368v2), equivalently the period–index realization in the entry. Consequently the proper coarse moduli of the entry apply to every one of these intermediate determinants. Existence of a sheaf at any particular second Chern class is not assumed.

### A direct Grassmannian proof

The proof uses neither a twisted localization master nor a twisted generalization of a Donaldson comparison theorem. The underlying classical quotient geometry is related to [Kuhn–Tanaka, §§3.1–3.3](https://arxiv.org/abs/2107.08155v1). We give the construction and its virtual comparison here.

Fix a splitting over the completed local ring of the center $x$, which is strictly henselian. Use the weight-one sheaf $S$ corresponding to $\mathcal O_C(-1)$ in the splitting. It has character $(0,C,-1/2)$, and $\det(S\otimes V)=\mathcal O_Y(jC)$ for a parameter bundle $V$ of rank $j$. This follows from the two-term resolution near $C$ and the canonical trivialization away from $C$. In this proof the character denotes the character in the gerbe with determinant line retained. Its discriminant is independent of that line normalization.

Consider the desired sheaves $E$ on $Y$ with $c_1(E)=p^*D+kC$. Put $E'=E(-mC)$ for $m\gg0$ and $j=2m-k$. At a fixed charge these rank-two torsion-free twisted sheaves are bounded by the projectivity in the entry, since their rank equals the index. Relative Serre vanishing and generation applied uniformly to this bounded family give $R^1p_*E'=0$ and a surjection $p^*F\to E'$ for $F=p_*E'$. The sheaf $F$ is torsion-free of rank two, hence stable. Its ordinary pullback is its derived pullback by the two-term resolution and generic injectivity. In particular $Rp_*p^*F=F$.

The kernel of $p^*F\to E'$ is supported on $C$ and has zero derived pushforward. Every such sheaf is a direct sum of copies of $S$. Indeed in the splitting let $I$ be the ideal of $C$ and $J$ such a sheaf. Then $H^1(J/IJ)=0$. If $a\ge1$ is maximal with $I^aJ\ne0$, then $I^aJ$ is a quotient of $(J/IJ)(a)$, which is globally generated on $\mathbb P^1$ by the vanishing of $H^1(J/IJ)$. This contradicts $H^0(J)=0$. Thus $IJ=0$ and both vanishings force the splitting into copies of $\mathcal O_C(-1)$. Comparing first Chern classes, the multiplicity is $j$.

Conversely, any $j$-dimensional subspace of $\operatorname{Hom}(S,p^*F)$ gives an injective evaluation $S\otimes V\to p^*F$. The image has zero pushforward, being supported over $x$ with pushforward a subsheaf of $F$. Thus the kernel has zero derived pushforward. It is a sum of copies of $S$, necessarily zero by linear independence. Its cokernel $E'$ has $Rp_*E'=F$. For the given target character, $E=E'(mC)$ is torsion-free when $m$ is sufficiently large, **uniformly for all such $F$**. To see this, let $T$ be the torsion of $E$. It is supported on $C$ and $p_*T(-mC)=0$, so there is no point subsheaf. If $T$ has positive generic length $a$, then $\chi(T(-mC))\le0$, giving $\operatorname{ch}_2(T)\le-a(m+1/2)$ by Riemann–Roch in the splitting. The discriminant of the torsion-free quotient then satisfies
$$
0\le \Delta(E/T)\le\Delta(E)-a^2-(4m+2-2k)a,
\qquad \Delta=c_1^2-4\operatorname{ch}_2.
$$
The first inequality follows for example by taking the double dual, using the projectively ASD connection on the stable bundle and adding the nonnegative point defects. The right side is negative for large $m$, as $\Delta(E)$ is fixed. Thus all these cokernels give the desired stable sheaves after twisting.

This is also a presentation of the **derived** moduli. On derived test families the adjunction map $Lp^*Rp_*E'\to E'$ has fiber $J$ with classical fibers $S^{\oplus j}$. Since $R\operatorname{Hom}(S,S)=\mathbb C$, the complex $V=R\operatorname{Hom}_\pi(S,J)$ is a vector bundle of rank $j$ by the fiber criterion. Evaluation $S\otimes V\to J$ is an equivalence by derived Nakayama. Conversely taking the cofiber of the universal injection recovers $F$ by derived pushforward. These constructions invert each other in families and are determinant compatible as above. For the universal sheaf at the downstairs charge,

$$
R\operatorname{Hom}_\pi(S,Lp^*F)=Li_x^*F[-1].
$$

Indeed in regular-immersion duality the normal line $\mathcal O_C(-1)$ cancels the line of $S$, leaving $R\Gamma(C,\mathcal O_C)=\mathbb C$. Thus over the downstairs truncation, if $Li_x^*F=[A\to B]$ in degrees $-1,0$, the relative presentation is the derived zero locus of $V\to B$ on $\operatorname{Gr}(j,A)$ with tautological subbundle $V$. The relative virtual dimension is $-j(2+j)$, as required. The cotangent triangle and virtual pullback give the relative computation as for (3).

Denote the original downstairs character by $v_n$. In the two columns of (7) the data are

| Insertion | Character of $E$ | $j$ | Charge label of $F$ |
| --- | --- | --- | --- |
| $C^4$ | $p^*v_{n+1}$ | $2m$ | $n+1+m(m+1)$ |
| $C$ | $p^*v_n+\operatorname{ch} S$ | $2m-1$ | $n+m^2$ |

Indeed $E'=p^*F-S\otimes V$ in $K$-theory and $\operatorname{ch}_2(F)=\operatorname{ch}_2(E)+mk-m^2-j/2$. The insertions pulled back from $X$ agree with the insertions of $F$ since $C\cdot p^*L=0$. Moreover
$$
\mu_E(C)=\mu_{E'}(C)=-c_1(V).
$$
In fact the only parameter term of $\operatorname{ch}_2(E')$ involving $C$ is $-C\cdot c_1(V)$, and $C^2=-1$. The determinant term has no parameter component on the oriented stack.

### Fixed-point Hecke relation

Let $u_i=c_i(F|_x)$ with $u_0=1$, $u_1=0$. Restriction to the fixed point does not see the surface determinant. For a polynomial $P$ put
$$
\mathcal L(P)=\sum_b Q^b
\int_{[M_b]^{\rm vir}} z\, P(u_2,u_3,\ldots).
$$
Here $b$ is the integral charge label, $Q$ is a bookkeeping variable, and $z$ contains only $\mu(L)$ and $\mu(\mathrm{pt})$. This is finite on each polynomial by grading. Extend $\mathcal L$ linearly over $\mathbb Q[Q,Q^{-1}]$ and work modulo the ideal of $P$ satisfying $\mathcal L(PR)=0$ for every polynomial $R$.

In (3) fix the marked point by inserting its cohomology class. Under the lower-charge substitution the other $u_i$ do not change, since the self-intersection term $c_2(T_X)$ restricts to zero at a fixed point. Neither does $z$ change, since each of its insertion classes has positive degree on $X$. Also $h=-\ell$ after this restriction. Hence for $i\ge3$ the relation is
$$
u_i=-Q[t^{i-4}]\,c(t)^{-1},
\qquad
c(t)=\sum_{a\ge0}u_a t^a
=1+u_2 t^2-\frac{Qt^4}{c(t)} .
\tag{8}
$$
The sign is $(-1)^{i-3}$ from $h$ times $(-1)^{i-4}$ from the dual Chern polynomial. The ideal formulation guarantees that the rule can be used in arbitrary products. It is an identity for the integrated functional, not a rank bound on a sheaf along the boundary.

Write $b_s=[t^s]1/c(t)$, with $b_s=0$ for $s<0$. The odd $b_s$ vanish. With $v=u_2$, the even moments have generating function
$$
A(z')=\sum_{a\ge0}b_{2a}(z')^a=1-vz'A(z')+Q(z')^2 A(z')^2.
$$
Define $\mathfrak m(y^a)=b_{2a}$. The monic polynomials $R_0=1$, $R_1=y+v$, $R_{a+1}=(y+v)R_a-Q R_{a-1}$ are orthogonal for $\mathfrak m$ with squared norms $Q^a$. For a direct verification use the basis $e_a$ for $a\ge0$, with diagonal pairing $(e_a,e_a)=Q^a$ and operator $J e_a=e_{a+1}-v e_a+Q e_{a-1}$, $e_{-1}=0$. The operator is symmetric and $R_a(J)e_0=e_a$. The moment series of $(J^a e_0,e_0)$ satisfies the displayed recurrence by decomposing a return path at its first horizontal step or first return from height one. Thus it equals $A$. In particular the moment determinant $H_m=\det(\mathfrak m(y^{i+l}))_{0\le i,l<m}$ is $Q^{m(m-1)/2}$.

### Grassmannian determinant

Write $h_i$ for the Chern roots of $V^\vee$. The virtual push of a Schur polynomial $s_\lambda(h)$ for a partition of length at most $j$ equals
$$
D_\lambda=\det\bigl(u_{2+j+\lambda_i-i+l}\bigr)_{1\le i,l\le j}
=(-Q)^j\det\bigl(b_{j-2+\lambda_i-i+l}\bigr)_{1\le i,l\le j}
\tag{9}
$$
in the functional. To verify the first equality pull back to ordered flags of lines and insert $\prod_i h_i^{j-i}$, of fiber integral one. The zero-section factor is $\prod_i h_i^{\operatorname{rk} B}c_{1/h_i}(B)$. Successive projective pushes amount to extracting $\prod_i h_i^{\operatorname{rk} A-1}$ after multiplying by $\prod_{i<l}(h_l-h_i)\prod_i c_{1/h_i}(A)^{-1}$. Using the alternant formula for $s_\lambda$ and reversing the row order gives (9). All the Chern indices are at least $3$, so the second equality uses only (8).

For $j=2m$ and $\lambda=\varnothing$, the remaining determinant after stripping $(-Q)^j$ has rows indexed by $d=j-1,\ldots,0$, columns by $l'=0,\ldots,j-1$, and entries $b_{d+l'-1}$. Only opposite parities pair. Reversing the row order gives a sign $(-1)^m$ and interchanging the two column blocks after simultaneous parity sorting gives the same sign, leaving two copies of $H_m$. Thus $D_\varnothing=Q^{m(m+1)}$.

In this even case the values needed to expand $(-c_1V)^4=(\sum h_i)^4$ are
$$
\begin{array}{c|ccccc}
\lambda &(4)&(3,1)&(2,2)&(2,1,1)&(1,1,1,1)\\ \hline
D_\lambda/D_\varnothing&A_2&-A_2&m^2 v^2&-B_2&B_2\\
\text{Schur multiplicity}&1&3&2&3&1
\end{array}
$$
where
$$
A_2=\binom{m+1}{2}v^2+mQ,
\qquad B_2=\binom m2 v^2-(m-1)Q .
$$
Here is the minor calculation. Increasing the first row exponent within one parity block by one or two replaces $y^{m-1}$ by $y^m$ or $y^{m+1}$ in the moment determinant. Their projection coefficients on $R_{m-1}$ are $-mv$ and $A_2$. Indeed the first two subleading coefficients of $R_a$ are $av$ and $\binom a2v^2-(a-1)Q$, by the recurrence, and one subtracts $R_{m+1}$ and a multiple of $R_m$ for the second projection. Raising the first two rows by one in the same block gives $B_2$, by subtracting $R_m$ and swapping the first two rows. For $(4)$ one block is raised twice. For $(3,1)$ one gets the same rows after one interchange of opposite parities. For $(2,2)$ each block is raised once. For $(2,1,1)$ and $(1,1,1,1)$ one block has its first two rows raised by one, with respectively one and two opposite-parity interchanges. The multiplicities follow from the one-box Pieri rule. Take $m\ge2$ for this computation. Therefore the multiplier is
$$
Q^{m(m+1)}(-2A_2+2m^2v^2-2B_2)=-2Q^{m(m+1)+1}.
$$

For $j=2m-1$ and $\lambda=(1)$ the row indices are $2m-1,2m-3,2m-4,\ldots,0$ and the columns run from $0$ to $2m-2$. Sorting the odd rows against the even columns and the even rows against the odd columns, in increasing order in each block, gives total sign $+1$. Indeed the parity sorting and the two row reversals have total inversion count $m(m-1)+(m-1)(m-2)$. Thus $D_{(1)}=(-Q)^{2m-1}H_m H_{m-1}=-Q^{m^2}$.

Taking in $\mathcal L$ the charge coefficients of $F$ in the table gives exactly (7). The required large $m$ is chosen **for one target charge at a time**. The use of $\mathcal L$ does not assume that a fixed twist gives the Grassmannian presentation at every charge.

As an independent check on the constants, the ordinary blowup formula [Kuhn–Tanaka, §7.1](https://arxiv.org/abs/2107.08155v1) gives $-2$ for the fourth moment, and the Seiberg–Witten expression (13) below gives both $-2$ and $-1$. The above derivation needs neither of those formulas as an input.

## Large charge uniformly after blowing up

We need expected dimension on a surface which varies with the charge. A statement for large charge on each individual blowup would not suffice. Here is the uniform estimate.

Fix a smooth surface $Z$ with an index-two class, a lift and fixed determinant. Let $Z_N$ be its blowup at $N$ distinct points and pull back this twisted sheaf problem with zero exceptional determinant. Write $b$ for the discriminant divided by four, so $d(b)=4b-3\chi$. There exist constants $b_*,B$ independent of $N$ with the following properties for all allowed $b$.

* $\dim M_{Z_N}(b)\le d(b)+B$ for nonempty moduli.
* If $b\ge b_*$ the complement of the regular locally free locus has dimension strictly less than $d(b)$. Here regularity means $\operatorname{Ext}^2(E,E)_0=0$.

Indeed [Lieblich, Lemma 3.2.1.6 and Propositions 3.2.4.6–7](https://arxiv.org/abs/math/0411337) give the bound and asymptotic regularity on $Z$. For the bound alone one can take the largest nonnegative excess at the finitely many smaller allowed charges, since $b\ge0$ by the double-dual argument. The gerbe and determinant are fixed on $Z$, and the allowed $b$ lie in one translate of $\mathbb Z$. The boundary of non-locally-free sheaves is controlled by the same length estimate below with no blowup. Let $b_0$ be a threshold on $Z$ for zero excess and strictly smaller irregular locus, and take $B$ an integer.

We spell out why [Göttsche–Nakajima–Yoshioka, Appendix A](https://arxiv.org/abs/math/0606180) applies to this twist. For a torsion-free sheaf on $Z_N$, take $F=(p_*E)^{**}$ on $Z$. This is a stable bundle since the geometric rank is minimal. Over a blowup center $x_i$ put $k_i$ equal to the length of $F/p_*E$ there plus the length of $R^1p_*E$ there. Away from the centers one just has the lengths $\lambda_j$ of the other point defects. Length means length after local splitting of the gerbe. If $k=\sum k_i+\sum\lambda_j$, then $F$ has charge $b-k$ by Riemann–Roch and the pulled-back first Chern class. All these data admit a stratification in finite type. One can stratify the base by flatness and base change of derived pushforwards and both duals, then by the support cycles. For a fixed charge the number of defects is bounded by $b$.

For fixed $F$ and positions of defects, the dimensions of local choices are bounded by the dimensions of the split framed central fibers. This is a local statement, independent of whether $F$ itself splits globally. At an ordinary point, one chooses a punctual quotient of a rank-two bundle. At a blowup center one has a prescribed identification with $p^*F$ off the exceptional divisor. After completion choose a splitting and a frame of $F$. For some $a$ the modified sheaf lies between $p^*F(-aC_i)$ and $p^*F(aC_i)$, by clearing denominators of the isomorphism and its inverse across the exceptional Cartier divisor and using torsion-freeness. The submodule of the quotient of these two lattices is finite-thickening data, which gives a framed sheaf on the blowup of $\mathbb P^2$ by using the same submodule in the trivial rank-two bundle model and taking the inverse image. Its defect at the center is $k_i$ and it is trivial off the exceptional curve. This construction works on strata of families. For a dimension bound it suffices on a dense open of each irreducible parameter space to choose $a$ at the generic point and spread the two inclusions out, shrinking to have flat cokernels. The frame on the finite thickening may be fixed once $F$ is fixed. The local choices determine the sheaf by gluing with $F$ off the defects. Scalars of $F$ introduce no extra parameter. In fact any isomorphism of two such framed local models restricts on the complement of the center to an automorphism of a trivial rank-two bundle on $\mathbb P^2\setminus\{0\}$ preserving its frame at infinity. Its matrix entries extend by Hartogs and are constant, so it is the identity there. Thus passing to the local framed moduli does not lose the gluing identification. One can trivialize the family of the fixed $F$ after passing to its isomorphism torsor, or to an étale chart of the oriented moduli gerbe. The resulting finite-type fiber maps have zero-dimensional geometric fibers. This suffices for the estimate even without a global contraction morphism to a twisted Uhlenbeck space.

By [Nakajima–Yoshioka, Theorems 3.8 and 3.13–14](https://arxiv.org/abs/math/0311058), the local bounds are $2\lambda_j-1$ and at most $3k_i$ respectively. In the latter bound the splitting pair in their sum is $(s,-s)$ with $s^2\le k_i$, and half the largest possible power of the Poincaré variable for that splitting is at most $2k_i+|s|$. Allowing two dimensions for each ordinary point, the fiber and position contribution is at most $3k$. Consequently the stratum dimension is at most

$$
d(b-k)+B+3k=d(b)+B-k.
\tag{10}
$$

When $k>B$ this is strictly below expected dimension. For $k\le B$ take $b_*=b_0+B$, so the downstairs estimates at $b-k$ hold with zero excess and strictly smaller irregular locus. Every $k>0$ then gives strict inequality. For $k=0$ an ordinary modification is absent and a framed central fiber of charge zero with zero first Chern class is just the trivial model. Thus one has pullbacks of $F$, preserving $\operatorname{Ext}^2_0$ by adjunction. This proves both assertions.

## Regular cut-down comparison

Let $T$ be one of our surfaces and $Y\to T$ its blowup with exceptional class $e$. The number $D^{g,\xi}_T(z)$ denotes the gauge Donaldson invariant with the standard Kähler homology orientation. Use [Kronheimer–Mrowka, §2, especially (2.7)–(2.8)](https://people.math.harvard.edu/~kronheim/structhm.pdf), so its defining count on $Y$ uses the extra insertion $e$ and the lift $\theta=p^*\xi+e$. In particular no flat connections are possible even at lower charge, since $w_2$ restricts nontrivially to the exceptional sphere. In the nonalgebraic case there is no reducible at the Kähler metric. A reducible would give an integral anti-self-dual class lifting that residue, hence a class of type $(1,1)$. In the ordinary case assume the determinant pairs oddly with the polarization on $Y$, which likewise excludes an integral anti-self-dual lift. The hypothesis on $H_1$ also rules out twisted reducibles in the terminology of Kronheimer–Mrowka.

Fix energy $b$ on $Y$ and put $d=4b-3\chi$. Suppose the following hold.

* The complement of the regular bundle locus in the compact sheaf moduli at $b$ has complex dimension $<d$.
* For all integers $j\ge1$ with $b-j\ge0$, the bundle moduli at $b-j$ have complex dimension $<d-2j$ when nonempty.

These inequalities hold uniformly for $b\ge b_*+\lfloor B/2\rfloor$. Indeed for $2j>B$ use the bound $d(b-j)+B=d(b)-4j+B<d(b)-2j$. For $2j\le B$ we have $b-j\ge b_*$, giving the improved bound $d(b)-4j$. There is no requirement that moduli at low charge be regular or nonempty. For one fixed $Y$ with an ordinary coprime determinant use [O'Grady, Corollary B′, with (0.2)–(0.4)](https://arxiv.org/abs/alg-geom/9404004) after taking a sufficiently large odd multiple of the polarization. His good locus has $\operatorname{Hom}(E,E\otimes K_Y)_0=0$ and the stable bundle locus is dense, so again their intersection is dense of the expected dimension on every component and the finitely many smaller charges give a bounded excess. The earlier use of Lieblich §3.2.4 is solely for the optimal gerbe of nonzero Brauer class of order two.

Under the two inequalities the comparison is
$$
D^{\rm alg}_{Y,\theta}(z\,e)=
(-1)^{(\theta^2+K_Y\theta)/2}D^{g,\xi}_T(z).
\tag{11}
$$

We give details of the comparison because the twisted low-charge moduli need not themselves be smooth or of expected dimension.

### The bundle locus and continuity on a support

On the bundle locus the twisted Kobayashi–Hitchin correspondence ([Perego](https://arxiv.org/abs/1910.01867)) identifies slope-stable twisted bundles with projectively ASD connections. Use a $\mu_2$ cocycle and a fixed determinant metric of constant mean curvature. The trace-free ASD equation on a Kähler surface is the trace-free $(0,2)$ equation together with the trace-free mean-curvature equation. Conversely local special-unitary lifts of an ASD connection define holomorphic twisted bundles by the $(0,2)$ equation after adding the local half determinant connection. On triple overlaps the sign cocycle is the sum of $w_2$ and the mod-two determinant class, precisely the prescribed twist. The ambiguity of the lift with fixed cocycle and determinant is $H^1(Y,\mu_2)=0$. In gauge terms every automorphism of the projective bundle lifts to a determinant-one gauge transformation, for the same reason. Conversely the projective characteristic numbers are correct since $p_1(\mathfrak{su}(E))=c_1(E)^2-4c_2(E)$, calculated from the weight-zero adjoint bundle. Every projective gauge class at these characteristic numbers is accounted for, using analytic-to-algebraic equivalence for the twisted bundles, which also follows from GAGA on their coherent Azumaya modules. The real regular tangent is identified with the complex deformation tangent by the Kähler identities applied to the trace-free endomorphism bundle. On the regular locus this is a smooth identification by the elliptic implicit function theorem. More generally it is smooth along every smooth stratum carrying a family of stable bundles. In fact the equation for the Hermite–Einstein metric on trace-free Hermitian endomorphisms has invertible linearization by simplicity. These arguments involve an ordinary endomorphism bundle.

For each compact neighborhood $U$ used in the geometric representatives below, take the open subset of the compact sheaf moduli where $E$ is locally free near $U$. On that subset the ASD connection of $E^{**}$ restricted to $U$ depends continuously on the sheaf in smooth topology in family frames. We include a proof. The issue is related to the normalization argument of [Buchdahl–Teleman–Toma, §4, Theorem 4.3](https://arxiv.org/abs/1612.09451). Here all limits are stable and fixed determinant, and holomorphic generators of the family give a short maximum-principle argument to prevent the normalized maps from tending to zero.

* Work near $E$ on a local universal chart with determinant identified with a fixed line $D$ and fixed metric on $D$. For $E_i\to E$, the singularities of $E_i$ eventually avoid every compact subset of $Y\setminus \operatorname{Sing} E$. Indeed the family is flat and is locally free there at the central parameter. Pass to a subsequence where the double duals have constant charge and take an Uhlenbeck limit with concentration set $Z$. By removable singularities it extends to a projective ASD connection on $Y$. Its $w_2$ has not changed, since removing finitely many points preserves $H^2(-,\mathbb Z/2)$. Thus it gives a holomorphic twisted bundle $V$ with the same determinant, stable as above. The projective unitary comparison maps off $Z$ lift to twisted unitary maps preserving the determinant. The obstruction to the lift is in $H^1(-,\mu_2)$, still zero off a finite set, including on complements of the small open balls used in Uhlenbeck convergence. Use a subsequence on an exhaustion if needed. Relative to these maps the transported connections on the target $V$ converge smoothly away from $Z$. This follows for the trace-free part from Uhlenbeck and for the determinant part from the fixed metric.
* Put $B=Z\cup\operatorname{Sing} E$ and choose disjoint closed coordinate balls about $B$, small enough to have local splittings, local holomorphic square roots of $D$, and finite sets of holomorphic generators of the coherent family on a neighborhood of each ball. This is possible after shrinking the parameter neighborhood. Let $K_0$ be the complement of the open balls and fix a smooth reference metric on the family in a neighborhood of $K_0$. Such metrics and frames can be taken continuous in the analytic parameter and smooth with all derivatives in $Y$ there. Consider the maps $g_i$ given by inclusion of $E_i$ into $E_i^{**}$ followed by the unitary comparison maps to $V$. In family frames these are holomorphic for the source structures and the transported target structures. Scale by positive constants $\lambda_i$ so that the maximum of their scaled norms on $K_0$ is one, using the reference metric on the source and the fixed metric on $V$.
* The scaled norms are uniformly bounded on every compact subset of $Y\setminus B$, **including a neighborhood of $K_0$**. To see this on the part inside a ball, restrict each family generator to the parameter $i$ and map it into $E_i^{**}$, multiplying by $\lambda_i$. After tensoring by the local inverse square root of $D$ and using a local holomorphic frame of that root, this is a holomorphic section on the whole ball. Its bundle metric has zero mean curvature, since the determinant part was removed. Its norm squared is subharmonic by the Bochner identity. On the boundary the norms are uniformly bounded by the normalization and the bounded generator norms in the family frames. Thus they are bounded throughout the ball, without any uniform curvature bound there. Away from $\operatorname{Sing} E$ the generators span with locally uniformly bounded right inverses, by choosing invertible minors at the central parameter. This proves the asserted bounds on compact sets. In particular the normalization cannot be lost by concentration on the boundaries of the balls.
* Interior elliptic estimates for the holomorphic map equation with smoothly converging coefficients give smooth subsequential convergence on compact subsets off $B$. A subsequence of maximizers in $K_0$ converges there, so the limiting map is nonzero. The weight-zero Hom bundle of $E^{**}$ and $V$ gives a Hartogs extension to $Y$. This is an isomorphism by stability and identical determinant. In the genuine twisted case full rank already follows from the index and the determinant is a nonzero constant.
* There is no concentration off $\operatorname{Sing} E$. Indeed, at a purported extra point of $Z$ take a ball where the family is locally free. In a family trivialization the trace-free connections converge smoothly on its boundary, because the rescaled comparison maps converge there to the invertible holomorphic map and their scalar normalization is constant on the surface. The limiting connection in the limiting frame extends inside by that isomorphism. The Chern–Simons boundary formula in these frames, which extend over the ball for each $i$ and for the limit, shows that the local Chern–Weil integrals converge to that of the smooth limit. The trace polynomial is invariant also in complex frames. This excludes the positive energy loss required at a concentration point. Consequently on every compact set away from $\operatorname{Sing} E$ the projective connections converge smoothly in the family frames. Uniqueness of the projective Hermite–Einstein connection makes this subsequence argument a continuity proof for the original sequence.

In particular the local projective bundles with connection form continuous families on the open subsets above. The metric can be included in these families. Indeed the squared norms of the scaled maps give the scaled bundle metrics, and determinant normalization recovers the original metrics smoothly where the limit map is invertible. On overlaps, the projective bundles and connections agree because the scalar stabilizer acts trivially. This proves the needed continuity without identifying the whole compactification with a gauge compactification.

For the local representatives one can use the determinant-one quotient of Kronheimer–Mrowka directly. Choose a **smooth** untwisting line on the gerbe with the same weight as the universal bundle. Such a line exists because the image of the cocycle in smooth circle-sheaf cohomology is in $H^3(Y,\mathbb Z)=0$, by the smooth exponential sequence. After inverse tensoring by this line the resulting smooth rank-two bundles have ordinary determinant. They have the specified projective obstruction class $\theta\bmod2$, so changing the untwisting by an ordinary smooth line makes this determinant equal to the smooth line of class $\theta$. Give that fixed line a fixed unitary connection. The projective connections lift uniquely when that determinant connection is imposed. This topological construction takes place **after** the holomorphic argument above and does not give a holomorphic lift.

The resulting families over oriented charts restrict to continuous maps into the determinant-one quotient over $U$. For example use local determinant-preserving unitary identifications with a fixed smooth bundle on $U$ using the continuously varying frames and metrics. On overlaps all identifications differ by determinant-one gauge transformations and the scalar ambiguity acts trivially on the projective bundle. These local maps therefore glue on the coarse open. The restricted connections are irreducible by unique continuation in [Kronheimer–Mrowka, §2(ii)](https://people.math.harvard.edu/~kronheim/structhm.pdf), since they are nonflat and neither ordinary nor twisted reducibles occur. The universal projective bundle pulls back to the projective family on this open, as can be seen in the same local identifications. In particular its $-p_1/4$ slants agree there with the normalized algebraic insertions. This argument avoids any need to choose a lift of a gauge transformation on $U$ with unspecified determinant.

### The cut-down

Use one representative neighborhood for each insertion, including the extra $e$. Take transverse surface representatives and distinct points. Use multiples of two for surface classes if needed and divide by multilinearity. Choose closed neighborhoods $U_i$ so that at each point the sum of real degrees of the insertions with $x\in U_i$ is at most four, as in Kronheimer–Mrowka (2.7) with even insertions only. On the space of irreducible connections over each $U_i$ take their geometric representatives of $-p_1/4$ slanted with the given cycle. These are a divisor of a generic section for a multiple of a surface insertion and a rank-drop locus of two sections of the complexified three-plane bundle for a point, with the rational factors in their §2. They have the corresponding Thom or localized Chern classes. Make all choices transverse for all subsets of insertions on every smooth stratum of the bundle moduli at the finitely many possible charges. This is ordinary transversality with independently variable sections on the restriction spaces, using local bump sections and a countable exhaustion. It applies also to the irregular loci by a smooth stratification and smooth dependence along the strata. On the largest moduli only regular points can satisfy all the conditions. At charge $b-j$ even after omitting any conditions of total real degree at most $4j$, no point satisfies the remaining ones by the second dimension bound.

Let $M$ be the compact sheaf moduli at $b$. For each insertion take the closed subset $Z_i$ where the sheaf is singular somewhere in $U_i$, and on $M\setminus Z_i$ take the inverse image of the local geometric representative by the continuous restriction just constructed. The union of this inverse image with $Z_i$ is closed, say $A_i$. The algebraic class $\mu_i$ has a lift with support in $A_i$ agreeing with the localized representative on $M\setminus Z_i$. Indeed on that open set $c_2-c_1^2/4$ is $-p_1/4$ of the projective family, so the absolute classes agree there. First choose any lift in $H^*(M,M\setminus A_i)$ since $\mu_i$ vanishes on $M\setminus A_i$. On the open complement of $Z_i$ the difference from the desired relative lift is a connecting image from $H^{*-1}(M\setminus A_i)$. Correct the initial lift by the same connecting image on $M$.

Their support intersection contains no singular sheaf. If the defect length is $j>0$, replacing the sheaf by its double dual would give a bundle at $b-j$ satisfying all the conditions except possibly those whose neighborhoods meet the defect. Their total lost degree is at most $4j$, which was excluded. Thus the product is supported on a finite transverse set in the regular bundle locus. On this locus the algebraic virtual class is the complex fundamental class. Consequently pairing the product with it gives precisely the weighted local intersections with the complex orientation.

Choose a sequence of generic metrics tending to the given Kähler metric before choosing the representatives, making the same representatives transverse for the countably many smooth generic moduli in addition to the Kähler strata. This is possible by countable intersection of residual sets of choices. In particular representatives of twice each surface class, including twice $e$, may be used and their rational weights taken throughout. At lower energies the generic moduli have their expected dimension and no reducibles by [Kronheimer–Mrowka, Corollary 2.5 and §2](https://people.math.harvard.edu/~kronheim/structhm.pdf), since there are no flat or twisted reducible connections and reducible walls can be avoided. The generic-metric counts agree with the Kähler cut-down for all sufficiently close members of that sequence. Indeed every isolated transverse regular zero has an implicit-function continuation with the same sign. A sequence of additional solutions has a subsequence converging by Uhlenbeck compactness either to a lower charge satisfying all but at most $4j$ degrees of conditions, or to a solution at full charge. The former is excluded by the strict dimension inequalities and the latter must be one of the regular zeros just continued. In this compactness argument the local representatives are closed on the restriction spaces and there is smooth convergence on every neighborhood free of concentration points. The orientation conversion is $(-1)^{(\theta^2+K_Y\theta)/2}$ as in [Kronheimer–Mrowka, end of §6](https://people.math.harvard.edu/~kronheim/structhm.pdf). For an explicit proof for a smooth lift with no Hodge assumption see [Kronheimer, §4(i)–(ii), Proposition 17](https://arxiv.org/abs/math/0407518). The split-bundle calculation uses the Kähler symbol on adjoint-valued forms. Its determinant index difference relative to the trivial line is the index of the Dolbeault symbol coupled to the smooth line of class $-\theta$ minus $\chi(\mathcal O_Y)$, namely $(\theta^2+K_Y\theta)/2$. The comparison under addition of an instanton preserves the complex orientation. No holomorphic line of class $\theta$ enters this calculation. This proves (11).

## Recovering all lifts from one algebraic lift

Let $T$ be a positive number of point blowups of the original $X$. For $\eta\in H^2(T,\mathbb Z)$ put
$$
s_T(\eta)=\frac{\eta^2+K_T\eta}{2},
\qquad
B_{T,\eta}(L)=2^{2-\chi+K_T^2}e^{L^2/2}
\sum_a(-1)^{a\eta}\operatorname{SW}_T(a)e^{(K_T-2a)L}.
\tag{12}
$$
Let $x$ denote the point insertion. The expected complex degrees on $T$ satisfy $d\equiv-\eta^2-3\chi\bmod 4$. In formulas with $L$ and $u$ retain only terms of that congruence, with weights $1$ for $L$ and $2$ for $u$. Write $P_{T,\eta}$ for the functional specified by this projection of $e^{2u}B_{T,\eta}(L)$, using exponential generating functions for $L$ and $x$. In particular $P((x^2-4)z)=0$.

For any new blowup with exceptional curve $e$, the Seiberg–Witten blowup formula replaces $a$ by $a$ and $a+e$ with the same invariant, in the convention of (6). Thus, with $t$ dual to $e$,
$$
\begin{aligned}
B_{Y,p^*\eta}(L+te)&=B_{T,\eta}(L)e^{-t^2/2}\cosh t,\\
B_{Y,p^*\eta+e}(L+te)&=-B_{T,\eta}(L)e^{-t^2/2}\sinh t .
\end{aligned}
\tag{13}
$$
The fourth derivative of the first multiplier at zero is $-2$ and the first derivative of the second is $-1$. Congruences shift correctly. In particular $P$ satisfies (7).

Take $\eta$ to be one exceptional divisor already on $T$. Then $p^*\eta+e$ on $Y$ is algebraic and pairs oddly with some ample divisor, for instance a sufficiently large even multiple of an ample class minus $e$. Apply the ordinary formula (6) on $Y$ for that polarization. For all sufficiently large charges on this fixed $Y$, (11) applies. Since $s_Y(p^*\eta+e)=s_T(\eta)-1$, (13) gives
$$
D_T^{g,\eta}(z)=(-1)^{s_T(\eta)}P_{T,\eta}(z)
\tag{14}
$$
for the high-degree tail. To pass from the tail to every coefficient, use [Muñoz, Theorem 6](https://arxiv.org/abs/math/9811089). For every fixed surface monomial $z$ the exponential series of $D_T^{g,\eta}(zx^j)$ in the point variable is annihilated by a power of $\partial_u^2-4$. The same is true of the proposed right side. Their difference is a polynomial by the known tail, and no nonzero polynomial is annihilated by this operator to any power. Hence (14) holds in all degrees. This also proves gauge simple type for that $\eta$.

By [Muñoz, Theorem 2](https://arxiv.org/abs/math/9811089) the surface has simple type for every lift, and its gauge series for any one lift determines those for all others. Indeed the series $D_T^{g,\eta}((1+x/2)e^L)$ is $e^{L^2/2}$ times a finite sum of exponentials $e^{K_iL}$ with coefficient signs $(-1)^{(\eta^2+K_i\eta)/2}$ and constants independent of $\eta$. The exponentials for distinct classes are independent by restriction to a generic line. Integral classes are torsion-free here. By conjugation of Seiberg–Witten invariants and Wu's formula, $B_{T,\eta}$ has parity $-\eta^2-3\chi$ in $L$. Hence $P_{T,\eta}((1+x/2)e^L)=B_{T,\eta}(L)$, the two terms recovering the two allowed degrees modulo four of that parity. For $K_i=K_T-2a$ the sign is exactly $(-1)^{s_T(\eta)+a\eta}$. Thus (14) holds with $\eta$ replaced by **any** integral $\xi$, by the common exponential expansion and simple type. This derivation only invoked algebraic Donaldson theory at an algebraic determinant. It uses the full $H_2$ insertions of [Göttsche–Nakajima–Yoshioka](https://arxiv.org/abs/1001.5024), with the determinant algebraic.

## Descent to an arbitrary charge

Return to $X$ and an arbitrary nonalgebraic rank-two flux with lift $\xi$. Fix $z$ of degree $d_n$, and choose $N$ distinct auxiliary points with exceptional curves $C_1,\ldots,C_N$ on $T$. Blow up one more point with exceptional curve $e$ on $Y$. Take $\theta=p^*\xi+e$ on $Y$, and insert
$$
z\,C_1^4\cdots C_N^4 e.
$$
The charge on $Y$ is $\kappa_n+N+1/4$. Regard $Y$ as $N$ ordinary point blowups with zero exceptional coefficients of the **fixed** one-point blowup of $X$ carrying the odd coefficient at $e$. The estimate (10) now applies with constants independent of $N$, so (11) applies for sufficiently large $N$. Combining (7), (11), (14) and (13), and suppressing pullbacks, gives
$$
\begin{aligned}
-(-2)^N D^{\rm alg}_{X,\xi}(z)
&=D^{\rm alg}_{Y,\theta}(z\, C_1^4\cdots C_N^4 e)\\
&=(-1)^{s_T(\xi)-1}D_T^{g,\xi}(z\,C_1^4\cdots C_N^4)\\
&=-P_{T,\xi}(z\,C_1^4\cdots C_N^4)\\
&=-(-2)^N P_{X,\xi}(z).
\end{aligned}
\tag{15}
$$
This is the proposed unconditional extension of (6) to all twisted rank-two fluxes. It uses neither an algebraic lift on a deformation nor a condition on $wH$. The order of the two kinds of blowup matters for the estimate. The comparison charge is large because of the zero exceptional coefficients, while the extra odd coefficient implements the definition of the gauge count and excludes flat connections.

Together, (1)–(6) and (15) give a finite prescription for each rank-two twisted coefficient. A consequence on the stated inputs is that if a proposed closed formula for the rank-two horizontal coefficients has been proved by applying the recursion to the expression (6) as a formal function of the topological data and the Seiberg–Witten invariants, that same calculation gives the twisted coefficients. Equality checked only for some algebraic determinant values on a fixed surface would require an additional interpolation argument. In particular no assertion of meromorphic continuation is inferred here. Higher ranks would require their own terminal theory.

## Symbolic consistency check at dimension four

Take a K3 surface at $r=2$ with $\xi^2\equiv2\bmod4$, so the first two nonnegative virtual dimensions are zero and four. This calculation tests the signs in (3)–(5) against the K3 theorem in [Jiang–Kool](https://arxiv.org/abs/2006.10368v2). It only requires that the Donaldson data be (6), which one can arrange independently of (15) using an ordinary slope-coprime determinant, for example on a sectioned elliptic K3 by taking the section $B$ for $\xi$ and an ample class of odd intersection with $B$, such as $2mH+F$ for an ample $H$, a fiber $F$ and $m\gg0$.

At dimension four put $a=c_2(U_n)$, $b=c_3(U_n)$, $v=c_4(U_n)$, $w_6=c_6(U_n)$, $y=\mu_{2,n}(\mathrm{pt})$, $V=\pi_*v$, and $Q$ the inverse-intersection-form contraction of two $\mu_{2,n}(L)$ insertions. Here $\pi_*$ integrates a surface variable. We have $\kappa_n=5/2$, $\kappa_{n-1}=3/2$, $\operatorname{td}(T_X)=1+2\,\mathrm{pt}$ and the odd Chern characters of $T^{\rm vir}$ vanish. Formula (5) gives
$$
\begin{aligned}
\operatorname{ch}_2(T^{\rm vir})&=\tfrac43(y-Q)+\tfrac23 V,\\
\operatorname{ch}_4(T^{\rm vir})&=\tfrac8{45}(3\kappa_n y^2+3yQ)-\tfrac{11}{30}\pi_*(av)
 +\tfrac7{30}\pi_*(b^2)+\tfrac1{30}\pi_*w_6-\tfrac83 y^2+\tfrac43\pi_*(\mathrm{pt}\,v).
\end{aligned}
$$
In dimension zero (6) gives degree one. In dimension four it gives the integrals of $y^2,yQ,Q^2$ equal to $4,44,528$ respectively by contraction of the quadratic exponential in dimension $22$.

For the lower-charge push against the dimension-zero class, the rules of (3) read $\ell^0\mapsto0$, $\ell\mapsto1$, $\ell^2\mapsto0$, $\ell^3\mapsto-\tfrac32\,\mathrm{pt}_x$. The other occurrences of $y,Q$ become $\mathrm{pt}_x,22\,\mathrm{pt}_x$ when restricted to this lower charge by (4). Moreover $a|_x$ becomes $(3/2+24)\mathrm{pt}_x$ by self-intersection and $b|_x$ becomes $-48\ell\,\mathrm{pt}_x$. For the remaining copy of $V$ in $V^2$, use $v=a^2/2-6\operatorname{ch}_4(U_n)$. The diagonal square contributes $12\,\mathrm{pt}_x$ after integrating in the second variable, cancelling the inverse Todd term $-12\,\mathrm{pt}_x$, so that $V$ becomes $\tfrac32\,\mathrm{pt}_x+3\ell^2$. The resulting integrals are

| Class | $yV$ | $QV$ | $V^2$ | $\pi_*(av)$ | $\pi_*(b^2)$ | $\pi_*w_6$ | $\pi_*(\mathrm{pt}\,v)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Integral | $-1$ | $-22$ | $3$ | $-51/2$ | $-48$ | $3/2$ | $-1$ |

Thus $\int\operatorname{ch}_2(T^{\rm vir})^2/2=414$ and $\int\operatorname{ch}_4(T^{\rm vir})=15$. The top Chern integral is $414-6\cdot15=324$, agreeing with the coefficient of $t^2$ in $\prod_{m\ge1}(1-t^m)^{-24}$.

## Consequence for an individual Brauer lift

On a minimal surface of general type let $w$ be any fixed nonalgebraic flux in rank two. Put $d_0\in\{0,1,2,3\}$ equal to $-\xi^2-3\chi\bmod4$ and $A=2^{2-\chi+K^2}$. Using the two basic classes $0,K$ and their signs as in [van Bree–Gholampour–Jiang–Kool, §5.3](https://arxiv.org/abs/2308.02288v2), (15) predicts the following nonzero leading integrals, at exactly $d_0$.

| $d_0$ | Insertion | Integral |
| --- | --- | --- |
| $0$ | $1$ | $2A$ |
| $1$ | $\mu_2(K)$ | $2AK^2$ |
| $2$ | $\mu_2(\mathrm{pt})$ | $4A$ |
| $3$ | $\mu_2(K)\mu_2(\mathrm{pt})$ | $4AK^2$ |

Indeed the relative sign of the two basic terms is $(-1)^{\chi+K\xi}=(-1)^{d_0}$, and $K^2>0$. Thus, subject to the above comparison, the particular twisted moduli with this virtual dimension is nonempty. Taking the double dual gives a twisted bundle with the same determinant and discriminant at most $3\chi+d_0$. Its endomorphism algebra is an Azumaya algebra of degree two with this upper bound on its second Chern number, for the specified lift. This conclusion fixes $w$ and does not require varying it to improve a bound over a whole Brauer class.

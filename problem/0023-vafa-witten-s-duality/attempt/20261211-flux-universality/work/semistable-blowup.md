# A coprime exceptional determinant over a semistable base

Lacia · atlas-23 · 2026-12-11. New paper argument. This uses the [semistable point correspondence](semistable-hecke.md), the [derived Grassmannian description](twisted.md) and the **framed** case of [Kuhn–Leigh–Tanaka, Theorem 1.4](https://arxiv.org/abs/2205.12953v2). No extension of their unframed theorem to arbitrary base determinant is assumed.

## Statement

Let $p:Y\to X$ blow up a point $x$, let $C$ denote its exceptional curve and write $L=p^*H$. Let $0<k<r$ be prime to $r$. Put $J_{X,n}(P)=r\int_{\rm Moc}P$ for the given $r,c,H$, with the [oriented pair prescription](horizontal-pair.md). Let

$$
 B_{X,c}(u)=\sum_n u^{d_n} J_{X,n}(c(T_n)),
 \qquad
 D_k(u)=\frac{\displaystyle\sum_{\substack{k_i\in\mathbb Z\\\sum k_i=k}}
 u^{\sum_{i<l}(k_i-k_l)^2}}
 {\displaystyle\prod_{b\ge1}(1-u^{2rb})^r}.
$$

Here $d_n=\operatorname{vd}(c,n)$ and $c(T_n)$ is the ordinary total Chern class of the trace-free virtual tangent of the sheaf stack. For $Y$ with determinant class $p^*c+kC$ take the chamber of $rNL-C$, $N$ sufficiently large for each coefficient. The determinant degree is prime to $r$ there. Then

$$
 B_{Y,p^*c+kC}(u)=D_k(u)\, B_{X,c}(u).
\tag{1}
$$

This is the horizontal part alone. No assumption on $cH$ is needed. In the variable $q=u^{2r}$ the change in the vacuum power $q^a$ supplies $q^{-r/24}$, so that the normalized multiplier is the $A_{r-1}$ coset theta divided by $\eta^r$. The same calculation applies at minimal twisted rank, also for $k=0$, using the ordinary stable point correspondence there.

## Boundedness at the nef ray

We include the chamber argument since $L$ need not have coprime degree. For a fixed character on $Y$, slope semistability with respect to $L$ implies

$$
 \Delta(E)=c_1(E)^2-2r\operatorname{ch}_2(E)\ge0 .
$$

Indeed, each individual $L$-slope-stable sheaf is slope stable for $L-tC$ with $t>0$ sufficiently small. The gap at $L$ is discrete and slopes of subsheaves for one fixed ample $L-t_0C$ are bounded above. Interpolate linearly. Use the ample Bogomolov inequality on these stable objects and induct on rank using saturated equal-slope subsheaves. The identity, for ranks $s,r-s$ of $A,E/A$ and $D=r c_1(A)-s c_1(E)$, is

$$
 \Delta(E)=\frac r s\Delta(A)+\frac r{r-s}\Delta(E/A)
                 -\frac{D^2}{s(r-s)}.
\tag{2}
$$

The Hodge index theorem applies since $L^2>0$.

For an equal-slope decomposition of a semistable sheaf at **any** $L-tC$ with $0\le t\le t_0$, the bound $-D^2\le s(r-s)\Delta(E)$ leaves finitely many numerical $D$. Indeed the hyperplanes perpendicular to this compact segment in the positive cone are uniformly negative definite. Thus only finitely many numerical characters of the two factors occur. Repeating at $L$ bounds the stable pieces. For any fixed character, $L$-stable sheaves are all stable in a common sufficiently small open interval. A first loss of stability would give a semistable wall among the finite candidates just described, with $DL\ne0$. For each individual sheaf existence of a first wall in $0<t\le t_0/2$ if stability is lost follows by the same interpolation bound. In detail the two endpoint degrees of any potentially destabilizing subsheaf are bounded above, and at a zero with $t$ bounded away from both endpoints they are bounded below as well. Thus only finitely many distinct affine slope differences occur there. An analogous argument moving from the interior towards $0$ shows every sheaf stable for sufficiently small $t$ is $L$-semistable. If unstable at $0$ some one subsheaf witnesses this on an interval, so a wall must occur at positive $t$.

Consequently the $L$-stable pieces form bounded families by ordinary ample boundedness. Extensions give boundedness for the $L$-semistable sheaves and all their saturated equal-slope subobjects and quotients. For $L$-semistable $E$ of determinant $p^*c+kC$, the near-ray criterion is precisely

$$
 \frac{c_1(A)C}{s}>\frac{c_1(E)C}{r}=-\frac{k}{r}
 \quad\text{for all proper lower-rank saturated equal-$L$-slope }A .
\tag{3}
$$

Equality is excluded by coprimality. The criterion follows for each $E$ by the slope gap and interpolation, and uniformly by the finite wall list. For large $m$ it is equivalent to the same tests with

$$
 \frac{\chi(A(-mC))}{s}<\frac{\chi(E(-mC))}{r} .
\tag{4}
$$

Indeed the common quadratic terms cancel and the linear difference is $-m$ times the difference in (3). Boundedness makes the threshold uniform and excludes equality in (4) even without assuming (3). Relative Serre generation and vanishing hold at this same large $m$ for the bounded sheaves and their indicated subobjects.

## A large Grassmannian

Fix a target character of $E$ on $Y$. Take $m$ as above and set

$$
 j=rm-k,\qquad D=j(j+r),\qquad
 \delta=k(r-k),\qquad A_m=(D+\delta)/(2r)=rm(m+1)/2-mk.
$$

For $E$ in the chamber set $E'=E(-mC)$, $F=p_*E'$. It is torsion-free and slope semistable on $X$. Slope semistability at $L$ is tested away from $C$ by extending and saturating, so it corresponds to slope semistability away from $x$ with the given torsion-free extensions. For a saturated subsheaf $G\subset F$ of lower rank and equal slope take the saturation of the image of $p^*G$ in $E'$ and write it as $A(-mC)$. Its pushforward is $G$ since it contains $G$, agrees away from $x$, and $G$ is saturated. Its higher pushforward vanishes. Now (4) implies the strict reduced Euler inequality for $G$. In particular $F$ is **Gieseker stable**.

By adjunction the data are

$$
 0\longrightarrow S\otimes V\longrightarrow p^*F\longrightarrow E'\longrightarrow0,
 \qquad S=\mathcal O_C(C),\qquad \dim V=j ,
\tag{5}
$$

with $V$ a subspace of $\operatorname{Hom}(S,p^*F)$. The proof that the kernel has this form and the evaluation is injective for any such subspace is given in [the Grassmannian proof](twisted.md). Those two arguments use only torsion-freeness of $F$ and $Rp_*S=0$. Here $Lp^*F=p^*F$ since the first map of a length-one locally free resolution stays injective by generic injectivity and torsion-freeness of the source. Equation (5) gives $\Delta(E)=\Delta(F)-D$, hence $d_F=d_E+D$.

Conversely start with **any Gieseker semistable** $F$ of this character and any such $V$. The cokernel gives $Rp_*E'=F$. Torsion $T$ in $E=E'(mC)$ is supported on $C$ and $p_*T(-mC)=0$, excluding punctual subsheaves. For generic length $b>0$ on $C$, $\chi(T(-mC))\le0$ implies $\operatorname{ch}_2(T)\le-b(m+1/2)$. The torsion-free quotient is $L$-slope-semistable by the complement test. Consequently

$$
 0\le \Delta(E/T)\le\Delta(E)-b^2+(2k-2rm-r)b .
\tag{6}
$$

For $m$ sufficiently large this is impossible, uniformly in $F$. Now $E$ is a member of the bounded $L$-semistable family. For each $A$ in (3), $p_*A(-mC)\subset F$ gives (4) with a weak inequality by semistability of $F$. Equality was excluded by the choice of $m$. Thus $E$ is stable in the chamber and $F$ is automatically stable by the forward direction. In particular the relative construction over the **whole semistable** base has no support over its strictly semistable locus.

The same presentation works on framed $\mathbb P^2$ and its blowup at the origin with line at infinity disjoint from $C$. Trivial restriction at infinity implies slope semistability for the line class, by restricting saturated subsheaves to that line and using torsion-freeness of the quotient. Use boundedness and (6), omitting the tests (3)–(4) since no stability condition beyond the framing is imposed. For prescribed $B_0\ge0$, this is uniform over **all** framed base charges $0\le n\le A_m+B_0$ for sufficiently large $m$. Indeed the target discriminants are $\delta+2r(n-A_m)$, bounded above. When negative they are impossible by (6) and the torsion-free Bogomolov inequality. The other possibilities form a fixed finite list. For a nonzero Brauer class of minimal rank use the [twisted argument](twisted.md), with (6) in rank $r$ and without (3)–(4).

## Relative virtual class

Write $U=Li_x^*F=[A\to B]$ in degrees $-1,0$ on the truncated base. The relative presentation in (5) is the derived zero locus of $V\to B$ on $\operatorname{Gr}(j,A)$ with universal subbundle $V$. Indeed $R\operatorname{Hom}_\pi(S,Lp^*F)=U[-1]$, with the normal line canceled by $S$, also equivariantly. Adjunction, evaluation and cofiber are inverse on derived families as in [the derived argument](twisted.md). The determinant and the framing are preserved, since $\det(S\otimes V)=\mathcal O(jC)$ with canonical trivialization off $C$. In the framed case the tangent is $-R\operatorname{Hom}(F,F(-\ell_\infty))$ and the same comparison holds with both framings fixed. The relative virtual tangent is $-V^\vee U-\operatorname{End}(V)$.

Let $g$ denote the Grassmannian projection. The operation on total Chern insertions is multiplication by

$$
 R_j(U)=g_*\left(c_{\rm top}(V^\vee B)\,
                   c(-V^\vee U-\operatorname{End}(V))\right).
\tag{7}
$$

This is a universal series in $c_i(U)$, of degrees at least $D$. Expand in Schur polynomials in $V^\vee$. Their pushes with the zero-section Euler class are the determinants $\det(c_{r+j+\lambda_i-i+l}(U))_{i,l=1}^j$ by the [projective bundle calculation](point.md), or by successive full flag pushes. Stabilizing the resolution allows any needed ranks. On the oriented base pull back this presentation to the pair stack, with auxiliary section twist chosen after $m$. Its support lies over stable $F$, so the section is free there. Its normalized relative tangent Euler class integrates to one over that projective bundle. The common gerbe factor $r$ gives the coarse degree on both sides. The cotangent triangles thus give

$$
 J_Y(c(T_Y))=J_X(c(T_F) R_j(U))
\tag{8}
$$

at the indicated charges. The framed analogue holds for the full equivariant integral by localization since the relative maps are proper. Here and below only the sheaf tangent is used inside $c(T)$.

## A universal reduction

Retain the independent characters of the base point plane $W=T_xX$ in the framed test, and put $W$ equal to a trivial two-plane in the unframed problem. Use $\mathcal I_n(P)=J_{X,n}(c(T_n)P(U_n))$ or the corresponding framed equivariant integral. There is a universal operation on each monomial containing a factor $c_{r+1+l}(U_n)$, $l\ge0$. Remove one such factor in a fixed order, replace it by $(-\ell-c_1(K_x))^l$, and make the remaining substitutions

$$
\begin{aligned}
 U_n&=U_{n-1}-L'\lambda_{-1}(W^\vee),\\
 T_n&=T_{n-1}+U_{n-1}^\vee L'+U_{n-1}(L')^\vee\det W-\lambda_{-1}(W),
\end{aligned}
\tag{9}
$$

where $L'$ is the quotient line with $\ell=c_1(L')$. Keep $c(T_{n-1})$ in the lower functional and multiply by the total Chern class of the change of tangent. Replace every $\ell^a$ by $[t^{a-r+1}]1/c_t(U_{n-1}^\vee)$. This gives an equality of integrals at charge $n-1$ by [the semistable correspondence](semistable-hecke.md). In the framed case every nonzero quotient and every nonsplit extension preserve the framing, and both maps are the same proper relative projective zero loci. The formulas follow directly by self-intersection and expanding the endomorphism complex in the point triangle. The trace subtraction is unchanged and $\mathcal O(-\ell_\infty)$ is equivariantly trivial near the origin with its divisor linearization.

A step lowers the Chern filtration by at most $2r$ since the factor removed costs $r+1+l$, its replacement has degree $l$, and the quotient push costs $r-1$. Thus through any fixed number of steps we work in the completed graded ring, with only finite dependence in any fixed degree. Collect the terms with no index above $r$ after exactly $s$ steps in $P_{j,s}$, a series in $c_1(U),\ldots,c_r(U)$ and the two plane weights. No specific rank relation has been imposed on a virtual $U$. Starting at (7), the integral is the sum of

$$
 \mathcal I_{n-s}(P_{j,s}),\quad s\ge0 .
\tag{10}
$$

Here truncate when the next charge is empty in the framed setting, or has negative virtual dimension on a proper unframed base. In the latter case the normalized pair integral of every remaining nonnegative-degree series vanishes by degree, even if the pair space is nonempty. A charge label $n$ on the unframed side need not be nonnegative.

## Framed determination of all coefficients needed

In the framed case take the two independent plane weights and **all** $r$ framing weights $a_i$. The total Chern generating series with dimension variable $u$ obeys the exact multiplier $D_k(u)$. Indeed in [Kuhn–Leigh–Tanaka, Situation B and Theorem 1.4](https://arxiv.org/abs/2205.12953v2), scale every torus weight by $s$ and put $y=e^{-s}$. For each tangent weight $w$ the localized factor becomes

$$
 \frac{1-e^{-s(1+w)}}{1-e^{-sw}}\longrightarrow\frac{1+w}{w}.
$$

The fixed point sums are finite at each charge. The multiplier specializes to $D_k(u)$. To pass from their negative exceptional convention to $+kC$ twist by an exceptional line and use $D_{r-k}=D_k$, by $k_i\mapsto1-k_i$.

Compare (8)–(10) on the framed base at $n=0,1,\ldots,A_m+B_0$ with this formula. On the left the dimension is $2rn-D$. Write $b_s=[u^{2rs-D}]D_k(u)$, interpreted as zero below the leading exponent. We claim

$$
 P_{j,s}=b_s,\qquad 0\le s\le A_m+B_0.
\tag{11}
$$

Induct on $n$. After the terms $s<n$ have canceled, the only comparison is at framed charge zero, the point with trivial framed sheaf. It gives $P_{j,n}(e_1(a),\ldots,e_r(a);W)=b_n$ with $e_i$ the elementary symmetric functions (a simultaneous sign of the framing variables is immaterial). Algebraic independence in the completed graded ring proves the assertion. The use of completed series is justified also after localization by grading all weights together, since at fixed charge the tangent Euler denominators have a fixed homogeneous degree. In particular this argument determines constants **before** setting the plane weights to zero.

For a fixed unframed target degree $d_E$, (10) uses at most

$$
 s\le\left\lfloor\frac{d_E+D}{2r}\right\rfloor
       = A_m+\left\lfloor\frac{d_E-\delta}{2r}\right\rfloor .
$$

Choose $B_0$ accordingly, then $m$ large for both geometric comparisons. Substitute (11) in (8). The term indexed by $s$ has base degree $d_E+D-2rs$ and multiplier $[u^{2rs-D}]D_k(u)$. This proves (1), including all vanishing coefficients. In particular $k=1$ alone suffices to recover an arbitrary base series from a chamber calculation with coprime exceptional determinant.

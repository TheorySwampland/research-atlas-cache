# A relative Noether–Lefschetz theorem for high bidegree surfaces

Research note for atlas-23, 2026-12-11 (Pacific time). New argument awaiting independent review. The general-type surface $X$ stays fixed, including when $X$ is rigid. The two inputs for the period argument are a rank estimate at a particular smooth member and Ax–Schanuel for variations of Hodge structure.

## Statement

Let $X$ be a connected smooth projective complex surface of general type with $H_1(X,\mathbb Z)=0$ and $p_g(X)>0$. Let $A=X\times\mathbb P^1$, $H=nH_0$ for a very ample $H_0$ on $X$, and $L=H\boxtimes\mathcal O(d)$. Use additive notation for the line bundle on $X$. Fix **any** $d\ge2$. For all sufficiently large $n$ the following conclusions hold in the family over the smooth locus $B$ of $|L|$. A single threshold for $n$ works for any prescribed finite list of such $d$, including $2,3,r$.

Write $Y=Y_b$ for a fiber, $\pi:Y\to X$ for its projection, and $f\in H^2(Y,\mathbb Z)$ for the class of a fiber of the other projection. Write

$$
V_{\mathbb Z}=\ker\left[H^2(Y,\mathbb Z)\longrightarrow H^2(X,\mathbb Z)\oplus\mathbb Z,\quad
v\longmapsto (\pi_*v,vf)\right].
\tag{1}
$$

* For general $b$ there exists $\beta\in V_{\mathbb R}^{1,1}(b)$ such that the Kodaira–Spencer cup product with $\beta$ maps $T_bB$ **onto** $\ker(\pi_*:H^{0,2}(Y)\to H^{0,2}(X))$.
* At **every** $b_0\in B$, for any $r\ge2$ and $w\in H^2(Y_{b_0},\mathbb Z/r)$, an algebraic integral lift of $w$ occurs after local flat transport arbitrarily close to $b_0$ if and only if $\pi_*w$ is algebraic modulo $r$ on $X$. More precisely, prescribe $a\in\operatorname{NS}(X)$ and $j\in\mathbb Z$ with $(a,j)\equiv(\pi_*w,wf)\pmod r$. One can require the algebraic lift $c$ to satisfy
$$
\pi_* c=a,\qquad cf=j.
\tag{2}
$$
There is no coprimality assumption on $r,d,H^2$. In any chosen simply connected parameter neighborhood this is a density statement, also after restriction to any nonempty open subset there.
* For prime $r$ and a nonalgebraic $w$ as above with algebraic pushforward, the resulting local comparison with ordinary stable sheaves holds for any fixed finite list of admissible horizontal virtual Euler coefficients, with a relatively ample polarization. Details and scope are given below.

The second assertion allows $c^2$ to vary. It fixes all integral pairings with ambient classes and the full residue class $w$. It makes no assertion about simultaneous lifts of different fluxes. The assertion about the Kodaira–Spencer map concerns the variable part. Its image in the constant $H^{0,2}(X)$ summand is zero.

## Lattice and marking

Weak Lefschetz gives $\pi_1(Y)\cong\pi_1(A)$, so $H_1(Y,\mathbb Z)=0$. In particular $H^2(Y,\mathbb Z)$ is free, $H^3(Y,\mathbb Z)=0$, and reduction modulo $r$ identifies the quotient with $H^2(Y,\mathbb Z/r)$, also written $H^2(Y,\mu_r)$ after choosing a primitive root of unity. The same statements hold for $X$. Vanishing of $H_2(A,Y;\mathbb Z)$ gives the **integral surjectivity** in (1) by Poincaré duality and Künneth. Indeed $H_2(A,Y;\mathbb Z)\cong H^4(A\setminus Y,\mathbb Z)=0$ since the smooth affine threefold $A\setminus Y$ has the homotopy type of a CW complex of real dimension at most three. Under this identification the pushforward on homology pairs with pullbacks from $X$ and with the point class on $\mathbb P^1$, giving exactly the two coordinates in (1).

The rational image of ambient cohomology is constant and nondegenerate for the intersection pairing. In fact

$$
\pi_*\pi^*=d,\qquad \pi_*f=H,\qquad f^2=0,\qquad
f_0=f-\pi^*H/d,\qquad f_0^2=-H^2/d,
$$

and the ambient part is $F=\pi^*H^2(X,\mathbb Q)\perp\mathbb Q f_0$. Thus

$$
H^2(Y,\mathbb Q)=F\perp V_{\mathbb Q},\qquad
\ker \pi_*=\mathbb Q f_0\perp V_{\mathbb Q}.
\tag{3}
$$

In particular $\ker\pi_*$ and $V$ agree in bidegrees $(2,0),(0,2)$. In a local marking, choose any integral lift of $w$. By adding $r$ times an integral class, integral surjectivity adjusts its two coordinates to $(a,j)$ exactly. Call the resulting lift $\xi$. The full set of lifts with these same coordinates is $\xi+rV_{\mathbb Z}$. Their common rational projection to $F$ is

$$
\xi_F=\pi^*a/d-\frac{d}{H^2}\left(j-\frac{aH}{d}\right)f_0,
\tag{4}
$$

which has type $(1,1)$ everywhere if $a$ is algebraic. No denominators in (3) or (4) need to be reduced modulo $r$. Conversely pushforward of any algebraic lift is algebraic. All these assertions hold also when $\pi$ has exceptional fibers. The general projection is finite because $d+1\ge3$ general sections of $H$ have no common zero.

## Size of the variable period map

Put $K=K_X$, $\chi=\chi(\mathcal O_X)$, $h=h^{1,1}(X)$ and

$$
N=h^0(H)=\tfrac12(H^2-HK)+\chi,\qquad
N'=h^0(K+H)=N+HK,\qquad
g=1+\tfrac12(H^2+HK).
$$

We always take $n$ so large that Serre vanishing applies to the positive twists used below and $K+H$ is very ample. The general-type hypothesis gives $KH>0$, also without minimality. The adjunction sequence has $H^0(K_A)=0$, $h^1(K_A)=p_g(X)$ and $H^1(K_A+L)=0$. Together with $H^1(\mathcal O_Y)=0$ it gives

$$
p=\dim V^{2,0}=(d-1)N',\qquad
\chi(\mathcal O_Y)=\chi+p,\qquad
K_Y^2=d(K+H)^2+2(d-2)H(K+H).
$$

Writing $t=\dim V^{1,1}$, Noether's formula gives

$$
t=10p-K_Y^2+K^2-1=(2d-1)H^2+O_{X,H_0,d}(n).
$$

Here $V$ is primitive since $F$ contains an ample class. The polarization has signature $(2p,t)$ on $V$, with both terms positive for $n$ large.

We claim that the generic complex rank $\rho$ of the period map for $V$ satisfies

$$
\rho\ \ge\ dN+\chi+h-1-2d,\qquad
\rho-p\ \ge\ \tfrac12 H^2-(d-\tfrac12)HK+2\chi+h-1-2d>0.
\tag{5}
$$

This is a bound for the period map with **all** holomorphic two-forms, prior to contraction with one $(1,1)$ class. Since $F$ is constant it suffices to work with the full period map. The test member for (5) is

$$
P=s_0 z^d+s_d u^d=0,
$$

where $[z:u]$ are homogeneous coordinates and $s_0,s_d$ cut out smooth transverse curves $C_0,C_d\in|H|$. The surface is smooth. On their intersection $Z=C_0\cap C_d$ the two differentials are independent, at the two endpoints one uses the smoothness of the corresponding curve, and elsewhere the fiber roots are simple.

Lift a period-kernel tangent to a section $\dot P=\sum_{i=0}^d t_i z^{d-i}u^i$ of $L$. The section space maps onto the tangent to $|L|$ with kernel $\mathbb CP$. For every $\omega\in H^0(Y,K_Y)$ there is a section $v\in H^0(Y,T_A|_Y\otimes K_Y)$ with

$$
\dot P|_Y\,\omega=dP(v).
\tag{6}
$$

Indeed the connecting homomorphism in the normal sequence tensored with $K_Y$ sends the left side to the Kodaira–Spencer contraction in $H^1(T_Y\otimes K_Y)=H^1(\Omega_Y^1)$, up to the common sign convention. This vanishes by the infinitesimal period formula. All such $v$ lift to ambient sections of $T_A\otimes K_A\otimes L$, because

$$
H^1(A,T_A\otimes K_A)=H^1(A,\Omega_A^2)=0
$$

by Künneth, $H^1(K_X)=0$ and $H^0(\Omega_X^1)=0$. We will use only $\omega$ obtained by restriction of $H^0(K_X+H)\otimes H^0(\mathbb P^1,\mathcal O(d-2))$.

On the line $\{x\}\times\mathbb P^1$ for $x\in Z$, the right side of (6) is in

$$
z^d S^{d-2}+u^d S^{d-2}\subset S^{2d-2},\qquad
S^m=H^0(\mathbb P^1,\mathcal O(m)),
$$

up to the constant line factor at $x$. The vertical differential vanishes identically there. The missing monomial $z^{d-1}u^{d-1}$ on the left, tested with $\omega$ proportional on this line to $z^{i-1}u^{d-1-i}$, gives $t_i(x)=0$ for $1\le i\le d-1$. The $K_X+H$ factor can be chosen nonzero at $x$. The Koszul resolution of $Z$ and $H^1(-H)=0$ now give

$$
t_i\in\langle s_0,s_d\rangle\quad (1\le i\le d-1).
\tag{7}
$$

At $[1:0]$ write $C=C_0$ and $D_H=H|_C$. The vertical derivative vanishes there since $d\ge2$. The horizontal part of the ambient lift of $v$ belongs to $H^0(\Omega_X^1(H))\otimes S^{d-2}$. Evaluation at the endpoint followed by contraction with $ds_0$ therefore places the right side of (6) in a subspace of $H^0(K_C+D_H)$ of dimension at most

$$
h^0(\Omega_X^1(H))=H^2+\chi(\Omega_X^1)=H^2-h
$$

by Riemann–Roch and vanishing. The adjoint restriction $H^0(X,K+H)\to H^0(C,K_C)$ is onto since $H^1(K_X)=0$. If $U\subset H^0(C,D_H)$ is the image of the period kernel under $\dot P\mapsto t_0|_C$, we conclude

$$
\dim(U\cdot H^0(K_C))\le H^2-h.
\tag{8}
$$

Here and below a product of spaces denotes the span of products. The same argument applies to $t_d$.

**Product bound.** Write $m=\dim U$. For $m>0$ one has

$$
\dim(U\cdot H^0(K_C))\ge 2m+g-2.
\tag{9}
$$

To see this, $K_C$ is very ample by the choice of $H$, and $m\le N-1<g$ for $n$ large since $q(X)=0$ and $KH$ grows. Choose a general canonical divisor $D$ of $2g-2$ distinct points disjoint from the base locus of $U$. By uniform position the evaluation of $H^0(K_C)$ on any subset $T$ of $D$ has rank $\min(g-1,|T|)$. For clarity, the rank on all of $D$ is $g-1$, so some $g-1$ points are independent. The monodromy of a general hyperplane section of the canonically embedded smooth curve is the full symmetric group in characteristic zero. One proof uses a general Lefschetz pencil with axis disjoint from the curve. The resulting connected simply branched cover of the pencil has transitive monodromy generated by transpositions. The finite cover parametrizing subsets of a given size is therefore irreducible. Failure of maximal rank is closed on this cover and proper by the existence of an independent subset, so its image misses a general hyperplane. See also [Harris, *Geometry of Algebraic Curves*, Theorem 11.2](https://staff.math.su.se/shapiro/UIUC/curvesHarris.pdf#page=57).

The evaluation $U\to H^0(D,D_H|_D)$ is injective by $H^2<\deg K_C$, and has full support. Choose trivializations and a basis $e_1,\ldots,e_m$ with an identity block on $m$ pivot coordinates. Partition $D$ into sets $T_i$ of positions whose first nonzero entry occurs in row $i$. Every $T_i$ is nonempty. On $T_i$, products of $e_i$ with canonical sections have rank $\min(g-1,|T_i|)$ and earlier rows vanish there. Thus the image of the product on $D$ has dimension at least

$$
\sum_i\min(g-1,|T_i|)\ge \min(2g-2,g+m-2)=g+m-2.
$$

Indeed if any term is truncated, that term contributes $g-1$ and every other term at least one. The kernel contains the $m$ independent products with a section defining $D$. This proves (9).

Combining (8) and (9) yields

$$
m\le\tfrac14(H^2-HK)+\tfrac12(1-h),
$$

also valid for $m=0$ at high $n$. The space of endpoint coefficients before restriction to $C$ has dimension at most $m+1$ since the kernel of restriction is one-dimensional. Applying this bound at both endpoints and using (7), the kernel in the **full** section space, including the equation itself, has dimension at most

$$
2(d-1)+2\left(\tfrac14(H^2-HK)+\tfrac12(1-h)+1\right)=N-\chi+1-h+2d.
$$

Subtracting from $(d+1)N$ proves (5) at the test member and hence generically.

## Monodromy

Consider the full smooth hyperplane family of the embedding of $A$ by $L$. Its vanishing cohomology over $\mathbb Q$ is exactly $V_{\mathbb Q}$ from (3), by the invariant cycle theorem or the description by a Lefschetz pencil. The hypotheses of the Picard–Lefschetz argument hold here already at $d=2$. At any point the bundle $L$ separates two-jets for $H$ sufficiently high. Indeed the Taylor monomials of total degree at most two are products of the corresponding monomials on the factors. Sections vanishing to order two at one point have no common zero elsewhere. Use a section on $X$ vanishing to order two at the first coordinate and nonzero at the other if those coordinates differ, or a section of $\mathcal O(d)$ with this property on the second factor otherwise. Hence the general such hyperplane section has an ordinary node there and is smooth elsewhere by Bertini. The dual is a hypersurface and the vanishing reflections form a single conjugacy class for the full family.

By the Picard–Lefschetz monodromy dichotomy for hyperplane sections the Zariski closure on $V$ is finite or orthogonal. See [Peters–Steenbrink, Lemma 4 and Example 5, pp. 186–187](https://www-fourier.univ-grenoble-alpes.fr/~peters/Articles/PubSteen2.pdf). The vanishing cycles span and the representation is irreducible also over $\mathbb C$. Indeed an invariant subspace either pairs trivially with every vanishing cycle or contains one by reflection and then contains them all by conjugacy. If the group were finite, averaging a positive definite real form would give an invariant form proportional to the intersection form by irreducibility, contradicting the indefinite signature. Thus the connected algebraic monodromy is $\mathrm{SO}(V)$.

Use the Tate twist $V(1)$ to make the weight zero. After a finite étale cover one may assume monodromy in the connected group and neat, by passing to a sufficiently small congruence subgroup. The generic Mumford–Tate group on this twist is $\mathrm{SO}(V)$, since it preserves the polarization and contains the connected algebraic monodromy by the monodromy theorem of Deligne and André. Equivalently, generic Hodge tensors are locally constant tensors remaining Hodge, and monodromy on the corresponding type-$(0,0)$ spaces preserves a lattice and a positive definite form, so is finite there. The orthogonal group here has dimension of the standard representation $2p+t>4$ and $\mathrm{SO}(V)$ is almost simple.

## From period rank to a single class

This step uses [Bakker–Tsimerman, *The Ax–Schanuel conjecture for variations of Hodge structures*, Theorem 1.1](https://arxiv.org/abs/1712.05088). The theorem allows complex algebraic subvarieties in the product with the compact dual, so the vector in the following argument need only be **real**.

Put $s=\dim B$. On a simply connected parameter ball $\mathcal U$ with the local system trivialized, consider the real analytic map

$$
\Phi:\mathscr E=\{(b,\beta)\mid b\in\mathcal U,\ \beta\in V_{\mathbb R}^{1,1}(b)\}
\longrightarrow V_{\mathbb R},\qquad (b,\beta)\longmapsto\beta.
\tag{10}
$$

The domain has real dimension $2s+t$, the target $2p+t$. If this map has no surjective differential, choose a point $(b,\beta)$ in its open maximum-rank locus with $\beta\ne0$, $b$ Hodge generic and the period map of rank $\rho$ there. Such a choice exists because the bundle projection is open and Hodge-generic points of maximal period rank are analytically dense. The constant rank theorem makes the local fiber at $\beta$ of real dimension **greater** than $2(s-p)$. This same fiber identifies with the analytic locus in $\mathcal U$ where the fixed flat vector $\beta$ is Hodge. Indeed this condition is orthogonality to $V^{2,0}$, since $\beta$ is real. Its local complex dimension therefore exceeds $s-p$.

The compact dual for the connected monodromy domain is the variety of isotropic $p$-planes in $V_\mathbb C$, and $\beta^2<0$. The algebraic condition $P\subset\beta^\perp$ there has codimension $p$, as the ambient quadratic space for $P$ loses one dimension and stays nondegenerate. Intersect the uniformizing graph with the product of the base and that algebraic subvariety. The branch just found gives an excess-dimensional component through our point. One may take an irreducible component of the global analytic intersection containing such a local branch, since the graph is locally a lift of the period map. Ax–Schanuel places its projection in a proper weak Mumford–Tate subvariety.

At a Hodge-generic point a weak Mumford–Tate subdomain through its lift is either the full connected domain or a point. Indeed it is an orbit of a normal rational subgroup of the Mumford–Tate group $M$ of its defining Hodge structure. The Hodge homomorphisms of the orbit factor through $M_{\mathbb R}$. Thus if the orbit contains a generic lift, $M$ contains the generic Mumford–Tate group $\mathrm{SO}(V)$, and $M\subset\mathrm{SO}(V)$ by polarization and connectedness. Almost simplicity now leaves only a full orbit or a zero-dimensional one. Passing between lifts by monodromy preserves this conclusion. The proper weak locus from Ax–Schanuel must therefore be contained locally in the period fiber through $b$. This is impossible by maximal rank, since the latter fiber has dimension $s-\rho\le s-p$ by (5).

This proves submersivity somewhere over every ball. The vertical differential of (10) fills $V_{\mathbb R}^{1,1}$. After passage to the quotient, identified over $\mathbb R$ with $V^{0,2}$, differentiation of the Hodge condition gives up to sign the Kodaira–Spencer cup product with $\beta$. Thus the first assertion follows in the analytic topology. Existence of a surjective contraction also holds on a Zariski open dense subset. In local algebraic frames of the Hodge bundles the maximal minors of the contracted infinitesimal variation are polynomials in the $\operatorname{Gr}_F^1$ variable. Their coefficients are algebraic and the real $(1,1)$ part is Zariski dense in each such fiber.

## Congruence density

By (10) the union of the real variable $(1,1)$ spaces over any ball contains an open ball $B_\epsilon(v)\subset V_{\mathbb R}$ with $v\ne0$. This union is closed under positive scaling, so it contains $B_{M\epsilon}(Mv)$ for each $M>0$. Every translate of the lattice $rV_{\mathbb Z}$ has finite covering radius. For $M$ large there is consequently a vector

$$
\operatorname{pr}_V\xi+r\gamma\in B_{M\epsilon}(Mv),\qquad \gamma\in V_{\mathbb Z}.
$$

At a parameter where this vector is of type $(1,1)$, (4) makes $c=\xi+r\gamma$ integral of type $(1,1)$ as well. Lefschetz's theorem on $(1,1)$ classes supplies an algebraic lift with (2). We may take the ball small enough that the quadratic form is bounded above there by a negative constant, and hence take $c^2$ arbitrarily negative. In particular the proof uses no assumption of a fixed norm in the affine lattice.

## Horizontal comparison at a fixed coefficient

Use the normalization of [van Bree–Gholampour–Jiang–Kool, arXiv:2308.02288v2](https://arxiv.org/abs/2308.02288v2), abbreviated BGJK. Let $J$ be a relative polarization, for example the restriction of an ample divisor from $A$. Suppose $r$ prime, $w$ nonalgebraic at $b_0$ and $\pi_*w$ algebraic modulo $r$. For any finite list of admissible centered charges $\kappa$ we can choose a **single** nearby $b$ and algebraic lift $c$ satisfying (2) with the following equality of virtual Euler integrals:

$$
e^{\rm vir}\!\left(M_{\rm tw}^{J_0}(Y_{b_0},w;r,0,-\kappa)\right)
=
e^{\rm vir}\!\left(M^{J_b}(Y_b;r,c,n_c)\right),\qquad
n_c=\kappa+\frac{r-1}{2r}c^2.
\tag{11}
$$

The left input is the normalized Chern character, the right input ordinary rank and Chern classes. The shift is integral for admissible $\kappa$ since $c\equiv\xi\bmod r$ and $r(r-1)$ is even. The virtual dimension on either side is $2r\kappa-(r^2-1)\chi(\mathcal O_Y)$. For $\gcd(r,wJ_0)=1$ the comparison follows immediately from BGJK, Proposition 4.10 and Theorem 4.13, after passing to the finite étale cover carrying the flat marking modulo $r$. For general $J$ the following explains the extra argument, using the finite-charge observation in the earlier #23 work on twisted aggregate comparisons.

* A nontrivial Brauer fiber has no positive smaller-rank twisted torsion-free subobject, since the period $r$ divides the rank of any such object. At a Brauer-trivial fiber use the ordinary-sheaf model. A slope-semistable object of the given charge which fails slope-stability would yield a saturated equal-slope split of ranks $k,l=r-k$, with slope-semistable subobject and quotient. With $c$ any algebraic lift realizing its first Chern class, put $\eta=c_1(\mathrm{sub})-kc/r$. Then $\eta$ has type $(1,1)$, $\eta J_b=0$, and $\eta\in H^2(Y,\mathbb Z)-k\xi/r$ in the marking. The ordinary Bogomolov inequalities give
$$
\kappa=\kappa_{\rm sub}+\kappa_{\rm quotient}-\frac12(1/k+1/l)\eta^2
\ \ge\ -\frac{r}{2kl}\eta^2.
$$
The moving real primitive $(1,1)$ spaces are negative definite uniformly over a small compact neighborhood. Therefore only finitely many such $\eta$ can occur for a finite list of charges. None is Hodge at $b_0$ since $r\eta\equiv-kw$ and $w$ has Brauer order $r$. Avoiding their closed Hodge loci gives a neighborhood without any such split. This argument uses the ordinary model only at Brauer-trivial fibers and applies separately to every putative equal-slope extension irrespective of Gieseker stability.
* Lift the finite marking after étale base change and use BGJK, Theorem 4.12, to choose a relative degree-$r$ Brauer–Severi variety. Relative semistable moduli for the normalized characters $(r,0,-\kappa)$ are projective by [Yoshioka, Theorem 2.1 and Remark 2.1](https://arxiv.org/abs/math/0411538). In this application fixing the normalized first Chern class zero fixes the underlying determinant of the associated Azumaya module to be trivial, since $c_1(\mathcal A)=0$ and $H^1(\mathcal O_Y)=0$. Equivalently one takes the open and closed locus of fixed topological character inside the fixed polynomial space. The closed images of the strictly semistable loci miss the central fiber. Delete these finitely many images so the relative stable moduli are proper. BGJK §4.1, especially (12), gives compatibility of their trace-free obstruction theories and fiber virtual classes. The centered character is flat without any algebraic family of lifts. The virtual tangent class is relative, so proper pushforward and refined fiber pullback give locally constant virtual Euler integrals.
* Use the congruence density inside the intersection with the slope neighborhood. For a Brauer-trivial fiber there the equivalence in the proof of BGJK, Proposition 4.10, identifies the twisted moduli with ordinary ones. The stated proposition assumes coprimality. Here the relevant use of coprimality is replaced by the absence of slope-semistable objects failing slope-stability at the prescribed charges. Indeed under Morita equivalence the modified slope differs from ordinary slope by a common shift up to positive scaling. Both Gieseker conditions lie between slope-stability and slope-semistability. The equivalence preserves trace-free endomorphism complexes and normalized universal classes as in that proof. One can adjust the projective bundle representative by an ordinary line bundle to realize the chosen algebraic lift, since differences of lifts are $r$ times algebraic classes. This proves (11).

These comparisons likewise preserve relative characteristic classes and normalized universal insertions against locally transported cohomology classes by the fiber formula and the projection formula on a contractible parameter neighborhood. A coefficient here means a fixed centered charge. Neither a uniform slope neighborhood for all charges nor a comparison of a nonalgebraic input on $X$ itself follows from this lemma. The comparison is horizontal and does not automatically identify any extra fixed-locus contributions at the algebraic lift.

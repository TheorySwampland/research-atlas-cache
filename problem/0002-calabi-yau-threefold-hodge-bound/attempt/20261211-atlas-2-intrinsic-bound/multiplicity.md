# Uniform order control over the generic projection

**Status.** Paper proof, pending independent review. This note uses the uniform middle Betti bound of [middle.md](middle.md). It establishes the geometric generic fibre hypothesis of [the adjoint construction](adjoint.md) without assuming a Picard bound.

## Statement

Use the notation and hypotheses of [product.md](product.md), with $X_i$ denoting the two original copies of $X$. Suppose also that $X$ satisfies the [threefold hypotheses of the question](../../problem.md), the very general Seshadri constant of $h$ is at least a fixed $\eta>0$, and
$$
 f:X\longrightarrow T,\qquad L=f^*A
$$
is a projective small birational contraction to a normal projective threefold, with $A$ ample Cartier. The identity is allowed. These properties follow from [the choice of polarization](selector.md) for large $q$ and [the local positivity estimate](positivity.md) with $\eta=1/6$. The two base ideals to be principalized on the factors are those of the spaces $W'_i\subset H^0(X,ma'_i h)$, which have no fixed prime divisors. In particular they have cosupport of dimension at most one.

**Proposition.** One can choose their principalizations $\rho_i:U_i\to X$ so that every $\rho_i$-exceptional surface is swept out by curves $F$ with
$$
 M_i F\le C_0\sqrt q,\qquad q=(L^3)^{1/3}. \tag{1}
$$
Here $M_i$ is the moving divisor divided by $m$. For the base scheme $Z_0$ on $U_1\times U_2$ remaining after the two factor ideals have been removed, every irreducible component $W$ dominant over $X_1$ but not $X_2$ satisfies
$$
 \frac{\operatorname{ord}_W I_{Z_0}}{m}
 \le
 \begin{cases}
 C_1 q^{-1/3} & \text{if its second image is a nonexceptional surface on }U_2,\\
 C_1 q^{-1/4} & \text{if its second image is an exceptional surface on }U_2.
 \end{cases}\tag{2}
$$
The two cases are exhaustive, and the result is symmetric. The constants depend only on the fixed data of [product.md](product.md), $\eta$ and the bound in [middle.md](middle.md). In particular, they are independent of $m$.

In the geometric generic fibre over either original factor, blow up the diagonal point and remove the prescribed order $mt$. For $q$ sufficiently large the remaining ideal in this fibre is klt with exponent $1/m$. The last assertion is only about the residual system. The canonical divisors on the modified factors are accounted for separately in an adjoint argument.

## Hyperplane sections at the small contraction

We first obtain an absolute bound on the number of roots in the resolution of a general hyperplane section through **one** singular point of $T$. We give the details since the number of ordinary double points on $T$ is not controlled by this argument.

Smallness identifies the canonical divisors by strict transform, so $K_T\sim0$ is Cartier, $T$ is terminal by crepancy and smoothness of $X$, and its singularities are isolated Gorenstein terminal hypersurfaces. In particular $T$ has rational singularities and $H^1(T,\mathcal O_T)=H^2(T,\mathcal O_T)=0$. We use the embedding by $\ell A$, with $\ell=16$ as proved in [the choice of polarization](selector.md#ample-model-and-small-volume).

For $p\in\operatorname{Sing}T$ let $n_p$ be the number of irreducible components of $f^{-1}(p)_{\mathrm{red}}$, let $\mu_p$ be the threefold Milnor number and let $d_p$ be the Milnor number of a general hyperplane section through $p$. By [Reid's lemma as stated by Katz–Morrison, §1](https://arxiv.org/pdf/alg-geom/9202002v1), the section has a Du Val singularity and its minimal resolution factors through its proper transform on $X$. Thus
$$
 n_p\le d_p.
$$
The $d_p$ exceptional curves of the minimal resolution have negative intersection matrix equal up to sign to the ADE Cartan matrix. The reduced threefold fibre is a rational tree, obtained from this configuration by contracting subtrees.

The elementary sectional estimate used in the [earlier calculation](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/cdv-elephant-defect.md) is
$$
 d_p\le\mu_p,\qquad d_p^2\le 2\mu_p. \tag{3}
$$
For completeness, choose four general linear coordinates in the given projective chart whose differentials span the cotangent space at the hypersurface point. They give a local hypersurface presentation. A general linear combination gives a general section for this computation, since the coordinates themselves were chosen generally. The sectional Milnor numbers of a local defining function are log-convex by Teissier's theorem, as recalled in [Massey, Theorem 2.1](https://arxiv.org/pdf/2406.11758v1). Their first value, in one variable, is one since the multiplicity is two, and the zeroth value is one by convention. This gives monotonicity. The value in two variables is at most two. Indeed on a general three-dimensional slice the singularity is Du Val. If the quadratic part has rank at least two, a general two-plane gives an ordinary double point. In rank one the cubic part on the radical is nonzero by the $D,E$ normal forms. A general two-plane then gives a square plus a term of order three in the remaining parameter after splitting off the square. Log-convexity at the third value now gives (3).

### Partial smoothing

We recall the part of the [coloop construction](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/coloop-partial-transition.md) needed here. Write $N$ for the rational homology span of the exceptional components over all nonordinary singularities. A node is called a coloop if its exceptional class modulo $N$ is outside the span of the other node classes modulo $N$. Removing all such classes leaves a set with a relation having every coefficient nonzero, unless the set is empty. Indeed every relation was already zero on all the removed coordinates. On the others, each coordinate is nonzero in some relation, and a finite union of proper linear subspaces cannot cover the relation space.

There is a projective partial resolution $Z\to T$ resolving exactly the coloop nodes. Choose a linear functional on rational homology equal to one on the coloop curves and zero on all remaining exceptional curves. It exists by the independence just described. Since $H^{2,0}(X)=0$, after clearing denominators it is induced, up to a common positive multiple, by a Cartier divisor. This divisor is nef over $T$ and big over $T$ by birationality. The relative basepoint-free theorem with $K_X=0$ gives a factorization $X\to Z\to T$ with connected fibres contracting exactly the zero-degree curves. This identifies the local modifications, by normality and the description of each fibre. In particular $Z$ is projective, Gorenstein terminal, has trivial canonical bundle and inherits the two structure-sheaf vanishings.

In the partial resolution of $Z$ that resolves its remaining nodes only, their classes satisfy the required full-support homology relation. Indeed this space is obtained topologically from $X$ by collapsing the reduced fibres over the nonordinary points to their respective points. Analytically one can glue the original small resolutions at the nodes with the unchanged complement. The quotient kills $N$, which suffices for the relation. Thus [Friedman–Laza, Corollary 5.10(ii)](https://arxiv.org/pdf/2203.04823v7#page=44) gives a smoothing of $Z$, including the case without nodes. If $Z$ is already smooth the constant family suffices.

The smooth fibre $X'$ can be taken projective. To spell out the extension step, shrink to a small analytic disk. The integral first Chern class of an ample bundle on $Z$ extends after shrinking, by proper base change for the constant sheaf, using the description of the stalk of the higher direct image as a direct limit over neighbourhoods. The groups $H^1$ and $H^2$ of the structure sheaf of the total space vanish over a small disk by semicontinuity, coherent direct image and the Stein property of the disk. The exponential sequence therefore lifts the extended class to a line bundle whose restriction is the chosen one, as $H^1(Z,\mathcal O_Z)=0$. Ampleness is open. Triviality of the smooth-fibre canonical bundle is part of the smoothing theorem, and semicontinuity gives the two vanishings. Hence $X'$ belongs to the original class.

Let $J$ denote the points of $T$ still singular on $Z$. Replacing the exceptional trees by the Milnor fibres, which are homotopy equivalent to bouquets of $\mu_p$ three-spheres, gives
$$
 e(X)-e(X')=\sum_{p\in J}(n_p+\mu_p),\qquad
 b_2(X)-b_2(X')\le\sum_{p\in J} n_p .
$$
For the second inequality, collapsing the trees kills at most their degree-two homology span by the relative homology sequence, and passing from $Z$ to $X'$ preserves rational degree-two homology. The latter follows by comparing the relative sequences with the disjoint singular points and with the corresponding Milnor fibres, using the common exterior and the vanishing of degrees one and two of the Milnor fibres. Therefore, with $B_3$ denoting the absolute upper bound on $h^{2,1}$ from [middle.md](middle.md),
$$
 2 B_3\ \ge\ 2(h^{2,1}(X')-h^{2,1}(X))
 \ \ge\ \sum_{p\in J}(\mu_p-n_p)\ \ge 0 .
$$
Each term is nonnegative by (3). The coloop nodes have $d_p=1$. For every other singularity, (3) gives $d_p^2\le 2(2B_3+d_p)$. Consequently
$$
 d_p\le 1+\sqrt{1+4B_3} \tag{4}
$$
for every individual hyperplane section under consideration. This use of the middle Betti bound is independent of any proposed Picard-number estimate.

## Point order of a system without a fixed prime

Let $W_*\subset H^0(X,mbh)$ be any nonzero linear system without a fixed prime, with $b$ a bounded positive rational number and $mbh$ integral. For its base ideal $\mathfrak a$ we claim
$$
 \operatorname{ord}_x(\mathfrak a)\le C_2 m\sqrt q
 \quad\text{at every }x\in X. \tag{5}
$$
Choose a general $S_T\in|\ell A|$ through $f(x)$. It avoids all other singularities, is smooth away from the prescribed point and contains none of the finitely many nonconstant images of base curves. This follows by very ampleness and Bertini. If necessary one may double the fixed $\ell$ to use hyperplanes in the quadratic Veronese, so the system through the prescribed point has image of dimension at least two. The total transform $S_X=f^* S_T$ has no additional surface component by smallness. Let $\widetilde S\to S_X$ be the map from the minimal resolution of $S_T$. At a smooth image point there are no exceptional curves, and at a singular image point this map is supplied by Reid's lemma. Indeed $f$ is an isomorphism over the smooth locus since it is small and the smooth locus is locally factorial.

On $\widetilde S$ the restricted system is nonzero. Its entire fixed divisor $G$ is supported on the exceptional root configuration above $f(x)$, since no other base curve was included in $S_T$. Write $A_*$ for the pullback of $mbh|_{S_X}$. It is nef, and the moving class $A_*-G$ is nef too, as it is represented by a system with no fixed curve on a smooth surface. We have
$$
 -G^2\le A_*^2,\qquad
 (A_*-G)^2\le A_*^2,\qquad
 A_*^2=m^2 b^2\ell h^2 L\le 2 b^2\ell C\,m^2q .
$$
The first inequality follows by expanding the nonnegative moving square and using $A_*G\ge0$. The second follows from negative definiteness of the root lattice and $A_*G\ge0$. By (4) only finitely many ADE matrices can occur. Their negatives in the intersection convention are positive definite, so the coefficients of $G$ and its multiplicity at every point are bounded by $C_3 m\sqrt q$. Here the exceptional curves on the minimal resolution have simple normal crossings.

For any $\tilde x$ over $x$, two general divisors in the moving system have no common component. Their intersection bounds the square of the order of its base ideal at $\tilde x$, by the local intersection multiplicity inequality on a smooth surface. This also applies to a trivial moving system with a nowhere-zero generator. Adding the order of $G$ bounds the order of the entire restricted system by $C_2m\sqrt q$. Pullback from $x$ to $\tilde x$ cannot decrease order, since the maximal ideal maps into the maximal ideal. This proves (5), including points on $L$-null curves.

## Principalization and covering curves

Apply (5) to $W_*=W'_i$. Use a principalization by repeated reduction of the maximum order of the residual ideal. Here are the details of the choice. At a stage with maximum order $d>0$ mark the residual ideal with $d$ and apply [Bierstone–Milman, Theorem 1.3 and §2](https://arxiv.org/pdf/math/0702375v1) with the current smooth ambient variety, itself as the submanifold and the accumulated exceptional boundary. At each step a smooth admissible centre lies in the locus of order at least $d$, and the controlled transform divides the pullback ideal by the $d$-th power of the ideal of the new exceptional divisor.

The maximum order during this marked sequence never exceeds $d$. Suppose inductively that the current ideal $\mathfrak b$ has maximum order at most $d$. An admissible centre $C_*$ then has order exactly $d$ at every point. The inclusion $\mathfrak b\subset I_{C_*}^d$ follows from smoothness of the centre and the order condition at its generic points, by the locally free successive conormal layers. At each point of the centre some degree-$d$ initial term in normal coordinates is nonzero. On a blowup chart the controlled transform restricts to the corresponding dehomogenized polynomial on the exceptional fibre. Its order at any point of that fibre is at most $d$, which bounds the order of the transformed ideal there. Away from the centre the order is unchanged. This proves the assertion by induction and shows that the controlled transform here agrees with the weak transform. The residual ideal has no divisorial factor initially and acquires none, since the order divided out is the full generic order on the centre and old divisors are unchanged at their generic points. In particular one only needs centres of codimension at least two. More generally removing any fixed exceptional factor could only lower the residual orders.

The marked resolution ends at maximum order less than $d$. Start again with the new maximum until the residual ideal is the unit ideal. All weak orders divided out are bounded by the initial maximum in (5).

On the blowup introducing an exceptional prime the moving class before division by $m$ changes from $B$ to $\pi^*B-dE$. On a line in a general exceptional fibre the new degree is $d$. The lines in the exceptional plane over a point or the projective-line fibres over a curve sweep the new exceptional surface. A general member is not contained in any subsequent centre or its inverse transform at the relevant stage, as the family sweeps the strict transform and all centres have codimension at least two. Thus the degree on its strict transform can only decrease under subsequent subtractions. This proves (1) on the final model. A general such strict transform is smooth and rational, since the blowup restricted to a smooth curve not contained in the centre gives its unchanged strict transform.

## Multiplicity at a centre over one factor

Fix $W$ dominant over $X_1$ but not $X_2$. The dimension and fibre conclusions of [product.md, (1)](product.md) show that $\dim W=3$, that $W\to U_1$ is generically finite, and that its second image $G$ on $U_2$ is a surface. Write $k=\operatorname{ord}_W I_{Z_0}$.

### Nonexceptional second image

Use the original system $V'$ on $X_1\times X_2$, of class $m(a'_1 h_1+a'_2 h_2)$, here writing $h_i$ also for the original pullbacks. The image $\overline W$ has the same dimension and order $k$ since both modifications are isomorphisms at its generic point. Its generic point lies on no component of the original base of smaller codimension. There are no fixed prime divisors on the product. Indeed an off-diagonal component dominant on both sides is excluded, and a product with a divisor as an entire projection fibre is excluded by the factor systems having no fixed primes.

Intersect two general members. Delete the four-dimensional components of this intersection contained in the base before intersecting with a third general member. The deleted components avoid the generic point of $\overline W$ and the deletion can only decrease the degree tested against $h_1h_2^2$, by nefness. The resulting proper intersection has multiplicity at least $k^3$ along $\overline W$ by the local intersection bound in a regular local ring of dimension three. Hence
$$
 k^3\, h_1 h_2^2 \overline W
 \le m^3\, h_1 h_2^2 (a'_1 h_1+a'_2 h_2)^3\le C_4 m^3 .
$$
The generic fibre over the surface $\rho_2G$ has $h_1$-degree at least $\eta$. Indeed a general fibre meeting a very general first coordinate has a curve component through that point, and dominance over $X_1$ lets us choose such a point in the open where the total fibre degree is constant. Each fibre is viewed inside $X_1$. Thus $h_1 h_2^2 \overline W\ge \eta h^2(\rho_2G)\ge \eta c q$. This gives the first estimate in (2).

### Exceptional second image

Choose a general covering curve $F$ on $G$ as in (1). Work on $X_1\times F$ after removing the fixed part on the second factor only. Denote the resulting linear system by $\mathcal V_F$, of class $m(a'_1 h_1+M_2|_F)$. It has no fixed prime divisor. Indeed for each $y'\in F$ the base in the first $X$ has dimension at most one, by the independent differentiation argument in [product.md](product.md). This statement holds on $X$ as well as off the exceptional locus, since prior to the first modification the entire fixed locus of the first factor system has codimension at least two.

The inverse image of $F$ in $W$ has a surface component whose map to $X_1$ is generically finite onto a prime surface $S$, meeting the open where $\rho_1$ is an isomorphism. To see this, take a dense open of the smooth locus of $W$ where the first map is quasi-finite and avoids the first exceptional set, the second map to the smooth locus of $G$ is smooth of relative dimension one, and $I_{Z_0}\subset I_W^k$ holds locally on the ambient product. Its image in $G$ contains a dense open, which a general $F$ meets. Cut there by $F$ and take a component through the resulting open.

Over this open we identify the first factor with an open of $X_1$. The intersection of $W$ with $X_1\times F$ is transverse **inside $X_1\times G$** by smoothness of $W\to G$. In particular the restricted centre is smooth at its generic point there. There is no requirement of transversality in the six-dimensional product. The inclusion of ideals restricts to vanishing of order at least $k$ on this surface for $\mathcal V_F$, since the image of $I_W^k$ under restriction is contained in the $k$-th power of the ideal of the surface.

Intersecting two general members and testing by $h_1^2$ now gives
$$
 k^2 c q\le k^2 h^2S
 \le 2m^2 a'_1 h^3(M_2 F)
 \le C_5 m^2\sqrt q .
$$
This gives the second estimate in (2). It applies to exceptional surfaces over curves as well as to those over points. No lower bound on the degree of a particular base curve on $X_2$ has been used.

## Generic-fibre consequence

The argument is unchanged after interchanging the factors. Over the generic point of $X_1$ the base of the transformed system on $U_2$, away from the diagonal point, is finite. Indeed all components dominant over both factors off the diagonal were excluded, and the remaining dominant components are three-dimensional. A proper closed subset of any such component has dimension less than three and cannot dominate $X_1$. At the corresponding closed point over $\mathbf C(X_1)$, the local ring of the generic fibre equals the local ring of the total product at the generic point of the component, by localization. The residue extension is finite separable. After passage to the geometric generic fibre the maximal ideal extends to the maximal ideal at each point over it, and faithful flatness preserves the order. Above the diagonal point the blowup with subtraction of $mt$ times the exceptional divisor has no residual base by construction. The modifications of the factors are isomorphisms near that general point.

For large $q$, (2) makes every remaining order strictly smaller than $m$. On a smooth variety $\operatorname{lct}_z(I)\ge 1/\operatorname{ord}_z(I)$ for a proper nonzero ideal at $z$. One may use a member of least order and restrict to a general smooth curve transverse to its initial form, applying the restriction theorem for log canonical thresholds. It follows that the residual ideal with exponent $1/m$ is klt on the geometric generic fibre. A general member divided by $m$ has the same klt conclusion, by principalization and Bertini with $m>1$. This assertion concerns the system after taking out the specified diagonal and factor orders.

With $t=2+s$ as in [the product construction](product.md#adjoint-input), the canonical discrepancy of the point blowup is two, so the adjoint retains the term $-sE$ used in [adjoint.md](adjoint.md#the-factor-models).

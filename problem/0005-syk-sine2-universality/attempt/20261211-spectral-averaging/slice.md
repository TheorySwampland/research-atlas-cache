# Strict tests on slices of the zero determinant

This strengthens [the tests for a possible divergence](depressed.md). We use the strict form of Teissier's hyperplane inequality on an isolated slice. Reaching log canonical threshold one on a smaller slice already suffices to exclude a bad point.

Keep the bad pair $(x_0,u)$ in [the jet proof](finite-jet.md), chosen under the hypothesis of unbounded fixed-size central Poisson response. Set
$$
P(w)=\det H(x_0+w),\qquad s=\operatorname{codim}_{\mathbb C,0}\{P=0,\ \nabla P=0\}.
$$
Here $P(0)=0$ and $\nabla P(0)=0$. By [the collision calculation](collision.md) we have $s\ge4$. At a simple zero, $s$ is at least the codimension of the rank-one exceptional cone in [the improved transversality theorem](thinning.md). Indeed nearby singular points of the determinant still have one-dimensional kernel and their adjugates are rank-one witnesses. Thus at a simple zero $s>c$ if $N/2\ge11c+8$.

## The slice test

Let $F=P$ or its composition with a polynomial change of variables fixing zero with invertible differential there, and let $d=\deg F$. On **every** linear $b$-space $E$ through zero with $1\le b<s$ and nonzero restriction,
$$
\widetilde\alpha_0(F|_E)\le1-\frac1{1+(d-1)^s}<1.
\tag{1}
$$
Here $\widetilde\alpha$ is the local minimal exponent. In particular the log canonical threshold of the restriction is strictly below one. More generally in any analytic parametrization through zero of dimension $b<s$ with injective differential, every nonzero initial polynomial of the restriction of $P$ with strictly positive integer weights must have log canonical threshold strictly below one. Analytic units may be inserted. We use the complex threshold of a polynomial $G$ vanishing at zero, the supremum of $p$ for which $|G|^{-2p}$ is locally integrable in complex Lebesgue measure.

### Proof

By [the Bernstein–Sato argument](depressed.md), $\widetilde\alpha_0(P)\le1$. A larger value would give an $O(t)$ real volume estimate for the local determinant sublevel and hence for every eigenvalue sublevel, contradicting the choice of the bad pair. The exponent and local singular codimension are unchanged under the local analytic isomorphism giving $F$.

We use [Mustaţă–Popa, Theorem E(1)–(2)](https://arxiv.org/pdf/1807.01935#page=5). Restriction cannot increase the minimal exponent, and it is lower semicontinuous along a section in a smooth family of nonzero equations. By [Dirks–Mustaţă, Theorem 1.1](https://arxiv.org/pdf/2008.10345#page=2), if $G$ has an isolated hypersurface singularity at zero and $L$ is a smooth hyperplane through zero with nonzero restriction, then
$$
\widetilde\alpha_0(G)\ge\widetilde\alpha_0(G|_L)+\frac1{1+\theta_0(G)}.
$$
The [same paper's introduction](https://arxiv.org/pdf/2008.10345#page=1) defines $\theta$ by ratios of the orders of the Jacobian ideal and maximal ideal and recalls $\operatorname{lct}_0(G)=\min(1,\widetilde\alpha_0(G))$.

A general linear $s$-space through zero meets the singular locus locally only in zero by dimension and cuts the smooth part transversely away from zero by Bertini, applied successively to the linear systems through zero. Thus $G$ given by this restriction has an isolated hypersurface singularity. Its critical locus is isolated there as well, since $G$ is constant on any critical component through zero. The local Jacobian algebra has length at most $(d-1)^s$ by the isolated-intersection Bézout bound for the partial derivatives. Consequently the Jacobian ideal contains the maximal ideal to power $(d-1)^s$, giving $\theta_0(G)\le(d-1)^s$. As $\widetilde\alpha_0(G)\le1$, the strict inequality of Dirks–Mustaţă gives (1) on a general hyperplane of this space. Further restrictions cannot increase the exponent. General flags give a dense family of such $b$-spaces. Lower semicontinuity on the space of $b$-planes with nonzero restriction gives the same upper bound everywhere, since the gap in (1) is uniform for this $F$.

For the weighted claim adjoin fixed transverse linear coordinates to the analytic embedding to get a local analytic isomorphism on the full space. Truncate to a polynomial jet of ordinary degree at least the desired initial weight, preserving the invertible differential. On the coordinate subspace substitute $(t^{w_1}z_1,\ldots,t^{w_b}z_b)$ and divide by the lowest occurring power of $t$. At zero this gives the weighted initial polynomial. At $t\ne0$ the restrictions are equivalent by scaling. Lower semicontinuity again bounds the exponent at zero by the right side of (1) for this polynomial jet. A unit changes the initial polynomial by a nonzero factor only.

## First homogeneous part

Let $m=\operatorname{ord}_0 P$ and let $P_m$ be the first nonzero homogeneous part. If $m<s$, then
$$
\operatorname{codim}_{\mathbb C}\{\nabla P_m=0\}\le m-1 .
\tag{2}
$$
Otherwise a general $m$-dimensional section defines a smooth projective hypersurface by avoidance of the singular locus and Bertini. Its affine equation has threshold one by scaling on annuli. Every $p<1$ gives integrability on a fixed annulus by smoothness, and scaling by a dyadic factor $r$ costs $r^{2m(1-p)}$, summable. This contradicts the test. In particular any quadratic initial form at a bad point has rank one.

## Classification of cubic initial forms

If $m=3$ the cubic $F=P_3$ must satisfy one of two alternatives.

1. It depends on at most two linear coordinates.
2. It depends on exactly three linear coordinates and, up to a complex change of those coordinates and scaling, is
$$
x^2 z+y^3\qquad\text{or}\qquad x(xz+y^2).
\tag{3}
$$

The number of effective variables over $\mathbb R$ for a real form equals the number over $\mathbb C$, since it is the rank of the directional derivative map. In particular a simple bad zero with $p_2=0$, $p_3\ne0$ in [the jet notation](finite-jet.md) must have $p_3$ on this short list, and every singular point of the initial cubic has Hessian rank at most one.

Any three-variable restriction defining a plane cubic with at most ordinary nodes is forbidden. The two smooth branches at a node give transverse coordinates. Thus every $p<1$ gives integrability on a compact annulus on the affine space, and ordinary scaling gives the same assertion near zero. This includes three distinct nonconcurrent lines, a transverse line and conic, and smooth cubics.

Suppose first that $F$ is irreducible in its effective variables, of number $d\ge4$. By (2) there is a codimension-two projective component $Z$ of its singular locus. Every secant of $Z$ is contained in the cubic by counting two double zeros on a line. If $Z$ were nonlinear, choose a point $p$ of $Z$ which is not a vertex of $Z$. Such a point exists since a closed set containing every line through each pair of its points is linear. The join of $p$ and $Z$ has dimension $\dim Z+1$ and is contained in the cubic, so equals the cubic by irreducibility. Then the cubic is a cone with vertex $p$, contrary to working in effective coordinates. Thus $Z$ is linear, say $x=y=0$. The cubic lies in $(x,y)^2$,
$$
F=x^2 L+xy M+y^2 R .
$$
For $d\ge4$ the coefficients restricted to $Z$ span at least two independent linear forms. A general point of $Z$ gives a nondegenerate binary quadratic since the conic of degenerate binary quadratics contains no projective line. A general projective plane meets $Z$ transversely in such a point and has a node there. It has no other singularities. A singular point outside $Z$ would give a linear hypersurface in the cubic by joining it to $Z$, and extra tangencies away from the singular locus are excluded by Bertini. This contradicts the slice test.

For $F=LQ$ reducible with a linear factor $L$, if the quadratic $Q$ has rank at least two on $\ker L$, the restriction to a general projective plane cuts the line $L=0$ in distinct points. The plane conic is smooth or consists of two distinct lines, and the whole curve has only ordinary nodes. If that restricted rank is at most one, $F$ uses at most three coordinates, since $Q$ is a square or zero modulo $L$. In three effective variables the remaining reducible case is a smooth conic with its tangent line, giving the second form in (3). The remaining irreducible plane case has a cusp. In coordinates with its singular point at $[0:0:1]$ the quadratic tangent must be a double line, giving $x^2 z+G_3(x,y)$ with a nonzero $y^3$ coefficient. Translate $y$ by a multiple of $x$ to remove the $xy^2$ term and absorb terms divisible by $x^2$ into $z$. This proves the necessary classification.

## The next degree in the radical

Suppose $m=3$, let $W$ be the space of directions annihilating $F=P_3$ under differentiation, and put $G=P_4|_W$. The following additional requirements hold whenever $s\ge5$.

| Cubic in effective coordinates | Necessary condition on $G$ |
| --- | --- |
| Either form in (3) | $G=0$ |
| Binary with three distinct projective roots | Zero or a constant times a fourth power |
| Binary with a double and a simple root | Zero or divisible by a cube of a linear form |
| Cube of a linear form | Zero or $\operatorname{codim}_{W}\{\nabla G=0\}\le2$ |

To prove this, take all $a$ effective coordinates of $F$ and at most $4-a$ further directions in $W$. Give the first group weight four and the second weight three. The weight-twelve initial form is exactly $F+G$ with $G$ restricted to that second group. Indeed mixed quartic terms have larger weight and higher ordinary terms have weight at least fifteen. For nonzero restrictions of $G$ the two minimal exponents add by [Thom–Sebastiani, as stated in Mustaţă–Popa, Example 6.7](https://arxiv.org/pdf/1807.01935#page=28). Their sum must be strictly less than one.

In (3) the two thresholds are $5/6$ and $3/4$, respectively. For the lower bounds needed here, near the singular projective point the transverse equations are $x^2+y^3$ and, after completing the square, $x^2-y^4/4$. Dyadic weighted annuli with weights $(3,2)$ and $(2,1)$ give the bounds by smoothness off zero. Ordinary annuli for the full ternary cone give the same bounds at the vertex. The matching upper bounds follow by scaling near the projective point. A nonzero fourth power on a line contributes $1/4$, proving the first row. A binary homogeneous form of degree $n$ and largest root multiplicity $k$ has threshold $\min(2/n,1/k)$ by the same annular argument. This applies also to the general binary slice of $G$, whose largest root multiplicity is the largest irreducible factor multiplicity by transverse intersection. These estimates give the next two rows. In the last row a smooth projective plane quartic section of $G$ would give at least $3/4$ by ordinary annuli, in addition to $1/3$ from the cube. Such a section exists if the displayed codimension exceeds two. This proves the table.

## A rank-one quadratic initial form

In analytic splitting coordinates and up to units write $P=s_1^2+g(z)$ with $\operatorname{ord}g\ge3$. Two more consequences follow, including for multiple zeros whenever this splitting applies to the determinant.

* If $g$ starts in degree four, its quartic must be $L^3 M$ for linear forms, allowing $M$ proportional to $L$. For real coefficients these can be chosen real. Otherwise the general binary restriction of that quartic has no root of multiplicity at least three, and so has threshold $1/2$. In the three-variable slice with weights $(2,1,1)$ the initial polynomial is the sum of this binary quartic and $s_1^2$. Thom–Sebastiani gives exponent at least one, a contradiction.
* If the residual cubic is nonzero, it must be a pure cube by [the depressed-cubic argument](depressed.md). In its notation we can improve the necessary bounds to
$$
\boxed{\operatorname{ord}a\ge5,\qquad \operatorname{ord}b\ge7.}
\tag{4}
$$
To see this first use the bounds $4,6$ in that argument. Absorb the nonvanishing Weierstrass factor into the equation and the split coordinate by an analytic square root. If a degree-four coefficient $a_4$ or degree-six coefficient $b_6$ is nonzero, restrict the remaining parameters to a line on which at least one survives. In weights $(3,2,1)$ the initial form is
$$
s_1^2+x^3+A y^4 x+B y^6,\qquad (A,B)\ne(0,0).
$$
It has degree six and the weights sum to six. On $y\ne0$ use $s_1/y^3$ and $x/y^2$. The depressed cubic in the second coordinate cannot have a triple root, so only smooth points and ordinary nodes occur transversely. On $y=0$ all nonzero points of the hypersurface are smooth. Weighted annular integration gives threshold one, a contradiction. No generic discriminant assumption on $A,B$ was used.

These conditions are necessary. They neither classify the actual simple flat eigenstates at large size nor rule out all high multiplicities.

## Higher multiplicity of a factor in each depressed coefficient

There is another consequence of the slice test when $s\ge5$. Keep the rank-one splitting and the nonzero residual cubic. Choose the two axes to split and prepare first, with the undeformed $z$-coordinates a linear complement. The analytic changes of the two active variables may depend on $z$ and do not change these last coordinates. Then (4) can be supplemented by
$$
\begin{array}{c|c}
5\le\operatorname{ord} a\le8&
\text{the initial part of }a\text{ is divisible by }L^5\\
7\le\operatorname{ord} b\le12&
\text{the initial part of }b\text{ is divisible by }M^7
\end{array}
\tag{5}
$$
for some linear forms. With real coefficients these forms may be taken real. In the proof, $s$ denotes the singular codimension, and $s_1$ is the variable in the split square.

Indeed restrict $z$ to a general complex two-plane, keeping the two active variables. This is a four-dimensional linear section in the original variables. By (1) its threshold is strictly less than one, and the restricted polynomial in analytic coordinates is equivalent up to a unit to
$$
s_1^2+x^3+a(z)x+b(z).
$$
For $5/6<p<1$ the integral in complex $s_1$ of $|s_1^2+c|^{-2p}$ on the whole plane is $C_p |c|^{1-2p}$ when $c\ne0$, by rescaling. With $d=2p-1\in(2/3,1)$ and $R$ the largest modulus of the three roots, one also has for $R>0$
$$
\int_{\mathbb C}|x^3+a x+b|^{-d}\,d^2x\le C_p R^{2-3d}.
$$
After rescaling to $R=1$ the tail is integrable by $3d>2$. The three roots sum to zero, so at least one is a fixed positive distance from any given point. On a bounded disk use Cauchy–Schwarz on the other two factors, integrable uniformly since $2d<2$. This works even for a double root.

By the elementary symmetric expressions for $a,b$, the last upper bound is at most $C_p|a|^{-(3d-2)/2}$ or $C_p|b|^{-(3d-2)/3}$ where the corresponding coefficient is nonzero. Thus each nonzero restricted coefficient must itself have threshold strictly less than $1/4$ or $1/6$, respectively. Otherwise the original four-dimensional section would be integrable for every $p<1$ sufficiently close to one, contrary to (1).

For the coefficient with required threshold $<1/k$, $k=4$ or $6$, suppose its initial form has degree $n\le 2k$ and no factor of multiplicity above $k$. Its general binary initial section then has the same degree and all root multiplicities at most $k$. This gives threshold at least $1/k$ even including the analytic higher terms. For clarity, on complex dyadic annuli write the rescaled coefficient as its binary initial form plus an analytic family vanishing at scale zero. Near a zero on the unit annulus, its order along a transverse coordinate at scale zero is at most $k$. Weierstrass preparation, followed by Hölder on the at most $k$ root factors, gives uniform integrability on a neighborhood for each exponent below $1/k$. A finite cover and summation with scaling factor $r^{4-2np}$ for exponent $p<1/k$ prove the claim. This contradiction requires an irreducible factor of multiplicity at least $k+1$, necessarily linear by $n\le2k$. A nonreal such factor of a real form would need a distinct conjugate of the same multiplicity unless it can be scaled to a real form. This proves (5).

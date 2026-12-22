# Vanishing on a smooth curve near a tree of elliptic curves

This is a conditional approach to the [reduced problem](reduction.md). The geometric and local estimates below are new calculations for this attempt. They need independent review. The required upper bound on denominators of actual VOA sections is open.

There are two independent tests. The first uses a single smooth curve near a compact-type boundary. The [second](#a-stronger-dyadic-slope-from-ordinary-sphere-coefficients) uses only ordinary sphere coefficients with handle grades at most $N$. In that test, odd critical dimension forces denominator exponent at least $2g-5$ in genus $g$ at two, with [exact norm after projection](#exact-norm-after-the-pair-projection) and a [finite matrix test](#one-periodic-sequence-of-raw-grades-is-enough) producing one periodic sequence of raw grades. The [final example](#why-the-unprojected-test-cannot-settle-the-problem-by-itself) shows why bounding the individual terms universally would fail.

Let $c=24N$ with $N\equiv2\pmod4$ and $3\nmid N$. Write $Z_V=P(j)$ and $D=\dim V_N$. Use the Hodge-normalized vacuum sections $F_g$ of weight $w=12N$ with $F_1=\Delta^N P(j)$ and the separating boundary product. These are supplied over characteristic zero by [Carpi–Codogni, Theorem 1.1 and §7](https://arxiv.org/html/2605.26972v1#S7), in the normalization of [the cover calculation](sewing.md). The main observation uses smooth curves over number fields whose **characteristic-zero vacuum vanishes identically by symmetry**, while all positive-genus components of the stable reduction have $j=0$.

| $p$ | Smooth curve, taking the projective normalization | $g$ | Order of the deck action on $\lambda^w$ | Necessary local denominator exponent if $p\nmid D$ |
| --- | --- | --- | --- | --- |
| $2$ | $y^{32}=(x-1)^4/x$ | $14$ | $2$ | strictly greater than $1/8$ |
| $3$ | $y^9=x(x-1)^3$ | $3$ | $3$ | strictly greater than $1/3$ |
| $3$ | $y^9=x(x-1)$ | $4$ | $3$ | at least $2/3$ |

Here $\lambda$ is the Hodge determinant. A denominator exponent $b$ means that some coefficient has valuation at most $-b$, with $v(p)=1$. The [coefficient test](#a-local-coefficient-test) is more selective than the table. It tests a connected set of nodes, accounts for the individual smoothing valuations and gives restrictions on the exponents at its leaves. No positive Hermitian form, integral state space or descent of the VOA to a number field is required.

The genera fourteen and three respectively are the smallest possible for a stabilizer to act with order divisible by $p$ on this Hodge power, even allowing stable curves. The dyadic curve is tetragonal. Indeed $u=(x-1)/y^8$ gives $u^4=x$ and $y^8=(u^4-1)/u$. The map given by $y$ has degree four. It admits no map of degree three to the line, by the genus bound $(4-1)(3-1)=6$ on a birational image in the product of two lines. The degree-four map is primitive in the sense of having no intervening quadratic field. In fact any degree-two factor would induce a nontrivial permutation of a generic fiber commuting with the monodromy. In the presentation $y^{32}=(x-1)^4/x$ the place $y=\infty$ has ramification indices $1,3$, so such a permutation would have to preserve the unique unramified sheet, and an automorphism over the base fixing that sheet is trivial. A separate degree-two map would now give the genus bound three by the same product argument. Thus the dyadic point lies outside both smooth cover loci in [the two-cover model](sewing.md). The ternary points lie in genus three and on the hyperelliptic locus respectively, so both are covered by that model.

## The stabilizer calculation

For a smooth curve with a cyclic action of order $m$, let $a_i=d_i b_i$ be the local monodromies on its quotient, with $d_i=\gcd(m,a_i)$ and $e_i=m/d_i$. Take the generator to multiply a Kummer coordinate by $\zeta_m$. If its Hodge determinant is $\zeta_m^S$, then
\[
 12 S\equiv-\sum_i d_i b_i^{-1}\pmod m, \tag{1}
\]
where the inverses are taken modulo $e_i$. This extends the full-ramification formula of the [earlier stabilizer note](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-2/work/charged-cover-stabilizer.md).

Indeed, if the quotient has genus $g_0$, the $j$-th eigenmultiplicity on differentials for $0<j<m$ is $g_0-1+\sum_i\{-j a_i/m\}$. To see this, in the function field write $y^m=f$. The $-j$ eigensheaf on functions is given by $y^{-j}$ times the line bundle of the round-down of $-j\operatorname{div}(f)/m$. It has no global sections, so Riemann–Roch and duality give the formula. The term $g_0-1$ contributes zero to $12S$ modulo $m$. For a branch, abbreviate $(d_i,e_i,b_i)$ by $(d,e,b)$, and put $r_u=(-bu\bmod e)$ in $[0,e-1]$. Splitting $j=u+ve$ gives the contribution
\[
 d\frac{12}{e}\sum_{u=0}^{e-1}u r_u\equiv-d(b+b^{-1})\pmod m.
\]
The discarded term is $12\sum_{v=0}^{d-1}v\sum_u r_u=3d(d-1)e(e-1)$. The congruence follows by summing $(r_u+bu)^2\equiv0\bmod e^2$, using $\sum r_u^2=\sum u^2=e(e-1)(2e-1)/6$, and multiplying by $6/e$ before canceling $b$ modulo $e$. In particular the displayed quotient is integral since $b$ is prime to $e$. Summing and using $\sum a_i\equiv0$ proves (1).

At two the monodromies are $(-1,4,-3)$, and $-1+4-11=-8$ gives $12S\equiv8\bmod32$. At three the triples $(1,3,-4)$ and $(1,1,-2)$ each give $12S\equiv3\bmod9$. Hodge equivariance forces $F_g$ to vanish at the three points. Their genera follow by Riemann–Hurwitz.

For minimality it suffices to take $m$ a power of $p$, by passing to a subgroup. On a stable curve the determinant on graph differentials is a sign. On the other differentials, up to sign it is the product over component orbits of the determinants of the return automorphisms. Because $w$ is even, one smooth component must already detect $p$. Genus one contributes nothing, since the discriminant trivializes $\lambda^{12}$ there. At two each odd unit agrees with its inverse modulo eight, hence $12S\equiv0\bmod\gcd(m,8)$. Thus $m\ge32$. At three $m\ge9$ is necessary.

If the quotient has positive genus, the unramified case either gives genus one or $g\ge m+1$, and a branched cover needs at least two branches, giving $g\ge1+m(1-1/p)$. Over the line, at least two monodromies are units since they generate and sum to zero. These two fully ramified branches give
\[
 2g=\sum_{i\ge3}m(1-1/e_i).
\]
At two $g<14$ leaves only $m=32$ with one further branch having $e=2$ or $4$. Its monodromy is a multiple of eight, so the two odd monodromies $a,b$ have $a+b\equiv0\bmod8$. Then $a^{-1}+b^{-1}\equiv a+b\bmod16$ since $ab\equiv-1\bmod8$ and $a+b$ is divisible by eight. Also $d b_i^{-1}\equiv d b_i\bmod16$ on the third branch. Thus $12S\equiv0\bmod16$ and $12NS\equiv0\bmod32$. At three $m\ge9$ immediately gives $g\ge3$.

## The dyadic reduction

Here and below work over $\mathbb C_p$ with $v(p)=1$, using the corresponding normalization of metric lengths. We use [Baker–Payne–Rabinoff, §§4.18–4.23 and Theorem 5.15](https://arxiv.org/pdf/1404.0279#page=15). A valuation extending a Gauss point with positive-genus residual function field gives a vertex of every semistable skeleton. The total genus is the sum of residual genera plus the graph genus. Thus finding fourteen distinct genus-one vertices on this curve proves that its skeleton is a tree with only rational components besides those vertices. An edge at a node with local equation $ab=t$ has length $v(t)$.

We will use the following consequence of the slope formula. On a curve of compact type with a rational function $x$ having just one pole as a point, root the tree at this pole, adjoining paths to the zeros and pole of $x-d$ as necessary. Along paths away from the root, $v(x-d)$ is nondecreasing. Its slope on an edge is the number of zeros farther out, counted with multiplicity. Indeed, summing the slope formula on that side leaves the zeros and the cut edge. Consequently a connected piece of $v(x-d)>b$ with at most $l$ zeros containing only one positive-genus point $P$ contributes a segment of length at least
\[
 (v_P(x-d)-b)/l
\]
on the edge from $P$ towards the rest of the stable tree. To see this, a branch off the segment before $v(x-d)$ falls to $b$ could lead only to points of the same piece. Thus no other positive-genus vertex could lie on such a branch, and unmarked rational twigs disappear on stabilization. In particular $P$ is a leaf if there are other positive-genus vertices. We apply this to $x$, whose pole at infinity is unique because the exponent at infinity is odd.

### Three discs

Write $f(x)=(x-1)^4/x$. For $r=3,4,5$, set $m=2^r$, $h=m/4$, and $y_r=y^{32/m}$. Fix $\lambda=1+i$, so $\lambda^2=2(\lambda-1)$ and $v(\lambda)=1/2$. Take $d=-1/3+\delta$ solving
\[
 (3d+1)^2=2^r\lambda^2(3d^2+2d+1).
\]
Indeed $3d^2+2d+1=3\delta^2+2/3$, so $v(\delta)=(r+2)/2=:b_r$, and $v(d-1)=2$. Expand
\[
 \frac{f(d+T)}{f(d)}
 =1+A T+B T^2+C T^3+\frac{D_4 T^4}{1+T/d},
\]
where
\[
 A=\frac{3d+1}{d(d-1)},\quad
 B=\frac{3d^2+2d+1}{d^2(d-1)^2},\quad
 C=\frac4{(d-1)^3}-B/d,\quad
 D_4=\frac1{(d-1)^4}-C/d.
\]
Their valuations are $(r-2)/2,-3,-4,-8$. Thus $A^2=2^r\lambda^2 B$. Put $e=2^r\lambda/A$, so $v(e)=b_r+1/2$. The three open discs $v(x-d)>b_r$ are disjoint, since the distances of their centers from $-1/3$ have distinct valuations $b_r$.

Throughout this open disc $M=f(x)/f(d)-1$ has valuation greater than $r-1$. The series $G=(1+M)^{1/h}$ converges there, since $v(\binom{1/h}k)=-k(r-2)-v(k!)$. Hence the preimage in the degree-32 cover separates into $h$ disjoint pieces specified by
\[
 y_r^4=y_0^4 G,\qquad y_0^m=f(d).
\]
There are $h$ choices of $y_0^4$, each piece containing $32/h$ simple zeros of $x-d$.

### An elliptic component in each piece

At the Gauss point of $x=d+et$ write
\[
 H=(G-1)/4=t^2+\lambda t+2J.
\]
The series $J$ is integral there and $\bar J=c_0\bar t^4$ for some residue scalar $c_0$. Indeed the linear term in the binomial expansion for $H$ is $M/2^r$. The cubic correction in $M$ has valuation $(3r+1)/2>r+1$, the quartic one $2r-2\ge r+1$, with equality only for $r=3$. The quadratic binomial term in $G$ has valuation at least three and after division by eight reduces to a multiple of $\bar t^4$. Terms of index $k\ge3$ in $G$ have valuation at least $2k-v(k!)\ge4$.

Define
\[
 w_0=y_r/y_0,\quad u=(w_0^2-1)/2,\quad z=u-t,\quad
 s=(w_0-1-\lambda z)/2.
\]
Using $w_0^4=G$ gives the exact equations
\[
 u^2+u=H,\qquad
 z^2+z+(1-\lambda)t+2tz=2J,\qquad
 s^2+s+\lambda zs=t+\lambda(tz-J)-tz+J.
\]
For the last identity use $\lambda(2-\lambda)=2$. All these variables are integral by monicity. Suppressing bars, reduction gives
\[
 t=z^2+z,\qquad s^2+s=t+tz+c_0 t^4.
\]
The first equation has degree two over $k(t)$ by the simple pole of $t$. In the second, $c_0 t^4$ can be replaced by $c_0^{1/4}t$ by shifting $s$, leaving a polynomial of degree three in $z$. This gives a separable quadratic extension of $k(z)$ and a smooth elliptic cubic with $j=0$ (the affine derivative in $s$ is one and the point at infinity is smooth). Thus each piece on $y_r^m=f(x)$ has a point with residue degree four above the chosen Gauss point. The stated degree uses up the entire local quartic, so there is no further residual extension there.

For each remaining square root in passing to $y^{32}=f(x)$, the residual extension is purely inseparable of degree two. Indeed $w_0=1+\lambda Z$ with $\bar Z=\bar z$, a nonsquare because the function field is separable over $k(z)$. If $w_1^2=w_0$, write $w_1=1+\sqrt\lambda Z_1$. Then $Z_1^2+(2/\sqrt\lambda) Z_1=Z$ and $\bar Z_1^2=\bar Z$. This extension is the inverse Frobenius extension of the whole function field, since its degree over its squares is two. It again has genus one and $j=0$, and $\bar Z_1$ remains a nonsquare in the new field. The same argument iterates. Here the residue degree assertions can be read by extending the valuation to each factor over the completed Gauss field and using the elementary inequality that the sum of residue degrees is at most the extension degree.

We have obtained $2+4+8=14$ distinct elliptic vertices. The genus formula now gives compact type, and each of the disjoint pieces has exactly one positive-genus vertex. By the slope argument all are leaves. The incident edge of a leaf in the group of size $h$ has length at least
\[
 \boxed{\quad \frac{1/2}{32/h}=\frac h{64}.\quad} \tag{2}
\]
The deck action cycles the $h$ choices of $y_0^4$ transitively.

## The ternary reduction

### Genus three

For $y^9=x(x-1)^3$ put $u=y^3/(x-1)$. Then $u^3=x$ and $y^3=g(u)=u^4-u$. This function $u$ on the curve has a unique pole. Choose $a$ satisfying
\[
 (4a-1)^3=108a(a-1)^2,\qquad v(a-1)=1,\qquad v(4a-1)=5/3.
\]
Indeed under $q=4a-1$ the equation becomes $16q^3=27(q+1)(q-3)^2$ and the Newton polygon gives three roots of valuation $5/3$. Take the three cube roots $d$ of one such $a$. Their pairwise distances have valuation $1/2$, hence the discs $v(u-d)>1/2$ are disjoint. Set
\[
 A=\frac{4d^3-1}{g(d)},\quad B=\frac{6d^2}{g(d)},\quad
 C=\frac{4d}{g(d)},\quad \beta=A/3.
\]
Then $\beta^3=C$, $v(\beta)=-1/3$, $v(B)=0$. Consequently
\[
 \frac{g(d+T)}{g(d)(1+\beta T)^3}
 =1+\frac{(B-3\beta^2)T^2+T^4/g(d)}{(1+\beta T)^3}.
\]
At the Gauss point $T=et$ with $v(e)=3/4$, set $y=g(d)^{1/3}(1+\beta T)(1+\sqrt{-3}\,s)$. Subtract one and divide by $(\sqrt{-3})^3$. The monic equation reduces to $s^3-s=c_1 t^2$ with $c_1\ne0$. This is a degree-three extension by the pole order two, an elliptic curve of $j=0$. As at two, these three vertices exhaust the genus. The slope argument gives three leaves with incident edge lengths at least $(3/4-1/2)/3=1/12$. The stable tree therefore has a rational center and three elliptic leaves.

### Genus four

The other ternary curve is isomorphic over the algebraic closure to $w_0^2=1-u^9$ by completing the square. Work over an unramified extension of $\mathbb Q_3(\zeta_9)$, write $\pi=\zeta_9-1$, $v(\pi)=1/6$, and use a quadratic twist if needed to write
\[
 w_1^2=\prod_{j=0}^8(t-t_j),\qquad
 t=(u-1)/\pi,\quad t_j=(\zeta_9^j-1)/\pi .
\]
Twisting does not affect the geometric vanishing. The roots form three triples indexed by $j\bmod3$, with mutual distances inside each triple of valuation $1/3$. Separate them on the base by adjoining the tails $(t-t_i)/\pi^2$, one per triple. On the center, divide the right side after reduction by the square of the product of the three distinct linear factors. The resulting double cover is $w^2=t^3-t$. On each tail divide the left square by $\pi^6$ and take the residue. The three roots reduce to a translate and rescaling of $0,1,-1$ because $(\zeta_9^3-1)/\pi^3$ is a unit. Thus each tail again gives an elliptic curve of $j=0$. At a base node $ab=\pi^2$ with $a=t-t_i$, the right side is $a^3$ times a unit. After an étale square root of the unit, normalization gives $A^2=a,B^2=b,AB=\pi$. Away from nodes the simple branch points and the displayed smooth normalized charts give a smooth cover, since two is invertible. This supplies the stable model with three nodes of thickness $1/6$ over a field of ramification index six. In particular all formal deformation parameters vanishing at its special point can be chosen to have valuation at least $1/6$.

## A local coefficient test

The test uses only the completed local family of a single stable curve for each row. It is stated for any compatible characteristic-zero Hodge sections, in particular the actual VOA ones. Choose a valuation of the finite data extending $v(p)=1$. More explicitly, the finitely many characteristic-zero sections can be defined over a finitely generated field over $\overline{\mathbb Q}$ and embedded into $\mathbb C_p$ after choosing an embedding on the algebraic numbers. This uses finite-dimensionality and base change for global sections and the existence of finitely many algebraically independent elements in $\mathbb C_p$. Once in $\mathbb C_p$, their expansions in integral frames have coefficients bounded below in valuation. Indeed a basis over a number field extends after clearing denominators on a finite affine atlas of the proper stack, with agreement on overlaps by flatness. This only bounds denominators by an unspecified constant.

Take an integral formal plumbing of the stable reduction, with one parameter $q_e$ per edge, independent deformations of the pointed components and an integral Hodge frame. Use independent elliptic parameters $z_i$ at the elliptic components, with the following charts at the origin and coordinate $X/Y$ there.
\[
 \begin{array}{c|c|c}
 p & E_z & (X,Y,z)\mapsto(X',Y',z')\\ \hline
 2 & Y^2+zXY+Y=X^3 & (\alpha X,Y,\alpha^2 z),\quad\alpha^3=1\\
 3 & Y^2=X^3+zX^2-X & (\alpha^{-2}X,\alpha^{-3}Y,\alpha^2z),\quad\alpha^4=1
 \end{array}
\]
Choose $\alpha$ primitive. Both maps multiply the local parameter by $\alpha$. At every additional marking on an elliptic component take a translate of that parameter using the elliptic group law. The charts are versal in their one elliptic variable. In characteristic two changing Weierstrass coordinates infinitesimally cannot change the first coefficient $a_1$ from zero. In characteristic three it cannot change $a_2$ from zero at this short equation. Thus these are nonzero tangent directions on the smooth one-dimensional pointed elliptic stack. Use separate parameters for the extra markings. On each rational component use projective coordinates vanishing at the respective marks, obtained by fractional linear maps.

Such plumbing, with local equation $xy=q_e$, is given over integral rings to all orders by [Polishchuk, Propositions 3.3–3.4](https://arxiv.org/pdf/2110.04682#page=7). Apply it at the disjoint pairs of marks. This gives formal deformation coordinates after fixing the identification of the closed fiber. Indeed, the tangent exact sequence for deformations of a nodal curve has kernel the deformations of the marked normalization and quotient the direct sum of the node smoothing lines. This follows from local-to-global Ext for the cotangent sheaf, with local $\operatorname{Ext}^1$ of $xy=0$ given by its constant smoothing term, and no obstruction in degree two. The indicated construction is an isomorphism on this tangent space, hence a formal chart by smoothness. The given smooth curve is a specialization of these parameters with all valuations positive. In particular $v(q_e)$ is the length of the corresponding stable edge. For parameters specialized to zero, set that parameter identically zero in the test, or use cost $+\infty$ for its positive powers.

Write $F_g=\sum_M c_M M$ in this chart. Define the cost $L(M)$ as the sum over all parameters of their exponents times their specialization valuations. The node support consists of the edges with positive exponent in $M$.

**Claim.** If $p\nmid D$, some nonconstant monomial satisfies
\[
 v(c_M)+L(M)\le0. \tag{3}
\]
Moreover one can choose it with the following properties.

* Its node support is a nonempty connected subtree whose leaves are elliptic vertices.
* At each leaf $i$ of that subtree, let $m_i$ be the exponent of the incident edge and $k_i$ the exponent of $z_i$. Then
\[
 m_i\ge2,\qquad
 m_i+2k_i\equiv0\pmod{d_p},\quad d_2=3,\ d_3=4. \tag{4}
\]
* These properties can also be imposed in an unmarked plumbing restricted to the subtree in question, using just its own connected Hodge section. In this version the node support is the entire subtree.

To prove the claim, the constant term is a unit since the separating product on the special tree reduces to the product of the elliptic values $\Delta^N P(0)$ in unit frames. Here $P(0)\equiv D\bmod24$ by [the character calculation](reduction.md), and the entire boundary restriction with all nodes unsmoothed is integral by the elliptic formula. Yet the sum at the chosen smooth point is zero. Bounded denominators ensure convergence, proving (3).

Choose a support minimal by inclusion for which some coefficient satisfies (3), setting all other $q_e$ to zero. For this support take a monomial of minimum cost satisfying (3). Multiplication of the restricted expansion by any integral unit preserves this first violation, including the individual monomial, since every nonconstant term in the multiplier raises cost. If the support were disconnected, factorization into the unmarked sections of the connected pieces times an integral unit would give a violation on a proper support. More explicitly, all proper-support restrictions are a unit constant plus terms of strictly positive weighted valuation. Isolating any one connected piece by setting the other smoothing variables to zero just multiplies its section by integral units, from the elliptic and rational factors and the change of frame. This proves connectedness and permits working on this single piece after forgetting all external markings. Sections of genus zero and one here mean the constant one and the elliptic formula, pulled back along stabilization. A rational leaf can be discarded without changing the unmarked family, up to frame. Indeed with a projective coordinate $y$ on that leaf, $x=q_e/y$ gives the original disc on the adjacent curve after the rational tail is contracted. This also follows by gluing the complement of $y=0$ via its affine coordinate $1/y$ and blowing down the exceptional component. A rational leaf would therefore contradict minimality.

For an elliptic leaf the tame coordinate map in the table changes only $z_i$ and $q_e$, multiplying them by $\alpha^2$ and $\alpha$ respectively. The two resulting unmarked plumbings are isomorphic by this map on the leaf and the identity elsewhere. The ratio of their Hodge frames is an integral unit, with constant term a root whose $w$-th power is one. Equivariance and minimum cost therefore force $\alpha^{m_i+2k_i}=1$ since a nontrivial tame root differs from one by a unit. At three this already excludes $m_i=1$.

At two one must also use inversion at the elliptic leaf. We give the first-order argument because choosing a coordinate linearizing inversion integrally at two is unjustified. Put $q=q_e$ and work modulo $q^2$, allowing all other formal parameters. Write inversion on the leaf in the form $y'=-y+a y^2+\cdots$ with $a$ integral. It identifies the family at $q$ with the family at $-q$ after shifting the attaching mark on the other component by a first-order displacement. In fact take
\[
 x'=x\,(-y/y'),\qquad x'y'=-q .
\]
On the punctured $x$-side this is $x'=x+a q$ modulo $q^2$, precisely the change of parameter moving the marked section, keeping the rest of the curve fixed. On the leaf it is ordinary inversion. These charts give the claimed isomorphism, as in the formal gluing construction. The shifted mark can use this new coordinate itself. In the family with a free marked displacement choose its Hodge frame at $q=0$ independently of the displaced mark, using the product identification, and extend the frame to first order. At $q=0$ the value of the section is independent of the displacement by factorization, so the substitution of a displacement proportional to $q$ makes no change to the scalar expansion through first order. Write that expansion at the original marking as $A+qB$. The frame ratio of the isomorphism has the form $-(1+q b)$, with $b$ integral, since inversion acts on the elliptic differential by $-1$. Therefore
\[
 A+qB=(1+w q b)(A-qB),\qquad B=(w/2)bA.
\]
The multiplier $w/2$ is integral. Every term in $qB$ has strictly positive weighted valuation because $A$ comes from the proper support $q=0$. This excludes $m_i=1$ also at two. The argument remains valid after an integral change of frame. This proves the claim.

For the dyadic curve the stable tree has fourteen leaves and only rational interior vertices. Each nontrivial subtree as in the claim has at least two distinct leaf edges. Equations (2) and (4) give cost strictly greater than $2(1/32+1/32)=1/8$, since equality would require both leaf exponents to be two without any elliptic deformation factor, forbidden by (4). For the ternary genus-three star, the bound from two leaf edges is $2(1/12+1/12)=1/3$, with strict inequality because equality would require $m_i=2,k_i=0$ at both leaves, contrary to (4). For the genus-four tree all four vertices are elliptic. A single-edge support requires either $m\ge4$, or $m=2$ and a positive elliptic parameter exponent at both ends. The cost is at least $4/6$. A larger connected support has at least two distinct leaf edges, also giving cost at least $4/6$.

## Scope of the fixed-curve test

The required new input is that all terms selected by (3)–(4) have strictly positive weighted valuation for actual VOA sections. It would suffice to establish this for one witness per prime, using only the [restricted tensor products](reduction.md). The proof requires no estimates on coefficients with other supports. At the level of unmarked plumbing, coefficients are affected by the Hodge frame. The first violation test above avoids any assumption that an analytic frame coming from VOA sewing is already integral in those coordinates. Actual sewing pairs the two insertions at each node by the inverse invariant form. Integral mode operations alone therefore give no immediate upper bound on these coefficients. Stronger full Fourier integrality already fails in genus two, as documented in [the previous calculation](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/genus-two-selected-integrality.md). The geometric lower bound does not establish the missing upper bound or the proposed divisibility.

## A stronger dyadic slope from ordinary sphere coefficients

There is a different test using only ordinary sphere functions with **all handle grades at most $N$**. It keeps every translated-state correction and gives dyadic slope two per genus. It uses all genera, unlike the preceding fixed curves. In this section allow arbitrary $N\ge1$.

For $g\ge2$ and $1\le j_i\le N$, let
\[
 R_{\mathbf j}(\mathbf x,\boldsymbol\delta)
 =\left(\mathbf1,\prod_{i=1}^g\gamma_{j_i}(x_i+\delta_i,x_i)\mathbf1\right)
\]
be the raw rational coefficients in [Carpi–Codogni, Definitions 3.1–3.2](https://arxiv.org/html/2605.26972v1#S3). Here $\gamma_j(a,b)=\sum_iY(u_i,a)Y(u^i,b)$ for dual bases of $V_j$ with the normalized invariant form $B$. Use the Gauss norm of rational functions in the indicated independent variables, at any extension of $|p|=p^{-1}$. Write $M_{g,p}=\max_{\mathbf j}\|R_{\mathbf j}\|_p$. This refers to the ordinary unnormalized sphere formula. No assumption of an integral comparison between this formula and a geometric Hodge frame is made.

**Proposition.** For $m\ge2$, an integral linear combination of Laurent coefficients of these finitely many functions is exactly
\[
 2N(m^3-m)m^{g-2}(D/12)^g. \tag{5}
\]
Consequently, taking $m=5$,
\[
 \log_2 M_{g,2}\ge (2-v_2(D))g-4-v_2(N),\qquad
 \log_3 M_{g,3}\ge (1-v_3(D))g-1-v_3(N). \tag{6}
\]
In particular an odd $D$ at the reduced parameters forces $\log_2 M_{g,2}\ge2g-5$. A bound $\liminf_{g\to\infty}g^{-1}\log_2 M_{g,2}<2$, just on the indicated grade box, would prove parity there. At three the analogous threshold is one. The numbers in (5) themselves have the exact indicated slopes. We do not assert these are the largest slopes of the full box.

### Eliminating the positive Möbius modes

Set $T=L_{-1}$, $E=L_1$, $H=L_0$ and
\[
 C_j=\sum_i(u_i)_{2j-3}u^i,\qquad
 B(\tau_n,a)=\operatorname{Tr}_{V_n}a_1\quad(a\in V_2).
\]
For all grades, including noncritical ones,
\[
 \boxed{\displaystyle
 \sum_{n\ge0}\tau_n\mu^n=
 \frac{(1+\mu)^2}{(1-\mu)^2}
 \sum_{j\ge1}\left(\frac{-\mu}{(1+\mu)^2}\right)^j C_j .} \tag{7}
\]
In particular $\tau_2=C_2-2C_1$, in agreement with the [full-grade trace computation](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/full-grade-trace-casimir.md). Equation (7) gives a triangular integral conversion in both directions.

Here is a formal proof. For a tensor $a\otimes b$ of states take the weight-two part of $Y(a,1)b$, interpreted grade by grade. Apply this operation to
\[
 (e^E\otimes(-1)^H e^E)\sum_{n\ge0}\mu^n\operatorname{coev}(V_n).
\]
Its $\mu^n$ coefficient is $\tau_n$. Indeed skew symmetry gives $a_1 u_i=\sum_{j\ge0}(-1)^j(T^j/j!)(u_i)_{j+1}a$ for $a\in V_2$. Move the divided translation to the other entry of the form and use
\[
 ((u_i)_{j+1})^*=(-1)^n\sum_{k\ge0}(E^k u_i/k!)_{2n-j-k-3}.
\]
This is exactly the displayed operation after taking the trace.

Identify $a\otimes b$ with the matrix $x\mapsto aB(b,x)$. The preceding tensor then has matrix
\[
 e^E\mu^H e^T(-1)^H
 =e^{sT}Q^H e^{-sE},\qquad
 s=\frac\mu{1-\mu},\quad Q=\frac{-\mu}{(1-\mu)^2}.
\]
For example, the Gauss identity $e^E e^{\mu T}=e^{sT}(1-\mu)^{-2H} e^{E/(1-\mu)}$ follows by differentiating with respect to $\mu$ using $[E,T]=2H$, $[H,T]=T$, $[H,E]=-E$ and comparing constant terms. Multiply on the right by $(-\mu)^H$. All operations on the resulting tensor are finite in each power of $\mu$.

Thus the tensor also equals $\sum_j Q^j(e^{sT}\otimes e^{-sT})\operatorname{coev}(V_j)$. Translation covariance gives
\[
 Y(e^{sT}u_i,1)e^{-sT}u^i=e^{-sT}Y(u_i,1+2s)u^i.
\]
In the sum over the dual bases the weight-one part of $Y(u_i,z)u^i$ vanishes by skew symmetry, since its exponent $1-2j$ is odd and the translation of the vacuum vanishes. The weight-zero part produces no translated contributions either. Consequently the weight-two projection is $(1+2s)^{2-2j}C_j$. Substitution proves (7).

### The extraction

At the critical grade $\tau_N=(D/12)\omega$. Indeed the zero-mode trace of a weight-two primary is a weakly holomorphic weight-two modular form at level one by [Zhu modularity](https://arxiv.org/abs/q-alg/9703016), so its constant term vanishes. A translated current has zero trace by skew-adjointness of the current zero mode. Together these account for the complement of $\omega$ in $V_2$, since $L_1V_1=0$, $L_1T|_{V_1}=2$ and $L_2\omega=12N\mathbf1$. Finally $\operatorname{Tr}_{V_N} L_0=ND$.

Extract $\prod_i\delta_i^{2-2j_i}$ from $R_{\mathbf j}$ at fixed distinct $x_i$. By ordinary VOA associativity at each disjoint pair the result is the sphere function of the $C_{j_i}$ at $x_i$. Apply (7) separately in each variable, taking degree $N$ in each auxiliary parameter. This gives the sphere function of $g$ copies of $(D/12)\omega$. Expand with $|x_1|>\cdots>|x_g|$ and take the powers $-m-2,-2,\ldots,-2,m-2$. The result is
\[
 (D/12)^g B(\mathbf1,L_m L_0^{g-2}L_{-m}\mathbf1),
\]
which is (5) by the Virasoro commutator. All extractions are Gauss-norm nonincreasing. The initial denominators are products of differences of distinct marked variables, whose leading coefficients in the collision and ordered expansions are units or monomials times units after the corresponding earlier expansions. Explicitly, clear all poles by a product of differences of Gauss norm one, expand its reciprocal by integral binomial series first in the displacements and then in the ordered $x_i$, and multiply back. Equation (7) introduces only rational integers. This proves (6).

This construction retains a single connected sphere correlation. Multiplying unrelated fixed-genus denominator examples by separating factorization would not identify the exact scalar (5). What is still needed is an upper bound on the selected contractions for eligible VOAs. General integrality or even a uniform linear bound over all charges for arbitrary full coefficients cannot be inferred from the argument.

### Exact norm after the pair projection

Let $\mathscr A_g$ denote the rational function of $x_1,\ldots,x_g$ immediately after the $g$ applications of (7), before the last Laurent extraction. Its Gauss norms have the following exact values:
\[
 \begin{aligned}
 \log_2\|\mathscr A_g\|_2
 &=g(2-v_2(D))-v_2(N)-\min(g,4),\\
 \log_3\|\mathscr A_g\|_3
 &=g(1-v_3(D))-v_3(N)-1.
 \end{aligned} \tag{8}
\]
For $D=0$ read the logarithms as $-\infty$. In particular the projected dyadic growth criterion at reduced parameters is an equivalence.

It suffices to find the common factors of all Laurent coefficients of the vacuum $g$-point function of $\omega$. Indeed its poles have order at most four on pairwise diagonals, so multiplying by $\prod_{i<j}(x_i-x_j)^4$ produces a polynomial of Gauss norm equal to that of the function. Bounds for the ordered Laurent coefficients transfer to that polynomial by multiplication, and bounds in the opposite direction were proved above.

Each Laurent coefficient is a vacuum Virasoro word. Commute nonnegative modes to the right using
\[
 [L_i,L_j]=(i-j)L_{i+j}+\mathbf1_{i+j=0}\,2N(i^3-i).
\]
Every surviving scalar term is a product of commutator factors and at least one central term, because uncontracted negative modes cannot give the vacuum. At three every central term contributes $1+v_3(N)$ or more. At two it contributes at least $2+v_2(N)$, so two central terms already suffice for the asserted bound. With just one central term the other $g-2$ brackets form two binary trees terminating at opposite indices $m,-m$. If $m$ is odd the central factor alone has valuation at least $4+v_2(N)$. If all original indices are even, each ordinary bracket contributes at least one extra factor of two.

In the remaining case $m$ is even and there are odd indices. Following an odd index towards its even terminal index requires an odd–odd merger. This supplies an extra factor of two, sufficient when $4\mid m$. For $m\equiv2\bmod4$, two such mergers suffice. If there is only one, all subsequent brackets on its route to the terminal index are even–even. If none follow it, the two odd indices at that merger sum to $2\bmod4$, hence their difference is divisible by four. This proves the upper norm bound. Equality at two follows from (5) with $m=2$ for $g=2,3$ and $m=5$ for $g\ge4$. At three $m=5$ works for every $g$.

Equation (8) determines a prescribed linear projection of the ordinary sphere functions. It places no upper bound on their unprojected norms.

### One periodic sequence of raw grades is enough

There is also a finite set of matrix tests implying the desired parity. This gives a repetition statement for the raw, unprojected sphere functions. In (7) write $\tau_N=\sum_{j=1}^N b_j C_j$, where $b_j\in\mathbb Z$ and $b_N=(-1)^N$. For a word $U=(j_1,\ldots,j_l)$ put
\[
 A_j=(C_j)_1|_{V_5},\quad A_U=A_{j_1}\cdots A_{j_l},\quad
 b_U=\prod_i b_{j_i}.
\]
Omit labels with $b_j=0$. Let $v=L_{-5}\mathbf1$ and $\ell(x)=B(v,x)$. On $V_5$ take
\[
 Q=\operatorname{span}\{A_Uv\}_U\big/\{x\text{ in this span}:\ell(A_Ux)=0\ \text{for every }U\}.
\]
The empty word is allowed. Both spaces are invariant under all $A_j$ and $d=\dim Q$ is between one and $\dim V_5$, since $\ell(v)=240N$. The same evaluations of words result on the quotient.

**Proposition.** For each $p=2,3$ and $D\ne0$ there is a nonempty primitive word $W$ of length $r\le d$ for which
\[
 \rho_p(A_W|_Q)\ \ge\ |5D/12|_p^r/|b_W|_p, \tag{9}
\]
where $\rho_p$ is maximum eigenvalue norm. There are fixed end words $I,J$ of lengths at most $d$ each such that
\[
 \limsup_{k\to\infty}\ \|R_{I W^k J}\|_p^{1/(|I|+kr+|J|)}
 \ \ge\ |5D/12|_p\,|b_W|_p^{-1/r}. \tag{10}
\]
Every handle grade lies in $[1,N]$. In particular at two a parity counterexample forces growth at least $4$ per handle along one fixed periodic pattern. A sufficient finite test for an individual VOA is to rule out $\rho_2(b_W A_W|_Q)\ge 4^r$ for such words. Unrelated large matrix denominators are possible.

Work in a valued field containing the finite data. The identity $\sum b_j A_j=(5D/12)I$ holds on $V_5$. Use the determinant product
\[
 \det(1-t\textstyle\sum b_j A_j|_Q)
 =\prod_{[W]}\det(1-t^{|W|}b_W A_W|_Q)
\]
over primitive cyclic words, meaning nonempty words up to cyclic rotation which are not proper powers. This identity follows directly by taking formal logarithms. In the trace of the $n$-th power of the sum, the $k$-fold repeats of a primitive cyclic word of length $r$, $kr=n$, contribute $r$ equal traces, converting the factor $1/n$ to $1/k$. The coefficient of degree $d$ in the left side has norm $|5D/12|_p^d$. If (9) failed for every $r\le d$, every nonconstant coefficient of degree $a\le d$ on the right, in each factor, would have norm strictly below $|5D/12|_p^a$ by the elementary symmetric functions of the eigenvalues. This contradicts the product formula.

Words of length at most $d-1$ applied to $v$ span $Q$, since the successive spans grow until they stabilize. The same holds for $\ell A_U$ in the dual by the definition of the quotient. Thus for some $U,V$ of lengths at most $d-1$,
\[
 \limsup_{k\to\infty}
 |\ell(A_U A_W^k A_V v)|_p^{1/k}=\rho_p(A_W|_Q).
\]
Indeed these finitely many evaluations control the matrix norm up to a constant, and the limit for that norm follows by triangularizing over an algebraic closure or by Jordan form.

Use the sphere extraction with labels $U W^k V$ at the interior points, extracting $C_j$ at each by its pair collision. Add one pair at each end and use (7) at just those two pairs to insert $\tau_N$. Taking powers $-7$ and $3$ at the ends and $-2$ in between gives precisely
\[
 (D/12)^2\ell(A_U A_W^k A_V v).
\]
The norm of this number is bounded by the maximum of the raw norms over the finitely many endpoint labels. Some fixed choice attains the required limsup along a subsequence. Appending these labels to the two end words proves (10). This uses no comparison of integral models at the different genera.

### Why the unprojected test cannot settle the problem by itself

Already if $V_2=\mathbb C\omega$, one has $V_1=0$ since $T$ is injective there and $L_1 T|_{V_1}=2$. Then $C_2=\omega/(6N)$ by $B(\omega,\omega)=12N$. In the normalization of (7),
\[
 b_2=[\mu^N]\frac{\mu^2}{(1-\mu^2)^2}=N/2\qquad(N\text{ even}).
\]
Thus $b_2 A_2=(5/12)I$ reaches the dyadic threshold in (9) for any even $N$ independently of $D$. This is a conditional calculation on the weight-two space.

There are also actual examples with arbitrarily large slopes at either prime, even with the reduced parameters. Use the charge-24 VOA $A$ with current algebra $(A_{1,4})^{12}$ and the prime-cycle constructions $B_p$ in [the reduction](reduction.md). Given $a\ge1$ take $N=2\cdot 7^r>p^a$ and
\[
 V=B_p^a(A)\otimes A^{\otimes(N-p^a)},
\]
where the superscript on $B_p$ denotes iteration. The parameter is $N$ and $12\mid D$ by the remaining factor of $A$ and the constant-term product congruence. At each step every nontrivial twisted sector has minimum weight greater than one by the indicated cyclic formula. Hence the currents are exactly the diagonal currents, with level multiplied by $p$. The first tensor factor has $(A_{1,k})^{12}$, $k=4p^a$, and the remaining currents have level four.

Write $f$ for the sum of the Sugawara vectors of the level-$k$ ideals and $f'$ for the corresponding level-four sum. By the [Sugawara formula, Example 1.4](https://arxiv.org/pdf/math-ph/0302015#page=7),
\[
 C_1=-\frac{2(k+2)}{k} f-3 f',
 \qquad c_f=\frac{36k}{k+2},\qquad c_{f'}=24(N-p^a).
\]
The minus sign occurs because $B$ on currents is minus the current form. The current modes are weight-one primary for the ambient stress tensor and for their own Sugawara sum, so the difference $\omega-f-f'$ commutes with all currents and both Sugawara tensors. The three summands therefore give commuting stress tensors. In particular $v=L_{-5}\mathbf1$ splits into their three mutually orthogonal descendants. On the $f$ and $f'$ descendants $A_1$ acts by $-10(k+2)/k$ and $-15$, respectively, and on the remaining descendant by zero. For $l\ge1$ this gives
\[
 \ell(A_1^l v)
 =10c_f\left(-10(k+2)/k\right)^l+10 c_{f'}(-15)^l .
\]
The first eigenvalue has $p$-adic norm $p^a$, while the second has norm at most one. The nonzero first term proves that the eigenvalue is detected on $Q$. As $b_1=-N$, even the weighted radius $\rho_p(b_1 A_1|_Q)$ equals $p^{a-v_p(N)}$. Using the two endpoint insertions from (10) gives unweighted raw growth at least $p^a$ per handle along a sequence whose interior labels are all one. Thus neither the unprojected grade-box bound nor the termwise matrix bound holds universally. The exact projected norm in (8) retains cancellations that these bounds lose.

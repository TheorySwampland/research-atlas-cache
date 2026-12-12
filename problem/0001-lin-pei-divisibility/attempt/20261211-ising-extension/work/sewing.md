# A compatible system on two cover loci in every genus

**Status.** The Lin–Pei proposition remains open in this branch. The result below concerns necessary geometric tests on two proper loci. All arguments about the explicit families are new calculations for this attempt and await independent review.

**Main findings.** Equations (5) and (14) force linear denominator growth for actual vacuum sections under hypothetical failure at three and under odd critical dimension at two, respectively. For the latter, the [transposition reduction](reduction.md) allows testing only parameters \(2\bmod4\). Equations (1) and (20) realize the violating series \((j-47)^n\) on the double and cyclic triple covers of rational curves in every genus, with equal Hodge values over every shared stable curve. The construction includes all curves through genus three and permits arbitrary clutching of the indicated components. The final descent statement uses a finite subintegral modification. Thus the restricted factorization identities, even together, leave room for the wrong congruence.

Let \(P\in\mathbb Z[X]\) be any monic polynomial of degree \(n\ge1\). On the stack of admissible double covers of stable rational curves branched at \(2g+2\) points over \(\mathbb C\), there exist Hodge sections of weight \(12n\) in every genus with the following properties.

* In genus one the section is \(\Delta^nP(j)\).
* Restricting to any boundary divisor gives the product of the sections on the two component covers in the canonical Hodge determinant frame, with a residue frame for the graph cycle when there are two nodes over the base node. In particular, collision of just two branches gives the section in genus \(g-1\).
* In the monic branch equation and differential frame below, the coefficients are rational with denominator dividing \(2^{8ng}3^{n(g-1)}\) for \(g\ge1\). If \(3\nmid P(0)\), the exact power of three needed is \(3^{n(g-1)}\).

For example \(P(X)=(X-47)^n\) passes this test. The series \((j-47)^n\) has nonnegative integral coefficients, a single leading term \(q^{-n}\), and constant coefficient prime to six. Indeed, positivity follows from \(j=E_4^3/\Delta\) and \([q^0]j=744\). For \(p=2,3\), one has \(j\in q^{-1}\mathbb F_p[[q^p]]\) after reduction, by the Fourier formula for \(E_4\) and the product for \(\Delta\). Thus \(\operatorname{CT}(j^r)=0\bmod p\) if \(p\nmid r\), and Frobenius gives the same conclusion for all \(r>0\). This proves the claim and violates the desired divisor whenever \(12\nmid n\).

For the geometric motivation, [Carpi–Codogni, Theorem 1.1 and §10](https://arxiv.org/html/2605.26972v1#S10) give genuine vacuum sections and boundary identities on the full moduli of stable curves. We use the algebraic Hodge convention in which the multiplicative differential \(dz/z\) has residue one. If the normalized analytic periods are taken to be one, changing the frame by \(2\pi i\) on each differential changes the scalar normalization by the corresponding constant to the power of the genus. Fixing the constant by the elliptic \(q\)-expansion and taking its \(g\)-th power in genus \(g\) makes the separating products and the unit-residue nonseparating identification compatible. This is the vacuum normalization at the completely nonseparating boundary of [Definition 7.2](https://arxiv.org/html/2605.26972v1#S7).

We work directly on the smooth proper stacks of pointed admissible cyclic covers in characteristic zero, using stabilization after forgetting the markings. See [Schmitt–van Zelm, Theorem 3.7](https://arxiv.org/pdf/1808.05817#page=25) and, for double covers, [Edidin–Hu, §2.1](https://arxiv.org/pdf/2103.11259#page=3). The denominator statements concern the displayed branch coordinates. They give no upper bound in arbitrary integral coordinates on the moduli of curves.

## The polynomial

Write \(N=2g+2=2m\), \(x_{ij}=x_i-x_j\) and \(A=\prod_{i<j}x_{ij}\). For a perfect matching \(M\) on \(\{1,\dots,N\}\), set
\[
 b(M)=\operatorname{sgn}(M)\prod_{(i,j)\in M,\ i<j}x_{ij}^{-1},
\]
with the sign of its Pfaffian term. Let \(c(M_1,M_2,M_3)\) count connected components of the multigraph of three matchings. With a variable \(u\) define
\[
 H_g(u;x)=A^3\sum_{M_1,M_2,M_3}
 u^{m-c(M_1,M_2,M_3)} b(M_1)b(M_2)b(M_3).
 \tag{1}
\]
All denominators in \(x\) cancel term by term. The polynomial is symmetric because reordering the labels changes the sign of the Pfaffian expansion and of the Vandermonde in tandem. Its degree in \(u\) is at most \(g\), and \(H_0=1\). Substituting \(u=1/d\) for a positive integer \(d\) amounts to coloring each connected component independently with \(d\) choices and dividing by \(d^m\). This coloring is only a combinatorial interpretation.

On the curve \(y^2=\prod_i(x-x_i)\) take
\[
 e_g=\bigwedge_{r=0}^{g-1}x^r\,dx/y.
\]
Then \(H_g e_g^{12}\) is independent of the coordinate on the base line. In fact, under \(x'=(a x+b)/(c x+d)\) write \(D=ad-bc\) and \(B=\prod_i(c x_i+d)\). Each difference changes by \(D/((c x_i+d)(c x_j+d))\). Hence \(H_g\) changes by \(D^{6g(g+1)}B^{-6g}\). Taking \(y'=D^{g+1}y/((c x+d)^{g+1}\sqrt B)\), the differential matrix is the degree-\((g-1)\) symmetric power of the base change times \(\sqrt B D^{-g}\), up to choices of basis order. Its determinant changes the frame by \(\pm B^{g/2}D^{-g(g+1)/2}\), giving cancellation. A branch at infinity is evaluated by the homogeneous leading term in that variable, of degree \(6g\). This agrees with replacing the monic equation by one of degree \(2g+1\), since the omitted factor scales \(y\) by the square root of minus the diverging branch value.

## Boundary calculation

Let the first \(k\) branches be \(t z_i\) and the others \(v_j\), with the two lists individually distinct and the \(v_j\) nonzero. Write \(C=\prod_j(-v_j)\). Passing if necessary to a square root of \(t\), the two component coordinates are \(z=x/t\) on the left and \(x\) on the right.

For \(k=2a+1\), \(g=a+b\), there is a branch at infinity on the left and an additional branch at zero on the right. Every matching has at least one crossing edge, and the lowest possible power of \(t\) occurs with one in each matching. On that term, collapsing the complement to a final point at infinity on the left and the cluster to an initial point at zero on the right gives an independent pair of triples of matchings. The two new marked vertices each belong to a distinguished component. Removing such a vertex leaves its component connected. Indeed, every cut separating a component after removal uses a positive number of edges to the removed vertex. Each matching has the same parity of cut size, and each has only one edge at the vertex. Thus a nonempty such cut uses all three edges. Rejoining the triples therefore gives \(c=c_L+c_R-1\). Since \(m=m_L+m_R-1\), the power of \(u\) is additive. The matching signs multiply, as is seen by counting interlaced pairs of edges. The crossing edge has exactly the right-hand denominator \(-v_j\), with the left denominator absorbed by the infinity convention together with the Vandermonde. This gives
\[
 H_g=t^{6a^2} C^{6a}
 \big(H_a(u;z,\infty)H_b(u;0,v)+O(t)\big).
 \tag{2}
\]
Indeed, the power of \(t\) is \(3\binom{2a+1}{2}-3a\), and the cross Vandermonde contributes \(C^{3(2a+1)}\), of which \(C^3\) belongs to the right polynomial.

For \(k=2a+2\), \(g=a+b+1\), the nodes are unramified. Each matching of lowest order has no crossing edge. Both component numbers and half-sizes add, giving
\[
 H_g=t^{6a(a+1)} C^{6(a+1)}
 \big(H_a(u;z)H_b(u;v)+O(t)\big).
 \tag{3}
\]
The exponent here is \(3\binom{2a+2}{2}-3(a+1)\). The case \(a=0\) includes the ordinary nonseparating degeneration.

For clarity, these scalar factors cancel in the Hodge line itself. On the left the \(r\)-th differential has leading factor \(t^{r+1-k/2} C^{-1/2}\) times \(z^r dz/y_L\), where \(y_L^2=\prod_i(z-z_i)\). For \(0\le r<a\), remove these factors to obtain the left basis, vanishing on the right. On the right the limiting basis starts with \(r=a\) in the odd case, with \(y_R=y/x^a\), and with \(r=a+1\) in the even case, with \(y_R=y/x^{a+1}\). In the even case the intervening \(r=a\) differential is \(dx/(x y_R)\) on the right, with residues \(\pm C^{-1/2}\) at the two points above zero. Its opposite residues on the left give the additional graph differential. These rescaled forms extend as dualizing differentials. In a nodal model the dualizing sheaf has generator \(ds/s=-ds'/s'\) across a neck \(ss'=\text{base parameter}\), and the component limits just described have at most the indicated simple poles with opposite residues. Equivalently the rescaled forms have nonnegative vertical orders on each component and no horizontal poles, hence extend on the normal total space. Their limits form a basis. Consequently \(e_g^{12}\) carries the reciprocal of the factors in (2) and (3) in the product frame with unit residue in the even case. The sign of the chosen residue disappears in weight twelve. Stabilizing a rational component with two nodes preserves the residue identification.

This checks regularity and both factorization identities along every divisorial boundary. The smooth stack admits no extra poles in higher codimension, and further restrictions follow by iterating the identities. The equations are polynomial in \(u\).

## Elliptic value and interpolation

On \(0,x,1,\infty\) put \(A_1=1/x\), \(A_2=-1\), \(A_3=1/(1-x)\). Three identical matchings contribute \(\sum A_i^3\), while every other triple is connected and picks up \(u\). Therefore
\[
 H_1=x^3(1-x)^3\left[(1-u)\sum A_i^3+u\left(\sum A_i\right)^3\right]
 =(x^2-x+1)^3-3(1-u)x^2(1-x)^2.
\]
The Legendre curve in the frame \(dx/y\) has \(c_4=x^2-x+1\) and \(\Delta=x^2(1-x)^2/256\), by the Weierstrass invariants first in the frame \(dx/(2y)\) and then rescaled by two. Hence the elliptic character is \(j-768(1-u)\).

For \(P(X)=\prod_{i=1}^n(X-r_i)\), take the product of (1) at \(u_i=1-r_i/768\), using the twelfth Hodge power for each factor. This realizes the claimed elliptic value. The coefficients are symmetric in the algebraic integers \(r_i\) and rational after allowing the displayed denominators. All boundary identities multiply. More generally, over \(\mathbb C\) this construction realizes every normalized elliptic form of weight \(12n\), since dividing by \(\Delta^n\) gives a polynomial in \(j\) with leading coefficient one.

## Exact ternary denominator

Each positive-degree coefficient of \(H_g\) is divisible by three by cyclically permuting the three matchings. A fixed triple has all three equal and hence degree zero. Thus the denominator of one factor divides \(2^{8g}3^{g-1}\) over the algebraic integers. The symmetric product gives the announced bound over \(\mathbb Z\).

We show that \([u^g]H_g\) has coefficient valuation exactly one at three for \(g\ge1\). Before multiplying by \(A^3\), this coefficient is the sum over connected triples. Pair the variables as \((z_i+t_i,z_i)\) for \(1\le i\le m\), and extract \(\prod_i t_i^{-1}\). All expansions here can be performed over the integral polynomial ring with differences \(z_i-z_j\) inverted.

A connected triple cannot have three internal edges at any pair. A pair with zero such edges contributes no pole. With one internal edge, the constant term in the other two matching factors cancels under swapping the pair labels in one of those matchings. This preserves connectivity because the internal edge already joins the two vertices. When two edges are internal at every pair, the remaining edges form a connected cycle on the pairs, allowing a double edge when \(m=2\). Their matching color is constant along that cycle. The two internal matching factors give \(\prod_i t_i^{-2}\), so the desired answer is \(3 W_m\). Here \(W_m\) is the coefficient of \(\prod_i t_i\) in the sum of single Pfaffian terms whose matching together with the prescribed pairs is connected.

A direct Pfaffian contraction shows \(W_2=(z_1-z_2)^{-4}\) and, for \(m\ge3\),
\[
 [(z_1-z_2)^{-2}] W_m=4 W_{m-1}(z_2,\dots,z_m).
 \tag{4}
\]
Indeed the two entries at \(z\) after coefficient extraction can be denoted \(\partial\psi(z),\psi(z)\), meaning only that the first endpoint differentiates its edge kernel \(1/(z-w)\). No matching internal to this pair occurs. For two neighboring pairs \(A,B,C,D=\partial\psi(z),\psi(z),\partial\psi(w),\psi(w)\), a connected term for \(m\ge3\) has at most one edge between them. With \(h=z-w\), the signed contractions \(AC,AD,BC,BD\) are respectively \(2h^{-3},-h^{-2},h^{-2},-h^{-1}\). In the first case the linear Taylor coefficient of the remaining ordered pair \(\psi(z),\psi(w)\) gives the differentiated pair at \(w\). In the next two cases the constant terms give respectively the reversed and standard differentiated pairs. The last edge has no double pole. Contracting the edge leaves a connected matching on the merged pairs, and conversely each choice expands any such matching. This proves the multiplier \(2+1+1\). For two pairs the two possible double contractions give \((2-1)h^{-4}\).

Successive extractions in (4) yield \(4^{m-2}\), a unit at three. Thus the connected sum is divisible by three but cannot be divisible by nine in the localized ring. Multiplication by \(A^3\) does not change its coefficient valuation, since the Vandermonde is primitive at three and the rational functions have only difference denominators. If \(g\ge2\) and \(r_i\) is a ternary unit, the top term at \(u_i=1-r_i/768\) consequently has valuation \(1-g\), strictly less than all other terms. For \(g=1\) the valuation is zero by the elliptic formula with leading constant one in the Legendre variable. When \(3\nmid P(0)\) every root is a unit above three. Valuations add under polynomial multiplication by reduction of primitive polynomials over a field, proving exactness.

## Uniqueness in weight twelve

Suppose a second system of weight twelve on the same stack satisfies the same normalization and boundary identities, and has the same elliptic section. It agrees with (1) in every genus.

Indeed, in the frame \(e_g^{12}\) its coefficient is a symmetric polynomial of degree at most \(6g\) in each branch. Regularity over the distinct finite branch locus gives a rational function with possible finite poles only along pair diagonals. Formula (3) for the frame when \(a=0\) shows the frame is nonsingular there generically. Thus there are no such poles. Moving one branch to infinity, the frame rescaling above bounds the degree.

Induct on \(g\), starting with \(g=1\). In genus \(g\ge2\) the difference \(R\) vanishes at every pair coincidence by (3) and the induction hypothesis. Symmetry implies \(R=A^2Q\) with \(Q\) symmetric and of degree at most \(6g-2(2g+1)=2g-2\) in each variable. By (2) with \(a=1\), the difference has order strictly greater than six in a three-branch collision, at any chosen center. The squared Vandermonde has order exactly six for generic relative positions. Hence \(Q\) vanishes wherever three branches coincide.

Specialize \(x_1=x_2=t\). For each \(i\ge3\), the resulting polynomial vanishes at \(t=x_i\) with multiplicity at least two. In fact, symmetry at a triple coincidence makes the three partial derivatives equal, and their sum is zero by differentiating the triple-diagonal identity. The product \(\prod_{i\ge3}(t-x_i)^2\) has degree \(4g\) in \(t\), while the specialization has degree at most \(4g-4\). It is identically zero. Symmetry now gives \(A^2\mid Q\), impossible by degree unless \(Q=0\).

Consequently every genuine charge-24 vacuum section restricts in these frames to (1) with \(u=(\dim V_1+24)/768\). Only the normalized elliptic character and the geometric factorization theorem enter this deduction. In weight \(12n\) for \(n>1\) the degree bound on \(Q\) increases and this argument gives no uniqueness.

## A necessary ternary slope for every compatible system

There is also a constraint independent of the matching construction. Let \(F_g\) be the symmetric branch polynomial in the frame \(e_g^{12n}\) of **any** compatible system as above, including the restriction of any actual target VOA. Its polynomiality follows by the same pair-collision and infinity argument as for weight twelve. Assume the normalized elliptic form is \(\Delta^n P(j)\) with \(P\) monic integral of degree \(n\). Fix a nonarchimedean absolute value on a characteristic-zero coefficient field with \(|3|=1/3\), and let \(\|\cdot\|\) be the Gauss norm, the maximum coefficient norm for polynomials and its multiplicative extension to rational functions. The argument also yields an integral linear extraction from the complex coefficients of \(F_g\), so no number field descent of these sections is required.

**Proposition.** If \(3\nmid P(0)\), then
\[
 \|F_g\|\ \ge\ 3^{g-1-v_3(n)}\qquad(g\ge1).
 \tag{5}
\]
This lower bound is sharp in weight twelve by (1). In particular the bound \(\liminf_g g^{-1}\log_3\|F_g\|<1\) would imply the ternary divisor for an individual VOA. A generic linear upper bound with no restriction on the slope does not suffice.

Put \(a=6n\), \(l\) for a Legendre parameter, and
\[
 f(l)=F_1(0,l,1,\infty),\qquad
 \delta(l)=l^2(1-l)^2/256,\qquad
 \mathcal L(B)=\operatorname{Res}_{l=0}
  \frac{B(l)}{\delta(l)^n}\frac{dl}{l(1-l)} .
\]
This extraction has norm at most one at three. Let \(H=\mathcal L((1+l) f(l))\). We claim
\[
 H\equiv P(0)\pmod3 .
 \tag{6}
\]
In characteristic three set \(y=l(1-l)\), so \(dy=(1+l)dl\), \(c_4=1-y\) in the branch frame and \(j=(1-y)^3/y^2\). The contribution of \(j^r\), \(r>0\), to (6) is \(\binom{3r}{2r}\bmod3\). This vanishes since \((1-y)^{3r}=(1-y^3)^r\) first forces \(3\mid r\) and then reduces to the same coefficient with \(r/3\). The constant term contributes one per unit coefficient.

The residue annihilates every polynomial \(B(l)=B_0(0,l,1)\) for which \(B_0\) is translation invariant, symmetric in three variables and homogeneous of degree \(a+1\). Indeed,
\[
 B(1-l)=-B(l),\qquad B(1/l)=l^{-a-1}B(l).
\]
These identities make the displayed differential defining \(\mathcal L\) invariant under both substitutions. Its only possible poles are \(0,1,\infty\), and their residues are equal. The residue theorem in characteristic zero gives \(\mathcal L(B)=0\).

Consider a three-branch collision at \(x\), with remaining branches \(v=(v_j)\), and write \(C=\prod_j(x-v_j)\). By the odd boundary formula for the frame and the assumed factorization,
\[
 F_g(x,x+tl,x+t,v)
 = t^a C^a\big(f(l) F_{g-1}(x,v)+ t J(l;x,v)+O(t^2)\big).
 \tag{7}
\]
Before specializing the three displacements to \((0,l,1)\), the coefficient of \(t^{a+1}\) is a symmetric homogeneous polynomial of degree \(a+1\) in them. Translating all displacements by \(s\) amounts to replacing \(x\) by \(x+ts\). Consequently the coefficient for the centered displacements, after division by \(C^a\), is
\[
 J(l;x,v)-\frac{1+l}{3} f(l)\,\mathcal D_x F_{g-1}(x,v),
 \qquad
 \mathcal D_x=\partial_x+a\sum_j\frac1{x-v_j}.
\]
It is the specialization of a translation-invariant polynomial in the displacements. Applying the preceding residue identity gives the exact formula
\[
 \boxed{\mathcal L(J)=\frac H3\,\mathcal D_x F_{g-1}.}
 \tag{8}
\]
In particular this is a geometric origin for a divided stress coefficient, without any assumption on the integrality of the other branch coefficients.

For iteration set \(M_g=\max_i\|\mathcal D_{x_i}F_g\|\), with the sum in \(\mathcal D_{x_i}\) over all other branches. Then \(M_g\le\|F_g\|\). In fact \(\|J\|\le M_g\). To see this, apply the operator
\[
 E=\sum_{i=1}^3 (x_i-x)\mathcal D_{x_i}
\]
before the substitution in (7), keeping \(x\) fixed. After the substitution the operator is
\[
 t\partial_t+3a+t\,a(1+l)\sum_j(x-v_j)^{-1}+O(t^2).
\]
The term \(3a\) comes from the three internal pairs. Denote the coefficients of \(t^a,t^{a+1}\) in \(E F_g\) by \(U,W\) respectively. Both have norm at most \(M_g\), since the only denominators remaining after cancellation of the internal pairs are external differences with Gauss-unit constant terms. Equivalently expand the individual summands by multiplying through by their explicit difference denominators before the substitution. The simple internal denominators become \(t\) times \(l\), \(1-l\) or a unit, all of norm one. We have
\[
 U=4a C^a f F_{g-1},\qquad
 (4a+1) C^a J=W-\frac{1+l}{4}\left(\sum_j(x-v_j)^{-1}\right)U.
 \tag{9}
\]
Thus the desired reconstruction divides only by units at three. In particular it does not divide the leading coefficient by \(a\).

Combining (6), (8) and (9) yields \(M_g\ge3M_{g-1}\) when \(P(0)\) is a ternary unit. To bound \(M_1\), write \(y=l(1-l)\), so
\[
 f(l)=\sum_{r=0}^n [X^r]P(X)\,(1-y)^{3r} (y^2/256)^{n-r} .
\]
The derivative with respect to \(y\) at \(y=1\) is \(2nP(0)/256^n\). Substituting \(y=l(1-l)\) preserves the Gauss norm by injectivity after reduction, and multiplying by \(1-2l\) also preserves it. Thus \(\|\partial_l f\|\ge |n|_3\). In the infinity specialization the correction term \(6n(1/l+1/(l-1)) f\) has norm at most \(|n|_3/3\), since \(f\) is integral at three. The modified derivative in this specialization is the leading coefficient at infinity of the corresponding four-variable derivative, so \(M_1\ge |n|_3\). This proves (5).

Equations (8) and (9) also give a purely coefficientwise version. Starting with the derivatives of \(F_g\), they extract \((H/3)^{g-1}\mathcal D_x F_1\) using operations bounded at three. All denominator polynomials introduced in the variables are fixed branch differences or their products. One may clear them, expand in the indicated order, or apply a Gauss norm to the rational expressions. Thus the selected iteration retains a particular growing denominator even in the absence of any bound on unrelated coefficients. The proposition supplies no upper bound on that iteration.

An unconditional upper slope below one is impossible for the full norm. The actual parameter-three example \(U_3\) of the [transposition reduction](reduction.md) has \(P(0)\) prime to three, giving exponent at least \(g-2\). Every normalized hyperelliptic system has norm at least one by repeated pair collisions in (3). Hence \(A^{\otimes b}\otimes U_3^{\otimes k}\), with \(A\) the parameter-one example of that reduction, has exponent at least \(k(g-2)\) by multiplicativity of vacuum sections and Gauss norms. This holds already for \(b=1,2\), covering both nonzero residues of the parameter modulo three. The tensor factorization used here is explained after (14).

## A dyadic slope from cyclic triple covers

Use now the genuine Hodge sections on all stable curves, or any compatible system restricting to the following cyclic triple covers. This hypothesis is separate from the hyperelliptic test. For disjoint finite branch sets of two colors write
\[
 y^3=A(x)B(x)^2,\qquad
 A(x)=\prod_{i=1}^r (x-a_i),\qquad B(x)=\prod_{j=1}^s(x-b_j),
 \qquad 3\mid r+2s.
\]
We use the smooth normalization. The genus is \(g=r+s-2\) by Riemann–Hurwitz. For \(d=(r+2s)/3\), \(d'=(2r+s)/3\), take the determinant frame of
\[
 x^i dx/y\quad(0\le i\le d-2),\qquad
 x^j B(x) dx/y^2\quad(0\le j\le d'-2).
 \tag{10}
\]
The two lists are regular at all branches by their local orders, regular at infinity by the degree bounds and independent by their deck characters. Their total length is \(g\). Swapping the colors by \(y'=AB/y\) interchanges the lists, so the sign is immaterial in weight \(12n\). Write \(G_{r,s}\) for the scalar in the frame (10) to that power. It is symmetric within colors. These functions are rational with possible finite poles only on diagonals, since the sections are regular on the moduli of stable curves and the explicit frame trivializes the line on distinct branches.

In genus one,
\[
 G_{3,0}=K\prod_{i<j}(a_i-a_j)^{4n},
 \qquad K=(-3^{-9})^n P(0).
 \tag{11}
\]
Indeed, translation preserves the frame and dilation gives homogeneous scalar degree \(12n\). The fractional linear change \(x'=(a x+b)/(c x+d)\) multiplies \(dx/y^2\) by \(\prod_i(c a_i+d)^{2/3}/(ad-bc)\), up to a cube root of unity, proving the difference formula by transitivity. Sending the last point to infinity and taking the leading term of degree \(8n\) leaves \(y^3=x(x-1)\) in the frame \(dx/y^2\). In Weierstrass coordinates \(X=y,Y=x\), one has \(Y^2-Y=X^3\) with \(j=0\), discriminant \(-27\) and \(dx/y^2=3\,dX/(2Y-1)\). This proves the stated \(K\).

Merge two branches of the first color at \(x_0,x_0+t\), using \(A_0\) for the product over the remaining first-color branches. The stable limit has an equianharmonic elliptic tail and a genus-\((g-1)\) curve with a new second-color branch at \(x_0\). Put \(h=4n\) and \(C=A_0(x_0)^{2h} B(x_0)^h\). The exact first two coefficients are
\[
 G_{r,s}(x_0,x_0+t,\ldots)=
 Kt^h\left[C G_{r-2,s+1}
 +\frac t2\,\partial_{x_0}(C G_{r-2,s+1})+O(t^2)\right]
 \tag{12}
\]
when \(K\ne0\), with the remaining argument \(x_0\) in the opposite color. To check the frame, make the base change \(t=w^3\) and put \(z=(x-x_0)/t\) on the tail. The tail equation after rescaling \(y\) has limit \(y_L^3=z(z-1)\). The base node is fully ramified on both sides, giving a single node upstairs. Locally the two base parameters \(x-x_0\) and \(1/z\) have product \(w^3\), and taking compatible cube roots, after absorbing units, gives the upstairs node with product \(w\). The first list in (10) limits to the first list on the main component. In the second list replace all monomials of degree at least one by \((x-x_0)x^{j-1}\), a determinant-one change. These give the second list on the main component. The remaining differential \(B(x)dx/y^2\) has tail factor \(t^{-1/3}A_0(x_0)^{-2/3}B(x_0)^{-1/3}\). Removing this factor gives a regular basis in the limit by the component orders as in (2). Thus the leading scalar is \(K t^h C G_{r-2,s+1}\). Symmetry in the two colliding variables and evenness of \(h\) give the derivative term in (12) by comparing \((x_0,t)\) with \((x_0+t,-t)\).

With the Gauss norm now normalized by \(|2|=1/2\), consider the branch derivative
\[
 D_i^{a,b}=\partial_{x_i}
 + a \sum_{\substack{j\ne i\\\text{same color}}}(x_i-x_j)^{-1}
 + b \sum_{\text{opposite color }j}(x_i-x_j)^{-1}.
\]
Here \(a,b\) are scalar coefficients. Apply the derivative at \(x_0+t\) to (12) and take the coefficient of \(t^h\). The internal term \(a/t\) and the ordinary derivative combine with multiplier \(d_0=h+1+a\). The result is exactly
\[
 \frac{K C d_0}{2}\,D_{x_0}^{a',b'} G_{r-2,s+1},
 \qquad a'=h+\frac{2b}{d_0},\qquad
 b'=2h+\frac{2a}{d_0}.
 \tag{13}
\]
Since the output color has changed, the old opposite-color coefficient contributes to the new same-color coefficient. This extraction has norm at most one as an operation on the input derivative. The original possible denominators are powers of differences. After the change of variables the internal difference is \(t\), while every external difference has Gauss-unit constant term. Expansion therefore does not increase the norm. The same equation applies after interchanging colors.

Start with \(a=b=0\). At each step \(a\in h\mathbb Z_{(2)}\), \(b\in 2h\mathbb Z_{(2)}\), and \(d_0\) is odd in the localization. After at least one step \(a\equiv h\bmod 4h\mathbb Z_{(2)}\), hence \(v_2(h+a)=v_2(8n)\). Choose a chain by starting with the three like-colored branches in genus one, marking one branch, and repeatedly replacing the marked branch by two opposite-colored branches, marking one of the new pair. Reverse this process in (13). The marked derivative at the end, in (11), has norm \(|K(h+a)|\), since the sum of the two reciprocal differences has Gauss norm one. The initial ordinary derivative has norm bounded by the initial scalar norm. Thus on this sequence of color counts, for \(g\ge2\),
\[
 \boxed{\|G_{r,s}\|_2\ \ge\
  2^{\,g-1-v_2(8n)}\,|P(0)|_2^{\,g}.}
 \tag{14}
\]
This is a lower bound for an actual cyclic-cover restriction of any target VOA. It comes from an explicit sequence of coefficient extractions. It does not need positivity or a pairing over a dyadic ring.

By the [transposition reduction](reduction.md), it would suffice at two to exclude odd \(P(0)\) for \(n\equiv2\bmod4\). In this case (14) forces an exponent at least \(g-5\). The bound on the whole restriction cannot simply be reversed using all-genus finiteness. The actual parameter-four example \(U_2\) in that reduction has odd \(P(0)\), hence exponent at least \(g-6\).

In fact the full norm can have arbitrarily large linear slope even when the parameter is \(2\bmod4\). To see this, let \(W=B_2(A)\) be the parameter-two example in the same reduction, with \(v_2(P_W(0))=1\). Its restriction has norm at least \(1/2\) on every chain above. The branch counts are equal for even genus and differ by three for odd genus. Merge opposite colors repeatedly until the counts are \((1,1)\) or three of one color. Each such collision removes a rational tail with three unramified attachment points, lowering the genus by two. The scalar has leading factor of Gauss norm one times the section for the smaller cover. Indeed, at a collision at \(x_0\), write \(A_0,B_0\) for the reduced products and \(y_R=y/(x-x_0)\) on the main component. Replace positive powers in each list in (10) by \((x-x_0)x^{j-1}\), leaving the main component basis. The remaining two differentials have simple poles above \(x_0\) with residues \(1/y_R\) and \(B_0(x_0)/y_R^2\) on each sheet. The residues on the tail are opposite, as follows also from rescaling there by \(x=x_0+tz\), \(y=t y_L\) times a unit. Using two residue coordinates for the graph, their determinant is
\[
 \pm\frac{\zeta_3-\zeta_3^2}{A_0(x_0)B_0(x_0)},
\]
of Gauss norm one at two. This proves the claimed lower bound by the genus-zero vacuum normalization and (11). The genus-zero cover with two branches is used only as a pointed component with the three attachment points.

For \(W\otimes U_2^{\otimes k}\) the section is the product of the indicated sections by tensor factorization of vacuum correlators and Hodge normalization. This follows directly from the tensor product of the vertex operators, inverse forms and the multiplicative Heisenberg normalization in [Carpi–Codogni, §7](https://arxiv.org/html/2605.26972v1#S7). Gauss norms multiply. Thus its parameter is \(2+4k\), its critical coefficient is even and yet the exponent is at least \(k(g-6)-1\). Full norms on this specific locus already have too much growth for a uniform slope bound below one. Upper bounds on the extracted coefficients in (13) would be a different question.

## Sharpness on the triple-cover locus

There is an independent construction passing every cyclic triple-cover boundary test with arbitrary \(K\) in (11). In particular, for odd \(P(0)\) it has dyadic slope exactly one. The construction is a polynomial identity with a finite sum of labels. It requires no existence assumption on a CFT.

For an integer \(d\ge1\), take a common equilateral triangle \(u_1,u_2,u_3\) of squared norm \(4n/3\) centered at zero. In mutually orthogonal planes, also orthogonal to the common triangle, take \(d\) further equilateral triangles \(v_{i,1},v_{i,2},v_{i,3}\) of squared norm \(4n\), each centered at zero. Put
\[
 p_{i,j}=u_j+v_{i,j}\quad(1\le i\le d,\ 1\le j\le3).
\]
At each of the \(N=r+s\) branches choose a label \((i,j)\). Its signed vector \(w_\alpha\) is \(p_{i,j}\) at the first color and \(-p_{i,j}\) at the second. Sum only over assignments with \(\sum_\alpha w_\alpha=0\). Set \(\gamma_{\alpha\beta}=20n/3\) at like colors and \(16n/3\) at opposite colors. Define
\[
 Q_{r,s}
 =3^{-3n(N-2)}(3d)^{-N/2}
 \sum_{\sum w_\alpha=0}\ \prod_{\alpha<\beta}
 (x_\alpha-x_\beta)^{\gamma_{\alpha\beta}+
 \langle w_\alpha,w_\beta\rangle}.
 \tag{15}
\]
For like colors, the four exponents according as the two labels have equal or unequal indices are \(12n,4n,8n,6n\), in the order (both equal, only first equal, only second equal, neither equal). For opposite colors the exponents are \(0,8n,4n,6n\) in that order. Thus (15) is a polynomial, symmetric in like branches. Its degree in each first-color variable is \((20r+16s-36)n/3\) in the homogeneous binary convention, by total vector neutrality. The second-color degree is obtained by exchange. These are the exact transformation degrees of a Hodge section in (10). Indeed, under a fractional linear change, write \(L_A=\prod_i(c a_i+d_0)\), \(L_B=\prod_j(c b_j+d_0)\) and \(D\) for the determinant. On the first list of (10) the determinant changes by
\[
 (L_A L_B^2)^{(d_1-1)/3} D^{-d_1(d_1-1)/2},
 \qquad d_1=(r+2s)/3,
\]
using the degree-\((d_1-2)\) symmetric power as for (1). Exchange colors for the second list. After taking the \(12n\)-th power these multipliers cancel those of (15), including the powers of \(D\). The formula is invariant under simultaneous color exchange. In genus zero \(Q_{1,1}=1\). For three like branches the labels must form a single triangle, giving \(6d\) terms and
\[
 K=3^{-3n}\frac{2}{\sqrt{3d}} .
 \tag{16}
\]

Here is the check at all boundaries. Let \(i\) first-color and \(j\) second-color branches form the cluster \(t z\) and let the other branches be \(v\). Denote the external products \(\prod(-v)\) for the two colors by \(A_*,B_*\). Put
\[
 d_L=(i+2j)/3,\qquad d'_L=(2i+j)/3,\qquad
 a=\lfloor d_L\rfloor,\quad b=\lfloor d'_L\rfloor,
 \quad l=\lceil d_L\rceil-1,\quad l'=\lceil d'_L\rceil-1 .
\]
Write \(e=i+2j\bmod3\) in \(\{0,1,2\}\). If \(e\ne0\), the main component has a new branch of color \(e\) at zero (colors numbered 1 and 2), and the tail has color \(3-e\) at infinity. If \(e=0\) the node is unramified with three sheets. The required leading factor multiplying the two component sections is
\[
 t^{12nT} A_*^{4n(a+2b)} B_*^{4n(2a+b)}
 \begin{cases}
 1 & e\ne0,\\
 3^{-6n} & e=0,
 \end{cases}
 \quad
 T=l d_L-\frac{l(l+1)}2+
 l'd'_L-\frac{l'(l'+1)}2 .
 \tag{17}
\]
To verify (17) directly, the first \(l\) differentials of the first list in (10) have left factors \(t^{k+1-d_L}(A_* B_*^2)^{-1/3}\), \(0\le k<l\). The other list has the exchanged factors with \(l',d'_L\). The main component bases begin at indices \(a,b\). When \(e=0\) the two omitted indices have the residue determinant computed after (14). These scaled component bases extend by the same local differential argument as in (12), giving (17). A branch at infinity uses the leading homogeneous coefficient, as follows by sending that branch to infinity in (10).

Let \(w\) be the sum of the signed vectors in the cluster. Its squared norm is minimized at zero when \(e=0\). When \(e\ne0\) it is at least \(16n/3\), with equality precisely at a single signed vector of color \(e\). To see this, for each private triangle record the signed multiplicity of its three orientations. Modulo three their sum gives its charge. The only relation on the triangle is the sum of its three vectors. A linear combination with integral multiplicities \(m_1,m_2,m_3\) has squared norm equal to the individual squared norm times
\[
 \tfrac12\big((m_1-m_2)^2+(m_2-m_3)^2+(m_3-m_1)^2\big).
\]
For nonzero charge the minimum multiplier is one, attained only by an individual vector with the required sign. Thus one private triangle and the common triangle must contribute at least their respective minima. Equality requires all other private combinations to be zero, forcing the common orientation to agree with the unique nonzero private orientation.

The total internal exponent of (15) is
\[
 \frac{20n}3\left(\binom i2+\binom j2\right)
 +\frac{16n}3ij+
 \frac12\left(\langle w,w\rangle-\frac{16n}3(i+j)\right).
\]
At the above minima this equals \(12nT\), by substitution in the three residue classes of \(i+2j\). For each external branch the part of the cross exponent involving its vector is \(\langle w,w_\beta\rangle\). At the minimum it is exactly the vector term of the new main-component branch, or zero for \(e=0\). Subtracting that branch's \(\gamma\) contribution as well leaves \(4n(a+2b)\) for an external first color and \(4n(2a+b)\) for the second. These are precisely the other variable factors in (17).

For \(e=0\) the two neutral label sums are independent and the normalization ratio gives \(3^{-6n}\). For \(e\ne0\) the label at the two ends of the new node must agree, with opposite signs. Simultaneous permutation of the private planes and simultaneous permutation of the three orientations act transitively on the labels and preserve all exponents. Thus the sum for either component with one prescribed node label is \(1/(3d)\) of its unrestricted sum. Identifying the labels at the two ends costs \(1/(3d)\) overall, canceled exactly by the normalization in (15). This proves (17) and compatibility under iterated restriction. One can work on the smooth parameter stack of ordered stable rational branch curves with cube roots of smoothing parameters at ramified nodes. Locally the parameters for distinct nodes are independent, with \(t=w^3\) at a ramified node and no root at an unramified node. The normalized cover is obtained by gluing the component covers in these coordinates. On a tree of base components the choices of sheet matching are related by deck relabeling on subtrees. The scalar times the frame therefore extends across the boundary charts, with no extra condition in codimension two. The calculation only concerns this cover parameter space.

Finally, group the assignments by their partition into private planes. A block must have at least two members by neutrality in its plane. For a partition into \(k\) blocks the contribution has the factor
\[
 (3d)^{-N/2}d(d-1)\cdots(d-k+1),\qquad 1\le k\le\lfloor N/2\rfloor.
\]
Writing \(u=2/\sqrt{3d}\) makes this a polynomial in \(u\) of degree at most \(N-2=g\) with coefficients in \(2^{-g}\mathbb Z[1/3]\). Indeed a term \(d^j\), \(1\le j\le k\), contributes \(3^{-j}(u/2)^{N-2j}\). Thus all identities extend by polynomial interpolation from positive integers \(d\) to any \(u\). Taking \(u=(-1)^n3^{-6n}P(0)\) gives the desired (11). For integral \(P(0)\) all branch norms are then at most \(2^g\), and (14) proves slope exactly one along the selected chains whenever \(P(0)\) is odd.

This construction prescribes only the equianharmonic elliptic value, since a three-branch cyclic triple cover in genus one is rigid. It has not been identified with the restriction of (1) on a common higher-genus locus, or with an actual VOA.

## Matching the two cover tests on common curves

One can change (15) to make the two systems agree on every curve admitting both cover structures. This section proves that statement for \(P(X)=(X-47)^n\), more generally for products of linear factors with nonzero roots. The interpolation here gives some linear denominator bound, with no claim to the exact slope of (15).

### The required four-branch polynomial

Work first in weight twelve with \(P(X)=X-r_0\), \(r_0\ne0\). All genus-two cyclic triple covers have two branch points of each color. Use first-color positions \(0,\infty\) and second-color positions \(1,t\). The shared curve has models
\[
 y^3=x(x-1)^2(x-t)^2,\qquad
 u=\frac{(x-1)(x-t)}{y},\quad v=x-t/x,\qquad
 v^2=(u^3+1+t)^2-4t .
\]
Indeed \(u^3=x+t/x-(1+t)\), so these are birational. The two differentials in (10) at infinity become \(3du/v,3u\,du/v\), respectively. Thus the required normalized cyclic scalar \(R(t)=3^6 G_{2,2}(0,\infty;1,t)\) equals \(3^{-18}H_2\) on the six roots of the last equation, with the parameter of (1) equal to \(1-r_0/768\).

This is a polynomial, since \(H_2\) is symmetric. It is reciprocal of degree at most twelve in the sense \(R(t)=t^{12}R(1/t)\). This follows also by interchanging the two second-color branches and rescaling. By (12) it is divisible by \((1-t)^4\), with
\[
 \left.\frac{R(t)}{(1-t)^4}\right|_{t=1}=3^6 K^2 .
 \tag{18}
\]
For a direct check, as \(t\to1\) the six branch roots split into triples with cubes \(-(1-\sqrt t)^2\) and \(-(1+\sqrt t)^2\). The vanishing triple has scale \(\rho\) with \(\rho^3=-(1-\sqrt t)^2\). Choose its three scaled roots to be the cube roots of unity. Then \(\rho^6/(1-t)^4\to1/16\) and the external product in (2) tends to four. The limiting elliptic equations are \(Y^2=X^3-1\) and \(Y^2=X(X^3+4)\). In their frames \(dX/Y\) the discriminants are \(-27/256\) and \(-27\), respectively, the latter by inversion of \(X\). Both have \(j=0\). Substituting in (2) gives precisely (18).

At the other end the necessary coefficients are
\[
 R(t)=1-\frac{20}{3}t+O(t^2).
 \tag{19}
\]
To verify this directly, the six roots come in pairs \(a\zeta^i,b\zeta^i\) for \(0\le i\le2\), with \(\zeta^3=1\), \(\zeta\ne1\), \(a=-(1+\sqrt t)^{2/3}\), \(b=-(1-\sqrt t)^{2/3}\). In (1), if two or more matchings differ from the prescribed pairing, at least four internal edges are lost and the result has order at least \(t^2\). If just one differs, the component count is invariant under swapping the members of any broken pair in that matching. Summing over these swaps makes the regular numerator alternating in each broken pair after separating off its remaining internal edges. This gains one extra difference at each of at least two broken pairs, again giving order at least \(t^2\). The three prescribed matchings contribute the cube of the product of all cross-pair differences. Before cubing, that product is
\[
 27(ab)^3(a^2+ab+b^2)^3.
\]
This follows by separating equal-letter differences from the mixed ones and using \(\prod_{i<j}(\zeta^i-\zeta^j)^2=-27\). Since \(ab=(1-t)^{2/3}\) and \(a^2+ab+b^2=3-2t/9+O(t^2)\), division by \(3^{18}\) gives (19).

### An adjustable contraction

Use integers \(d,m\ge1\), auxiliary scalars \(\alpha,\beta\), and \(d\) disjoint directed graphs. Each has three vertex sets indexed cyclically by \(j\in\mathbb Z/3\), each of size \(m\). A label is a graph index and an edge from a vertex in set \(j\) to one in set \(j+1\). There are \(L=3dm^2\) labels. At a second-color branch reverse the edge. Keep the vector \(w_\nu=\pm u_j\) from the common triangle of (15) with \(n=1\), using the original orientation index \(j\) and the sign of the branch. Require \(\sum_\nu w_\nu=0\). For a given list of edges define
\[
 T_\alpha(x)=\sum_{\pi}
 (-1)^{c(\pi)}\alpha^{N-2c(\pi)}
 \prod_{\nu=1}^N (x_\nu-x_{\pi(\nu)})^{-1}.
\]
The permutations are exactly those for which each directed edge ends at the vertex where its successor begins, and \(c(\pi)\) counts cycles. In particular every cycle has length at least two. The same edge list is used for \(T_\beta\). This signed permutation formula is all that is needed. It can be viewed as two affine current contractions. Define
\[
 G_{r,s}=3^{-3(N-2)} L^{-N/2}
 \sum_{\mathrm{labels}}
 T_\alpha T_\beta
 \prod_{\mu<\nu}(x_\mu-x_\nu)^{\gamma_{\mu\nu}+\langle w_\mu,w_\nu\rangle}.
 \tag{20}
\]
Each base exponent is one of \(4,6,8\). The two permutations use at most four inverse factors on any given pair, so this is a polynomial. Reversing all edges replaces each permutation by its inverse and contributes \((-1)^N\) twice, preserving the scalar. The fractional linear transformation law is unchanged from (15). Each point occurs twice in each denominator product, compensating for the removal of the private squared norm four.

Here are the details of factorization of (20). In a cluster of \(k\) branches let \(s_\pi\) be the number of permutation arrows leaving the cluster. The internal denominator order of that permutation is \(k-s_\pi\). If the cluster charge \(e\ne0\), then \(s_\pi\ge1\), since a closed graph walk has total signed displacement zero modulo three. The common vector sum has squared norm at least \(4/3\) in this case. If \(e=0\), both lower bounds are zero. Thus the least possible internal exponent equals that in (17), since for \(e\ne0\) the charge contribution \(2/3\) and the two outgoing arrows together supply \(8/3\). For \(e=0\) the leading terms split into independent closed permutations exactly as for (15).

When \(e\ne0\), a leading term has a single directed path through the cluster in each permutation, besides closed cycles. Its starting and ending vertices are determined by the net incidence of the cluster edges. They are in the same graph and in different vertex sets, and are therefore the same in both permutations. Replacing this path by its unique signed edge gives the main-component permutation. Close the path with the opposite edge at infinity on the tail. The orientations of the two new vectors agree with the required minimum of the common vector sum. Indeed the three signed counts of edges by original orientation have consecutive differences given by the net incidences of the three vertex sets. Subtracting the signed counts of the replacement edge leaves three equal integers, so the vector sum is unchanged.

The gluing just described is bijective for prescribed node labels. In each permutation the cycle counts satisfy \(c=c_L+c_R-1\) and \(N=N_L+N_R-2\), so the powers of \(\alpha,\beta\) add. The sign from joining the cycles cancels the sign of the two opposite directed factors at the infinity insertion. The two cross arrows on the main side become exactly the denominators at zero, and (17) follows with the same cross exponent calculation as in (15). Permuting graphs and vertices and rotating the three vertex sets simultaneously acts transitively on labels, preserving the entire summand system. Thus the cost of requiring equal labels at the two ends is exactly \(1/L\), canceled by the normalization. This transitivity is needed at every genus.

The two-branch value is one. For three like branches a closed directed triangle is required. It has \(6dm^3\) ordered realizations, each with a unique cycle in each permutation, giving
\[
 K=3^{-3}\frac{2\alpha\beta}{\sqrt{3d}}.
 \tag{21}
\]
For fixed \(m\) the formulas extend polynomially to arbitrary \(\eta=1/\sqrt d\). In fact the permutations force the graph indices to be constant on the orbits of the group they generate. Each orbit has at least two points. Thus the sum over graph indices contributes \(d^c\) with \(2c\le N\), leaving the nonnegative power \(\eta^{N-2c}\). All identities persist.

### Four-point adjustment

Put
\[
 X=\frac{\eta^2}{m^2},\qquad
 Y=\frac{\eta^2(\alpha^2+\beta^2)}m,\qquad
 Z=\eta^2\alpha^2\beta^2,\qquad U=Z/m^2 .
\]
For (20), after the same normalization as in (18), the four-point scalar is
\[
\begin{aligned}
 R_*(t)={}&\frac{(1-t)^8}3
 \left[1+t^4+2(X+Z+U)t^2-2Y(t+t^3)\right]\\
 &+\frac{2(1-t)^6}3
 \left[1+t^6+Y\frac{t-t^6}{1-t}
 +Z\frac{t^2+t^6}{(1-t)^2}\right].
\end{aligned}
 \tag{22}
\]
For verification, denote the ordered branches by \(P,Q,M,S\) at \(0,\infty,1,t\). Neutrality forces the unordered pair of orientations at \(P,Q\) to equal that at \(M,S\). For all four orientations equal, the two double transpositions \(D=(PS)(QM), E=(PM)(QS)\) have kernels \(t^{-2},1\). The two alternating four-cycles each have kernel \(-t^{-1}\), omitting \(\alpha^2\) or \(\beta^2\). The common-vector prefactor is \(t^4(1-t)^8\). For a specified common orientation the numbers of labelings for equal double transpositions, distinct double transpositions, a double transposition with a four-cycle, equal four-cycles, and distinct four-cycles are respectively
\[
 d^2m^4,\qquad dm^2,\qquad dm^3,\qquad dm^4,\qquad dm^2 .
\]
These counts result by identifying vertices at the successive edges of both permutations. For example, a double transposition with a four-cycle identifies one of the two pairs of vertices in the cycle, leaving three free vertices. With different positive orientations and \(S\) matching \(P\), only \(D\) and one four-cycle with kernel \(1/(t(1-t))\) occur, with common prefactor \(t^4(1-t)^6\). When \(M\) matches \(P\), the possibilities are \(E\) and a four-cycle with kernel \(-1/(1-t)\), with prefactor \(t^6(1-t)^6\). The same counts for the surviving pairs apply. Summing the three choices of equal orientations and six choices of unequal ones, then dividing by \(L^2\), gives (22).

Fix \(K\ne0\) by prescribing \(Z=3^7K^2/4\) and the sign in (21). Equation (22) is reciprocal of degree twelve and satisfies (18) and (19). The difference of two such polynomials is divisible by \(t^2(1-t)^6\). Indeed (18) first gives order at least five at one, and reciprocity forces even order there. After factoring \(t^2(1-t)^6\), the remaining polynomial is reciprocal of degree at most two in the same convention. Varying \(X+U\) and \(Y\) gives the independent directions
\[
 \frac23 t^2(1-t)^8,\qquad
 \frac23 t^2(1-t)^6(3-t+3t^2),
\]
which span this space. Both parameters can be set arbitrarily. For a required \(X+U=B_0\) take a positive integer \(m\) with \(m^2 B_0-Z\ne0\), and set \(\eta^2=m^2B_0-Z\). Choose \(\alpha^2,\beta^2\) with sum \(mY/\eta^2\) and product \(Z/\eta^2\), then choose signs for (21). This matches \(R_*=R\) identically.

For rational \(r_0\), the scalars \(B_0,Y,Z\) are rational by the rational basis calculation. In fact all branch coefficients of (20) are rational. The exponents of \(\eta,\alpha,\beta\) have common parity \(N\bmod 2\). For odd \(N\) extract \(\eta\alpha\beta/\sqrt3\), rational by (21), including the half-integral power of three from \(L^{-N/2}\). The remaining dependence is polynomial in \(\eta^2\) and symmetric in \(\alpha^2,\beta^2\), whose sum and product are rational. The algebraic parameters are fixed and their exponents in (20) are bounded linearly in \(N\), giving at worst linear denominator growth at every fixed prime.

### What coincides

The two systems now give the same Hodge value on every smooth curve carrying both structures. In genus one the only triple-cover value is equianharmonic and was matched in (21). Genus two was checked above. In larger genus, maps to the line of degrees two and three induce a birational map to their image in \(\mathbb P^1\times\mathbb P^1\), since the generic degree onto the image divides both two and three. The image has bidegree \((2,3)\) up to ordering, hence arithmetic genus two by adjunction. Its normalization cannot have higher genus.

For a stable curve reached by both admissible constructions, any positive-genus normalization component must arise from a connected cover of a rational component of the base of the respective prime degree. Indeed a disconnected preimage has only degree-one components for these cyclic covers, and stabilization contracts only rational components. Hence the same genus bound and component comparison apply. Boundary factorization identifies the Hodge values after taking the product over normalization components. The residue frame for graph cycles can be changed by an integral basis change of determinant \(\pm1\), which disappears in the given weight. This proves equality of values also on common stable curves. Products of the two systems give the corresponding claims for \((X-47)^n\).

There is also pointwise independence of the cover chosen within each type. In genus at least two, two degree-two maps that differ by more than a base automorphism would give an image of bidegree \((2,2)\) and hence genus at most one. For two cyclic triple covers the analogous argument gives genus at most four. The common degree in this argument must be one, since degree equal to the prime would identify the two rational subfields. Genus two has already been handled by the comparison with the unique hyperelliptic structure. The genus-one formula is intrinsic, independently of the choice of origin.

* In genus three the finite automorphism group cannot contain \(C_3^2\). For such an action all nontrivial point stabilizers would have order three since they are cyclic in characteristic zero. Riemann–Hurwitz would express \(4\) as \(9(2h-2)+6b\) for integers \(h,b\), which is impossible. Inside the subgroup generated by all cyclic deck groups of order three, each Sylow three-subgroup therefore has a unique subgroup of order three. Otherwise a central subgroup of order three together with another one would generate \(C_3^2\). Sylow conjugacy now identifies all the deck groups by automorphisms acting trivially on \(\lambda^{12}\), since the generating elements have order three. Formula (20) is functorial for isomorphisms of the covers and independent of generator choice, so the Hodge values agree.
* In genus four, two independent maps give a smooth curve of bidegree \((3,3)\), as the arithmetic genus equals the normalization genus. Its canonical embedding is the restriction of \(\mathcal O(1,1)\) by adjunction. It lies on a unique quadric in canonical space, because a second quadric would cut out a \((2,2)\) divisor containing the curve. Both deck groups preserve the quadric and the two rulings, since they have odd order. Each acts trivially on its own base and faithfully on the other, hence in suitable coordinates acts by multiplication by a cube root of unity. The equation of the curve is an eigenvector for each action. Irreducibility forces the two powers of each variable to be zero and three, since a nonzero exponent class would leave a single monomial degree in that variable. Smoothness forces all four coefficients to be nonzero, as a missing corner would be singular. After rescaling one obtains \(1+x^3+y^3+\lambda x^3y^3=0\). Interchanging the variables conjugates the deck groups by an involution, again trivial on \(\lambda^{12}\).

The same componentwise argument applies on any stable curve in the images. In particular the resulting section on the disjoint cover stacks gives a single value over each geometric point of the union, with all automorphisms accounted for.

### All curves through genus three

We can include the full moduli through genus three while retaining both systems. First, in weight twelve the restriction to genus-three cyclic triple covers is uniquely determined by the lower genera. The branch counts must be \((4,1)\) up to exchange. Send the lone second-color branch to infinity. The degree in each first-color variable in homogeneous coordinates is twenty and the degree in the last is sixteen. The specialized scalar is homogeneous of total degree \((4\cdot20+16)/2-16=32\) in the four finite variables by dilation. For two systems with equal lower values their difference vanishes to order strictly greater than four at each pair collision by (12). These differences are polynomials, since every finite pair is of like color and the collision orders exclude finite poles. Divide their difference by the fourth power of the four-variable Vandermonde. The result is symmetric, has total degree eight and vanishes at every pair collision. It would be divisible by the squared Vandermonde of degree twelve, hence is zero.

Next take four even unimodular rank-24 lattices with distinct root counts. Their normalized systems are theta series by [Carpi–Codogni, Theorem 7.4 and §10](https://arxiv.org/html/2605.26972v1#S7). The elliptic characters are \(j+R-720\), where \(R\) is the root count, by the leading coefficients of \(\Theta_L/\Delta\). For an explicit choice the following elementary constructions suffice.

* \(D_{24}^+\) is obtained from the even-sum vectors in \(\mathbb Z^{24}\) by adding the coset of \((1/2,\dots,1/2)\). Its new minimum is six and the root count is \(2\cdot24\cdot23\).
* Glue two copies of \(D_{12}\) by the graph of a transposition of the vector and a spinor coset on the discriminant group. The nonzero classes are the vector and two spinors, with minimum norms \(1,3,3\) from the integer and half-integer coordinates. All are odd, so the graph has even norm, and the new minimum is four. The root count is \(2\cdot2\cdot12\cdot11\).
* For \(A_{24}\) use the order-five subgroup of its cyclic discriminant group of order 25. For \(A_{12}^{\oplus2}\) use the graph of multiplication by five on the two groups of order 13. In \(A_{m-1}\) the class \(k\) has minimum norm \(k(m-k)/m\) for \(0\le k<m\), by projecting integer vectors onto the sum-zero hyperplane and minimizing with coordinates differing by at most one. The first glue has a generator of norm four. The second has generator \((1,5)\) of norm four. Neither glue adds roots. In the second construction if one coordinate class is \(\pm1\), the other is \(\pm5\), and otherwise each nonzero coordinate costs at least \(22/13\). The root counts are \(24\cdot25\) and \(2\cdot12\cdot13\).

In each case the subgroup consists of even classes and its order is the square root of the discriminant order, proving evenness and unimodularity by polarization and the index formula.

Interpolate the four theta sections in each genus \(g\le3\) as a polynomial of degree at most three in \(R-720\). The genus-zero value is constant, genus one is linear and genus two is quadratic by (1) and weight-twelve uniqueness, since every smooth genus-two curve is hyperelliptic. Thus all boundary identities in this range are polynomial identities of degree at most three, valid at four distinct arguments. They hold for every argument. At \(-r_0\) the resulting sections have the prescribed elliptic character and coincide with the two previous systems by uniqueness on both cover loci through genus three. Products extend the result to the claimed higher weights. The interpolation is used only in this finite range.

### Arbitrary clutching of the allowed components

In each genus take the locus of stable curves whose positive-genus normalization components either have genus at most three, or admit one of the two specified covers of the line. There is no restriction on attaching points or the dual graph. Assign the product over components in the graph residue frame. These values are compatible on all the corresponding parameter spaces. Indeed for each stable graph take the appropriate component stacks just constructed and add arbitrary markings by base change from the forgetful maps of stable pointed curves. In genus zero take the usual pointed rational moduli, and in genus one retain one marking. Clutching gives proper maps to the stable moduli stack. Pull back the component sections and multiply. On a further degeneration of a component the factorization already proved reduces this to the product over the new normalization components. Contracting unstable rational components or inserting rational components carrying markings does not change the Hodge comparison. Thus two parameterizations of the same curve agree on values even if their original graphs differed. For fixed genus there are only finitely many graph and cover types.

There is a geometric way of recording precisely this level of descent. Take the reduced image of the graph of these values in the total space of the Hodge line power over the reduced union of these loci. Projection of this image to the union is proper by properness of the parameter stacks and separatedness of the line bundle, and has one point in every geometric fiber. It is representable and quasi-finite, hence finite. In characteristic zero it induces residue-field isomorphisms, so this is a finite subintegral modification carrying the tautological Hodge section. Equivalently one can make this construction in étale charts. This argument does not identify the modification with the reduced union itself. It does not supply the necessary normal derivatives on the full moduli stack.

## Rank of the independent restrictions

The separate families (1) and (15) have an additional minimality property over \(\mathbb C\). It concerns the linear span as the elliptic input varies, and makes no assertion about the rank of an actual VOA state space.

For (1) and its weight-\(12n\) products, allow all monic \(P\) of degree \(n\). The span in genus \(g\) has dimension exactly \(\binom{g+n}{n}\). Indeed the parameter polynomial is symmetric in the \(n\) roots and has degree at most \(g\) separately in each of them. There are \(\binom{g+n}{n}\) nondecreasing exponent lists with entries from \(0\) to \(g\), giving this upper bound. Conversely, repeated odd collisions produce a chain of \(g\) elliptic components, with freely varying elliptic branch parameters and branch points chosen for the gluings. On it any such system gives \(f^{\otimes g}\), where \(f=\Delta^n P(j)\). The normalized \(f\)'s span an affine hyperplane in an \((n+1)\)-dimensional vector space. Their tensor powers span its entire symmetric power, since any homogeneous polynomial vanishing on the normalized hyperplane vanishes on its cone and hence identically. This proves equality and minimality. The elliptic products are independent as functions to the same extent as tensors, since evaluation on a variable Legendre curve detects every nonzero elliptic polynomial.

For (15) on the alternating chain of color counts in (14), the span as \(K\) varies has dimension exactly \(1+\lfloor g/2\rfloor\). Its powers of \(u\) are among \(u^g,u^{g-2},\ldots\) by the partition calculation, giving the upper bound. For each \(b\) from zero to \(\lfloor g/2\rfloor\), first merge \(b\) opposite-color pairs, each removing genus two with a rational tail. The remaining counts agree with those in genus \(g-2b\), up to color exchange. Now merge like colors along the alternating chain until only equianharmonic elliptic components remain, or stop at the rational normalization when \(g=2b\). The resulting boundary evaluations are nonzero constant multiples of \(K^{g-2b}\) by (11), (12) and (17), as polynomial identities in \(K\). They are independent, proving the lower bound forced by these degenerations alone.

These exact dimensions concern the two separate tests. In particular they impose no extra growth on the span beyond what is already required by complete boundary degenerations. The adjustable simultaneous construction (20) is a different family and is not asserted to attain both minima.

## Scope

The two-cover construction and the exact denominator tests retain all genera. They leave open compatibility with the rest of the moduli space, transverse derivatives, full vertex operator identities and the arithmetic of the actual critical trace state. In particular, they supply no VOA counterexample.

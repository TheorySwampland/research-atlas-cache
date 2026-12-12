# Planar leaf exclusion for a balanced projector

## Statement

Let \(X=\mathbb C^3/\Gamma\), and let \(\nu\) be a smooth field of complex lines satisfying (1) in [the three-dimensional span argument](plucker.md). Then every leaf is an affine complex line projected into \(X\). Constancy of the direction transversely will use a further equation.

Use the notation \(F,V,\Theta,\gamma_b,Q,h\) of (2)–(3) there. The three-dimensional span has been excluded there, using only the line equation. We rule out a leaf with two-dimensional span. The argument is local in the four transverse variables \(b\), with continuation along single leaves. In particular no assumption of closed leaves or rationality of the ambient plane is made.

## A conic in transverse two-forms

Suppose one leaf has tangent span of dimension two. Every plaque on it has the same span by the identity theorem. Near it we can keep two values of \(V\) independent on neighboring plaques, so the two-plane varies smoothly in \(b\). On a fixed plaque put
\[
 W=\operatorname{span}_{\mathbb C}\{\Theta(z,b)\}.
\]
By polarization the Hermitian form \(h\) on \(W\) is nonnegative of rank two, and \(\Theta(z,b)\mapsto V(z,b)\) extends to a well-defined complex-linear map on \(W\). Indeed a linear relation among the two-forms gives a combination of the vectors with zero squared norm. We have \(\dim W\le 3\) by the signature \((3,3)\) of \(h\).

No positive two-plane \(U\) for \(h\) can be totally isotropic for \(Q\). Otherwise \(U\) and \(\bar U\) would be \(h\)-orthogonal positive planes of combined dimension four. Thus the quadratic form \(Q|_W\) is nonzero. The nonconstant projective curve of decomposable forms \([\Theta]\) cannot lie in a finite set, ruling out \(\dim W=2\). For dimension three the quadratic form must be nonsingular, since on a union of two projective lines a connected holomorphic curve lies in a single line, contradicting the definition of \(W\).

Choose a point where the conic coordinate \(t\) of \([\Theta]\) is regular along the leaf. All choices can be made smoothly on a smaller transverse chart. Indeed three fixed evaluations give a basis of \(W\), and one can reduce the nonsingular complex symmetric form to a fixed one by smooth local changes of basis. Parametrize the conic by the three homogeneous quadratics and use the local inverse function theorem to take \(t\) as leaf coordinate. Changes of leaf coordinate affect the transverse derivatives by tangent vectors, which do not contribute to the defining determinant. By the factorization in (7) of [the companion proof](plucker.md) we have
\[
 \Theta=\phi(t,b)(e_1+t e_3)\wedge(e_2+t e_4),\qquad
 F_t=\phi(t,b)(f(t)A+g(t)B),
 \tag{1}
\]
where \(e_1,\ldots,e_4\) is a basis of complex transverse covectors, \(A,B\) span the tangent plane and \(f,g\) are independent polynomials of degree at most two. The last assertion follows by applying the linear map from \(W\) to the tangent span. Here and below the polynomials and the bases may depend smoothly on \(b\), and \(\phi\ne0\) on the original chart. A projective coordinate change in \(t\) preserves this description, since both homogeneous quadratics and the two linear factors transform with the common denominator squared.

Write \(F=C+XA+YB\) for scalar functions \(X,Y\), where \(C,A,B\) depend only on \(b\). Complete \(A,B\) by a third vector, and write \(W^1,W^2,W^3\) for the components of \(d_b F\) in this moving basis, with \(t\) fixed. The last component is
\[
 W^3=\ell+\alpha X+\beta Y,
 \tag{2}
\]
where \(\ell,\alpha,\beta\) are the last components of \(d_bC,d_bA,d_bB\). By (1),
\[
 (f W^2-g W^1)\wedge W^3
 =c(e_1+t e_3)\wedge(e_2+t e_4),\qquad c\ne0,
 \tag{3}
\]
for a constant in \(t\) given by the inverse volume of the frame. Hence both covectors on the left belong to
\[
 E(t)=\{(v,tv):v\in\mathbb C^2\}
\]
in the displayed transverse coframe. In particular \(W^3\) is nowhere zero on the chart.

## Continuation and recurrence

We record three facts about a single plaque. Every explicit continuation of the holomorphic parametrization along a path of regular parameters still gives germs of leaves modulo \(\Gamma\). Indeed in a foliated chart each plaque is a holomorphic graph. A continued map remaining in this chart on a small connected disk satisfies the graph equations on the whole disk if it does so on any open part. This proves closedness as well as openness along the path. We can omit isolated critical points and poles and continue on any chosen branch. We will only need the continuity of the direction field at limits in the torus.

* Suppose on a sector near infinity the continuation is
\[
 F(t)=D+\sum_{k=1}^d U_k t^k+L(t)
\]
where \(L\) takes values in \(K=\operatorname{span}_{\mathbb C}\{U_k:k\ge1\}\) and \(L'(t)=O(1/t)\). Its limit set contains \(D+J\), with \(J\) the closure of \(K\) modulo the lattice. To see this, choose a ray \(t=e^{i\theta}s\) in the sector. Outside countably many exceptional angles every integral real character nontrivial on \(J\) sees a nonconstant real polynomial phase from the polynomial part. Its exponential multiplied by the phase from \(L\) has average tending to zero on \([R,2R]\), by integration by parts since the latter factor has derivative \(O(1/R)\) and the polynomial phase derivative has size comparable to \(R^{m-1}\) for some \(m\ge1\). The other characters are constant on \(D+J\). Fourier approximation now gives Haar probability on that translate as the limiting distribution. In particular, if the original plaque lies in \(D+J\), and the direction has a single limit along the ray, the original plaque must have constant tangent.
* For \(F(t)=D+t A+B/t\) with \(A,B\) independent, the limits at infinity and zero give two different directions at \(D\bmod\Gamma\). Indeed there are positive integers \(n_j\to\infty\) with \(n_j A\to0\bmod\Gamma\) by compactness of the torus, and likewise for \(B\). Use \(t=n_j\) and \(t=1/n_j\) respectively.
* Suppose \(F(t)=C+tA+y(t)B\), with \(A,B\) independent and \(y'\) rational and nonconstant. If \(y'\) grows at infinity, its polynomial primitive has degree at least two, with the remaining term having derivative \(O(1/t)\) there. The first fact applies with \(K=\operatorname{span}_{\mathbb C}(A,B)\) and limiting direction \([B]\). If \(y'\) is bounded at infinity it has a finite pole \(r\). Let \(J_B\) be the closure of \(\mathbb C B\) in \(X\). The direction is \([B]\) everywhere on \(C+rA+J_B\). In fact take \(t_j=r+\delta_j\) for positive \(\delta_j\downarrow0\) and pass to a cluster point \(p\) of the images. For a simple pole of residue \(c_0\ne0\), continuation to \(r+\delta_j e^s\) changes \(F\) by a quantity tending to \(c_0 s B\) for each fixed complex \(s\). For a pole of order \(m\ge2\) with leading coefficient \(c_0\), use \(r+\delta_j+\delta_j^m s\) to get the same limit. Thus \(\nu=[B]\) on \(p+\mathbb C B\), and by continuity on its closure, the asserted translate. However taking \(t=r+n_j\) with \(n_j A\to0\bmod\Gamma\) yields a cluster point on this same translate with direction \([A+y'(\infty)B]\). This contradiction excludes the last case.

## The transverse linear condition

View \((\alpha,\beta)\) as a pair of columns, and split the coframe into the first two and last two entries, giving two matrices \(M_0,M_1\) and vectors \(\ell_0,\ell_1\). By (2) the membership in \(E(t)\) reads
\[
 (M_1-tM_0)(X,Y)^T=t\ell_0-\ell_1 .
 \tag{4}
\]
If the determinant of this pencil is not identically zero, then \(X,Y\) are ratios of polynomials of degree at most two with a common denominator of degree at most two. On the projective line the resulting \(F\) has polar divisor of total degree at most two, by homogenization. One pole gives a polynomial after a projective change of coordinate. Two poles give \(F=D+t A'+B'/t\), where \(A',B'\) must be independent since the tangent span is two. Both cases were excluded above.

Thus throughout our open family the pencil is singular. The dimension of \(\operatorname{span}(\alpha,\beta)\) is at least one since the intersection of all \(E(t)\) is zero. Restrict to an open subchart of maximal such dimension.

If this dimension is one, write \(F=C+XA+YB\) after a basis change so \(\beta=0\), \(\alpha\ne0\). Now \(\ell,\alpha\) are independent as \(W^3\) cannot have fixed direction. Their span meets every \(E(t)\) in a line. Indeed on the original chart this follows from (2), and the incidence determinant is polynomial. Such a fixed plane must have the form
\[
 D_v=\operatorname{span}\{(v,0),(0,v)\},\qquad v\ne0.
\]
Its intersections at zero and infinity give independent generators, whose two \(\mathbb C^2\) directions must coincide by the intersection at \(t=1\). Hence \(\ell+\alpha X\) parametrizes the lines of this plane by a fractional linear \(X=X(t)\). Take \(X\) itself as projective parameter. Formula (1) gives \(dY/dX\) rational, and this is impossible by the third recurrence fact.

If the dimension is two, (4) and singularity imply that \(\operatorname{span}(\alpha,\beta)\) meets every \(E(t)\), so it is \(D_v\) again. Moreover \(\ell\in D_v\), since in the quotient by \(D_v\) the projected \(E(t)\) are distinct lines with zero common intersection. After a simultaneous basis change in the two transverse blocks, arrange \(D_v=\operatorname{span}(e_1,e_3)\). Translate the origin of the affine plane and change its basis so that (2) becomes \(W^3=e_1 X+e_3Y\). These changes are smooth in \(b\) and their coefficients are independent of \(t\). The last component of the new differential of the origin is zero, since the extra terms from differentiating the translation coefficients belong to the plane. We keep (1)–(3) with the new frame and coefficients. We obtain
\[
 W^3=h(t)(e_1+t e_3),\qquad F=C+h(t)(A+tB)
 \tag{5}
\]
where \(h(t)\) here denotes a nonvanishing scalar on our chart.

## The radial factor

Parallelism of \(F_t\) to \(f A+g B\) in (5) gives
\[
 L:=h'/h=f/(g-tf).
 \tag{6}
\]
The denominator is not identically zero, since otherwise \(h=0\). Write \(D_i\) for the complex transverse vectors dual to \(e_i\), and \(H_i=(D_i h)/h\). Then \(H_i'=D_iL\) is rational. Equation (3) gives the coefficients of \(f W^2-g W^1\) in positions 2 and 4 as \(c'/h,c't/h\) for some \(c'\ne0\) independent of \(t\). Differentiating (5) at fixed \(t\), the \(D_i h\) term in those coefficients is \((tf-g)h H_i\), with the other terms polynomial or \(h\) times polynomial. Thus
\[
 H_2=a h^{-2}+b_2 h^{-1}+c_2,\qquad
 H_4=ta h^{-2}+b_4 h^{-1}+c_4,
 \tag{7}
\]
where all displayed coefficients are rational in \(t\) and \(a=c'/(tf-g)\ne0\). Differentiate in \(t\). The coefficients of \(h^{-2}\) are \(a'-2La\) and \(a+t(a'-2La)\), not both zero. Since the left sides have rational derivatives, this gives a nontrivial algebraic equation for \(h\) of degree at most two.

In particular \(h^2\) is rational. Indeed if the minimal polynomial has degree two, differentiate \(h^2+p h+q=0\) and subtract \(2L\) times the relation to obtain \((p'-Lp)h+(q'-2Lq)=0\). Irrationality forces \(p'=Lp\), so \(p\ne0\) would give \(h/p\) constant. Hence \(p=0\). At infinity the same analysis holds with \(s=1/t,\ \tilde h=t h,\ \tilde A=B,\ \tilde B=A\) and the transverse blocks exchanged. Thus all orders of \(h\) at finite points and of \(\tilde h\) at infinity belong to \(\tfrac12\mathbb Z\).

We next show that none of these orders is positive. For rigor concerning parameter derivatives restrict once more to an open transverse subchart where the number of distinct projective roots of the homogeneous cubic \(g-tf\) is maximal. The roots then move smoothly with locally constant multiplicities, as in [the root argument](plucker.md). In the infinity chart use the polynomial \(-s^3(g(1/s)-s^{-1}f(1/s))\), from exchanging the two components in (1). Every zero or pole of the corresponding radial factor lies among these roots by (6). As the logarithmic derivative of a square root of a rational function, \(L\) has at most simple poles with half-integral residues. These residues at moving roots are locally constant by contour integration, including removable cases with residue zero. Consequently near each finite root \(r(b)\),
\[
 H_i=-\frac{\operatorname{res}_{r} L\ D_i r}{t-r}+O(1).
 \tag{8}
\]
For example subtract the simple polar term from \(L\), integrate the holomorphic remainder on a small disk and match a branch continued from the original chart. This gives (8) with smooth \(b\)-dependence, or one can integrate \(D_iL\) directly. The same holds in the infinity chart.

If \(h\) tends to zero there, the term \((tf-g)hH_2\) stays bounded because \(g-tf\) vanishes at the root. The remaining terms of the second coefficient of \(f W^2-g W^1\) are bounded as well. Yet (3) requires that coefficient to be \(c'/h\). This contradiction applies also at infinity by interchanging the blocks and \(A,B\). All these identities need only be continued as scalar holomorphic identities on paths avoiding the finite singular set.

Finally the sum of orders, counting the order of \(th\) at infinity, is \(-1\), by the divisor identity for the rational function \(h^2\). With no zeros we have either a single simple pole or two half-order poles. The description \(F=C+h(A+tB)\) transforms under \(t=(a_1s+a_2)/(a_3s+a_4)\) by taking \(h_{\rm new}(s)=h(t(s))/(a_3s+a_4)\) and making a constant linear change of \(A,B\), so these orders are intrinsic. For a simple pole move it to infinity. Then \(h^2\) is constant in the affine chart, giving an affine line. For two half-order poles move them to zero and infinity. Then \(h^2=c_1/t\) with \(c_1\ne0\). Setting \(t=u^2\) gives \(F=C+A'/u+B'u\), excluded by recurrence. This disposes of the final planar possibility.

Each leaf is now locally an affine line. Its entire affine extension in \(\mathbb C^3\) projects into the corresponding leaf by continuation of graph equations. This proves the statement.

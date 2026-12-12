# A rank-one balanced projector cannot have a leaf spanning three complex directions

## Proposition

Let \(X=\mathbb C^3/\Gamma\) have an arbitrary full lattice and a fixed constant Hermitian inner product. Let \(\nu:X\to\mathbb P^2\) be a smooth field of complex lines. In an orthonormal frame take any local unit lift \(v\) of \(\nu\). Suppose
\[
 \sum_j\partial_{z_j}(\bar v_i v_j)=0 \qquad (1\le i\le 3).
 \tag{1}
\]
Then \(\nu\) is tangent to a smooth foliation by complex curves. On every leaf, the complex span of the tangent lines in the parallel trivialization has dimension at most two.

This is a consequence of balance alone. For [#99](../../../problem.md), it applies when the balanced matrix, in the convention of row divergence, is \(aI+b(\bar v_i v_j)\) with constant \(a,b\), \(b\ne0\). No global unit lift or common invariant complex plane is assumed. The proposition leaves the case of two-dimensional span to a separate argument.

## Transverse volume and polarization

Write \(\Omega=dz_1\wedge dz_2\wedge dz_3\) and
\[
 \gamma=(\iota_v\Omega)\wedge\overline{\iota_v\Omega}.
\]
This real four-form is global, is closed by (1) and its conjugate, and has kernel precisely the real plane underlying \(\nu\). Closedness gives integrability of its kernel by Cartan's formula. Every leaf has complex tangent spaces, so is a complex curve. Locally the leaves can be written as graphs over a fixed complex coordinate by the inverse function theorem, and complex linearity of the graph differentials gives holomorphicity. The graph functions depend smoothly on four transverse real coordinates.

Lift a foliated chart to a map \(F(z,b)\in\mathbb C^3\), holomorphic in \(z\) and smooth in \(b\in\mathbb R^4\). The pullback of \(\gamma\) is a transverse volume form \(\gamma_b\) independent of \(z\). Set \(V=F_z\) and
\[
 \Theta(z,b)(\xi,\eta)=\Omega(V,d_b F(\xi),d_b F(\eta)).
\]
Thus \(\Theta\) is holomorphic in \(z\), and
\[
 \Theta\wedge\Theta=0,\qquad
 \Theta\wedge\bar\Theta=\|V\|^2\gamma_b.
 \tag{2}
\]
For fixed \(b\), let \(Q(\xi,\eta)=\xi\wedge\eta/\gamma_b\) on complex transverse two-forms. The Hermitian form \(h(\xi,\eta)=Q(\xi,\bar\eta)\) has signature \((3,3)\), as seen by pairing complementary basis two-forms. Polarizing (2) gives
\[
 h(\Theta(z,b),\Theta(w,b))=\langle V(z,b),V(w,b)\rangle.
 \tag{3}
\]
Here the inner product is linear in the first entry. For instance, expand both sides in powers of \(z-z_0,\overline{w-z_0}\). The diagonal determines every coefficient.

Suppose the tangent lines along one leaf span \(\mathbb C^3\). They span it already on each plaque by holomorphic continuation. Choose a plaque where their projective map has nonzero derivative. After shrinking the transverse chart, three fixed values of \(z\) give a basis of tangent vectors on every nearby plaque. By (3) their three images span a positive three-plane \(W_b\). Its Hermitian orthogonal complement is negative definite. Thus the complex-linear isometry \(T_b:\mathbb C^3\to W_b\) defined on the basis satisfies
\[
 \Theta=T_b V
 \tag{4}
\]
everywhere on the chart. Indeed the difference is orthogonal to \(W_b\) and has zero Hermitian square. The map \(T_b\) depends smoothly on \(b\).

The restriction of the complex bilinear \(Q\) to \(W_b\) is nonsingular. A vector in its kernel there would be \(h\)-orthogonal to the positive three-plane \(\overline{W_b}\). Hence the tangent lines lie on the nonsingular conic \(Q(T_b V,T_b V)=0\).

## Variation of the conic

Choose a smoothly varying \(A=A(b)\in\mathrm{GL}(3,\mathbb C)\) sending the standard conic to this conic. Such a local choice follows by orthogonalizing for the nonsingular complex symmetric form starting from a basis at one point, with local choices of square roots. Write \(\eta(u)=(1,u,u^2)^t\). Where the tangent map has nonzero derivative along the leaf we may reparametrize the family by the conic coordinate \(u\), holomorphic along each leaf. Then
\[
 F_u=A\eta(u)/Y,\qquad Y\ne0 .
 \tag{5}
\]
Both (2) and (4) persist with \(V=F_u\) since a change of longitudinal coordinate only adds multiples of \(F_u\) to the transverse derivatives and rescales both sides of (4) equally.

At fixed \(u\) write \(B=A^{-1}d_b F\), a column of three complex transverse one-forms, and put
\[
 R=B^2-uB^1,\qquad S=B^3-2uB^2+u^2B^1 .
\]
Here upper labels indicate entries. Expanding (4) gives
\[
 R\wedge S=\Psi(u):=(\det A)^{-1}T_b A\eta(u).
 \tag{6}
\]
For all finite \(u\), \(\Psi(u)\wedge\overline{\Psi(u)}>0\) in the orientation of \(\gamma_b\). This statement follows from the positive isometry on all of \(\mathbb C^3\), including values of \(u\) outside the original chart.

Write \(\Psi=\Psi_0+u\Psi_1+u^2\Psi_2\). The relation \(\Psi\wedge\Psi=0\) is polynomial. Also \(\Psi_0\wedge\Psi_2\ne0\) by nonsingularity of \(Q|_{W_b}\), since \(\Psi_0\) pairs to zero with \(\Psi_0,\Psi_1\). Consequently there is a complex basis \(a_1,a_2,c_1,c_2\) of the complexified transverse cotangent space such that
\[
 \Psi=E_1\wedge E_2,\qquad E_j=a_j+u c_j .
 \tag{7}
\]
Indeed choose \(a_1,a_2\) with \(\Psi_0=a_1\wedge a_2\). The middle coefficient is mixed between this plane and the complementary plane of \(\Psi_2\), since it wedges to zero with each extreme coefficient. Write it uniquely as \(a_1\wedge c_2+c_1\wedge a_2\) with \(c_i\) in that complementary plane. The identity \(\Psi_1^2+2\Psi_0\wedge\Psi_2=0\) gives \(c_1\wedge c_2=\Psi_2\). These choices can be made smoothly in \(b\). Denote by \(\mathcal E(u)\) the plane of \(E_1,E_2\). Positivity implies
\[
 \mathcal E(u)\cap\overline{\mathcal E(u)}=0.
 \tag{8}
\]

## A polynomial of degree eight

Write \(M=A^{-1}d_b A\). A prime denotes the derivative in \(u\) at fixed \(b\). From (5),
\[
 B'=\frac{M\eta}{Y}-\frac{\eta\,d_bY}{Y^2},
 \quad R'=\frac{q_1}{Y}-B^1,\qquad
 S'=\frac{q_2}{Y}-2R,
\]
where
\[
 q_1=(M\eta)^2-u(M\eta)^1,\qquad
 q_2=(M\eta)^3-2u(M\eta)^2+u^2(M\eta)^1 .
\]
In particular \(q_2\) has degree at most four. Let \(E=(E_1,E_2)^t,\ C=(c_1,c_2)^t\), and write
\[
 R=\rho E,\quad S=\sigma E,\quad
 q_2=Q_0(u) E+L(u) C
\]
using rows of length two. Write \([v,w]=v_1w_2-v_2w_1\) for the row determinant. Here \(Q_0\) has degree at most four and \(L\) degree at most five, since replacing \(a_j\) by \(E_j-u c_j\) gives \(L=L_0-uQ_0\) with \(\deg L_0\le4\). From \(S'=\sigma'E+\sigma C\) and (6),
\[
 \sigma=\frac{L}{Y},\qquad
 \rho=\frac12\left(\frac{Q_0}{Y}-\left(\frac{L}{Y}\right)'\right),\qquad
 1=[\rho,\sigma].
 \tag{9}
\]
The term containing \(Y'\) drops out of the determinant. Hence
\[
 \boxed{\quad
 Y^2=P(u):=\frac12\left([Q_0,L]-[L',L]\right).\quad}
 \tag{10}
\]
The polynomial is nonzero by (5). Each determinant has degree at most eight, by \(L=L_0-uQ_0\) for the first and cancellation of the two parallel leading rows for the second. Under \(u=(a x+b_0)/(c x+d)\), choose \(A_{\rm new}\eta(x)=(c x+d)^2A\eta(u)\). Then \(Y_{\rm new}=(c x+d)^4Y/(ad-b_0c)\). Thus the zero divisor of \(P\) on \(\mathbb P^1\) has degree eight, counting infinity and multiplicities. This coordinate change is allowed to vary smoothly with the transverse parameter.

A second important consequence is that **all** entries of \(B\) are rational expressions in \(u,Y\), odd under changing the sign of \(Y\). Indeed (9) determines \(R,S\), and \(B^1=q_1/Y-R'\) then determines the whole column. Derivatives preserve oddness by (10). In particular these transverse derivatives have no logarithmic part. The assertion holds again after any of the allowed coordinate changes by repeating (5)–(10) in that coordinate.

## Continuation

We only need a nonempty open transverse subchart where all root multiplicities are locally fixed. Choose a point where the number of distinct roots is maximal in the chart. Small disjoint disks around those roots retain their total multiplicities by continuity of polynomial roots in the projective line. No disk can split into several roots by maximality. Each root therefore depends smoothly on \(b\), for example by taking the mean of the roots in its disk using the logarithmic derivative on the boundary.

Take any finite path in the punctured sphere from the original chart, avoiding the roots. Formula (5) continues \(F\) by integration, with a choice of the square root continued along this path. On a small transverse subchart we may continue the family along the same paths, using local coordinates as needed. Differentiation in \(b\) commutes with integration on compact subpaths. Equations (6)–(10) hold on each continued branch by holomorphic continuation. No assertion of single-valuedness of \(F\) is needed.

These continuations, projected to \(X\), are still germs of leaves of the original line field. To see this, along a continued path the set where the germ parametrizes a plaque is open. At a limit point use a foliated graph chart over a fixed complex linear coordinate as above. On a small connected parameter disk the continued map has image in this chart. If it lies in a plaque on any smaller open set then the holomorphic graph equations of that plaque hold on the whole disk by the identity theorem. This proves closedness along the path. Thus at every regular point on a continued branch the line field is
\[
 \nu(F(x,b)\bmod\Gamma)=[A(b)\eta(x)]
 \tag{11}
\]
in the corresponding conic coordinate. In particular these points are on leaves with nonconstant tangent direction.

Fix a root of multiplicity \(m\). Move it to \(x=0\) by a smoothly varying projective coordinate. We use \(A,Y\) for the new quantities. In a sector approaching zero,
\[
 F_x=x^{-m/2}H(x,b),\qquad
 H(x,b)=A(b)\eta(x)/y(x,b),\qquad y(0,b)\ne0 ,
 \tag{12}
\]
with \(y\) a holomorphic square root of the unit part of \(P\). All series obtained by integrating (12) converge locally with smooth dependence on \(b\). In particular the series for \(d_b F\) at fixed \(x\) is obtained by termwise differentiation. For \(m\) even, the coefficient of \(\log x\) in \(F\) is independent of \(b\), since \(B=A^{-1}d_b F\) is meromorphic by (9)–(10). For \(m\) odd, \(B\) is odd in the local parameter \(\sqrt{x}\), so the integration constant in \(F\) has zero transverse derivative.

For \(m=1\) this gives \(d_b F=O(\sqrt x)\), contrary to (6) and \(\Psi(0)\ne0\). We next control the limiting direction for roots of higher multiplicity.

## A constraint from affine leaves

For \(m>2\), write
\[
 \ell(b)=[H(0,b)]=[A(b)\eta(0)].
\]
We claim \(\ell\) is locally constant. First, its real differential at any point where nonzero has rank at least two. In fact \(x^{m/2-1}F\to H(0,b)/(1-m/2)\) as \(x\downarrow0\), with transverse derivatives. Taking this same scaled limit of \(R,S\) shows that the second and third rows of \(A^{-1}d_b H(0,b)\) belong to \(\mathcal E(0)\). These rows represent the projective differential up to a nonzero scalar and a fixed choice of coordinates at the point. Each nonzero element of \(\mathcal E(0)\) has real rank two as a map to \(\mathbb C\), by (8).

For fixed \(b\), choose a sequence \(x_j\downarrow0\) so that \(F(x_j,b)\bmod\Gamma\to p\in X\). Along every bounded set of complex \(s\), (12) gives
\[
 F(x_j+x_j^{m/2}s,b)-F(x_j,b)\ \longrightarrow\ H(0,b)s .
\]
The ratio of the increment of \(x\) to \(x_j\) tends to zero. Thus (11) and continuity give the constant direction \(\ell(b)\) on the whole translate \(p+\ell(b)\) and its closure. The point \(p\) is approached by points on nonstraight leaves.

If this affine line were dense then \(\nu\) would be constant on \(X\), a contradiction. Therefore \(\ell(b)\) lies in one of countably many complex hyperplanes \(K_\xi=\ker(\partial\xi)\) for \(0\ne\xi\in\Gamma^*\). Here \(\xi\) is a real linear functional integral on \(\Gamma\). We use the elementary character description of a subtorus closure. The closure of a linear subspace modulo \(\Gamma\) is determined by the integral functionals vanishing on it. Indeed the characters integrating to one against Haar probability of the closure are exactly these functionals, and all other character integrals vanish. Fourier approximation determines that measure and hence its support.

Suppose \(d\ell\ne0\) on some nonempty open set. By Baire's theorem, after restricting this set we have \(\ell(b)\subset K\) for a fixed complex hyperplane \(K=K_\xi\). The rank observation makes the image contain an open subset \(U\subset\mathbb P(K)\). Let \(J\) be the closure of \(K\bmod\Gamma\), of real dimension at least four. Apart from countably many directions in \(\mathbb P(K)\), the closure of a line in \(K\) is exactly \(J\). Indeed each \(\xi'\) not vanishing on \(K\) singles out at most one line \(K\cap K_{\xi'}\). Let \(\pi:X\to Z=X/J\) be the quotient torus, of dimension at most two.

Consider the closed set
\[
 C_0=\{q\in Z:\ \nu\text{ is constant on }\pi^{-1}(q)
                       \text{ with value in }\mathbb P(K)\}.
\]
Closedness follows by translating fibers or using local sections. On every such fiber all integral leaves are straight, because the constant direction is tangent to that fiber and its affine translates are integral curves. For each of the nonexceptional directions in \(U\), the preceding limit point \(p\) gives \(\pi(p)\in C_0\). Moreover \(\pi(p)\in\partial C_0\), as \(p\) is approached by points on nonstraight leaves. Therefore the image of \(\partial C_0\) under its continuous common-direction map contains a dense subset of \(U\), hence all of \(U\) by compactness.

This is impossible. Locally on \(\partial C_0\) the common-direction map extends smoothly to a map from \(Z\) into \(\mathbb P(K)\), by composing a local section with \(\nu\) and projecting lines orthogonally onto \(K\) near \(\mathbb P(K)\). Cover \(\partial C_0\) by finitely many compact pieces lying in such domains. On each piece the critical image is compact of measure zero by Sard's theorem, so nowhere dense. Any regular part occurs only if \(\dim_\mathbb R Z=2\), and is covered by countably many compact subpieces in domains of local diffeomorphisms. Their images are nowhere dense as \(\partial C_0\) has empty interior. Baire's theorem excludes an open \(U\) in the image. This proves the claim that \(\ell\) is locally constant.

For \(m=3\), integration now gives \(d_b F=x^{-1/2}d_b L+O(\sqrt{x})\) with \([L]=\ell\) constant. Thus \(d_b L\) takes values in the first column line of \(A\). In \(R,S\) the contribution of that row of \(B\) carries a factor \(x\) or \(x^2\). Consequently \(R,S=O(\sqrt{x})\), again contrary to (6).

## Two compactness contradictions

At a double root the expansion is
\[
 F=L\log x+D(b)+O(x),
\]
where \(L\ne0\) is fixed. At a quadruple root the expansion is
\[
 F=L(b)/x+N\log x+D(b)+O(x).
\]
Here \(N\) is fixed and \([L(b)]\) is locally constant by the preceding argument. Rescale \(x\) by a smooth nonzero function of \(b\) to make \(L(b)=L\ne0\) fixed, absorbing the resulting constant logarithm into \(D(b)\). In both cases \(d_b F\to d_b D\), and \(A\eta(0)\) spans \(\mathbb C L\) in the resulting frame. By (6) and positivity at zero, the real-linear derivative
\[
 d_b D:\mathbb R^4\longrightarrow\mathbb C^3/\mathbb C L
 \tag{13}
\]
after projection is an isomorphism. Indeed the two normal components in that frame wedge to \(\Psi(0)\), and the wedge with their conjugates is nonzero.

For positive integers \(j\to\infty\), set \(x=e^{-j+s}\) in the double-root case and \(x=(j+s)^{-1}\) in the quadruple-root case, for \(s\) in a small complex disk. The family in the torus converges along a subsequence to
\[
 p+s L+D(b)\bmod\Gamma,
\]
where \(p\) is a subsequential limit modulo \(\Gamma\) of \(-jL\) or \(jL-N\log j\), respectively. This limiting map is open locally by (13). By (11) the line field is identically \([L]\) on the open image. Yet for fixed interior \(s,b\) the approximating points eventually belong to that same open image, where (11) would give \([A\eta(x)]\ne[L]\) for \(x\ne0\). Neither multiplicity can occur.

Finally, the only remaining divisor of degree eight is a single root of multiplicity eight. Move it to infinity. Then \(P\) is a nonzero constant in \(u\) and, for a fixed plaque, (5) integrates on \(\mathbb C\) to
\[
 F(u)=D+L_1 u+L_2 u^2+L_3 u^3
\]
with \(L_1,L_2,L_3\) complex linearly independent. For each \(0\ne\xi\in\Gamma^*\), the polynomial in \(t\) given by \(\xi(F(te^{i\theta}))\) is nonconstant except at finitely many \(\theta\). Indeed at least one of the real linear functionals \(z\mapsto\xi(z L_k)\) is nonzero. Choose a common angle outside the countable exceptional set. For every such character, the average of its exponential over \(0\le t\le T\) tends to zero, by integration by parts past the finitely many critical points of the corresponding real polynomial. Trigonometric approximation gives equidistribution in \(X\). In particular every point is approached with \(t\to\infty\), while (11) gives the single limiting line \([L_3]\). This contradicts the nonconstant tangent directions on our original plaque.

All possible root divisors have been excluded, proving the proposition.

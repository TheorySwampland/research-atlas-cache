# Excluding every pair of reverse arrows

## Theorem and notation

In the [separated family](separated.md), draw an arrow \(i\to j\) when the \(j\)-th diagonal entry of the balanced matrix varies with the \(i\)-th complex coordinate. In every solution **no two vertices have arrows in both directions**. This includes arbitrary complex off-diagonal profiles with no stationary point hypothesis. It is a statement about a separated sum, with the linear coordinates fixed throughout.

Suppose otherwise. Every profile is then everywhere nonstationary as a matrix, by [the single stationary point theorem](separated.md). Recall also that each profile has a full two-dimensional real period lattice on its complex coordinate line. Use \(z,y,t\) for the three complex coordinates. After relabeling and absorbing constants, write
\[
 H=
 \begin{pmatrix}
 a(t)+p(y)&w(t)&\bar v(y)\\
 \bar w(t)&b(t)+q(z)&u(z)\\
 v(y)&\bar u(z)&d
 \end{pmatrix},\qquad
 d=x(z)+h(y)>0 .
 \tag{1}
\]
All diagonal summands are real, and \(a,x\) are nonconstant by the arrows \(3\rightleftarrows1\). Arguments include complex conjugates. Denote the positive coupling by \(\alpha'\). Put \(X=\partial_z\partial_{\bar z}x\), \(Y=\partial_y\partial_{\bar y}h\), \(T=\operatorname{Re}(\partial_z u\,\partial_{\bar y}v)\). The \(zy\) plane equation of [the off-diagonal calculation](off-diagonal.md) has left side
\[
 (a+p)X+(b+q)Y-2T.
 \tag{2}
\]
Its right side is the plane coefficient of
\[
 \alpha'\{\operatorname{Tr}R_H^2+(\operatorname{Tr}R_H)^2\},\qquad
 R_H=\bar\partial(H^{-1}\partial H).
 \tag{3}
\]
Here \(H\) uses the row-divergence convention. The physical tangent matrix is \((\det H)H^{-t}\), explaining the trace-square term. In (3) only \(z,y\) derivatives occur. Consequently the right side is rational in the four variables of the third profile and bounded at every fixed \(z,y\) along any continuation with bounded \(H^{-1}\). Constant left and right multiplications of \(H\) do not change (3).

We use the following elementary continuation fact, including for a restriction of a profile to any subset on which \(a\) takes infinitely many distinct values. Write \(s\) for the formal variable \(\bar w\). There is a sequence of complex quadruples \(a_n,b_n,w_n,s_n\) with \(a_n\to+\infty\) on which all cleared equations (2)–(3) for all \(z,y\) hold. We may impose at the same time any finite list of polynomial equalities satisfied on the chosen subset. In fact after clearing \((\det H)^3\) the equations are polynomials of bounded degree, so a finite spanning family suffices. The projection of their common complex zero locus to the \(a\)-line contains infinitely many values and therefore contains the complement of a finite set. For an elementary justification, over \(\mathbb C(a)\) the equations generate a proper ideal, since otherwise clearing a Bézout identity would give a nonzero polynomial in \(a\) vanishing on the chosen subset. They have a common point over a finite extension by the weak Nullstellensatz. Express its coordinates as polynomials in a primitive element with rational-function coefficients. Away from finitely many poles, specialization at any root of the specialized monic minimal polynomial preserves every identity by polynomial division. This proves the fact for any number of variables used here.

## A rank-one limit

First suppose \(h\) is nonconstant. Normalize \((a_n,b_n)\) by \(N_n=\max(|a_n|,|b_n|)\) and pass to a limiting pair \((A,B)\ne(0,0)\). On the open set
\[
 U=\{A X+B Y\ne0\}
\]
the left side of the continued plane equation is unbounded. This set is nonempty by separation and periodicity.

Normalize \((a_n,b_n,w_n,s_n)\) by its largest absolute entry \(L_n\), and pass to a limiting nonzero quadruple \((\lambda,\mu,\gamma,\delta)\). The exact determinant expansion is
\[
 \det H=(a_nb_n-w_ns_n)d+a_n(qd-|u|^2)
       +b_n(pd-|v|^2)+w_n u v+s_n\bar u\bar v+O(1).
 \tag{4}
\]
All entries of the adjugate are \(O(L_n+|a_nb_n-w_ns_n|)\). If \(|a_nb_n-w_ns_n|/L_n\to\infty\) along a subsequence, the inverse stays bounded as \(d>0\), an impossibility on \(U\). Pass to a limit \((a_nb_n-w_ns_n)/L_n\to c\). Thus \(\lambda\mu=\gamma\delta\), and on \(U\)
\[
 (\lambda q+\mu p+c)(x+h)
 =\lambda |u|^2+\mu |v|^2-\gamma u v-\delta\bar u\bar v.
 \tag{5}
\]
Indeed at every point where the two sides differ the determinant has size comparable to \(L_n\) and the inverse is bounded.

We can require in (5) that \((\lambda,\mu)\ne0\), proportional to \((A,B)\). The only issue is when both vanish. In that case just one of \(\gamma,\delta\) is nonzero. If \(c\ne0\), then \(uv\) or its conjugate on \(U\) is a nonzero constant times \(x+h\). There is an open product in \(U\) on which both \(x,h\) vary. To see this, if \(A\ne0\), take a small disk where \(dX\ne0,\ dx\ne0\), and choose a point of variation of \(h\). Varying \(z\) allows \(A X+B Y\ne0\). The case \(A=0\) uses \(dY\ne0\) instead. Such disks exist since a nonconstant periodic function cannot have constant Laplacian, and \(dx\) cannot vanish on an open set where \(dX\ne0\). A sum of two nonconstant functions on a product cannot factor as a product, by taking a two-by-two determinant. Thus \(c=0\), and \(uv=0\) on \(U\).

On each open product contained in \(U\), either \(u=0\) identically on its first projection or \(v=0\) identically on its second. By a constant diagonal similarity on that product we can arrange the two formal off-diagonal entries \(w_n,s_n\) to have size at most \(1+\sqrt{|w_ns_n|}\), leaving the other entries unchanged. Indeed the rescaled index can be the second when \(u=0\), or the first when \(v=0\). When one formal entry is zero simply rescale the other. Thus the curvature expression is unchanged and the derivatives in the two varying coordinates remain fixed. If \(|a_nb_n-w_ns_n|/N_n\to\infty\), the rescaled off-diagonal entries are \(O(N_n+\sqrt{|a_nb_n-w_ns_n|})\), and (4), with vanishing cross terms, again gives a bounded inverse. Consequently after taking a subsequence \((a_nb_n-w_ns_n)/N_n\) has a finite limit. The rescaled entries are now \(O(N_n)\). The same argument gives (5) with \(\lambda=A,\ \mu=B\), and any \(\gamma,\delta\) satisfying \(\gamma\delta=AB\), since the cross terms vanish on \(U\). We have proved the stated requirement.

## One surviving diagonal direction

If only \(\lambda\ne0\) among the diagonal directions, take it to be one. Then \(U=\{X\ne0\}\times\mathbb C\). At most one of \(\gamma,\delta\) is nonzero. After conjugation if needed we have
\[
 (q+c)(x+h)=|u|^2-\gamma u v.
 \tag{6}
\]
If \(\gamma=0\), variation of \(h\) forces \(q=-c,\ u=0\) on \(X\ne0\). The same conclusion holds there at points where \(u=0\) for general \(\gamma\). Otherwise a point with \(u\ne0\) in this open set forces \(v=v_0+v_1 h\) globally. Then wherever \(u\ne0,\ X\ne0\),
\[
 q+c=-\gamma u v_1,\qquad \bar u=\gamma(v_0-v_1 x).
\]
In all cases the derivatives of \(q,u\) on \(X\ne0\) are bounded by a fixed multiple of \(|dx|\), using continuity also at the boundary of the zero set. Some maximum of \(x\) lies in the closure of \(X\ne0\), since otherwise \(x\) is harmonic near all its maxima and its maximum set is open. This would give a stationary first profile. The case with only \(\mu\ne0\) is identical after interchanging the first two coordinates.

## Two surviving diagonal directions

Suppose \(\lambda=1,\ \mu=\gamma\delta\ne0\). The relation is a null determinant
\[
 \det(D(z)+E(y))=0,\quad
 D=\begin{pmatrix}q+c&u\\\bar u&x\end{pmatrix},
 \quad E=\begin{pmatrix}\mu p&-\delta\bar v\\-\gamma v&h\end{pmatrix}.
 \tag{7}
\]
Indeed the cross terms in the product of the off-diagonal entries are \(-\gamma u v-\delta\bar u\bar v\). The matrices need not both be Hermitian. Differences of \(D\) lie in the real space of Hermitian two-by-two matrices. Differences of \(E\) are images of that space under a complex-linear isomorphism multiplying the determinant by \(\mu\). In particular the complex dimensions of the two difference spans are the real affine dimensions of the corresponding profiles, each at least two. A compactly periodic curve of values on a real affine line has a stationary point by taking an extremum.

Write \(U_1,U_2\) for the complex spans of all differences of \(D,E\), and write \(U_1',U_2'\) for the spans with the respective parameters restricted to \(\{dX\ne0\},\{dY\ne0\}\). Both latter sets are open and contain points of variation of \(x,h\) respectively. On the first set times the entire second factor, (7) holds by continuity, since \(A X+B Y\) cannot vanish on an open subset of that product. Likewise on the entire first factor times the second set. Taking differences of (7) in each variable gives
\[
 U_1'\perp U_2,\qquad U_1\perp U_2'
 \tag{8}
\]
for the nonsingular bilinear polarization of the determinant on \(2\times2\) complex matrices.

Neither primed space has dimension one. For instance, if \(U_1'\) is one-dimensional, its real generator \(N\) is Hermitian with nonzero last diagonal entry, since \(x\) varies. Normalize this entry to one. For each \(y\) the determinant in (7) vanishes on infinitely many points of an affine line in direction \(N\), so \(N\) is rank one and the whole pencil consists of singular matrices. In particular \(D(z_0)+E(y)\) shares either a kernel or an image with \(N\), for any fixed \(z_0\) in the first restricted set. This follows by making \(N\) the matrix with only the last diagonal entry one and expanding the determinant. Since the bottom-right entry is \(x(z_0)+h(y)>0\), in either case one of the two off-diagonal entries is a fixed multiple of this bottom-right entry. The other is then determined by \(\bar v,v\) being conjugate and \(\gamma,\delta\ne0\). The top-left entry is determined by the determinant. Thus \(v,p\) are, on the two alternatives, smooth functions of \(h\) with bounded derivatives on its range. The two closed alternatives cover the torus. On the dense union of their interiors this gives \(|dv|+|dp|\le C|dh|\), and hence everywhere by continuity. At an extremum of \(h\) this is a stationary second profile. Interchanging the two coordinates in (5) proves the same assertion for \(U_2'\).

By (8), both difference spans now have dimension exactly two, the primed spans equal the unprimed ones, and \(U_2=U_1^\perp\). Relation (7) holds on the entire product since its mixed difference vanishes there and it already holds on one full row and column.

Each of the two real profile images in its real affine plane must be an ellipse, including the entire ellipse. To justify this, fix the opposite parameter and consider the determinant in (7), dividing by \(\mu\) for the second profile. The real part has quadratic part the real Hermitian determinant on the corresponding plane of differences. This restriction is nonzero because the determinant on the four-dimensional Hermitian space has signature \((1,3)\), with no real isotropic two-plane. A nonstationary compact image in a smooth one-dimensional conic is open in that conic by the rank theorem and is closed by compactness, so it must be a compact component. A point or the empty conic is impossible. For a pair of lines or a repeated line, take a real linear functional nonconstant on each line. At its maximum on the image, every derivative of the map lies along a line and in the kernel of the functional, hence vanishes, also at a crossing. These cases leave only the ellipse. Its quadratic part is negative definite by the same signature.

Let \(D_c,E_c\) be the centers of these ellipses in matrix space. The determinant in (7) vanishes for opposite points of the first ellipse with the second point fixed. Subtracting gives \(D_c+E(y)\perp U_1\), including by averaging \(D_c+E_c\perp U_1\). Similarly \(D_c+E_c\perp U_2\). Since \(U_1\) is nondegenerate by negative definiteness on its real plane, the two spaces span all matrices. Thus \(D_c+E_c=0\). But the bottom-right entry \(x+h\) is positive on every pair of points, so its average over opposite pairs is positive. This contradiction proves that \(h\) must be constant.

Interchanging the vertices of the mutual pair and applying the same result, \(p\) must also be constant. We henceforth absorb them into \(x,a\), so \(x,a>0\) and the second profile is just \(v(y)\). In particular \(dv\) is nowhere zero as a real differential into \(\mathbb C\). Its image is contained in no real affine line, equivalently \(1,v,\bar v\) are linearly independent over \(\mathbb C\).

## A restriction along each mutual profile

We are reduced to
\[
 H=\begin{pmatrix}
 a&w&\bar v\\
 \bar w&b+q&u\\
 v&\bar u&x
 \end{pmatrix}.
 \tag{9}
\]
Consider **any** continuation sequence as above with \(a_n\to+\infty\). Suppress subscripts and set
\[
 l=w/a,\quad m=s/a,\quad B=b-ws/a,\quad D=b/a=lm+B/a .
\]
Then
\[
 (\det H)/a=(q+B)x-|u|^2+l u v+m\bar u\bar v-(D+q/a)|v|^2 .
 \tag{10}
\]
Every entry of \((\operatorname{adj}H)/a\) is bounded at fixed \(z,y\) by \(O(1+|l|+|m|+|B|+|D|)\). Wherever \(X\ne0\) the plane equation has unbounded left side \(aX-2T\).

First suppose \(u=0\) throughout \(X\ne0\). On this open set we may rescale \(w,s\) by diagonal similarity as before. Thus the rescaled \(l,m\) have modulus at most \(1/a+\sqrt{|D-B/a|}\). If \(\max(|B|,|D|)\) tends to infinity on a subsequence, divide (10) by this maximum. Its limit must vanish for all \(X\ne0\) and every \(y\), since otherwise the rescaled inverse remains bounded. This gives \(\beta x-d_0|v|^2=0\) for a nonzero limiting pair \((\beta,d_0)\), impossible because \(x\) varies on \(X\ne0\) and \(v\) is nonconstant. For bounded \(B,D\), take a limit and use (10) once more to get \((q+B_\infty)x=D_\infty|v|^2\) there. At any fixed \(y\) this makes \(q\) a smooth function of \(x\), giving stationarity at a maximum of \(x\) in the closure of \(X\ne0\). Hence some point there has \(u\ne0\).

All four quantities \(l,m,B,D\) must now stay bounded. Otherwise divide (10) by their diverging maximum modulus on a subsequence, obtaining
\[
 \beta x+\lambda u v+\mu\bar u\bar v-d_0 |v|^2=0
 \tag{11}
\]
for \(X\ne0\) and every \(y\), with nonzero limiting quadruple. We have \(\lambda\mu=0\) by \(lm=D-B/a\). If \(d_0=0\), independence of \(1,v,\bar v\) at a fixed \(z\) with \(u\ne0\) contradicts nontriviality. Otherwise \(|v|^2\) is an affine combination of \(1,v,\bar v\). Its two linear coefficients must be conjugate by reality and independence. Since one of them is zero, both vanish, making \(|v|^2\) a positive constant. Equation (11) then contradicts variation of \(x\).

Pass to any finite limit, using the same letters for limits. Equation (10) now gives
\[
 (q+B)x-|u|^2+l u v+m\bar u\bar v-lm|v|^2=0
 \tag{12}
\]
whenever \(X\ne0\). If exactly one of \(l,m\) is nonzero this contradicts the same independence. If both are nonzero, the unique expression of \(|v|^2\) as an affine combination of \(1,v,\bar v\) gives constant \(u\) and \(q\) a function of \(x\) on this open set. Again a maximum in its closure gives a stationary first profile. Consequently the only possibility is
\[
 l,m,D\to0,\qquad
 b-ws/a\to B_*,\qquad
 q=|u|^2/x-B_*\quad\text{on }X\ne0 .
 \tag{13}
\]
The real constant \(B_*\) is fixed uniquely by the last equation, so does not depend on the subsequence or on any additional polynomial equations imposed in the continuation.

The same argument interchanging \(1,3\) shows \(b=|w|^2/a+C_*\) on the open set where \(\partial_t\partial_{\bar t}a\ne0\). Choose a continuation sequence from this latter open set, on which \(a\) takes infinitely many values, imposing \(ab-ws=C_*a\). By (13) we have \(C_*=B_*\). Thus on our sequence, at every point with \(X\ne0\),
\[
 b+q=ws/a+|u|^2/x,\qquad
 \det H=w u v+s\bar u\bar v-(ws/a+|u|^2/x)|v|^2 .
 \tag{14}
\]
This also holds on the product of the two original open sets of nonzero Laplacians with the entire \(y\)-factor. Positive definiteness there implies \(u\ne0\) wherever \(X\ne0\), and \(v\ne0\) everywhere. Indeed with \(u=0\) or \(v=0\) the actual determinant in (14) is nonpositive.

## The remaining singular inverse

Use (14) to estimate the actual curvature-square expression even when \(H^{-1}\) can grow. The following calculation is on open subsets of \(X\ne0\) with the first and second variables varying. Reorder the indices \(1,3,2\) and put
\[
 K=\begin{pmatrix}a&\bar v\\ v&x\end{pmatrix},\qquad
 U=K^{-1}(w,\bar u)^t,\qquad V=(s,u)K^{-1},\qquad
 e=(\det H)/(\det K).
\]
For a nonzero scalar \(r\) write \(P(r)=i\partial\log r\wedge\bar\partial\log r\), using only derivatives of local logarithms. A potential for the expression in braces in (3), under \(i\partial\bar\partial\), is
\[
 \Pi_K+P(e)+P(\det H)+2i e^{-1}\partial V\wedge K\bar\partial U .
 \tag{15}
\]
The last term contracts the row, matrix and column. Here
\[
 \Pi_K=P(a)+P(x-|v|^2/a)
    +2i\frac{a}{x-|v|^2/a}\partial(v/a)\wedge\bar\partial(\bar v/a).
\]
For verification use the [triangular Bott–Chern formula](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/positive-potential.md) for the block factorization
\[
 H=\begin{pmatrix}I&0\\ V&1\end{pmatrix}
   \begin{pmatrix}K&0\\0&e\end{pmatrix}
   \begin{pmatrix}I&U\\0&1\end{pmatrix}
\]
in the indicated order. The lower-left logarithmic derivative of the first factor is \(\partial V\). After the inner factorization \(K=b_K^\dagger a_K b_K\) it becomes \((\partial V)b_K^\dagger\) before diagonal scaling, so contraction with the diagonal produces \(b_K^\dagger a_K b_K=K\) in the last term of (15). The trace-square term supplies \(P(\det H)\). The formula holds first on positive Hermitian matrices. With the \(z,y\) derivatives taken, it is rational in the entries and their jets, so it continues to the complex values of \(a,b,w,s\) wherever the denominators are nonzero. Equivalently fix the actual functions of \(z,y\) and vary these four parameters from a positive open set before complexification.

If \(r_n=\max(|w_n|,|s_n|)\to\infty\) on a subsequence, we know \(r_n/a_n\to0\). After normalization by \(r_n\), (14) gives a limiting determinant
\[
 D_1=\lambda u v+\mu\bar u\bar v,\qquad (\lambda,\mu)\ne0.
\]
For fixed \(z\) with \(X\ne0\) this is nonzero somewhere by independence. On a small product where it is nonzero the convergence is smooth, \(\det K/a\to x\), and the first three terms of (15) are bounded with any fixed number of derivatives. The first entries of \(U,V\) and their derivatives are \(O(r_n/a_n)\), the second entries and their derivatives bounded. Thus after division by \(a_n\) the last term of (15) is
\[
 O\big((1+r_n^2/a_n)/r_n\big)=o(1)
\]
also with two derivatives. The right side of the plane equation divided by \(a_n\) therefore tends to zero, whereas the left side tends to \(X\ne0\).

We may now assume \(w_n\to w_0,\ s_n\to s_0\). On \(X\ne0\) define
\[
 D_0=w_0 u v+s_0\bar u\bar v-(|u|^2/x)|v|^2 .
\]
For each such fixed \(z\), \(D_0\) cannot vanish for all \(y\). Otherwise \(1/v\), a nonstationary periodic function, takes values on a real affine line or a point, by division by \(|v|^2\) and \(u\ne0\). On every small product where \(D_0\ne0\), \(\det H\to D_0\), \(ae\to D_0/x\), the first entries of \(U,V\) are \(O(a^{-1})\), and their second entries tend respectively to \(\bar u/x,u/x\). All these limits hold with derivatives. Dividing (15) by \(a\), only its last term survives, with limit
\[
 \frac{2x^2|\partial_z(u/x)|^2}{D_0}\, i\,dz\wedge d\bar z .
\]
The plane equation consequently gives at every fixed \(z\) with \(X\ne0\)
\[
 X=2\alpha' x^2 |\partial_z(u/x)|^2
       \partial_y\partial_{\bar y}(1/D_0)
 \qquad\text{wherever }D_0\ne0.
 \tag{16}
\]
Thus the prefactor on the right is nonzero and the Laplacian of this reciprocal is a nonzero constant.

## A reciprocal on the elliptic factor

Fix this \(z\). The smooth complex function \(D_0\) on the \(y\)-torus has the form
\[
 D_0=|v|^2\bigl(\mathcal L(1/v)-c_0\bigr),\qquad
 c_0>0,
\]
where \(\mathcal L:\mathbb C\to\mathbb C\) is real linear and \(1/v\) has nowhere zero real differential. If there are no zeros of \(D_0\), periodic integration contradicts (16).

Suppose \(\mathcal L\) has rank two. At any zero, \(dD_0\ne0\). Let \(f=D_0\) and \(\partial_y\partial_{\bar y}(1/f)=C\) where defined. Multiplication by \(f^3\) gives
\[
 2 f_y f_{\bar y}-f f_{y\bar y}=C f^3 .
\]
By continuity this holds at each zero, since the differential is nonzero. One complex derivative vanishes and the other is nonzero. Thus the real differential is invertible there and all zeros are isolated, hence finite. In a centered polar coordinate \(\rho e^{i\theta}\) near such a zero,
\[
 1/f=\rho^{-1} c_1 e^{\pm i\theta}+A(\theta)+O(\rho).
\]
The remainder has bounded radial derivative by Taylor expansion with smooth remainder after factoring out \(\rho\). Therefore the radial flux on circles tends to zero, since the first harmonic integrates to zero. Integrating the Laplacian outside shrinking disks yields \(C=0\), impossible.

If \(\mathcal L\) has rank one its image contains \(c_0\) because there is a zero. Hence \(D_0\) is real valued. Rank zero would give no zero. On any component of its nonzero set, choose the sign of \(1/D_0\) so it tends to positive infinity at the boundary. Subtract a real multiple of the torus Green function with pole at a fixed boundary point so that the difference is harmonic on the component. Such a function has constant nonzero Laplacian off the pole and logarithmic growth there, by the logarithmic fundamental solution and a smooth Poisson correction. The difference still tends to positive infinity at all boundary points, since at the pole \(|D_0|\) is at most a constant times distance. It would attain an interior minimum, impossible for this harmonic function. This rules out (16) in the remaining case and completes the proof.

## Consequence

When all three diagonal entries are nonconstant, each vertex has at least one incoming arrow. With no mutual arrows there are at most three arrows. The only such directed graph is the directed three-cycle. In particular each vertex then has exactly one varying diagonal component, with a possibly varying complex off-diagonal entry in the same profile.

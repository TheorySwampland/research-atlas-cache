# Constant diagonal and separated complex off-diagonal profiles

## Theorem

In the [separated setting](separated.md) on any complex three-torus, suppose the diagonal of the balanced matrix \(H\) is constant. Then the metric is constant for every positive coupling. Here we allow arbitrary complex off-diagonal profiles, without any stationary point assumption.

To normalize the diagonal entries \(d_1,d_2,d_3>0\), use \(z'_j=\lambda_j z_j\) with \(\lambda_j=\sqrt{d_1d_2d_3/d_j}\). In these coordinates \(H'=(\prod\lambda_j)^{-1}\operatorname{diag}(\lambda_j)H\operatorname{diag}(\lambda_j)\). By balance and separation, as in the companion proof, we can therefore write
\[
 H=\begin{pmatrix}
 1&w&\bar v\\
 \bar w&1&u\\
 v&\bar u&1
 \end{pmatrix},
 \qquad u=u(z_1,\bar z_1),\quad v=v(z_2,\bar z_2),\quad w=w(z_3,\bar z_3).
 \tag{1}
\]
The profiles are smooth and individually periodic with two independent real periods. We use \(G=\operatorname{adj}H\) for the matrix in \(\omega=i\sum G_{pq}\,dz_p\wedge d\bar z_q\) and \(g=G^t\) for the physical column metric. The gauge curvature is zero.

If \(w\) is constant, the anomaly component with holomorphic indices \(1,2\) and antiholomorphic indices \(1,3\) has zero curvature side. Up to sign its left side is
\[
 \partial_1\partial_{\bar1}G_{23}-\partial_2\partial_{\bar1}G_{13}
 =-\partial_1\partial_{\bar1}u ,
\]
since \(G_{23}=\bar w\bar v-u\) and \(G_{13}=wu-\bar v\). Thus \(u\) is constant, and cycling gives constancy of all profiles. Henceforth suppose all three are nonconstant.

## A restriction on pairs of derivatives

Use the abbreviations
\[
 a=\partial_1u,\quad \tilde a=\partial_{\bar1}u,\quad
 A=a\tilde a,\quad P=\partial_1\partial_{\bar1}u,\qquad
 b=\partial_2v,\quad \tilde b=\partial_{\bar2}v,\quad
 B=b\tilde b,\quad Q=\partial_2\partial_{\bar2}v .
\]
The tilde denotes the other derivative of the same complex function. Consider the real-valued function
\[
 T(z_1,z_2)=\operatorname{Re}(a\tilde b).
\]
We will prove two assertions.

* All two-by-two determinants \(\det(T(z_1^p,z_2^q))_{p,q=1,2}\) vanish.
* If the image of \(w\) has interior in \(\mathbb C\), then \(T=0\).

Both assertions also hold with the profiles cyclically permuted.

The \(12\)-plane coefficient of \(i\partial\bar\partial\omega\), with respect to \((i\,dz_1\wedge d\bar z_1)\wedge(i\,dz_2\wedge d\bar z_2)\), is \(-2T\) since \(G_{21}=uv-\bar w\). To evaluate the right side, set \(S=\bar\partial(H^{-1}\partial H)\). For \(g=(\det H)H^{-t}\) we have
\[
 R_g=(\operatorname{tr}S)I-S^t,\qquad
 \operatorname{Tr}R_g^2=\operatorname{Tr}S^2+(\operatorname{tr}S)^2 .
\]
Thus the plane equation is
\[
 T=\alpha'\left(
 \operatorname{tr}(S_{1\bar1}S_{2\bar2}-S_{1\bar2}S_{2\bar1})
 +\operatorname{tr}S_{1\bar1}\operatorname{tr}S_{2\bar2}
 -\operatorname{tr}S_{1\bar2}\operatorname{tr}S_{2\bar1}
 \right)
 \tag{2}
\]
where \(S=\sum S_{p\bar q}\,dz_p\wedge d\bar z_q\).

At fixed \(z_1,z_2\) the right side is rational in \(w,\bar w\). After clearing powers of \(\det H\) use two independent complex variables \(w,s\) in these positions. The same finite-dimensional polynomial elimination as in [the companion argument](separated.md) gives a sequence \((w_n,s_n)\), independent of \(z_1,z_2\), satisfying every cleared identity with \(w_n\to+\infty\). Explicitly, take a finite spanning set of the uniformly bounded degree polynomials. Unless all vanish identically, they have a common divisor of positive degree in \(s\) over \(\mathbb C(w)\), since otherwise clearing a Bézout identity would give a nonzero polynomial in \(w\) vanishing on its infinite image. Specialize this divisor and all quotients away from finitely many \(w\) and take any root in \(s\). If the image of \(w\) has interior, all the polynomials vanish identically by the invertible change from \(w,s\) to real and imaginary parts on \(s=\bar w\). We may then take \(w_n=s_n=n\).

Along a subsequence either \(|s_n|\to\infty\) or \(s_n\to c\in\mathbb C\). In the first case \(H^{-1}\to e_3e_3^t\) by the Schur complement of the \(12\) block. This limit is smooth in \(z_1,z_2\) locally, directly by the rational formula. The limiting connection in these two variables has image in the third line and vanishes on it because \(H_{33}=1\). The same holds for its curvature coefficients, so the right side of (2) tends to zero. This proves the second assertion and suffices also for the first in this case.

In the finite case, wherever \(D=c-uv\ne0\), the limiting inverse is supported on rows \(1,3\) and columns \(2,3\), with this block equal to
\[
 K^{-1},\qquad K=\begin{pmatrix}c&u\\v&1\end{pmatrix}.
\]
Indeed one can move the large entry \(w_n\) to the first diagonal position by swapping columns, then take the Schur complement. The convergence again holds locally with derivatives in the first two coordinates. Thus the limiting \(H^{-1}\partial H\) in these coordinates has image in the \(13\) subspace and restricts to \(K^{-1}\partial K\) on it. Traces in (2) may all be computed on that subspace.

Put
\[
 U=\frac1D\begin{pmatrix}0&1\\0&-v\end{pmatrix},\qquad
 V=\frac1D\begin{pmatrix}-u&0\\ c&0\end{pmatrix}.
\]
The restricted connection has entries \(aU,bV\) in the two base directions. Its curvature entries in the order \(1\bar1,2\bar2,1\bar2,2\bar1\) are
\[
 -(P+vA/D)U,\qquad -(Q+uB/D)V,\qquad
 a\tilde b\,VU,\qquad b\tilde a\,UV .
\]
Using \(\operatorname{tr}(UV)=c/D^2\), \(U^2=-vU/D\), \(V^2=-uV/D\), equation (2) becomes
\[
 \frac{T}{\alpha'}=
 \frac{c+uv}{(c-uv)^3}\left((c-uv)PQ+uPB+vQA-AB\right).
 \tag{3}
\]
For \(c=0\) the right side is \((P/u-A/u^2)(Q/v-B/v^2)\) wherever \(uv\ne0\). All two-by-two determinants there vanish. The same follows everywhere by continuity, since on the interior of the zero set of either profile the relevant row or column is zero.

## Cancellation of the moving pole

Suppose \(c\ne0\). We prove that (3) forces \(T=0\). Work first on the product of the two open sets where \(uA\ne0\) and \(vB\ne0\). Both sets are nonempty. Otherwise, for example, wherever \(du\ne0\) and \(u\ne0\), either \(\partial_1u\) or \(\partial_{\bar1}u\) is nonzero and the other vanishes on a neighborhood. Then \(P=0\) there, and also on the interior of the critical set or of the zero set. By continuity \(P=0\) everywhere, contrary to nonconstancy and periodicity. The same reasoning applies to \(v\).

On this product set write \(p=P/A,\ q=Q/B\). After division by \(AB\) the right side of (3) is
\[
 \mathcal K=
 \frac{c+uv}{(c-uv)^3}\left((c-uv)pq+u p+v q-1\right).
 \tag{4}
\]
Its columns are contained in a fixed complex span of at most two functions of \(z_1\), namely \(a/A,\bar a/A\), wherever (4) holds. This follows from \(T=(a\tilde b+\bar a\overline{\tilde b})/2\). We always omit \(uv=c\) when evaluating this formula.

First \(p\) is a rational function of \(u\) on this open set, away from at most finitely many \(u\)-values. Indeed take three columns with distinct nonzero values \(v_1,v_2,v_3\), and a nonzero constant linear relation among their coefficient pairs in the displayed span. The resulting relation in (4) has the form \(r(u)p+s(u)=0\) with rational \(r,s\). The coefficient of \(p\) in column \(j\) is
\[
 \frac{c+uv_j}{(c-uv_j)^3}\big((c-uv_j)q_j+u\big),
\]
which has a third-order pole at \(u=c/v_j\), distinct from the other two. Hence \(r\) cannot vanish identically. This proves the assertion. Interchanging roles gives \(q\) rational in \(v\) in the same sense.

Regard (4) now as a rational function of two independent complex variables \(u,v\), substituting those rational functions \(p(u),q(v)\). For all but finitely many of the attained \(v\)-values the apparent pole in \(u\) at \(c/v\) must cancel completely. Otherwise take three distinct values with such poles, avoiding the fixed poles of \(p\) and \(q\). The corresponding three rational columns are linearly independent by their distinct poles, yet the preceding column-span argument supplies a relation at infinitely many \(u\)-values. That would be an identity of rational functions, a contradiction. Since there are infinitely many attained values, the cancellation conditions hold identically as rational identities in \(v\).

Put \(L(u)=u p(u)\), \(M(v)=v q(v)\). The bracket in (4) is now
\[
 \left(\frac{c}{uv}-1\right)L(u)M(v)+L(u)+M(v)-1 .
\]
Vanishing of this bracket and its first \(u\)-derivative at \(uv=c\) gives
\[
 M(c/u)=1-L(u),\qquad uL'(u)=L(u)(1-L(u)).
\]
Besides the constant solutions \(L=0,1\), we get \(L=u/(u+d)\), \(M=dv/(c+dv)\) for a nonzero constant \(d\), by differentiating \(L/(1-L)\). In every case the bracket vanishes identically. Therefore \(T=0\) on the product under consideration by continuity. Removing finitely many values creates no open exceptions there since both profiles have nonzero differentials.

For completeness, on the interior of the complement of \(uA\ne0\) we have \(A=P=0\) by the local holomorphic or antiholomorphic argument above. Thus (3) gives zero there as well wherever \(uv\ne c\), and likewise for \(vB\). These interiors and the preceding open sets together are dense in each factor. The equality extends by continuity, since on any open product with \(uv=c\ne0\) both profiles are locally constant and \(T=0\) anyway. This proves both assertions on pairs of derivatives.

## Stationary points

For two nonconstant profiles \(u,v\), both \(a\) and \(\tilde b\) are nonzero as functions by periodicity. The first assertion implies that at least one of \(a,\tilde b\) takes its values on a fixed real line in \(\mathbb C\). Otherwise choose two real-linearly independent values of each. The real bilinear form \((a,\tilde b)\mapsto\operatorname{Re}(a\tilde b)\) is nonsingular on \(\mathbb R^2\), giving a nonzero two-by-two determinant. If \(T=0\), both derivatives take values on such lines.

We use two elementary facts about a nonconstant smooth doubly periodic complex function \(u\).

* If one complex derivative takes values in a real line and \(u\) has no stationary point, then \(u\) has image with interior. The derivative has mean zero, so vanishes somewhere. The opposite derivative there is nonzero. The real Jacobian \(|\partial u|^2-|\bar\partial u|^2\) is therefore nonzero.
* If each complex derivative takes values in a real line, \(u\) has a stationary point. Rotate the independent complex coordinate and multiply \(u\) by a constant phase to make both derivatives real. The function then has the form \(F(x)+iG(y)\) with \(F,G\) real functions of one real variable each. They are periodic by the projected periods and have simultaneous critical points on the universal cover.

If two of the three profiles have stationary points, freeze their variables at those points. The mixed component calculation of [the separated proof](separated.md) makes the third profile harmonic, contradicting our assumption that all three are nonconstant. We may therefore choose two profiles without stationary points, named \(u,v\) by a cyclic relabeling. The first assertion for this pair gives a real line for at least one of \(a,\tilde b\). Thus at least one of \(u,v\) has image with interior. By the second assertion applied cyclically, the other has one derivative in a real line as well, so also has image with interior. Applying the second assertion to both open images gives real lines for \(\tilde a\) and \(b\). Combined with the earlier line for \(a\) or \(\tilde b\), one of \(u,v\) has both derivatives in real lines, giving a stationary point after all. This contradiction proves the theorem.

## An algebraic obstruction for general separated profiles

Here the diagonal may vary. In the [general separated family](separated.md), each profile \(M_i\) is supported on its complementary Hermitian two-by-two block after absorbing constants into \(H_0\). If a solution is nonconstant, **each** such profile has image in the zero set of a nonzero real polynomial of degree at most seven in the four real entries of its block. This necessary condition does not require stationary points or finite Fourier support.

For a proof consider the third profile as a variable block. In general (1) has diagonal \(h_1,h_2,h_3\) instead of \(1,1,1\), with \(h_i\) depending additively on the two coordinates other than \(z_i\). For the fixed \(12\) plane the left side of the anomaly is now
\[
 h_1\Delta_1 h_3+h_2\Delta_2 h_3-2T,
 \quad \Delta_j=\partial_j\partial_{\bar j}.
\]
This follows by the same cofactor expansion as above. It is affine in the third block. With \(d=\det H\), \(J=\operatorname{adj}H\), and \(X_i=\partial_i H\), \(Y_j=\partial_{\bar j}H\), the curvature of \(H\) has coefficients
\[
 S_{i\bar j}
 =\frac{\operatorname{tr}(JY_j)JX_i}{d^2}
 -\frac{\partial_{\bar j}(JX_i)}{d}.
\]
In the alternating expression on the right of (2) the product of two double-pole terms cancels identically, since each of them separates as a scalar in \(j\) times a matrix in \(i\). Thus clearing \(d^3\) suffices. In the four real entries of the third block, \(d,J\) have degree at most two, and \(X_i,Y_j\) and their derivatives for \(1\le i,j\le2\) are constant. The cleared curvature contribution has degree at most six. The whole equation has degree at most seven.

If the third profile satisfies no nonzero polynomial relation of this degree, the cleared identity is a polynomial identity for every value of the block, by taking real and imaginary parts. Varying each of \(h_1,h_2\) separately towards \(+\infty\) from a realized value keeps the inverse bounded. This forces \(\Delta_1 h_3=\Delta_2 h_3=0\). Thus \(h_3\) is a positive constant, which we can normalize to one by a constant rescaling of coordinates. Proceed as for (2), with arbitrary complex substitutions for \(w,\bar w\). Sending both to infinity first gives \(T=0\). Holding \(\bar w=c\) while sending \(w\) to infinity next gives (3) for every \(c\) with \(c\ne uv\), since the limiting complementary block is the same \(K\) as before. Therefore
\[
 (c-uv)PQ+uPB+vQA-AB=0
\]
identically in \(c\), giving \(PQ=0\) for all \(z_1,z_2\). One of \(u,v\) must be harmonic and hence constant. Its corresponding matrix profile now has only one scalar diagonal entry that can vary, so it has a stationary point. The separated theorem then forces constancy. Cyclic permutation proves the assertion for every block.

## Two independent low-degree relations

In fact in a nonconstant separated solution, at least two of the three profiles each satisfy **two relatively prime real polynomial equations** of degree at most seven. More precisely, for the \(k\)-profile this holds whenever \(h_k=H_{kk}\) is nonconstant. If a profile fails this stronger condition, its own diagonal entry \(h_k\) is constant, the other two diagonal entries are nonconstant, and every common irreducible factor of its relations of degree at most seven depends on the off-diagonal variables.

We give the argument for \(k=3\). Write the formal matrix as
\[
 H(a,b,w,s)=
 \begin{pmatrix}
 a+p(z_2)&w&\bar v(z_2)\\
 s&b+q(z_1)&u(z_1)\\
 v(z_2)&\bar u(z_1)&d(z_1,z_2)
 \end{pmatrix},
 \qquad d=h_3>0,
\]
where \(d\) is a sum of functions of \(z_1,z_2\) separately. Here \(d\) denotes a diagonal entry, and \(p,q\) denote diagonal profiles, independently of the notation in earlier sections. The third profile has coordinates \(a,b,w,s\) with \(a,b\) real and \(s=\bar w\) on actual values. The four complex polynomial coordinates arise from the complexification of \(a,b,\operatorname{Re}w,\operatorname{Im}w\) by an invertible linear change.

Let \(\mathcal L\) be the space of all complex polynomials of degree at most seven vanishing on the third profile. By the preceding result it contains a nonzero element. If there is no common irreducible factor, choose any nonzero real element and then a real element avoiding each of its finitely many complex irreducible factors. Such a choice is possible since the real subspace spans \(\mathcal L\) over \(\mathbb C\) and a real vector space cannot be covered by finitely many proper linear subspaces. This gives the two claimed equations.

Suppose therefore that \(F\) is a common irreducible factor. It vanishes at some realized point of the profile, since otherwise dividing a nonzero element of least degree by \(F\) produces an element of still smaller degree in \(\mathcal L\). In particular every cleared \(12\)-plane equation above holds at every complex zero of \(F\), and we may use its rational version where the determinant is nonzero.

First, \(F\) cannot depend on \(a,b\) alone. Indeed we may then hold any zero \((a,b)\) fixed and send \(w=s\to\infty\). The limiting inverse is \(e_3e_3^t/d\), with smooth convergence in \(z_1,z_2\) locally. As in (2), the limiting curvature traces come from the restriction to the third line, now having the scalar connection \(\partial\log d\). In particular the right side is independent of \(a,b\). Comparing two distinct zeros of \(F\) gives
\[
 \delta a\,\Delta_1 d+\delta b\,\Delta_2 d=0,\qquad
 (\delta a,\delta b)\ne(0,0).
\]
There are such zeros since a nonconstant polynomial in two complex variables has infinitely many zeros. Separation and periodicity force at least one of the two Laplacians to vanish. Thus \(d\) depends on at most one coordinate and the limiting curvature square vanishes. If \(d\) depends only on \(z_1\), take a realized zero of \(F\) and integrate the limiting equation
\[
 (a+p(z_2))\Delta_1 d=2T
\]
over \(z_2\). The coefficient is positive and the integral of \(T\) is zero, giving \(\Delta_1 d=0\). The other case is symmetric. With \(d\) constant we can normalize it to one. At the same zero \((a,b)\), the freedom to vary \(w,s\) arbitrarily gives (3) for all \(c\), with \(T=0\), exactly as in the preceding section. Thus one profile is stationary and the solution is constant, a contradiction.

We can now assume \(F\) depends on \(s\), by replacing it if necessary by the factor obtained from complex conjugation in the four original real coordinates. Indeed this conjugation exchanges \(w,s\) and preserves \(\mathcal L\). For generic fixed complex \((b,w)\), take \(a_n\to+\infty\) and choose roots \(s_n\) of \(F(a_n,b,w,s_n)=0\). This is possible since the leading coefficient in \(s\) is a nonzero polynomial and, for those generic pairs, does not vanish identically in \(a\). Normalize \((a_n,s_n)\) by \(\max(a_n,|s_n|)\) and pass to a limiting pair \((\lambda,\mu)\ne(0,0)\).

At fixed \(z_1,z_2\) put
\[
 B=\frac{|u|^2}{d}-q,\qquad C=\frac{\bar u\bar v}{d}.
\]
By expansion in the first column,
\[
 \det H=d\{a_n(b-B)+s_n(C-w)\}+O(1).
\]
All entries of the adjugate are \(O(\max(a_n,|s_n|))\). Thus when \(\lambda(b-B)+\mu(C-w)\ne0\), the inverse stays bounded, and so does the curvature side. Dividing the plane equation by \(a_n\) forces \(\Delta_1 d=0\) there. Consequently, if \(\Delta_1 d\) is not identically zero, every point \((B,C)\) from the set where \(\Delta_1 d\ne0\) lies on one affine complex line through \((b,w)\). This holds for every generic \((b,w)\), forcing \((B,C)\) to be a single constant pair on that set. Indeed two distinct points would determine the same line for all generic pairs.

The nonzero set of \(\Delta_1 d\) is a product \(U\times\mathbb C\), by separation. If \(v\) is nonzero at some \(z_2\), fix this \(z_2\). The equation for \(C\) gives \(u\) proportional to \(d\) on \(U\), and then \(q=|u|^2/d-B\). At a maximum of the \(z_1\)-dependent part of \(d\) in the closure of \(U\), these two functions have zero differential. Such a maximum exists by the same harmonic maximum principle used in [the mutual dependence argument](separated.md). The first matrix profile would be stationary. If \(v\) vanishes identically, \(d\) must vary with \(z_2\), since otherwise the second profile has only a single real scalar entry varying. Constancy of \(B\) for all \(z_2\) now gives \(u=0\) and \(q=-B\) on \(U\), again yielding a stationary first profile at the same type of maximum. Both conclusions contradict nonconstancy by the separated theorem.

Thus \(\Delta_1 d=0\). Interchanging the first two coordinates, with the corresponding exchange of the off-diagonal variables, gives \(\Delta_2 d=0\), hence constant \(h_3\). Neither \(a\) nor \(b\) can be constant on the third profile, since such a linear relation would have to be divisible by \(F\) and we already excluded factors depending on \(a,b\) alone. Therefore \(h_1,h_2\) are nonconstant. Applying the result cyclically proves the claimed two-relation obstruction.

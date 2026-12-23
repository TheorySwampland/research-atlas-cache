# Projective orthogonal holonomy with three real variables

## Result and scope

Assume the restricted tangent Chern holonomy of a smooth solution of [#99](../source.md) preserves the complex line spanned by a nondegenerate symmetric bilinear form. Then the background is flat. On the universal cover there are constant complex coordinates in which the metric on column vectors takes the form
\[
 g=e^\phi G,\qquad G^\dagger=G>0,\qquad G^T G=I,\qquad \det G=1 .
\]
Suppose in addition that, in some such coordinates \(z_j=x_j+i y_j\), all coefficients depend on \(x\) alone. Then every normalized solution equals the reference pair at any positive coupling \(a\). There is no size or ellipticity assumption. The real-variable restriction is essential to this proof. The [orthogonal argument](../orthogonal.md) already treats constant \(\phi\) without that restriction.

## Projective normalization

Use the fixed holomorphic volume to define \(\phi\) so the metric \(e^{-\phi}g\) has constant determinant in volume frames. Its Chern connection differs by the scalar one-form \(-\partial\phi\, I\), so its restricted holonomy still preserves the given line. Its determinant holonomy is trivial. If \(P\) in that group acts by \(P^T QP=\chi(P)Q\), then \(\chi(P)^3=1\). Connectedness of restricted holonomy gives \(\chi=1\). The global reduction in [the orthogonal argument](../orthogonal.md) only uses the parallel tensor at this stage. Applying it to the determinant-normalized metric proves background flatness and gives a constant symmetric form \(Q=I\) unitary for that metric. This yields the displayed normal form. The original gauge curvature vanishes by the same flat-background HYM comparison.

On a torus cover the coefficients have a full period lattice in \(\mathbb R^6\). If they depend on \(x\) alone, the projected periods span \(\mathbb R^3\), so choose three independent projected periods. We may perform the following calculations on the resulting real three-torus without assuming any rationality of the \(y\)-directions.

## Balanced variables

For a real vector \(v\) let \(C(v)w=v\times w\), extended complex linearly. The matrix occurring in the differential form \(\omega=i\sum_{ij}K_{ij} dz_i\wedge d\bar z_j\) is \(K=g^T\). Write
\[
 u=e^{\phi/2},\qquad H=\sqrt{\det K}\,K^{-1}=uG=S+i C(b),
 \qquad S=S^T\text{ real},\quad b\text{ real}.
\]
Since \(H^TH=u^2I\) and \(C(b)^2=bb^T-|b|^2I\), positivity gives
\[
 S^2=(u^2+|b|^2)I-bb^T,\quad
 t=\sqrt{u^2+|b|^2}+u,\quad p=b/t,\quad |p|<1 .
\]
The positive square root and the scalar factor are
\[
 S=t\left(\frac{1+|p|^2}{2}I-pp^T\right),\qquad
 u=\frac{t}{2}(1-|p|^2),\qquad Sb=u b .
\tag{1}
\]

The conformally balanced equation is row divergence of \(H\) equal to zero, by expanding the cofactors of \(K\). Since \(\partial_{z_j}\) on these coefficients is \(\tfrac12\partial_{x_j}\), the real and imaginary parts give
\[
 \operatorname{div} S=0,\qquad \operatorname{curl}(t p)=0.
\]
Use real derivatives from here on, and set \(L=\nabla\log t\). Then
\(\partial_i p_j-\partial_j p_i=p_i L_j-p_j L_i\), and hence
\[
 0=t^{-1}(\operatorname{div}S)_j
 =\frac{1+|p|^2}{2}L_j
 +\sum_i p_i(\partial_jp_i-\partial_i p_j)
 -p_j\big(p\cdot L+\operatorname{div}p\big)
 =\frac{1-|p|^2}{2}L_j-p_j\operatorname{div}p .
\tag{2}
\]
In particular \(L\) is parallel to \(p\) wherever \(p\ne0\), so \(\operatorname{curl}p=0\) everywhere. Write \(p=p_0+\nabla f\) for a constant vector \(p_0\) and a real smooth periodic function \(f\). The constant vector accounts for all periods. Equation (2) eliminates the derivative of the scalar factor from the following divergence:
\[
 \operatorname{div}(u b)=
 \frac{t^2}{2}\big((1+3|p|^2)I-2pp^T\big):D^2 f .
\tag{3}
\]
Indeed \(u b=t^2(1-|p|^2)p/2\), and the contribution of \(2(1-|p|^2)p\cdot L\) in the derivative is \(4|p|^2\operatorname{div}p\). Here \(D^2\) is the real Hessian, and the colon denotes matrix contraction.

## The component of the anomaly with three imaginary directions

The following sign computation uses the [earlier mixed-torus reduction](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/mixed-torus.md) with a direct evaluation in the present variables. Put \(d^c=\tfrac i2(\bar\partial-\partial)\), so \(dd^c=i\partial\bar\partial\). As \(K=u(S-iC(b))\), the part of \(\omega\) with two \(dy\)'s is \(-2u\sum_{\rm cyc} b_1dy_2\wedge dy_3\). The coefficient of \(dy_1\wedge dy_2\wedge dy_3\) in \(d^c\omega\) is \(-\operatorname{div}(u b)\).

Use the holomorphic tangent frame and the connection matrix \(\mathcal A=g^{-1}\partial g\). The form
\[
 \operatorname{CS}=\operatorname{Tr}\left(\mathcal A\wedge d\mathcal A+\frac23\mathcal A^3\right)
\]
has differential \(\operatorname{Tr}R_g^2\). Its component with three \(dy\)'s has coefficient
\[
 \rho=-\frac i{12}\big[\operatorname{Tr}(g^{-1}d_x g)^3\big]_{123}
 =-\frac i{12}\big[\operatorname{Tr}(G^{-1}d_x G)^3\big]_{123}.
\]
Indeed the all-\(dy\) part of the connection is \(\tfrac i2\sum g^{-1}\partial_{x_j}g\,dy_j\), and \(d\mathcal A\) has no all-\(dy\) part. The trace of the wedge square of a matrix one-form is zero, so scalar multiplication of the metric does not affect this cubic trace. Anomaly now implies that \(\operatorname{div}(u b)+a\rho\) is constant, by taking its three \(dy\) and one \(dx\) components. This argument is local in the imaginary directions.

By (1) the Cayley expression is \(G=(I+iC(p))(I-iC(p))^{-1}\). Differentiating and using \(L_0 C(w)L_0^T=(\det L_0) C(L_0^{-T}w)\) for \(L_0=(I+iC(p))^{-1}\) gives
\[
 G^{-1}d_x G
 =2i (I+iC(p))^{-1} C(dp) (I-iC(p))^{-1}
 =\frac{2i}{1-|p|^2}\, C\big((I-iC(p))dp\big).
\]
The ordinary trace obeys \(\operatorname{Tr}(C(v)C(w)C(q))=-\det[v,w,q]\), and \(\det(I-iC(p))=1-|p|^2\). The six alternating terms of the wedge cube yield
\[
 \rho=\frac{4\det D p}{(1-|p|^2)^2}
     =\frac{4\det D^2 f}{(1-|p|^2)^2}.
\tag{4}
\]
The form \(\rho\,dx_1\wedge dx_2\wedge dx_3\) is the pullback of a smooth top form on the open unit ball by \(p\), so has integral zero by exactness. The divergence integrates to zero too. The constant above is therefore zero.

## Rigidity

Combining (3) and (4), the periodic function \(f\) satisfies
\[
 \frac{t^2}{2}\big((1+3|p|^2)I-2pp^T\big):D^2f
 +\frac{4a}{(1-|p|^2)^2}\det D^2 f=0 .
\]
The matrix in parentheses has least eigenvalue \(1+|p|^2>0\). At a minimum the Hessian is nonnegative, so the equation forces it to vanish. Write the determinant as \(\tfrac13\operatorname{cof}(D^2 f):D^2 f\). With coefficients from the given smooth solution this is a linear equation in \(f\), uniformly elliptic in a neighborhood of each minimum. The strong minimum principle and connectedness force \(f\) constant. Thus \(p=p_0\), and (2) gives constant \(t\). Both the normalized metric and \(\phi\) are constant by (1). The original metric is background-parallel, so its harmonic prescription gives the claimed equality.

For coefficients depending on both \(x\) and \(y\), separation into the two real balance equations in (2) is unavailable, as is the reduction to (4) of the anomaly component. This proof leaves that case open.

## Full complex variables and a first-order system

Keep the projective orthogonal hypothesis, now allowing dependence on all six real variables. The pointwise definitions \(u,H,t,p\) and (1) still apply. Use the complex derivatives \(\partial_i=\partial_{z_i}\) as a three-vector \(\boldsymbol\partial\) in dot and cross products. Let
\[
 k=\sqrt t,\qquad v=kp,\qquad
 q=k I_2+\sigma\cdot v,\qquad
 d=\frac{\boldsymbol\partial\cdot v}{k}.
\]
Here \(d\) in this section is a complex scalar and \(\sigma_j\) are the Pauli matrices in the order with
\((\sigma\cdot a)(\sigma\cdot b)=(a\cdot b)I_2+i\sigma\cdot(a\times b)\).
The matrix \(q\) is positive Hermitian with \(\det q=2u\).

Conformal balance is precisely
\[
 \sum_j(\partial_j q)\sigma_j=d q,\qquad
 \sum_j \sigma_j(\partial_{\bar j}q)=\bar d q .
\tag{5}
\]
To check this, put \(\ell=\boldsymbol\partial\log t\) and \(Y=\boldsymbol\partial\times p+\ell\times p\). Expansion of \(\sum_j\partial_j H_{ij}=0\) gives
\[
 \frac{1-|p|^2}{2}\ell-p(\boldsymbol\partial\cdot p)+(C(p)-iI)Y=0.
\]
Using \((I+iC(p))^{-1}=(I-iC(p)-pp^T)/(1-|p|^2)\), this is equivalent to
\(\boldsymbol\partial k-i\boldsymbol\partial\times v=d v\). The Pauli product formula gives the first identity in (5) and its adjoint gives the second. The two operators, acting by right and left multiplication respectively, commute. Thus
\[
 (\sigma\cdot\bar{\boldsymbol\partial}d)q
 =q(\sigma\cdot\boldsymbol\partial\bar d),\qquad
 \operatorname{Im}(\bar{\boldsymbol\partial}d)=p\times\operatorname{Re}(\bar{\boldsymbol\partial}d).
\tag{6}
\]
The last identity follows from the vector part of the first one. It does not by itself force \(d=0\).

The same product formula gives
\[
 q(\sigma\cdot b)\operatorname{adj}q=2\sigma\cdot(Hb),\qquad
 q(\sigma\cdot b)q^{-1}=\sigma\cdot(Gb).
\tag{7}
\]
These exhibit \(H\) as quadratic in \(q\) and \(G\) as the matrix of the conjugation action on traceless complex matrices.

## Finite Fourier consequence

Still allowing all six real variables and an arbitrary period lattice, assume \(q\) is a finite Fourier sum on the torus cover. If either \(d=0\) or the four Laurent polynomial entries of \(q\) have no common nonunit divisor, then every positive-coupling solution is constant.

First, under the coprime hypothesis, (5) gives a rational Laurent expression for \(d\) by taking the ratio of one left-hand entry to a nonzero entry of \(q\). The same ratio holds for all entries by cross multiplication, since Laurent identities on the real torus are polynomial identities. The reduced denominator divides each entry of \(q\) in the Laurent polynomial ring over \(\mathbb C\), so \(d\) is a Laurent polynomial. If nonzero, its support must be \(\{0\}\). Indeed in any generic real direction choose the entry of \(q\) containing a mode of maximal weight among all entries. The weight of the leading term in its product with \(d\) is the sum of the two maximal weights. By (5) this cannot exceed the maximal weight of \(q\). Thus the maximal weight of \(d\) is nonpositive in every generic direction. A constant \(d\) is zero by integrating \(dk=\boldsymbol\partial\cdot v\) on the torus, since \(k>0\).

For a nonzero real dual-lattice frequency \(m\), let \(\zeta_m\) be the complex three-vector such that \(\boldsymbol\partial e_m=i\zeta_m e_m\), where \(e_m\) is its Fourier character. Then \(\bar{\boldsymbol\partial}e_m=i\bar\zeta_m e_m\). For \(d=0\) each coefficient \(q_m\ne0\) satisfies
\[
 q_m(\sigma\cdot\zeta_m)=0,\qquad
 (\sigma\cdot\bar\zeta_m)q_m=0 .
\]
The matrix \(\sigma\cdot\zeta_m\) is nonzero and singular, so \(\zeta_m\cdot\zeta_m=0\). Its range and kernel coincide in a single complex line. Therefore \(q_m\) is a nonzero complex multiple of the orthogonal projection \(P_m\) onto the complementary line. Two such projections agree exactly when their null vectors \(\zeta\) are proportional, since a rank-one nilpotent map with prescribed common range and kernel in dimension two is unique up to scale. Also \(P_{-m}=P_m\).

Choose a generic real linear weight on the frequency space, separating all frequencies in the finite support. If the sum is nonconstant, its leading coefficient is a mode \(m\) of positive weight by Hermitian symmetry. If all nonconstant modes have the same projection, all their \((1,0)\) frequency directions are collinear. The connection form is then a matrix times a fixed \((1,0)\) covector, so \(\operatorname{Tr}R_g^2=0\). The anomaly equation gives \(i\partial\bar\partial\omega=0\) and conformal balance forces Kählerness by the integrated torsion identity. Then \(\|\Omega\|_\omega\) is constant, giving Ricci-flatness, and the torus metric is constant.

Otherwise let \(n\) be the highest mode with \(P_n\ne P_m\). It too has positive weight. By bilinearity of the polarized determinant on \(2\times2\) matrices, the leading exponent of \(\det q\) is \(m+n\). Its coefficient is nonzero because projections onto distinct lines have nonzero mixed determinant. All higher pairs have proportional projections, hence zero mixed determinant. In the same way, \((\operatorname{adj}q)\partial_j q\) has maximal weight at most that of \(m+n\), since \((\operatorname{adj}P_m)P_m=0\).

To evaluate (7) at leading order, a real orthogonal rotation sends \(\zeta_m\) to a multiple of \((1,i,0)\), since its real and imaginary parts are orthogonal of equal length. Use an orientation-preserving rotation, acting by unitary conjugation on the Pauli matrices. The latter follows directly from the Pauli product law by conjugating with \(\exp(-i\theta\,\sigma\cdot n_0/2)\) for a unit rotation axis \(n_0\). In the rotated basis \(P_m=\operatorname{diag}(0,1)\). Substitution in (7) shows that the leading coefficient of \(H^T\), at exponent \(2m\), is a nonzero multiple of \(\zeta_m\zeta_m^\dagger\). The matrix \(K=u H^T\) of \(\omega\) thus has leading exponent \(3m+n\) with this same rank-one direction. The corresponding coefficient of \(i\partial\bar\partial\omega\) is nonzero, as \((3\zeta_m+\zeta_n)\wedge\zeta_m\ne0\) in the space of \((1,0)\) covectors.

This is incompatible with the anomaly. To see the growth comparison rigorously, extend the rational identities by clearing denominators, then evaluate the characters at \(e_s=\exp(\tau\,\mathrm{weight}(s))\) as \(\tau\to+\infty\). The scalar derivatives of \(\log u\) of order one and two stay bounded by the leading term of \(u\). The entries of \(q^{-1}\partial_j q\) stay bounded by the weight estimate just proved. Their first derivatives stay bounded as well, since derivatives of Laurent polynomials do not increase maximal weight and the quotient rule gives corresponding squared denominators. By (7), \(G^{-1}\partial_j G\) acts by commutator with \(q^{-1}\partial_jq\). Thus \(R_g\) is bounded along this evaluation and \(\operatorname{Tr}R_g^2\) is bounded, whereas the left side has strictly positive leading weight. This proves the finite Fourier consequence.

The finite-support and coprimality assumptions here concern the \(2\times2\) field \(q\). Neither condition follows from smoothness or positivity in the original problem.

## A smooth consequence for sparse complex directions

The scalar \(d\) can also be read from the connection. If \(q^{-1}\partial_j q=\beta_j I_2+\sigma\cdot b_j\), equation (7) gives \(G^{-1}\partial_j G=2i C(b_j)\). Multiplying (5) by \(q^{-1}\) and taking the trace gives \(d=\sum_j(b_j)_j\). In particular this is \(\operatorname{tr}M/(2i)\) for the matrix \(M\) of the normalized connection in [the orthogonal argument](../orthogonal.md).

Suppose \(d=0\), and the nonconstant Fourier support of \(q\) uses at most three **complex lines** of frequencies \(\zeta_m\). Infinitely many modes on each line are allowed. Then the metric is constant. This applies in particular when the dual lattice meets the complex null cone in at most three complex lines, still assuming \(d=0\).

The mode argument above is valid for smooth \(q\). Distinct null lines in \(\mathbb C^3\) give linearly independent covectors up to a set of three. Indeed the projective null conic contains no projective line and a binary quadratic with three distinct projective zeros is identically zero. Complete the covectors to linear holomorphic coordinates \(s_1,s_2,s_3\) on the universal cover. Grouping Fourier modes by direction gives
\[
 q=q_0+\sum_{\ell=1}^r f_\ell(s_\ell,\bar s_\ell)P_\ell,\qquad r\le3 ,
\]
where \(P_\ell\) are constant Hermitian rank-one projections and each \(f_\ell\) is real. Smooth convergence follows by rapid decay. Each \(f_\ell\) descends as a smooth function on the compact torus, so its minimum is attained. The independence of the \(s_\ell\) makes these minima simultaneously attainable on the universal cover.

As a function of each \(f_\ell\), with the others fixed, the column metric \(g=u H\) has **positive definite** derivative. In fact \(u=\det q/2\) has strictly positive derivative, and \(H\) has nonnegative derivative by (7) since
\[
 4 b^\dagger H b=\operatorname{Tr}\big((\sigma\cdot b)^\dagger q (\sigma\cdot b)\operatorname{adj}q\big).
\]
Both \(q\) and \(\operatorname{adj}q\) have nonnegative derivatives, using linearity and positivity of the adjugate on \(2\times2\) positive semidefinite matrices. Strict positivity of the derivative of \(g\) persists under the fixed coordinate change.

At simultaneous minima, all first derivatives vanish. Put \(h_\ell=\partial_{s_\ell}\partial_{\bar s_\ell}f_\ell\ge0\), \(g_\ell=\partial g/\partial f_\ell>0\) there. The Chern curvature is \(i\sum_\ell h_\ell g^{-1}g_\ell\, i ds_\ell\wedge d\bar s_\ell\). On every coordinate two-plane the coefficient of \(\operatorname{Tr}R^2\) is nonpositive, since \(\operatorname{Tr}(g^{-1}g_j g^{-1}g_\ell)>0\). By contrast \(i\partial\bar\partial\omega\) has nonnegative coefficient, strictly positive on any such plane containing a direction with \(h_\ell>0\). Anomaly forces all \(h_\ell=0\).

Now vary just \(s_j\), keeping the other coordinates at those same minima. All mixed complex second derivatives and all other directions' Levi entries vanish there, so the curvature has only \(ds_j\wedge d\bar s_j\) legs. Its wedge square vanishes. The anomaly equation implies that \(g_{\ell\bar\ell}\) in each transverse direction \(\ell\ne j\) is harmonic along the whole \(s_j\)-plane. It is bounded, so constant. Strict monotonicity in \(f_j\) proves constancy of \(f_j\). This treats every active direction and proves the assertion.

The same proof allows more complex lines if the **real spans of the occupied frequencies in the separate groups form a direct sum**. Each group uses one or two real linear coordinates, respectively a real phase of \(s_j\) or both real coordinates of \(s_j\). Directness gives simultaneous minima and permits varying any one group through all its arguments while the others stay fixed. At the minima the forms \(i ds_j\wedge d\bar s_j\) need not come from a common coordinate system. Their pairwise wedges are still nonnegative on every complex two-plane, whereas wedging one with the strictly positive metric derivative is positive on any two-plane on which \(ds_j\) restricts nontrivially. This gives the same vanishing of all \(h_j\). At points reached by varying just one group, every other group's first derivatives and Levi form vanish. One may use coordinates adapted to \(ds_j\) just to evaluate the anomaly at those points. It states that the transverse metric entry, as a function of that single group with the other arguments fixed, satisfies \(\partial_{s_j}\partial_{\bar s_j}g_{\ell\bar\ell}=0\) there. This is a bounded harmonic function of the two real variables or a bounded function with zero second derivative of the real phase. Strict monotonicity applies as above.

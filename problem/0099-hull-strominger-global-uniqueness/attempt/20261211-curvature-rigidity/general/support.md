# A current on the set of loss of inverse-trace control

## Theorem

Use the setting and notation of [the localized estimate](estimate.md). Fix \(\lambda>3,\ C_0<\infty\) and \(K<\infty\). Let \(E\) be an exceptional set, allowed to depend on the solution. Suppose
\[
 \int_{X\setminus E} Z_b^3\log^\lambda(e+Z_b)\,dV_0\le K,\qquad
 Z_b=\operatorname{tr}_b g_0,\qquad b=(\omega^3/\omega_0^3)^{-1/3}\omega .
 \tag{1}
\]
For the moving-set version use the integral outside a closed set \(E\) and assume there is a smooth real function \(p\) on \(X\) with
\[
 \operatorname{osc}p\le C_0,\qquad
 \Delta_g p\ge-C_0 Z\ \text{on }X,\qquad
 \Delta_g p\ge Z\ \text{on a neighborhood of }E,\qquad D_c=i\partial\bar\partial .
 \tag{2}
\]
Then every solution with \(a(1+\|R_g\|_{\infty,g})\) sufficiently small depending only on the datum, \(C_0,\lambda,K\), is the local solution. There is no smallness requirement on \(C_0\). A fixed compact subset of any open set admitting a smooth strictly plurisubharmonic function is allowed, by scaling and cutting off that function.

Consequently, on a sequence of additional solutions with \(a(1+\|R_g\|_{\infty,g})\to0\), the closed set on which the integrals in (1) are locally unbounded must support a **nonzero positive \(i\partial\bar\partial\)-closed current of bidimension \((1,1)\)**. This is a necessary condition. We do not establish \(d\)-closedness of this current. No such concentration has been proved to occur for solutions of [#99](../../../problem.md).

## Transfer estimates

Suppose the conclusion fails along a sequence with \(\epsilon=a(1+\|R_g\|_\infty)\to0\). Use \(U_{\rm bad}\) for an open neighborhood of \(E\) on which the last inequality in (2) holds. Let \(G=X\setminus U_{\rm bad}\). Take a smooth cutoff \(\zeta\) equal to one on \(G\), zero on \(E\), between zero and one everywhere. Its derivatives never enter the estimates. Normalize \(\min p=0\).

Use \(r=(\omega^3/\omega_0^3)^{1/6},\ d\mu=r^3dV_0,\ Z=r^{-2}Z_b\), and retain the notation \(J_F,D_F\) before (24) of [the localized proof](estimate.md). The first test there, applied to \(p\), gives
\[
 \int R' F^2|dp|_b^2dV_0\le C(C_0)(J_F+D_F)
\]
for \(R'\) any positive constant multiple of \(r\). Testing \(\Delta_b p\) against \(F^2\), without estimating the resulting mixed term by \(J_F+D_F\), yields
\[
 \int_{U_{\rm bad}} R' F^2 Z_b\,dV_0
 \le C(C_0)\left(\int_G R' F^2 Z_b\,dV_0+
                         \sqrt{D_F(J_F+D_F)}\right).
 \tag{3}
\]
The same calculation uses the Kato inequality for norms of sections. It requires no uniform gradient bound on \(p\). When \(D_F=o(J_F)\), (3) places a fixed positive fraction of the mass on \(G\). For powers \(U_d=R_d^d k^t\), with \(R_d=r/A_d,\ k=T_bZ_b,\ t=\sqrt\epsilon\), take \(R'=R_d\), \(F^2=U_d/R_d\). Then (18) of that proof gives \(J_F=1,\ D_F=o(1)\). Both powers \(d=-7,D_+\) used there consequently have a fixed positive mass on \(G\).

The two trace tests instead have gradient energy \(O(J_F)\). Here we use the potential inside the weight. In either case the unmodified weight is
\[
 W=e^{s v} k^t
\]
with the two choices
\[
 (v,s,q)=\left(\log(Z_b/R^2),4,\tfrac14\right),
 \quad(\log T_b,149/100,q_+),\qquad
 R=r/A_{-7}.
\]
Here \(q_+>2/3\) satisfies (8) of [the localized proof](estimate.md). As there, with \(u=\log f\),
\[
 \Delta_g(v+q u)
 \ge c_T|\mathcal T|^2+c_F a|F_h|^2-C(Z+a|R_g|^2)
\]
where \(c_F>0\) and \(q^2 s<2c_T\). The constants \(c_T\) are respectively \(q,q_+-1/3\).

Fix a sufficiently large number \(A\) depending only on the displayed constants. Use
\[
 \widehat v=v+A p,\qquad \widehat W=e^{s\widehat v} k^t .
\]
Then the differential inequality for \(\widehat v+q u\) gains at least \(A Z\) on \(U_{\rm bad}\), with loss at most \(A C_0 Z\) elsewhere. Integrate the inequality plus \(t/s\) times the log \(k\) identity against \(\widehat Wd\mu\). The integrand differentiated in the principal term is
\[
 \widehat v+(t/s)\log k=(\log\widehat W)/s .
\]
Thus only the derivative of the full weight enters. The proof of (9) there, with energies defined in this modified weight and \(I=\int\widehat W Z d\mu\), gives
\[
 c\big(E_T+aE_F+L_{\widehat W}^2+t B^2\big)
 +(A-C)\int_{U_{\rm bad}}\widehat W Z\,d\mu
 \le C(A,C_0)\int_G\widehat W Z\,d\mu+C a E_R ,
 \tag{4}
\]
where \(L_{\widehat W}^2=\int\widehat W|\partial\log\widehat W|_g^2d\mu\). The constants \(c>0,C\) on the left can be chosen independently of \(p,A\) since the quadratic form in the two principal gradients is unchanged. The source term from the log \(k\) identity costs \(O(t)I\), included in \(C\).

Estimate (10) there applies with exactly this full logarithmic gradient and the new weight. After multiplication by \(a\), the terms on its right other than \(O(\epsilon) I\) have coefficients bounded by \(C(\epsilon/t+\epsilon+\epsilon^2)\) relative to the energy terms in (4), including \(aE_R\). Choose \(A>C+1\) and absorb for small \(\epsilon\). Since \(\widehat W/W\) is bounded above and below by fixed positive constants, we have
\[
 \int_X WZ\,d\mu\le C'\int_G WZ\,d\mu.
 \tag{5}
\]
This is the required positive mass fraction for the trace weights. The original unmodified gradient estimates for \(W\) still hold on all of \(X\).

## Scale, shape and compactness

For the negative scale, apply the exterior test in the proof of (26) of [the localized estimate](estimate.md) with the **original** \(W=e^{4v} k^t\). It bounds the mass in \(G\) with \(Z_b\) larger than a fixed cutoff by an arbitrarily small fraction of the total, by increasing the cutoff. In particular take this fraction less than \(1/(2C')\) in (5). The remaining part of \(G\) costs a fixed multiple of \(\int U_{-7} Z_b=1\), so (26) holds. For the positive scale \(D_+\), (3) gives the fraction on \(G\) needed to bound \(A_{D_+}/A_{-7}\), since (25) there still gives uniform integrability on \(G\). This proves (27)–(28) there. Apply (5) to the positive trace power in the same way as for the negative scale, using the original gradient estimate (5) there. The exterior bound yields (19). The selective gain in (20) uses only the resulting global estimates and is unaffected. In particular the scale and truncated Hodge argument after (28) yields
\[
 r\to 1,\qquad b\to g_0\quad\text{in measure},\qquad
 \int_X (r^{-7}Z_b^5+r^{D_+}Z_b)\,dV_0\le C .
 \tag{6}
\]

For the compactness step let \(d\nu=dV_0+Z\,d\mu\). The fixed one-form bound and uniform absolute continuity of \(\nu\) after (28) hold by (6). If sections \(S_1\) as in (29) there tend to zero in measure, the logarithmic test there gives
\[
 \int_X |S_1|^2dV_0+\int_G |S_1|^2 Z d\mu=o(1).
 \tag{7}
\]
In fact we can include the region \(r\le3\) in the second integral. For this use an additional smooth cutoff \(0\le\eta\le1\) equal to one for \(r\le3\) and zero for \(r\ge4\). In (16) there use the base density \(r^{-3}+(\zeta+\eta)Z_b^3\) with the multiplier involving \(U=|S_1|^2\). The entropy bound follows from (1) and (6), since \(\int_{r\le4} Z_b^5\le C\). As before the test uses no derivatives of these cutoffs.

For the tracefree gauge Poincaré argument \(D_{|S_1|}\to0\) with \(R'=r\) in (3), so (7) and (3) contradict the lower bound in (29). For \(S_1=B_1/z\) in the [modulated comparison](../distortion-threshold.md) we are assuming \(z>0,\ y/z\to0\) in its distance notation. Take a smooth scalar cutoff \(\chi\), zero up to 2 and one from 3 onwards, and set \(F=\chi(r)/z\). We have \(\chi(r)\le Cj\) with \(j=\min(1,|\omega-\omega_*|_0)\). Thus \(J_F\le C\) and its part on \(G\) tends to zero by (7) and \(|B_1|_0\asymp j\). Moreover
\[
 D_F=\int |dF|_g^2d\mu
 \le C z^{-2}\int_{2\le r\le3}|\mathcal T|_g^2d\mu
 \le C y^2/z^2=o(1).
\]
Indeed \(d\log r=-du/3\) is controlled by the torsion and the entire transition lies in the high region in [the two-section estimate](../moment.md). Equation (3) now gives \(J_F\to0\), so the boundedness of \(B_1\) makes the remaining part of the \(S_1\) norm on \(r>3\) tend to zero. Together with (7) and its extension to \(r\le3\) this contradicts (29) once more.

Finally for the gauge supremum argument following (29), replace the barrier there by \(A p\) with \(A>C+2\) when \(\Delta_g Y\ge-C Z\). For the auxiliary density with nonconstant term cut off by \(\zeta\) choose \(3A_0^{1/3}>C+A C_0+2\). The same proof applies with a uniform oscillation bound, regardless of its size. The [final comparison](../distortion-threshold.md) proves the theorem.

## Support of a current

Fix a sequence of additional solutions with \(a(1+\|R_g\|_\infty)\to0\). Let \(S\) be the closed set of points such that on every neighborhood the integrals of \(Z_b^3\log^\lambda(e+Z_b)\) are unbounded along the sequence. Here the integrals are on the full neighborhood with no exceptional region removed. The set is nonempty by compactness and the global theorem. If a smooth real function on \(X\) were strictly plurisubharmonic near \(S\), choose a closed neighborhood \(E\) of \(S\) inside the region of strict positivity and scale that function to satisfy (2). The complement of the interior of \(E\) has bounded integrals by a finite covering. This contradicts the theorem. The same contradiction applies to a function defined only near \(S\), by a cutoff.

Consider the compact set of \(\omega_0\)-unit \((1,0)\)-vectors based at \(S\). In the continuous real functions on this set, the subspace
\[
 p\longmapsto (D_cp)(v,\bar v)/i,\qquad p\in C^\infty(X,\mathbb R)
\]
is disjoint from the open cone of strictly positive functions. Strict positivity on this compact set would persist on a neighborhood. By separation of a subspace and an open convex set there is a nonzero positive continuous linear functional vanishing on this subspace. Represent it by a positive measure and normalize its total mass to one. Integrating \(\eta(v,\bar v)/i\) against this measure for each real \((1,1)\)-form \(\eta\) defines a positive current \(T\) supported on \(S\), with \(T(\omega_0)=1\) and \(T(D_c p)=0\) for every \(p\). This is the asserted current.

## A directional refinement

Use the compact bundle
\[
 \mathcal P=\{(x,P):P\text{ is a positive semidefinite Hermitian contravariant tensor at }x,\quad
                \operatorname{tr}(P g_0)=1\}.
\]
For each solution put \(P_b=b^{-1}/Z_b\). Push the measure \(Z_b^3\log^\lambda(e+Z_b)\,dV_0\) to the graph of \(P_b\), and define \(S'\subset\mathcal P\) by the same failure of local uniform mass bounds. It lies over \(S\), and every point of \(S'\) has \(\det(Pg_0)=0\), since \(\det(P_bg_0)=Z_b^{-3}\).

In fact there is a probability measure \(m\) on \(S'\) for which
\[
 T(\eta)=\int_{S'} \operatorname{tr}(P\eta)\,dm(x,P)
 \tag{8}
\]
defines a positive \(i\partial\bar\partial\)-closed current. The trace pairs the coefficient matrix after removing \(i\) from the form. If a smooth \(p\) gave \(\operatorname{tr}(P D_c p)>0\) on \(S'\), choose an open neighborhood with closure in that positive set. Take for each solution the inverse image of its closure under the graph map. Off this region the integrals in (1) are uniformly bounded by a finite covering of the complement of that open neighborhood in \(\mathcal P\). Since \(\Delta_g p/Z=\operatorname{tr}(P_b D_c p)\), a fixed multiple of \(p\) satisfies (2), which is impossible. Separation on \(S'\) therefore gives (8).

For instance, where the projected support lies locally on a smooth complex curve, \(m\)-almost every direction must be the rank-one projection along its tangent, normalized by \(g_0\). Indeed use \(D_c\) of a nonnegative compactly supported cutoff times the squared modulus of each local holomorphic defining coordinate. Along the curve this is just the cutoff times the corresponding nonnegative normal form. The vanishing integral forces the positive tensor to annihilate every conormal, and trace one gives the assertion.

## When the set has finite or sigma-finite two-dimensional measure

The following additional implication uses the stated theorem of a recent preprint. We have checked the statement and hypotheses, without independently verifying its full proof.

Suppose \(S\) has sigma-finite two-dimensional Hausdorff measure. Then \(S\) must contain a compact analytic curve, using [Dinh, D.-B. Nguyen and V.-A. Nguyen, arXiv:2606.29680v2, Theorem 1.2](https://arxiv.org/pdf/2606.29680v2#page=2). That theorem gives analytic superlevel sets of dimension at most one for the Lelong numbers of positive \(dd^c\)-closed currents of bidimension \((1,1)\) on compact Kähler manifolds, including their Siu decomposition.

For detail let \(\sigma=T\wedge\omega_0\), with \(T\) from (8). Locally a zero Lelong number implies \(\sigma(B(x,r))=o(r^2)\), by local comparison of \(\omega_0\) with the Euclidean form and the ball definition of this number. On a set of finite Hausdorff two-measure the points of zero Lelong number have zero \(\sigma\)-measure. Indeed for any \(\eta>0\) group these points into increasing sets according to a uniform radius below which \(\sigma(B(x,r))\le\eta r^2\). Cover each such set by balls centered there with squared-radius sum bounded by a dimensional multiple of the Hausdorff measure plus one, using sufficiently small radii. Take the increasing union and then \(\eta\downarrow0\). The argument applies to a countable union of such sets.

The trace measure has no atoms. For example at a point in local coordinates test \(T\) against \(D_c\) of \(|z|^2\chi(z/r)\) for a smooth cutoff equal to one near zero. These Hessians are uniformly bounded, tend to zero at every other point, and are strictly positive at zero. Thus an atom would contradict \(D_c T=0\). Since \(\sigma(X)=1\) and \(\sigma\) is carried by \(S\), the countable union of positive Lelong superlevel sets with thresholds \(1/j\) cannot consist only of points. Each is contained in the support, and the cited theorem therefore gives a compact curve in \(S\).

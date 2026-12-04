# General strict-anchor common-triple contour

For positive external data at \((k,n)=(4,9)\), in the strict exterior rank-three chart and the small common-triple fusion neighborhood, the physical ordered double residue is the source-normalized eight-factor tetrahedron contour. This holds for arbitrary strict anchors in the chart. A positive integral representation controls collisions of individual affine poles.

## Affine coarea identity

Let \(l_i(v)=b_i+g_i\cdot v\) be real affine factors with a strict positive point. Assemble the gradients into a rank-\(d\) matrix \(G\) and suppose \(\ker G\) contains a strictly positive vector. The sign-oriented cone residue sum of \(d^dv/\prod_i l_i\), extended from generic data, is
\[
 {\cal I}(b,G)=\int_{t\ge0}e^{-b\cdot t}\delta^{d}(Gt)\,dt .
\]
Here coarea solves any invertible \(G_I\) for \(t_I\) with factor \(1/|\det G_I|\). Translate \(v\) to the strict point so every \(b_i>0\); the exponent is unchanged on \(Gt=0\).

Displace to \(Gt=\epsilon\xi\) with \(\xi\) generic. The simple vertices are given by \(t_I=\epsilon G_I^{-1}\xi>0,\ t_{I^c}=0\). In the exponential-integral [Brion vertex-cone formula](https://www.cmls.polytechnique.fr/perso/vergne/publications2/Remplacer/97residueformulawithbrion.pdf), use the coordinates \(t_j,\ j\notin I\) along the cone edges. Their rates are \(b_j-b_I^tG_I^{-1}g_j=l_j(v_I)\), where \(l_I(v_I)=0\). Thus the vertex term is
\[
 \frac{\exp(-\epsilon b_I^tG_I^{-1}\xi)}
 {|\det G_I|\prod_{j\notin I}l_j(v_I)}.
\]
Individual cone terms use meromorphic continuation; the original integral converges since \(b>0\) on the orthant. In fixed coarea coordinates the nonnegative free variables give an integrable exponential bound. The zero sets of solved coordinates have measure zero because of the strictly positive kernel vector. Dominated convergence as \(\epsilon\downarrow0\) proves the identity and independence of the generic chamber. The same argument yields continuous extension through coincident affine poles under the two strict hypotheses. Use the [corank-one Jeffrey–Kirwan recipe](https://arxiv.org/html/2010.07254#S6.SS3) for the ambient canonical form.

## Outer normal limit

In the [common-triple exterior chart](common-triple-source-volume.md), open the first and last exterior columns by \(+x,-y\) in the top row, respectively. These are transverse target coordinates by the independently nonzero derivatives of the two physical brackets. In local exterior labels set \(A(T)=[234]_T,\ C(T)=[345]_T\), before repivoting. With \(s=a_2\) the middle exterior cyclic four-minor, the three exterior factors are exactly
\[
 a_1=xA(T)-\mu s,\qquad a_2=s,\qquad a_3=yC(T)-\nu s,\qquad \mu,\nu>0 .
\]
The endpoint cofactors are \(A,C\). The slopes in the top lift coordinate are constant in \(T,x,y\): adding a bottom-row kernel multiple when the top row already equals the kernel contributes zero. Their signs alternate by cofactor expansion, so \(s=\rho\lambda_{\rm top}\) with \(\rho\ne0\). Write \(L_j(s,T;x,y)\) for the other six affine cyclic minors.

Fix strict positive fusion coordinates and \(T_0\) in the interior of the source tetrahedron. The six \(L_j\) and \(A,C\) are strict at \(s=x=y=0,T=T_0\). For small positive \(x,y\) an ambient strict point is obtained at \(T_0\) by taking \(0<s<\min(xA/\mu,yC/\nu)\) sufficiently small. One can compute the exponent at \(s=0,T=T_0\) by translation on the kernel.

Put \(t_1=u/x,\ t_3=v/y\) in the coarea integral, and solve the \(s\) constraint:
\[
 t_2=\mu u/x+\nu v/y-\sum_j(\partial_s L_j)t_j .
\]
The rescaling supplies the Jacobian \(1/(xy)\), and solving \(t_2\) costs no determinant. The remaining constraint and exponent are
\[
 u\nabla_T A+v\nabla_T C+\sum_jt_j\nabla_T L_j(0,T;x,y)=0,\qquad
 -uA(T_0)-vC(T_0)-\sum_jt_jL_j(0,T_0;x,y).
\]
Solve one fixed invertible minor of three simplex gradients. The limiting gradients admit a strictly positive relation because the simplex gradients positively span and the other gradients can be added with small positive coefficients. That relation lifts by the same minor for small \(x,y\), and then to the ambient system with \(t_2>0\) via the displayed formula. This verifies both integral hypotheses. The rates are bounded below by positive constants at the fixed strict fusion datum, and the independent nonnegative coarea variables have an integrable exponential majorant. The solved-coordinate walls have measure zero by the positive relation. The \(t_2\ge0\) condition disappears almost everywhere as the openings tend to zero, also in either successive limit: the free variables \(u,v\) are positive almost everywhere and the term from either opening suffices. The same argument first fixes one small opening while sending the other to zero. The original coefficient is rational, so boundedness after multiplication by each successive normal excludes higher normal poles. The two ordered scalar coefficients are both the cone residue of
\[
 \frac{d^3T}{A(T)C(T)\prod_j L_j(0,T;0,0)}
\]
times \(1/|\rho|\) from the change of top fiber coordinate; the order sign is that of the normal differentials.

## Source normalization

Complete the rank-eight external map by one kernel coordinate and fix a rank-four target pivot. In this affine matrix chart the source numerator is the target coordinate volume wedged with the four fiber differentials, up to the constant from the linear frame change. A moving target frame contributes only an invertible base factor before the fiber change; derivatives along the base drop out of this wedge. Thus the same target and coordinate factors apply both to the ambient cone sum and to ordinary source residues.

Indeed, the reduced integrand and \(1/|\rho|\) are exactly what one obtains by first taking the ordinary source residue at \(s=0\) and then taking the ordered \(d\log x,d\log y\) coefficient: at \(s=0\), \(a_1=xA(T)\) and \(a_3=yC(T)\). Equivalently their logarithms differ from \(d\log x,d\log y\) by tangential terms and smooth terms that do not affect that coefficient. Switching to the physical bracket coordinates also only changes those smooth units. The [independent source wedge](common-triple-source-volume.md) therefore identifies the absolute tangential normalization as
\[
 \omega_{1,3}\wedge\omega_{3,6}^{\mathrm{anchor}}
 \wedge d\log D_1\wedge d\log D_2\wedge d\log D_3
\]
times the normalized eight-factor coefficient below. The proof does not normalize by counting positive lifts.

## Exact normalized coefficient and face restriction

The [source simplex](common-triple-simplex-contour.md) factors are \(z_i,1-\sum z_i\) and \(P_j(T)=1+\ell_j(T)\) for four linear forms \(\ell_j\). Write \(T_v\) for the four source vertices, with \(T_4=0\). In coarea, assign dual variable \(t\) to the cap and \(E_j\) to the four exterior factors. The other three simplex variables are forced to \(t-\sum_j E_j\ell_j(T_v)\), and the relevant coarea minor is the identity. Integrating \(e^{-t}\) over \(t\) above the maximum, including zero, gives
\[
 \boxed{H(D)=\mathbb E\exp\!\left[-\max_{v=1,\ldots,4}
                    \sum_{j=1}^4 E_j\ell_j(T_v)\right],\qquad
 E_j\ {\rm independent\ rate\!-\!one\ exponentials}.}
\]
Thus \(0<H\le1\). With \(r=\max_iD_i\), the vertices \(T_v^{(1)}\) obtained by replacing the two simplex standardization denominators by 1 are linear in \(D\), with \(T_v-T_v^{(1)}=O(r^2)\) uniformly in the component ratios near a fixed strict anchor. Lipschitz continuity of the maximum and the second moments of the exponentials give
\[
 H=1-\mathbb E\max_v\sum_j E_j\ell_j(T_v^{(1)})+O(r^2).
\]
The degree-one correction is concave, being a negative expected maximum of linear forms. On \(D_3=0,D_2=0,D_1=0\), respectively, vertex pairs \((2,3),(3,4),(1,2)\) coincide in their source vectors. Remove the duplicate in the maximum to get the exact triangle formula, and iterate for the intervals. Bounded convergence and rationality give the same logarithmic coefficients as the successive face residues.

The [exact replay](../script/check-common-triple-general-contour.py) compares both original fan orders and two reduced cone selections at three strict anchors, one with an altered alternating kernel realized by positive external-column rescaling. This resolves the strict local fusion chart only. Exterior degeneration and global recursive gluing remain open.

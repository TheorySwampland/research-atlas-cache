# All residue orders at the middle exterior cut

The [middle cut](common-triple-middle-cut.md) replaces the common-triple source tetrahedron by a point at physical \(3489\). In the same varying-anchor neighborhood, the three physical normal coordinates form a reached closed octant. The ambient form has the same normalized apex residue in all six orders, up to normal-order sign. The essential change from the triangle cap is a product rescaling of one dual variable.

## Reached source section

Keep the rotated inside labels \(123\), and let \(x,y\) be the top-row endpoint openings \(+x,-y\) of the exterior. Write \(\epsilon=[234]_0\) (exterior labels). Complementary-minor expansion gives positive smooth multiples of \(x,y,\epsilon\) for physical \(1239,1234,3489\) in this chart, also when other openings are nonzero. For the first two brackets use an endpoint complementary minor with a strict three-minor coefficient; for the third use the two complementary four-minors on the apex section as in the middle-cut calculation. The three brackets exclude negative openings.

Take \(s=L_5=0,\ T=0\), where the \(L_j\) are the nine sorted cyclic minors by start label and \(T\) is the bottom lift coordinate. The source inside columns have proportional columns 1 and 2. Any four-minor containing both is zero. For one inside column the only corner zero comes from exterior triple \(234\); this triple does not contain an endpoint and gives the inside mass times \(\epsilon\). Other one-inside minors remain strict. For the other inside pairs, subtract proportional top rows within the pair. The remaining determinant is the product of the masses and a positive multiple of \(\det(D,e_i,e_j)\): terms involving an exterior top entry vanish since the first inside bottom is zero. These determinants are strict on the patch. All exterior four-minors are sums of \(x\) and \(y\) times ordered anchor triples, with nonnegative coefficients. With positive openings and \(\epsilon>0\) the only exterior zero is \(L_5\).

For a strict lift at positive \(x,y,\epsilon\), first move \(T\) a sufficiently small distance along a strict tetrahedron interior ray from zero while retaining \(s=0\) and \(P_2(T)>0\). The minors containing both proportional columns have positive derivative in this direction, also at the corner: the two-inside derivative is a positive multiple of \(\det(T,e_i,e_j)\) with \(T\) strict in the three-ray cone, and the three-inside derivative is proportional to a strict order test \(\det(T,D,e_i)\). For the two-inside derivatives, at least one endpoint gives a strict determinant except for the pair \(16\), for which the \(v\)-ray gives strictness. The strict signs extend by continuity for small openings. Finally increase \(s\) slightly; all strict tests remain strict and \(L_5>0\). This proves strict feasibility, in addition to the reached closed section.

## Product rescaling and normalization

The [outer affine identities](common-triple-coarea.md) take the exact form
\[
 L_4=x(\epsilon-a\cdot T)-\mu s,\qquad
 L_6=yC(T)-\nu s,\qquad
 L_5=s,\qquad \mu,\nu>0 .
\]
Here \(C=[345]_T\), and \(a\cdot T=-\mathcal L(T)\) in the middle-cut notation. The three lower cyclic tests \(L_1,L_8,L_9\) vanish identically at the section. Their \(T\)-gradient matrix \(G\) is invertible and \(G^{-1}a\) is componentwise positive. Indeed the three rays defined by the lower constraints are the nonzero apex edge directions of the old simplex, and \(-\mathcal L\) is strictly positive on each. The three other factors \(L_2,L_3,L_7\) and \(C\) are strictly positive at the section, uniformly on a sufficiently small neighborhood of a fixed strict wall datum.

In the nine-factor affine coarea integral put \(t_4=U/(x\epsilon)\), \(t_6=V/y\), using \(U,V\) and the duals \(t_2,t_3,t_7\) as the five independent nonnegative variables. Solve the three tangent constraints with \(G\), then the \(s\) constraint with \(L_5\). The solved coordinates are
\[
 t_{\textrm{low}}=(G^{-1}a)\,U/\epsilon+O(V+t_2+t_3+t_7),\qquad
 t_5=\mu U/(x\epsilon)+\nu V/y+O(U/\epsilon+V+t_2+t_3+t_7).
\]
The bounded remainder coefficients depend smoothly on the opening and tangential coordinates. For small \(x\), the first coefficient in \(t_5\) is at least \(\mu/(2x\epsilon)\). Taking the independent variables strictly positive with \(U=1\) and sufficiently small \(\epsilon,x\) makes all four solved coordinates positive, giving the strict positive kernel relation needed for coarea. The other needed hypothesis, a strict source point, was checked above.

Translation to the section leaves the exponent unchanged on the gradient kernel. Multiplying the integral by \(xy\epsilon\) cancels the rescaling Jacobian. At the section the five retained rates are \(1,C(0),L_2(0),L_3(0),L_7(0)\); the four eliminated rates are zero. Hence the free variables have a uniformly coercive product exponential. As soon as any opening tends to zero, \(t_5\ge0\) holds eventually almost everywhere; the three lower inequalities disappear when \(\epsilon\to0\). At intermediate partial limits any surviving equality set has measure zero because its coefficient of the free variable \(U\) is strictly positive. Dominated convergence holds at each stage, and for the joint limit, including arbitrary ratios of openings. In the original raw affine fiber gauge the scalar is
\[
 \left.
 \frac{1}{|\det\nabla_{\rm fiber}(L_5,L_1,L_8,L_9)|\,
 C(0)L_2(0)L_3(0)L_7(0)}
 \right|_{x=y=\epsilon=0}.
\]
The determinant includes the smooth Jacobian to \((s,T)\); this is exactly the same gauge as for the ordinary source residues. Taking \(\epsilon\) last identifies the scalar with the previously normalized single-vertex coefficient. Bounded one-coordinate limits and rationality give the successive logarithmic residues; the smooth units converting brackets to coordinates do not change the corner coefficient in any order. Only the permutation sign of the normal differentials remains.

The [exact replay](../script/check-common-triple-middle-orders.py) checks the closed normal faces and the six lexicographic residues in two fans at two anchors. The result is local to the middle exterior cut with other anchor triples strict. It does not treat their joint degeneration or establish recursive normalization of all boundaries.

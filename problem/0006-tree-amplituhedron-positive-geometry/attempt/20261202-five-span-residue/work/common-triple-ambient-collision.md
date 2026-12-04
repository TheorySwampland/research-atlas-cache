# The coincident ridge brackets separate off the ridge

At the [adjacent exterior cut](common-triple-joint-cut.md) of the rank-four nine-point common-triple chart, rotated physical \(1289\) is an independent wall and \(2389\) is not an additional reached facet. The local target is a four-normal octant. All 24 orders of the independent residues give the same normalized apex coefficient, up to the sign of the order.

## Two ambient equations

Keep the notation \(u=[123]_0,\ v=[234]_0,\ H=\alpha u+\gamma v\), with the projected exterior block fixed. Write \(p_i,k_i\) for the inside masses and external kernel entries, \(B_0=k_3/p_3-k_2/p_2>0\), and \(D\) for the target fusion vector. Normalize the two physical brackets by their positive mass and exterior duality factors, writing \(w\) for \(1289\) and \(h\) for \(2389\). At the unshifted lift \(T=0\), expand the augmented complementary determinants on \(34567\) and \(14567\), respectively, in the top row (the appended last coordinate is the kernel entry). Only the inside column and the first exterior column have nonzero top entries. With
\[
 K=\det\!\left[(D,0),(e_2,\eta_2),(e_3,\eta_3),(e_4,\eta_4)\right],
\]
the expansions give exactly
\[
 w=H+(k_3/p_3)xv-B_0xK,\qquad
 h=H+(k_1/p_1)xv .
\]
At the joint corner \(K>0\): the expansion along its last column has coefficients \(\eta_4,-\eta_3,\eta_2>0\) on the three strictly positive \(D\)-pair determinants. Thus \(h-w\) is \(x\) times a strictly positive unit. Also \(\partial_u w=\alpha+O(x)>0\), so \(w\) is a smooth independent coordinate with \(x,y,v\). The other three physical brackets are still strict positive units times \(x,y,v\). In particular \(h=0\) on the reached octant means \(x=w=0\), not a fifth side.

## Exact source identities and reach

Let \(s=L_5\), using ordered cyclic minors indexed by start label, and let \(T\) denote the three bottom lift coordinates. The two endpoint identities remain \(L_4=xP_2(T)-\mu s,\ L_6=yP_3(T)-\nu s\) with \(\mu,\nu>0\). There is also an exact affine identity
\[
 L_3/p_3=wF_x(T)-r_xP_2(T)+\sigma s
\]
with \(r_x>0,\ F_x(0)=1/\alpha\) and \(F_x>0\) throughout the sufficiently small old tetrahedron near the corner. To prove it, first set \(s=w=0\), take \(x>0\), and impose \(P_2=0\). The three exterior columns \(2,3,4\) have zero top entries and rank two; their unique relation has alternating signs by their strict projected pair tests. Pairing it with the three alternating kernel coordinates is nonzero, giving rank three for the augmented columns. Exterior column 1 brings the nonzero top coordinate \(x\), so the augmented block has rank four. Since the augmented complement determinant is zero, the five unaugmented columns of the complement have rank three (the augmented rank is four while the corresponding unaugmented exterior block already has rank three). Consequently \(L_3=0\) on \(P_2=0\).

For the proportionality constant, in the unshifted frame write \(e_4=C e_2+D'e_3+v n\), where \(C<0,D'>0\) come from the fixed projected block and \(\det(e_2,e_3,n)=1\). Then \(K=\alpha\det(D,e_2,e_3)+vK_n\), by expanding both the four-column determinant and \(H\) in that same frame. Top-row expansion gives \(L_3(0)/p_3=u-xB_0\det(D,e_2,e_3)=w/\alpha-r_x v\), where \(r_x=(\gamma+x(k_3/p_3-B_0K_n))/\alpha\). This gives the coefficient on \(w=0\) by evaluating at \(T=0,\ v>0\); it is smooth across \(x=v=0\). The affine identity follows by divisibility in \(w\) on \(s=0\), and away from \(s=0\) by adding the remaining affine \(s\) term. At the corner \(F_x>0\) by its value at zero and smallness of the fiber.

A section of the open octant is \(s=0\) with \(T\) at the cap barycenter of \(P_2=0\), as defined by the small tetrahedron in the [ridge calculation](common-triple-joint-cut.md). There \(T=O(v)\). The block still has \(P_1>0\): on the cap its sign is the sign of \(H=w+x(B_0K-(k_3/p_3)v)>0\). For a single inside column the tests through exterior \(1,2,3\) are nonnegative: the third is \(p_3 wF_x>0\) and after division by the mass each of the first two is larger by \(x\det(z_3-z_i,e'_2,e'_3)\), where \(z_i\) are normalized inside bottom columns and the \(D\) term gives strictness. The other block tests including exterior 1 are positive multiples of these, since exterior \(2,3,4\) are planar with strict projected pairs and zero top row. The test without exterior 1 is \(P_2=0\). All other one-inside tests retain their strict signs. All exterior four-minors are nonnegative by top-row expansion using the nonnegative ordered exterior triples.

For the two-inside tests with pair \(1,2\) the top opening correction vanishes because both normalized inside bottoms are multiples of \(T\). At the cap barycenter their unchanged tests are strict: the ray decomposition of \(T\) and the strict endpoint determinants ensure \(\det(T,e'_i,e'_j)>0\). Pairs with inside 3 are strict for the small openings because their \(D\)-pair terms are strict at \(T=0\). Three-inside tests are unchanged by the exterior top opening, since the three inside bottom columns have rank at most two, and have the old strict order signs at this barycenter. Thus all 126 source signs hold. For a strict point with positive openings move \(T\) slightly toward the apex to open \(P_2\) and then \(s\) slightly above zero; the other tests that were strict remain so. Pure exterior tests acquire their strict endpoint cofactor signs when the block triples are strict. This proves reach throughout the open octant and then on the closed octant by continuity of the cap section at \(v=0\). The four physical inequalities give the reverse inclusion in this local coordinate neighborhood.

## Ambient four-normal coarea

Divide \(L_3\) by \(p_3\) in the integrand, keeping \(1/p_3\) outside. In the nine-factor coarea integral put
\[
 t_3=U/w,\qquad t_4=r_x U/(xw)+V/(xv),\qquad t_6=W/y.
\]
Use \(U,V,W,t_2,t_7\) as free variables, with \(V\) initially signed. The rescaling Jacobian is \(1/(xyvw)\). Solve the three tangent equations with the old apex lower gradients \(G=(\nabla_TL_1,\nabla_TL_8,\nabla_TL_9)\). Their solved coordinates are a strictly positive vector times \(V/v\) plus a bounded linear combination of \(U,W,t_2,t_7\). In fact the gradient of \(-P_2\) pairs strictly positively with each lower edge ray, since each nonzero old vertex has a strictly positive \(e_6\) component. The middle dual is
\[
 t_5=\mu t_4+\nu W/y-\sigma U/w+O(|V|/v+U+W+t_2+t_7).
\]
This elimination has constant sign and invertible Jacobian at the corner. For positive \(V,U,W,t_2,t_7\), with \(v,x\) sufficiently small, it also constructs a strictly positive gradient kernel vector, as required by the positive [coarea representation](common-triple-coarea.md).

Translate the exponent to \(s=T=0\); the affine terms cancel exactly to give
\[
 U/\alpha + V + P_3(0)W + L_2(0)t_2 + L_7(0)t_7 .
\]
For \(V\ge0\) this gives an integrable product majorant. For \(V<0\) feasibility of the three lower variables gives \(|V|\le Cv(U+W+t_2+t_7)\). Taking \(v\) sufficiently small, the positive rates absorb this term and also give an exponential bound in \(|V|\). Thus there is a common integrable majorant for the joint and all partial limits. For every fixed \(V>0\) away from null inequality boundaries, \(t_4\ge0\) is automatic, and \(t_5\ge0\) becomes automatic as any opening vanishes: its divergent terms are positive since \(\mu r_x/x-\sigma>0\) for small \(x\). For \(V<0\) the region disappears when \(v\to0\), no matter the order. Before then, an \(x\)-first limit of the middle condition retains \(r_x U/w+V/v\ge0\); a \(w\)-first or \(y\)-first limit makes the middle condition automatic almost everywhere. The \(t_4\) constraint itself follows the displayed rescaling, and the lower inequalities have nonzero coefficient of \(V\); all remaining threshold hyperplanes have measure zero. Consequently dominated convergence gives a common joint and successive leading coefficient in every order. In the raw affine fiber gauge it is
\[
 \left.\frac{\alpha}{p_3|\det\nabla_{\mathrm{fiber}}(L_5,L_1,L_8,L_9)|\,P_3(0)L_2(0)L_7(0)}
 \right|_{x=y=v=w=0}.
\]
The determinant includes the smooth fiber coordinate Jacobian. Rationality and the bounded single normal limits identify the logarithmic residues; the order sign is the permutation sign of the differentials. Taking the two exterior openings first agrees with the independently normalized coefficient on the double ridge, fixing the common smooth tangential factor.

## Exact comparison with the dependent bracket

The [replay](../script/check-common-triple-ambient-collision.py) computes the ambient fan sums in all 24 orders in two fans at two separate rational anchors, and checks all 126 source minors on each of the 16 normal face samples per fixture. In variables \(x,y,v,w\) every order has the same normalized scalar. Replacing \(w\) by \(h\), the 12 orders with \(x\) before \(h\) give that scalar, whereas the 12 orders with \(h\) before \(x\) give zero at both fixtures. This last statement is a comparison of flags at the tested anchors, not a claim of global regularity of the rational form along \(h=0\).

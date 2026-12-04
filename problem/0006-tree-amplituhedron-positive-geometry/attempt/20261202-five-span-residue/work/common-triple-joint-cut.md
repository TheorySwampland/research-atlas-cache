# Adjacent exterior cuts give an actual ridge quadrant

On the common-triple physical ridge \(x=y=0\), take the first **four** exterior anchor columns to rank two. Keep the first two projected coordinates of these columns strictly ordered, the exterior \(126\) pivot strict, and every triple not entirely within the block strict. Keep small fixed positive comparable fusion components. In this chart the two exterior cuts meet in a reached quadrant. The physical equations on the ridge are \(3489\) and the common restriction of \(1289,2389\), **not** the earlier isolated \(1789\) cap equation.

## A fiber-invariant positive combination

Let \(u=[123]_0,\ v=[234]_0\) in exterior labels and \(P_1=[123]_T,\ P_2=[234]_T\) in the moving exterior frame \(E'_i=e_i-\eta_iT\). The kernel entries satisfy \(\eta_1<0,\eta_2>0,\eta_3<0,\eta_4>0\). Define
\[
 H=-\det\bigl[(\eta_i,e_i)\bigr]_{i=1}^4
   =-\eta_1[234]_0+\eta_2[134]_0-\eta_3[124]_0+\eta_4[123]_0 .
\]
It is unchanged by the full moving-frame shift, which only adds multiples of the first column to the other three columns of this determinant.

Use a fixed projection onto two coordinates of the exterior frame with positive ordered pairs on these four columns. This persists uniformly over the small old tetrahedron. In that projection write column 1 as \(A\) times column 2 plus \(B\) times column 3, and column 4 as \(C\) times column 2 plus \(D\) times column 3. The projected pair signs give \(A,D>0,\ B,C<0\). Keeping the components transverse to that projection in the determinant gives the **exact** moving identities
\[
 [124]_T=D P_1-BP_2,\qquad [134]_T=-CP_1+A P_2 .
\]
In particular the four block tests are equivalent to \(P_1,P_2\ge0\), and \(H=\alpha(T)P_1+\gamma(T)P_2\) with \(\alpha,\gamma\) strictly positive smooth functions. At \(T=0\) this also says that \((v,H)\) are smooth independent target coordinates. Indeed with the projected block fixed, \(u,v\) are independent height coordinates modulo the two projected directions, and \(H=\alpha(0)u+\gamma(0)v\) with constant positive \(\alpha(0),\gamma(0)\) in that variation.

## Exact reached fiber

The old tetrahedron is necessary before imposing the block tests: the pair tests on the target vector and the four defining mixed inequalities remain strict or valid as in the [single middle cut](common-triple-middle-cut.md). At the rank-two anchor the \(v\)-ray of the cone from the tetrahedron calculation has weak pair tests by continuity from strictly positive frames; in this sentence the ray is \(e_1-([156]_0/[256]_0)e_2\), not the height coordinate \(v\). One of the endpoint rays gives a strict pair test unless the pair is \(16\), for which this third ray gives it. Hence the target-vector tests are strict throughout a neighborhood. The other exterior triples stay strict uniformly for sufficiently small fusion components. Thus the lift on the old tetrahedron is precisely the cut by \(P_1,P_2\ge0\): sufficiency in a strict block follows by the moving three-pair argument, and the boundary is obtained by closure as below.

Let \(T_i\), \(i=1,2,3\), be the nonzero vertices of the old tetrahedron at its apex \(T=0\). At the joint anchor \(-\partial_T P_2(T_i)>0\) for each \(i\): the planar rays themselves contribute zero but every \(T_i\) has a strictly positive coefficient of the \(e_6\) ray. Set \(b_i=-\partial_T P_2(T_i)\), which remain strictly positive nearby. Then \(P_2\ge0\) is possible only for \(v\ge0\), and for \(0<v\ll\min b_i\) its cut is the small tetrahedron with vertices \(0,vT_i/b_i\). On its cap plane \(P_2=0\), the sign of \(P_1\) is exactly the sign of \(H\), since \(\alpha>0\). Therefore the reached ridge quadrant is exactly
\[
 v\ge0,\qquad H\ge0.
\]
For \(v,H>0\) take a relative interior cap point and move slightly into the small tetrahedron: \(P_1,P_2\) and the defining mixed tests are all strict there. At \(v>0,H=0\) the fiber is the entire cap triangle. Its every point is a limit from \(H>0\) by keeping cap barycentric coordinates and then moving a small distance inward. At \(v=0,H\ge0\) the fiber is the apex, obtained by the shrinking tetrahedra. For both coordinates positive the remaining cut \(P_1\ge0\) is inactive if \(u\ge0\), and clips the apex if \(u<0\). The exact two tests, not a model polytope inferred from a tangent cone, specify this fiber.

## Physical labels and a collision of restrictions

On the ridge evaluate complementary minors at \(T=0\); this is a valid target representative even when the particular lift is excluded by \(P_1<0\). The bracket \(3489\) is a positive unit times \(v\), exactly as at the middle cut. For \(1289\) and \(2389\) the complement is the block of the first four exterior columns together with inside column 3 or 1, respectively. Its augmented five-column determinant with the alternating kernel appended expands in the top row as that inside mass times \(H\), up to the orientation factor. The exterior duality coefficient gives exactly the corresponding physical bracket (equivalently compare the cofactor coefficients in the Cauchy–Binet expansion). The units are positive from that expansion in a positive exterior frame. Thus these two distinct ambient brackets restrict to the **same** wall on the ridge. In particular the older physical \(1789\) bracket remains strict: its complement at the joint anchor has two inside columns whose difference is a nonzero multiple of the target vector, plus the first three planar exterior columns. The target vector has a nonzero component transverse to their plane, so the complement still has rank four.

At the joint corner no other physical brackets vanish except the original two outer equations: a complement with no inside column gives those two; one with one inside column gives a new zero precisely when its four exterior columns are the whole rank-two block; one with all three inside columns contains a strict determinant involving the target vector and two exterior columns. For a complement with two inside columns, rank can fail only for the proportional pair \(1,2\) and an exterior triple in the block. Of those triples only \(234\) has a physical complementary bracket (a union of two disjoint consecutive pairs). These checks also distinguish the present joint wall from a transverse meeting of the two isolated physically labeled caps.

The [exact replay](../script/check-common-triple-joint-cut.py) checks complementary bracket zeros and all source minors across the apex, the cap and the clipped interior. The quadrant describes reach on the double ridge, not the neighborhood in the two outer openings. The next comparison must keep both ambient brackets \(1289,2389\) before restricting to the ridge; identifying their common restriction is not a license to omit either ambient divisor.
## Joint coefficient after the two outer residues

Fix the projected block in the transverse height variation, so \(r=\gamma(0)/\alpha(0)>0\) is constant. Then there is an exact affine fiber identity
\[
 P_1+rP_2=H F(T),\qquad F(0)=1/\alpha(0).
\]
To prove divisibility by \(H\), first set \(H=0,\ v>0\). The cap plane \(P_2=0\) has a relatively open triangle where \(P_1=0\). Both are affine, and at \(T=0\) they satisfy \(u=-rv\), so \(P_1=-rP_2\) identically as affine fiber functions. The coefficients are polynomial in the varied anchor heights (one can keep \(e_1,e_2,e_5,e_6,D\) fixed), hence the identity extends along \(H=0\) through \(v=0\), and \(H\) divides the left side. Since \(F\) is affine in \(T\) and smooth at the joint corner, it is strictly positive on the old tetrahedron for sufficiently small fusion components. This condition can be imposed locally at each fixed strict projected anchor.

Let \(I(v,H)\) denote the raw coefficient after taking the two outer residues in the smooth pivot convention of the [first cut](common-triple-exterior-cut.md). In the reached interior it is the maximum integral over all four old vertices, as in the middle cut. Use the dual substitution
\[
 t_1=U/H,\qquad t_2=rU/H+V/v,\qquad
 U\ge0,\quad V\ge-rUv/H .
\]
The scalar \(vH I\) then integrates the exponential of minus the maximum of the four linear forms
\[
 U F(T_i)+V P_2(T_i)/v+t_3 P_3(T_i)+t_4 P_4(T_i)
 \qquad (T_0=0).
\]
The other two weights stay strict. For \(V\ge0\) use the apex term as a uniform product exponential majorant. For \(V<0\) use any nonzero vertex, where \(P_2(T_i)/v=1-b_i/v\le-1\) for sufficiently small \(v\); this gives the majorant with \(|V|\). For every fixed \(V>0\) the apex term wins as \(v\to0\). For fixed \(V<0\) the integrand tends to zero. The moving domain constraint does not remove any \(V\ge0\). This gives the ratio-uniform limit and also both sequential limits: when \(H\) goes first at fixed \(v\) the constraint disappears for \(U>0\); when \(v\) goes first at fixed \(H\) the negative \(V\) region disappears apart from a null boundary. Thus
\[
 \lim_{v,H\downarrow0} vH\,I(v,H)
   =\frac{\alpha(0)}{P_3(0)P_4(0)}\bigg|_{v=H=0}
\]
with the same ordered coefficient in either order, up to the wedge sign. The smooth tangential factor is restored in the same convention as the single cuts; no special-pivot pole is divided out. This is a statement about the form **on the double ridge**. The orders that take either \(1289/2389\) or \(3489\) before reaching that ridge remain separate ambient questions.

The [ambient follow-up](common-triple-ambient-collision.md) resolves the four independent leading orders before the ridge and distinguishes the two physical bracket equations.

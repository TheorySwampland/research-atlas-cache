# Normal cone at the rank-two five-column source

When all five inside columns have rank two, both previous interval pivots fail. The germ of the reached \(6789\) wall now has the cone of nonnegative \(2\times2\) matrices of rank at most one as its transverse geometry. The vertex has a single nonnegative lift. In the ray chart the leading transverse form is the three-factor logarithmic form, with its angular factor coming from the two exterior heights.

## Exact fixture and a pivot-free chart

Take the original exterior columns \(e_j=E+(j-6)V\), and replace the inside columns by \(p+iq\), where
\[
 p=(1,0,-4,0)^t,\qquad q=(0,1,5,0)^t .
\]
Then \(\det(p,q,E,V)=23\). The 60 maximal minors with two inside and two exterior labels are \(23(j-i)(l-k)>0\), and all others vanish by ranks. The [exact replay](../script/check-rank-one-normal-cone.py) checks the 126 minors and all physical zeros. The strict inside quotient order and strict exterior rank-two positivity hold at the fixture.

Use a rank-two exterior section (the exterior plane is fixed in a target row frame). Choose normalized inside quotient columns \((1,x_i)\) with strictly increasing \(x_i\), and write their remaining coordinates in the exterior plane as ordinates \(y_i\). Their three consecutive slope differences are two-vectors \(d_i\). Write \(b_i\) for the same linear differences of the kernel row divided by the positive first quotient coordinates. At the fixture \(b=(45,-120,210)\), so the signs \(+,-,+\) persist. The operation of taking differences kills exactly an affine function of \(x\), and translations along the exterior fiber add the same vector to each \(d_i/b_i\). Thus the four residual target coordinates transverse to the inside-rank-two image can be taken to be
\[
 v_1=d_1/b_1-d_2/b_2,\qquad v_3=d_3/b_3-d_2/b_2 .
\]
The section \(d_2=0\) is smooth, including when all three differences vanish. In its translated fiber the three normalized differences are \(w+v_1,w,w+v_3\). The augmented \(H\) vanishes exactly when \(\det(v_1,v_3)=0\), by quotienting the two inside quotient rows and then the kernel row. Its local equation is a nonzero unit times that determinant. This is a singular target hypersurface at the vertex, so this calculation does not treat \(H\) as a smooth coordinate there.

## Reachability

Let \(e_6,e_9\) be the exterior endpoints in the section \(d_2=0\) and define
\[
 K=\{z:\det(z,e_6)\ge0,\ \det(z,e_9)\ge0\}.
\]
It is a pointed simplicial cone, and the middle exterior columns are strictly positive combinations of \(e_6,e_9\). Under translation the exterior columns are \(e_j+\kappa_jw\). For a nonnegative lift of \(H=0\), the positive cofactor sum forces inside rank at most three. Equivalently, the three vectors \(w+v_1,w,w+v_3\) span at most a **line through zero** in the two-dimensional exterior plane. In the determinants testing consecutive inside triples against an exterior column, the shift \(\kappa_jw\) then drops out.

The consecutive triple conditions imply all inside triple conditions by weighted averaging of the secant slopes after testing against each exterior column. Using the signs of \(b_i\), they are equivalent to
\[
 -w,\quad w+v_1,\quad w+v_3\ \in K .
\]
They imply \(v_1,v_3\in K\). Conversely if these two vectors are in \(K\) and linearly dependent, \(w=0\) gives a rank-at-most-three inside lift with all the triple tests nonnegative. All two-inside/two-exterior tests stay strict there by the fixture. Thus reachability is exactly \(v_1,v_3\in K\), \(\det(v_1,v_3)=0\). Choosing the two endpoint rays of \(K\) as a basis gives the nonnegative rank-one matrix cone (including zero). At zero, the same necessity puts \(w\) and \(-w\) in \(K\), so the nonnegative lift is unique in the fiber. At \(v_1=\alpha e,v_3=\beta e\), with \(\alpha,\beta>0\) and \(e\) an interior ray, the lift interval is \(w=-r e,\ 0\le r\le\min(\alpha,\beta)\); the other source tests remain strict for this whole shrinking interval.

## Leading form and its angular factor

Use the common normalized source ridge form, including its target volume, from [the source calculation](five-span-source-form.md). In smooth source coordinates \((v_1,v_3,w,z)\), with \(z\) along the rank-two stratum, its singular factors here are \(A,B,D_9,D_3\). The other factors \(Q,D_4,D_8\) are strict at the fixture. For four consecutive normalized inside columns, the four-minor is a nonzero signed quotient unit times the determinant of the two consecutive difference vectors. Consequently
\[
 A\ \propto\ \det(v_1,w),\qquad B\ \propto\ \det(w,v_3).
\]
The proportionality units depend on the quotient chart and the \(b_i\), and are smooth and nonzero; they do not depend on a ray at the vertex.

Use the endpoint-ray frame for \(K\), and put \(e=(1,x)\). Introduce transverse coordinates
\[
 v_1=(\alpha,\alpha x),\qquad v_3=(\beta,\beta x+\xi),
 \qquad w=(-r,-rx+\eta).
\]
The absolute volume Jacobian is \(\alpha\), including all six source normal directions. The two determinant equations are \(\alpha\eta\) and \(-r\xi-\beta\eta\), and the absolute normal Jacobian in \((\eta,\xi)\) is \(\alpha r\) on the positive fiber. After the two normal residues the factor is therefore \(1/r\). On this cut the two remaining singular triple factors \(D_9,D_3\) are positive units times \((\alpha-r)\det(e,e_9)\) and \((\beta-r)\det(e,e_6)\). Their exterior arguments can use the section columns because the shift is along \(e\). If \(e\) is written in the two endpoint rays, the product of these height tests is a positive unit times \(x\). This supplies the angular denominator that is absent from a bare three-factor contour.

In particular the normal relative form near the three colliding fiber roots has, in the common oriented convention, density
\[
 \frac{G(\alpha,\beta,x,r,z)}{x\,r(\alpha-r)(\beta-r)}
        \,dr\,d\alpha\,d\beta\,dx ,
\]
with the tangential form along \(z\) understood. Its unit \(G\) is obtained by dividing the smooth source volume coefficient by the four displayed normal units, the height unit and \(Q D_4 D_8\); at the vertex its value depends on \(z\), not on the ray. Close the local part of the contour on the \(r=0\) side: its residue is \(G(\alpha,\beta,x,0,z)/(x\alpha\beta)\). On compact interior ray intervals the other exterior residues are away from the three-root cluster and do not contribute to this leading transverse singularity (any same-side merging is handled by a contour around the group). Thus the leading transverse logarithmic form is
\[
 d\log\alpha\wedge d\log\beta\wedge d\log x
\]
times the inherited nonzero oriented tangential density. The statement is local in the interior ray variable; the normal model itself has four facets, at \(\alpha=0,\beta=0,x=0,x=\infty\). With each residue written with its own normal first, the relative signs in the displayed order are \(+,-,+,-\). This identifies the leading normal model and the origin of all its factors. It does not yet compare the full tangential density and the four actual facet forms uniformly up to the endpoints.

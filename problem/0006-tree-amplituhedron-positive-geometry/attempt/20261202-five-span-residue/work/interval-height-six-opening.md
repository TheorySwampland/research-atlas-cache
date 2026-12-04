# Height-six corner: angular residues and the joint opening cone

The [intrinsic strict contour](interval-intrinsic-rank-one-form.md) gives both the full angular radial residue at \(h_6=h_7=h_8=0\) and the exact reached region when \(h_6\) opens. The angular wedge has four analytic directions over its two reached sides. After opening \(h_6\), four distinct real walls meet in three height normals.

## Angular wedge and its four directional residues

Keep \(u,p>0\) near one in the endpoint frame, and put \(m=uq-pv\), \(\lambda=8+28p/u\). In the height-six residue \(x=0\), the active exterior tests are \(v(1+56r),\,m-(\lambda v+28m/u)r\); \(p+(q+8)r\) stays strict on the positive inside interval. The other exterior pairs follow from adjacent order, including the nonnegative heights \(v,q\). Exact reachability is \(v,m\ge0\), with feasible lift
\[
 0\le r\le\min(\alpha,\beta,m/(\lambda v+28m/u))
\]
when \((v,m)\ne(0,0)\); at the vertex the last bound disappears. The \(m=0\) side has one lift, whereas the \(v=0\) side retains an interval.

Put \(t=m/v\) and cut \(v=0\) radially in this direction chart. Because \(dv\wedge dq=(v/u)\,dv\wedge dt\) modulo the tangential \(du,dp\), the coefficient after the height-six cut and then the radial cut is
\[
 \frac{dt}{u}\sum_{r_i=0,-1/56,-p/8}
 \operatorname{Res}_{r=r_i}
 \frac{dr}{r(\alpha-r)(\beta-r)(1+56r)(p+8r)
            [t-(\lambda+28t/u)r]} .
\]
The sign uses the radial logarithm first. At \(u=p=1,\alpha=1/20,\beta=1/10\), the poles \(0,-3/7,-1,\infty\) have residues \(200,-548800/5643,1600/1701,-36861800/355509\), respectively. The latter sum with the other three to zero. The positive direction interval is only \(0<t<\infty\). The \(t=-p\) line is \(q=0\), a genuine column-8-zero pinch on another angular patch with \(p<0\) and \(0<-p/8<\min(\alpha,\beta)\). The other extra direction is the continuation of the exterior \(678\) pinch; it is reached once \(x>0\) as shown below.

The leading inside rank drop is uniform over the whole reached angular wedge, including arbitrary relative rates of approach. The \(r=0\) term is exactly \(1/(p\alpha\beta vm)\) before the \(1/u\) Jacobian. The two remaining roots stay bounded away from zero and from each other for \(u,p\) near one and \(q\) small. At either root the middle determinant is \(m+|r|(\lambda v+28m/u)\gtrsim v+m\), and the left determinant or its derivative has one factor \(v\). Thus these terms sum to \(O(1/[v(v+m)])\), at most \(O(\alpha\beta\,m/(v+m))\) relative to the first term, uniformly. The leading normal form after the angular cut is the four positive logarithms with common tangential coefficient \(1/(up)\) in the corresponding order.

## Exact joint opening with \(x>0\)

Still keep both inside magnitudes strictly positive and small, and write \(\nu=\min(\alpha,\beta)<u/28\). Let
\[
 d=\frac{(28+56u)\nu}{1+56\nu},\qquad b=\frac{56+28/u}{\lambda}.
\]
The exact transverse region near the fixture, allowing \(x=0\), is
\[
 x\ge0,\qquad m\ge0,\qquad v+dx\ge0,\qquad v+bm\ge0 .
\]
To see this for \(x>0\), write \(h=ux+v\), \(k=(p h+m)/u\), and use \(A=28x+56h,\ B=\lambda h+28m/u\). The four inequalities imply \(h,k>0\), since \(d<u\). Conversely a nonnegative lift has nonnegative heights, so \(A>0,B\ge0\); the bound \(v+A\nu\ge0\) implies \(h>0\), and then \(B>0\) after requiring \(m\ge0\). The complete lift condition is
\[
 \max(0,-v/A)\le\min(\nu,m/B).
\]
Its two nontrivial comparisons are \(v+A\nu\ge0\) and \(Am+Bv\ge0\). The first is a positive multiple of \(v+dx\); the second is exactly \(h[(56+28/u)m+\lambda v]\). The last adjacent exterior test is strict on this small lift interval, so no hidden inequality enters. At \(x=0\) these four inequalities reduce to the angular wedge already proved.

The first face is the angular one, the second is a \(0/m\) pinch, the third is the \(67\) lower root at the active inside upper root, and the fourth is the \(67/78\) exterior pinch. When \(v+bm=0\) is the unique active face and \(x,m>0\), the two exterior minors vanish at the same allowed lift and \(6,7,8\) are positively proportional. Up to the positive rescalings \(a=dx,\ c=bm\), this is the non-simple cone \(a,c,a+v,c+v\ge0\). The exact cone concerns reachability, not the claim that the full analytic form on this slice has only those four poles.

The [exact replay](../script/check-interval-height-six-opening.py) checks the angular coefficients, the separate column-zero continuation, and the all-minor and projected-rank data for all four joint opening walls.

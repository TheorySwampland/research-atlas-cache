# Uniform joint rank drop and height opening in moving-root coordinates

The [seven-line height opening](interval-height-six-radial-form.md) freezes the inside magnitudes. A different neighborhood, with the actual lower and upper exterior roots both small, permits all four active coordinates to shrink together. The leading six-facet form is uniform over the whole reached cone in this neighborhood, including arbitrary relative rates of approach to its walls.

## Exact root chart

Use the endpoint frame of the [intrinsic contour](interval-intrinsic-rank-one-form.md). Keep \(u,p>0\) near one, let \(h=ux+v,\ m=uq-pv,\ \lambda=8+28p/u\), and write \(A=28x+56h,\ B=\lambda h+28m/u\). The two moving exterior roots are \(L=-v/A,\ U=m/B\). Inverting,
\[
 v=-\frac{(28+56u)xL}{1+56L},\qquad h=x\frac{u-28L}{1+56L},\qquad
 m=\frac{\lambda hU}{1-28U/u}.
\]
This is smooth in the resolved variables \(x,v/x,m/x\) even at \(x=0\). At \(x>0\), all heights are strict for small \(L,U\): \(h>0,\ h_8=(ph+m)/u>0\). The final exterior test \(p+(8+h_8)r\) is strict on the small inside interval. Consequently the full real lift condition, without sorting the two inside upper roots, is
\[
 \max(0,L)\le\min(\alpha,\beta,U).
\]
The six reached walls are the same six inequalities as in the [interior rank-two pinch](interval-rank-two-six-face.md), now near the height-six opening. There is one separate height logarithm \(d\log x\).

At fixed \(x,u,p\), the Jacobian in order \((U,L)\) is positive and equals \(AB/[(1+56L)(1-28U/u)]\): the two derivatives are \(dv/dL=-A/(1+56L)\), \(dm/dU=B/(1-28U/u)\). Together with \(dv\wedge dq=dv\wedge dm/u\) modulo passive differentials, this cancels both slope factors in the intrinsic contour. Its exact density in the order \(d\log x,d\alpha,d\beta,dU,dL\), up to the inherited sign and tangential volume, is \(1/[u(1+56L)(1-28U/u)]\) times the sum of three lower residues of
\[
 \frac{dr}{r(\alpha-r)(\beta-r)(r-L)(U-r)(p+Cr)},\qquad C=8+h_8 .
\]
The third lower root \(V=-p/C\) remains part of the exact form. Setting \(C=8\) on the radial face is compatible with the previous direction chart under this explicit change of variables.

## Uniform leading density

Put \(Q=(\alpha,\beta,U)\), \(D=\prod_i Q_i(Q_i-L)\), \(N=\sum_{i<j}Q_iQ_j-L\sum_iQ_i+L^2\), and \(\epsilon=\max(\alpha,\beta,U,|L|)\). The first two residues combine to
\[
 \frac{pN-C\prod_i(Q_i-L)}{p(p+CL)D},
\]
regular through the artificial switch \(L=0\). Another way to bound this expression uniformly is to set \(H(t)=\prod_i(Q_i-t)^{-1}\). The two terms together are the divided difference of \(H(t)/(p+Ct)\) between \(0\) and \(L\). On the reached interior \(Q_i>\max(0,L)\), so for every \(t\) between those two endpoints
\[
 H'(t)=H(t)\sum_i(Q_i-t)^{-1}>0,\qquad
 \frac{H(t)}{H'(t)}\le 2\epsilon/3.
\]
It follows that \((H(t)/(p+Ct))'=p^{-1}H'(t)(1+O(\epsilon))\) uniformly. Now \(N/D=\int_0^1 H'(sL)\,ds\gtrsim\epsilon^{-4}\), because each positive \(Q_i-sL\) is at most \(2\epsilon\). The third residue stays uniformly bounded since \(V=-p/C\) is separated from the moving roots. Finally the remaining exact Jacobian factor differs from \(1/u\) by relative \(O(\epsilon)\). Thus the full normalized coefficient is
\[
 \frac{N}{upD}\bigl(1+O(\epsilon)\bigr)
\]
uniformly, including as \(x\downarrow0\) within this resolved neighborhood. Wall statements are interpreted from the reached interior. This argument neither discards the third pole from the exact expression nor assumes that all active gaps vanish at comparable rates. The two target simplex chambers give the signed unit first residues of the leading \(N/D\) form.

The [exact replay](../script/check-interval-height-six-moving-root.py) checks the Jacobian, the two-residue identity and the source and projected matrices at positive \(x\) on all six separate walls, at the apex, and in the interior. Directions with large \(L\) or \(U\) are outside the uniform estimate.

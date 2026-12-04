# Double interior fusion has a four-wall normal cone

At strict exterior heights, the two interior quotient gaps \(g_2,g_3\) can close simultaneously. The target then forces a genuine triple fusion \(234\). The local transverse cone is a quadrilateral cone, not a product of the two single-fusion faces: two additional inside-rank walls meet them. The leading normalized transverse form has unit residue on each of the four walls.

## Reached target by an anchored lift

Use the [single-gap chart](interval-interior-gap.md), with \(g=g_2,\ h=g_3\) and \(q_j\) the four consecutive secants. The other two gaps stay positive. In a fixed affine frame set the lift parameter \(t=0\) by imposing \(y_3-y_2-gq_1=0\). This condition is smooth even at \(g=0\) and its slope stays strictly positive by kernel alternation. In that frame define
\[
 \Delta=q_4-q_1,\qquad J=hq_4-(y_4-y_3)
\]
at \(t=0\). Restrict to the open retained convexity patch \(\Delta>0\) and strict adjacent exterior tests. Write \(a_0=(y_3-y_2)'\), \(b_0=-(y_4-y_3)'\), so \(a_0,b_0>0\) at the double tie and nearby; primes are lift derivatives. The three affine inequalities in the interior are
\[
 gT_1=(a_0-gq_1')t,\qquad
 hT_3=J+bt,\qquad
 ghT_2=g(h\Delta-J)-ct,\quad
 b=b_0+hq_4',\quad c=gb_0+ha_0.
\]
The affine endpoint-gauge adjustments preserve these identities. Write \(A=a_0-gq_4'>0\). The \(T_2\) upper root must be no lower than either the \(T_1\) or the \(T_3\) lower root. The two comparisons reduce exactly, with all divisions by positive factors, to
\[
 -D\le J\le E,\qquad
 D=(b/A)g\Delta,\quad E=h\Delta .
\]
Indeed the second comparison has numerator \(bg(h\Delta-J)+cJ=h(bg\Delta+AJ)\). The feasible lift has size \(O(g+h)\) in this anchored frame, using \(|J|\le D+E\) for the lower roots and \(g(h\Delta-J)/c=O(g+h)\) for the upper root. Therefore the exterior tests stay strict across the entire interval. The formula for the target region on the closure holds by continuity and exact source positivity: at \(g=0<h\) the anchored equality is forced and gives the fused 23 lift with \(0\le J\le E\); at \(h=0<g\) the \(T_3\)-anchor is forced and gives fused 34 with \(-D\le J\le0\). At \(g=h=0\), convexity around the tie forces both ordinate differences zero, and the three columns are positively proportional. Conversely the retained convexity and strict exterior tests suffice for this fused source.

At fixed passive data, \(g,h,J\) are independent smooth target coordinates before imposing the inequalities. For example in the affine ordinate frame \(y_1=y_5=0\), \(y_2\) is free, \(y_3=y_2+gq_1\), and varying \(y_4\) varies \(J\) with slope \(-1-h/g_4\ne0\). Thus \((D,E,J)\) give a smooth normal chart at the double tie. Set \(W=J+D\); the exact region is \(D,E,W,D+E-W\ge0\). The faces \(D=0,E=0\) are the two fusion faces; the faces \(W=0,W=D+E\) are the \(T_3/T_2\) and \(T_1/T_2\) pinches, respectively, giving inside \(2345\) and \(1234\) rank drops. No exterior pinch participates on this patch.

## Leading chamber form

For \(g,h>0\), write the normalized target form in the [strict-base volume](interval-strict-base-volume.md) and keep a strict exterior test as projective gauge. The only two contributing chambers to the leading normal form are the sections \(t=0\) and \(t=-J/b\). In the former \(T_2=(E-J)/h,\ T_3=J/h\); in the latter \(T_1=-(a_0-gq_1')J/(bg),\ T_2=A(J+D)/(bg)\). The two inside logarithmic wedges therefore have the common \((\Delta,J)\) density
\[
 \frac{E}{\Delta J(E-J)}-\frac{D}{\Delta J(J+D)}
   =\frac{D+E}{\Delta(E-J)(J+D)} .
\]
This equality uses the leading tangential exterior volume, the same in both sections as their separation is \(O(g+h)\). Pullbacks of these exterior test coordinates agree to leading order on the transverse blowup; no derivative in a blown-up normal direction survives in the common leading tangential wedge. The regular third section has no leading density there; equivalently the maximum-lower sections give the two actual target cells covering the transverse cone. The switch at \(J=0\) cancels in the leading rational form.

The quotient base contributes \(d\log g\wedge d\log h\) times the retained \(\operatorname{Gr}(2,3)\) chart and two duplication logarithms, up to overall orientation. This follows from \(x_3=x_2+g,\ x_4=x_2+g+h\), whose ordered abscissa Jacobian is one. Replace the gaps by \(D,E\); the dependent log terms vanish against the leading passive wedge. With \(d\log\Delta\) included in that passive volume, the normalized leading normal form in the order \(dD\wedge dE\wedge dW\) is
\[
 \frac{(D+E)\,dD\wedge dE\wedge dW}
 {DE\,W(D+E-W)} .
\]
Its residue at either pinching side is the unit two-gap logarithmic form, up to induced sign. At \(D=0\) the remaining density \(1/[W(E-W)]\) is the unit quadrant form in \((W,E-W)\); the same holds at \(E=0\) with \((W,D-W)\). Thus both single-fusion residues meet the other boundaries in the expected leading normal geometry, not in a two-face crossing alone.

The [exact replay](../script/check-interval-double-interior-gap.py) checks the common density, the true triple-fusion source and the four individual facet openings in all 126 source minors, including rank after projection. The calculation is local with strict exterior tests and strict retained convexity.

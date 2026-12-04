# Opening the triple-height corner off the angular face

On \(6789=0\), the triple-zero height corner of the pinned fixture has a quadrilateral of reached directions when **all** three heights can open. Its normalized radial coefficient has seven projective polar lines, not four. The angular restriction agrees with the independently normalized four-pole angular line. The extra lines are continuations of other real facet patches of the same height chart.

## Exact reached quadrilateral

Keep the strict inside quotient and the rank-three ray in a fixed frame, with \(h_6=1\). Write \(P,R,S\) for the raw ray positions of columns \(7,8,9\) before exterior shear. The pinned fixture has \(P=1+28t,\ R=2-8t,\ S=1+t\), and inside tests \(T_1=2-48t,T_2=2+120t,T_3=2-420t\). The inside interval is \([L,U]=[-1/60,1/210]\). The three positions are strictly positive on that interval; for sufficiently small heights all exterior pair minors involving 6 stay positive. These strict bounds persist in an open set of tangential data. Hence the remaining inequalities are
\[
 h_7,h_8,h_9\ge0,\qquad M=h_7R-h_8P\ge0,\qquad N=h_8S-h_9R\ge0,\qquad h_7S-h_9P\ge0.
\]
With \(p=P/R,\ s=S/R\), both ratios increase with \(t\), and the affine positions imply an exact relation \(s=a+bp\), with \(a,b>0\) on the patch. At the fixture \(a=27/64,b=5/32\). For \(h_7,h_8>0\), the nonconsecutive pair test follows from the other two. A lift exists exactly when some \(p\in[p_L,p_U]\) has \(p\le h_7/h_8,\ a+bp\ge h_9/h_8\). Thus the exact homogeneous conditions are
\[
 h_9\ge0,\quad h_8\le h_7/p_L,\quad h_9\le s_Uh_8,\quad h_9\le a h_8+b h_7 .
\]
They imply nonnegative heights and include the zero-height cases: \(h_8=0\) forces \(h_9=0\), and \(h_7=0\) forces the vertex. Exterior shear cancels in the pair determinants, so this conclusion is exact in the fixed-data height slice, not only linearized.

For \(x=h_8/h_7,\ y=h_9/h_7\), the reached region is
\[
 0\le x\le4,\qquad 0\le y\le\min((211/412)x,(27/64)x+5/32).
\]
Its four sides are the angular edge, the \(T_2/M\) (234/78) pinch, the \(T_3/N\) (345/89) pinch, and the \(M/N\) (789) pinch. The two upper sides meet at \(x=206/119\). The [regular residue calculation](regular-interval-corner.md) already normalizes these three non-angular pinch types; the last one has three consecutive exterior columns positively proportional. All four faces are reached by exact lifts in the replay below.

## Radial coefficient and pole audit

Use the unit [strict-base form](interval-strict-base-volume.md). In the common frame choose shear \(s_6=0\); the homogeneous coordinate of column 9 is \(S\), positive in the original region. The two exterior positions of the pivot simplex are \(\theta_7=h_9P/(h_7S)\), \(\theta_8=h_9R/(h_8S)\). Then
\[
 \theta_8-\theta_7=h_9M/(h_7h_8S),\qquad 1-\theta_8=N/(h_8S).
\]
At fixed heights and \(S=1\) the exterior simplex wedge has volume \(h_7h_8\,dP\wedge dR/(PMN)\). For a general ray scale this is the gauge section of the homogeneous form; the inside log factors are evaluated in the same scale. Wedge with the three height logs, substitute \(M=h_7m,\ N=h_7n\), and set \(m=R-xP,\ n=xS-yR\). The radial residue, up to the common tangential volume with its fixed order, is
\[
 \frac{dx\wedge dy}{y}\;\sum_{r\in\{t_{T_2},t_P,t_n\}}
 \operatorname{Res}_{t=r}\frac{dt}{T_1T_2T_3Pmn}.
\]
The six linear tests have exactly the same signs as the strict simplex chart: lower \(T_2,P,n\), upper \(T_1,T_3,m\). In the reached region \(m'=-8-28x<0\) and \(n'=x+8y>0\). The simultaneous scale coordinate can equivalently be reinstated by contraction of the homogeneous six-test volume before the quotient. If the frame uses raw positions with nonzero \(s_6\), the first exterior test is \(P-h_7s_6\); its difference from \(P\) vanishes in the radial residue. The pair tests \(m,n\) are unaffected by this common shear.

Several checks distinguish this form from the canonical form of the fixed-data quadrilateral alone.

* At \(y=0\) the \(n\) root is the \(S\) root, and the product \(n=xS\) gives \(d\log x\) times precisely the previous angular contour. The ordered sign is from the position of \(dy/y\). At the other three reached sides exactly one left term carries the generic physical pinch: \(T_2\) for \(T_2/M\), and \(n\) for \(T_3/N\) and \(M/N\). These are the isolated pinches of the strict-base form, in the same common volume.
* After exact cancellation, the coefficient of \(dx\wedge dy\) has simple poles on the six finite lines
  \[
  x=0,\quad y=0,\quad x=4,\quad 5x-8y=0,\quad 211x-412y=0,\quad 27x-64y+10=0.
  \]
  Its numerator has degree four with no common factor with the denominator. In the other projective chart \(x=1/u,\ y=v/u\), the coefficient, including the coordinate Jacobian, has one more simple line \(u=0\). The extra directions are \(x=0\), \(y=5x/8\), and infinity. The sloping extra line is the collision of \(n\) with \(T_1\) at \(t=1/24\), outside the inside interval of this fixture; collisions involving two same-side roots cancel in the sum.
* All three extra lines correspond to facet equations reached after varying tangential data. For \(x=0\), lower \(R(0)\) to \(1/30\) so \(R=0\) at \(t=1/240\) within the strict inside interval, with all other positions positive. At \(h_8=0\) and \(h_9=h_7/4>0\), \(M\ge0,\ N\ge0\) force \(R=0\) and column 8 vanishes. A small positive \(h_8\) opens a nonzero interval. The line at infinity is the \(h_7=0\) wall: lower \(P(0)\) to \(7/30\) so the first pair test and \(M\) force \(P=0\) at \(t=-1/120\), with \(N\) strict for \(h_9/h_8=1/4\). Finally lower \(T_1(0)\) to \(1/5\), keeping its slope and the other inside tests, so it is the active upper root at \(1/240\); the \(T_1/N\) line now bounds the reached region. Varying \(h_9/h_8\) down from \(S/R\) opens each corresponding \(T_1/N\) interval. These are local reached patches of the continued divisor equations, not assertions about their global ambient irreducibility.

The [exact replay](../script/check-interval-three-height-cone.py) checks all 126 minors and projected ranks at the four quadrilateral edges and the three extra facet realizations. It also verifies the seven rational polar factors and the angular coefficient identity. The discrepancy with the four-sided canonical polygon persists on this transverse slice; a recursion must use the full varying tangential geometry rather than replace the radial form by the canonical polygon of one frozen fiber.

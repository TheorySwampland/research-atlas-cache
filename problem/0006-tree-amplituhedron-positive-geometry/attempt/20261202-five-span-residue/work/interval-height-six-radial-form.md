# Joint height-six radial form has seven polar lines

Open \(x=h_6\) from the [height-six angular corner](interval-height-six-opening.md) while \(v=h_7|_{x=0}\) and \(m=uq-pv\) open with it. The reached cone has four walls for small positive inside magnitudes. The actual normalized radial form has seven projective polar lines. The three beyond the touched four have exact real realizations after varying the tangential data.

## Radial normalization and classification

Start from the [intrinsic three-root contour](interval-intrinsic-rank-one-form.md), with \(u,p\) fixed and \(dv\wedge dq=dv\wedge dm/u\) modulo the other two exterior directions. Set \(z=v/x,\ w=m/x\). The two homogeneous exterior tests scale by \(x\); the third tends to \(p+8r\). The Jacobian of \((v,m)=(xz,xw)\) supplies exactly \(x^2\) modulo \(dx\). Thus the coefficient of the radial \(d\log x\) is
\[
 \frac{dz\wedge dw}{u}\sum_{\mathrm{left}}\operatorname{Res}
 \frac{dr}{(\alpha-r)r(\beta-r)
 [z+(28+56u+56z)r]\,
 [w-(\lambda(u+z)+28w/u)r]\,(p+8r)},
 \qquad\lambda=8+28p/u.
\]
This is a leading radial residue, with the full tangential volume of the intrinsic contour understood. All three left-root terms remain. In the chart \(\xi=x/v,\ \tau=m/v\), the change of direction volume has Jacobian \(-\xi^{-3}\), and the residue at \(\xi=0\) is precisely the previous angular radial form in the inherited ordered orientation. The replay below verifies the coefficient identity, not only its polar set.

Use \(u=p=1,\alpha=1/40,\beta=1/10\). In the \(x=1\) direction chart the reached sides are \(w=0,\ 8z+7=0,\ 7w+3z=0\); \(x=0\) completes the quadrilateral on the projective direction plane. Exact cancellation gives six simple finite factors:
\[
 w,\quad 8z+7,\quad 7w+3z,\quad 11z+14,\quad 1+z,\quad 1+z+w .
\]
There is also a simple line at \(x=0\), as certified by the angular coefficient identity. The numerator has total degree four and no common factor with the six finite linear factors. The pole \(11z+14=0\) is the \(67\) lower root coinciding with \(\beta\), not the active \(\alpha\). The other two extra lines are \(h_7=0\) and \(h_8=0\).

To identify the factors directly in homogeneous coordinates, the upper test is \(m-Br\); the left exterior slopes are \(A\) for \(67\) and 8 for the leading \(89\) factor. At \(r=-v/A\), the collision factor is \(Am+Bv=h_7[(56+28/u)m+\lambda v]\). The two factors are the column-7-zero and exterior \(678\) continuations. At \(r=-p/8\), the factor is \(m+Bp/8=(\lambda u/8)h_8\). The remaining moving collisions with an inside upper root give \(v+A\alpha\) and \(v+A\beta\). This accounts for all lines: same-side collisions cancel and the \(r=0\) upper collision gives \(m=0\).

## Real continuations of the extra lines

All three additional equations are reached away from this fixed slice, in real neighboring parts of the same chart.

* Make the smaller inside upper root \(\beta=1/40\) with \(\alpha=1/10\). The \(67/\beta\) wall is now active with both \(h_7,h_8\) positive. It is the same family of root collisions that is outside the original sector.
* For \(h_7=0\), use \(u=p=1,\ v=-x,\ m=x>0,\ \alpha=1/20,\ \beta=1/10\). At \(r=1/28\) the \(67\) and \(78\) tests force column 7 zero. The inside bounds and \(89\) test remain strict, and increasing \(v\) with \(x,m\) fixed opens an interval.
* For \(h_8=0\), use \(u=1,\ p=-1/25,\ x=v=1/100,\ q=-px\). Column 8 vanishes at \(r=-p/8=1/200\), with the \(67\) test and inside bounds strict. Increasing \(q\) opens the interval. At the exact zero-height wall \(C=8\) so the full \(89\) root and its radial version agree there.

The replay checks the analytic factors, angular overlap and all 126 source minors and projected ranks of these continuation fixtures. The three extra lines therefore cannot be dropped by treating the reached quadrilateral alone as the analytic recursion datum. This identifies local facet continuations, not a global list of divisors.

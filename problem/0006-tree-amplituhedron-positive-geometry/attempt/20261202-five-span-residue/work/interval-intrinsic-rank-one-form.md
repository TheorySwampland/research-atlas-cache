# Intrinsic form on the unresolved rank-one chart

The full \(6789\) form, including the third lower pole suppressed in the leading [six-face calculation](interval-rank-two-six-face.md), can be written on the original determinantal chart. A direct wedge calculation from the unit strict-height form gives its coefficient. The contracted angular fiber creates no additional first residue, and the two angular endpoint residues have the expected order signs on their strict-height patches.

## Anchored tests and the exact wedge

Use the \(T_2=0\) section of the [pivot-free rank-one chart](interval-rank-one-cone.md). Take exterior endpoint frame \(f=c_6,g=c_9\), with determinant one in that frame. Write \(c_7=uf+vg,\ c_8=pf+qg,\ e=f-xg\), and \(v_1=\alpha e,\ v_3=\beta e\). The lift translation is \(-re\kappa^T\). Set
\[
 h=ux+v,\quad k=px+q,\quad W=uq-vp,\quad
 A=28x+56h,\quad B=8h+28k,\quad C=k+8.
\]
The four heights are \(x,h,k,1\). The three adjacent exterior determinants are \(v+Ar,\ W-Br,\ p+Cr\), and the slope-adjusted inside tests are \(\alpha-r,r,\beta-r\). At strict positive heights the lower roots are \(0,L=-v/A,V=-p/C\), and the upper roots are \(\alpha,\beta,U=W/B\).

The moving exterior pivot \((f+56re,g-re)\) has determinant \(D=1+(56+x)r\). Its height coordinates in the strict chart are \(\rho=1/x,\ H_7=h/x,\ H_8=k/x\), unchanged by \(r\). At fixed \(x,h,k\), its two simplex positions satisfy
\[
 \theta_7=\frac{v+Ar}{hD},\qquad
 \theta_8=\frac{q+(56k-8x)r}{kD},\qquad
 \theta_8-\theta_7=\frac{x(W-Br)}{hkD},\qquad
 1-\theta_8=\frac{x(p+Cr)}{kD}.
\]
The inside divided differences in this pivot give the three arguments \((\alpha-r)/D,\ r/D,\ (\beta-r)/D\) up to fixed base factors, since the ray in the pivot is \((1,-x)/D\) and affine ordinate adjustments cancel in the differences. In the three inside log wedges, \(d\log(r/D)=dr/(rD)\) modulo base differentials. Thus only the \(d\alpha,d\beta\) terms survive from the other two inside logs. The exterior simplex numerator modulo \(dr\) is \(dv\wedge dq/(hkD^2)\), and the exterior simplex denominator is
\[
 \frac{x^2(v+Ar)(W-Br)(p+Cr)}{h^2k^2D^3}.
\]
The factor \(D\) left by this division cancels the inside \(1/D\) exactly. Wedging with \(d\log x\wedge dh/h\wedge dk/k\) in the strict-height base order, and observing \(du\wedge dp\wedge dv\wedge dq=x^{-2}dh\wedge dk\wedge dv\wedge dq\) modulo \(dx\), gives the full target factor, up to the common inherited sign,
\[
 du\wedge dp\wedge dv\wedge dq\wedge
 d\alpha\wedge d\beta\wedge\frac{dx}{x}
 \sum_{r_0=0,L,V}\operatorname{Res}_{r=r_0}
 \frac{dr}{(\alpha-r)r(\beta-r)(v+Ar)(W-Br)(p+Cr)} .
\]
The unit inside quotient form is understood. The common scale and base volume here come directly from the [strict-chart normalization](interval-strict-base-volume.md); no separate affine-gauge factor is assumed. The contour agrees with the positive-slope target chamber sum wherever all tests are strict. An apparent pole when two lower roots coincide cancels by enclosing the pair. In the six-face limit \(V\) is separated from the colliding active roots; this explains why it is absent from the leading normal cone even though its full term is nonzero.

## Descent and generic endpoints

Use the signed exterior second coordinate \(-g\) to write the intrinsic rank-one matrix as
\[
 \begin{pmatrix}s&t\\z&w\end{pmatrix}
 =\begin{pmatrix}\alpha&\beta\\x\alpha&x\beta\end{pmatrix},
 \qquad sw-tz=0 .
\]
The hypersurface dualizing generator \(ds\wedge dt\wedge dz/s\), up to orientation, pulls back to \(d\alpha\wedge d\beta\wedge dx\). Substitute \(x=z/s\) or \(x=w/t\) in the rational coefficient against this generator; the two expressions agree as rational sections. The contraction is the incidence small resolution of the rank-one cone. Its fiber over the zero matrix has codimension two in the resolution and cannot itself support a divisor or a first residue. This is explicit meromorphic descent of the full form; it is not a recursive residue claim at the zero matrix.

At \(x=0\) with \(v,q>0\), the three exterior factors specialize to \(v(1+56r), W-(8v+28q)r, p+(q+8)r\). They are precisely the adjacent determinants on the source height-six-zero chart, and \(dx/x\) gives the angular residue with no extra scale. At the reciprocal endpoint put \(y=1/x,\ r'=xr,\ \alpha'=x\alpha,\ \beta'=x\beta\). The three inside factors give \(x^{-3}\) and \(dr=x^{-1}dr'\); their \(x^2\) cancels the \(x^{-2}\) from the transverse volume. The angular logarithm changes sign, giving the other height-zero residue in the same normalization, now with \(u,p>0\). This checks the strict angular cases only. At the angular endpoint of the simultaneous six-face fixture some other heights also vanish; that intersection is not computed here.

The [exact replay](../script/check-interval-intrinsic-rank-one-form.py) checks the moving pivot and determinant factors, the wedge coefficient, the intrinsic dualizing pullback, and a rational value of the full three-root contour.

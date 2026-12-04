# Three physical normal orders at the exterior cap

At the rational fixture of the [first exterior cut](common-triple-exterior-cut.md), there is a full reached three-normal octant in physical bracket coordinates. All six ordered ambient residues agree, up to the sign of the normal order, with the normalized cap triangle. This tests taking the cap residue *before* the two outer ones, as well as taking it last.

## Making the three physical walls coordinate walls

Keep the external Vandermonde data and the exterior frame with third height \(\epsilon\) from the preceding fixture. Use \(a=b=c=10^{-6}\), and open by top-row \(+x,-y\) at the first and last exterior columns. Both \(D\) and the inside columns in the anchor frame are independent of \(\epsilon\) for these data. The third physical bracket \(1789\) is independent of \(y\), because column 9 lies in the bracket set. Its Cauchy–Binet polynomial is bilinear in \(x,\epsilon\):
\[
 p_{1789}=C_{00}+C_{10}x+(C_{01}+C_{11}x)\epsilon,\qquad C_{01}>0.
\]
Do not take residues in \(\epsilon-\epsilon_*\) off the ridge: there it is not the third wall equation. Instead use \(w=p_{1789}/C_{01}\), and solve for \(\epsilon\). Clear the denominator by scaling the final row by \(N=(C_{01}+C_{11}x)/C_{01}\), which equals one at the corner. In the cleared frame the physical bracket is \(C_{01}Nw\); the other two brackets are positive units times \(y,x\). These changes do not affect logarithmic residues and preserve the common normalization at the fixture.

## Exact reached octant

Use a single affine lift throughout the closed cube \(0\le x,y,w\le10^{-24}\). It is obtained by solving the four cyclic-minor equations with starting labels \(1,2,5,8\), and its gradient determinant is positive throughout, with nonzero constant term. For each of the 126 source minors its value at this lift is an augmented determinant divided by that positive determinant. Every nonzero augmented determinant has positive coefficients at its componentwise-minimal monomials. Each other monomial is divisible by one of the minimal ones and is bounded by \(10^{-24}\) times the corresponding monomial. The exact coefficient-sum bounds in the replay check that any negative higher terms are dominated. This certifies all source minors simultaneously for arbitrary normal ratios, including the axes and faces. The physical brackets force the opposite inclusion in the nonnegative octant locally in this slice. In particular, the all-order residue test uses three independently reached normals, not three equations through a point on an unknown side of the image.

## All orders and independent triangle scale

Expand the original nine-factor rank-four fan pulled from label 3, now in \(\mathbb Q[x,y,w]\). In each of the six lexicographic orders the consecutive normal poles are at most simple and six terms contribute to the triple coefficient. Using a fixed scalar orientation, the six sums are exactly equal. The omitted smooth base factor is the same in each order. Restoring the normal differentials adds only the permutation sign.

For the independent comparison, the [cap contour](common-triple-exterior-cut.md) gives the raw triangle scalar \(R_{\mathrm{cap}}\). In the fixture, \(d_1=5T\), \(d_2=(40/3)(D-T)\), with masses \((p_1,p_2,p_3)=(1,2,3)\). Write \(V=\det(e_1,e_6,v)>0\) and \(\rho=ds/d\lambda_{\mathrm{top}}\), with \(s\) the middle exterior four-minor. The four mixed factors in the standard simplex coordinates carry the common product
\[
 \frac{p_2^4p_3^3(200/3)^3[156][126]\,V^2(abc)^2}{(1+A)(1+B)} .
\]
The simplex Jacobian \(Vabc/((1+A)(1+B))\) cancels the standardization denominators. The two one-inside factors contribute the additional mass \(p_1p_3\), besides their exterior minors. Finally \(w=\epsilon-\epsilon_*\) on the ridge and \(\lambda=(1+B-574b)w\). Hence the expected scalar in the ambient affine convention is
\[
 \frac{R_{\mathrm{cap}}}{
 |\rho|\,(1+B-574b)\,p_1p_2^4p_3^4(200/3)^3[156][126]\,Vabc}.
\]
The [exact replay](../script/check-common-triple-three-normal.py) checks this equality against the six ambient sums, not just equality among the fans. All-order compatibility is only shown at this tangential anchor; exporting it to varying anchors and other exterior degenerations remains open.

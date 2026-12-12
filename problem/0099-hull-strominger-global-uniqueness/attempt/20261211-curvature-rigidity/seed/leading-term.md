# Leading term of a possible common factor

## Proposition

Continue the [two-relation obstruction](off-diagonal.md) for a separated solution on a complex three-torus. For the third profile \(a,b,w,s\), let \(\mathcal L\) be all complex polynomials of degree at most seven vanishing on the actual block, where \(a,b\) are real and \(s=\bar w\). Suppose the solution is nonconstant and \(F\) is a common irreducible factor of \(\mathcal L\). Then
\[
 2\le \deg F\le 6,
 \qquad ab-ws\ \text{ divides the highest homogeneous part of }F.
\]
In particular a third profile contained in any real affine hyperplane has two relatively prime polynomial relations of degree at most seven. The result applies cyclically and does not settle more general profiles.

## Expansion at a large block

The preceding argument already gives \(h_3\) constant, which we normalize to one. This coordinate rescaling preserves the form of the assertion since the block determinant is only rescaled. Absorb any constants in the other diagonal profiles as convenient, which has no effect on the highest homogeneous term. Write
\[
 H=
 \begin{pmatrix}
 a+p&w&\bar v\\
 s&b+q&u\\
 v&\bar u&1
 \end{pmatrix},
 \qquad u,q\text{ depend on }z_1,\bar z_1,\qquad
 v,p\text{ depend on }z_2,\bar z_2 .
\]
The diagonal functions \(p,q\) are real. Put \(P=\Delta_1 u,\ Q=\Delta_2 v,\ T=\operatorname{Re}((\partial_1 u)(\partial_{\bar2}v))\). Neither \(P\) nor \(Q\) vanishes identically since otherwise one matrix profile has a stationary point, contrary to [the separated theorem](separated.md).

Let \(\mathcal R(H)\) denote the traced expression on the right of (2) of [the off-diagonal calculation](off-diagonal.md) without \(\alpha'\). Put \(D=\det H\). The polynomials
\[
 D^3\big(T-\alpha'\mathcal R(H)\big)
 \tag{1}
\]
for each \(z_1,z_2\) belong to \(\mathcal L\), by the clearing argument there. We compute their leading parts. Scale \((a,b,w,s)\) by a real number \(n\to\infty\), keeping the other terms fixed, and suppose \(ab-ws\ne0\). Then
\[
 \mathcal R(H)
 =-\frac{wPQ+s\overline{PQ}}{n(ab-ws)}+O(n^{-2}).
 \tag{2}
\]
To see this, at the evaluation point subtract multiples of the last row and column to change \(H\) into \(\operatorname{diag}(J,1)\), with \(J=n\left(\begin{smallmatrix}a&w\\s&b\end{smallmatrix}\right)+O(1)\). Use constant operations frozen at the point. In general replacing \(H\) by \(LHR\) with constant invertible matrices conjugates the curvature of \(H\) by \(R\), leaving \(\mathcal R\) unchanged. Every first or second derivative here has zero bottom-right entry and unchanged last row and column. Write \(x_{i\bar j},y_{i\bar j}\) for the upper-right column and lower-left row of \(\partial_i\partial_{\bar j}H\). From
\[
 S_{i\bar j}=
 H^{-1}(\partial_{\bar j}H)H^{-1}(\partial_iH)
 -H^{-1}(\partial_i\partial_{\bar j}H)
\]
the diagonal blocks are \(O(n^{-1})\), the upper-right block is \(-J^{-1}x_{i\bar j}+O(n^{-2})\) and the lower-left block is \(-y_{i\bar j}+O(n^{-1})\). Mixed second derivatives vanish. Thus at order \(1/n\) only
\[
 y_{2\bar2}J^{-1}x_{1\bar1}+y_{1\bar1}J^{-1}x_{2\bar2}
\]
contributes. Substituting \(x_{1\bar1}=(0,P)^t,\ x_{2\bar2}=(\bar Q,0)^t,\ y_{1\bar1}=(0,\bar P),\ y_{2\bar2}=(Q,0)\) gives (2).

If \(T\ne0\) somewhere, the top degree of (1) there is six, with leading part \(T(ab-ws)^3\), which proves the proposition since \(ab-ws\) is irreducible. Suppose \(T=0\) everywhere. At any pair with \(PQ\ne0\), (1) is of degree five with leading part
\[
 \alpha'(ab-ws)^2(wPQ+s\overline{PQ}).
\]
If the leading form of \(F\) is not divisible by \(ab-ws\), it must therefore be a fixed linear form proportional to \(wPQ+s\overline{PQ}\) for every such pair. Independence of the two variables forces both \(P\) and \(Q\) to range on fixed real lines in \(\mathbb C\). The components of \(u,v\) perpendicular to these real lines are harmonic and hence constant. By separate unitary phase changes of the three coordinate axes arrange that \(u,v\) are real up to additive imaginary constants. Indeed the two phase differences on the \(23\) and \(31\) entries of \(H\) can be prescribed independently. The preferred linear form in these coordinates is now \(w+s\), so the only exceptional irreducible factor would be
\[
 w+s-c
 \tag{3}
\]
for some constant \(c\). In particular (1) would hold for all \(a,b\) and \(s=c-w\).

## Excluding the affine factor

Fix complex parameters \(t,z\). Substitute
\[
 a=n,\qquad w=tn,\qquad s=c-tn,\qquad b=z+tc-t^2 n .
\]
Subtract \(t\) times column one from column two and add \(t\) times row one to row two. The first diagonal entry goes to infinity, and all other entries stay bounded. The lower two-by-two block is
\[
 K=\begin{pmatrix}z+q-t^2p&u+t\bar v\\ \bar u-t v&1\end{pmatrix}.
\]
Where \(K\) is invertible the inverse of the transformed matrix tends to zero outside the lower block and to \(K^{-1}\) there, with derivatives in the first two variable groups. As in (2)–(3) of [the off-diagonal calculation](off-diagonal.md), the curvature traces reduce to that block. Thus (3) and \(T=0\) would imply
\[
 \mathcal R(K)=0
 \tag{4}
\]
identically in \(t,z\) wherever defined.

Write \(K=\left(\begin{smallmatrix}h&x\\y&1\end{smallmatrix}\right)\) and let
\[
 d=\det K=z+q-|u|^2-t^2(p-|v|^2)+t(uv-\bar u\bar v).
\]
Because the imaginary parts of \(u,v\) are constant, \(d\) is a sum of separate functions of the two coordinate groups, with no mixed derivatives. Use subscripts for complex derivatives. At an evaluation point subtract \(x\) times the second row from the first row and \(y\) times the second column from the first column, freezing both multipliers at that point. Computing the curvature there at \(\operatorname{diag}(d,1)\) gives
\[
 S_{i\bar j}=
 \begin{pmatrix}
 d_i d_{\bar j}/d^2-(d_{i\bar j}+x_i y_{\bar j})/d&
 d_{\bar j} x_i/d^2-x_{i\bar j}/d\\
 y_{\bar j}d_i/d-y_{i\bar j}&y_{\bar j}x_i/d
 \end{pmatrix}.
 \tag{5}
\]
For example the transformed upper-left second derivative of \(K\) is \(d_{i\bar j}+x_i y_{\bar j}+x_{\bar j}y_i\). Its last term cancels in the connection product.

Fix \(z_1\) at a maximum of the real part of \(u\). Then \(x_1=y_{\bar1}=0\), and \(d_1 d_{\bar1}=|\partial_1 q|^2>0\) by absence of a stationary first profile. Set \(E=x_2 y_{\bar2}=-t^2|\partial_2 v|^2\). The coefficient of \(d^{-3}\) in (4), as a rational identity in \(z\), follows from (5) and is
\[
 -2\left(d_1 d_{\bar1}(d_{2\bar2}+E)+d_{1\bar1}d_2d_{\bar2}\right).
 \tag{6}
\]
Indeed the product of traces contributes \(-d_1d_{\bar1}d_{2\bar2}-d_{1\bar1}d_2d_{\bar2}\) at this order. The trace of the products contributes the same with two extra terms \(-d_1d_{\bar1}E\), one from each alternating product.

In (6) the last summand in parentheses is \(O(t^2)\), while \(d_{2\bar2}=t(u-\bar u)Q+O(t^2)\). The linear coefficient therefore forces \(u=\bar u\) at the maximum, since \(Q\) is nonzero somewhere. Then \(d_2,d_{\bar2}=O(t^2)\) there. The quadratic coefficient of (6) now gives
\[
 \Delta_2(p-|v|^2)+|\partial_2 v|^2=0
\]
for every \(z_2\). Periodic integration makes \(v\) constant, a contradiction. Thus the exceptional affine factor is impossible, proving the proposition.

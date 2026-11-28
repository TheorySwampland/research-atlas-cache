# Fixed-type sharp weight-support bound

This sharpens the earlier first-coordinate estimate. Let the parent Spin(9) type be \(\lambda=(9,9,9,0)\). Its Spin(8) restriction contains \(\mu_r=(9,9,r,0)\), \(0\le r\le9\).

For one oriented root the complete one-quantum fiber is \(U=V_8\oplus S_+\oplus S_-\). The full principal occupation fibers, with the Cartan Clifford factors already included, are \(U^{\widehat\otimes n}\), with \(n=6,7,8\) for long pair, triangle, and double-short pair. The normal harmonic of degree \(l\) is \(\mathcal H_l=V_{(l,0,0,0)}\).

Take a dominant Spin(8) functional \(v=(1,b,c,d)\), \(1\ge b\ge c\ge d\ge0\). The parent highest weight evaluates to \(9+9b+rc\). The support function of \(U\) is
\[
h_U(v)=\max\{1,(1+b+c+d)/2\}.
\]
The support function of \(\mathcal H_l\) is \(l\). Thus occurrence of \(V_{\mu_r}\) in \(U^{\otimes n}\otimes\mathcal H_l\) requires
\[
l\ge9+9b+rc-n\max\{1,(1+b+c+d)/2\}.
\]
Optimizing over the dominant chamber (the maximum has \(d=0\), then either \((b,c)=(1,0)\), or \(b=1,c=1\)) gives
\[
\boxed{l\ge18-n+\max(0,r-n/2).}
\]
Since \(l\) is integral, round the right side upward. Hence
\[
\begin{array}{c|c}
P&l\ge12+\max(0,r-3)\\
T&l\ge11+\lceil\max(0,r-7/2)\rceil\\
D&l\ge10+\max(0,r-4)
\end{array}
\]
(the middle expression is integral after the indicated ceiling). At \(r=9\), this forces \(l_P\ge18\), \(l_T\ge17\), \(l_D\ge15\).

The radial density conjugation in eight normal dimensions gives the coefficient \(((l+3)^2-1/4)/2\) multiplying \(h^2/\rho^2\). At \(r=9\), the corresponding lower bounds are \(1763/8,1599/8,1295/8\).

These are necessary support bounds, not a full tensor-product decomposition; they do not assert that the lowest allowed degree occurs. Other highest-weight coordinates, Weyl symmetry and actual coupling maps may raise the minimum or remove a block. The next decisive calculation is the full Spin(8) multiplicity and actual Yukawa/bend matrices on these allowed harmonic spaces. No numerical work or spectral conclusion is claimed.

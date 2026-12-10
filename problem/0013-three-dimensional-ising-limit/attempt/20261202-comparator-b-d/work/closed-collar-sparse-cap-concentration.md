# Concentration on a sparse asymmetric cap

The total asymmetric strength can grow as a power of the cap radius and still give a vanishing mixed Ward response. On a sparse cap the relevant small parameter for the higher-order terms is the Euclidean norm of the bond strengths, not their sum. The estimate below pairs the actual two ferromagnetic endpoint laws.

## Physical tilted path

Use the [compensated cap](closed-collar-compensated-cap-fold.md) on a finite mask of \(N\) in-plane edges, with the same cap reflection throughout. Take a small fixed compensation \(s_0>0\) there. The sign perturbation adds \(t a_e\) to one diagonal and subtracts it from its mirror; call the corresponding score \(Q\). Put \(a_*=\max_e|a_e|\), \(\delta=(\sum_e a_e^2)^{1/2}\), and \(L=\sum_e |a_e|\). The conversion to the folded score changes the absolute coefficient sum by at most a fixed factor. Write \(W\) for the physical diagonal endpoints and suppose \(\sup_{x\in W}\sum_{y\in W}G_0(x,y)\le H\), where \(H\) is independent of the cap radius \(R\). Work in reflected free hosts first. The nonzero profile case has \(\delta\ge a_*>0\).

Choose \(c,s_0>0\) with \(c<s_0\) and with the add-only comparison for diagonals of strength \(s_0+c\) having margin, as in the compensated cap estimate. Throughout \(|t|\le c/a_*\), neither diagonal becomes negative. Griffiths comparison to the native graph with diagonal additions bounds the tilted pair row sum on \(W\) by \(2H\). It also bounds the absolute magnetic-window convolution at sites in \(W\) by \(C\chi_R/A_R\), where \(A_R^2=R^3\chi_R\) and the smooth windows have radius of order \(R\).

For each physical bond term \(S_b=\sigma_x\sigma_y\), the sum over diagonal bonds of \(|\operatorname{Cov}_t(S_b,S_{b'})|\) is bounded uniformly. Indeed the ferromagnetic zero-field covariance is nonnegative and bounded by the two crossed products of two-point functions. In each product drop one factor using \(G_t\le1\), and sum the other using the row bound and bounded incidence. The covariance matrix is symmetric, so \(2|d_b d_{b'}|\le d_b^2+d_{b'}^2\) gives
\[
    \operatorname{Var}_t Q\le C\delta^2.
\]
Reflection gives \(\mathbb E_0 Q=0\), where here the subscript denotes the compensated reference. Integrating twice yields \(\log\mathbb E_0 e^{tQ}\le C t^2\delta^2\). At \(t=\pm c/\delta\) both tilts are in the physical interval. Thus \(\mathbb E_0 e^{c|Q|/\delta}\le C\). For sufficiently small \(\delta\), this implies \(\mathbb E_0[|Q|^{10}e^{2|Q|}]\le C\delta^{10}\) and \(\mathbb E_0[\cosh Q]-1\le C\delta^2\).

## Ward-scaled endpoint estimate

Let \(Y=FG\) be the product of the even and odd magnetic windows. The native absolute-coefficient window variances are bounded under the stated normalization. Along the add-only comparison the derivative of each such variance is bounded by \(C N(\chi_R/A_R)^2\), using the two crossed products and the absolute-window convolution bound. With \(N\chi_R/R^3=O(1)\), the reference variances are therefore bounded. The fourth-moment Wick upper bound on the absolute profiles and Cauchy–Schwarz give \(\|Y\|_{L^2(\mathbb P_0)}=O(1)\).

The [folded odd-coefficient estimate](closed-collar-bounded-asymmetric-cap.md) bounds \(|\mathbb E_0[YQ^m]|\le C_m L^m\chi_R/R^4\) for \(m=1,3\). The rest of \(\sinh Q\) is bounded pointwise by \(C|Q|^5e^{|Q|}\). The concentration estimate and Cauchy–Schwarz bound its expectation against \(Y\) by \(C\delta^5\). With the exact denominator \(\mathbb E_0\cosh Q\ge1\), this proves
\[
    R|\mathbb E_{+Q}Y-\mathbb E_{-Q}Y|
    \le C\left[\frac{\chi_R}{R^3}(L+L^3)+R\delta^5\right].
\]
The normalized error after subtracting \(2\mathbb E_0[YQ]\) has the bound \(C[(\chi_R/R^3)L^3+R\delta^5]\), since the denominator correction costs at most \(C\delta^2L\) in the first bracket and \(\delta\le L\). For each \(R\), the tilt support and windows are finite; the uniform free-host estimates pass to the infinite-volume free limits.

## Scale of use

On the branch with a native axial envelope \(q(n)\le C(1+n)^{-p}\), \(1<p<3/2\), axial transfer and transverse Cauchy–Schwarz give \(G_0(x)\le q(\|x\|_\infty)\). Hence \(\chi_R\le C R^{3-p}\). A single coordinate ribbon of bounded width has bounded \(H\). The same holds for an array of parallel ribbons spaced at least \(R^{2-p}\) apart: the sum along a parallel line at transverse distance \(d\) is \(O((1+d)^{1-p})\); summing over the \(O(R/R^{2-p})\) lines gives a bounded row sum. The array has \(N=O(R^p)\), so the absolute-window variance condition also holds. For \(N\asymp R^p\), equal strengths \(R^{-p+\varepsilon}\) give \(L\asymp R^\varepsilon\) and vanishing normalized endpoint response when
\[
    0<\varepsilon<\min\{p/3,\;p/2-1/5\}.
\]
This rules out these growing-total, shrinking-strength profiles as a source of nonzero Ward response. It does not estimate a fixed-strength asymmetric ribbon. There, the denominator and the configurations carrying the two magnetic sources have to be compared together; concentration of the unweighted reference score does not buy the odd-window gradient at all orders.

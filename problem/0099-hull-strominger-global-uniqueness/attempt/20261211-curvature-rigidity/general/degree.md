# The degree of a curve carrying the critical concentration

## Statement

Suppose a sequence of additional solutions of the [Atlas problem](../source.md) has
\[
 \epsilon=a(1+\|R_g\|_{\infty,g})\to0,\qquad
 \int(T^2+H^2)dV_0\le C,\qquad
 T=\operatorname{tr}_0g,\quad Z=\operatorname{tr}_g g_0,\quad
 \rho=(\omega^3/\omega_0^3)^{1/2},\quad H=\rho Z .
 \tag{1}
\]
Let \(\mathcal C=\sum_j m_j[Y_j]\) be the positive closed current of [the concentration theorem](closed.md). Write \(v_j:C_j\to X\) for the normalization of \(Y_j\) followed by inclusion, and let \(L_j\subset v_j^*T^{1,0}X\) be the holomorphic line obtained by saturating \(dv_j(T^{1,0}C_j)\). Thus at a zero of the differential on the Riemann surface one divides a local vector generator by its common vanishing factor.

**Theorem.** After extraction we have
\[
 \boxed{\qquad
 \sum_j m_j\deg L_j>0 .
 \qquad}
 \tag{2}
\]
In particular some \(Y_j\) satisfies
\[
 2-2g(C_j)+\sum_{x\in C_j}\operatorname{ord}_x(dv_j)>0 .
 \tag{3}
\]
If all the normalization maps in the concentration set are immersions, at least one curve is rational. An arbitrary singular curve cannot be treated as immersed. The zeros in (3) matter. The result is a necessary condition, with the extra hypotheses (1).

The argument tests inverse traces against arbitrary smooth tangent metrics. The transition of the test is arranged independently of the choice of metric, up to a factor of two in the trace. This will preserve a strictly positive lower bound when those metrics degenerate along finitely many curves.

## Variables in the relative comparison

Use the actual local solution \((\omega_*,h_*)\) in the original class. Use \(v,j,b,z,y,U,V,\Psi,d\mu,d\nu\) and \(F,A_n,\sigma_n\) from [the fourth moment proof](four.md) through (9). In this note \(j\) used as a function denotes \(\min(1,|v|_0)\), distinguished from a curve index. The relative estimate (2) and bounds (3)–(6) there do not require a fourth moment. In particular, with \(m=1+\|R_g\|_\infty\),
\[
 y^2\le C\epsilon z^2,\qquad
 a\int_V |R_g|_g^2d\mu\le C\epsilon z^2 .
 \tag{4}
\]
Indeed the curvature bound there is \(\mathcal B\le C(mY^2+\epsilon E)\), where \(Y^2=y^2+z^2\) and \(aE\le C\epsilon Y^2\).

Under (1) we have \(\omega\to\omega_0\) in measure by [the finite truncation proof](closed.md), and \(z\to0\). The use of the original local solution in place of a modulated one is valid. In fact the high set \(A_n=\{|v|_0\ge b/8\}\) has volume \(O(z^3)\) by fixed Sobolev and the comparable-region derivative bound, and
\[
 z^{-1}\int_{A_n}|v|_0dV_0=O(z^{1/2})
\]
by the bound on \(T^2\). Thus cutting off \(v/z\) as in [the fourth moment proof](four.md) has zero limiting harmonic projection. The construction of the current and the density estimates in [the concentration theorem](closed.md) apply to this choice. The conclusion (2) concerns the current obtained with this choice.

Write
\[
 F=\min(1,8|v|_0/b),\quad d\sigma_n=z^{-2}F^2 H\,dV_0,\quad
 \mathcal C_n=z^{-2}F^2\Psi,\quad \Psi=\rho^{-1}\omega^2/2 .
\]
We use the following facts, with ball averages denoted by a radius subscript:
\[
 \begin{gathered}
 \sigma_n(X)\ge1-o(1),\quad
 \sigma_n(B_0(x,s))\le C s^2,\quad
 \sigma_n(X\setminus A_n)=o(1),\quad
 \int F_s^2d\sigma_n\le C z^2/s^2,\\
 \forall\eta>0\quad
 \sigma_n(B_0(x,D_\eta z))\ge c_\eta z^2
 \ \text{except on a set of }\sigma_n\text{-mass at most }\eta .
 \end{gathered}
 \tag{5}
\]
Here and below each assertion about small radii uses uniform fixed chart margins. The constants in the last line may depend on \(\eta\).

## The ordinary inverse trace diverges on the current

We prove the following for every fixed \(K\):
\[
 \sigma_n\{Z\le K\}\longrightarrow0 .
 \tag{6}
\]
First, for fixed \(L\ge1\), use the fourth estimate of (5). On \(A_n\cap\{F_{Lz}<1/2\}\) the volume is \(O(L^2 z^4)\) by the ball-average Poincaré estimate and \(\|dF\|_{2,0}=O(z)\). Thus
\[
 \sigma_n\{H\le c_1 z^{-2}\}\le o(1)+C/L^2+C c_1 L^2 .
 \tag{7}
\]
If (6) fails, take \(L\) large and \(c_1>0\) small to find a positive lower bound for the mass of
\[
 B_n=\{Z\le K,\ H>c_1 z^{-2}\}
\]
on a subsequence. Here \(z\sqrt\rho\ge\sqrt{c_1/K}\).

Fix a smooth cutoff \(G\) of \(z\sqrt\rho\) between zero and one, equal to one from \(\sqrt{c_1/K}\) on and zero up to half that value. On a tail \(G\le F\), and its derivative is supported on \(V\). By the torsion trace estimate,
\[
 |dG|_0\le C z\sqrt T\sqrt\rho\,|\mathcal T|_g\mathbf1_V .
\]
For every fixed \(R>0\), Fubini and (5) give
\[
 \begin{split}
 \int\fint_{B_0(x,Rz)}\mathbf1_V\rho|\mathcal T|_g^2dV_0\,d\sigma_n(x)
       &\le C_R z^{-4}y^2=o(z^{-2}),\\
 \int\fint_{B_0(x,Rz)}T^2dV_0\,d\sigma_n(x)&\le C_R z^{-4}.
 \end{split}
\]
In the second line Cauchy–Schwarz gives the bound \(C_R z^{-2}\) with \(T\) in place of \(T^2\). Thus for \(0<D<R\) both fixed, Poincaré on the larger ball and these estimates imply
\[
 \int|G_{Dz}-G_{Rz}|d\sigma_n
 \le C_{D,R} z\int\fint_{B_0(x,Rz)}|dG|_0dV_0\,d\sigma_n(x)
 =o(1).
\]
Since \(G\le F\), (5) bounds \(\int G_{Rz}\,d\sigma_n\) by \(C/R\). Take \(n\to\infty\), then \(R\to\infty\). The integrals of \(G_{Dz}\) against \(\sigma_n\) therefore tend to zero for every fixed \(D\).

But by the last line of (5), for some fixed \(D\) a subset \(B_n'\subset B_n\) of uniformly positive \(\sigma_n\)-mass has \(\sigma_n(B_0(x,Dz))\ge c z^2\) at every point. Cauchy–Schwarz with \(\int H^2\le C\) gives \(|B_n'|\ge c' z^4\). By Fubini
\[
 \int G_{Dz}\,d\sigma_n\ge c_D z^{-6}
     \int_{B_n'}\sigma_n(B_0(x,Dz))dV_0(x)\ge c''_D>0 ,
\]
a contradiction. This proves (6).

## A uniform curvature test

Let \(h'\) be any smooth Hermitian metric on \(T^{1,0}X\), unrelated to the gauge bundle. On the compact bundle \(\mathcal P\) of positive semidefinite contravariant Hermitian matrices \(P\) with \(\operatorname{tr}(P g_0)=1\), put
\[
 \mathfrak b_{h'}(x,P)
   =\operatorname{tr}\left(
       \frac{P h'}{\operatorname{tr}(P h')}\,
          \sum P^{i\bar j}(iR_{h'})_{i\bar j}\right).
 \tag{8}
\]
We use the Hermitian coefficients after removing the form factor \(i\), so \(iR\) has coefficients equal to the \(dz_i\wedge d\bar z_j\) curvature coefficients in [the comparison convention](../comparison.md). At rank one this is the \(h'\)-curvature quotient on the given line contracted in the \(g_0\)-unit base direction of that line.

Lift \(\sigma_n\) to the graph of \(P=g^{-1}/Z\), and extract a weak limit \(\hat\sigma\). Its projection is \(\sigma=\omega_0\wedge\mathcal C\). We claim
\[
 \boxed{\qquad
 \int_{\mathcal P}\mathfrak b_{h'}\,d\hat\sigma\ge c_2>0
 \quad\text{for every smooth }h',
 \qquad}
 \tag{9}
\]
with \(c_2\) independent of \(h'\). No different subsequence is needed for different metrics.

Use \(Z'=\operatorname{tr}_g h'\). The Bochner formula for the holomorphic identity from the unknown metric to \(h'\) gives
\[
 \Delta_g\log Z'\ge -Z\mathfrak b_{h'}(x,P)-C a|R_g|_g^2 .
\]
The source term uses \(S_g\ge-Ca|R_g|_g^2 I\), by the sign of the HYM contraction in [the scalar estimate](estimate.md). Use the analogous formula for \(g_0\). Choose \(A>1\) fixed large enough that \(Z\ge A/2\) implies \(|v|_0>2b\) on a tail. For each \(h'\) choose \(q>0\) so small that \(q(Z')^2\le Z\) wherever \(Z\le 4A\), by uniform comparison of \(h'\) with \(g_0\). Define
\[
 U_1=\log\big(Z+q(Z')^2\big),\qquad
 \lambda=\frac{q(Z')^2}{Z+q(Z')^2}.
\]
The log-sum-exp function has positive semidefinite Hessian, hence
\[
 \Delta_g U_1\ge
  -Z\big((1-\lambda)\mathfrak b_{g_0}+2\lambda\mathfrak b_{h'}\big)
  -C a|R_g|^2.
\]
Take a smooth nondecreasing \(\theta\), zero below \(\log A\), one from \(\log(4A)\) onwards, and with positive derivative throughout the open transition. Its support after composition with \(U_1\) is in \(V\), where \(F=1\). Testing in \(d\mu\) and using (4) gives
\[
 z^{-2}\int\theta'(U_1)|\partial U_1|_g^2d\mu\le
 \int\theta(U_1)\big((1-\lambda)\mathfrak b_{g_0}
                         +2\lambda\mathfrak b_{h'}\big)d\sigma_n+o(1).
 \tag{10}
\]
By (6) the right side tends to \(2\int\mathfrak b_{h'}d\hat\sigma\), since \(q>0\) is fixed for this limit, \(Z'\ge c_{h'} Z\), and the curvature functions are bounded for each fixed \(h'\).

To prove a strictly positive lower bound on the left, let \(\theta_1\) increase from zero to one with derivative supported on a closed subinterval of \((\log A,\log(4A))\). Take \(\theta_2\) increasing in \(\rho\), zero up to a fixed large number \(A'\) and one by \(2A'\). Choose \(A'\) so that \(\rho>A'\) also implies \(|v|_0>2b\). Define
\[
 Q=1-\big(1-\theta_1(U_1)\big)\big(1-\theta_2(\rho)\big).
\]
The differential of \(Q\) is supported where \(Z\le 4A,\ \rho\le2A'\), hence where the metric is uniformly comparable to the background by \(T\le C\rho^2 Z^2\). The comparison constants are independent of \(h'\). The factor \(\theta_1'\) has square bounded by a constant times \(\theta'\), and \(|d\log\rho|_g\le C|\mathcal T|_g\) on the support. Thus
\[
 \|dQ\|_{2,0}^2\le C\int\theta'(U_1)|\partial U_1|_g^2d\mu+C y^2 .
 \tag{11}
\]
Also \(\|Q\|_{2,0}^2=O(z^3)\) by its support in \(A_n\), and \(\sigma_n\{Q=1\}\ge1-o(1)\) by (6).

With \(Q_z\) the average at radius \(z\), the smoothed Green bound as in (5) of [the mass estimate](mass.md) applied to \(\sigma_n\) gives
\[
 \int Q_z^2d\sigma_n\le C z^{-2}\|Q\|_{W^{1,2}}^2 .
\]
The part of \(\{Q=1\}\) with \(Q_z<1/2\) has background volume at most \(C z^2\|dQ\|_2^2\) by the ball-average estimate. Its \(\sigma_n\)-mass is at most \(C z^{-1}\|dQ\|_2\) by (1). Thus \(\liminf z^{-2}\|dQ\|_2^2\ge c_3>0\), independently of \(h'\). Equations (4), (10) and (11) prove (9).

## Restricting the curvature to the limiting curves

The lift \(\hat\sigma\) is supported almost everywhere on the tangent projections of the curves. In fact the conditional expectation of \(P\) at \(\sigma\)-almost every smooth point of each component equals the unit tangent projection by \(\mathcal C_n\rightharpoonup\mathcal C\) and \(\Psi\wedge\theta=\rho\operatorname{tr}(g^{-1}\theta)dV_0\). The tangent projection is an extreme point of the positive trace-one matrices, giving the assertion. Singular points and pairwise intersections are null sets. For each fixed \(h'\), (9) becomes
\[
 \sum_j m_j\int_{C_j}
  \frac{\langle iR_{v_j^*h'}\,e_j,e_j\rangle_{v_j^*h'}}
       {|e_j|_{v_j^*h'}^2}\ \ge c_2 ,
 \tag{12}
\]
where \(e_j\) is locally any nonvanishing generator of \(L_j\). Pullback of the curvature to the curve in this formula already provides the base two-form. For the reference metric the summands before multiplication by \(m_j\) are bounded in absolute value by \(C\int_{Y_j}\omega_0\). By the subbundle curvature identity their individual values are
\[
 2\pi\deg L_j+\int_{C_j}|\mathrm{II}_j|^2 ,
 \tag{13}
\]
where the last expression is the integrated norm square of the second fundamental form of \(L_j\) in the pulled back bundle with reference metric. In complex dimension one this integral uses the line-to-quotient Hermitian norm and the usual \(i\,dz\wedge d\bar z\) convention. In particular \(\sum m_j(\deg L_j)_+\) is finite by (13) and the total area bound.

We show that in (12) the second term of (13) may be removed on any prescribed finite set of components, without changing the remaining sum. It suffices to remove an arbitrarily large fraction and take a limit.

On each of the finitely many normalizations take a smooth function \(0\le b_j\le1\) equal to one except in small neighborhoods of singular points and pairwise intersections of this finite collection, vanishing on smaller neighborhoods. Its support maps to an embedded smooth part of the curve. Along these parts choose a Hermitian tangent metric equal to \(g_0\) on \(L_j\), preserving the \(g_0\)-orthogonal splitting, and multiplying the quotient metric by \(e^{B b_j}\), \(B>0\). The skew-adjoint partner of the fixed off-diagonal Dolbeault operator in this splitting then changes the second fundamental form energy density by the factor \(e^{-B b_j}\). The line metric remains fixed. Thus the integral on the selected component becomes
\[
 2\pi\deg L_j+\int_{C_j}e^{-B b_j}|\mathrm{II}_j|^2 .
 \tag{14}
\]

Here are details ensuring that the change costs arbitrarily little on all other components combined. Use pairwise disjoint neighborhoods of the selected compact smooth pieces, avoiding all other parts of the selected curves outside their smooth extensions. Extend \(b_j(I-\pi_j)\) smoothly to a \(g_0\)-Hermitian endomorphism \(A_j\) with compact support there, where \(\pi_j\) is the tangent projection. Use a tubular neighborhood with smooth squared normal distance \(s_j\), comparable to the square of the two holomorphic normal coordinates in local charts. Take \(h'=g_0\exp(B\sum_j\chi_\ell A_j)\), where \(\chi_\ell\) is one near the selected curve, supported where \(s_j\le e^{-\ell}\) and zero from this threshold outwards. In each neighborhood it is given by a smooth function of \(\ell^{-1}\log s_j\), equal to one up to \(-2\), zero from \(-1\) onward. For each finite collection and \(B\) fixed, we claim
\[
 \int_{X} |(iR_{h'}-iR_0)|_{\mathrm{tan}}\,d\sigma_{\rm rem}\longrightarrow0
 \qquad(\ell\to\infty).
 \tag{15}
\]
Here \(\sigma_{\rm rem}=\omega_0\wedge\sum_{\rm rem}m_i[Y_i]\), and the norm uses only the unit tangent base direction of each remaining curve, with fixed fiber norm. In comparing the quotients in (12) one also adds a bounded error times the mass of the shrinking support, which tends to zero because the other curves give zero mass to the selected ones.

For precision, take \(s_j\) to be a smooth positive Hermitian squared norm of a local defining vector of holomorphic functions. This can be done on the indicated relatively compact tube using a partition of unity applied to sums of squared local holomorphic defining coordinates. In each smaller chart the other defining vectors are smooth invertible holomorphic linear combinations of its defining vector after shrinking, by Taylor expansion in the two normal coordinates. Hence \(s_j=\langle A(w)w',w'\rangle\) for a smooth positive definite matrix and the holomorphic normal coordinates \(w'\). On this tube \(D_c\log s_j\ge-C\omega_0\) off the curve, by the log norm formula.

Let \(b_\ell=\ell^{-1}\max_{\rm sm}(\log s_j,-3\ell)\) with a smooth convex truncation agreeing with the maximum outside a unit transition. It is uniformly bounded on the tube and \(D_c b_\ell\ge-C\omega_0/\ell\). It tends to zero away from the curve. For the positive closed current \(\mathcal C_{\rm rem}\) of the remaining components and a fixed nonnegative spatial cutoff \(\chi_0\) inside the tube, Stokes gives
\[
 \int \chi_0 D_c b_\ell\wedge\mathcal C_{\rm rem}
 =\int b_\ell D_c\chi_0\wedge\mathcal C_{\rm rem}\to0 .
\]
The negative part has mass \(O(1/\ell)\), so the total variation of the contracted Hessian tends to zero on the smaller support. Applying the same calculation to \(b_\ell^2\) and using the product rule gives vanishing integrated squared tangential gradient of \(b_\ell\) there. The chain rule gives both estimates for \(\chi_\ell\), since the cutoff is flat on the truncation region. In the curvature formula for \(h'\) the extra terms in a tangent base direction are bounded by a fixed multiple of
\[
 \mathbf1_{\{s_j\le e^{-\ell}\}}+
 |\partial_{\rm tan}\chi_\ell|+
 |\partial_{\rm tan}\chi_\ell|^2+
 |(D_c\chi_\ell)_{\rm tan}|.
\]
These bounds are for fixed \(B,b_j,A_j\), and the first derivatives of \(A_j\) and of the background are bounded. Cauchy–Schwarz and the preceding estimates prove (15).

Take \(\ell\to\infty\) first in (12), then \(B\to\infty\), and shrink the excluded neighborhoods on the finitely many normalizations. Their smooth second fundamental forms have finite energy for each curve. Equation (14) and dominated convergence allow deletion of the second term of (13) on that finite collection. Consequently
\[
 \sum_j m_j\int_{C_j}|\mathrm{II}_j|^2
 \le\int_{\mathcal P}\mathfrak b_{g_0}\,d\hat\sigma-c_2<\infty
\]
by increasing finite collections. Subtracting these terms in (13) proves (2), in fact \(2\pi\sum m_j\deg L_j\ge c_2\). Formula (3) now follows from the divisor of the nonzero holomorphic differential as a section of \(L_j\otimes K_{C_j}\).

No assumption in the original problem forbids curves with the property (3), and (1) itself includes extra bounds. The argument gives a restriction on a hypothetical concentration, without resolving the unrestricted question.

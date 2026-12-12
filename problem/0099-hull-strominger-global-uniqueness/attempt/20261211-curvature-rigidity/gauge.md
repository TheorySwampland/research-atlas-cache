# Relative lower bound for the gauge term

This supplement to [the dimensionless curvature theorem](gap.md) removes the need to estimate the gauge curvature by the tangent curvature in its last step. It is useful when controlling a signed integral of tangent curvature.

## Gauge estimate

Retain (2) and the metric comparison \(K^{-1}\omega_0\le\omega\le K\omega_0\) from that theorem. Assume both pairs are conformally balanced and solve HYM with the prescribed determinant. Suppose \(x=\|\omega-\omega_*\|_2\) and \(a\) are small. Then
\[
 \int_X(P_h-P_{h_*})\wedge Z
 \ge c\|F_h-F_{h_*}\|_2^2-Cx^2,
 \qquad Z=f\omega-f_*\omega_* .
\tag{1}
\]
Constants depend only on \(D,K\) and the uniform branch bound. This step requires neither the anomaly equation nor a curvature bound on the unknown metrics.

In fact, equations (7)–(8) and the scalar iteration in [the gauge comparison](gap.md) use only the hypotheses just stated. They give \(C^{-1}h_*\le h\le Ch_*\) and \(\|s\|_2\le Cx\) for \(s=\log(h_*^{-1}h)\). Put \(G=F_h-F_{h_*}=\bar\partial A_{h,h_*}\), and write \(G=U+iV\) in the real decomposition into \(h\)-skew-adjoint endomorphism-valued real forms. Adjoint is taken on real tangent arguments, so \(U,V\) are still of type \((1,1)\). As \(F_h\) is unitary for \(h\) and \(F_{h_*}\) for \(h_*\), and the latter curvature is uniformly bounded,
\[
 |V|\le C|s|,\qquad |\Lambda_\omega G|=|\Lambda_\omega F_{h_*}|\le C|\omega-\omega_*|.
\]
The first estimate follows from \(F_{h_*}^{*_{h}}=-e^{-s}F_{h_*}e^s\) on real arguments. The real part of \(\operatorname{Tr}(G\wedge G)\) is \(\operatorname{Tr}(U^2)-\operatorname{Tr}(V^2)\). By the unitary primitive decomposition,
\[
 \operatorname{Re}\int_X\operatorname{Tr}(G^2)\wedge f\omega
 \ge c\|G\|_2^2-C(\|s\|_2^2+x^2).
\]
On the other hand \(\int_X\operatorname{Tr}(G^2)\wedge f_0\omega_0=0\), since \(\bar\partial G=0\), \(G\) is \(\bar\partial\)-exact, and \(f_0\omega_0\) is closed. Replacing \(f_0\omega_0\) by \(f_*\omega_*\) therefore costs at most \(Ca\|G\|_2^2\). Finally \(\left|\int\operatorname{Tr}(G\wedge F_{h_*})\wedge Z\right|\le Cx\|G\|_2\). Expand \(P_h-P_{h_*}\), absorb by Young's inequality, and use \(\|s\|_2\le Cx\). This proves (1).

## One-sided criterion

For a smooth normalized solution, take a reference pair \((\eta,k)\) to be either \((\omega_0,h_0)\) or \((\omega_*,h_*)\) and write
\[
 J_\eta(g)=\int_X(P_g-P_{\eta})\wedge(f\omega-f_\eta\eta).
\]
Here \(P_\eta\) uses the tangent metric of \(\eta\). There is \(\delta=\delta(D,K)>0\) such that if \(a\) is sufficiently small and
\[
 aJ_\eta(g)\le\delta\|d(\omega-\eta)\|_2^2
 \quad\text{for both choices of }\eta,
\tag{2}
\]
then the solution is the local pair. If \(x\) is already sufficiently small, it suffices to impose (2) for \(\omega_*\).

Indeed for \(\eta=\omega_0\), (4) of [the gap theorem](gap.md) and closedness of \(f_0\omega_0\) give \(c\|d\omega\|_2^2\le Ca+aJ_{\omega_0}(g)\) with the same convention of a possibly smaller \(c>0\). This proves small \(x\) by [comparison](comparison.md). For \(\eta=\omega_*\), subtract the two anomaly equations and use (1), obtaining for \(y=\|d(\omega-\omega_*)\|_2\)
\[
 c y^2+ca\|G\|_2^2
 \le aJ_{\omega_*}(g)+Cax^2 .
\]
Now \(x\le Cy\) by comparison, so the claim follows. In particular this gives another proof of [the gap theorem](gap.md) using (3) there on the tangent bundle alone.

Thus even for extremely large gauge curvatures the limiting issue, under metric comparison, is the positive part of two signed tangent terms. [The first-derivative example](first-derivative.md) shows that (2) does not follow on the whole conformally balanced slice from first-order closeness.

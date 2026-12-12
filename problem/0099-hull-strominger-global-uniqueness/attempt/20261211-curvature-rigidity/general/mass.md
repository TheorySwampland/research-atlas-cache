# Compactness from the mass of the balanced form

## Result

Write
\[
 T=\operatorname{tr}_0g,\qquad Z=\operatorname{tr}_g g_0,\qquad
 \rho=(\omega^3/\omega_0^3)^{1/2},\quad d\mu=\rho\,dV_0,\qquad
 \Psi=\rho^{-1}\omega^2/2,\qquad H=\rho Z .
\]
Thus \(d\Psi=0\) and \(\omega_0\wedge\Psi=H\,dV_0\). The scalar \(H\) is the background trace of the balanced form. Norms of tensors on \(X\) with subscript zero use the fixed background.

**Theorem.** For a fixed [Atlas datum](../source.md), consider a sequence of solutions with \(a(1+\|R_g\|_{\infty,g})\to0\). If
\[
 \boxed{\qquad
 \sup\int T^2dV_0<\infty,\qquad
 H^2\ \text{uniformly integrable in }dV_0
 \qquad}
 \tag{1}
\]
then all sufficiently late solutions equal the local pair. In particular one can take any fixed \(L^2\) bound on \(T\) and any \(L^{2+\delta}\) bound on \(H\) with \(\delta>0\). No prior control of the inverse trace or the volume density separately is required. The result is conditional. Its proof below is a paper argument.

This also improves the [upper trace estimate](../entropy.md). For any \(p>4\), fixed \(\|T\|_{p,0}\le C\) and sufficiently small \(a(1+\|R_g\|_{\infty,g})^2\), equality to the local pair follows. Indeed (2)–(5) of [the original trace proof](../trace.md) give \(\rho\ge c\), so \(H\le C'T^2\) by the cofactor identity. One can take \(p=4\) with uniform integrability of \(T^4\) in the sequential statement.

The main estimate is on the mass of a positive closed \((2,2)\)-form in a set where the metric departs by a fixed amount from a smooth reference. This is different from a compact embedding for arbitrary sections with intrinsic gradient control. The cutoff has derivative supported where \(\Psi\) itself is bounded.

## An estimate in the fixed geometry

Here is the elementary capacity argument used below. Put \(d\nu=(1+H)dV_0\). Let \(F\) be a nonnegative Lipschitz function, at most one, and let \(0<X_1\le1\). Suppose
\[
 \int F^2d\nu+\int|dF|_0^2dV_0\le C X_1,\qquad
 H\le C\quad\text{a.e. on }\{dF\ne0\}.
 \tag{2}
\]
The measures \(\tau=F^2\nu\) satisfy, uniformly in the center and radius,
\[
 \tau(B_0(x,s))\le C' X_1 s^2 .
 \tag{3}
\]

Take a fixed-size holomorphic chart centered at \(x\), with a cutoff equal to one on a smaller chart and derivatives supported at distance bounded below from \(x\). Use
\[
 p=\chi\log(|w|^2+s^2)
\]
there, extended by zero. For uniformly small \(s\), \(D_c p=i\partial\bar\partial p\ge c s^{-2}\omega_0\) on \(B_0(x,s)\), \(D_c p\ge-C\omega_0\) everywhere, and \(|dp|_0\le C/\operatorname{dist}_0(x,\cdot)\). The constants are uniform by compactness, shrinking the chart and translating the coordinates. Pair the Hessian with \(F^2(\Psi+\omega_0^2/6)\), whose trace measure is \(\tau\). Integration by parts, closedness and the last hypothesis of (2) give
\[
 \begin{split}
 c s^{-2}\tau(B_0(x,s))&\le C X_1+
 C\int |F||dF|_0\,\operatorname{dist}_0(x,\cdot)^{-1}dV_0\\
 &\le C' X_1 .
 \end{split}
\]
In the second line use the fixed Hardy inequality
\(\int F^2\operatorname{dist}_0(x,\cdot)^{-2}\le C\|F\|_{W^{1,2}}^2\), uniformly in \(x\). In a Euclidean chart it follows by integrating the divergence of \(w/|w|^2\), which is \(4/|w|^2\) in real dimension six, against the square of the cutoff function times \(F^2\), then applying Cauchy–Schwarz. The exterior part costs a fixed \(L^2\) norm. For larger \(s\), the mass bound suffices. This proves (3).

Suppose \(X_1\to0\) along a sequence where \((1+H)^2\) is uniformly integrable. Then
\[
 \boxed{\qquad
 \nu(\{F=1\})=o(X_1).
 \qquad}
 \tag{4}
\]
Indeed let \(F_s(x)\) denote the average of \(F\) over \(B_0(x,s)\), and set
\[
 d\tau_s(y)=s^{-6}\tau(B_0(y,s))\,dV_0(y).
\]
The bounds on balls of radius \(r'\) for \(\tau_s\) are \(C X_1(r')^2\) if \(r'\ge s\) and \(C X_1 s^{-4}(r')^6\) otherwise, by (3) and Fubini. Consequently
\[
 \int F_s^2 d\tau\le C\int F^2d\tau_s
     \le C X_1 s^{-2}\|F\|_{W^{1,2}}^2\le C X_1^2 s^{-2}.
 \tag{5}
\]
For the second inequality the positive Green potential of \(\tau_s\) under \(1+\nabla_0^*\nabla_0\) is at most \(C X_1 s^{-2}\) by summing the kernel bound \(C(1+\operatorname{dist}_0^{-4})\) over dyadic annuli. Testing its equation against \(F^2\) divided by the potential gives the estimate by completing a square, as in (23) of [the lower bound calculation](lower.md). The zero measure case is immediate.

Choose \(s=L\sqrt{X_1}\) with \(L\) fixed and large. The part of \(\{F=1\}\) where \(F_s\ge1/2\) has \(\nu\)-mass at most \(C X_1/L^2\) by (5), since \(\tau=\nu\) there. The remaining part has fixed volume \(\le C s^2 X_1=C L^2 X_1^2\), by \(\|F-F_s\|_{2,0}\le C s\|dF\|_{2,0}\). This last estimate follows by integrating local Poincaré inequalities on a cover by balls of radius \(s\) with bounded overlap of the doubled balls, comparing both \(F\) and \(F_s\) on each ball with the average on its double. Cauchy–Schwarz and uniform integrability give \(\nu\)-mass \(o_L(X_1)\) on that part. First take the sequence limit, then \(L\to\infty\). This proves (4).

A useful variant is that it suffices for the decreasing rearrangements \(h^*\) of \(1+H\) in \(dV_0\) to obey
\[
 \lim_{\delta\downarrow0}\sup_n\sup_{0<t\le\delta}
       t^{-1/2}\int_0^t h_n^*(s)\,ds=0.
 \tag{6}
\]
Indeed this is exactly the needed bound for the integral over a set of volume \(O_L(X_1^2)\). We use (1) in the next step.

## Convergence before normalization of the difference

For the [intrinsic equations](../comparison.md) let \(\mathcal T\) be Chern torsion, \(S=\Lambda_g(iR_g)\) in coefficient notation, \(m=1+\|R_g\|_{\infty,g}\) and \(\epsilon=am\). Use
\[
 (E_T,E_F,E_R)=\int (|\mathcal T|^2,|F_h|^2,|R_g|^2)d\mu .
\]
With \(\sigma_0,\beta\) the projected identity section and derivative of (8) of [the lower bound proof](lower.md), at \(g_*=g_0\), let \(B^2=\int|\beta|^2d\mu\). Then
\[
 E_T+a E_F\le a E_R,\qquad B^2\le C\left(a E_R+\int H\,dV_0\right).
 \tag{7}
\]
The first inequality is the integral of the scalar equation for \(\log f=-\log\rho\), using balance. For the second use the log norm formula without weights, \(|S|\le C(|\mathcal T|^2+a|F_h|^2+a|R_g|^2)\), and the bound \(C Z\) for the contracted source curvature. The coefficient multiplying either curvature is bounded in the corresponding fiber norm.

The unweighted projected Bianchi estimate gives
\[
 E_R\le C\left[
 m(E_T+B^2+\textstyle\int H\,dV_0)+\epsilon^2 E_R+\epsilon E_F\right].
 \tag{8}
\]
In detail, this is (10) of [the localized proof](estimate.md) with constant weight. The intrinsic Hodge bound costs \(C(mE_T+\epsilon^2 E_R+\epsilon E_F)\) for the derivative of torsion and the mean square by the anomaly and the pointwise bounds \(|\mathcal T|^2+a|F_h|^2\le Cm\). The target-only Bianchi test on the whole manifold costs \(C m B^2\) from the projection and torsion errors, and \(C m\int Z\,d\mu\) from the source pairings. The largest column controls the strict lower entries, and the remaining curvature is recovered by adjoints, interchange and the mean. No term involving \(Z^2\) is needed. Multiplying (8) by \(a\) and using (7) gives
\[
 E_T+aE_F+aE_R\le C\epsilon\int H\,dV_0=o(1).
 \tag{9}
\]

For eigenvalues \(\lambda_1\ge\lambda_2\ge\lambda_3\) in the background frame,
\[
 H\ge\sqrt{\lambda_1\lambda_2/\lambda_3}\ge\sqrt{\lambda_1},
 \quad \rho\le(T/3)^{3/2},\qquad
 \frac{\lambda_1\sqrt{\lambda_2}}{\sqrt\rho}
    \le\sqrt{T H}.
 \tag{10}
\]
The last ratio bounds conversion of three-forms to the fixed norm after division by \(\sqrt\rho\). The trace of torsion controls \(d\log\rho\) in \(g\). Thus
\[
 \int |d\sqrt\rho|_0\,dV_0\le C\sqrt{E_T\int T\,dV_0},\qquad
 \int|d\omega|_0\,dV_0\le C\sqrt{E_T\int T H\,dV_0}.
\]
Both tend to zero by (1), (9). Poincaré gives \(\rho\to c\ge0\) in measure after extraction, and in \(L^1\) by the bound on \(T^2\).

The coexact summand \(e=d^*G_d d\omega\) of \(\omega\) tends to zero in \(L^1\) by the order-minus-one bound in [the localized proof](estimate.md). It is bounded in \(L^2\) by fixed Hodge projection. Therefore \(\int e\wedge\Psi\to0\), by truncating \(H\) and using uniform integrability in (1). Since \(\omega-e\) is closed with the prescribed harmonic part, closedness of \(\Psi\) gives
\[
 3\int\rho\,dV_0=\int\omega\wedge\Psi
    =\int H\,dV_0+o(1).
 \tag{11}
\]
Here \(c>0\), because \(\int T=3\operatorname{Vol}_0(X)\) and the \(T^2\) bound force \(\int\sqrt T\) bounded below, so use (10). The inequalities \(H\ge3\rho^{1/3}\) and \(T\ge3\rho^{2/3}\) imply \(c\ge c^{1/3}\) by (11) and \(1\ge c^{2/3}\) by the trace normalization. Hence \(c=1\). The integral of \(T-3\rho^{2/3}\) tends to zero. Equality in the arithmetic and geometric mean inequality at determinant one now gives \(\omega\to\omega_0\) in measure.

The same argument uses only (6) in place of uniform integrability of \(H^2\) if \(T\) has a fixed \(L^{2+\delta}\) bound. Indeed (6) gives a uniform bound on \(H\) in each fixed \(L^s\), \(1<s<2\), choose \(s\) conjugate to \(2+\delta\). The coexact summand tends to zero strongly at every exponent below \(2+\delta\), so one can take \(s\) slightly larger for (11). In particular the right side of (9) still tends to zero.

## Relative coercivity

Choose the nearby local pair \((\omega_*,h_*)\) by (5) and the harmonic adjustment in [the modulated comparison](../distortion-threshold.md), so
\[
 H_0[\vartheta(\omega-\omega_*)]=0 .
\]
Here \(\vartheta\) cuts off \(|\omega-\omega_0|_0\) at radii \(b/4,b/2\) for a sufficiently small fixed \(b\). The pair converges to the references in \(C^2\). With \(v=\omega-\omega_*,\ j=\min(1,|v|_0)\), define
\[
 z^2=\int j^2d\nu,\qquad
 y^2=\int_{|v|_0\le b}|dv|_g^2d\mu+
             \int_{|v|_0>b}|d\omega|_g^2d\mu .
\]
In particular \(z\to0\) by convergence in measure and the uniform absolute continuity of \(\nu\).

If \(z\le C y\) fails along a tail, pass to \(z>0,\ y/z\to0\). The projected estimate (9) of [the two-section proof](../moment.md) gives
\[
 \int_{|v|_0<2b}|\nabla^0 v|_0^2dV_0\le C(y^2+z^2)\le C'z^2 .
 \tag{12}
\]
As in [the modulated comparison](../distortion-threshold.md), this uses the smooth convergence of the references and \(\int_{\{|v|_0>b\}}Z\,d\mu\le C z^2\) only. Now take \(F=\min(1,8|v|_0/b)\). On the support of its derivative the metrics are uniformly comparable, and (2) holds with \(X_1=z^2\). Equation (4) proves
\[
 \int_{\{|v|_0\ge b/8\}}d\nu=o(z^2).
 \tag{13}
\]
In particular \(\|\vartheta v/z\|_{2,0}\) is bounded below since \(j=|v|_0\) and \(\nu\le C dV_0\) on the complementary set, where \(\vartheta=1\) eventually.

By (12) the forms \(\vartheta v/z\) are bounded in fixed \(W^{1,2}\). In fact the transition of \(\vartheta\) has volume \(O(z^2)\) and \(\|d\vartheta\|_{2,0}=O(z)\), using also bounded reference derivatives there. A subsequence converges strongly in \(L^2\) to a nonzero form of zero harmonic projection. As in [the cutoff harmonic argument](../distortion-threshold.md), its exterior derivative vanishes and its trace is constant. Explicitly, on the support use the torsion trace formula for \(d\log(\omega^3/\omega_*^3)\), which costs \(C(|dv|_0+o(1)j)\), and use \(y=o(z)\). The terms where the exterior derivative falls on \(\vartheta\) cost \(O(z)\) after division by \(z\) in \(L^1\), by Cauchy–Schwarz. The log determinant ratio differs from \(\operatorname{tr}_*v\) by \(O(|v|_0^2)\) on this support, so the normalized difference tends to zero in \(L^1\). Closedness and constant trace imply harmonicity by the Kähler star identity. This contradicts the nonzero limit with zero harmonic projection and proves \(z\le C y\).

The [bounded bundle test](gauge-cutoff.md) now proves equality to this nearby local pair, with no supremum estimate for the bundle metric. The original harmonic projection then fixes the modulation to zero. This concludes the proof.

The essential extra controls are the subcritical mass estimate on the high set in (4), the bounds needed for (11), and the small dimensionless curvature. None is supplied here for arbitrary solutions of the question.

# Integral comparison and the intrinsic curvature scale

## Theorem

In [the original problem](source.md), fix \(p,q\in(1,\infty]\) with
\[
 \frac1p+\frac1q<\frac12 .
\tag{1}
\]
Fix an upper bound on
\[
 \|\operatorname{tr}_{g_0} g\|_{L^p(dV_0)}
 +\|\operatorname{tr}_g g_0\|_{L^q(dV_0)} .
\tag{2}
\]
There exists \(\epsilon>0\), depending only on the data, exponents and bound, such that every solution with \(a(1+\|R_g\|_{\infty,g})<\epsilon\) is the local pair. In particular any common exponent above four suffices. With a pointwise lower metric bound, any upper trace exponent above two suffices. With a pointwise upper bound, any inverse trace exponent above two suffices.

Here we prove the improvements to [the two-moment theorem](moment.md). Use its notation, including \(m,\eta,T,Z,\rho,f,d\mu,d\nu,j,z,y,J,\mathcal B,U,V\) and its contradiction sequence. Its assumption \(1/p+1/q<2/9\) is replaced by (1) above. We no longer use a pointwise estimate on either trace. The two key changes are a Sobolev inequality obtained from an auxiliary equation, and a curvature comparison in which the reference is subtracted only where the metrics are comparable.

## A weighted Sobolev lemma

Let \(d\nu=(1+\rho Z)dV_0\), \(d\mu=\rho\,dV_0\) and assume \(d(f\omega^2)=0\). Suppose
\[
 B:=\rho^2(Z+\rho^{-1})^3\qquad\text{is bounded in }L^{1+\delta}(dV_0)
\tag{3}
\]
for some \(\delta>0\). This holds under (1)–(2), since
\[
 \rho^2 Z^3\le C T^2 Z^2,\qquad \rho^{-1}\le C Z^{3/2}.
\]
There is a \(\gamma>0\) and a constant independent of \(g\) such that, for every smooth scalar \(b\),
\[
 \|b\|_{2+\gamma,\nu}^2
 \le C\left(\int |db|_g^2d\mu+\|b\|_{2,\nu}^2\right).
\tag{4}
\]
Here and below apply the real case to norms of bundle sections using the Kato inequality and smooth approximation. For this lemma it suffices that the background is Kähler and \(d\mu\) is a divergence measure for \(\Delta_g\). The dependence on (3) does not include an ellipticity ratio.

Normalize \(\|b\|_{2,\nu}=1\), so also \(\|b\|_{2,0}\le1\). For \(\gamma>0\) sufficiently small, Hölder gives a uniform \(L^{1+\delta'}\) bound with \(\delta'>0\) for
\[
 1+B(1+b^2)^{3\gamma/2}.
\]
Divide it by its background mean to get a smooth positive density \(Q\) of mean one. This divisor lies in a fixed interval \([1,C]\). By the Calabi–Yau theorem and the [uniform estimate for densities bounded in \(L^r,\ r>1\)](https://arxiv.org/abs/1112.1388), the solution
\((\omega_0+D_c\phi)^3=Q\omega_0^3\), \(\omega_0+D_c\phi>0\), \(\min\phi=0\) satisfies \(0\le\phi\le C\). Arithmetic and geometric means give
\[
 \Delta_g\phi\ge c(Z+\rho^{-1})|b|^\gamma-Z .
\]
Testing this inequality against \(b^2\) in \(d\mu\) yields
\[
 c\int |b|^{2+\gamma}d\nu
 \le 1+C\||db|_g\|_{2,\mu}\,\||b\,d\phi|_g\|_{2,\mu}.
\]
Also \(\Delta_g\phi\ge-Z\); integrate by parts against \(b^2\phi\) to get
\(\||b\,d\phi|_g\|_{2,\mu}^2\le C(1+\||db|_g\|_{2,\mu}^2)\)
by Young's inequality. This proves (4) after undoing the normalization. No derivative of \(Q\) occurs.

The one-form and three-form norm comparisons (4) of [the two-moment proof](moment.md) remain valid. Its exponents \(s,t\) are both strictly greater than one by (1). Also \(1/r=1/p+1/(2q)<1/2\) and \(\rho Z\le CT\sqrt Z\). For a sequence of fixed-bundle sections with bounded left and right sides of (4) and converging to zero in background measure, the \(L^2(\nu)\) norms tend to zero. Indeed \(\nu\) is uniformly absolutely continuous by the \(L^r\) bound, and (4) controls the tails. This replaces the use of compactness in \(L^{2r'}(dV_0)\). In particular the tracefree Poincaré estimate for the gauge logarithm follows by contradiction: normalize its \(L^2(\nu)\) norm to one and let the derivative energy tend to zero. The one-form estimate and convergence of the starred connection give a background \(W^{1,s}\) bound and a subsequential limit parallel for the reference in distributions. By simplicity that tracefree limit is zero. Rellich gives convergence in background measure, and (4) contradicts the normalization.

## Relative coercivity

The definitions (7) and the projection proof (9)–(12) of [the two-moment proof](moment.md) apply without changes. Only the first part of (8) there, \(\int_V Z\,d\mu\le Cz^2\), is needed. The curvature reference endomorphism is tested in a fixed fiber norm, so this costs one power of the inverse trace.

The proof of \(z\le Cy\) there still applies. In its first stage \(s,t>1\) suffice, since the coexact remainder tends to zero in \(L^2\) by interpolation with the given \(p>2\) bound, and \(\Psi=f\omega^2/2\) is bounded in \(L^2\) by \(r>2\). The determinant logarithm has all finite fixed moments. Its weighted product \(e^{w/2}w\) is uniformly integrable because \(\rho\le CT^{3/2}\) and \(p>2\). In the normalized stage apply (4) to \(B_1/z\) from (12) there with the starred connection on its fibers, using (11) there. The fixed \(W^{1,s}\) bound gives convergence in \(L^1\) on a subsequence. Its limit is nonzero since otherwise the preceding weighted compactness contradicts \(\|B_1/z\|_{2,\nu}\ge c\). The two first-order expansions and harmonicity contradiction now use only \(L^1\) convergence and (14) there. This proves
\[
 z^2+P_1+P_2+\int_{\{|v|_0\le2b\}}|A|^2d\mu\le C y^2 .
\tag{5}
\]

## A curvature estimate without a supremum on the inverse

We show \(\mathcal B\le C(J+m y^2)\), as in (15) of [the two-moment proof](moment.md). The Hodge proof of (16) there is unchanged. Its low and high cutoffs use the torsion difference only on uniformly comparable metrics and the unstarred torsion alone on the high region.

For the second section \(\sigma_2\) write the curvature operator as \(\mathcal R=\mathcal R_t-\mathcal R_s\), the actions from the target \(g\) and source \(g_*\). The operator norms satisfy \(|\mathcal R_t|\le Cm\), \(|\mathcal R_s|\le CZ\). Use the parallel tensor representation and write \(Y^\perp=(I-\pi)Y\pi\). Identity (7) of [the projected calculation](relative-flag.md) is
\[
 (\nabla_{\bar j}\beta_i)^\perp
 =-(\mathcal R_t-\mathcal R_s)_{i\bar j}^\perp .
\]
Take real cutoff functions \(\xi_{\rm lo},\xi_{\rm hi}\) with the first one equal to one on \(U\) and supported where \(|v|_0<2b\), and the second one equal to one on \(V\) and supported where \(|v|_0>b/2\). They satisfy \(\int|d\xi|_g^2d\mu\le Cy^2\) by (5).

For the low cutoff estimate \(\int \xi_{\rm lo}^2|\mathcal R^\perp|^2d\mu\) just as in [relative flag (8)](relative-flag.md). There the full operator norm is \(O(m)\). Derivatives of the cutoff give terms bounded by a small multiple of the curvature square or mean square plus \(Cm y^2\). More explicitly, a term with \(\xi |d\xi||\beta||\mathcal R^\perp|\) costs at most \(C m\|d\xi\|_2\|\beta\|_2\) by the pointwise operator bound. The same estimate applies to the projected mean. The projected mean square is controlled by (16) of [the two-moment proof](moment.md) on \(U\); on its transition use the unstarred bound plus the bounded reference on a set of measure \(O(y^2)\).

For the high cutoff, **test against the target curvature only**. The term with the source curvature in the first integration is bounded by
\[
 \int\xi_{\rm hi}^2|\mathcal R_s^\perp|\,|\mathcal R_t^\perp|d\mu
 \le Cm\int_{\{|v|_0>b/2\}} Z\,d\mu\le Cm y^2 .
\]
Use the same two integrations by parts on the target term, whose divergence obeys the differential Bianchi identity with the target mean \(\mathcal S_t\). Commuting the projection costs \(C m\int|\beta|^2d\mu\). The torsion term costs an absorbable fraction of \(\int \xi_{\rm hi}^2|\mathcal R_t^\perp|^2d\mu\) plus \(Cm y^2\), since the torsion contracts only base indices and \(|\mathcal T_g|^2\le Cm\). At the second integration \(\sum_i(\nabla_{\bar i}\beta_i)^\perp=-(\mathcal S_t-\mathcal S_s)^\perp\) produces a target mean square and another mixed term; the latter again costs \(Cm\int_{\{|v|_0>b/2\}} Z\,d\mu\). The derivative-of-cutoff terms use the target norm bound only. This proves
\[
 \int_U|\mathcal R^\perp|^2d\mu+
 \int_V|\mathcal R_t^\perp|^2d\mu\le C(J+m y^2).
\]
Recovery of the difference on \(U\) is as before. On \(V\), the largest singular column argument applies directly to \(\mathcal R_t^\perp\), with **no source error**. This proves
\[
 \mathcal B\le C(J+m y^2).
\tag{6}
\]

## The subtracted equation on the low region only

Use a smooth cutoff \(\theta\) equal to one on \(U\) and supported on \(|v|_0<2b\). Write \(\Phi_*=f_*\omega_*\). Test the anomaly difference on the low region and the unstarred anomaly on the high region, with the following combined left side:
\[
 \mathcal L=
 \int\theta D_c v\wedge(f\omega-\Phi_*)+
 \int(1-\theta)D_c\omega\wedge(f\omega-\omega_0).
\tag{7}
\]
Then \(\mathcal L\ge c y^2\). To see this, integrate by parts with \(H_g=i(\partial-\bar\partial)\omega\), \(H_*\) defined likewise, \(H_v=H_g-H_*\). Off the cutoff derivative the first term in \(2\mathcal L\) gives \(\int\theta f|H_v|_g^2dV_g\) up to \(Ca z(y+a z)\), by the star identity on comparable metrics. The second gives exactly \(\int(1-\theta)f|H_g|_g^2dV_g\). The cutoff terms are, up to an overall sign, the integral of
\[
 H_v\wedge d\theta\wedge(\omega_0-\Phi_*)
 - H_*\wedge d\theta\wedge(f\omega-\omega_0).
\]
Both are supported on the transition layer. There \(\Phi_*-\omega_0,H_*=O(a)\), the other undifferentiated form is bounded, and \(\|d\theta\|_{2,\rm layer}\le Cy\), \(\mu(\mathrm{layer})\le Cz^2\). Thus the error is \(O(ay^2)\). On the layer the change from \(H_g\) to \(H_v\) also costs \(O(ay^2)\) in the integral by (5). This proves the claimed lower bound. In particular no starred torsion is measured on degenerating metrics.

For the tangent terms the corresponding right-hand pairing before multiplication by \(a\) is bounded above by \(C(\mathcal B+m y^2)\). On the low region expand the difference as in (19) of [the two-moment proof](moment.md). On the high region the \(f\omega\) test uses \(P_g\) alone. For \((1-\theta)P_g\wedge\omega_0\), subtract \(P_{g_*}\) only in this fixed-form integral. The smooth remainder costs \(C\operatorname{Vol}_0(V)\le Cz^2\), and the endpoint transgression moves one derivative onto the cutoff at cost \(Cm y^2\) on the layer. We have used no integral of \(Z^2d\mu\).

## Gauge comparison and absorption

The first comparison to the reference is simpler: (7) becomes \(\int D_c\omega\wedge f\omega\) by closedness. With \(E_F=\int|F_h|^2d\mu\), the unstarred equation gives
\[
 J\le C\eta^2(\mathcal B+1)+C\eta E_F,\qquad
 \mathcal B\le C(m y^2+1+\eta E_F)
\]
by (6). In bounding \(\int P_g\wedge f\omega\) here use the unstarred curvature norm on all of \(X\), bounded in square integral by \(C(\mathcal B+1)\) since the starred metric is bounded on \(U\) in equivalent norms. The HYM sign thus gives \(y^2+a E_F\le Ca\) by absorption. By (5), \(z^2\le Ca\) also after changing reference to the local branch.

For the local comparison use the relative gauge estimate (20) of [the two-moment proof](moment.md), now with (4) above for the weighted iteration and the tracefree Poincaré estimate proved after (4). Both the test of the relative connection and the log trace use only \(Z\,d\mu\le d\nu\). In particular \(h,h_*\) are uniformly comparable, the logarithm has \(L^2(\nu)\) norm \(O(z)\), and \(A_h=\nabla'_h-\nabla'_{h_*}\) has \(L^2(g,\mu)\) norm \(O(z)\).

Put \(G=F_h-F_{h_*}\) and
\[
 E=\int\theta |G|_{g,h_*}^2d\mu+
    \int(1-\theta)|F_h|_{g,h}^2d\mu .
\]
We claim the gauge pairing corresponding to (7) satisfies
\[
 \begin{split}
 \mathcal G&=\int\theta(P_h-P_{h_*})\wedge(f\omega-\Phi_*)
  +\int(1-\theta)P_h\wedge(f\omega-\omega_0)\\
 &\ge c E-Cy^2 .
 \end{split}
\tag{8}
\]
On the low region the real part of \(\int\theta\operatorname{Tr}(G^2)\wedge f\omega\) bounds the first energy from below up to \(Cz^2\) by the nonunitary and nonprimitive estimate in [the gauge proof](gauge.md), using uniform equivalence there. The high \(f\omega\) term is exactly the second energy. In all terms with the fixed \(\omega_0\), use \(\int(P_h-P_{h_*})\wedge\omega_0=0\): the combined contribution is \(-\int (1-\theta)P_{h_*}\wedge\omega_0\), of size \(O(z^2)\). The remaining low \(\theta\operatorname{Tr}(G^2)\wedge(\Phi_*-\omega_0)\) term costs \(Ca E\). The cross term is the integral of \(2\operatorname{Tr}(G\wedge F_{h_*})\) against \(\theta(f\omega-\Phi_*+\omega_0)\), since the fixed \(\omega_0\) part was already combined. Use \(G=\bar\partial A_h\) and \(\bar\partial F_{h_*}=0\) to move \(\bar\partial\) to this test form. Its derivative is \(O(y)\) in \(L^2\) on the low region by the star identity and (5), including the extra \(d\theta\wedge\omega_0\) term. Hence this costs \(C z y\). This proves (8).

Finally on \(U\) use the anomaly difference and on \(V\) the unstarred anomaly. Their gauge contribution in estimating \(J\) is bounded by \(C\eta(E+z^2)\): on the transition layer the starred curvature costs a constant times the layer volume in passing between \(G\) and \(F_h\), and \(a^2|F_h|^2\le C\eta\) holds intrinsically. Thus
\[
 J\le C\eta^2\mathcal B+C\eta(E+z^2),\qquad
 \mathcal B\le C(m y^2+\eta E)
\]
by (5),(6). The left side (7), its tangent bound and (8) give
\[
 c y^2+ca E\le Ca(\mathcal B+m y^2)\le C'\eta y^2+C'a\eta E.
\]
This forces \(y=z=0\) along a tail, hence equality with the local pair by the gauge estimate, completing the proof.

This argument still needs (2). Neither that condition nor the pointwise smallness of the curvature product follows from the displayed Atlas assumptions by the reasoning here.

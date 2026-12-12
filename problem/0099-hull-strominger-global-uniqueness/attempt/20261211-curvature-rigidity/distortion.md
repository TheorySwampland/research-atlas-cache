# Uniqueness under bounded distortion and a dimensionless curvature bound

## Theorem

For every [Atlas datum](source.md) \(D\) and \(K\ge1\) there are positive constants \(a_0,\epsilon\) depending on \(D,K\) such that every normalized smooth solution at \(0<a=\alpha'<a_0\) satisfying
\[
 \sup_X\frac{\lambda_{\max}(\omega_0^{-1}\omega)}
                {\lambda_{\min}(\omega_0^{-1}\omega)}\le K,\qquad
 a\|R_\omega\|_{L^\infty(\omega)}\le\epsilon
\tag{1}
\]
is the [local pair](local.md). No upper or lower bound on the overall scale of the metric, no derivative bound on curvature, and no gauge metric bound is imposed.

This strengthens [the two-sided comparison theorem](gap.md) for general backgrounds. The hypotheses in (1) are still additional to the Atlas question. The proof is by contradiction on a sequence with
\[
 a\longrightarrow0,\qquad \epsilon_g:=a\|R_\omega\|_{L^\infty(\omega)}\longrightarrow0
\]
and the same distortion bound. Such a sequence of extra solutions exists if the theorem fails. We prove exact equality with the local pair along a tail of the sequence.

## Variables and basic identities

All unmarked norms and derivatives are for \(g_0,h_0\), and \(dV_0=\omega_0^3/6\). Constants may depend on \(D,K\), and constants indexed by \(q\) may also depend on that fixed exponent. Use \(D_c=i\partial\bar\partial\). In this note \(r\) denotes a positive function and \(m\) is the bundle rank. Set
\[
 \omega=r^2 b,\qquad r=(\omega^3/\omega_0^3)^{1/6},\qquad b^3=\omega_0^3 .
\]
Use \(b\) for the associated Hermitian metric as well. The matrices of \(b\) and \(b^{-1}\) lie in fixed compact ranges. The actual volume ratio is \(r^6\). Dividing the norm of \(\Omega\) by its constant background norm gives \(f=r^{-3}\). The equations imply
\[
 H_0(r^2b)=\omega_0,\quad d(r b^2)=0,\quad \Lambda_b F_h=0,\qquad
 c\le\int_X r^2dV_0\le C .
\tag{2}
\]
The last statement follows by pairing with \(\omega_0^2\). The measure \(r\,dV_0\) puts \(\Delta_b=b^{i\bar j}\partial_i\partial_{\bar j}\) in divergence form. Uniform ellipticity holds for the nondivergence operator \(\Delta_b\) even if the density \(r\) has no given bounds.

Write \(\ell=\log r\). In the Lefschetz decomposition for \(b\), balance gives
\[
 \partial b=\psi-\tfrac12\partial\ell\wedge b,\qquad \psi\wedge b=0.
\]
For a fixed real \(q<5/2\), put
\[
 E_q=\int_X r^q(|db|^2+|d\ell|^2)dV_0,\qquad I_q=\int_X r^q dV_0 .
\]
The exterior derivative \(db\) is that of the form, while \(\nabla^0 b\) below denotes the full derivative. Integrating once by parts gives
\[
\begin{split}
 \int_X D_c\omega\wedge r^{q-2}b
 &= -i\int_X\partial(r^{q-2}b)\wedge\bar\partial\omega\\
 &=\int_X r^q\left(|\psi|_b^2+
 3(5/2-q)|\partial\ell|_b^2\right)dV_0\ \ge c_q E_q .
\end{split}
\tag{3}
\]
Indeed the two Lefschetz coefficients after extracting powers of \(r\) are \(q-5/2\) and \(3/2\), and the primitive and Lefschetz terms have opposite signs and no cross terms. In particular we can test with \(b\) itself (\(q=2\)) and with a negative power (\(q=-6\)).

## Weighted derivative estimate

For any fixed \(q\), a conformally balanced metric in these variables satisfies
\[
 \int_X r^q|\nabla^0 b|^2dV_0\le C_q(E_q+I_q).
\tag{4}
\]
We give a relative version as well, in order to justify the full derivative estimates with constants independent of \(r\).

Let \(\omega_*=r_*^2 b_*\) be the local pair's base form, or the reference form itself. The former has \(r_*-1,b_*-\omega_0=O(a)\) in \(C^2\). Write \(v=b-b_*\), \(l=\log(r/r_*)\), \(W=b_*^{-1}b\), and \(\mathcal A=W^{-1}\nabla'_{b_*} W\). Use the column-vector matrix convention of [comparison](comparison.md). Put
\[
 J_q=\int_X r^q |\nabla^0 v|^2dV_0,\qquad
 B_q=\int_X r^q\big(|dv|^2+|dl|^2+|v|^2\big)dV_0 .
\]
We claim \(J_q\le C_q B_q\). This implies (4) by choosing \(b_*=\omega_0,r_*=1\).

First, set \(S_b=b^{i\bar j}(R_b)_{i\bar j}\). Testing the curvature difference against \(W-I\) as in (4) of [comparison](comparison.md), but using \(r^q dV_0\), gives
\[
 J_q\le C\left|\int_X r^q\operatorname{tr}
 ((W-I)(S_b-b^{i\bar j}(R_{b_*})_{i\bar j}))\,dV_0\right|
 +C_q B_q+C_q\sqrt{J_q B_q}.
\tag{5}
\]
Indeed integration by parts with the density \(r\,dV_0\) gives the positive derivative square
\(b^{i\bar j}\operatorname{tr}((\nabla^{b_*}_j W)^{*_{b_*}}W^{-1}\nabla^{b_*}_i W)\). The extra derivative of \(r^{q-1}\) costs at most \(C_q\int r^q |v||d\ell||\mathcal A|dV_0\). Use bounded \(|v|\), \(d\ell=dl+O(a)\) and \(|\mathcal A|\le C(|\nabla^0v|+a|v|)\) to obtain (5).

For the integral in (5), [the conformally balanced identity (5)](comparison.md) for \(\omega\) yields
\[
 S_b=\mathcal B_b(db,d\ell)
     -L_b(D_cb+2D_c\ell\wedge b)+2\Delta_b\ell\, I ,
 \qquad L_b(P)=b^{-1}(\Lambda_bP).
\tag{6}
\]
Here \(\mathcal B_b\) denotes a smooth family of quadratic expressions in the indicated **exterior** first derivatives, with bounds depending on \(K\). To verify the structure, \(R_\omega=R_b-2\partial\bar\partial\ell\,I\), the torsion of \(\omega\) in a \(b\)-frame is \(T_b+2\partial\ell\wedge I\), and
\[
 r^{-2}D_c(r^2 b)=D_cb+2D_c\ell\wedge b+
 4i\partial\ell\wedge\bar\partial\ell\wedge b+
 2i(\partial\ell\wedge\bar\partial b-\bar\partial\ell\wedge\partial b).
\]
After multiplying the original equation by \(r^2\) these are precisely the terms in (6). Subtract (6) at \(b_*,r_*\). The resulting integrand in (5) before multiplication by \(r^q\) is a contraction of \(D_cv,D_c l\) with coefficients of size \(C|v|\), up to a remainder bounded by
\(C(|v|^2+|dv|^2+|dl|^2)\). In particular the replacement of the contraction of \(R_{b_*}\) by the \(b\)-contraction costs \(O(|v|^2)\) after testing. The derivatives of the coefficients are bounded by \(C(|\nabla^0v|+a|v|)\). Integrating these two second-order terms once by parts costs at most \(C_q(B_q+\sqrt{J_qB_q})\), since the derivative of the weight adds \(q\,d\ell\) and its coefficient is \(O(|v|)\). This proves the claim by (5) and Young's inequality.

## Two choices of weight

We now use the actual anomaly equation. For \(q=2,-6\) we have
\[
 E_q\le C_q\epsilon_g(E_q+I_q).
\tag{7}
\]
In (3) the gauge term is nonpositive by HYM. For the tangent term choose a fixed finite partition of unity subordinate to holomorphic frames, with supports in relatively compact subcharts. In each such frame the connection matrix \(A\) of \(g\) satisfies
\[
 P_g=\operatorname{Tr}R_g^2=\bar\partial\operatorname{Tr}(A\wedge R_g),\qquad
 |A|\le C(1+|d\ell|+|\nabla^0 b|),\qquad a|R_g|_0\le C\epsilon_g r^2.
\tag{8}
\]
The last inequality uses the two form indices, and scalar multiplication of a fiber metric does not change its endomorphism norm. Integrate by parts locally, also differentiating the cutoffs. The derivative of \(r^{q-2} b\) is bounded by \(C_q r^{q-2}(|db|+|d\ell|)\) for this exterior derivative. All integrals are bounded by \(C_q\epsilon_g(E_q+I_q)\) by (4) and Cauchy–Schwarz. This local choice avoids estimating a fixed reference curvature against a negative power unsupported by \(I_q\).

From (2),(7), \(E_2\to0\). Thus \(\|dr\|_2\to0\), and on a subsequence \(r\) converges to a positive constant \(r_\infty\) in \(L^2\) and \(L^3\), by Poincaré and the \(W^{1,2}\) Sobolev inequality in six real dimensions. Also
\[
 \|d(r^{-3})\|_2^2\le 9 E_{-6}=o(1)\,\|r^{-3}\|_2^2 .
\]
Poincaré implies \(\|r^{-3}\|_2\le C\). Indeed otherwise \(r^{-3}/\|r^{-3}\|_2\) tends to a positive constant in \(L^2\), whereas it tends to zero in measure since \(r\to r_\infty>0\). In particular throughout a tail
\[
 \|r\|_3+\|r^{-1}\|_6\le C .
\tag{9}
\]

By (4), \(\|r\nabla^0 b\|_2\le C\). From (9), \(\|\nabla^0 b\|_{3/2}\le C\) and \(\|db\|_{3/2}\to0\). Rellich compactness in \(L^1\) and uniform boundedness of \(b\) give a further subsequence converging strongly in every finite \(L^p\) to \(b_\infty\) with \(db_\infty=0\), \(b_\infty^3=\omega_0^3\), and \(H_0 b_\infty=r_\infty^{-2}\omega_0\). Its cubic integral equals that of its harmonic part. For instance the fixed Hodge heat semigroup preserves closedness and harmonic projection and converges in \(L^3\), so the smooth Stokes identity passes to the limit. Thus \(r_\infty=1\). By the determinant constraint \(\operatorname{tr}_{0} b_\infty\ge3\) almost everywhere, with integral equal to that of \(3\) by harmonic projection. The equality case gives \(b_\infty=\omega_0\) almost everywhere. No regularity theorem for a weak anomaly solution is needed.

## Relative comparison after weak convergence

Use the local branch as the starred pair. With \(v,l\) as above define
\[
 x=\|v\|_2+\|r-r_*\|_2,\qquad
 y^2=\int_X r^2(|dv|^2+|dl|^2)dV_0 .
\]
In particular \(x\to0\). We show
\[
 x+\|rv\|_2+\|r\nabla^0v\|_2+\|r A_{g,g_*}\|_2\le C y ,
\tag{10}
\]
where \(A_{g,g_*}\) is the relative tangent connection. First \(\|rv\|_2\le Cx\) by bounded \(|v|\) and \(r=r_*+(r-r_*)\). From \(d(r-r_*)=r\,dl+(r-r_*)d\log r_*\),
\[
 \|d(r-r_*)\|_2\le y+Cax,\quad
 \|r-r_*\|_3\le C(x+y),\quad
 \|dv\|_{3/2}\le C y .
\tag{11}
\]
For the last estimate use (9).

Write overbars for background means. The harmonic equality \(H_0(r^2 b-r_*^2 b_*)=0\) and boundedness of harmonic projection from \(L^1\) give
\[
 H_0 v=-2\overline{(r-r_*)}\,\omega_0+O(ax+x^2).
\tag{12}
\]
Indeed expand around \(r=1,b=\omega_0\) or directly subtract the linear terms from the difference. The product \((r-r_*)v\) costs \(O(x^2)\); the square of the scale difference has bounded multiplier. The projection of \(p\omega_0\) is \(\bar p\omega_0\) because harmonic \((1,1)\)-forms have constant trace on a compact Kähler manifold. Pointwise \(0\le\operatorname{tr}_{b_*}v\le C|v|^2\) by the two equal determinants. Pair (12) with \(\omega_0\) to conclude
\[
 |\overline{(r-r_*)}|+\|H_0 v\|_2\le C(ax+x^2).
\tag{13}
\]
In particular \(\|r-r_*\|_2\le C(y+ax+x^2)\).

Use the background decomposition \(v=H_0v+d\theta+e\), \(e\) coexact. The fixed Hodge inverse and Sobolev inequality give
\[
 \|\theta\|_3\le C\|v\|_2,\qquad
 \|e\|_2\le C\|dv\|_{3/2}\le Cy ,
\]
since the two inverse operators have order \(-1\) on their respective data. Write \(L=3v\wedge b_*+v^2\). We have \(\|L\|_2\le Cx\), \(\|dL\|_{3/2}\le C(y+ax)\). Expanding \(b^3=b_*^3\) and integrating once by parts gives
\[
 c\|v\|_2^2
 \le\int_X\operatorname{tr}_{b_*}v\,dV_0
 =-\tfrac16\int_X v\wedge L
 \le Cx(y+ax+x^2).
\]
The first inequality uses uniform convexity on the fixed shape range. Together with (13) and (11), this absorbs the lower-order terms for small \(x,a\) and gives \(x\le Cy\). The relative estimate after (4), with \(q=2\), gives \(\|r\nabla^0v\|_2\le Cy\). Finally \(A_{g,g_*}=\mathcal A+2\partial l\,I\), proving (10).

The coercive test is \(v\). In a \(b\)-frame write
\[
 \partial v=\xi-\tfrac12\partial l\wedge b+O(a|v|),\qquad \xi\wedge b=0 .
\]
Indeed \(\partial v\wedge b=\partial b\wedge b-\partial b_*\wedge b\), and the balance identity for both metrics gives the indicated Lefschetz part. Next,
\[
 \partial(\omega-\omega_*)=
 r^2(\partial v+2\partial l\wedge b)
 +O\!\left(a(|r^2-r_*^2|+r^2|v|)\right).
\]
The error divided by \(r\) is \(O(ay)\) in \(L^2\). For this use (9)–(11), in particular
\(\|(r-r_*)/r\|_2\le\|r^{-1}\|_6\|r-r_*\|_3\).
Applying the primitive and Lefschetz pairing in (3) to the leading terms, now with coefficients \(-1/2,3/2\), gives for small \(a\)
\[
 \int_X D_c(\omega-\omega_*)\wedge v
 \ge c y^2-Ca y^2\ge c' y^2 .
\tag{14}
\]
The constants have no dependence on a positive lower bound of \(r\).

## Relative gauge term with a variable density

We claim
\[
 \int_X(P_h-P_{h_*})\wedge v
 \ge c\|F_h-F_{h_*}\|_2^2-Cx^2 .
\tag{15}
\]
The argument of [the gauge lower bound](gauge.md) only needs adjustment for the preliminary bound on the bundle logarithm. Here \(s=\log(h_*^{-1}h)\) denotes the bundle logarithm, with the fixed determinant section understood. Put \(L_s=\|s\|_\infty\) measured with \(h_*\). Test the relative HYM equation with \(s\), now contracting with \(b\) and using the density \(r\,dV_0\). As in (7)–(8) of [the initial gap theorem](gap.md), we get
\[
 \int_X r|\mathcal D s|^2 dV_0
 \le C(1+L_s)\int_X r|v||s|\,dV_0
 \le C(1+L_s)x\|s\|_2 ,
\]
where \(\mathcal D\) is the Chern connection of \(h_*\). By Hölder and (9),
\(\|\mathcal D s\|_{3/2}\le\|r^{-1/2}\|_6\|r^{1/2}\mathcal D s\|_2\).
The tracefree Poincaré inequality and Sobolev embedding give
\(\|s\|_2\le C\|\mathcal D s\|_{3/2}\).
Uniformity follows from the Poincaré inequality in \(L^{3/2}\) for the limiting connection with no parallel tracefree sections, by the \(C^0\) convergence of the connections and absorption. Thus
\[
 \|s\|_2\le C(1+L_s)x .
\]

Here one can bound the supremum without weighted iteration. For \(w=\log(\operatorname{Tr}(e^s)/m)\ge0\) the relative HYM inequality gives \(\Delta_b w\ge-C|v|\ge-C\). Let \(M=\max w\ge1\), center a uniform holomorphic coordinate ball of radius \(R\) at a maximizing point and set \(U=-w+M|z|^2/R^2\). Every real slope of norm \(<M/(4R)\) is attained at an interior supporting point of \(U\) from below, by minimizing the tilted function. There \(w\ge3M/4\), \(D_{\mathbb R}^2U\ge0\). Uniform ellipticity and \(\Delta_b U\le C M\) bound this Hessian by \(C M\). By the area formula for the gradient, the contact set has volume bounded below by a fixed positive constant (the slope ball has volume comparable to \(M^6\)). Thus \(M\le C(1+\|w\|_2)\). The determinant constraint gives \(1+L_s\le C(1+\|s\|_2)\) as before, yielding a uniform bound on \(L_s\) and \(\|s\|_2\le Cx\).

Now apply the algebra of [the gauge estimate](gauge.md) with \(b,b_*,v\) in place of \(f\omega,f_*\omega_*,Z\). Explicitly \(G=F_h-F_{h_*}\) has nonunitary part of size \(O(|s|)\) in \(h\), and \(|\Lambda_bG|\le C|v|\). Therefore the real part of \(\int\operatorname{Tr}(G^2)\wedge b\) is at least \(c\|G\|_2^2-Cx^2\), while its pairing with \(b_*\) is \(O(a\|G\|_2^2)\) by closedness of \(\omega_0\) and \(\bar\partial\)-exactness. The cross term costs at most \(Cx\|G\|_2\). This gives (15).

## Tangent term and conclusion

Set \(\chi=\chi(r)\), equal to one when \(r\le1/3\) and zero when \(r\ge1/2\), with fixed smooth profile. The region \(r\le1/2\) has volume \(O(x^2)\) by \(r_*=1+O(a)\). We prove
\[
 a\left|\int_X(P_g-P_{g_*})\wedge v\right|
 \le C(\epsilon_g+a)y^2 .
\tag{16}
\]
On the \(1-\chi\) part use the global relative formula (3) of [the initial theorem](gap.md). There \(a(|R_g|_0+|R_{g_*}|_0)\le C(\epsilon_g+a)r^2\). The integral after one integration by parts is bounded by \(C(\epsilon_g+a)\|r A_{g,g_*}\|_2\|r\,d((1-\chi)v)\|_2\). Both norms are \(O(y)\) by (10)–(11), since the cutoff derivative is supported at comparable scale, \(v\) is bounded, and there \(\|dr\|_2\le y+Ca x\) by (11) and the small volume of the support.

On the \(\chi\) part the reference curvature square contributes only \(Ca x^2\). Apply the local identity (8) to \(P_g\) using the fixed partition. In each supported chart, \(|A|\le |A_{g,g_*}|+C\), so \(\|r A\|_{L^2(r\le1/2)}\le C(y+x)\) there. The weighted exterior derivative norm of the test including the partition factor is at most \(C(y+x)\) as well. The bound \(a|R_g|_0\le C\epsilon_g r^2\) yields (16). In particular no negative power of \(r\) is lost through the fixed reference curvature.

Subtract the actual anomaly equations at the same coupling, and pair with \(v\). By (14)–(16) and \(x\le Cy\),
\[
 c y^2+ca\|F_h-F_{h_*}\|_2^2
 \le C(\epsilon_g+a)y^2.
\]
For the chosen subsequence \(y=0\) eventually. Equation (10) and the bundle logarithm estimate give \(\omega=\omega_*,h=h_*\), the desired contradiction.

The remaining alternatives for extra solutions are unbounded distortion or failure of small dimensionless curvature on any subsequence of bounded distortion. Neither alternative is excluded by the theorem.

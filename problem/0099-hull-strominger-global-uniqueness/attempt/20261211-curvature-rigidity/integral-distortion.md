# Distortion in a finite Lebesgue space

## Theorem

Write
\[
 \mathcal K=\lambda_{\max}(g_0^{-1}g)/\lambda_{\min}(g_0^{-1}g),\qquad M=\|R_g\|_{\infty,g}.
\]
For any [Atlas datum](source.md), fixed \(P>9\) and \(K<\infty\), there exists \(\epsilon_0(D,P,K)>0\) such that every normalized solution with
\[
 \|\mathcal K\|_{L^P(dV_0)}\le K,\qquad a(1+M)<\epsilon_0
\tag{1}
\]
equals the local pair. In particular neither trace needs a separate moment bound, and no upper or lower bound on the scalar factor is imposed. The proof uses different scalar powers of one tensor norm to recover compactness in the scale direction. This strengthens the [pointwise distortion result](distortion.md); the hypotheses are still absent from the unrestricted problem.

We argue by contradiction on a sequence of extra solutions with \(\epsilon=a(1+M)\to0\). We can take \(P\) finite by decreasing it if necessary. Fix notation
\[
 \omega=r^2 b,\quad b^3=\omega_0^3,\quad
 f=r^{-3}=e^u,\quad d\mu=f\,dV_g=r^3dV_0,\quad
 Z=\operatorname{tr}_g g_0=r^{-2}Z_b,\quad Z_b=\operatorname{tr}_b g_0 .
\]
Here \(b\) denotes both a metric and its form. By the determinant constraint,
\(\operatorname{tr}_0 b+Z_b\le6\mathcal K^{2/3}\).
Use intrinsic pointwise norms unless marked. Write \(\mathcal T\) for Chern torsion, \(S=g^{i\bar j}R_{i\bar j}\) for Chern mean curvature, \(m=1+M\), and \(D_c=i\partial\bar\partial\).

## A family of energy estimates

Let \(\mathcal V=\operatorname{End}T^{1,0}X\) and
\[
 \sigma=I:\mathcal V(g_0)\longrightarrow\mathcal V(g),\qquad
 k=|\sigma|^2=(\operatorname{tr}_0g)Z,\quad v=\log k.
\]
Then \(\mathcal K\le k\le9\mathcal K\) independently of \(r\). Let \(\pi\) be the projection to the holomorphic line of \(\sigma\) in the Hom bundle and \(\beta=\nabla'\pi\). Fix a real number \(d<5/2\), set \(c=(d-1)/3<1/2\), and choose a small parameter \(0<t<1\). Define the weight and energies
\[
 w=r^{d-1} k^t=e^{-cu+tv},\quad
 (E_T,E_R,E_F,E_S,I)=
 \int_X w\big(|\mathcal T|^2,|R_g|^2,|F_h|^2,|S|^2,Z\big)\,d\mu.
\]
Constants below may depend on \(d,D\) but do not depend on \(r,\mathcal K,t\) or \(\epsilon\). We claim that for small \(t\) and \(\epsilon/t\),
\[
 E_T+a E_F+a E_R\le C_d(\sqrt t+\epsilon/t)\,I.
\tag{2}
\]

### Logarithmic derivatives

Use \(B^2,U^2,V^2\) for the three integrals of \(|\beta|^2,|\partial u|^2,|\partial v|^2\) in weight \(w\,d\mu\), and \(X_1\) for the real part of the weighted pairing of \(\partial u,\partial v\). We have \(U^2\le2E_T\) by the primitive decomposition, and the scalar identity (3) in [the flat argument](flat.md) with the HYM term restored gives
\[
 E_T+a E_F+a E_S=a E_R+c U^2-t X_1 .
\tag{3}
\]
The section log norm formula, integrated in the same weight, gives
\[
 B^2+t V^2=c X_1+\mathcal E,\qquad
 |\mathcal E|\le C\big(B\sqrt{E_T}+(|c|U+t V)\sqrt{E_T}+I\big).
\tag{4}
\]
Indeed the source mean endomorphism costs \(C Z\) in the source norm. The target multiplier on \(S\) is a partial trace of \(\pi\) followed by the dual of the commutator action. It is uniformly bounded with derivative \(O(|\beta|)\). Use the Chern divergence identity (2) of [flat](flat.md) and integrate by parts; differentiating \(w\) adds \(-c\,du+t\,dv\).

In particular
\[
 B^2+t V^2\le 2|c| U V+C_d(E_T+I),\qquad
 B^2\le C_d t^{-1}(E_T+I),\qquad
 t^2V^2\le C_d(E_T+t I).
\tag{5}
\]
In (3) it is important to keep the sign and coefficient of \(c U^2\) when \(c<0\). For \(c\le0\), (4) after absorbing \(B\sqrt{E_T}\) yields
\[
 tV^2\le |c|UV+C tV\sqrt{E_T}+C_d(E_T+I)
 \quad\Longrightarrow\quad
 tV\le |c|U+C_d\sqrt t\,\sqrt{E_T+I}.
\]
Thus \(cU^2-tX_1\le C_d\sqrt t(E_T+I)\), even for large negative \(d\). If \(0<c<1/2\), (4) instead gives \(c X_1\ge -C_d(E_T+I)\) by Young's inequality. Hence \(cU^2-tX_1\le 2c E_T+C_d t(E_T+I)\). In both cases, with a fixed positive \(c_d\), sufficiently small \(t\) gives
\[
 c_d E_T+a E_F\le a E_R+C_d\sqrt t\, I .
\tag{6}
\]

### Curvature estimate

The metric equation, [the pointwise gauge bound (9)](gap.md), and \(\epsilon\le1\) give
\[
 |\mathcal T|^2\le C m,\quad a^2|F_h|^2\le C\epsilon,\qquad
 E_S+\int w|D_c\omega|^2d\mu\le C(m E_T+\epsilon^2 E_R+\epsilon E_F).
\]
Apply the Hodge argument in [flat (6)](flat.md) to \(H=i(\partial-\bar\partial)\omega\) with measure \(w\,d\mu\). Derivatives of the density cost \(C_d m(E_T+t^2 V^2)\) by the pointwise torsion bound. Thus
\[
 \int w|\nabla\mathcal T|^2d\mu
 \le C_d\left(m(E_T+t I)+\epsilon^2 E_R+\epsilon E_F\right).
\tag{7}
\]

Use the projected Bianchi argument in [the proof with two trace moments](integral-gap.md), now everywhere testing against the target curvature alone. In detail let \(\mathcal R_t,\mathcal R_s\) denote the target and source actions on the Hom bundle (the subscripts here indicate bundles, not powers). The projection \(Y^\perp=(1-\pi)Y\pi\) satisfies
\((\nabla_{\bar j}\beta_i)^\perp=-(\mathcal R_t-\mathcal R_s)_{i\bar j}^\perp\).
Pair with \(\mathcal R_t^\perp\), integrate by parts in \(w\,d\mu\), interchange the holomorphic curvature indices by differential Bianchi, and integrate the derivative of the target mean back. This is (7)–(8) of [the relative calculation](relative-flag.md) with the following costs.
* Both mixed source terms, before the first integration and after the second one, are bounded by \(C m I\) since \(|\mathcal R_s|\le C Z\) and \(|\mathcal R_t|\le Cm\). No source curvature is squared.
* Derivatives of the projections cost \(C m B^2\). The base torsion term is absorbed at the expense of another \(C m B^2\), since \(|\mathcal T|^2\le Cm\). Each derivative of the weight costs at most \(C_d m(B^2+U^2+t^2 V^2)\).
* The target mean square costs \(C E_S\).

Therefore
\[
 \int w|\mathcal R_t^\perp|^2d\mu
 \le C E_S+C_d m t^{-1}(E_T+I).
\]
For the pointwise recovery in simultaneous bases order the eigenvalues decreasingly. The largest singular column of \(\sigma\) has target direction \(E_{13}\), the first vector times the third dual vector. Its norm is at least \(|\sigma|/3\). The commutator \([Y,E_{13}]\) off this direction contains \(Y_{21},Y_{31},Y_{32}\) in the independent directions \(E_{23},E_{33}-E_{11},-E_{12}\). Thus the projected action detects every strict lower entry. As in (8) of [flat](flat.md), adjoints and the torsion interchange recover the rest of the curvature using \(S\) and \(\nabla''\mathcal T\). With (7) we conclude
\[
 E_R\le C_d\big(m t^{-1}(E_T+I)+\epsilon^2 E_R+\epsilon E_F\big).
\]
Multiplication by \(a\), absorption and (6) prove (2). In particular, taking \(t=\sqrt\epsilon\) gives \(E_T=o(1)I\) for every fixed \(d<5/2\).

## Recovering the scale

Let \(\ell=\log r\). From \(d(r b^2)=0\) the decomposition of [the bounded-distortion argument](distortion.md) gives the intrinsic equivalence
\(r^2|\mathcal T|_g^2\asymp |db|_b^2+|d\ell|_b^2\)
with dimensional constants. Hence (2) gives
\[
 \int r^d(|db|_b^2+|d\ell|_b^2)dV_0
 \le o(1)\int r^d k^t Z_b\,dV_0 .
\tag{8}
\]
Let \(1/s=1/2+1/(3P)\) and \(1/s^*=1/3+1/(3P)\). The conversion of a covector from \(b\) to \(g_0\) costs at most \(\mathcal K^{1/3}\), so
\(\|dF\|_{s,0}\le C\||dF|_b\|_{2,0}\).
As \(k^t Z_b\le C\mathcal K^{2/3+t}\) and \(2/s^*+(2/3+t)/P<1\), (8) and Poincaré give for every fixed nonzero \(d<5/2\), \(F=r^{d/2}\),
\[
 \|F-\bar F\|_{s^*,0}=o(1)\|F\|_{s^*,0}.
\tag{9}
\]
Use first \(d=2\). From \(\int r^2\operatorname{tr}_0 b\,dV_0=3\int dV_0\) and \(\operatorname{tr}_0 b\ge3\), the means of \(r\) are bounded. They cannot tend to zero by (9), Hölder and \(\operatorname{tr}_0 b\le3\mathcal K^{2/3}\). Extract a subsequence with \(r\to r_\infty>0\) in \(L^{s^*}\). For every other fixed power in (9), \(F\) then converges in measure to a finite positive constant. Its \(L^{s^*}\) norm stays bounded: otherwise divide (9) by the norm to obtain convergence to a positive constant in \(L^{s^*}\) and to zero in measure. Consequently
\[
 \|r^{-1}\|_{N,0}\le C_N\quad(N<\infty),\qquad
 \|r\|_{N,0}\le C_N\quad \left(N<\frac{15P}{4(P+1)}\right).
\tag{10}
\]
Only finitely many fixed powers are needed for any application below.

Take \(d=0\) in (8). For three-forms the conversion from \(b\) to \(g_0\) costs at most \(\mathcal K^{1/2}\) since \(\det(g_0^{-1}b)=1\). Thus \(db\to0\) in a fixed \(L^s\) with \(1/s=1/2+1/(2P)\). The coexact term in the background Hodge decomposition of \(b\) tends to zero in \(L^3\), by the inverse estimate on \(db\) and interpolation with its bounded \(L^{3P/2}\) norm. Since \(H_0(r^2 b)=\omega_0\), (9) gives \(H_0 b\to r_\infty^{-2}\omega_0\). Stokes for the harmonic plus exact part and \(b^3=\omega_0^3\) now give \(r_\infty=1\). The nonnegative \(\operatorname{tr}_0 b-3\) has integral tending to zero, so \(b\to\omega_0\) in measure. Hence \(g\to g_0\) in measure.

## Entering the comparison argument

Here we verify each use of the trace moments in [the general integral proof](integral-gap.md) and its [preliminary section estimates](moment.md). This step is needed: the moments in (10) do not directly imply the two trace hypotheses there.

Use \(d\nu=(1+\rho Z)dV_0=(1+r Z_b)dV_0\), \(\rho=r^3\). In the remainder \(v\) denotes the form difference \(\omega-\omega_*\), no longer the logarithm of \(k\), and \(j,z,y,J,\mathcal B\) have the meanings of (7) and the preceding definitions in [the two-moment proof](moment.md). Choose the local pair immediately. There is no need for the initial comparison with the reference.
* The density \(\rho Z=r Z_b\) is bounded in some \(L^{1+\delta}\) by (10). Also \(\rho^2 Z^3=Z_b^3\le C\mathcal K^2\), and \(1/\rho=r^{-3}\) has every fixed finite moment. Hence [the weighted Sobolev lemma](integral-gap.md) holds for \(\nu\).
* The conversion factor for one-forms from \(L^2(g,\mu)\) to fixed norms is pointwise at most \(r^{-1/2}\mathcal K^{1/3}\) after including \(\sqrt\rho\) in the input. This factor has an \(L^s\) bound for some \(s>2\), so the fixed derivative estimates needed for Rellich into \(L^1\) remain valid. The same is true for fixed auxiliary fiber norms.
* The additional estimate needed for three-forms is uniform integrability of \(r^3\mathcal K\). It follows by (10) and Hölder since
\[
 \frac{3}{15P/(4(P+1))}+\frac1P=\frac45+\frac{9}{5P}<1 .
\]
In particular the conversion from \(L^2(g,\mu)\) of three-forms to fixed \(L^1\) is uniform, by the factor \(r^{3/2}\sqrt{\mathcal K}\). This yields \(\|dv\|_{1,0}+\|dw_0\|_{1,0}\le C(y+a z)\) with \(w_0=\log(dV_g/dV_*)\) by the same low and high split as in (14) of [the two-moment proof](moment.md).
* From the convergence in measure proved above, \(z\to0\) by uniform integrability of \(\nu\). Thus the first compactness step of (13) in that proof is already supplied. For the normalized step it suffices that
\[
 \int\frac{|v|_0^2+|w_0|^2}{1+\rho Z}\,dV_0\longrightarrow0 .
\tag{11}
\]
Indeed \(\int j(|v|_0+|w_0|)dV_0=o(z)\) by Cauchy–Schwarz. The logarithm has bounded higher moments by (10). For the other term, write the ordered eigenvalues of \(b\) as \(b_1\ge b_2\ge b_3\). Then
\[
 \frac{|v|_0^2}{1+\rho Z}\le C(1+r^3 b_1^2 b_3)
 =C(1+r^3 b_1/b_2)\le C(1+r^3\mathcal K).
\]
This proves (11) by uniform integrability. Consequently \(z\le Cy\) follows from the same normalized projection argument, with compactness in fixed \(L^1\) and the weighted Sobolev lemma. In particular the estimates (5) of [the general proof](integral-gap.md) hold.

None of the differential estimates (6)–(8) of [the general proof](integral-gap.md) use any further moment bound. The target-only curvature test on the high region needs \(\int_V Z\,d\mu\le C z^2\), supplied by \(\nu\). The weighted gauge Poincaré inequality, iteration and smallness of \(z\) are available as just verified. Thus the final absorption there gives \(y=z=0\), followed by equality of the gauge metrics, completing the proof.

## What is missing

The moment bound on \(\mathcal K\) and the intrinsic curvature smallness remain hypotheses. The estimates controlling \(r\) exploit (8) for several different powers. They do not prove a distortion moment estimate from the fixed harmonic projection alone.

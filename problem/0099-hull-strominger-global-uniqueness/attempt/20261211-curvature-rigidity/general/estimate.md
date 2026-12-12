# A curvature gap from one volume-normalized inverse trace

## Statement

Fix the [Atlas datum](../source.md), \(P>3\), and \(K<\infty\). Write
\[
 \omega=r^2 b,\qquad r=(\omega^3/\omega_0^3)^{1/6},\qquad
 T_b=\operatorname{tr}_0 b,\qquad Z_b=\operatorname{tr}_b g_0 .
\]
We identify a positive \((1,1)\)-form with its metric in traces. The normalized shape \(b\) has determinant one relative to \(g_0\). There exists \(\epsilon_0(D,P,K)>0\) such that **every normalized smooth solution** with
\[
 \boxed{\qquad \|Z_b\|_{L^P(dV_0)}\le K,\qquad
 a(1+\|R_g\|_{\infty,g})<\epsilon_0(D,P,K)\qquad}
 \tag{1}
\]
equals the local pair. Here \(a=\alpha'>0\). Both conditions in (1) are additional to the Atlas problem. The proof is a paper derivation. It uses the [power-weight argument](../integral-distortion.md) and the [modulated comparison](../distortion-threshold.md).

For the eigenvalue ratio \(\mathcal K\) of \(g_0^{-1}g\), \(Z_b\le3\mathcal K^{2/3}\). Thus (1) includes any fixed distortion moment above two. In the direction with normalized eigenvalues \((u^2,u^{-1},u^{-1})\), \(u\gg1\), one has \(Z_b\asymp\mathcal K^{1/3}\). In the opposite direction \((u,u,u^{-2})\) one has \(Z_b\asymp\mathcal K^{2/3}\). These comparisons describe the hypotheses on matrices and assert no existence of solutions realizing either degeneration.

We work by contradiction with a sequence of extra solutions along which
\[
 M=\|R_g\|_{\infty,g},\quad m=1+M,\quad
 \epsilon=am\to0,\quad t=\sqrt\epsilon .
\]
Suppress the sequence index, decreasing \(P\) to a finite exponent if needed. The main difficulty is that the hypothesis gives only \(T_b\le C Z_b^2\), hence \(T_b\) bounded in \(L^{P/2}\). Even the integral fixing the scale involves \(r^2 T_b\), whereas the available torsion bound involves \(r^d Z_b\) with \(d<5/2\). A second choice of weight involving \(T_b\) supplies the missing estimate.

## Notation and the first scalar normalization

Take \(f=\|\Omega\|_g/\|\Omega\|_0=r^{-3}\), \(u=\log f\), \(d\mu=f dV_g=r^3dV_0\), \(Z=\operatorname{tr}_g g_0=r^{-2}Z_b\), \(k=T_b Z_b\). Put \(v=\log T_b\), \(\ell=\log r\), \(w=\log k\). Products and norms on curvature use the unknown metrics unless otherwise specified. Use \(\mathcal T\) for Chern torsion with exterior norm, \(S=g^{i\bar j}(R_g)_{i\bar j}\), and \(\Delta_g=g^{i\bar j}\partial_i\partial_{\bar j}\). We have \(d(r b^2)=0\), hence \(\Delta_b\) is in divergence form for \(r\,dV_0\) and \(\Delta_g\) for \(d\mu\). The eigenvalue identities give
\[
 T_b,Z_b\ge3,\quad T_b\le C Z_b^2,\quad Z_b\le C T_b^2,\quad
 9\le k\le C\min(Z_b^3,T_b^3),\quad\mathcal K\le k .
 \tag{2}
\]

For any finite list of fixed \(d<5/2\), \(d\ne0\), set
\[
 A_d=\left(\int r^d k^t Z_b\,dV_0\right)^{1/d},\qquad R_d=r/A_d .
\]
Equations (2)–(8) of [the power-weight argument](../integral-distortion.md) give
\[
 \int R_d^d k^t Z_b\,dV_0=1,\qquad
 \int R_d^d(|db|_b^2+|d\ell|_b^2)dV_0=o(1).
 \tag{3}
\]
These inequalities are intrinsic and require no moment hypothesis. We use \(d=2,-4\) and one more fixed exponent \(D_+\in(2,5/2)\), chosen below.

The fixed \(L^1\) gradient of \(R_d^{d/2}\) tends to zero by \(|\xi|_0\le\sqrt{T_b}|\xi|_b\) for covectors and \(\int T_b\,dV_0\le C\). Thus by (3) and Poincaré, \(R_d^{d/2}\) converges in measure on a subsequence to a finite constant. We verify that the constant is nonzero. Fix \(\alpha\) of the same sign as \(d\) and sufficiently small that
\[
 (3+9t)/P+3\alpha/d<1
\]
by a fixed margin on a tail. The density \(1+R_d^{3\alpha}(k^t Z_b)^3\) has a bounded \(L^{1+\delta}(dV_0)\) norm for some \(\delta>0\), by (2)–(3) and Hölder. Normalize it to mean one, solve the background complex Monge–Ampère equation and normalize its potential \(\phi\) by \(\min\phi=0\). By the [uniform estimate for \(L^{1+\delta}\) densities](https://arxiv.org/abs/1112.1388), \(0\le\phi\le C\). As in [the scale argument](../distortion-threshold.md), the arithmetic and geometric mean inequality gives
\[
 \Delta_b\phi\ge c R_d^\alpha k^t Z_b-Z_b .
\]
Set \(F=R_d^{(d-1)/2}\). The divergence measure \(R_d\,dV_0\) satisfies \(\int R_d |dF|_b^2dV_0=o(1)\) and \(\int R_d F^2 Z_b\,dV_0\le1\). Integrating \(\Delta_b\phi\ge-Z_b\) against \(F^2\phi\) in this measure and using Young's inequality bounds \(\int R_d F^2|d\phi|_b^2dV_0\). Testing against \(F^2\) now gives
\[
 \int R_d^{d+\alpha} k^t Z_b\,dV_0\le C .
\]
By interpolation with the uniform \(L^{1+\delta}\) bound for \(k^t Z_b\), \(R_d^d k^t Z_b\) is uniformly integrable. Thus a zero limit for \(R_d^{d/2}\) would contradict (3). Consequently all ratios \(A_d/A_2\) have positive finite limits on a common subsequence. With \(R=r/A_2\), we have
\[
 R\to R_\infty>0\text{ in measure},\qquad
 \int (R^2+R^{-4}+R^{D_+})Z_b\,dV_0\le C,\qquad
 \int(|db|_b^2+|d\ell|_b^2)dV_0=o(1).
 \tag{4}
\]
In the last assertion add the estimates for \(2,-4\), using \(R^2+R^{-4}\ge1\). Up to this point the number \(A_2\) may still approach zero.

## An upper trace estimate

Fix \(0<s<3/2\). We prove
\[
 \int R\,|d(T_b^{s/2}k^{t/2})|_b^2dV_0\le C_s\int R\,T_b^s k^t Z_b\,dV_0 .
 \tag{5}
\]
This is an upper trace estimate at the normalized shape, so its logarithmic derivative is independent of the overall scalar normalization.

### Combining the two scalar equations

Let \(P_g=\operatorname{Tr}R_g^2\), \(P_h=\operatorname{Tr}F_h^2\), and interpret real \((1,1)\)-forms as endomorphisms by raising with \(g\). The [metric identity](../comparison.md) gives
\[
 S=\mathcal B-a\,g^{-1}\Lambda_g P_g+a\,g^{-1}\Lambda_g P_h ,
 \qquad 0\le\mathcal B\le|\mathcal T|^2 I .
\]
For the last inequality \(\mathcal B\) is the input Gram matrix of the vector-valued two-form \(\mathcal T\), so its value on a unit vector is the squared norm of a contraction. Also
\[
 0\le g^{-1}\Lambda_g P_h\le \tfrac43 |F_h|^2 I .
 \tag{6}
\]
Indeed, expand the unitary gauge curvature in a real orthonormal basis of skew-adjoint matrices for the negative trace pairing. Each scalar component is a real primitive \((1,1)\)-form by HYM. The contraction of its negative wedge square is twice the square of its tracefree Hermitian coefficient matrix. Each eigenvalue squared is at most \(2/3\) of the squared matrix norm.

The log norm formula for the holomorphic identity section \((TX,g_0)\to(TX,g)\) gives
\[
 \Delta_g\log\operatorname{tr}_0g
 \ge-\operatorname{tr}(Q S)-CZ,
 \qquad Q=g_0^{-1}g/\operatorname{tr}_0 g .
\]
The source mean curvature costs at most \(CZ\) in the source metric, and \(Q\) is positive of trace one and \(g\)-self-adjoint. Recall the scalar trace identity
\[
 \Delta_g u=|\mathcal T|^2+a|F_h|^2-a(|R_g|^2-|S|^2).
\]
Since \(v=\log\operatorname{tr}_0 g+\tfrac23u\), for any fixed \(q>2/3\) we obtain
\[
 \Delta_g(v+q u)
 \ge(q-\tfrac13)|\mathcal T|^2+(q-\tfrac23)a|F_h|^2
        - C_q(Z+a|R_g|^2).
 \tag{7}
\]
Choose \(q>2/3\) sufficiently close to \(2/3\) that
\[
 q^2s<2(q-\tfrac13).
 \tag{8}
\]
The strict inequality is possible precisely up to the indicated limit \(s=3/2\) in this optimization.

### Weight and curvature

For this subsection use \(W=T_b^s k^t\), and denote integration against \(W\,d\mu\) by angle brackets. Write
\[
 (E_T,E_R,E_F,E_S,I)=\langle(|\mathcal T|^2,|R_g|^2,|F_h|^2,|S|^2,Z)\rangle,
 \qquad U^2=\langle|\partial u|^2\rangle,\quad
 L^2=\langle|\partial\log W|^2\rangle .
\]
Let \(\beta\) be the second fundamental form of the line of the holomorphic identity on \(\operatorname{End}TX\), as in [the power-weight calculation](../integral-distortion.md), and write \(B^2=\langle|\beta|^2\rangle\). The log norm equation for \(w=\log k\) gives
\[
 \langle\Delta_g w\rangle=B^2-\mathcal E,\qquad
 |\mathcal E|\le C\big(B\sqrt{E_T}+L\sqrt{E_T}+I\big).
\]
For the target mean term integrate once by parts using the Chern divergence identity (2) of [the flat argument](../flat.md). The projection multiplier has bounded norm and derivative bounded by \(C|\beta|\), and differentiating the weight contributes \(\partial\log W\). The source mean term is bounded by \(CI\).

Add \(t/s\) times this equation to the integral of (7). The logarithms \(v+(t/s)w=(\log W)/s\) must be kept together when integrating by parts, since estimating their derivatives separately could lose a principal term. Using \(U^2\le2E_T\) gives
\[
 (q-\tfrac13)E_T+(q-\tfrac23)aE_F+\frac1s L^2+\frac ts B^2
 \le q\sqrt{2E_T}\,L+C_q(I+aE_R)
 +\frac{Ct}{s}\big(B\sqrt{E_T}+L\sqrt{E_T}+I\big).
\]
By (8) the quadratic form in \(\sqrt{E_T},L\) after moving the first mixed term to the left is positive definite. By Young's inequality the last terms containing \(B,L\) are absorbed for small \(t\). Hence
\[
 E_T+a E_F+L^2+tB^2\le C_s(I+aE_R).
 \tag{9}
\]

For clarity the curvature estimate in this weight is
\[
 E_R\le C\left(m(E_T+L^2+B^2+I)+\epsilon^2 E_R+\epsilon E_F\right).
 \tag{10}
\]
Here are the inputs to the [projected Bianchi proof](../integral-distortion.md), which works with this weight as well.

* The pointwise bounds \(|\mathcal T|^2\le Cm\), \(a^2|F_h|^2\le C\epsilon\) and the metric identity give \(E_S+\langle |D_c\omega|^2\rangle\le C(m E_T+\epsilon^2 E_R+\epsilon E_F)\).
* In [the weighted Hodge calculation](../flat.md) the derivative of \(\log(fW)\) contributes at most \(Cm(E_T+L^2)\) by the torsion supremum bound. Thus \(\langle |\nabla\mathcal T|^2\rangle\le C(m(E_T+L^2)+\epsilon^2 E_R+\epsilon E_F)\).
* In the two integrations by parts testing against the projected **target** curvature, the mixed source terms cost \(CmI\). Both weight derivatives cost at most \(Cm B L\), the projection derivative and torsion errors cost \(Cm B^2\) after absorption, and the target mean square costs \(C E_S\). The largest singular column of the identity has target direction \(E_{13}\), so the commutator action, adjoints and torsion interchange recover the full curvature as before. This proves (10).

Multiplying (10) by \(a\) and using (9), the coefficient that must be absorbed is at most \(C_s(\epsilon/t+\epsilon+\epsilon^2)\), which tends to zero. Thus \(L^2\le C_s I\). Substituting \(d\mu=r^3dV_0\) and \(g=r^2 b\), and dividing both sides by \(A_2\), proves (5).

### Improving the exponent

Set \(d\nu_R=R Z_b\,dV_0\). For some fixed \(\chi>1\),
\[
 \|F\|_{2\chi,\nu_R}^2\le C\left(\int R |dF|_b^2 dV_0+\|F\|_{2,\nu_R}^2\right).
 \tag{11}
\]
One can use the [weighted Sobolev lemma](../integral-gap.md) in a slightly larger measure, but we give the direct proof with \(\nu_R\). Normalize \(\|F\|_{2,\nu_R}=1\). Then \(\|F\|_{1,0}\le C\) by Cauchy–Schwarz and (4). Choose \(\gamma>0\) so small that \(3/P+3\gamma<1\). The density \(1+Z_b^3(1+F^2)^{3\gamma/2}\) has an \(L^{1+\delta}\) bound for some \(\delta>0\). Its normalized Monge–Ampère potential satisfies \(0\le\phi\le C\), \(\Delta_b\phi\ge c Z_b|F|^\gamma-Z_b\). The same two tests \(F^2\phi,F^2\) in \(R\,dV_0\) give
\[
 \int |F|^{2+\gamma} d\nu_R
 \le C\left(1+\int R|dF|_b^2dV_0\right).
\]
This proves (11) with \(\chi=1+\gamma/2\). The choice of \(\chi\) depends only on \(P\).

Fix \(s<3/2\) so close to \(3/2\) that \(\sigma=s\chi>3/2\). Apply (11) to \(F=\sqrt W\), and use (5) and \(k\le C T_b^3\). We obtain
\[
 \left(\int T_b^{s\chi}d\nu_R\right)^{1/\chi}
 \le C_s\int T_b^{s+3t}d\nu_R .
\]
The low moment \(\int T_b^{1/4}d\nu_R\) is uniformly bounded by (2), (4) and Cauchy–Schwarz, since \(\int R Z_b^{3/2}\le(\int R^2 Z_b)^{1/2}(\int Z_b^2)^{1/2}\) in background volume. Interpolating the right side between this low moment and the \(s\chi\) moment raises the latter to the power
\((s+3t-1/4)/(s\chi-1/4)<1/\chi\) with a uniform margin for small \(t\). Therefore
\[
 \int R Z_b T_b^\sigma dV_0\le C,\qquad \sigma>3/2 .
 \tag{12}
\]

## Fixing the scale and shape

Choose the earlier \(D_+\in(2,5/2)\) sufficiently close to \(5/2\) that
\[
 \frac1{2\sigma}<\frac{D_+-2}{D_+-1}.
\]
For any \(\theta\) strictly between these numbers, interpolate (4) and (12), using \(Z_b\ge c\sqrt{T_b}\), to bound
\[
 \int R^{D_+-\theta(D_+-1)} T_b^{1/2+\theta\sigma}\,dV_0\le C .
\]
Both powers strictly exceed the corresponding powers \(2,1\) in \(R^2T_b\). Hence \(R^2 T_b\) is uniformly integrable, by using this bound on \(R\ge1\) and \(T_b\in L^{P/2}\) on \(R<1\). The harmonic equality
\(\int r^2T_b\,dV_0=3\int dV_0\) bounds \(A_2\) above and below, since \(\int R^2 T_b\) is bounded above and bounded away from zero by \(T_b\ge3\) and the positive limit in (4). After a further subsequence, \(r\to r_\infty>0\) in measure, and \(r^2 T_b\) is uniformly integrable. Thus
\[
 \|(r^2-r_\infty^2)b\|_{1,0}\to0,\qquad
 H_0 b\to c\,\omega_0,\qquad c=r_\infty^{-2}.
 \tag{13}
\]

The cubic integral needs a different argument since \(b\) need not be bounded in \(L^3\). We show that
\[
 \int b\wedge b^2-\int H_0 b\wedge b^2\longrightarrow0 .
 \tag{14}
\]
The conversion factors for three-forms and five-forms from \(b\) to the fixed metric are bounded by \(\sqrt{\mathcal K}\) and \(\sqrt{Z_b}\), respectively, from the complementary eigenvalues and determinant one. Thus (2), (4) and \(d(b^2)=-d\ell\wedge b^2\) give
\[
 |db|_0\le C Z_b^{3/2}|db|_b,\qquad
 |d(b^2)|_0\le C Z_b^{1/2}|d\ell|_b .
\]
Both fixed norms tend to zero in some \(L^{1+\delta}\) by \(P>3\). Write \(b=H_0 b+d\theta_1+e_1\), \(b^2=H_0(b^2)+d\theta_2+e_2\) in the ordinary real Hodge decomposition. The coexact parts \(e_1,e_2\) tend to zero in that small exponent by the Hodge inverse. The two sets of Hodge summands are uniformly bounded in \(L^{P/2}\) and \(L^P\), respectively, by the order-zero projections and \(|b^2|_0\le C Z_b\). Since \(2/P+1/P<1\), interpolation and Hölder make all products involving a coexact part small in \(L^1\). Products of an exact term with a closed term integrate to zero, proving (14).

Now \(b^3=\omega_0^3\) and (13)–(14) give \(3=c\lim\overline{Z_b}\), where the bar denotes the background average. Also \(\lim\overline{T_b}=3c\) by (13). Both traces are at least three, so \(c=1\). The equality case in the arithmetic and geometric mean inequality gives \(b\to\omega_0\) in measure. Hence \(g\to g_0\) in measure.

## Conclusion

We verify the inputs for the [modulated comparison](../distortion-threshold.md). The measure \(d\nu=(1+r Z_b)dV_0\) is uniformly absolutely continuous by (4) and the boundedness of \(A_2\), since \(r Z_b\) is a product of \(r\sqrt{Z_b}\) bounded in \(L^2\) and \(\sqrt{Z_b}\) bounded in \(L^{2P}\). Also
\[
 \rho^2(Z+\rho^{-1})^3\le C(Z_b^3+r^{-3}),\qquad \rho=r^3,
\]
is bounded in \(L^{1+\delta}\) for some \(\delta>0\), using the negative exponent in (4). The conversion from an intrinsic \(L^2(\mu)\) one-form norm to fixed norms costs at most \(r^{-1/2}\sqrt{T_b}\le C r^{-1/2} Z_b\), bounded in a fixed exponent above two by \(1/8+1/P<1/2\). These same bounds apply to covectors with any fixed auxiliary fiber norm.

Thus the weighted Sobolev inequality, gauge Poincaré estimate, and compactness for the normalized projection hold as in [the integral comparison](../integral-gap.md). The sections “Choosing a comparison branch”, “Coercivity after cutting off” and “Final comparison” of [the modulated argument](../distortion-threshold.md) use only these facts, convergence in measure, the differential estimates there and \(\epsilon\to0\). In particular the high region is compared without any uniform conversion of its three-forms to the fixed background. They give equality with the local pair on the tail, a contradiction. This proves (1).

## A critical improvement with a logarithmic weight

The hypothesis \(\|Z_b\|_{L^P}\le K\), \(P>3\), in (1) can be weakened to
\[
 \boxed{\quad \int_X Z_b^3 \log^\lambda(e+Z_b)\,dV_0\le K,\qquad \lambda>3 .\quad}
 \tag{15}
\]
The threshold on \(a(1+M)\) now depends on \(D,\lambda,K\). In particular a bound on \(\int\mathcal K^2\log^\lambda(e+\mathcal K)\,dV_0\) with \(\lambda>3\) suffices as well. We explain the modifications at the borderline. The estimates (5)–(10) and the power-weight differential identities used in (3) are unaffected. The geometric and bundle comparison at the end needs compactness and a maximum estimate, both of which can be obtained without a fixed gain in the Sobolev exponent.

### A logarithmic test

Write \(\mathscr L(x)=\log(e+x)\) for \(x\ge0\). For \(G,U\ge0\) with
\[
 \int G\mathscr L(G)^\lambda dV_0+\int U\,dV_0\le C
\]
choose \(3<p<\lambda\) and \(0<\delta<\lambda-p\). The density
\[
 1+G\mathscr L(U)^\delta
 \tag{16}
\]
has uniformly bounded integral and \(p\)-entropy (the integral of the density times the \(p\)-th power of its log). Indeed, on \(U\le(e+G)^2\) use \(\mathscr L(U)\le C\mathscr L(G)\), and elsewhere use \(G\le\sqrt U\) and absorb all log factors into the remaining half power of \(U\). The same estimates hold after dividing by its background mean, which lies in \([1,C']\). All the densities used below are smooth and strictly positive. The background complex Monge–Ampère potentials with these normalized densities have uniformly bounded oscillation by [Guo–Phong–Tong, Theorem 1](https://arxiv.org/pdf/2106.02224#page=3) with \(n=3\), using the determinant to the power \(1/3\). We set the minimum to zero.

Here is the resulting test in the shape metric. Use \(G=Z_b^3\) in (16), and write \(\alpha=\delta/3>0\). Let \(R'\) be any spatially constant multiple of \(r\), and \(F>0\) a smooth function with
\[
 \int R'|dF|_b^2\,dV_0\le C_1 J,\qquad J=\int R' F^2 Z_b\,dV_0 .
\]
For the potential just constructed,
\(\Delta_b\phi\ge c Z_b\mathscr L(U)^\alpha-Z_b\).
Integrating \(\Delta_b\phi\ge-Z_b\) against \(F^2\phi\) in \(R'dV_0\) gives \(\int R' F^2 |d\phi|_b^2dV_0\le C_2 J\). Testing the full lower bound against \(F^2\) therefore gives
\[
 \int R' F^2 Z_b\mathscr L(U)^\alpha\,dV_0\le C_3 J .
 \tag{17}
\]
Only a bounded background integral of \(U\) is needed.

### Recovery of the scalar powers

Retain \(A_d,R_d\) and the three exponents in (3). Put \(U=R_d^d k^t\). The normalized statement including the derivative of \(k\) is
\[
 \int U Z_b\,dV_0=1,\qquad
 \int U\big(|db|_b^2+|d\ell|_b^2+t^2|dw|_b^2\big)dV_0=o(1).
 \tag{18}
\]
Indeed the torsion estimate before discarding \(k^t\) is (2) of [the power-weight calculation](../integral-distortion.md). Its (5) gives the last term after division by \(A_d^d\), since \(E_T=o(I)\) there. Thus for \(F^2=U/R_d\), the logarithmic derivative \(((d-1)d\ell+t\,dw)/2\) and (18) give \(\int R_d|dF|_b^2dV_0=o(1)\). Apply (17) with \(R'=R_d\). We obtain \(\int U Z_b \mathscr L(U)^\alpha dV_0\le C\). In particular \(UZ_b\) is uniformly integrable, by truncating \(U\) and using the integrability of \(Z_b^3\) on the remaining part. This use of \(U\) inside the logarithm avoids needing a moment of \(Z_b^3 k^{3t}\).

As before \(R_d^{d/2}\) converges in measure to a finite constant along a subsequence. Since \(k^t\to1\) in measure by (2), this constant is positive by the normalization and uniform integrability just proved. This establishes (4) under (15). All computations (5)–(10) apply to the resulting \(R=r/A_2\).

### Selective gain in the exponent

For every fixed \(s<3/2\), \(s>0\), \(W=T_b^s k^t\) has bounded background integral on a tail, since \(W\le C_s Z_b^{2s+3t}\le C_s Z_b^3\). Take \(U=W\), \(R'=R\), \(F^2=W\) in (17), using (5). Then
\[
 \int W\mathscr L(W)^\alpha\,d\nu_R
 \le C_s\int W\,d\nu_R,\qquad d\nu_R=R Z_b\,dV_0 .
\]
Choose a fixed cutoff level so that \(\mathscr L(W)^\alpha>2 C_s\) above that level. The upper tail then accounts for at most half the mass on the right (before multiplication by \(C_s\)), and the mass below the level is bounded since \(\nu_R(X)\le C\) by (4). Therefore
\[
 \int R Z_b W\,dV_0\le C_s .
 \tag{19}
\]

To gain a power only where necessary, put
\(A=\{R\ge Z_b^{9/8}\}\). Choose a smooth cutoff \(\zeta\) between zero and one, equal to one on \(A\) and zero where \(R\le Z_b^{9/8}/2\), for example as a smooth function of \(R/Z_b^{9/8}\). On its support \(Z_b^{13/4}\le 4R^2 Z_b\), whose integral is bounded by (4). For \(0<\gamma<1/36\), the density
\[
 1+\zeta Z_b^3 W^{3\gamma}
\]
is uniformly bounded in some \(L^{1+\delta'}(dV_0)\), by \(3+9\gamma<13/4\). Using its normalized potential and the two tests in (17) with \(F^2=W\) gives
\[
 \int_A R Z_b W^{1+\gamma}dV_0\le C_s .
 \tag{20}
\]
Indeed the lower bound for \(\Delta_b\phi\) is now \(c\zeta^{1/3} Z_b W^\gamma-Z_b\); (5) and (19) bound the costs. No derivative of \(\zeta\) is used.

Choose \(s\in(5/4,3/2)\) sufficiently close to \(3/2\) that \(\sigma=s(1+\gamma)>3/2\). We have (12) restricted to \(A\). Thus the argument after (12), using (4) and \(D_+\) close enough to \(5/2\), gives uniform integrability of \(R^2T_b\) on \(A\). On the complement,
\[
 \frac{R^2 T_b}{R Z_b W}
 \le Z_b^{1/8} T_b^{1-s}
 \le C Z_b^{1/8-(s-1)/2}.
\]
The exponent is negative. Therefore (19) controls the tail where \(Z_b\) is large, and on the remaining part \(R^2T_b\) is bounded pointwise by (2) and the definition of \(A\). This proves uniform integrability on all of \(X\). In particular (13) holds.

### Hodge decomposition at the critical exponents

The two bounds before (14) on the exterior derivatives now give convergence to zero in fixed \(L^1\) since \(\int Z_b^3\le C\). The operator \(d^*G\) on forms, with \(G\) the fixed Hodge Green operator here, maps \(L^1\) to \(L^1\): its adjoint maps \(L^\infty\) to \(L^\infty\) by the order-minus-one estimate in any finite exponent greater than six and Sobolev embedding. Thus the coexact parts converge to zero in \(L^1\).

The powers \(|b|_0^{3/2}\) and \(|b^2|_0^3\) are uniformly integrable by (2) and (15). The same remains true for each of their Hodge summands at the corresponding exponents. In fact truncate the input at a large fixed level. The tail has arbitrarily small \(L^p\) norm, \(p=3/2\) or \(3\), which is preserved up to a fixed factor by boundedness of the projections. The bounded part has bounded \(L^{2p}\) projection. This proves the claimed uniform integrability. Thus the coexact remainders converge to zero in \(L^{3/2}\) and \(L^3\) respectively, and the conjugate pairing still proves (14). The same argument as before gives \(r_\infty=1\) and convergence of \(g\) to \(g_0\) in measure.

### Compactness and the gauge supremum

The measure \(\nu\) and one-form conversion have the properties stated after (14), taking \(P=3\) there; in particular \(1/8+1/3<1/2\). Instead of (4) of [the integral comparison](../integral-gap.md), we only need the following compactness statement and the gauge supremum bound.

If a sequence of smooth sections \(S_1\) has bounded \(L^2(\nu)\) norm and bounded derivative energy in \(g,\mu\), with the uniformly controlled starred metric on its fibers, then
\[
 \int |S_1|^2 \mathscr L(|S_1|^2)^\alpha\,d\nu\le C .
 \tag{21}
\]
In fact \(G=\rho^2(Z+\rho^{-1})^3\le C(Z_b^3+r^{-3})\) satisfies the entropy condition preceding (16) by (4), (13), (15) and \(\int r^{-4}\le C\). Use \(U=|S_1|^2\) in (16). The potential satisfies
\[
 \Delta_g\phi\ge c(Z+\rho^{-1})\mathscr L(U)^\alpha-Z .
\]
The same two integrations by parts, now in \(d\mu\) and against \(U\phi,U\), prove (21) by \(|dU|_g\le 2|S_1||\nabla S_1|_g\) and \(d\nu=(Z+\rho^{-1})d\mu\). Since \(\nu\) is uniformly absolutely continuous, convergence to zero in background measure forces convergence to zero in \(L^2(\nu)\) by truncation in (21). This is exactly the compactness needed for \(B_1/z\) in [the modulated argument](../distortion-threshold.md) and for the tracefree Poincaré contradiction in [the integral comparison](../integral-gap.md).

Finally the relative HYM log trace \(Y=\log(\operatorname{Tr}(h_*^{-1}h)/\operatorname{rk}E)\ge0\) of the comparison with the modulated local branch satisfies \(\Delta_g Y\ge-C Z\), by (20)'s proof in [the two-section calculation](../moment.md). Here \(h_*\) denotes that branch's bundle metric. Put \(D_Y=1+\|Y\|_{2,0}\). Choose \(A_0\) large with \(3A_0^{1/3}>1+C\). Take a smooth cutoff \(\vartheta\) supported on \(Y>B_0D_Y\), equal to one on \(Y\ge2B_0 D_Y\). Uniform integrability of \(Z_b^3\) and Chebyshev's inequality allow \(B_0\) so large that \(\int A_0\vartheta Z_b^3\,dV_0<\operatorname{Vol}_0(X)/2\). Add a constant in \([1/2,1]\) to this density to make its mean one. Its entropy of exponent \(p\) is uniformly bounded. The resulting potential satisfies
\[
 \Delta_g\phi\ge 3 A_0^{1/3} Z-Z\qquad\text{on } Y\ge2 B_0 D_Y ,
\]
since \(Z_b^3=\rho^2 Z^3\). Thus the maximum of \(Y+\phi\) is outside that region. The uniform oscillation bound implies
\[
 \|Y\|_\infty\le C'(1+\|Y\|_{2,0}) .
\]
In particular this is bounded by \(C''(1+\|\log(h_*^{-1}h)\|_{2,\nu})\), as required in the absorption of the gauge logarithm when \(z\to0\). The remaining steps of the modulated comparison are unchanged. This proves the curvature gap under (15).

## Localization of the criterion

Here is a stronger alternative in which a global moment bound can fail. The size of the exceptional region is measured only in the fixed background geometry. Use \(\mathscr L\) as above.

**Theorem.** There are \(c_0>0\), \(r_0\in(0,1)\) depending only on the fixed data with the following property. Fix \(\lambda>3\) and \(K<\infty\). In (15) one can replace the integral over \(X\) by
\[
 \boxed{\quad
 \int_{X\setminus\bigcup_i B_0(x_i,s_i)}
        Z_b^3\mathscr L(Z_b)^\lambda\,dV_0\le K,\qquad
 0<s_i<r_0,\qquad \sum_i s_i^2<c_0 .
 \quad}
 \tag{22}
\]
The balls use the background Riemannian distance. Any finite family is allowed and can depend on the solution. If \(a(1+M)\) is sufficiently small depending only on \(D,\lambda,K\), then every such solution equals the local pair. There is no bound imposed on the inverse trace, its peak, or its integral inside the displayed union. The next proof supplies the extra estimates required there.

The consequence for a hypothetical sequence of additional solutions with \(a(1+M)\to0\) is spatial. For any coverings obeying (22)'s size restriction, the exterior integral must tend to infinity. In particular the loss of control cannot be confined to neighborhoods of finitely many points.

### A comparison potential on the exceptional region

Fix a large \(L>1\) depending only on the data, to be specified by finitely many inequalities below. Choose \(r_0\) small relative to a finite collection of background holomorphic coordinate charts with uniform interior margins and metric comparison. We first enlarge and consolidate the finite family of exceptional balls. Whenever a subfamily satisfies \(\operatorname{dist}_0(x,x_i)+s_i\le r_*\) for a common \(x,r_*\) but \(\sum s_i^2>4r_*^2\) on the subfamily, replace it by the one ball of radius \(2r_*\) about \(x\). This preserves the covering, strictly decreases total squared radius, and decreases the number of balls. Every new radius is below \(r_0\) if \(c_0<r_0^2\). On termination the enlarged family, denoted by the same symbols, satisfies
\[
 \sum_{\operatorname{dist}_0(x,x_i)+s_i\le t'}s_i^2\le\min(c_0,4(t')^2)
\]
for every center and radius. The exterior integral bound continues to hold on the smaller complement.

On \(E=\bigcup_i B_0(x_i,2s_i)\) there is a smooth function \(\Phi\) with
\[
 0\le\Phi\le 1,\qquad
 D_c\Phi\ge-\omega_0\ \text{on }X,\qquad
 D_c\Phi\ge L\omega_0\ \text{on }E .
 \tag{23}
\]
Indeed at each center use a holomorphic coordinate \(z\) centered there and a fixed-size cutoff \(\chi\) supported in the chart, equal to one on a smaller fixed interior ball. The function
\(\chi\log(|z|^2+s_i^2)\)
has uniformly bounded negative complex Hessian, since the cutoff changes only in a fixed annulus. Its complex Hessian is at least \(c s_i^{-2}\omega_0\) on the doubled ball by the eigenvalue \(s_i^2/(|z|^2+s_i^2)^2\) in the radial complex direction. Sum these functions with coefficients \(C(L+1)s_i^2\), with a sufficiently large fixed \(C\), and subtract the minimum. The negative part of the Hessian costs at most \(C'(L+1)\sum_i s_i^2\); the oscillation costs at most
\[
 C'(L+1)\sup_x\sum_i s_i^2
 \left(1+\log^+\frac{1}{\operatorname{dist}_0(x,x_i)+s_i}\right)
 \le C''(L+1)c_0\log(e/c_0).
\]
For the inequality integrate the preceding local sum bound against \(dt'/t'\) from zero to one. This proves (23) for small enough \(c_0(D,L)>0\), with no overlap restriction.

Use a smooth function \(0\le\zeta\le1\) vanishing on the original balls, equal to one on \(X\setminus E\). Thus \(\zeta Z_b^3\) has the entropy bound of (16). We never differentiate \(\zeta\).

We record a consequence of (23) used several times. For \(R'\) any positive constant multiple of \(r\), write
\[
 J_F=\int R' F^2 Z_b\,dV_0,\qquad
 D_F=\int R' |dF|_b^2\,dV_0.
\]
Both use the divergence measure \(R'dV_0\) for \(\Delta_b\). Then
\[
 L\int_E R' F^2 Z_b\,dV_0\le C(J_F+D_F).
 \tag{24}
\]
The constant is dimensional. Integrating \(\Delta_b\Phi\ge-Z_b\) against \(F^2\Phi\) first gives
\(\int R' F^2|d\Phi|_b^2dV_0\le C(J_F+D_F)\).
Test \(\Delta_b\Phi\ge L\mathbf 1_E Z_b-Z_b\) against \(F^2\) and apply Cauchy–Schwarz. This also proves (24) for norms of sections of Hermitian bundles, by using the squared norm in the test and the covariant derivative in \(D_F\).

For later use replace \(G=Z_b^3\) by \(G=\zeta Z_b^3\) in (16). Under the assumption \(\int U\,dV_0\le C_U\), the same argument as (17) gives
\[
 \int_{X\setminus E} R' F^2 Z_b\mathscr L(U)^\alpha\,dV_0
 \le C'(J_F+D_F),\qquad \alpha>0 .
 \tag{25}
\]
Here \(C'\) can depend on \(D,K,\lambda,C_U\). Indeed the lower bound from the normalized auxiliary equation includes \(\zeta^{1/3}\), which equals one on this region. We will choose \(L\) using only the constants in (24) and the differential estimates, independently of these entropy and moment constants.

### A second trace weight and a negative scale

Take a contradiction sequence as in (1), now with (22). Apply the intrinsic estimates (18) with \(d=-7\). Use the notation
\[
 R=R_{-7}=r/A_{-7},\qquad U=R^{-7} k^t.
\]
The statement (18) here includes its normalization and energy bounds only. In particular it precedes all applications of the auxiliary equation. A new estimate is
\[
 \int U Z_b^5\,dV_0\le C .
 \tag{26}
\]
To prove it use the log trace of the identity from \((TX,g)\) to \((TX,g_0)\). The same sign as in [the inverse calculation](../weighted-trace.md) gives
\[
 \Delta_g\log Z\ge-C(Z+a|R_g|^2),
\]
by the nonnegative gauge contraction, the nonnegative torsion Gram endomorphism, and the bounded background curvature. Take
\[
 V=\log(Z_b/R^2)=\log Z+2\log A_{-7},\qquad
 W_-=e^{4V} k^t=R^{-8}Z_b^4 k^t .
\]
For \(q=1/4\),
\[
 \Delta_g(V+q u)\ge q|\mathcal T|^2+q a|F_h|^2-C(Z+a|R_g|^2).
\]
Repeat the proof of (9), using \(W_-\), adding \(t/4\) times the log \(k\) formula and integrating by parts. The two principal squares are \(q E_T+L_-^2/4\), with \(L_-^2=\int W_-|\partial\log W_-|^2d\mu\), and the cross term is at most \(q\sqrt{2 E_T}L_-\). Absorption holds since \(4q^2<2q\). The projection square has coefficient \(t/4\) before Young's inequality. Estimate (10) is unchanged in the new weight. Thus
\[
 \int R|d\sqrt{W_-}|_b^2dV_0\le C\int R W_- Z_b\,dV_0 ,
\]
where the constant depends only on the data and fixed exponents.

Use \(F=\sqrt{W_-}\), \(R'=R\) and \(J_F=\int U Z_b^5 dV_0\). For \(L\) sufficiently large, (24) bounds its contribution on \(E\) by \(J_F/4\). Apply the same auxiliary test outside \(E\) with lower bound \(c\zeta^{1/3} Z_b\mathscr L(Z_b)^\alpha-Z_b\). This uses the density
\(1+\zeta Z_b^3\mathscr L(Z_b)^{3\alpha}\)
with \(p+3\alpha<\lambda\), bounded in \(p\)-entropy by (22) directly. It needs no prior control of \(Z_b\) on \(E\). It follows that the contribution on \(X\setminus E\) where \(Z_b\) exceeds a sufficiently large fixed number \(C_1\) is at most \(J_F/4\). The rest costs at most \(C_1^4\int U Z_b=C_1^4\). This proves (26).

Now the normalization at \(d=-7\) can be used without any weight on the gradients in background volume. Indeed
\[
 \int |dU|_0\,dV_0
 \le \left(\int U T_b\,dV_0\right)^{1/2}
      \left(\int U|d\log U|_b^2dV_0\right)^{1/2}=o(1)
\]
by (2), (18), (26). We have \(\int U\le C\), and it is bounded below by a positive constant by \(1=\int U Z_b\), (26) and Hölder in the measure \(U dV_0\). Hence \(U\) converges in fixed \(L^1\) to a positive constant on a subsequence. In particular \(Z_b\) is bounded in measure by (26), so \(k^t\to1\) in measure and \(R\to R_\infty>0\) in measure.

### A positive power without a global integrability assumption

We will choose a fixed \(D_+\in(7/3,5/2)\) below. Let \(R'=R_{D_+}\) and \(U_+=(R')^{D_+} k^t\). The normalization gives \(\int U_+ Z_b=1\). For \(F^2=U_+/R'\), (18) gives \(D_F=o(1)\), so (24) bounds \(\int_E U_+ Z_b\le1/4\) for large enough \(L\). The bound \(\int U_+\le C\) allows (25) with \(U=U_+\). Thus \(U_+ Z_b\mathbf 1_{X\setminus E}\) is uniformly integrable, by truncating \(U_+\) and using (22). The ratios \(A_{D_+}/A_{-7}\) are bounded above and below. A limit of zero would give \(U_+\to\infty\) in measure since \(R\to R_\infty>0\), contradicting its integral bound. A limit of infinity would give \(U_+\to0\) in measure, contradicting the mass of at least \(3/4\) outside \(E\), since \(Z_b\) is bounded in measure. We therefore have
\[
 \int (R^{-7} Z_b^5+ R^{D_+} Z_b)\,dV_0\le C,\qquad
 \int(|db|_b^2+|d\ell|_b^2)dV_0=o(1).
 \tag{27}
\]
Here the second conclusion again uses (18) for the two powers. Interpolating the two summands in (27) gives
\[
 \int Z_b^{p_0}\,dV_0\le C,\quad
 p_0=1+\frac{4D_+}{D_++7}>2 .
 \tag{28}
\]
In particular \(T_b\) is uniformly integrable. Both the first and second powers of \(R\) paired with \(Z_b\) have bounded integrals by (27).

### Upper trace and identification

The second trace weight now needed is \(W=T_b^s k^t\) from (5) with \(R=r/A_{-7}\). The use of that different constant divisor has no effect on (5). Choose \(\gamma=1/72\) and \(s=149/100\), so that \(5/4<s<3/2\) and \(\sigma=s(1+\gamma)>3/2\). Fix \(D_+\in(7/3,5/2)\) such that \(1/(2\sigma)<(D_+-2)/(D_+-1)\). All these choices are numerical.

Take \(R'=R\), \(F=\sqrt W\) in (24). By (5), for large enough \(L\) at most \(J_F/4\) is contributed by \(E\). The exterior auxiliary equation involving \(\mathscr L(Z_b)\) used for (26) bounds the part on \(X\setminus E\) with large \(Z_b\) by \(J_F/4\). On the remaining part \(W\le C\) by (2), and \(\int R Z_b\le C\). This proves (19). The selective improvement (20) uses only the global bound on \(\int R^2 Z_b\) and \(W\le C Z_b^3\) on a tail. It applies on \(A=\{R\ge Z_b^{9/8}\}\), including any overlap with the exceptional region. This cutoff is distinct from the exterior cutoff. As after (20), \(R^2 T_b\) is uniformly integrable on \(A\) by interpolation with \(R^{D_+}Z_b\), and on its complement by the strict inequality \(s>5/4\) and (19). Thus \(A_{-7}\) is bounded above and below by the harmonic prescription and the positive limit of \(R\); take \(r\to r_\infty>0\) in measure on a further subsequence.

To identify the shape, choose a smooth scalar cutoff \(\xi(R)\) compactly supported in \((0,\infty)\), equal to one near \(R_\infty\), between zero and one everywhere. Consider the separate forms
\[
 b'=\xi b,\qquad C'=\xi b^2 .
\]
On the support of this cutoff we have \(\int Z_b^5dV_0\le C\) by (27), so \(b',C'\) are bounded in \(L^{5/2},L^5\), respectively. The exterior derivative estimates before (14) hold for the two cut forms with right sides replaced by
\[
 C_\xi Z_b^{3/2}(|db|_b+|d\ell|_b)\mathbf 1_{\operatorname{supp}\xi},
 \qquad
 C_\xi Z_b^{1/2}|d\ell|_b\mathbf 1_{\operatorname{supp}\xi}.
\]
Indeed \(d\xi=R\xi'(R)d\ell\), and the derivative factors wedged with \(b,b^2\) have the corresponding intrinsic bounds. These derivatives tend to zero in some fixed \(L^{1+\delta}\) by (27). The Hodge argument of (14), with conjugate integrability available on these cut forms, yields
\[
 \int b'\wedge C'=\int H_0 b'\wedge C'+o(1).
\]
Since \(\xi\to1\) in measure and \(T_b,r^2T_b\) are uniformly integrable, \(H_0 b'\to r_\infty^{-2}\omega_0\). The left hand side tends to \(\int \omega_0^3\). The two trace inequalities now give \(r_\infty=1\) as after (14), since \(\overline{\xi T_b},\overline{\xi Z_b}\) each have lower limit at least three. In particular \(\overline{T_b}\to3\), so \(b\to\omega_0\) and \(g\to g_0\) in measure.

### Compactness with a fixed exceptional region estimate

Here we avoid assuming uniform integrability of \(Z_b^3\) on \(E\), or even a bound on its integral there. We first check that \(\nu\) is uniformly absolutely continuous and one-form gradients have sufficient integrability for fixed Rellich compactness. The first follows as after (14) with \(p_0>2\) in place of \(P\), using (27)–(28). For the second we have
\[
 \int (r^{-1/2} Z_b)^{9/4}\,dV_0\le C .
\]
Indeed interpolate the two summands of (27) with exponent \((D_++9/8)/(D_++7)\) on the negative-power term, and use \(Z_b\ge3\). The resulting exponent \(1+4(D_++9/8)/(D_++7)\) of \(Z_b\) is greater than \(9/4\). Thus the one-form conversion factor \(r^{-1/2}\sqrt{T_b}\) lies in \(L^{9/4}\), giving a fixed derivative bound in \(L^{18/17}\) from the \(L^2(\mu)\) bound.

For the two applications of compactness in [the modulated comparison](../distortion-threshold.md) consider sections satisfying, with constants depending only on the data,
\[
 c_2\le\int |S_1|^2 d\nu,\qquad
 \int |S_1|^2 d\nu+\int|\nabla S_1|_g^2d\mu\le C_2 .
 \tag{29}
\]
For \(B_1/z\) along a sequence with \(y/z\to0\), these constants follow from (9)–(12) of [the two-section calculation](../moment.md). In that derivative estimate the undifferentiated source curvature on the high region costs only \(C\int_V Z\,d\mu\le C z^2\). The lower bound follows from \(|B_1|_0\asymp j\) there and on the low region. These constants are independent of the moment constants. For the tracefree Poincaré contradiction we normalize the first integral to one while the derivative energy tends to zero.

Apply (24) with \(F=|S_1|\), \(R'=r\). Since \(Z d\mu=r Z_b dV_0\) and the intrinsic one-form energy in \(\mu\) is the \(b\)-energy in \(r dV_0\), this gives
\[
 \int_E |S_1|^2 Z d\mu\le C C_2/L .
\]
Fix \(L\) large enough that this is less than \(c_2/2\). For the other part of the measure, (16) with \(G=r^{-3}+\zeta Z_b^3\), \(U=|S_1|^2\), is available by (22), (27) and the scale bounds. The corresponding potential has
\[
 \Delta_g\phi\ge c(\rho^{-1}+\zeta^{1/3} Z)\mathscr L(U)^\alpha-Z .
\]
The two tests used in (21) give a uniform bound on \(\int U\mathscr L(U)^\alpha (dV_0+\mathbf 1_{X\setminus E} Z d\mu)\). If \(S_1\to0\) in measure, truncation and the uniform absolute continuity of \(\nu\) force this portion of the squared norm (without the logarithm) to tend to zero, a contradiction to (29). This suffices to ensure a nonzero subsequential limit in the normalized projection argument, and to prove the tracefree Poincaré inequality. In the latter case any limit would be parallel, hence zero. The convergence in measure of the metrics implies \(z\to0\), as needed at the start of the modulated comparison.

For the gauge supremum use the same \(Y,D_Y\) as after (21). Choose \(L>2+C\) where \(\Delta_g Y\ge-C Z\), and use \(\Phi\) from (23). For the auxiliary potential \(\phi\) use the density \(A_0\zeta\vartheta Z_b^3\) plus a normalizing constant in \([1/2,1]\), with \(3A_0^{1/3}>C+2\). The cutoff \(\vartheta\) in \(Y/D_Y\) can again be chosen by Chebyshev, since \(\zeta Z_b^3\) is uniformly integrable by (22). On the upper level \(Y\ge2 B_0 D_Y\), the function \(Y+\Phi+\phi\) has strictly positive \(\Delta_g\). On \(E\) this uses \(\Delta_g\Phi\ge LZ,\ \Delta_g\phi\ge-Z\). Outside \(E\) it uses \(\Delta_g\Phi\ge-Z,\ \Delta_g\phi\ge(3A_0^{1/3}-1)Z\). The maximum principle gives the required bound \(\|Y\|_\infty\le C'(1+\|Y\|_{2,0})\).

All lower bounds on \(L\) above involve only the fixed data and numerical exponents. We can choose it once, then \(c_0,r_0\) in (23), before using the entropy bound. The [final comparison](../distortion-threshold.md) therefore applies as under (15), proving the theorem under (22).

### Consequence for concentration

For a sequence of extra solutions with \(\epsilon\to0\), fix \(\lambda>3\). Consider the closed set of points at which the integrals in (15) are unbounded along the sequence on every neighborhood. This set cannot be covered by balls of radii below \(r_0\) with sum of \(s_i^2\) below \(c_0\). Otherwise a finite subcover and compactness of the complement give a uniform exterior bound as in (22). In particular its Hausdorff dimension is at least two, since any compact set of smaller dimension admits finite covers of arbitrarily small such sum. This condition on concentration is necessary only. The proof does not exclude concentration along complex curves or establish the unrestricted assertion.

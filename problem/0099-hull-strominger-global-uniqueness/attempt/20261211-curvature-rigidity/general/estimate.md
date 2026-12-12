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

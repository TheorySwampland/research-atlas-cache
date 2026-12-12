# A small-amplitude gap allowing signed coefficients and phases

## Statement

This is a perturbation of the [positive cone theorem](jet-gap.md) on a complex three-torus. Its spectral hypothesis uses directional moments. An entire frequency may have a negative coefficient or a nonreal phase. The tested center need not be stationary. No upper bound on \(a\|R_g\|_{\infty,g}\) occurs.

Use the [column convention](projector.md), \(a=\alpha'>0\), \(H=\sqrt{\det g}\,g^{-1}\). Choose an origin and normalize \(H(0)=I\) by linear holomorphic coordinates. At nonzero frequencies write
\[
 H_p=K_p+iS_p,\qquad K_p=K_p^\dagger,\quad S_p=S_p^\dagger,\qquad
 K_{-p}=K_p,\quad S_{-p}=-S_p.
\]
Here \(p_j=\partial_{\bar z_j}\xi_p\) for the character \(\exp(i\xi_p)\). By balance \(K_pp=S_pp=0\). Define nonnegative scalar weights
\[
 c_p=\operatorname{tr}(K_p)_+,\quad
 n_p=\operatorname{tr}(K_p)_-,\quad
 h_p=n_p+\operatorname{tr}|S_p|,
\]
where positive and negative parts are taken **before** the trace. For any weights \(b_p\) let
\[
 A_b=\sum_{p\ne0} a\,b_p pp^\dagger,\qquad
 A'_b=\sum_{p\ne0} a^2 b_p\, |(I-P)p|^2 pp^\dagger .
\]
The projector in the second formula is \(P=ee^\dagger\), with \(e\) a unit eigenvector for the largest eigenvalue of \(A=A_c-A_n\). Put \(L=\operatorname{tr}A\). In a unitary frame with \(e\) first let
\[
 D_* = 1+a^2\sum_{i=2,3}\|\partial_i\partial_{\bar 1}H(0)\|_{\rm HS}^2 .
\]
Define the positive moments
\[
 m_+=\operatorname{tr}((I-P)A_c),\qquad
 X_+=\operatorname{tr} A'_c,\qquad Y_+=\operatorname{tr}((I-P)A'_c),
\quad
 D_{\rm add}=\min\{L,L^2Y_+/X_+\}
\]
with \(D_{\rm add}=0\) if \(X_+=0\). The symbol \(\nabla_1\) denotes the real derivatives in the first complex coordinate. These quantities are independent of the orthonormal basis of \(e^\perp\).

**Theorem.** There exists a dimensional \(\delta\in(0,1)\) with the following property. If a smooth solution of [#99](../../../problem.md) admits such coordinates and a choice of \(e\) with
\[
 \begin{gathered}
 \|H-I\|_\infty\le\delta,\qquad
 A_h\preceq\delta A_c,\qquad A'_h\preceq\delta A'_c,\\
 a\|\nabla_1 H(0)\|^2\le\delta (D_*+D_{\rm add}),
 \end{gathered}
 \tag{1}
\]
then \(g\) is constant, hence is the reference by the normalization. Here \(\preceq\) is the positive semidefinite matrix order. For even \(H\) the last inequality is automatic. In particular the theorem applies to even coefficients with a uniformly small ratio of negative mass to positive mass in each Fourier coefficient. It allows broader distributions of signs via the two matrix inequalities.

The same rigidity holds with no gradient or fourth-moment condition if \(L\) is bounded by a fixed finite number and \(\delta\) is allowed to depend on that number. The physical amplitude in (1) can be small without a bound on the sum of the unweighted Fourier norms.

There is also a version of (1) with no gradient condition or bound on \(L\). With the first line of (1) imposed, a nonconstant solution must have \(m_+,X_+>0\) and satisfy
\[
 \boxed{\qquad
 \frac{(\operatorname{tr}A_c)Y_+}{m_+X_+}
 \le C \|H-I\|_\infty .
 \qquad}
 \tag{A}
\]
In particular a uniform positive lower bound on this ratio gives small-amplitude rigidity. This applies whenever the frequencies of the positive parts lie in an annulus \(R\le |p|\le K R\) of bounded ratio, allowing \(R\) to vary. Indeed for \(s=1-|e^\dagger p|^2/|p|^2\) and \(\mu_+=\sum a|p|^2 c_p\delta_p\), we have
\[
 Y_+\ge aR^2\int s^2\,d\mu_+\ge aR^2 m_+^2/\operatorname{tr}A_c,\qquad
 X_+\le aK^2R^2 m_+ .
\]
Thus the ratio in (A) is at least \(K^{-2}\).

## Proof strategy and notation

Assume a sequence of nonconstant solutions satisfies (1) with \(\delta\downarrow0\). Write \(b=\|H-I\|_\infty\). All constants in estimates are independent of the lattice. We use the notation of [the positive cone proof](jet-gap.md), abbreviated below as J, with J(5), for example, denoting its formula (5).

Use the real signed sum of positive marked measures \(d\mu=d\mu_+-d\mu_-\). The two terms have masses \(a|p|^2 c_p\) and \(a|p|^2 n_p\) at \(p\), with marks \((K_p)_+/c_p\) and \((K_p)_-/n_p\), respectively. Omit zero terms. Thus each mark \(J_p\) is positive of trace one and annihilates \(u=p/|p|\). Use J(3) for \(T,A,\Sigma\), with signed integration, and use the same priming convention \(d\mu'=a|p|^2s\,d\mu\), \(s=1-|e^\dagger u|^2\). Write
\[
 m=\int s\,d\mu,\qquad X=\int d\mu',\qquad Y=\int s\,d\mu'.
\]
The plus and minus subscripts on these quantities signify the corresponding positive measures. Use subscript \(h\) for the scalar error measure \(a|p|^2 h_p\) including the odd part.

The two matrix bounds in (1), traced against \(I\) and \(I-P\), give
\[
 \begin{aligned}
 L_h&\le\delta L_+,& m_h&\le\delta m_+,\\
 X_h&\le\delta X_+,& Y_h&\le\delta Y_+.
 \end{aligned}
 \tag{2}
\]
In particular \(L,m,X,Y\) are nonnegative and each differs from its plus version by at most a factor \(1+O(\delta)\) in either direction. Also \(A\) and \(A'=A'_c-A'_n\) are positive semidefinite. We have \(L>0\), since otherwise \(L_+=0\) and every nonconstant coefficient vanishes.

## Bounded second moment

Suppose \(L\) stays bounded along a subsequence. This part uses only \(b\to0\) and \(L_h/L_+\to0\). Set \(B=H-I\), and use derivatives scaled by \(\sqrt a\). The sum of the norms of the second-derivative coefficients of \(B\) is \(O(L_+)\), so the same bound holds in the supremum norm. For a first derivative the supremum bound is \(O(\sqrt{bL_+})\), by Taylor expansion along a real line on the universal cover with step \(\sqrt{b/L_+}\) in scaled units. Expanding the equation as in [the Fourier argument](spectrum.md), now using the physical supremum norm for the remainders, yields
\[
 \|\widehat{M-\mathcal Q(M)}\|_\infty
       \le C b\,(L_++L_+^2),\qquad
 M=\sum_{p\ne0}a|p|^2 H_p\,\delta_p.
\]
The hat means the Fourier transform of a measure, with sign and real dual coordinates chosen so its values are the physical character sums. Indeed the nonlinear left-hand side involves two derivatives of \(\operatorname{adj}B\), costing \(O(bL_+)\), and the curvature remainder costs \(O(bL_+)\) as well. The fixed bilinear kernel \(\mathcal Q\) is that of the [measure lemma](measure.md). Replacing \(M\) by \(M_+=\sum a|p|^2(K_p)_+\delta_p\) changes it by at most \(L_h\) in total variation. The kernel is bounded, so
\[
 \|\widehat{M_+-\mathcal Q(M_+)}\|_\infty=o(L_+).
 \tag{3}
\]

For clarity, the compactness argument in that lemma still applies to (3). Evaluation at zero gives \(L_+\ge1/2-o(1)\). Dilate frequencies so the open unit ball has trace mass at most \(1/4\) and the closed ball at least \(1/4\). This preserves (3) by the degree-zero kernel. The defects converge to zero against every smooth compactly supported test function, by bounding with the \(L^1\) norm of its inverse Fourier transform. Their total variations are uniformly bounded, so the convergence holds for all continuous compactly supported tests. Extract a vague limit of the \(M_+\) on all of \(\mathbb C^3\). Its trace has mass at least \(1/4\) in the closed unit ball and an atom of size \(d_0\le1/4\) at zero.

Use a smooth cutoff equal to one on the ball of radius \(t\) and zero outside the ball of radius \(2t\), with values between zero and one. At output radius at most \(2t\), if either input has length \(>2Kt\), the kernel has trace at most \(K^{-2}\) by the wedge estimate in the measure lemma. The other part of the convolution has mass at most twice the squared mass in the closed ball of radius \(2Kt\). Taking the limit along the sequence, then \(t\downarrow0\), gives \(d_0\le 2d_0^2+C/K^2\). Here the closed ball upper bound follows from vague convergence, and all cutoffs are fixed before passing to the limit. Send \(K\to\infty\) to obtain \(d_0=0\). Compact annuli now suffice for passage to the quadratic limit by the same wedge estimate at infinity and the absence of mass at zero. The resulting nonzero measure solves the forbidden equation in the measure lemma. This excludes the bounded case.

## Angular and fourth moments

Henceforth \(L\to\infty\). First we show
\[
 m\asymp1,\qquad Y\longrightarrow\infty .
 \tag{4}
\]

At the chosen origin compare \(H\) with the identity. Use J(5) for \(\mathcal D\) and define the tensor field
\[
 \mathcal T(x)=\sum_{p\ne0} a|p|^2 P_u\otimes H_p\,e^{i\xi_p(x)} .
\]
Pairing opposite frequencies gives a real tensor of Hermitian matrices. Let \(\mathcal S(x)\) be its partial trace in the first factor. In particular \(\mathcal T(0)=T,\ \mathcal S(0)=\Sigma\). The Fourier identities for the linear metric term and the product of the two linear curvatures give
\[
 \mathcal S(x)=\mathcal D(\mathcal T(x),\mathcal T(x))+\mathcal E(x).
 \tag{5}
\]
The error comprises the nonlinear metric term and curvature-square remainder of the anomaly equation, with the sign as in J(6). We give all error bounds below in the scaled derivatives \(\sqrt a\,\partial\).

At zero a second derivative with indices \(i,j\) is \(O(l_i l_j)\), where \(l_1=\sqrt L,\ l_2=l_3=\sqrt m\). Indeed (2) gives the corresponding absolute Fourier moments, and Cauchy–Schwarz bounds mixed derivatives, allowing any conjugations. This bound holds everywhere. The line estimate of the preceding section gives first derivatives \(O(\sqrt b\, l_i)\). If \(m=0\), the transverse derivatives vanish by the same estimates. At zero \(B=0\), so in the curvature the nonlinear terms come from products of first derivatives and are \(O(b\,l_i l_j)\) at indices \(i,\bar j\). In a wedge at most one holomorphic and one antiholomorphic index are equal to 1. As \(m\le L\), the curvature-square error is \(O(b L m)\). Two derivatives of \(\operatorname{adj}B\) at zero cost \(O(bL)\). Thus
\[
 \|\mathcal E(0)\|\le C b L(1+m).
\]

The trace of \(\mathcal D(T,T)\) is bounded above and below by positive constants times \(Lm\) for small \(\delta\). The term with two positive measures has upper bound controlled by \(L_+^2-\operatorname{tr}(A_c^2)\le2L_+m_+\) as in J(7). For the lower bound, \(A_c\succeq A\succeq0\) implies
\[
 L_+^2-\operatorname{tr}(A_c^2)
 \ \ge\ L^2-\operatorname{tr}(A^2)
 \ \ge\ 2(L-m)m \ \ge\ (2/3)L m .
\]
The first inequality follows either by ordered eigenvalues or by taking the derivative of \((\operatorname{tr}A)^2-\operatorname{tr}(A^2)\) along a positive ray. Terms containing a negative measure cost \(O(\delta Lm)\) by (2) and
\[
 1-|u^\dagger v|^2\le 2(s(u)+s(v)),
 \tag{6}
\]
the triangle inequality for rank-one projectors followed by squaring. Taking the trace in (5) at zero proves \(m\asymp1\).

To bound \(Y\) from below, average \(H\) over translations with a Gaussian in \(e^\perp\) whose multiplier is \(e^{-ta|(I-P)p|^2}\). This is a positive average even when that subspace is irrational relative to the lattice. The trace of \(H(0)\) minus that average at zero has absolute value at most \(3b\), and the odd Fourier terms cancel. Using \(r-r^2/2\le1-e^{-r}\le r\) for \(r\ge0\) gives
\[
 3b\ge t m-t^2Y_+/2 .
\]
Here \(Y_+>0\) since \(m>0\). Taking \(t=m/Y_+\) proves (4) by (2).

## Removing the large longitudinal Hessian from the error

Set \(\mathcal R=\mathcal T-P\otimes\mathcal S\) and denote the scaled first derivatives of \(B\) with complex index \(i\) by \(V_i\), allowing both conjugations. The dependence of \(\mathcal E\) on the longitudinal Hessian has the form
\[
 \mathcal E=\mathcal C\,\mathcal S+\mathcal F .
\]
Here \(\mathcal C\) acts linearly on Hermitian matrices. It depends smoothly only on \(B\), the \(V_i\) with \(i=2,3\), and the transverse block of \(\mathcal R\). The remaining term \(\mathcal F\) depends on \(B,V,\mathcal R\) without \(\mathcal S\).

For explicit bookkeeping, the scaled Chern curvature coefficient at \(i,\bar k\) has the form
\[
 {\cal A}_B(\mathcal T_{ki})+\mathcal J_B(V_i,V_k)
\]
with \({\cal A}_B\) linear and \(\mathcal J_B\) bilinear, both smoothly depending on \(B\). This follows by differentiating \(g=\operatorname{adj}(I+B)\), using \(\mathcal T_{ki}=-a\partial_i\partial_{\bar k}B\), and applying \(\bar\partial(g^{-1}\partial g)\). The left side of anomaly is also formed from the original two derivatives of \(g\), followed by taking exterior products with the constant frame forms. Define its nonlinear part by subtracting the linear term at \(B=V=0\) before using balance to identify that term with \(\mathcal S\). Likewise subtract the product of the linear curvatures on the right. This expresses the error as a polynomial in \(V,\mathcal T\) with smooth coefficients in \(B\) which vanishes at \(B=V=0\) for every input tensor \(\mathcal T\).

To obtain \(\mathcal F\) substitute \(\mathcal R\) for \(\mathcal T\) in this error polynomial. The difference is linear in \(\mathcal S\) because two terms with first factor \(P\) both have only the \(1,\bar1\) base legs and wedge to zero. Every curvature factor paired with a term from \(P\otimes\mathcal S\) uses transverse indices exclusively. Thus the coefficients of \(\mathcal C\) are sums of terms of the forms
\[
 O(|B|),\qquad O(|B|)\mathcal R_{ik},\qquad
 O(1)V_i V_k,\qquad i,k=2,3 ,
\]
where all \(O\)-coefficients are smooth functions of \(B\), and \(O(|B|)\) denotes one vanishing at \(B=0\). In particular \(\mathcal C_0=\mathcal C(0)=O(b)\) by the bound for first derivatives in the preceding section.

## Pairing and comparison scale

Retain the definitions of \(\mathcal B,K_0,R,R'\) in J(10)–(13), using the signed integrals, so \(R=\mathcal R(0)\). Use the modified operator \(\widetilde{\mathcal B}=\mathcal B+\mathcal C_0\). Choose \(\widetilde{\mathcal B}^{*}W=\gamma W\), with
\[
 W=I+\rho,\qquad \operatorname{tr}\rho=1,\qquad \rho\succeq-O(\delta)I .
 \tag{7}
\]
For existence, use the fixed point construction in J(10) on \(\rho\succeq-I/10\) of trace one, replacing the operator by \(\widetilde{\mathcal B}\). In the formula for \(\mathcal B^*W\), the part integrated over \(d\mu_+\) has normalizing mass \(\int\operatorname{tr}(WQ(e,u))\,d\mu_+\asymp m_+\), and the negative part has mass \(O(m_-)\). The added operator has norm \(O(b)=O(\delta)\). Normalization therefore gives the stated bound and maps the chosen compact convex set into itself. The operators are uniformly bounded, and every subsequential limit satisfies J(10) for the corresponding limit of \(K_0\).

Use \(\mathcal D_W,\langle\cdot,\cdot\rangle_W,\alpha,\beta,d\) as in J(11)–(13). The inner product on remainders of zero trace in the first factor is still uniformly positive definite by J(11) and (7). The quantities \(\alpha/L,\beta/X\) are between \(1-o(1)\) and \(2+o(1)\), by (2) and (7). Also
\[
 d\asymp D_*,\qquad 1\lesssim d\lesssim L,\qquad
 \|R'\|_W^2\lesssim XY.
 \tag{8}
\]
Indeed the cross blocks of \(R\) in its first factor are \(T_{1i}=-a\partial_i\partial_{\bar 1}H(0)\) for \(i=2,3\), and their adjoints. The other blocks are \(O(m_++m_-)=O(1)\), and the partial trace in the second factor is \(A-LP\), whose transverse block has trace \(m\asymp1\). The remaining bounds follow from the absolute moment estimates by Cauchy–Schwarz as in J(13).

Write
\[
 \mathfrak K=LY+dX/L,\qquad d_*=d+D_{\rm add}.
\]
By (2) and (8), \(d_*\lesssim L\), \(d_*X/L\lesssim\mathfrak K\), and \(d_*\asymp D_*+D_{\rm add}\). Also \(L=o(\mathfrak K)\) by (4). We will compare the errors with this quantity. The ratio \(d/L\) has a convergent subsequence.

## Error at three successive orders

Use the four real directions transverse to \(e\), and denote by \(D_j\) the corresponding derivatives scaled by \(\sqrt a/2\). Thus \(\mathcal L_\perp=-\sum_jD_j^2\) as in J(8), and \(\mathcal L_\perp\mathcal T(0)=T'\). Set \(\mathcal C_j=D_j\mathcal C(0)\), \(\mathcal F_j=D_j\mathcal F(0)\). We claim
\[
 \begin{gathered}
 \|\mathcal F(0)\|=o(d_*),\qquad
 \|\mathcal F_j\|=o(\sqrt{d_*\mathfrak K}),\qquad
 \|\mathcal L_\perp\mathcal F(0)\|=o(\mathfrak K),\\
 \|\mathcal C_j\|=o(1),\qquad
 \|\mathcal L_\perp\mathcal C(0)\|=o(Y).
 \end{gathered}
 \tag{9}
\]

In the following bounds set \(l_1=\sqrt{d_*},\ l_2=l_3=1,\ \kappa=\sqrt{\mathfrak K/d_*}\). We have \(\sqrt Y\lesssim\kappa,\ \kappa\to\infty\). For \(q=0,1,2\), at zero and for \(D^q\) any \(q\) scaled transverse derivatives, the needed estimates are
\[
 D^q B=o(\kappa^q),\qquad
 D^q V_i=o(l_i\kappa^q),\qquad
 D^q\mathcal R_{ik}=O(l_i l_k\kappa^q).
\]

Here are the checks. For \(B\) use \(B(0)=0\) and the transverse bounds \(O(\sqrt b),O(1)\) at the next two orders. For \(V_i\) the zeroth bound follows from (1), (8) in direction 1 and the transverse bounds otherwise. One further derivative costs \(O(\sqrt L)\) in direction 1 and \(O(1)\) otherwise, sufficient since \(L=o(\mathfrak K)\). With two extra transverse derivatives only the odd parts \(S_p\) survive at zero. Cauchy–Schwarz between the second moment in direction \(i\) and the transverse fourth moment costs \(O(\delta\sqrt{LY})\) for \(i=1\) and \(O(\delta\sqrt Y)\) otherwise, by (2).

For \(\mathcal R\) at order zero use (8). Its \(11\) block is minus the sum of its transverse diagonal blocks. With one further derivative only \(S_p\) occurs, giving \(O(\delta\sqrt Y)\) in the transverse block and \(O(\delta\sqrt{LY})\) in the cross blocks, as for the third derivatives just estimated. With two further derivatives, use sums of absolute Fourier norms, giving \(O(Y)\) in the transverse block and \(O(\sqrt{XY})\) in the cross blocks. The latter follows by Cauchy–Schwarz with the extra weight \(a|(I-P)p|^2\) and suffices since \(\sqrt{XY}\lesssim\mathfrak K/\sqrt{d_*}\).

In \(\mathcal F\) each term contains a coefficient vanishing at \(B=0\) or a first derivative \(V_i\). Such a factor contributes a little-oh estimate even when differentiated, on the scales just given. The indices of the original curvature pair contribute a product of the \(l_i\) of size \(O(d_*)\), because at most one holomorphic and one antiholomorphic leg can be longitudinal. The same bound holds for the two indices of the metric term. Thus \(D^q\mathcal F(0)=o(d_*\kappa^q)\), as claimed. For the last two bounds in (9), use the explicit forms of \(\mathcal C\). The coefficient of the transverse second derivative of \(\mathcal R_{ik}\) vanishes at \(B=0\), and the remaining terms give \(O(\sqrt b)\) for its first derivative and \(O(1+\sqrt b\,\delta\sqrt Y)\) for its second derivative. This proves (9).

## Controlling the odd part

Put \(U=D_j\mathcal T(0)\) for one transverse direction, \(S\) its partial trace in the first factor, and \(R_U=U-P\otimes S\). The oddness estimate behind (9) gives
\[
 \|S\|\lesssim\delta\sqrt{LX},\qquad
 \|R_U\|\lesssim\delta\sqrt{LY},\qquad
 \|\mathcal D(P\otimes Z,U)\|\lesssim\delta\sqrt{Y}\,\|Z\|.
 \tag{10}
\]
Indeed \(U\) uses only the odd parts with one multiplier of absolute value at most \(r_p=\sqrt a |(I-P)p|\). The bounds use respectively the integrals of \(r_p,\sqrt s\,r_p,s\,r_p\) against the error measure of weights \(a|p|^2h_p\). These are bounded by \(\sqrt{L_h X_h},\sqrt{L_h Y_h},\sqrt{m_h Y_h}\).

Apply a first derivative and, separately, the negative transverse Laplacian to (5) at zero. This gives
\[
 \begin{aligned}
 2\mathcal D(T,U)+\mathcal C_0 S-S&=-\mathcal C_j\Sigma-\mathcal F_j,\\
 2\mathcal D(T,T')+\mathcal C_0\Sigma'-\Sigma'
    &=2\sum_j\big(\mathcal D(U_j,U_j)+\mathcal C_j S_j\big)\\
    &\quad-(\mathcal L_\perp\mathcal C)(0)\Sigma-\mathcal L_\perp\mathcal F(0),
 \end{aligned}
 \tag{11}
\]
where \(U_j=D_j\mathcal T(0)\) and \(S_j\) is its partial trace. The factor two and the sign on the sum come from \(-\sum_jD_j^2\). The last line is \(o(\mathfrak K)\) by (9). A direct estimate from (10) gives
\[
 \|\mathcal D(U,U)\|\lesssim
       \delta^2(\sqrt{LXY}+LY),\qquad
 \|\mathcal C_j S\|\lesssim\delta\sqrt{LX}.
 \tag{12}
\]
In particular when \(d/L\) tends to a positive number these terms are \(o(\mathfrak K)\), since \(Y\to\infty\). In the other case we prove the one-sided bound
\[
 \mathcal D_W(U,U)+\operatorname{tr}(W\mathcal C_j S)
     \le o(\mathfrak K).
 \tag{13}
\]
The notation means an upper bound by a nonnegative \(o(\mathfrak K)\) quantity.

Suppose \(d/L\to0\). From (5) at the origin,
\[
 \Sigma=\widetilde{\mathcal B}(\Sigma)+\mathcal D(R,R)+\mathcal F(0),\qquad
 (\gamma-1)\alpha=d-\operatorname{tr}(W\mathcal F(0)).
 \tag{14}
\]
So the limit of \(\Sigma/L\) along any convergent subsequence is a positive trace-one fixed point of the corresponding operator limit. As shown after J(15), it is unique. In fact there is a uniform estimate
\[
 \|Z\|\lesssim\|(I-\widetilde{\mathcal B})Z\|
 \quad\text{for Hermitian } Z\text{ with }\operatorname{tr}(WZ)=0.
 \tag{15}
\]
Otherwise a subsequence would give a nonzero Hermitian fixed point \(Z_0\) of the limit with zero limiting \(W\)-trace. By the limiting version of J(10), the image of the operator is supported on the range of \(K_{0,\infty}\), and the positive trace-one fixed point is strictly positive on that range. Adding a sufficiently small real multiple of \(Z_0\) therefore produces another positive fixed point. Normalizing by its trace and using uniqueness forces \(Z_0\) to be proportional to the original fixed point, contradicting its zero \(W\)-trace.

Let \(c=\operatorname{tr}(WS)/\alpha\), so \(|c|\lesssim\delta\sqrt{X/L}\). By (11), (14), (15),
\[
 \begin{aligned}
 \|S-c\Sigma\| &\lesssim
  \|\mathcal C_j\Sigma\|+\|\mathcal F_j\|
        +\|\mathcal D(P\otimes\Sigma,U)\|
       +\|R\|\,\|R_U\|+|c|d_*\\
   &=o(\sqrt{L\mathfrak K}).
 \end{aligned}
 \tag{16}
\]
Indeed the five terms are bounded by \(o(L)\), \(o(\sqrt{d_*\mathfrak K})\), \(O(\delta L\sqrt Y)\), \(O(\delta\sqrt{dLY})\), \(O(\delta d_*\sqrt{X/L})\), respectively.

To handle the potentially large terms in (12), use the exact square completion
\[
 \begin{aligned}
 \mathcal D_W(U,U)+\operatorname{tr}(W\mathcal C_j S)
       ={}&-\|R_U-cR\|_W^2+
  2\mathcal D_W(P\otimes(S-c\Sigma),U)\\
  &+\operatorname{tr}\big(W\mathcal C_j(S-c\Sigma)\big)\\
  &-c\operatorname{tr}(W\mathcal F_j)
       +c^2\operatorname{tr}(W\mathcal F(0)).
 \end{aligned}
 \tag{17}
\]
In fact the first line of (11), paired with \(W\), yields
\[
 2\mathcal D_W(P\otimes\Sigma,U)
 =-(\gamma-1)c\alpha+2\langle R,R_U\rangle_W
         -\operatorname{tr}\big(W(\mathcal C_j\Sigma+\mathcal F_j)\big).
\]
Multiply by \(c\) and use (14) to obtain (17). This explains why a potentially large term involving \(\mathcal C_j S\) can be retained. The terms with \(S-c\Sigma\) are \(o(\mathfrak K)\) by (9), (10), (16) and \(1+\sqrt Y\lesssim\sqrt{\mathfrak K/L}\). The last two terms have this bound by (9) and \(|c|\lesssim\delta\sqrt{\mathfrak K/d_*}\). The first term is nonpositive. This proves (13).

## Final contradiction

Define \(G=\operatorname{tr}[W(2\mathcal D(T,T')+\mathcal C_0\Sigma'-\Sigma')]\). By (9), (11)–(13), \(G\le o(\mathfrak K)\). The analogue of J(13) is
\[
 G=(\beta/\alpha)d+o(\mathfrak K)+
       2\mathcal D_W(P\otimes\Sigma,T')-2\langle R,R'\rangle_W ,
 \tag{18}
\]
by (14), since the term with \(\mathcal F(0)\) costs \(o(d_*X/L)=o(\mathfrak K)\). The term with \(\mathcal D_W\) is at least \((2-o(1))LY\) because the positive part uses \(W\succeq(1-o(1))I\) and \(f(J,K)\ge1\), and terms with a negative measure are \(O(\delta LY)\) by (2). Thus
\[
 \mathfrak K\lesssim\sqrt{dXY},\qquad
 dX/L\asymp LY,\qquad \mathfrak K\asymp LY .
 \tag{19}
\]
The second conclusion follows from the first because \(dXY=(dX/L)(LY)\).

### Case \(d/L\to0\)

We have \(LY/X\to0\) by (19). Hence (11), (12) and (9) imply
\(\|2\mathcal D(T,T')-\Sigma'\|=o(X)\), since \(\sqrt{LXY}/X=\sqrt{LY/X}\), \(\sqrt{L/X}\to0\) and \(\mathcal C_0=o(1)\). By the expansion after J(15), with the bounds on \(R,R'\) in (8), we get
\(\|\Sigma'-\mathcal B(\Sigma')\|=o(X)\). Both \(\Sigma/L\) and \(\Sigma'/X\) have trace one, and their negative parts tend to zero by (2). Uniqueness of the limiting positive trace-one fixed point gives
\(\|\Sigma-(\alpha/\beta)\Sigma'\|=o(L)\).

Consequently the square completion J(16), with the additional \(o(\mathfrak K)=o(LY)\) error from (18), gives
\[
 \frac\beta\alpha
 \left\|R-\frac\alpha\beta R'\right\|_W^2
 +\frac\alpha\beta\mathcal D_W(T',T')\le o(LY).
 \tag{20}
\]
For the second term,
\[
 \mathcal D_W(T',T')\ge X^2-\operatorname{tr}((A')^2)-o(XY).
\]
Indeed the term with two positive measures is at least
\((1-o(1))(X_+^2-\operatorname{tr}(A_c'^2))\), its trace comparison error is \(o(XY)\) by (6), and terms with a minus sign are \(O(\delta XY)\). The same estimate (6) compares the two scalar trace differences. Writing \(z\) for the transverse cross block of \(A'\) as in J(16), positivity of \(A'\) gives \(X^2-\operatorname{tr}((A')^2)\ge2((X-Y)Y-|z|^2)\ge0\). Thus (20) forces \(|z|^2/(XY)\to1\). The partial trace in the second factor of \(R\) has zero cross block, since we used a principal eigenvector of the signed \(A\). The first term of (20) is therefore at least a positive constant times \((\alpha/\beta)|z|^2\), a contradiction.

### Case \(d/L\) bounded away from zero

Here the large correlation argument J(17)–(19) applies with errors tending to zero relative to \(\mathfrak K\). We give the details of the sign replacements. Diagonalize the transverse block of \(W\), write \(\widehat w_2=W_{33},\ \widehat w_3=W_{22}\), and let
\[
 Z_i=T_{1i},\quad Z_i'=T'_{1i},\quad
 d_0=\sum_{i=2,3}\widehat w_i\|Z_i\|_{\rm HS}^2,\qquad
 Y_0=\int \sum_{i=2,3}\widehat w_i |u_i|^2\,d\mu' .
\]
The signed \(A,A'\) give \(\operatorname{tr}Z_i=0,\ Y_0\asymp Y\). The first two identities in J(17) hold unchanged, since all bounds on discarded blocks are valid using absolute measures by (2). The last bound there becomes
\(\mathcal D_W(P\otimes\Sigma,T')\ge(1-o(1)) L Y_0\). This follows by dropping the \(O(\delta LY)\) terms involving negative measures.

The marks of either sign annihilate \(u\), so \(Z_i\) is within \(O(m_++m_-)=O(1)\) of the traceless transverse subspace. The two-dimensional compression bound in J(18) gives
\[
 \left|\sum_i\widehat w_i\operatorname{tr}(Z_i^\dagger Z_i')\right|
 \le (1+O(\delta))\sqrt{d_0 X Y_0/2}+O(\sqrt{XY})
\]
by integration against the absolute second measure. Also \(d_0\asymp L\) by J(17). A subsequential limit of \(\Sigma/L\) cannot be a rank-one projection \(S_0\), since then
\[
 \int \|J_p-S_0\|_{\rm HS}^2\,d(\mu_++\mu_-)
 \le 2L_+-2\operatorname{tr}(S_0\Sigma_+)+O(L_-)=o(L).
\]
Subtracting \(S_0\) under the signed integral for \(Z_i\) leaves it unchanged by \(\operatorname{tr}Z_i=0\), and Cauchy–Schwarz would give \(d_0=o(L)\). Thus after convergence of \(W,\Sigma/L\), (7) gives \(\lim\alpha/L<2\). With \(r^2=d_0 X/L,\ t^2=LY_0\) and \(r,t\ge0\), substitution in (18) now yields
\[
 G\ge 2\left[\frac{\beta/X}{\alpha/L}\,r^2+t^2-\sqrt2\,rt\right]
          -o(r^2+t^2).
\]
Here \(\beta/X\ge1-o(1)\). The bracket is bounded below by a positive constant times \(r^2+t^2\asymp\mathfrak K\) on this subsequence, contradicting \(G\le o(\mathfrak K)\). This completes the proof.

## The version without a gradient condition

To check (A), first observe that \(m\asymp1\) in (4) used only small amplitude and second-moment errors, without the gradient assumption. The inequalities proving it hold uniformly once the small constants are fixed. Hence \(m_+>0,\ X_+>0\) for every nonconstant solution under the first line of (1). If the solution is nonconstant, it must violate the second line of (1). But the line estimate applied in the first direction gives
\[
 a\|\nabla_1H(0)\|^2\le C_0 bL .
\]
Keep the positive constant in the gradient bound fixed and, if needed, decrease the allowed amplitude and spectral errors. We obtain
\[
 D_*+\min\{L,L^2 Y_+/X_+\}\le C_1 b L.
\]
For \(b<1/C_1\) this implies \(LY_+/X_+\le C_1 b\), giving (A) by (2), (4). This argument also shows that the longitudinal gradient condition in (1) may be replaced by (A) failing.

## Scope of the perturbation

If all nonzero coefficients are positive semidefinite then \(h_p=0\), and (1) reduces to small amplitude in the coordinates \(H(0)=I\). With general phases the longitudinal gradient term of (1) enters (9), specifically in controlling \(\mathcal F(0)\) relative to \(d_*\). The transverse gradient has no separate smallness requirement. Uniformly small relative errors in second and fourth directional moments alone have not been used to infer that control.

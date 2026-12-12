# Separation of the longitudinal and transverse spectra

## Result

This is a necessary condition for hypothetical nonconstant smooth torus solutions of [#99](../../../problem.md) with small amplitude and almost positive Fourier coefficients. We use only **second moments** of the spectral errors. There is no condition on the gradient at the chosen origin, stationarity, fourth moments, the lattice or the curvature.

Use the [column convention](projector.md) and coordinates normalized by \(H(0)=I\), \(H=\sqrt{\det g}\,g^{-1}\). Put \(a=\alpha'>0\). At nonzero frequencies write
\[
 H_p=K_p+iS_p,\qquad K_p=K_p^\dagger,\quad S_p=S_p^\dagger,\qquad
 C_p=(K_p)_+,\quad c_p=\operatorname{tr}C_p,\quad
 h_p=\operatorname{tr}\big((K_p)_-+|S_p|\big),
\]
where \(p_j=\partial_{\bar z_j}\xi_p\) for the real character phase \(\xi_p\). All \(C_p\) are positive semidefinite and \(C_{-p}=C_p\). They annihilate \(p\) by balance. In particular the positive and negative spectral parts here are matrix parts. Let
\[
 A_c=\sum a\,c_p pp^\dagger,\qquad
 L=\operatorname{tr}A_c,\qquad
 P=ee^\dagger,\qquad m=\operatorname{tr}((I-P)A_c)
\]
for a principal unit eigenvector \(e\) of the **positive** moment \(A_c\). The choice of \(e,L,m\) in this note uses only \(C_p\). It can differ from the signed conventions of [the perturbation theorem](signed-gap.md).

Consider a sequence of nonconstant solutions with
\[
 \|H-I\|_\infty\to0,\qquad
 \sum a|p|^2h_p\le\varepsilon L,\qquad
 \sum a|(I-P)p|^2h_p\le\varepsilon m,\qquad
 \varepsilon\to0.
 \tag{1}
\]
In particular \(A_h\preceq\varepsilon A_c\) suffices for the two error conditions. We prove that \(L\to\infty\), \(m\asymp1\), and the measures
\[
 \nu=\sum\frac{a}{L}|e^\dagger p|^2 c_p\,\delta_p,\qquad
 \tau=\sum a|(I-P)p|^2 c_p\,\delta_p
 \tag{2}
\]
must satisfy the following separation property. Their masses are \(1-m/L\) and \(m\), respectively.

**Theorem.** For arbitrary real linear maps \(F_j:\mathbb C^3\to\mathbb R^k\) of fixed target dimension, arbitrary centers \(y_j\) and radii \(R_j>0\), if
\[
 \liminf_j\nu_j\{p:|F_jp-y_j|\le R_j\}>0,
\]
then for every \(\eta>0\),
\[
 \tau_j\{p:|F_jp|\ge\eta R_j\}\ \longrightarrow\ 0 .
 \tag{3}
\]
We also have
\[
 \sum_{p\ne0}\sqrt{\nu_j(\{p\})\,\tau_j(\{p\})}\ \longrightarrow\ 0 .
 \tag{4}
\]

For example (3) with \(F_j=I\) excludes positive parts supported on a single annulus of fixed ratio, even with arbitrary variation of its absolute frequency scale. Another consequence of (3)–(4) is
\[
 \sup_{\ell\text{ complex line through }0}\ \nu_j(\ell)\longrightarrow0.
 \tag{5}
\]
Thus a bounded number of complex one-dimensional frequency directions cannot carry a fixed fraction of the dominant second moment.

The [positive cone theorem](jet-gap.md) already excludes every nonconstant small-amplitude solution in the exactly positive cone. The point here is to handle errors with no derivative control beyond (1).

## Second-moment reduction

We generally suppress \(j\). Write each frequency as \(p=(p_1,z)\) in a unitary basis with \(e\) first. Let \(E=e^\perp\cong\mathbb C^2\). The case \(L=0\) is impossible by (1) and nonconstancy. In the bounded-\(L\) case, the argument of [the bounded second moment section](signed-gap.md#bounded-second-moment) uses only (1), and gives a contradiction. Hence \(L\to\infty\). We recall the estimates we will need, using only the positive moments.

Define the physical tensor field
\[
 T(x)=\sum_{p\ne0}a\,pp^\dagger\otimes C_p\, e^{i\xi_p(x)} ,
\]
and use the symmetric bilinear map \(\mathcal D\) of [formula (5) of the positive cone proof](jet-gap.md#coordinates-and-moments). Its second-factor inner product is
\(f(J,K)=\operatorname{tr}J\operatorname{tr}K+\operatorname{tr}(JK)\).
We have
\[
 \|\operatorname{Tr}_1 T(x)-\mathcal D(T(x),T(x))\|
       =o(L(1+m))
 \tag{6}
\]
uniformly on the universal cover. Here \(\operatorname{Tr}_1\) denotes partial trace in the first factor. To check (6), initially use \(H_p\) in place of \(C_p\). With derivatives rescaled by \(\sqrt a\) the second derivatives of \(H\) with indices \(i,k\) are \(O(l_i l_k)\), where \(l_1=\sqrt L,\ l_2=l_3=\sqrt m\), by (1) and Cauchy–Schwarz. First derivatives are \(O(\sqrt b\,l_i)\), \(b=\|H-I\|_\infty\), by Taylor estimates along real lines. The linearized left side and the product of the linearized curvatures in anomaly are precisely the two terms in (6), by [the Fourier equation](spectrum.md#fourier-equation). The remaining metric term has bound \(O(bL)\). The remaining curvature terms cost \(O(bLm)\) because each nonzero wedge has distinct holomorphic indices and distinct antiholomorphic indices, and the curvature remainder costs \(O(b\,l_i l_k)\) at \(i,\bar k\). All bounds are uniform since \(g=\operatorname{adj} H\) is close to \(I\). Replacing \(H_p\) by \(C_p\) changes the second derivatives by \(O(\varepsilon l_i l_k)\) by the two error inequalities. This proves (6), including when \(m=0\).

At zero the trace of the quadratic term is between \(L^2-\operatorname{tr}A_c^2\) and twice that quantity by \(1\le f(J,K)\le2\) for trace-one positive marks. Since \((2/3)Lm\le L^2-\operatorname{tr}A_c^2\le2Lm\), taking the trace in (6) gives \(m\asymp1\).

## Anisotropic coordinates

Use \(w=(r,z)=(p_1/\sqrt L,z)\) as the frequency variable for now. Define a finite positive tensor measure
\[
 d\mathsf T=\sum_{p\ne0} a\,ww^\dagger\otimes C_p\,\delta_w .
\]
The tensor notation is over the real space of Hermitian matrices. Each value on a Borel set belongs to the cone of sums of a positive rank-one matrix in the first factor times a positive matrix in the second. This cone is closed, since its trace-one section is the convex hull of a compact set in a finite-dimensional space. The total mass in tensor trace is \(1-m/L+m=O(1)\). For a tensor \(T_0\), write \(U(T_0)=(T_0)_{11}\) for the second-factor matrix at its first diagonal entry, and write \(\Pi\) for the projection to \(E\). On the measure the two blocks have trace measures
\[
 \operatorname{tr}U(d\mathsf T)=d\nu,\qquad
 \operatorname{tr}\big((d\mathsf T)_{22}+(d\mathsf T)_{33}\big)=d\tau,
\]
with the measures in (2) transported to \(w\).

Set \(\mathfrak d(T_0,T_1)=\Pi\mathcal D(T_0,T_1)\Pi\), regarded as a matrix on \(E\), embedded in the original three-dimensional space when needed. Put \(C(z)=|z|^2 I_E-zz^\dagger\). Direct evaluation of the wedge and star gives
\[
 \mathfrak d(ww^\dagger\otimes J,\ w'w'^\dagger\otimes K)
 =C(rz'-r'z)\,f(J,K).
 \tag{7}
\]
For instance, the two transverse diagonal entries of the star are the squared absolute values of the complementary components of \(rz'-r'z\). Its range in \(E\) is perpendicular to that vector. The formula also follows by rotating that vector to a coordinate axis.

By (7), the transverse output of the quadratic part in (6) is divided by \(L\) in the new frequency variables. The transverse output of the linear part divided by \(L\) differs from \(U\) by \(o(1)\). Indeed the terms from the other two first-factor diagonal entries cost at most \(m/L\). Moreover \(U\) itself is asymptotically supported on \(E\) in total variation. For \(J_p=C_p/c_p\) we have \(J_pp=0\), so
\[
 |J_p e|\le |(I-P)p|/|p|,\qquad
 \int |J_p e|^2\,d\nu\le m/L .
 \tag{8}
\]
All Fourier sums after the invertible frequency change are evaluated on the full dual space. It follows that
\[
 \left\|U(\widehat{\mathsf T})-
              \mathfrak d(\widehat{\mathsf T},\widehat{\mathsf T})\right\|_\infty=o(1).
 \tag{9}
\]
The hat uses the ordinary real duality on the frequency space \(w\), which just reparametrizes the physical coordinates. Evenness makes the tensor values Hermitian in each real factor.

## A finite-dimensional comparison

Call a tensor admissible here if it belongs to the closed cone just described and \(U\) is supported on \(E\). It can be written as a finite positive integral of \(ww^\dagger\otimes J\) with \(\operatorname{tr}J=1\), \(J\ge0\). Every such decomposition has \(J\) supported in \(E\) whenever \(r\ne0\), since \(\langle e,Ue\rangle=0\) is a sum of nonnegative terms.

Suppose an admissible tensor \(T_0\) satisfies
\[
 U=U(T_0)=\mathfrak d(T_0,T_0),\qquad M=\operatorname{tr}U>0.
 \tag{10}
\]
Apply the shear \(z\mapsto z-hr\), \(h\in E\), in the first factor of all tensors. It preserves \(U\) and \(\mathfrak d\) by (7). Choose \(h\) so that in the new coordinates both cross blocks
\[
 Z_i=(T_0)_{1i}=\int r\bar z_i J,\qquad i=2,3,
\]
have zero trace. Explicitly \(\bar h_i\) is the trace of the original cross block divided by \(M\). We use the sheared coordinates until the end of this comparison. For an admissible tensor \(T_1=\int ww^\dagger\otimes J\) put \(M_1=\operatorname{tr}U(T_1)\), \(B_1=\int |z|^2\). The integration symbols for a tensor refer to its chosen positive decomposition.

**Claim.** There is \(I_E\preceq W\preceq 2I_E\) such that
\[
 \operatorname{tr}W\left(2\mathfrak d(T_0,T_1)-U(T_1)\right)
          \ \ge\ c(T_0) B_1
 \tag{11}
\]
for every admissible \(T_1\), with \(c(T_0)>0\).

Define the operator on Hermitian matrices on \(E\) by
\[
 {\mathcal B}X=2\int C(z) f(X,J)
\]
using \(T_0\), with \(X\) extended by zero on \(e\). The transverse mass of \(T_0\) is positive, since otherwise (7) would contradict (10). As in [the dual matrix argument](jet-gap.md#dual-matrix) take \(W=I_E+\rho\), \(\rho\ge0,\ \operatorname{tr}\rho\le1\), with \(\mathcal B^*W=\gamma W\). In detail, the continuous map
\[
 W\longmapsto I_E+
 \frac{\int\operatorname{tr}(WC(z))\,\Pi J\Pi}
      {\int\operatorname{tr}(WC(z))}
\]
maps the stated compact convex set into itself. A fixed point has the required property with \(\gamma=2\int\operatorname{tr}(WC(z))\).

Diagonalize \(W\) within \(E\), rotating both factors by the same unitary, which preserves (7). Write \(\widehat w_2=W_{33},\ \widehat w_3=W_{22}\) and \(d=\sum_i\widehat w_i\|Z_i\|_{\rm HS}^2\). Put
\[
 \alpha=\operatorname{tr}(WU),\quad
 \beta=\operatorname{tr}(WU(T_1)),\quad
 Y_1=\int\operatorname{tr}(WC(z))=\int\sum_i\widehat w_i|z_i|^2
\]
where \(Y_1\) uses \(T_1\). We have \(Y_1\ge B_1\). Expanding (7) in (10) gives
\((\gamma-1)\alpha=2d\). The two square terms give \(\operatorname{tr}(W\mathcal B U)=\gamma\alpha\), and the cross term is \(-2d\) since \(\operatorname{tr}Z_i=0\). The same expansion for the left side of (11) gives the lower bound
\[
 2d\frac{\beta}{\alpha}+2MY_1
      -4\sqrt{d\,M_1Y_1/2}.
 \tag{12}
\]
Here the term with \(U\) against \(T_1\)'s transverse block uses \(f(U,J)\ge M\). For the cross term, each \(Z_i\) is supported in \(E\), is traceless, and satisfies \(|\operatorname{tr}(Z_i^\dagger J)|\le\|Z_i\|_{\rm HS}/\sqrt2\) since the traceless part of a two-dimensional positive compression of trace at most one has that bound. Cauchy–Schwarz gives the displayed square root exactly as in [J(18)](jet-gap.md#large-correlation-with-transverse-direction).

If \(d=0\) the claim follows at once. If \(d>0\), \(U/M\) cannot be rank one. Otherwise the terms with \(r\ne0\) all have \(J=U/M\), forcing both \(Z_i=0\) by the centering of their traces. Thus \(\alpha/M=1+\operatorname{tr}(\rho U/M)<2\), while \(\beta\ge M_1\). Expression (12) is bounded below by
\[
 2\left[\frac M\alpha x^2+y^2-\sqrt2\,xy\right],\qquad
 x=\sqrt{dM_1/M},\quad y=\sqrt{MY_1}.
\]
This quadratic form is positive definite since \(M/\alpha>1/2\), proving (11).

## Separation in the rescaled radial variable

Take any positive scales \(R_j\) in the \(w\) coordinates such that \(\nu_j\{|w|\le R_j\}\) stays bounded below by a positive constant. Push the measures \(\mathsf T_j\) forward under \(w\mapsto w/R_j\), keeping the tensor weights unchanged. Write \(k=w/R_j\) for this variable. The Fourier estimate (9) still holds by reparametrization. Pass to a subsequence such that the totals converge to \(\bar T\) and the measures converge vaguely on the full space, including the origin, to a finite tensor measure \(\mathsf M\) of total \(T_0\). Bounded total trace gives this compactness by applying scalar measure compactness to the finitely many entries. Every value of \(\mathsf M\) on a Borel set, and the difference \(T_1=\bar T-T_0\), are admissible. For the cone condition test against its dual cone and use increasing compact cutoffs, and for \(U\) use (8). Also \(\operatorname{tr}U(T_0)>0\), by the closed unit ball upper bound under vague convergence.

We have the exact identities
\[
 U(\bar T)=\mathfrak d(\bar T,\bar T),\qquad
 U(\widehat{\mathsf M}(x))=
       \mathfrak d(\widehat{\mathsf M}(x),\widehat{\mathsf M}(x))
       \quad\text{for every }x .
 \tag{13}
\]
The first is (9) at zero. For the second, the measure defects converge to zero against smooth compactly supported tests by (9) and Fourier inversion. The quadratic expression means convolution with the fixed bilinear map \(\mathfrak d\) on tensor entries. On compact sets in the two frequency variables the products pass to the limit by separated approximation. For outputs in a fixed ball of radius \(R\), inputs with \(\max(|k|,|k'|)>K R\) contribute at most \(O(K^{-2})\), uniformly in the sequence. Indeed the first factors of the tensor atoms are the projectors in the directions of \(k,k'\). The trace of their wedge and star is the squared sine of the complex angle, bounded by \(K^{-2}\) since wedging one input with the sum leaves the wedge with the other unchanged. Total trace masses are bounded. This proves the needed tail estimate, and in the limiting product the tails also vanish by finiteness. No directional kernel needs to be evaluated at a zero vector because the projector factors have already been incorporated in the tensor measures. Thus the exact convolution identity holds as measures, proving (13).

In particular \(T_0\) satisfies (10). Make the shear in the comparison for \(T_0\), acting on the tensor values alone. Subtract the two equations for \(\bar T\) and \(T_0\):
\[
 0=2\mathfrak d(T_0,T_1)-U(T_1)+\mathfrak d(T_1,T_1).
\]
Pair with \(W\). The last term is positive semidefinite, so (11) forces zero transverse mass of \(T_1\) in the sheared coordinates. Hence the cross blocks of \(T_1\) vanish there too. By construction the traces of the cross blocks of \(T_0\) vanish after shearing. They therefore vanish for \(\bar T\) after shearing. But they already vanish for \(\bar T\) **before** shearing, since \(e\) is an eigenvector of \(A_c\). The shear changes them by \(-\bar h_i\operatorname{tr}U(\bar T)\) with \(\operatorname{tr}U(\bar T)=1\). This forces \(h=0\). Thus there is no transverse mass lost at infinity, in the original coordinates.

For \(x\) near zero let
\[
 T_x=T_0-\widehat{\mathsf M}(x)
      =\int(1-\cos\langle k,x\rangle)\,d\mathsf M(k).
\]
Evenness gives the second equality. The tensor \(T_x\) is admissible and tends to zero. Subtraction of the identity at \(x\) in (13) from the one at zero yields
\[
 2\mathfrak d(T_0,T_x)-U(T_x)=\mathfrak d(T_x,T_x).
\]
With \(B_x\) the transverse mass of \(T_x\), (11) and (7) give
\[
 c(T_0) B_x\le\operatorname{tr}(W\mathfrak d(T_x,T_x))
              \le C\operatorname{tr}(U(T_x)) B_x .
\]
The upper bound follows by \(|rz'-r'z|^2\le2|r|^2|z'|^2+2|r'|^2|z|^2\). Hence \(B_x=0\) for every sufficiently small \(x\). Integrating \(1-\cos\langle k,x\rangle\) over this neighborhood shows that the transverse trace measure of \(\mathsf M\) is supported at \(k=0\). With the absence of loss at infinity, this gives
\[
 \tau_j\{|w|\ge\eta R_j\}\to0
 \quad\text{for every }\eta>0 .
 \tag{14}
\]
It holds on the original sequence since the argument applies to every subsequence.

Take \(R_j\) to be any fixed small lower quantile \(q>0\) of \(\nu_j\) in this variable, with open ball mass at most \(q\) and closed ball mass at least \(q\). This is possible since the masses tend to one and the frequencies are nonzero. In (4), apply Cauchy–Schwarz separately on \(|w|<R_j\) and on its complement. The first sum is \(O(\sqrt q)\) and the second tends to zero by (14). Let \(q\downarrow0\). This proves (4), which is independent of the invertible coordinate change.

## Arbitrary projections and centers

For this last step we return to the original variable \(p\). The cross blocks of \(d\mathsf T\) have total variation tending to zero by (4), since
\(\sum a |r|\, |z| c_p=\sum\sqrt{\nu(\{p\})\tau(\{p\})}\). Let
\[
 d\mathsf U(p)=\sum a|r|^2\Pi C_p\Pi\,\delta_p,\qquad
 \Psi_p=I_E-zz^\dagger/|z|^2,\qquad J_p=C_p/c_p,
\]
where the last two expressions are used only on the support of the trace weights of \(\tau\) with nonzero atoms. The measure \(\mathsf U\) has trace differing from \(\nu\) by \(o(1)\) in total variation by (8).

Expand (9) using (7), discarding the cross term and replacing the longitudinal block by its compression, with \(o(1)\) errors. This leaves the following linear convolution equation up to an error whose Fourier transform is uniformly \(o(1)\):
\[
 d\mathsf U(k)
  \ \simeq\
  \int_{p+q=k} 2\Psi_q\, f(d\mathsf U(p),J_q)\,d\tau(q).
 \tag{15}
\]
Here \(k\) once again denotes an unscaled frequency. This description of the error is preserved under pushforward by every real linear map, since the Fourier transforms are composed with its transpose. The pushforward applies to the output variables in (15), retaining the original marks and using \(F_jq\) as the increment.

Absorb \(R_j^{-1}\) into \(F_j\) and \(y_j\). Fix a nonnegative smooth cutoff \(\chi\) supported in the ball of radius 2 of \(\mathbb R^k\) and equal to one on its closed unit ball. Write
\[
 U_j(y)=\int\chi(y-F_jp)\,d\mathsf U_j(p),\qquad
 S_j=\mathsf U_j(\mathbb C^3).
\]
The subscript \(j\) on the measure indicates the sequence. Equation (15) at total mass and after convolution with \(\chi\) gives
\[
 \begin{aligned}
 S_j&=2\int\Psi_q f(S_j,J_q)\,d\tau_j(q)+o(1),\\
 U_j(y)&=2\int\Psi_q f(U_j(y-F_jq),J_q)\,d\tau_j(q)+o(1).
 \end{aligned}
 \tag{16}
\]
The latter error is uniform in \(y\) by the integrability of \(\widehat\chi\). Here \(S_j\ge0,\ \operatorname{tr}S_j\to1\).

For any positive semidefinite matrix \(D\) of trace one on \(\mathbb C^3\), form
\[
 H_j(y,D)=\frac{f(U_j(y),D)}{f(S_j,D)},\qquad
 K_{j,D}(q)=\frac{2 f(\Psi_q,D) f(S_j,J_q)}{f(S_j,D)} .
\]
Matrices supported in \(E\) are extended by zero. The functions \(K_{j,D}\) are bounded above and bounded away from zero uniformly in \(j,D,q\). Equations (16) imply
\[
 \int K_{j,D}\,d\tau_j=1+o(1),\qquad
 H_j(y,D)=\int H_j(y-F_jq,J_q)K_{j,D}(q)\,d\tau_j(q)+o(1).
 \tag{17}
\]
All errors are uniform in \(D,y\). By the lower mass assumption of (3), the supremum \(b_j\) of \(H_j\) over \(D,y\) is bounded away from zero. It is also bounded above.

Suppose there is a subsequence with \(\tau_j\{|F_jq|\ge\eta\}\) bounded away from zero for some \(\eta>0\). Passing to a further subsequence, some fixed signed coordinate unit vector \(v\) satisfies
\[
 \tau_j\{q:v\cdot F_jq\ge\eta/\sqrt{k}\}\ge c_0>0 .
\]
Start at \(H_j(y,D)\ge b_j-o(1)\). By (17), the integral of the nonnegative deficit \(b_j-H_j(y-F_jq,J_q)\) over the displayed set against \(d\tau_j\) tends to zero. Hence a choice of \(q\) in that set gives a new value at least \(b_j-o(1)\). Repeat this for any fixed number \(N\) of steps. The \(N\) resulting centers have successive \(v\)-coordinates decreasing by at least \(\eta/\sqrt{k}\), and each satisfies \(\operatorname{tr}U_j(y)\ge c_1>0\) for all sufficiently large \(j\), with \(c_1\) independent of \(N\). But at any point the sum of the cutoffs at these centers is bounded by \((1+4\sqrt{k}/\eta)\|\chi\|_\infty\). Integrating against the projected trace of \(\mathsf U_j\) gives a bound on \(Nc_1\) independent of \(N\), a contradiction. This proves (3).

Finally suppose some complex lines \(\ell_j\) through zero have \(\nu_j(\ell_j)\ge c>0\). Apply (3) with projection to \(\ell_j^\perp\), center zero, and radii so small that the \(\tau_j\)-mass at strictly positive distance less than the radius is \(o(1)\). Then \(\tau_j\) is concentrated on \(\ell_j\) up to \(o(1)\). The weights in (2) are proportional along each such line. Therefore the contribution of the line to (4) is exactly \(\sqrt{\nu_j(\ell_j)\tau_j(\ell_j)}\), bounded below by a positive number. This proves (5).

## Scope

The theorem permits a hierarchy in which the transverse measure lies at lower frequency scales in every tested projection. It does not yet exclude such a hierarchy. In particular neither (3) nor (4) decides the existence of a nonconstant solution with general Fourier coefficients.

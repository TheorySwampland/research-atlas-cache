# The positive Fourier cone without a curvature cutoff

## Result

Let \(g\) be a smooth solution on a complex three-torus in the [column convention](projector.md), and let \(H=\sqrt{\det g}\,g^{-1}\). Suppose that for some origin **every nonzero-frequency coefficient of \(H\) is positive semidefinite Hermitian**. Then there is a dimensional \(\delta>0\) such that
\[
 H(0)=I,\qquad b:=\operatorname{tr}(I-\langle H\rangle)<\delta
 \quad\Longrightarrow\quad g\ \text{is constant}.
 \tag{1}
\]
The first condition is a choice of linear holomorphic coordinates. The result also holds with the smallness condition \(\|H-I\|_\infty<\delta_0\) in the coordinates with \(\langle H\rangle=I\) of [the bounded-curvature result](spectrum.md). Neither a bound on \(a\|R_g\|_{\infty,g}\), \(a=\alpha'>0\), nor any constraint on the lattice is required. The harmonic normalization fixes the constant solution to be the reference. The positive Fourier condition is a substantial restriction on the space of smooth solutions of [#99](../../../problem.md).

This note proves the large-curvature part directly from the second and fourth derivatives at the chosen origin. For the bounded part we use [the previous Fourier argument](spectrum.md) and its [measure lemma](measure.md).

## Coordinates and moments

If \(z=Cz'\), the new matrices are \(g'=C^\dagger g C\), \(H'=|\det C|C^{-1}H C^{-\dagger}\). This preserves the Fourier cone, with the lattice transformed as well. Choosing \(C=(\operatorname{adj}H(0))^{-1/2}\) gives the normalization in (1). In these coordinates
\[
 H-I=\sum_{p\ne0} B_p(e^{i\xi_p}-1),\qquad
 B_p=B_{-p}\ge0,\qquad
 \sum_{p\ne0}\operatorname{tr} B_p=b.
 \tag{2}
\]
Here \(p_j=\partial_{\bar z_j}\xi_p\), as in [the Fourier equation](spectrum.md). Thus \(\|H-I\|_\infty\le 2b\). Conversely, in mean-normalized coordinates the smallness of \(\|H-I\|_\infty\) implies \(H(0)\to I\) and \(C\to I\), so \(b\to0\) after the change of coordinates.

For each nonzero coefficient let \(J_p\) be its trace-one normalization, and let \(\mu\) weight each such frequency by its dimensionless second moment.
\[
 \mu=\sum_{p\ne0}a|p|^2\operatorname{tr}B_p\,\delta_p,\qquad
 u=p/|p|,\quad P_u=uu^\dagger,\quad J_p=B_p/\operatorname{tr}B_p.
\]
Omit zero coefficients. We have \(J_p\ge0,\ \operatorname{tr}J_p=1,\ J_pu=0\), the last assertion by balance. Define
\[
 T=\int P_u\otimes J_p\,d\mu,\quad
 A=\int P_u\,d\mu,\quad
 \Sigma=\int J_p\,d\mu,\quad L=\mu(V),\qquad V=\mathbb C^3 .
 \tag{3}
\]
Thus \(L\) here is \(aL\) in [the preceding note](spectrum.md). All moments are finite by smoothness. Let \(e\) be a unit eigenvector of \(A\) for its largest eigenvalue, and put
\[
 P=P_e,\qquad s=1-|e^\dagger u|^2,\qquad m=\int s\,d\mu .
\]
Use \(d\mu'=a|p|^2s\,d\mu\), and put primes on \(T,A,\Sigma\) to denote the corresponding moments. Write \(X=\mu'(V)\), \(Y=\int s\,d\mu'\). Cauchy–Schwarz gives the key lower bound
\[
 m^2\le bY,\qquad
 Y=\sum_{p\ne0} a^2\big|(I-P)p\big|^4\operatorname{tr}B_p .
 \tag{4}
\]

All matrix tensor products below are over the real vector space of Hermitian matrices. Define the symmetric bilinear pairing with values in Hermitian matrices by
\[
 \mathcal D(U\otimes J,V_1\otimes K)
 =*_I(U\wedge V_1) f(J,K),\qquad
 f(J,K)=\operatorname{tr}J\operatorname{tr}K+\operatorname{tr}(JK).
 \tag{5}
\]
In particular \(f\) is an inner product and is between 1 and 2 on a pair of positive matrices of trace one. For unit vectors \(u,v\), the matrix \(Q(u,v)=*_I(P_u\wedge P_v)\) is positive semidefinite of trace \(1-|u^\dagger v|^2\). More generally \(*_I(U\wedge U)=2\operatorname{adj}U\), by diagonalization.

## Two identities at the origin

We claim that
\[
 \mathcal D(T,T)=\Sigma .
 \tag{6}
\]
In particular, for \(L>0\),
\[
 2(L-m)m\le L^2-\operatorname{tr}(A^2)
 \le L\le 2(L^2-\operatorname{tr}(A^2))\le 4Lm .
 \tag{7}
\]
Indeed taking traces in (6) gives the middle inequalities. The others follow by summing products of the eigenvalues in the decomposition \((L-m)+m=L\). Thus \(1/4\le m\le 3/2\), since \(L-m\ge L/3\). We also claim that for \(L\ge1\),
\[
 \left\|2\mathcal D(T,T')-\Sigma'\right\|\le C L
 \tag{8}
\]
with a dimensional constant in any fixed matrix norm.

To prove these facts set \(B=H-I,\ h=(\operatorname{tr}B)I-B\), so \(g=I+h+\operatorname{adj}B\). By (2), \(B(0)=0\) and all odd derivatives of \(B\) vanish there. Apply \(-a*_I\) to the anomaly equation, using the fixed Euclidean star in (5). In the expression on the left the term linear in \(B\) has frequency coefficient \(a|p|^2 B_p\) by the double adjugate calculation of [the Fourier equation](spectrum.md). On the right the product of two linearized curvatures has coefficient at \(p+q\) given by \(Q(u,v) f(J_p,J_q)\) times the two masses, where \(v=q/|q|\). For the sign and constants, the linear curvature is \(iD h\) with \(D=i\partial\bar\partial\), the product of two factors \(i\) gives a minus sign, and
\(\operatorname{tr}(h_ph_q)=f(B_p,B_q)\) for \(p,q\ne0\). The gauge term is zero. All additional terms vanish at the origin, since a second derivative of \(\operatorname{adj}B\) vanishes there and \(R_g(0)=(iDh)(0)\). This proves (6).

Next apply
\[
 {\mathcal L}_\perp=-a\sum_{j=2}^3\partial_j\partial_{\bar j}
\]
to the same equation at zero, using a unitary frame with \(e\) first. The linear term gives \(\Sigma'\). The curvature product from the two linearized factors gives \(2\mathcal D(T,T')\). Its cross term from the squared transverse length of \(p+q\) vanishes by separate evenness in \(p,q\). Equivalently, the linearized curvatures have vanishing first derivatives there.

Here are the error estimates, without any control of third or fourth derivatives. Use derivatives rescaled by \(\sqrt a\), so curvature is rescaled by \(a\). Let \(\ell_1=\sqrt L,\ \ell_2=\ell_3=1\). At zero each second derivative of \(B\) with coordinate indices \(i,j\) is \(O(\ell_i\ell_j)\), including any choice of conjugations. This follows from
\[
 a\sum_{p\ne0}|p_i p_j|\operatorname{tr}B_p
 \le\sqrt{A_{ii}A_{jj}}
\]
and (7). For the error on the left, the transverse second derivative of any second derivative of \(\operatorname{adj}B\) is a sum of products of second derivatives, because \(B=dB=0\) at zero. For indices \(i,\bar j\) of the original two derivatives its size is \(O(\ell_i\ell_j)\). For the curvature, expand \(\bar\partial(g^{-1}\partial g)\). The transverse second derivative at zero of the nonlinear remainder \(R_g-iD h\) again consists only of products of second derivatives of \(B\), with indices \(i,\bar j\) and two transverse indices distributed between the factors. Indeed the terms with a fourth derivative of \(B\) cancel in the linear subtraction, and all terms containing \(B\) or a first derivative vanish there. The same \(O(\ell_i\ell_j)\) bound applies. In the differentiated curvature square, these errors are wedged with curvature at zero of size \(O(\ell_k\ell_l)\) for indices \(k,\bar l\). Since \(k\ne i\), \(l\ne j\) in a nonzero wedge, \(\ell_i\ell_j\ell_k\ell_l\le L\). The curvature itself is even, so its first derivatives at zero give no further terms. This proves (8).

## Finite-dimensional estimate

We prove the following statement on the moments (3). Only the angular variables and the marks matter in it. Allow a second tensor \(T'\) to be any integral of \(P_u\otimes J\) against a finite positive measure, with \(u\) unit and \(J\ge0,\ \operatorname{tr}J=1\). Its partial traces are \(A',\Sigma'\), and \(X=\operatorname{tr}A'\), \(Y=\operatorname{tr}((I-P)A')\). Keep (6) and \(J_pu=0\) for the first tensor \(T\). There are dimensional constants \(L_0,c>0\) such that
\[
 \left\|2\mathcal D(T,T')-\Sigma'\right\|\ge c L Y
 \qquad (L\ge L_0).
 \tag{9}
\]
Thus (8) bounds \(Y\) even when \(L\) is unbounded. No second moment of the frequency magnitude enters (9) beyond the displayed matrices.

### Dual matrix

Write \(T=P\otimes\Sigma+R,\quad T'=P\otimes\Sigma'+R'\). Both remainders have zero trace in the first factor. Define
\[
 {\mathcal B}(Z)=2\mathcal D(P\otimes Z,T),\qquad
 K_0=\int Q(e,u)\,d\mu .
\]
Then \(K_0\ge0,\ \operatorname{tr}K_0=m\) and for \(Z\ge0\),
\[
 2\operatorname{tr}(Z)K_0\le{\mathcal B}(Z)\le4\operatorname{tr}(Z)K_0.
 \tag{10}
\]
Choose a Hermitian matrix \(W=I+\rho\), \(\rho\ge0,\operatorname{tr}\rho=1\), and \(\gamma>0\) with \({\mathcal B}^{*}W=\gamma W\) in the trace pairing. To see existence, on this compact convex set the map \(W\mapsto4{\mathcal B}^*W/\operatorname{tr}({\mathcal B}^*W)\) is continuous and has image in the same set. Indeed
\[
 {\mathcal B}^*W=2\int\operatorname{tr}(WQ(e,u))(I+J_p)\,d\mu ,
\]
and \(m>0\) by (7). Apply the finite-dimensional fixed point theorem of Brouwer.

Use \(\mathcal D_W=\operatorname{tr}(W\mathcal D)\). On the space of remainders define the inner product \(\langle R_1,R_2\rangle_W=-\mathcal D_W(R_1,R_2)\). In fact, expand \(R=\sum_l R_l\otimes F_l\) using any \(f\)-orthonormal basis of the second factor. Each \(R_l\) is traceless. The adjugate identity and \(\operatorname{tr}W=4\) give
\[
 \|R\|_W^2
 =\sum_l\operatorname{tr}\big[(4I-2W)R_l^2\big]
 =2\sum_l\operatorname{tr}\big[(I-\rho)R_l^2\big] .
 \tag{11}
\]
This is uniformly comparable to \(\sum_l\operatorname{tr} R_l^2\). The largest squared eigenvalue of a traceless Hermitian three by three matrix is at most \(2/3\) of the sum of its squared eigenvalues, by Cauchy–Schwarz on the other two. Thus (11) lies between \(2/3\) and 2 times that sum over \(l\).

Put \(\alpha=\operatorname{tr}(W\Sigma)\), \(\beta=\operatorname{tr}(W\Sigma')\), and \(d=\|R\|_W^2\). We have \(L\le\alpha\le2L,\ X\le\beta\le2X\). Since \(\mathcal D\) vanishes on two tensors with first factor \(P\), (6) gives
\[
 \Sigma={\mathcal B}(\Sigma)+\mathcal D(R,R),\quad
 (\gamma-1)\alpha=d .
 \tag{12}
\]
In particular if \(G=\operatorname{tr}\big[W(2\mathcal D(T,T')-\Sigma')\big]\), then
\[
 G=\frac\beta\alpha d+2\mathcal D_W(P\otimes\Sigma,T')
             -2\langle R,R'\rangle_W .
 \tag{13}
\]
The middle term is at least \(2LY\). Also \(d\le C Lm\), \(\|R'\|_W^2\le C XY\), by Cauchy–Schwarz in the two measures, since \(\|P_u-P\|_{\rm HS}^2=2s\) and \(\|J\|_f^2\le2\).

### Small correlation with transverse direction

Suppose (9) fails. Take a sequence with \(L\to\infty,\ Y>0\) and
\[
 \|2\mathcal D(T,T')-\Sigma'\|=o(LY).
 \tag{14}
\]
Use unitary frames with \(e\) first. By taking a subsequence, assume \(d/L\) converges, using (7) and (13). We first treat the case \(d=o(L)\). From (13) and \(G=o(LY)\),
\[
 LY\le C\sqrt{dXY},\qquad
 LY/X\le C d/L=o(1).
 \tag{15}
\]
For the first inequality we discarded the nonnegative first term of (13).

In this case \(\Sigma/L-\Sigma'/X\to0\). Indeed \({\mathcal B}\) is uniformly bounded by (7), (10), and (12) shows \(\Sigma/L\) is an approximate fixed point with error \(O(d/L)\). For \(\Sigma'/X\), expand
\[
 2\mathcal D(T,T')={\mathcal B}(\Sigma')
             +2\mathcal D(P\otimes\Sigma,T')+2\mathcal D(R,R').
\]
The extra terms have norms bounded by \(C LY\) and \(C\sqrt{dXY}\), respectively, using \(Q(e,u)\ge0\) of trace \(s\) for the first. Both are \(o(X)\) by (15). Thus (14) implies the same approximate fixed point assertion. Along any converging subsequence of the operators, of \(K_0\), and of both normalized matrices, the limits obey (10). There is at most one positive semidefinite trace-one fixed point of the limiting operator. If \(S_1,S_2\) are two, take the largest \(t\in[0,1]\) with \(S_1\ge tS_2\). Then
\[
 S_1-tS_2\ge 2(1-t)K_{0,\infty}\ge (1-t)S_2/2 ,
\]
which forces \(t=1\). This proves the convergence and in particular
\(\|\Sigma-(\alpha/\beta)\Sigma'\|=o(L)\).

Complete the square in (13). Using
\(\mathcal D_W(T',T')=2\mathcal D_W(P\otimes\Sigma',T')-\|R'\|_W^2\)
gives
\[
 \begin{aligned}
 G={}&\frac\beta\alpha
       \left\|R-\frac\alpha\beta R'\right\|_W^2
       +\frac\alpha\beta\mathcal D_W(T',T')\\
    &+2\mathcal D_W\big(P\otimes(\Sigma-(\alpha/\beta)\Sigma'),T'\big).
 \end{aligned}
 \tag{16}
\]
The last term is \(o(LY)\), since only the angular mass \(Y\) of the second measure enters its absolute bound. Both other terms are nonnegative. Write
\[
 A'=\begin{pmatrix} X-Y&z^\dagger\\ z&A'_\perp\end{pmatrix}
\]
in the splitting \(\mathbb C e\oplus e^\perp\). As \(W\ge I\), the second term of (16) has
\[
 \mathcal D_W(T',T')\ge X^2-\operatorname{tr}((A')^2)
 \ge 2\big((X-Y)Y-|z|^2\big).
\]
So (14) and (16) require \(|z|^2/(XY)\to1\), using \(Y/X\to0\) from (15). But the partial trace in the second factor of \(R\) is \(A-LP\), which has zero cross block since \(e\) is an eigenvector. For \(R'\) that trace is \(A'-XP\) with cross block \(z\). Boundedness of partial trace and (11) give
\[
 \frac\beta\alpha\left\|R-\frac\alpha\beta R'\right\|_W^2
       \ \ge\ c_1(\alpha/\beta)|z|^2.
\]
This cannot be \(o(LY)\). The first case is excluded.

### Large correlation with transverse direction

It remains to consider \(d/L\) tending to a strictly positive number. Rotate the last two axes to diagonalize the transverse block of \(W\), with diagonal entries \(w_2,w_3\in[1,2]\). For \(i=2,3\), set \(\widehat w_2=w_3,\ \widehat w_3=w_2\), and
\[
 Z_i=T_{1i}=\int u_1\bar u_i J_p\,d\mu,\qquad
 d_0=\sum_{i=2,3}\widehat w_i\|Z_i\|_{\rm HS}^2,\qquad
 Y_0=\int\sum_{i=2,3}\widehat w_i |u_i|^2\,d\mu'.
\]
The subscripts on \(T\) pick out entries in the first factor, so \(Z_i\) are possibly non-Hermitian matrices. We have \(\operatorname{tr}Z_i=A_{1i}=0\). Denote by \(Z_i'\) the corresponding blocks of \(T'\). We will use
\[
 \begin{aligned}
 d &=2d_0+O(\sqrt L+1),\\
 \langle R,R'\rangle_W
   &=2\operatorname{Re}\sum_{i=2,3}\widehat w_i
           \operatorname{tr}(Z_i^\dagger Z_i')
       + O\big(\sqrt{XY}+\sqrt L\,Y\big),\\
 \mathcal D_W(P\otimes\Sigma,T') &\ge L Y_0 .
 \end{aligned}
 \tag{17}
\]

Here are the block calculations. In the first factor of \(R\), the block at \((1,1)\) and the entire transverse block are \(O(m)\), since the corresponding entries of \(P_u-P\) are bounded by \(s\). The other two blocks are \(O(\sqrt{Lm})\). For \(R'\) the bounds are \(O(Y)\) and \(O(\sqrt{XY})\). In (11), keeping only the off-diagonal blocks of \(R_l\) gives a square which is block diagonal. The coefficient of \(|(R_l)_{1i}|^2\) is \(8-2W_{11}-2w_i=2\widehat w_i\). Furthermore
\[
 \sum_l |(R_l)_{1i}|^2
 =|\operatorname{tr} Z_i|^2+\operatorname{tr}(Z_i^\dagger Z_i)
 =\|Z_i\|_{\rm HS}^2
\]
by complexifying the \(f\)-orthonormal expansion. In the polarized formula the trace product is still zero since \(\operatorname{tr}Z_i=0\). The terms involving any discarded block obey the errors in (17), by the size estimates and \(m=O(1)\). Finally \(Q(e,u)\) is transverse with diagonal entries \(|u_3|^2,|u_2|^2\) in that block, and \(f(\Sigma,J)\ge L\) for every trace-one positive \(J\).

There is a strict gain in the off-diagonal pairing. Indeed each \(Z_i\) differs by \(O(1)\) in Hilbert–Schmidt norm from a traceless matrix supported in \(e^\perp\). To see this, \(J_pu=0\) gives \(|J_p e|\le\sqrt s\), so the first row and column of \(Z_i\) have norm at most \(\int |u_i|\sqrt s\,d\mu\le m\). Its trace is zero, so removing the scalar part of the transverse block also costs \(O(m)\). For a positive trace-one \(J\), its compression to \(e^\perp\) has two nonnegative eigenvalues of sum at most one. Its traceless part therefore has Hilbert–Schmidt norm at most \(1/\sqrt2\). Consequently
\[
 |\operatorname{tr}(Z_i^\dagger J)|
 \le \|Z_i\|_{\rm HS}/\sqrt2+O(1).
\]
Integrating against the second measure, then applying Cauchy–Schwarz first in \(i\) and then in \(u\), yields
\[
 \left|\sum_i\widehat w_i\operatorname{tr}(Z_i^\dagger Z_i')\right|
 \le \sqrt{d_0 X Y_0/2}+O(\sqrt{XY}).
 \tag{18}
\]

Pass to a subsequence on which \(\Sigma/L\) and \(W\) converge. The limit \(S\) of \(\Sigma/L\) cannot be rank one. If \(S\) were rank one, then
\[
 \int \|J_p-S\|_{\rm HS}^2\,d\mu
 \le 2L-2\operatorname{tr}(S\Sigma)=o(L).
\]
Replacing \(J_p\) by \(J_p-S\) in \(Z_i\) leaves it unchanged. Since \(\int |u_i|^2\,d\mu\le m\), this would give \(d_0=o(L)\), contradicting (17) and \(d/L\) bounded away from zero. In particular
\[
 \lim\alpha/L=1+\operatorname{tr}(\rho_\infty S)<2.
 \tag{19}
\]

By (17), \(d_0\) is comparable to \(L\). Set
\(r=\sqrt{d_0 X/L},\ t=\sqrt{L Y_0}\).
Since \(Y\le Y_0\le2Y\), every error in (17)–(18), with the first line of (17) multiplied by \(\beta/\alpha\), is \(o(r^2+t^2)\). For example
\(\sqrt{XY}\le(X+LY)/(2\sqrt L)\).
Substitution in (13) gives
\[
 G\ \ge\ 2\left[
       \frac{\beta/X}{\alpha/L}\,r^2+t^2-\sqrt2\,rt
       \right]-o(r^2+t^2).
\]
By (19) and \(\beta/X\ge1\), the coefficient of \(r^2\) is bounded below by \(1/2+\varepsilon\) on this subsequence for some \(\varepsilon>0\). The bracket is the sum of \((t-r/\sqrt2)^2\) and at least \(\varepsilon r^2\), so it controls \(r^2+t^2\). This contradicts \(G=o(LY)\). Both cases have been excluded, proving (9).

## Conclusion

For any nonconstant solution with \(L\ge L_0\), (8)–(9) give \(Y\le C_2\). Thus (4) and (7) imply \(b\ge 1/(16 C_2)\). All these estimates are at one point, and do not require \(b\) small. If \(0<L\le L_0\), take \(b\to0\) in a hypothetical sequence. The mean \(K=\langle H\rangle\) tends to \(I\). Change coordinates by \(C=(\operatorname{adj}K)^{-1/2}\) to make the mean the identity. Both \(C\) and \(C^{-1}\) tend to \(I\). Frequencies change by \(p\mapsto C^\dagger p\), and the nonconstant coefficients change by the positive congruence above. Hence their nuclear norm sum tends to zero and their dimensionless second moment remains bounded. This contradicts (3) of [the Fourier equation](spectrum.md), since the transformed measure lies in the indicated cone. If \(L=0\), all nonconstant coefficients vanish. This proves (1).

The proof controls large curvature through the exact identities at a common point of positive Fourier phase. Without that sign condition the fourth moment need not be positive, and (4) need not hold. The result does not settle the unrestricted torus problem.

# The longitudinal derivative in a concentrating spectrum

## Two-sided restriction

Use [the notation of the signed spectral theorem](signed-gap.md) on a complex three-torus, including the principal unit vector \(e\) of the signed matrix \(A\). Consider any hypothetical sequence of nonconstant smooth solutions with
\[
 H(0)=I,\qquad b=\|H-I\|_\infty\to0,\qquad
 A_h\preceq\varepsilon A_c,\quad A'_h\preceq\varepsilon A'_c,\qquad
 \varepsilon\to0 .
 \tag{1}
\]
No gradient hypothesis is imposed. Use a unitary frame with first vector \(e\), write \(P=ee^\dagger,\ \Pi=I-P\), and put
\[
 Q_i=\sqrt a\,\partial_i H(0),\qquad
 G=\|Q_1\|_{\rm HS},\qquad Q_T=\Pi Q_1\Pi,\qquad v=\Pi Q_1e .
\]
The signed spectral theorem already implies \(L\to\infty,\ m\asymp1,\ Y\to\infty\), with \(X,Y\) its signed fourth moments. It also gives
\[
 D:=D_*+L^2Y/X\ \lesssim\ G^2=o(L).
 \tag{2}
\]
Indeed failure of the gradient criterion implies \(D_*+\min(L,L^2Y_+/X_+)\lesssim G^2\). The line estimate \(G^2\lesssim bL\) excludes the \(L\) choice and the positive and signed moments are relatively close.

We obtain the upper bound in the opposite direction
\[
 \boxed{\qquad G^2\lesssim D+b\varepsilon(1+\log L) .\qquad}
 \tag{3}
\]
In addition,
\[
 b\varepsilon(1+\log L)=O(D)
 \quad\Longrightarrow\quad
 \boxed{\quad\|Q_T\|_{\rm HS}^2\asymp D.\quad}
 \tag{4}
\]
Thus (3) excludes longitudinal derivatives whose squared size dominates both \(D\) and \(b\varepsilon(1+\log L)\). In the regime of (4), even a derivative of the necessary size in (2) cannot be supplied just by the longitudinal column \(v\). The transverse two by two block must itself have that size. Both statements remain valid with \(b\varepsilon(1+\log L)\) replaced by the smaller \(\varepsilon\min\{b(1+\log L),\sum_{p\ne0}\operatorname{tr}|S_p|\}\). These are necessary conditions, with no existence assertion.

The main point is the identity (12) below. It separates the effective contribution of the derivative from an angular square involving the second and fourth moments. We refer to [the signed proof](signed-gap.md) by S and [the positive proof](jet-gap.md) by J, with their corresponding equation numbers.

## An identity without a gradient cutoff

Retain the splitting of the error in S(5),
\[
 \mathcal S=\mathcal D(\mathcal T,\mathcal T)+\mathcal C\mathcal S+\mathcal F ,
\]
and the dual matrix \(W\) of S(7) for the modified operator
\(\widetilde{\mathcal B}=\mathcal B+\mathcal C_0\), \(\mathcal C_0=\mathcal C(0)\). No estimate of \(Q_1\) beyond \(O(\sqrt{bL})\) was needed for \(\|\mathcal C_0\|=O(b)\). Let \(\widetilde{\mathcal B}^*W=\gamma W\). In particular \(d=\|R\|_W^2\asymp D_*\), and \(\alpha=\operatorname{tr}(W\Sigma)\asymp L,\ \beta=\operatorname{tr}(W\Sigma')\asymp X\).

Set
\[
 \kappa=\sqrt{X/L},\qquad {\cal K}=G^2\kappa^2 .
\]
By (2), \({\cal K}\gtrsim LY,\ L=o({\cal K}),\ {\cal K}=o(X)\) and \(\sqrt Y=o(\kappa)\). We will use the bounds
\[
 \begin{gathered}
 \|\mathcal F(0)\|=O(G^2),\qquad
 \|\mathcal F_j\|=o(G^2\kappa),\qquad
 \|\mathcal L_\perp\mathcal F(0)\|=o({\cal K}),\\
 \|\mathcal C_j\|=o(1),\qquad
 \|\mathcal L_\perp\mathcal C(0)\|=o(Y) .
 \end{gathered}
 \tag{5}
\]
Here \(D_j\) are the four real transverse derivatives scaled by \(\sqrt a/2\), \(\mathcal L_\perp=-\sum D_j^2\), and subscripts \(j\) on \(\mathcal F,\mathcal C\) denote \(D_j\) at zero. The last two bounds carry over unchanged because \(\mathcal C\) involves transverse indices only.

For the first line, use \(l_1=G,\ l_2=l_3=1\), the scaled first derivatives \(V_i\) and the tensor field \(\mathcal R=\mathcal T-P\otimes\mathcal S\) of S. At order zero \(V_i=O(l_i)\) and \(\mathcal R_{ik}=O(l_i l_k)\), where the latter follows from \(d\lesssim G^2\) and the bounded transverse mass. For \(q=1,2\) extra transverse derivatives at zero, denoted \(D^q\), we use
\[
 D^q V_i=o(l_i\kappa^q),\qquad
 D^q\mathcal R_{ik}=o(l_i l_k\kappa^q)\ \text{except in (7)} .
 \tag{6}
\]
For \(V_i\), one derivative costs \(O(\sqrt L)\) in direction 1 and \(O(1)\) otherwise, and two cost \(O(\varepsilon\sqrt{LY})\) and \(O(\varepsilon\sqrt Y)\), respectively. These are the Cauchy–Schwarz estimates of S(9). For \(\mathcal R\), the \(11\) block is minus the sum of transverse diagonal blocks. In the cross blocks the one-derivative bound is \(O(\varepsilon\sqrt{LY})=o(G\kappa)\), and in the transverse block it is \(O(\varepsilon\sqrt Y)\). Two derivatives cost \(O(\sqrt{XY})=O(G\kappa^2)\) in the cross blocks and \(O(Y)=o(\kappa^2)\) in the transverse block. In particular the one exception to the little-oh bound in (6) is the estimate
\[
 D^2\mathcal R_{1i}=O(G\kappa^2),\quad D^2\mathcal R_{i1}=O(G\kappa^2)
 \qquad(i=2,3).
 \tag{7}
\]

To see that (7) suffices, use the error polynomial of S. Each undifferentiated monomial in \(\mathcal F\) contains a smooth coefficient vanishing at \(B=H-I=0\), or a factor quadratic in first derivatives. Each nonzero term of the curvature square contains at most two longitudinal indices and the same holds for a metric term. An extra transverse derivative of a smooth coefficient depending on \(B\) costs \(O(\sqrt b)\), and two cost \(O(1)\). If both derivatives hit a cross block in (7), a term from a coefficient vanishing at \(B=0\) is zero there. The only other possibility is a product with a quadratic first-derivative term, one of whose indices must be transverse by the wedge. This term is \(O(G\sqrt b+b)\), because \(V_i=O(\sqrt b)\) for \(i=2,3\). Its product with (7) is \(o(G^2\kappa^2)\). This proves (5).

Let \(U_j=D_j\mathcal T(0)\), \(S_j=\operatorname{Tr}_1 U_j\), \(R_j=U_j-P\otimes S_j\). We use the differentiated equations S(11). The estimates S(10) and S(12) still hold. In particular
\[
 \|S_j\|\lesssim\varepsilon\sqrt{LX},\qquad
 \|R_j\|\lesssim\varepsilon\sqrt{LY},\qquad
 \|\mathcal D(P\otimes Z,U_j)\|\lesssim\varepsilon\sqrt Y\,\|Z\|.
\]
As \(d/L\to0\) and \(\mathcal F(0)=o(L)\), the fixed point and inverse argument S(14)–(15) applies. Indeed
\[
 \Sigma=\widetilde{\mathcal B}\Sigma+\mathcal D(R,R)+\mathcal F(0),\qquad
 (\gamma-1)\alpha=d-\operatorname{tr}(W\mathcal F(0))=O(G^2).
 \tag{8}
\]
In particular \(\gamma\to1\). For \(c_j=\operatorname{tr}(WS_j)/\alpha\), one has \(c_j=O(\varepsilon\kappa)\) and
\[
 \|S_j-c_j\Sigma\|=o(\sqrt{L{\cal K}}).
\]
To verify the latter, apply the inverse estimate S(15) as in S(16). The five terms in its upper bound are now \(o(L)\), \(o(G^2\kappa)\), \(O(\varepsilon L\sqrt Y)\), \(O(\varepsilon G\sqrt{LY})\), and \(O(\varepsilon\kappa G^2)\), using (5), (8).

The exact identity S(17) now gives the two-sided estimate
\[
 \mathcal D_W(U_j,U_j)+\operatorname{tr}(W\mathcal C_j S_j)
       =o({\cal K}).
\]
In fact \(\|R_j-c_j R\|_W=o(G\kappa)\), the terms with \(S_j-c_j\Sigma\) cost \(o(\sqrt{L{\cal K}}) O(1+\varepsilon\sqrt Y)=o({\cal K})\), and (5) bounds the last two terms there. Hence the second equation in S(11) yields
\[
 \operatorname{tr}W\big(2\mathcal D(T,T')+\mathcal C_0\Sigma'-\Sigma'\big)=o({\cal K}).
 \tag{9}
\]
Before pairing, the norm of the matrix inside the parentheses is \(o(X)\). This uses S(12) and \(LY/X\to0\). The same fixed point argument as in S after (19) gives
\[
 \|\Sigma-c\Sigma'\|=o(L),\qquad c=\alpha/\beta,\qquad c\sim L/X,
\]
where \(\sim\) denotes ratio tending to one.

Expand (9) using (8) and complete the square as in J(16). Dividing by \(\beta/\alpha\) gives
\[
 \operatorname{tr}(W\mathcal F(0))
  = \|R-c R'\|_W^2+c^2\mathcal D_W(T',T')+o(G^2).
 \tag{10}
\]
In this step the term \(2\mathcal D_W(P\otimes(\Sigma-c\Sigma'),T')=o(LY)\) in the unscaled equation costs \(o({\cal K})\), by (2).

## Effective derivative

The exact curvature simplifies at \(H(0)=I\). Put \(N_{ki}=Q_iQ_k^\dagger\), as a tensor with second-factor matrix entries. The identity \(g=(\det H)H^{-1}\) gives
\[
 g^{-1}\partial_i g=(\partial_i\log\det H)I-(\partial_i H)H^{-1}.
\]
The coefficient of \(dz_i\wedge d\bar z_k\) in \(aR_g(0)\) is consequently
\[
 L_0(T_{ki}+N_{ki}),\qquad L_0(Z)=(\operatorname{tr}Z)I-Z .
\]
In the error convention of S(5) the curvature-square contribution at zero is
\(2\mathcal D(T,N)+\mathcal D(N,N)\). Separating \(T=P\otimes\Sigma+R\), the term \(2\mathcal D(P\otimes\Sigma,N)\) belongs to \(\mathcal C_0\Sigma\). The remaining curvature part of \(\mathcal F(0)\) is
\[
 2\mathcal D(R,N)+\mathcal D(N,N)
        =\mathcal B(Q_1 Q_1^\dagger)+o(G^2).
\]
Indeed \(N_{11}=Q_1Q_1^\dagger\), the cross blocks of \(N\) are \(O(G\sqrt b)\), and the transverse blocks \(O(b)\). The corresponding cross and transverse bounds of \(R\) are \(O(G)\) and \(O(1)\). The wedge eliminates every product of two \(11\) blocks. This leaves only \(2\mathcal D(T,P\otimes N_{11})\) up to \(o(G^2)\).

The metric part of the error has the opposite sign. To evaluate it, write \(H\) in blocks \(H_{11},\ell=\Pi H e,\ H_T=\Pi H\Pi\) and let \(\operatorname{adj}_2\) be the linear adjugate of two by two matrices. The transverse block of \(g\) is
\[
 g_T=\operatorname{adj}_2(H_{11}H_T-\ell\ell^\dagger).
\]
Balance gives \(e^\dagger Q_1=O(\sqrt b)\), since each entry in this row is minus a sum of transverse first derivatives. Hence \(\sqrt a\,\partial_1\ell=v\) and \(\sqrt a\,\partial_{\bar1}\ell=O(\sqrt b)\). The quadratic part of \(a\partial_1\partial_{\bar1}g_T(0)\) is
\(-\operatorname{adj}_2(vv^\dagger)+o(G^2)\). Applying the star in \(-a*_I i\partial\bar\partial\omega\) contributes another \(-\operatorname{adj}_2\) on that block, giving \(vv^\dagger+o(G^2)\) on the **left** of the equation, extended by zero on \(e\). All other quadratic metric terms contain a transverse derivative. Thus
\[
 \mathcal F(0)=\mathcal B(Q_1 Q_1^\dagger)-vv^\dagger+o(G^2).
 \tag{11}
\]
As \(\widetilde{\mathcal B}^{*} W=\gamma W,\ \gamma\to1,\ \|\mathcal C_0\|=o(1)\), the \(vv^\dagger\) component cancels after pairing. The first row of \(Q_1\) is \(O(\sqrt b)\), so
\(Q_1Q_1^\dagger=vv^\dagger+Q_T Q_T^\dagger+o(G^2)\).
Combining (10) and (11) proves
\[
 \boxed{\quad
 \operatorname{tr}(W Q_T Q_T^\dagger)
   =\underbrace{\|R-c R'\|_W^2+c^2\mathcal D_W(T',T')}_{Z}
          +o(G^2).
 \quad}
 \tag{12}
\]

## Size of the angular expression

We claim \(Z\asymp D\). The upper bound follows from \(\|R'\|_W^2\lesssim XY\), \(|\mathcal D_W(T',T')|\lesssim XY\) and \(d\asymp D_*\). For the lower bound let \(z\) be the transverse cross block of \(A'\). The proof of S(20) gives
\[
 \mathcal D_W(T',T')\ge
        2((X-Y)Y-|z|^2)-o(XY),\qquad |z|^2\le(X-Y)Y .
\]
Also \(\|R-cR'\|_W^2\ge c_0 c^2 |z|^2\) by the partial trace in the second factor, since \(e\) is a principal eigenvector of the signed \(A\). As \(Y/X\to0\), the two lower bounds give \(Z\gtrsim c^2XY\). Finally
\[
 d\le2\|R-cR'\|_W^2+2c^2\|R'\|_W^2
     \le 2Z+O(c^2XY)\lesssim Z .
\]
This proves the claim.

## A logarithmic bound for the longitudinal column

We now show
\[
 \|v\|^2\lesssim b\varepsilon(1+\log L).
 \tag{13}
\]
We may assume \(L>2,\ b>0,\ \varepsilon>0\), since the even positive case is already excluded. Use the dimensionless frequencies \(k=\sqrt a\,p\), write \(k'=\Pi k\), and set
\[
 R_0^2=\frac{\varepsilon}{b(1+\log L)},\qquad
 R_1=\frac{\varepsilon L}{b R_0}.
\]
Then \(R_1/R_0=L(1+\log L)\). Use real smooth even cutoff functions in the two blocks of frequencies, equal to one in the unit ball and zero outside radius two, rescaled to the indicated radii. Every filtered first derivative at zero uses only the odd coefficients \(S_p\). Moreover balance gives \(S_pp=0\), so
\[
 |k_1|\,|S_pe|\le |k'|\operatorname{tr}|S_p|.
\]

* The part outside the transverse cutoff at \(R_0\) costs \(O(\varepsilon/R_0)\) by the transverse second error moment \(m_h=O(\varepsilon)\).
* After that cutoff, the part outside the longitudinal cutoff at \(R_1\) costs \(O(\varepsilon L/R_1)\) by \(L_h=O(\varepsilon L)\).
* For \(|k_1|\lesssim R_0,\ |k'|\lesssim R_0\), the smooth low-pass derivative costs \(O(b R_0)\) using the physical amplitude.
* For the intervening longitudinal scales, use a smooth dyadic partition, with the transverse cutoff fixed at \(R_0\). The conjugate of balance expresses \(\partial_{\bar1}H_{i1}\) as \(-\sum_{l=2,3}\partial_{\bar l} H_{il}\). Thus on each nonzero longitudinal band, to take \(\partial_1H_{i1}\) one may take these transverse derivatives and apply the multiplier \(\bar k_1/k_1\). The localized multiplier on the annulus has bounded convolution norm on \(L^\infty\), uniformly in that scale. Hence the cost is \(O(bR_0)\) per band.

For the last two steps, the inverse Fourier transform of a fixed smooth compactly supported multiplier is integrable. Rescaling the real coordinates independently in the two blocks preserves its \(L^1\) norm. The convolution acts on the periodic lift, with the same bound on every lattice. Differentiating the low-pass convolution kernel contributes the indicated frequency factor \(R_0\). Summing over \(O(1+\log L)\) bands gives
\[
 |v|\lesssim\varepsilon/R_0+\varepsilon L/R_1+
             b R_0(1+\log L)\lesssim\sqrt{b\varepsilon(1+\log L)} ,
\]
as asserted.

Also, by the same balance identity and Cauchy–Schwarz over all frequencies,
\[
 |v|^2\le
 \left(\sum_{p\ne0}|k'|\operatorname{tr}|S_p|\right)^2
 \le m_h\sum_{p\ne0}\operatorname{tr}|S_p|
 \lesssim \varepsilon\sum_{p\ne0}\operatorname{tr}|S_p|.
\]
This gives the stated minimum refinement of (13).

Now \(G^2=\|Q_T\|_{\rm HS}^2+|v|^2+O(b)\). From (12), \(Z\asymp D\), the uniform comparability of \(W\) to \(I\), and (13),
\[
 G^2\lesssim D+b\varepsilon(1+\log L)+o(G^2).
\]
This proves (3). Under the additional growth condition of (4), the error \(o(G^2)\) in (12) is \(o(D)\), so both bounds in (4) follow.

## Relation to a slowly varying contribution

At the transverse frequency scale \(\kappa=\sqrt{X/L}\), asymptotic to the root mean square frequency of the positive second-moment measure, the longitudinal gradient is approximately constant in the following precise sense. In scaled real coordinates, on a box of transverse radius \(1/\kappa\) and longitudinal radius \(1/(\sqrt L\,\kappa)\), it varies by at most
\[
 O(\sqrt L/\kappa)=O(G/\sqrt Y)=o(G).
\]
Indeed the mixed derivatives are \(O(\sqrt L)\) and longitudinal second derivatives \(O(L)\) everywhere by the Fourier sums. Moreover the part of its value at zero from frequencies with
\[
 |k'|\ge\kappa/\sqrt Y
\]
has norm \(O(\varepsilon G)\) since Cauchy–Schwarz gives
\[
 \sum_{|k'|\ge\kappa/\sqrt Y}|k_1|\,\operatorname{tr}|S_p|
 \le \sqrt{L_hm_h}\,\frac{\sqrt Y}{\kappa}
 \lesssim \varepsilon G.
\]
Its part from \(|k_1|\ge L/G\) also costs \(O(\varepsilon G)\) by the longitudinal second error moment. Equation (12) therefore identifies a contribution to the fourth-moment obstruction coming from a slower gradient. The bounds leave open a regime where its effective size matches the angular expression. They do not show that such a sequence exists.

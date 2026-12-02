# Source reveal and the marked information deficit

**Status.** Exact probability identities for the original sourced current law, followed by a sharp nonlinear passage from a conditional connection certificate to the unrevealed information deficit. Revealing an original-law record increases the expected Shannon deficit by a computable mutual-information term. Its value cannot be treated as free geometric progress. Nevertheless, a positive order-\(R\) lower bound for a source-weighted conditional certificate deficit would imply one for the unrevealed deficit, with an explicit quadratic corollary. No such critical lower bound is established here.

## 1. The source channel before and after a reveal

Work first in a finite free volume \(\Gamma\), at zero field and \(\beta=\beta_c\), with fixed endpoints \(\mathbf a=(a,b,c,d)\) and the original independent current source pairs \(ac\mid bd\). Let \(J\) be the indicator that the two source components join in their full union, and write
\[
p=\mathbf P(J=1).
\]
All probabilities below refer to this unchanged current law, enlarged only by the explicitly independent auxiliary randomness.

Assign independent fair colors to the connected components of the full union. The source colors satisfy \(X_c=X_a\) and \(X_d=X_b\). The two-anchor marginal is
\[
P_p(x,y)
=\frac p2\mathbf1_{\{x=y\}}+\frac{1-p}{4},
\qquad x,y\in\{0,1\}.
\tag{SR1}
\]
A convenient realization is to draw two fresh independent fair bits \(U,V\), independent of the entire current and auxiliary record, and set
\[
X_a=U,\qquad X_b=U\mathbin\oplus E,\qquad E=(1-J)V.
\tag{SR2}
\]
This realizes exactly the source-color marginal, whether or not other components have also been colored.

Let \(\mathcal H\) be any record generated under the original current law and its independent auxiliary couplings, without access to the fresh color bits. It may disclose part or all of the current configuration. Define
\[
p_{\mathcal H}=\mathbf E[J\mid\mathcal H].
\]
Then \(P_{X_aX_b\mid\mathcal H}=P_{p_{\mathcal H}}\) and \(p=\mathbf E p_{\mathcal H}\). Both one-site color marginals remain fair, even after this reveal.

Use base-two entropy, and put
\[
j(p):=D(P_p\Vert P_0)
=I_{P_p}(X_a;X_b)
=1-h_2\!\left(\frac{1-p}{2}\right).
\tag{SR3}
\]
Here \(P_0\) is the uniform law on the four color pairs and \(h_2\) is binary entropy. Direct differentiation gives
\[
j'(p)=\frac{\operatorname{artanh}p}{\ln2},\qquad
j''(p)=\frac1{(1-p^2)\ln2}\quad(0\le p<1),
\]
and hence
\[
\boxed{
\frac{p^2}{2\ln2}\le j(p)\le p,\qquad 0\le p\le1.
}
\tag{SR4}
\]
The lower bound follows by integrating \(j''\ge1/\ln2\), with \(j(0)=j'(0)=0\). The upper bound is the chord bound for the convex function \(j\), since \(j(0)=0,j(1)=1\).

## 2. Exact cost of disclosing the record

**Proposition 1 (reveal identity).**
\[
\boxed{
\mathbf E\,j(p_{\mathcal H})-j(p)
=I(\mathcal H;X_a,X_b)
=I(\mathcal H;E).
}
\tag{SR5}
\]

*Proof.* The relative-entropy chain rule against the fixed reference \(P_0\) gives
\[
\begin{aligned}
\mathbf E D(P_{X_aX_b\mid\mathcal H}\Vert P_0)
&=D(P_{X_aX_b}\Vert P_0)
 +I(\mathcal H;X_a,X_b).
\end{aligned}
\]
This is (SR5)'s first equality. By (SR2), the invertible transformation \((X_a,X_b)\mapsto(U,E)\) preserves the information about \(\mathcal H\), and \(U\) is independent of the joint pair \((\mathcal H,E)\). Therefore \(I(\mathcal H;U,E)=I(\mathcal H;E)\). \(\square\)

The extra term is information about the *color equality bit*, not about the arbitrary absolute color. It is nonnegative and obeys the sharp bound
\[
\boxed{
0\le I(\mathcal H;E)\le p-j(p).
}
\tag{SR6}
\]
Indeed, (SR4) gives \(\mathbf E j(p_{\mathcal H})\le\mathbf E p_{\mathcal H}=p\). Equivalently, the Markov relation \(\mathcal H\to J\to E\) gives
\[
I(\mathcal H;E)\le I(J;E)
=h_2((1-p)/2)-(1-p)=p-j(p).
\]
Equality in the upper bound holds when the record discloses \(J\), for example under a full configuration reveal.

More generally, let \(\mathcal F\subseteq\mathcal G\) be nested disclosed sigma-fields, both independent of the fresh color seeds in the sense above. Then
\[
p_{\mathcal F}=\mathbf E[p_{\mathcal G}\mid\mathcal F],
\]
so convexity and the conditional chain rule yield
\[
\boxed{
\mathbf E j(p_{\mathcal G})
-\mathbf E j(p_{\mathcal F})
=I(\mathcal G;E\mid\mathcal F)\ge0.
}
\tag{SR7}
\]
Thus finer revelation monotonically increases the expected conditional deficit. With no reveal its value is \(j(p)\); after disclosing \(J\) its value is \(p\). This increase is exactly accounted for by disclosed information.

## 3. The geometric consequence at fixed endpoints

Use the Shannon information width and marked deficit derived in [marked-information-deficit.md](marked-information-deficit.md). For the fixed placement \(\mathbf a\), let
\[
S(\mathbf a)=|a-c|+|b-d|,\qquad
W_4(\mathbf a)=W(\{a,b,c,d\}),\qquad
g(\mathbf a)=S(\mathbf a)-W_4(\mathbf a).
\]
Assume the selected crossed geometry has \(g(\mathbf a)>0\). If \(\mathcal W_1(P_p;\mathbf a)\) denotes the four-source Shannon information width, that note proves
\[
\Delta(\mathbf a)
:=S(\mathbf a)-\mathcal W_1(P_p;\mathbf a)
=g(\mathbf a)j(p).
\tag{SR8}
\]
In particular, the geometric factor is fixed by the endpoint record. It is not created by conditioning on a successful connection.

Define the average conditional deficit after revealing \(\mathcal H\) by
\[
\Delta^{\rm rev}(\mathbf a;\mathcal H)
:=g(\mathbf a)\mathbf E j(p_{\mathcal H}).
\]
Then (SR5) gives the exact identity
\[
\boxed{
\Delta^{\rm rev}(\mathbf a;\mathcal H)
=\Delta(\mathbf a)+g(\mathbf a)I(\mathcal H;E).
}
\tag{SR9}
\]
The average width of the conditional color laws and the width of their mixture therefore differ. A reveal is not a local stochastic map applied separately to the two undisclosed anchor colors: the revealed data can carry information about their dependence.

There is no uniform positive constant \(c\) for which
\(\Delta(\mathbf a)\ge c\,\Delta^{\rm rev}(\mathbf a;\mathcal H)\)
holds for all source-channel probabilities. For the exact example \(\mathcal H=J\),
\[
\Delta^{\rm rev}=g p,\qquad
\Delta=g j(p)=\frac{g p^2}{2\ln2}+O(gp^4),
\]
and their ratio tends to zero as \(p\downarrow0\). This example involves no discarded record or changed source normalizer.

## 4. A rooted certificate is a separate normalized channel

The [rooted target-set decoder](rooted-target-set-decoder.md) provides, under its legitimate red-plus-completion and auxiliary blue FK reveal, a conditional direct-hit probability \(q_{\mathcal H}\). Its event is sufficient for full source joining, so
\[
0\le q_{\mathcal H}\le p_{\mathcal H}\le1.
\tag{SR10}
\]
It need not be the exact full joining probability.

To assign a Shannon deficit to this certificate, define a **separate synthetic source channel**: conditionally on \(\mathcal H\), draw a Bernoulli variable with parameter \(q_{\mathcal H}\), independently of fresh fair color seeds, and use (SR2) with that variable in place of \(J\). Its conditional two-anchor law is \(P_{q_{\mathcal H}}\). This is a normalized probability construction for the certificate. It is not an assertion that these colors coincide with the actual native parity or full-union component colors.

Its revealed deficit is
\[
A(\mathbf a)
:=g(\mathbf a)\mathbf E j(q_{\mathcal H}).
\]
Since \(j\) is increasing,
\[
A(\mathbf a)\le\Delta^{\rm rev}(\mathbf a;\mathcal H).
\tag{SR11}
\]
This alone does not compare \(A\) linearly with the unrevealed \(\Delta\). The correct lower conversion follows from the unchanged conditional expectations:
\[
\begin{aligned}
j(p)
&\ge j(\mathbf E q_{\mathcal H})\\
&\ge \frac{(\mathbf E q_{\mathcal H})^2}{2\ln2}\\
&\ge \frac{(\mathbf E j(q_{\mathcal H}))^2}{2\ln2}.
\end{aligned}
\]
The same inequalities also give \(p\ge\mathbf E j(q_{\mathcal H})=A/g\). Monotonicity of \(j\) therefore gives the sharper nonlinear form
\[
\boxed{
\Delta(\mathbf a)\ge
\;g(\mathbf a)\,
j\!\left(\frac{A(\mathbf a)}{g(\mathbf a)}\right)
\ge
\frac{A(\mathbf a)^2}{2g(\mathbf a)\ln2}.
}
\tag{SR12}
\]
The mixture of the synthetic conditional channels is exactly \(P_{\mathbf E q_{\mathcal H}}\), whose information is at most that of \(P_p\). Its own revelation gap is another instance of (SR5), with independent synthetic color seeds.

The nonlinear lower bound in (SR12) is sharp for the class of normalized source channels and sound conditional certificates: take a full reveal \(\mathcal H=J\) and \(q_{\mathcal H}=J\). Then \(A/g=p\) and equality holds in its first inequality. This is a finite probability statement, not a sharpness claim for the critical Ising rooted-hit certificate.

If \(g(\mathbf a)\le C_gR\), a lower bound \(A(\mathbf a)\ge cR\) would imply
\[
\Delta(\mathbf a)\ge \frac{c^2}{2C_g\ln2}\,R.
\]
The conversion remains useful even though a linear inequality between the two deficits is false.

## 5. Source averaging with the original normalizer

Restore the prescribed endpoint coefficients \(w_R(\mathbf a)\ge0\), and define exactly as in the rooted certificate
\[
\mathcal N_{\Gamma,R}
=\sum_{\mathbf a}w_R(\mathbf a)G_\Gamma(a,c)G_\Gamma(b,d),
\qquad
\pi_{\Gamma,R}(\mathbf a)
=\frac{w_R(\mathbf a)G_\Gamma(a,c)G_\Gamma(b,d)}
       {\mathcal N_{\Gamma,R}}.
\tag{SR13}
\]
No reveal-dependent density appears in this endpoint prior. Let \(p_\Gamma(\mathbf a)\) be the original full joining probability and retain every conditional record \(\mathcal H\) at its original weight.

Assume \(g(\mathbf a)>0\) on the selected endpoint supports. Set
\[
\begin{aligned}
\mathscr D_{\Gamma,R}
&=\mathbf E_{\pi_{\Gamma,R}}
       [g(\mathbf a)j(p_\Gamma(\mathbf a))],\\
\mathscr A_{\Gamma,R}
&=\mathbf E_{\pi_{\Gamma,R}}
       [g(\mathbf a)\mathbf E(j(q_{\mathcal H})\mid\mathbf a)],\\
\overline g_{\Gamma,R}
&=\mathbf E_{\pi_{\Gamma,R}}g(\mathbf a).
\end{aligned}
\tag{SR14}
\]
The same averaging applied to (SR9) gives
\[
\mathscr D^{\rm rev}_{\Gamma,R}-\mathscr D_{\Gamma,R}
=\mathbf E_{\pi_{\Gamma,R}}
 [g(\mathbf a)I(\mathcal H;E\mid\mathbf a)].
\tag{SR15}
\]
Here the information on the right is computed separately at each endpoint tuple before averaging. This avoids silently mixing color channels placed at different sites.

Weighted Jensen applied to (SR12), followed by (SR4), proves
\[
\boxed{
\mathscr D_{\Gamma,R}\ge
\overline g_{\Gamma,R}\,
j\!\left(\frac{\mathscr A_{\Gamma,R}}
               {\overline g_{\Gamma,R}}\right)
\ge
\frac{\mathscr A_{\Gamma,R}^{\,2}}
     {2\ln2\,\overline g_{\Gamma,R}}.
}
\tag{SR16}
\]
Indeed, writing \(c(\mathbf a)=\mathbf E[j(q_{\mathcal H})\mid\mathbf a]\), the probability measure with weights \(\pi_{\Gamma,R}(\mathbf a)g(\mathbf a)/\overline g_{\Gamma,R}\) gives
\[
\mathbf E_\pi[g j(c)]
\ge\overline g_{\Gamma,R}\,
j\!\left(\frac{\mathbf E_\pi[g c]}{\overline g_{\Gamma,R}}\right).
\]
The quadratic inequality can also be checked directly by weighted Cauchy--Schwarz:
\[
\mathbf E_\pi[g c^2]\,
\mathbf E_\pi g
\ge(\mathbf E_\pi[g c])^2.
\]
This proves (SR16) under the unchanged endpoint prior without selecting favorable source tuples. Its nonlinear form is again sharp in the abstract class: choose the same \(p\) at every endpoint tuple and disclose \(J\), with \(q_{\mathcal H}=J\).

If \(g(\mathbf a)\le C_gR\) on these supports, the full source-weighted joining probability also satisfies the direct bound
\[
\boxed{
\overline p_{\Gamma,R}
:=\mathbf E_{\pi_{\Gamma,R}}p_\Gamma(\mathbf a)
\ge\frac{\mathscr A_{\Gamma,R}}{C_gR}.
}
\tag{SR17}
\]
This uses \(j(q_{\mathcal H})\le q_{\mathcal H}\le p_{\mathcal H}\), not an information inequality in the wrong direction. The exact switching normalization remains
\[
-\frac12\sum_{\mathbf a}w_R(\mathbf a)U_{4,\Gamma}(\mathbf a)
=\mathcal N_{\Gamma,R}\overline p_{\Gamma,R}.
\tag{SR18}
\]

Use the prescribed free-volume limit at fixed \(R\) first. Write
\[
\mathscr A_R^*
=\limsup_{\Gamma\uparrow\mathbb Z^3}\mathscr A_{\Gamma,R}.
\]
For the retained profiles and their established fixed-\(R\) source limits, (SR16)--(SR18) imply on the inherited SQ scales where the Wick comparison is available
\[
\mathscr D_R\ge
\overline g_R\,j\!\left(\frac{\mathscr A_R^*}{\overline g_R}\right)
\ge
\frac{(\mathscr A_R^*)^2}{2\ln2\,\overline g_R},
\qquad
\mathfrak B_R(\varphi)\ge
w_*\frac{\mathscr A_R^*}{C_gR}.
\tag{SR19}
\]
The positive \(w_*\) is the previously paid Wick-normalization fraction for these same profiles and SQ scales. No limit of the conditional certificate itself is presumed. If \(\overline g_R\le C_gR\), a positive \(\limsup_R\mathscr A_R^*/R\) along those scales would yield positive subsequential deficits in (SR19).

This reduces the legitimate use of reveals to a precise question: can the original critical source law support a positive order-\(R\) expectation of \(g\,j(q_{\mathcal H})\)? The identities above neither establish that bound nor extract it from the geometric size of the revealed source component. They show exactly how such a bound, if proved, would survive removal of the reveal.

## Proof audit

All statements follow from the explicit two-bit construction, the relative-entropy chain rule, convexity of \(j\), weighted Jensen, and weighted Cauchy--Schwarz. The source application uses only the sufficient-event property and unchanged weights proved in [rooted-target-set-decoder.md](rooted-target-set-decoder.md), together with the geometric identity in [marked-information-deficit.md](marked-information-deficit.md). No critical exponent, numerical experiment, or additional regularity of the infinite-volume target bundle is assumed.


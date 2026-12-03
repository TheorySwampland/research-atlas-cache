# The cycle-rank price of the backbone relay

**Status.** Exact finite-volume identification of the improved relay law, a lower certificate with an explicit cycle-weighted second moment, and an exact lattice-subgraph obstruction to a uniform comparison with the squared Ising two-point function. The original endpoint and native-backbone weights are retained. The remaining critical estimate is not proved.

## 1. The normalized relay

Use the strengthened whole-graph probe in [the source-transfer note](backbone-source-transfer.md), (BP1a)--(BP7). On a finite free graph \(\Gamma=(V,E)\), put \(t=\tanh\beta_c\). Its independent relay is
\[
\omega=\eta_0\cup\zeta,\qquad
\mathcal L(\eta_0)(\eta)=
 \frac{t^{|\eta|}\mathbf1_{\{\partial\eta=\varnothing\}}}
      {\mathcal Z_\Gamma(t)},\qquad
\zeta\sim\operatorname{Ber}(t^2)^{\otimes E},
\tag{RC1}
\]
where
\[
\mathcal Z_\Gamma(t)=
 \sum_{\partial\eta=\varnothing}t^{|\eta|}.
\]
Write \(\mathsf Q_\Gamma\) for this relay law. It has one sourceless native parity and the full two-current even completion. It is not the law \(\mathsf D_\Gamma\) of the support union of two independent sourceless integer currents: the latter has two independent native parities and the same completion parameter \(t^2\).

Let \(\nu_{\Gamma,R}\) be the original endpoint law together with two independent actual native source backbones \(\lambda:a\to c\) and \(\gamma:b\to d\). Explicitly, with \(C=C_{13,\Gamma,R}C_{24,\Gamma,R}\),
\[
\nu_{\Gamma,R}(a,b,c,d,\lambda,\gamma)
=\frac{\prod_{i=1}^4 f_{i,R}(x_i)
        \rho_\Gamma^{ac}(\lambda)\rho_\Gamma^{bd}(\gamma)}{C}.
\tag{RC2}
\]
This is a probability law because each backbone weight sums to its corresponding two-point function. No success conditioning is present.

For fixed paths, let
\[
E_{\lambda,\gamma}=
 \{\lambda\leftrightarrow\gamma
       \text{ in }\lambda\cup\gamma\cup\omega\}.
\]
Since each path is connected, this event is equivalent to the existence of a single \(\omega\)-component meeting both vertex sets, including their intersection as a trivial connection. Define
\[
\bar u_{\Gamma,R}=
 \mathbb E_{\nu_{\Gamma,R}}\mathsf Q_\Gamma(E_{\lambda,\gamma}).
\]
The already-proved source transfer gives
\[
\bar p_{\Gamma,R}
 \ge\tfrac12(\bar u_{\Gamma,R}+\mathfrak d_{\Gamma,R})
 \ge\tfrac12\bar u_{\Gamma,R},
\tag{RC3}
\]
where \(\mathfrak d_{\Gamma,R}\) is the original weighted deletion gap. Everything below estimates this specific, already-priced probe.

## 2. Exact cycle-rank tilt

For a spanning occupied graph \(\omega\), let
\[
\mathfrak c(\omega)=|E(\omega)|-|V|+k(\omega)
\]
be its binary cycle-space dimension; \(k\) counts isolated vertices as components. Then
\[
\boxed{\quad
\mathsf D_\Gamma(\omega)
 =\frac{2^{\mathfrak c(\omega)}}{\mathcal Z_\Gamma(t)}
       \mathsf Q_\Gamma(\omega).
\quad}
\tag{RC4}
\]
This finite-graph identity also appears in the weight calculation in the proof of [Klausen, Theorem 4.1][KLA]. Here is a direct parity derivation.

For a fixed \(\omega\), (RC1) gives
\[
\mathsf Q_\Gamma(\omega)=
\frac{(1-t^2)^{|E\setminus\omega|}}{\mathcal Z_\Gamma(t)}
\sum_{\substack{\xi\subseteq\omega\\\partial\xi=\varnothing}}
 t^{|\xi|}t^{2|\omega\setminus\xi|}.
\tag{RC5}
\]
For the double current, sum instead over two even native parities \(\eta_1,\eta_2\subseteq\omega\), and set \(\xi=\eta_1\mathbin\triangle\eta_2\). On an open edge, the combined native/completion weight is \(t\) when exactly one parity uses it; it is \(t^2\) both when neither uses it and completion opens it, and when both use it. Thus for a given \(\xi\), every choice of even \(\eta_1\subseteq\omega\), with \(\eta_2=\eta_1\mathbin\triangle\xi\), has the same edge weight. There are exactly \(2^{\mathfrak c(\omega)}\) such choices. The two parity partition functions supply \(\mathcal Z_\Gamma(t)^2\), proving (RC4).

In particular, the normalized density and its inverse are
\[
\boxed{\quad
L_\Gamma(\omega):=
 \frac{d\mathsf Q_\Gamma}{d\mathsf D_\Gamma}(\omega)
 =\mathcal Z_\Gamma(t)2^{-\mathfrak c(\omega)},
\qquad \mathbb E_{\mathsf D_\Gamma}L_\Gamma=1.
\quad}
\tag{RC6}
\]
Equivalently,
\[
\mathbb E_{\mathsf D_\Gamma}2^{-\mathfrak c}
 =\mathcal Z_\Gamma(t)^{-1},\qquad
\mathsf Q_\Gamma(A)=
 \frac{\mathbb E_{\mathsf D_\Gamma}
       [2^{-\mathfrak c}\mathbf1_A]}
      {\mathbb E_{\mathsf D_\Gamma}2^{-\mathfrak c}}.
\tag{RC7}
\]
The missing second native parity has an exact combinatorial price: double-current supports are reweighted by the inverse number of their even subgraphs. Counting this multiplicity without its normalization would change the relay law.

## 3. What the squared two-point function pays

Double-current switching gives
\(\mathsf D_\Gamma(x\leftrightarrow y)=G_\Gamma(x,y)^2\).
For a pair with positive correlation, (RC7) therefore says exactly
\[
\boxed{\quad
\mathsf Q_\Gamma(x\leftrightarrow y)
 =G_\Gamma(x,y)^2
   \frac{\mathbb E_{\mathsf D_\Gamma}
          [2^{-\mathfrak c}\mid x\leftrightarrow y]}
        {\mathbb E_{\mathsf D_\Gamma}2^{-\mathfrak c}}.
\quad}
\tag{RC8}
\]
The conditional cycle-rank factor cannot be discarded in a lower bound. The elementary coupling obtained by adding a second independent native parity gives only
\[
\mathsf Q_\Gamma(x\leftrightarrow y)
 \le\mathsf D_\Gamma(x\leftrightarrow y)=G_\Gamma(x,y)^2.
\tag{RC9}
\]
On a tree there are no native cycles and (RC9) is an equality. Thus a tree relay no longer diagnoses a loss after retaining the full completion in (RC1). Cycles do diagnose a loss, as the next exact calculation shows.

## 4. A square-chain obstruction

Consider a simple cycle with \(m\) edges and two poles splitting it into arcs of lengths \(k\) and \(m-k\), all at the same \(t\in(0,1)\). Its native even parity is empty or the full cycle. Consequently
\[
\begin{split}
G(x,y)&=\frac{t^k+t^{m-k}}{1+t^m},\\
\mathsf Q(x\leftrightarrow y)
 &=\frac{t^m+t^{2k}+t^{2(m-k)}-t^{2m}}{1+t^m}.
\end{split}
\tag{RC10}
\]
The second formula conditions on the native parity; when it is empty, either of the two disjoint arcs must be fully open in Bernoulli-\(t^2\) completion. Subtraction gives
\[
G(x,y)^2-\mathsf Q(x\leftrightarrow y)
 =\frac{t^m(1-t^{2k})(1-t^{2(m-k)})}{(1+t^m)^2}>0.
\tag{RC11}
\]

Take a square with opposite poles, so \(m=4,k=2\). Then
\[
G_\square(x,y)=\frac{2t^2}{1+t^4},\qquad
\mathsf Q_\square(x\leftrightarrow y)
 =\frac{3t^4-t^8}{1+t^4},
\]
and
\[
\kappa(t):=
\frac{\mathsf Q_\square(x\leftrightarrow y)}{G_\square(x,y)^2}
=\frac{3+2t^4-t^8}{4}
=1-\frac{(1-t^4)^2}{4}<1.
\tag{RC12}
\]

Join \(N\) such squares in series at their opposite corner poles. This is a nearest-neighbor lattice subgraph of maximum degree four: the successive articulation vertices may be placed at \((j,j,0)\), with the two other vertices of square \(j\) at \((j+1,j,0)\) and \((j,j+1,0)\). Its cycle space is the direct sum of the individual square cycle spaces. Native parity and completion therefore factor across blocks. Zero-field spin correlation also factors at each articulation vertex. For the two terminal vertices \(x_0,x_N\),
\[
\boxed{\quad
\frac{\mathsf Q_{\Gamma_N}(x_0\leftrightarrow x_N)}
     {G_{\Gamma_N}(x_0,x_N)^2}
 =\kappa(t)^N\longrightarrow0.
\quad}
\tag{RC13}
\]
This rules out a positive graph-uniform constant in a lower comparison \(\mathsf Q_\Gamma(x\leftrightarrow y)\ge cG_\Gamma(x,y)^2\), even on bounded-degree subgraphs of \(\mathbb Z^3\), and even when all present edges have the actual numerical coupling \(\beta_c(\mathbb Z^3)\). It is not an assertion about the frequency of such geometry under the original critical full-lattice source law. It does not rule out a full-lattice estimate using additional geometry, nor a lower estimate for the original-prior two-backbone probe.

## 5. An original-law moment certificate

The cycle price can be retained while using the exactly known double-current two-point function in the first moment. Sample the record from \(\nu_{\Gamma,R}\) and, independently, \(\omega\sim\mathsf D_\Gamma\). Choose nonnegative finite coefficients \(a_{xy}\) as functions only of the endpoint and backbone record, for \(x\in V(\lambda),y\in V(\gamma)\), and set
\[
X=\sum_{x\in V(\lambda),\,y\in V(\gamma)}
       a_{xy}\mathbf1_{\{x\leftrightarrow y\text{ in }\omega\}}.
\tag{RC14}
\]
An intersection point uses \(x=y\), with its connection indicator equal to one. Always \(\{X>0\}\subseteq E_{\lambda,\gamma}\), and
\[
M_{\Gamma,R}:=\mathbb E_{\nu,\mathsf D}X
 =\mathbb E_{\nu}
    \sum_{x,y}a_{xy}G_\Gamma(x,y)^2.
\tag{RC15}
\]
The coefficients must not be chosen after seeing the relay configuration; that would invalidate the last equality.

Since \(\bar u_{\Gamma,R}=\mathbb E_{\nu,\mathsf D}
[L_\Gamma\mathbf1_E]\), Cauchy--Schwarz gives
\[
(\mathbb E_{\nu,\mathsf D}X)^2
\le \mathbb E_{\nu,\mathsf D}[L_\Gamma\mathbf1_E]\,
    \mathbb E_{\nu,\mathsf D}[X^2/L_\Gamma].
\]
Combining with (RC3) proves the paid lower certificate
\[
\boxed{\quad
\bar p_{\Gamma,R}\ge
\frac12\frac{M_{\Gamma,R}^2}
 {\mathbb E_{\nu,\mathsf D}[X^2/L_\Gamma]}
=\frac{\mathcal Z_\Gamma(t)}2
  \frac{M_{\Gamma,R}^2}
       {\mathbb E_{\nu,\mathsf D}[2^{\mathfrak c(\omega)}X^2]}.
\quad}
\tag{RC16}
\]
The ratio is set to zero when its numerator vanishes. The deletion contribution \(\mathfrak d_{\Gamma,R}/2\) in (RC3) can also be retained. All quantities in (RC16) are under the original record weights (RC2); replacing them by a successful-backbone law is not allowed.

The numerator now has the familiar squared-correlation kernel. Its denominator has an explicit positive cycle-rank weight. The ordinary double-current second moment \(\mathbb E X^2\) is not an upper bound for \(\mathbb E[X^2/L_\Gamma]\), and cannot replace it without a separate estimate. This is the precise cost of using double-current connection identities for the one-parity relay.

There is also an exact event-level form:
\[
\bar u_{\Gamma,R}
=\mathbf P_{\nu,\mathsf D}(E)\,
 \frac{\mathbb E_{\nu,\mathsf D}[2^{-\mathfrak c}\mid E]}
      {\mathbb E_{\mathsf D}2^{-\mathfrak c}},
\tag{RC17}
\]
when \(\mathbf P_{\nu,\mathsf D}(E)>0\). A bounded loss in this normalized conditional cycle moment would transfer a lower bound for the double-current probe. It has not been established for the critical original-prior backbone geometry.

## 6. Integrating the cycle price onto the port partition

The factor \(2^{\mathfrak c(\omega)}\) in (RC16) refers to the full finite graph, including cycles far from the two backbones. Its normalization must remain intact. The exact event identity (RC7) cancels an independent unused component through \(\mathbb E_{\mathsf D}L=1\). The raw importance second moment in (RC16) does not automatically share this cancellation: an unused component contributes \(\mathbb E_{\mathsf D}(1/L)\ge1\), generally strictly greater than one. In particular, \(\mathbb E_{\mathsf D}2^{\mathfrak c}\) is not generally equal to \(\mathcal Z\).

A rigorous way to remove irrelevant variance is to integrate the likelihood before taking the second moment. For any observation sigma-field \(\mathscr F\) containing the endpoint/backbone record and making \(X\) measurable, set
\[
L_{\mathscr F}=
 \mathbb E_{\nu,\mathsf D}[L_\Gamma\mid\mathscr F].
\tag{RC18}
\]
Applying Cauchy--Schwarz to \(\{X>0\}\), which still implies the relay joining event, gives the stronger certificate
\[
\boxed{\quad
\bar p_{\Gamma,R}\ge\frac12
  \frac{M_{\Gamma,R}^2}
       {\mathbb E_{\nu,\mathsf D}[X^2/L_{\mathscr F}]},
\qquad
\mathbb E[X^2/L_{\mathscr F}]
 \le\mathbb E[X^2/L_\Gamma].
\quad}
\tag{RC19}
\]
The second inequality is conditional Jensen for \(z\mapsto1/z\), using the measurability of \(X\). An actually independent unused component cancels in \(L_{\mathscr F}\) provided \(\mathscr F\) does not observe it, as with the port observation below. No arbitrary spatial exterior is declared independent.

A natural exact observation is the connectivity partition induced by \(\omega\) on the ports \(V(\lambda)\cup V(\gamma)\), together with the endpoint/backbone record. It determines every indicator in (RC14), and, for disjoint paths, also the relay joining event. Its likelihood \(L_{\mathscr F}\) is the ratio of the relay and double-current port-partition probabilities, with every interior and exterior cycle already integrated out. This is a normalized port contraction, not a restriction of \(\mathfrak c\) to the ports.

For comparison, the marginal density on an observed edge set \(W\) is exactly
\[
\frac{d\mathsf Q_{\Gamma,W}}{d\mathsf D_{\Gamma,W}}(\omega_W)
=\mathbb E_{\mathsf D_\Gamma}
       [L_\Gamma\mid\omega_W].
\tag{RC20}
\]
It is not obtained by replacing \(\mathfrak c(\omega)\) by the cycle rank of \(\omega_W\): exterior paths may join boundary components and change the cycle count. Formula (RC18) is the required normalized integration if a local tensor or port contraction is used.

Even a fixed number of port states does not bound this likelihood. In the square chain, retain only the two terminal ports and their connected/disconnected partition. On the connected state the density is exactly \(\kappa(t)^N\). Thus two port states already allow an exponentially small successful-state weight. A small boundary-state description cannot substitute for an estimate of its normalized coefficients.

## 7. The remaining normalized estimate

An exact interpolation expresses the cycle price in (RC17) without a bare extensive-rank estimate. On the unchanged record law \(\nu\), define
\[
\mathsf D_s(d\omega)=
 \frac{2^{-s\mathfrak c(\omega)}\mathsf D_\Gamma(d\omega)}
      {\mathbb E_{\mathsf D_\Gamma}2^{-s\mathfrak c}},
\qquad 0\le s\le1.
\]
Then \(\mathsf D_0=\mathsf D_\Gamma\) and \(\mathsf D_1=\mathsf Q_\Gamma\). Whenever the relay event has positive probability,
\[
\log\frac{\bar u_{\Gamma,R}}
               {\mathbf P_{\nu,\mathsf D}(E)}
=-(\ln2)\int_0^1
 \left(\mathbb E_{\nu,\mathsf D_s}
        [\mathfrak c\mid E]
             -\mathbb E_{\mathsf D_s}\mathfrak c\right)ds.
\tag{RC21}
\]
This follows by differentiating the logarithm of the tilted event probability; all sums are finite. An upper bound on this integrated conditional excess, together with a positive double-current probe probability, would give a positive relay probability. No such critical bound is proved here. Independent unused components cancel in the displayed excess, whereas correlated exterior contributions remain.

At fixed \(R\), first exhaust finite free graphs. The original joining probability converges through its spin-correlation switching formula, so for any allowed finite-volume coefficient choice,
\[
\bar p_R\ge\frac12\limsup_{\Gamma\uparrow\mathbb Z^3}
\frac{M_{\Gamma,R}^2}
     {\mathbb E_{\nu,\mathsf D}[X^2/L_{\mathscr F}]}.
\tag{RC22}
\]
No whole-backbone or infinite cycle-rank density is asserted. Only after this fixed-scale exhaustion is the inherited scale sequence taken.

The remaining target is a positive original-law lower bound for the relay probe, for example through a nonvanishing ratio in (RC22), or through both factors on the right of (RC17). The square chain shows why a missing native parity cannot be restored by an unpriced \(G^2\) substitution. The exact tilt and the moment certificate identify its cost but do not yet control that cost on critical three-dimensional scales.

[KLA]: https://alea.math.cnrs.fr/articles/v19/19-07.pdf

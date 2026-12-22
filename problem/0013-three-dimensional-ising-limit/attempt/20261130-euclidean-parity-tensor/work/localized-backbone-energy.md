# Localization and the number of boundary anchors

The boundary estimate in [the activation note](backbone-boundary-activation.md) uses a probability vector \(\kappa\) on the actual blue backbone to normalize a first moment. A single endpoint anchor has reciprocal energy \(O(h_R)\) under the original critical source law. A mixture selected using the entire backbone must spread over a growing number of sites to improve this estimate to order one. The argument gives a lower bound on its energy and an upper bound on the probability of every exceptional record. The additive deletion contribution in (BA20) remains available separately.

## Original source law and range of scales

Keep the finite free graph \(\Gamma\), zero field and \(\beta_c(\mathbb Z^3)\). Write \(G_\Gamma(u,v)=\langle\sigma_u\sigma_v\rangle_\Gamma\), \(t=\tanh\beta_c\), \(U=V(\gamma)\) for the actual blue native backbone, and \(B=\partial_{\rm out}U\) for its outside vertex boundary. The joint endpoint and blue-backbone law is
\[
\nu_{\Gamma,R}(a,b,c,d,\gamma)=
\frac{\prod_i f_{i,R}(x_i)G_\Gamma(a,c)\rho_\Gamma^{bd}(\gamma)}
 {C_{13,\Gamma,R}C_{24,\Gamma,R}}.
\tag{LE1}
\]
The four sources have distinct compact windows at fixed positive relative separation. Write \(h=h_R\) and \(A=A_R=R^{3/2}h_R\). The inherited critical estimates on the SQ sequence include \(cR^{-3/2}\le h\le C/R\). Macroscopically separated sources in the four windows have correlation between \(ch\) and \(Ch\). For fixed \(\delta>0\), \(G(u,v)\le C_\delta h\) whenever \(|u-v|_\infty\ge\delta R\), including outside the SQ margin. At separations at least \(r\), \(1\le r\ll R\), the combined infrared and SQ upper bounds give
\[
G(u,v)\le C\min\{r^{-1},Ar^{-3/2}\}.
\tag{LE2}
\]
See [the original window experiment, (WC2)–(WC9)][WC]. Correlation upper estimates also hold in \(\Gamma\) by monotonicity. Whenever an infinite-volume lower bound is used on a finite set, take \(\Gamma\) sufficiently large at that fixed \(R\) so that the corresponding finite free correlations are at least half their limiting values. The outer limit always precedes the SQ scale limit.

A short-distance lower estimate used below is \(G(u,v)\ge c(1+|u-v|_\infty)^{-2}\) in three dimensions. At criticality, Theorem 1.3 of [Duminil-Copin and Panis][DCP] bounds the axial correlation below by \(c/\beta_c\) divided by
\(\chi_{4n}+n\sum_{0\le k\le4n}(k+2)G(ke_1)\). Inserting the critical infrared upper bound makes this denominator \(O(n^2)\). The MMS axis comparison extends the bound to the cube using \(n=|u-v|_1\). This uses the infinite critical sharp length.

## Localizing the first moment

For \(x=b\), a box \(W=Q_{MR}\) about the origin containing the support windows, and \(S=\Gamma[V\setminus U]\), let
\[
e_\Gamma(a,b;W)=
  \mathbf P_\Gamma^{ab}(\text{the native source component leaves }W).
\]
For fixed \((a,b,c,d,\gamma)\) with \(a,c\notin U\), every native \(a\)-to-\(b\) backbone contained in \(W\) meets \(B\cap W\). The path to its first such vertex stays in \(S\). Add an independent \(S\)-vacuum only to prove the spin inequality, use a union bound over these vertices, and switch as in (BA12). Since \(S\subset H=\Gamma\setminus\bar\gamma\), this proves
\[
\sum_{y\in B\cap W}\theta_y^{(b)}m_y
 \ge 1-e_\Gamma(a,b;W),\qquad
\theta_y^{(b)}=\frac{G_\Gamma(a,c)G_\Gamma(y,b)}
 {G_\Gamma(a,b)G_\Gamma(y,c)},\quad
m_y=\frac{G_H(a,y)G_\Gamma(y,c)}{G_\Gamma(a,c)}.
\tag{LE3}
\]
Only the observed boundary is truncated. All current draws and spin correlations still use their specified domains.

The original law pays for this localization even though \(a,b\) originally belong to different source pairs. Its \(a,b\) marginal is
\[
 \frac{f_{1,R}(a)f_{2,R}(b)F_{3,\Gamma}(a)F_{4,\Gamma}(b)}
 {C_{13,\Gamma,R}C_{24,\Gamma,R}},\qquad
 F_{i,\Gamma}(z)=\sum_v f_{i,R}(v)G_\Gamma(z,v).
\]
After fixed-scale free exhaustion, compare this marginal with \(w_R(a)w_R(b)G(a,b)/V_{G,R}\) from (WC5)–(WC7). On the relevant supports \(F_3,F_4\le CR^3h\), each \(C_{ij}\ge cR^6h\), \(V_{G,R}\le CR^6h\), \(G(a,b)\ge ch\), and \(f_i/w_R\) is bounded. The Radon–Nikodym derivative is consequently bounded by a profile-dependent constant. Applying the native containment bound (WC5) gives, for every \(M\ge4\) containing the windows,
\[
 \limsup_{\Gamma\uparrow\mathbb Z^3}
       E_{\nu_{\Gamma,R}}e_\Gamma(a,b;Q_{MR})\le C/M .
\tag{LE4}
\]
Here native exit can be tested by a native connection from the source to the first exterior layer. The finite-source weights and this local event pass in the free limit. In particular, loss of more than half of the unit lower mass in (LE3) costs at most \(2C/M\) in the original measure. The same argument works with \(d\) as anchor since its distance from \(a\) remains a fixed positive multiple of \(R\).

With the whole-domain upper kernel \(\widehat K\) of (BA15), define \(\mathscr E_{b,W}=\sum_{y,z\in B\cap W}\theta_y^{(b)}\theta_z^{(b)}\widehat K(y,z)\). The actual contribution available from the localized first-moment estimate is
\[
p_\gamma\ge (1-\alpha)q_\gamma+
 \alpha\frac{(1-e_\Gamma(a,b;W))^2}{\mathscr E_{b,W}},
 \qquad \alpha=\tanh^2\beta_c .
\tag{LE5}
\]
Use value zero for the fraction when its numerator and denominator are both zero. The full boundary contact event in (BA19) still enters the proof. A witness supported on \(B\cap W\) implies that full event. Thus truncation of the witness introduces no independence assumption about the exterior. The fraction lies in \([0,1]\) by the moment proof.

## A local vacancy estimate for a sourced backbone

The native parity on a graph with source pair \(bd\) has weight proportional to \(t^{|\eta|}\) on \(\partial\eta=\{b,d\}\). There are constants \(c,C>0\) such that for a lattice cube \(Q_k(z)\subset\Gamma\),
\[
 \mathbf P_\Gamma^{bd}(Q_k(z)\subseteq U)\le C e^{-c k^3}.
\tag{LE6}
\]
To prove this, pack at least \(c_0 k^3-O(1)\) disjoint translates of a fixed lattice cube of side three in \(Q_k(z)\), discarding cubes containing \(b\) or \(d\). Condition on the native parity of every edge outside their sets of internal edges. Each cube has a prescribed syndrome of even cardinality. Its center has zero prescribed syndrome, because all incident edges are internal and it is source-free. The graph of the cube with its center removed is connected. It therefore supports a realization of any such syndrome that isolates the center. If a cube has \(m\) edges, that particular realization has conditional probability at least \(t^m/2^m>0\). The inside choices in the disjoint cubes are conditionally independent. An isolated center cannot be a vertex of the native backbone. Multiplying the conditional bounds proves (LE6) for every outside record and then after averaging. The parity law here is exact at the original temperature.

If \(x\in U\) and \(Q_k(x)\) contains a site outside \(U\), a nearest-neighbor path of length at most \(3k\) inside the cube reaches a first outside-boundary site \(y(x)\) with \(|x-y(x)|_\infty\le k\). The endpoint case \(x=b\) has an exponentially decaying cubic tail for the required radius by (LE6). The same applies to \(x=d\).

## Endpoint anchors have a vanishing reciprocal energy

For an endpoint anchor \(b\), the diagonal term associated with \(y=y(b)\) in (BA15) is exactly
\[
 (\theta_y^{(b)})^2\widehat m_y
 =\frac{G_\Gamma(a,c)G_\Gamma(a,y)G_\Gamma(y,b)^2}
        {G_\Gamma(a,b)^2G_\Gamma(y,c)}.
\tag{LE7}
\]
For \(|b-y|_\infty\le \delta R\) with a sufficiently small fixed \(\delta>0\), the macroscopic correlation comparisons give a lower bound \(c G_\Gamma(y,b)^2/h\) for (LE7). Along a shortest lattice path in this cube, Griffiths gives \(G_\Gamma(y,b)\ge t^{3k}\). Consequently \(\mathscr E_\gamma^{(b)}\ge c t^{6k}/h\) whenever this boundary is reached with radius \(k\le\delta R\). The moment of \(t^{-6k}\) is bounded uniformly by (LE6), and the exceptional event with no boundary within \(\delta R\) has probability \(C\exp(-cR^3)\). The same local diagonal is present in \(\mathscr E_{b,W}\) for \(W\) containing the \(\delta R\) neighborhood of \(b\).

The source-overlap convention in (BA21) costs \(O(h)\). For \(v=a,c\), the backbone visit bound \(\mathbf P_\Gamma^{bd}(v\in U)\le G_\Gamma(b,v)G_\Gamma(v,d)/G_\Gamma(b,d)\) is \(O(h)\) in the source sector. This bound follows from the unnormalized backbone chain inequality in [Eq. (5.18)][ARM]. We conclude that
\[
\limsup_\Gamma E_\nu[1/\mathscr E_\gamma^{(b)}]\le Ch,
\qquad
\limsup_\Gamma E_\nu\!\left[
(1-e_\Gamma(a,b;W))^2/\mathscr E_{b,W}\right]\le Ch,
\tag{LE8}
\]
with value one on source-overlap records if they are included. For the truncated fraction use (LE5) on the exceptional records, where its upper bound is one. The bound also holds with \(d\). A mixture supported on \(\{b,d\}\) places weight at least \(1/2\) on one endpoint. Entrywise nonnegativity makes its full energy at least one quarter of that endpoint's energy, so its best reciprocal is at most \(4(1/\mathscr E^{(b)}+1/\mathscr E^{(d)})\). Thus even a localized unit of mean and two endpoint anchors give a vanishing original-weighted energy certificate.

## Cost of choosing anchors anywhere on the backbone

For an arbitrary probability vector \(\kappa\) on \(U\), let
\[
N_{\rm eff}(\kappa)=(\sum_{x\in U}\kappa_x^2)^{-1},\qquad
T_K(\gamma)=\sup_{\kappa:\,N_{\rm eff}(\kappa)\le K}
          \mathscr E_\gamma(\kappa)^{-1},\quad K\ge1.
\]
On records with \(a\in U\) or \(c\in U\), set \(T_K=1\). A distribution with at most \(K\) distinct anchors has \(N_{\rm eff}\le K\). The optimization permits record-dependent choices of all their positions and weights.

Choose \(k=\lceil C_0(\log(2+R))^{1/3}\rceil\) and \(2k\le r\le\delta R\). The following three costs are under (LE1).

* The complete native source component leaves \(Q_{R^2}\) with probability at most \(C/R\) in the fixed-scale limsup by (WC8) with \(M=R\). The backbone is contained in this component.
* By (LE6) and a union bound over \(O(R^6)\) candidate centers in \(Q_{R^2}\), the probability that one of their \(k\)-cubes is filled by \(U\) is at most \(CR^{-3}\), with \(C_0\) large enough. At fixed \(R\) all these cubes lie in the exhausting graph eventually.
* If \(U\) meets \(Q_r(a)\), its path from \(b\) to such a site first reaches one of \(O(r^2)\) sites on the inner vertex boundary. Both blue sources stay a macroscopic distance from this shell. The backbone visit bound (5.18) is at most \(Ch\) per site, uniformly over the original endpoints after choosing \(\Gamma\) sufficiently large. The same holds for \(Q_r(c)\). Thus the cost of meeting either red-source neighborhood is at most \(Cr^2h\).

On the complement of these exceptional records, every \(x\in U\) admits a boundary site \(y(x)\) within distance \(k\). Consider the diagonal part of the energy in (BA20a) and keep the nonnegative terms assigning the anchor \(x\) twice to \(y(x)\). This yields
\[
 \mathscr E_\gamma(\kappa)
 \ge\sum_{x\in U}\kappa_x^2
 \frac{G_\Gamma(a,c)G_\Gamma(a,y(x))G_\Gamma(y(x),x)^2}
      {G_\Gamma(a,x)^2G_\Gamma(y(x),c)}.
\tag{LE9}
\]
If several anchors have the same \(y(x)\), the additional cross terms only increase the left side. Griffiths gives \(G_\Gamma(a,y(x))\ge G_\Gamma(a,x)G_\Gamma(x,y(x))\). Both distances \(|a-x|_\infty\) and \(|y(x)-c|_\infty\) are at least \(r/2\), and one is at least a fixed multiple of \(R\) by the triangle inequality. Hence the product \(G_\Gamma(a,x)G_\Gamma(y(x),c)\) is at most \(Ch\min\{r^{-1},Ar^{-3/2}\}\). Uniformly on the finite observation region at fixed \(R\), the short-distance lower estimate gives \(G_\Gamma(x,y(x))\ge c(1+k)^{-2}\). Combining these bounds in (LE9) proves
\[
\mathscr E_\gamma(\kappa)\ge
 \frac{c}{(\log(2+R))^2}\,
 \max\{r,r^{3/2}/A\}\sum_x\kappa_x^2.
\tag{LE10}
\]
This is simultaneous over every possible \(\kappa\) on the observed path. Adding back every exceptional record with its original probability gives the quantitative obstruction
\[
\boxed{\quad
\limsup_{\Gamma\uparrow\mathbb Z^3} E_{\nu_{\Gamma,R}}T_K
 \le C\left[
 R^{-1}+r^2h+
 \frac{K(\log(2+R))^2}{\max\{r,r^{3/2}/A\}}
 \right].
\quad}
\tag{LE11}
\]
For \(r\) slightly below \(h^{-1/2}\), the shell cost can be made to vanish. More precisely, write \(r=\lfloor s_Rh^{-1/2}\rfloor\) with \(s_R\downarrow0\) sufficiently slowly. The facts \(h^{-1/2}\ge c\sqrt R\) and \(h^{-1/2}\le CR^{3/4}\) place this choice in the allowed interval eventually. For \(0<s_R\le1\) both terms in the maximum in (LE10) retain at least a constant times \(s_R^{3/2}\) times their values at \(h^{-1/2}\). Thus
\[
 K_R=o\!\left(
 \frac{\max\{h_R^{-1/2},\,h_R^{-3/4}/A_R\}}
 {(\log(2+R))^2}
 \right)
 \quad\Longrightarrow\quad
 \lim_{R\to\infty\ {\rm on\ SQ}}\limsup_\Gamma
 E_{\nu_{\Gamma,R}}T_{K_R}=0.
\tag{LE12}
\]
In particular this rules out effective support \(o(\sqrt R/(\log R)^2)\) on every inherited SQ sequence. On a bounded-height subsequence \(A_R\asymp1\), it rules out \(o(R^{9/8}/(\log R)^2)\). Thus on that branch even one adaptive anchor per crossed lattice layer, using \(O(R)\) anchors, cannot give a positive limit through this reciprocal energy.

The estimates concern the energy (BA20a) with its specified whole-domain upper kernel and unit lower first moment. The fully spread optimizer in (BA20b), more accurate mixed-domain moments, and the deletion gap remain open as sources of a positive joining floor. The diagonal obstruction already retains the original source normalization, and it continues to apply to every adaptively chosen family covered by (LE12).

[WC]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md
[ARM]: https://arxiv.org/html/2510.23423v2
[DCP]: https://arxiv.org/html/2404.05700v2#S1.E13


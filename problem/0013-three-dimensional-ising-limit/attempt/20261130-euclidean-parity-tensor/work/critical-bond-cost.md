# Critical source-law cost of dense sprinkling

Date: 2026-12-01. Status: a new original-source-weighted upper estimate for the complete two-current support, and a paid obstruction to one proposed route to inexpensive connection certificates. No improved lower bound for the four-source joining probability is obtained.

The estimate is
\[
 \mathbf P_R\bigl(Q_\ell\longleftrightarrow\partial Q_{8L}
          \text{ in the full current union}\bigr)
 \le \min\!\left\{1,
       C\frac{\ell^2 A_R^2\mathcal L_R}{R}\right\},
 \qquad L\asymp R,\quad 1\le\ell\le L/4,
 \tag{CB1}
\]
where the boxes lie in the prescribed source-free region and
\(A_R=R^{3/2}h_R\), \(\mathcal L_R=1+\log_+(R/A_R^2)\) on the inherited SQ sequence. In particular, on a bounded-height branch a boundary-cluster cloud that touches every box of radius \(\ell=o(\log R)\) has original probability tending to zero. The statement holds even for the full support, so also for every subgraph exposed before an independent completion. It rules out obtaining a constant critical connection floor by simply importing a dense-cloud sprinkling criterion on this branch.

The result does not exclude sparse, source-adapted sprinkling or the normalized bond certificates in the other notes. It identifies a concrete original-law cost of a much stronger geometric premise. The final section also corrects a source-assumption ambiguity: “Gaussian” in the inherited containment theorem denotes the Gaussian source profile, not a Gaussian scaling-limit hypothesis.

## 1. Source law and spatial margin

Use exactly the four fixed nonnegative profiles \(f_1,f_2,f_3,f_4\), the fixed positive near/far ratio, and the original pairing \(ac\mid bd\) from [the native window experiment][WC]. Let
\[
 C_{13,R}=\sum_{a,c} f_1(a/R)f_3(c/R)G_c(a-c),
 \qquad C_{24,R}=\sum_{b,d} f_2(b/R)f_4(d/R)G_c(b-d).
\]
The endpoint prior is the product of the two normalized pair weights. Given the endpoints, sample the two original independent currents at the exact \(\beta_c\). Write
\[
 \mathcal H=\operatorname{supp}(n_1+n_2)
\]
for their complete positive-support union. Every probability below is under this unchanged law \(\mathbf P_R\). In particular, neutral current components and the full exterior remain present.

Choose once a sufficiently small \(\kappa>0\) and put \(L=\lfloor\kappa R\rfloor\), so that \(Q_{16L}\) is inside the source-free thick window and remains at distance at least \(cR\) from all four source supports. The boxes may be translated by a fixed macroscopic offset if necessary. Their centers and \(\kappa\) are fixed before sampling. For the inherited window centered at zero, choosing \(16\kappa<\epsilon\) suffices. All constants may depend on these fixed profiles and proportions.

Define
\[
 F_i(x)=\sum_a f_i(a/R)G_c(a-x).
\]
The already-paid SQ source comparisons give, throughout \(Q_{16L}\),
\[
 F_i(x)\le CR^3h_R,\qquad
 C_{13,R},C_{24,R}\asymp R^6h_R.
 \tag{CB2}
\]
They require neither bounded SQ height nor a Gaussian field hypothesis. Bounded height will be used only in the specialization after (CB9).

## 2. A full-union connectivity envelope with the source factors retained

First work in a finite free graph \(\Gamma\) containing the source supports and the displayed boxes. For distinct observation points \(x,y\) in the source-free region, all four physical marks differ from \(x,y\). Let \(Z^A_\Gamma\) be the current partition function with source set \(A\).

Switching the pair \(\{x,y\}\) between the two currents, while retaining the connectivity indicator, gives the exact identity
\[
 Z^{ac}_\Gamma Z^{bd}_\Gamma
 P^{ac,bd}_\Gamma(x\leftrightarrow y)
 =Z^{acxy}_\Gamma Z^{bdxy}_\Gamma
 P^{acxy,bdxy}_\Gamma(x\leftrightarrow y).
 \tag{CB3}
\]
One can check (CB3) at each total current: on \(\{x\leftrightarrow y\}\), transfer one copy of every edge of a fixed \(x\)-to-\(y\) path between the two colors. This toggles \(x,y\) in both source sets and preserves the summed coloring weight. The total-current support and the indicator are unchanged. Dropping the probability on the right gives a ratio of two four-spin correlations to the two original source correlations.

Lebowitz's four-spin inequality is
\[
 \langle\sigma_a\sigma_c\sigma_x\sigma_y\rangle_\Gamma
 \le G_\Gamma(a,c)G_\Gamma(x,y)
   +G_\Gamma(a,x)G_\Gamma(c,y)
   +G_\Gamma(a,y)G_\Gamma(c,x).
\]
Multiply the bound from (CB3) by the original endpoint prior before summing. Both denominators \(G_\Gamma(a,c)G_\Gamma(b,d)\) cancel exactly against that prior. Independence of its two pair factors then gives, after the fixed-scale free-volume limit,
\[
 \boxed{
 \mathbf P_R(x\leftrightarrow y\text{ in }\mathcal H)
 \le [G_c(x-y)+\mathsf R_{13}(x,y)]
       [G_c(x-y)+\mathsf R_{24}(x,y)],
 }
 \tag{CB4}
\]
where
\[
 \mathsf R_{ij}(x,y)
 =\frac{F_i(x)F_j(y)+F_i(y)F_j(x)}{C_{ij,R}}.
\]
Thus (CB2) implies
\[
 \mathbf P_R(x\leftrightarrow y\text{ in }\mathcal H)
 \le [G_c(x-y)+Ch_R]^2.
 \tag{CB5}
\]
At \(x=y\), the left side is one and (CB5) remains valid because \(G_c(0)=1\). No source collision occurs because the observation region excludes all four source supports.

For complete precision about the infinite event in (CB4), apply the finite-graph calculation first to connection constrained to any fixed finite observation graph. This event is contained in full connection in \(\Gamma\). At fixed \(R\), the compact endpoint sums are finite, the source normalizers and spin correlations converge under free exhaustion, and the constrained event is local. Then increase the observation graph to the full lattice. This proves (CB4) without assuming complete-component total variation for the two-pair ensemble. The later estimates only require connection in finite boxes.

This is an upper bound for the physical full union. It differs from the native two-visit estimate used in the preceding thick-window test: neither observation point is required to belong to either native source component.

## 3. Local component mass and a one-arm bound

The SQ and infrared envelopes, including the diagonal, give
\[
 \begin{split}
 \sum_{|z|_\infty\le L}G_c(z)^2
   &\le C A_R^2\mathcal L_R,\\
 h_R\sum_{|z|_\infty\le L}G_c(z)
   &\le C h_R^2R^3=C A_R^2,\\
 h_R^2|Q_L|&\le C A_R^2.
 \end{split}
 \tag{CB6}
\]
For the first line, the radial bound is
\(G_c(z)^2\le C\min\{(1+|z|)^{-2},A_R^2(1+|z|)^{-3}\}\).
The three-dimensional shell sum is bounded by a constant times
\(1+\sum_{r\le L}\min\{1,A_R^2/r\}\), which is at most the stated quantity since \(A_R\ge c>0\). The second line follows by summing the SQ bound \(G_c(z)\le Ch_R(R/(1+|z|))^{3/2}\). These are precisely the same model inputs as in TH13--TH18; no pure power asymptotic is assumed.

For \(x\in Q_{2L}\), let \(K_x^L\) be the component of \(x\) in \(\mathcal H\) restricted to the induced box \(Q_L(x)\). Summing (CB5) and using (CB6) yields
\[
 E_{\mathbf P_R}|K_x^L|\le C A_R^2\mathcal L_R.
\]
If \(x\) connects to \(\partial Q_L(x)\), a simple path in that box contains at least \(L+1\) distinct vertices of \(K_x^L\). Markov's inequality therefore gives
\[
 \boxed{
 \sup_{x\in Q_{2L}}
 \mathbf P_R\bigl(x\longleftrightarrow\partial Q_L(x)
                         \text{ in }\mathcal H\bigr)
 \le \min\!\left\{1,C\frac{A_R^2\mathcal L_R}{R}\right\}.
 }
 \tag{CB7}
\]
The connection-to-boundary event is local: a path in the full exterior has a first exit from \(Q_L(x)\), and its prefix already witnesses the event. Thus no closed exterior is inserted in proving this upper bound.

## 4. A small-box arm costs two powers of its radius

Let \(1\le\ell\le L/4\), and let \(E_{L,\ell}\) be the event that a component of \(\mathcal H\) joins \(Q_\ell\) to \(\partial Q_{8L}\). On this event, choose a simple witnessing path. Before its first exit from \(Q_{2\ell}\), it visits at least \(\ell\) distinct vertices in \(Q_{2\ell}\). Each such vertex is connected along that same component to \(\partial Q_{8L}\), so it has an arm of length at least \(L\). Consequently, pointwise,
\[
 \ell\,\mathbf1_{E_{L,\ell}}
 \le\sum_{x\in Q_{2\ell}}
       \mathbf1_{\{x\leftrightarrow\partial Q_L(x)\}}.
 \tag{CB8}
\]
Take the original expectation and use (CB7). Since \(|Q_{2\ell}|\le C\ell^3\), this proves (CB1), equivalently
\[
 \boxed{
 \mathbf P_R(E_{L,\ell})
 \le \min\!\left\{1,C\ell^2 A_R^2\mathcal L_R/R\right\}.
 }
 \tag{CB9}
\]
There is no union bound over independently restarted source currents. All the indicators in (CB8) refer to the same two original currents. The factor \(\ell^2\) comes from the number of possible vertices divided by the deterministic path length inside the small box.

If \(A_R\) stays bounded on the scales being considered, then
\[
 \mathbf P_R(E_{L,\ell})\le C\ell^2\log(2+R)/R.
 \tag{CB10}
\]
No assertion is made that a bounded-height SQ subsequence must exist. At general height, the valid formula is (CB9).

## 5. What dense-cloud sprinkling would actually pay

The recent [supercritical double-current paper][GPP] separates its argument into a finite-volume independent-sprinkling coupling and a geometric uniqueness criterion. Proposition 3.3 requires boundary clusters to visit every box of radius \(\ell=o(\log L)\); Proposition 3.2 supplies the needed density only when \(\beta>\beta'>\beta_c\). Proposition 3.1 itself allows \(\beta=\beta_c\) with \(\beta'<\beta_c\), but that does not supply Proposition 3.2's density premise. The exact completion in [contact-activation.md](contact-activation.md) already gives independent edges at the original critical coupling.

Let \(\omega\) be any possibly random physical subgraph of \(\mathcal H\), coupled with the original source law, and let \(\mathcal A_{L}(\ell;\omega)\) assert the dense boundary-cluster condition of that criterion in \(Q_{8L}\). Its central box alone must connect to the outer boundary. Monotonicity of this geometric event under adding edges gives
\[
 \mathcal A_L(\ell;\omega)\subseteq E_{L,\ell}(\mathcal H),
 \qquad
 \boxed{
 \mathbf P_R(\mathcal A_L(\ell;\omega))
       \le C\ell^2 A_R^2\mathcal L_R/R.
 }
 \tag{CB11}
\]
This includes the unsprinkled base of any exact support coupling whose union is \(\mathcal H\), and in particular the native odd union. It does not require monotonicity of the random-current measure in temperature.

At bounded SQ height and \(\ell=o(\log R)\), the right side tends to zero, at most of order \(\ell^2\log R/R\). More generally, it tends to zero whenever
\[
 \ell^2 A_R^2\mathcal L_R=o(R).
\]
If a dense-cloud event had probability at least a fixed \(\delta>0\), (CB11) would instead force
\[
 \ell\ge c\sqrt{\frac{\delta R}{A_R^2\mathcal L_R}}.
 \tag{CB12}
\]
On a bounded-height branch this lower radius is of order \(\sqrt{R/\log R}\), outside the sublogarithmic regime of the cited criterion.

The loss is in the original measure, before conditioning on the favorable geometry. Even if a connection argument succeeded with conditional probability one on \(\mathcal A_L\), retaining only that event could certify at most \(\mathbf P_R(\mathcal A_L)\). The fixed positive source-to-Wick comparison factor cannot turn this vanishing mass into a constant. Tensor contraction of a physically connected background does not create the missing density in physical boxes; any proposed replacement of the geometric hypothesis must prove its own normalized connection estimate.

This excludes this specific dense-cloud implementation on the stated height branch. It does not show that the true joining probability vanishes, that inexpensive source-adapted bonds are rare, or that all sprinkling arguments fail. A sparse family of suitable contacts can be sufficient for joining without occupying every microscopic box.

## 6. Assumption audit: Gaussian source profile, not Gaussian field

The phrase “Gaussian-containment hypothesis” in the previous continuation was ambiguous and could incorrectly suggest an assumed Gaussian scaling limit. The actual dependency is a proved containment theorem for a Gaussian **endpoint envelope**.

The fixed-source [CT manuscript][CT] defines \(w_R(x)=e^{-|x|_2^2/(2R^2)}\), \(\lambda_R=\sum_xw_R(x)G_c(x)\), and \(V_{G,R}=\sum_{a,c}w_R(a)w_R(c)G_c(a-c)\). Its proof uses MMS and the sliding infrared inequality to obtain
\[
 G_c(z)\le C\lambda_R/[R^2(1+|z|_\infty)]\quad(|z|_\infty\ge R),
 \qquad V_{G,R}\asymp R^3\lambda_R.
\]
The reflected complete-component escape inequality CT8, with sources first restricted to \(Q_{MR/2}\), bounds escape of the original source-plus-vacuum component by \(C/M\). The removed Gaussian source tail is exponentially small in \(M^2\); it is included before normalizing. CT6 proves this uniformly in containing finite free graphs, and CT9 passes it at fixed \(R,M\) to the infinite free law. Its proof invokes neither Binder vanishing nor a selected SQ sequence.

Adding the independent vacuum leaves the original source-current marginal unchanged and contains its native odd source component. Hence [NMT4][NMT] inherits
\[
 Q_{G,R}(S\not\subset Q_{MR})\le C_{\rm CT}/M.
 \tag{CB13}
\]
For the fixed compact lower profiles \(g_1,g_3\) used in TH, let \(Q_{g,R}\) be their original pair-source law and \(C_{g,R}\) its two-point normalizer. At the selected SQ scales, the source comparison gives
\[
 C_{g,R}\ge c_g R^6h_R,
 \qquad V_{G,R}\le CR^6h_R.
\]
The compact profiles satisfy \(g_1(a/R)g_3(c/R)\le C_g w_R(a)w_R(c)\). Since the conditional native law given the endpoints is identical,
\[
 \frac{dQ_{g,R}}{dQ_{G,R}}
 =\frac{V_{G,R}}{C_{g,R}}
     \frac{g_1(a/R)g_3(c/R)}{w_R(a)w_R(c)}
 \le C_0.
 \tag{CB14}
\]
The factor \(G_c(a-c)\) cancels exactly. Choose the fixed \(M\) so that \(C_0C_{\rm CT}/M\le1/4\). Equations (CB13)--(CB14) give TH10:
\[
 Q_{g,R}(S\subset Q_{MR})\ge3/4.
\]
The translated reflection comparison TH7--TH9 has its already-paid positive fraction \(\alpha_R=C_{g,R}/C_{13,R}\ge\alpha_0>0\). Traversal of every layer in a thickness \(D=2\lfloor\epsilon R\rfloor+1\) gives \(m_H\ge3D/4\), and therefore
\[
 E_{\mathbf P_R}N_H
 \ge \alpha_0^2 m_H^2/|W_H|
 \ge cD/R^2\ge c/R.
 \tag{CB15}
\]
Thus the earlier lower bound \(c/(R^2 A_R^4\mathcal L_R)\) from the thick-window substitution is inherited on the selected SQ sequence without assuming a Gaussian field or a Gaussian scaling limit. Its bounded-height specialization remains \(c/(R^2\log R)\), weaker than the older \(cR^{-2}\) certificate. This audit changes the assumption statement, not those numerical lower orders.

The volume order stays fixed throughout: establish the finite-current identities and the proved source containment at each fixed \(R\); exhaust the free outer graphs and retain the endpoint normalizers; then let \(R\) follow the SQ sequence. The observation window is never substituted for the sampling domain.

## 7. What this continuation changes

The new contribution is (CB4)--(CB12): an original-source-weighted full-union connectivity envelope, its small-box-to-macroscopic-boundary consequence, and the resulting quantitative failure of the dense-cloud route at low SQ height. It is an upper estimate for an attempted favorable family, not a new lower estimate for non-Gaussianity.

For the tensor-inspired route, the remaining useful direction is a certificate that tolerates a sparse physical background and exploits correlations inside a large source block. The complete source law gives too little mass to a sublogarithmically dense background on the bounded-height branch. Any replacement must retain its own favorable-event probability rather than borrowing the supercritical density input.

## Source

* [WC][WC], WC2--WC9 and WC19--WC22: original source weights, SQ source comparison, containment transfer, and fixed positive Wick normalization.
* [TH][TH], TH7--TH18: shifted reflection comparison and the actual thick-window moment inputs.
* [CT][CT], CT2--CT9: the inspected proof of Gaussian-source containment. The Git blob is `2b6493be12992cd915ec327625fee959b443fab1`.
* [NMT][NMT], NMT1--NMT4: Gaussian endpoint template and the native projection of that containment statement.
* [Gunaratnam--Panagiotis--Panis--Severo][GPP], Proposition 3.1--3.3 and Sections 4 and 6: exact sprinkling and the separately required dense boundary-cluster geometry. Only those statements and proofs are used in the route comparison.

[WC]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md
[TH]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md
[CT]: https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/2b6493be12992cd915ec327625fee959b443fab1
[NMT]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md
[GPP]: https://arxiv.org/html/2610.20583v1

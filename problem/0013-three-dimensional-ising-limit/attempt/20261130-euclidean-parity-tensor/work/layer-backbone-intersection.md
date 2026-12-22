# Native backbone intersection across parallel layers

A single native vertex per path per layer gives a lower bound for literal intersection of the two original source backbones. For a window of fixed positive thickness in the source-separating direction, the bound on the inherited SQ sequence is
\[
P(\text{a pair of selected native vertices coincides})
 \ \ge\ \frac{c}{R^{4/3}A_R^{4/3}},
 \qquad A_R=R^{3/2}h_R,\quad h_R=G_c(n_Re_1).
\tag{LI1}
\]
The range \(c_0\le A_R\le C_0\sqrt R\) makes the right hand side at least \(c'R^{-2}\). On any bounded-height subsequence it is at least \(c'R^{-4/3}\). The event already joins the two sourced currents and also succeeds in the [whole-domain relay](backbone-source-transfer.md) before its independent parity and completion are drawn. The estimate measures how much joining survives retaining a sparse set of native vertices for the **intersection test**. The underlying backbone still connects each of its selected sites to its source.

## Source weight and observable

Use the exact critical nearest-neighbor zero-field free state on \(\mathbb Z^3\) and the four fixed compact profiles in [WC2–WC3][WC]. Write \(f_{i,R}(x)=f_i(x/R)\). The finite free volume \(\Gamma\) has endpoint law
\[
\pi_{\Gamma,R}(a,b,c,d)
 =\frac{f_{1,R}(a)f_{2,R}(b)f_{3,R}(c)f_{4,R}(d)
         G_\Gamma(a,c)G_\Gamma(b,d)}
        {C_{13,\Gamma,R}C_{24,\Gamma,R}}.
\tag{LI2}
\]
Given the endpoints, take independent native source backbones \(\lambda:a\to c\) and \(\gamma:b\to d\). Use a fixed translation-invariant ordering of incident directions for the red exploration and its reflection across \(x_1=0\) for the blue exploration. The ordering for each color is fixed before any sampling. The [backbone expansion][ARM] and the factor-two relay comparison permit these choices. The marginal unnormalized path weights sum to the appropriate \(G_\Gamma\).

Choose \(H\le\epsilon R\), \(D=2H+1\), and the layer windows
\[
T_s=\{(s,u)\in\mathbb Z^3: |u|_\infty\le MR\},
\qquad -H\le s\le H ,
\tag{LI3}
\]
with \(\epsilon>0\) small and \(M\) large fixed as in [TH4–TH10][TH]. The sources force each backbone across every such layer. Let \(X_{r,s}\) and \(X_{b,s}\) be their *first* visits to the complete layer in their indicated source orientations. Read the site before applying the observation cutoff \(T_s\). Write
\[
I_s=\mathbf1_{\{X_{r,s}=X_{b,s}\in T_s\}},\quad
N=\sum_s I_s,\quad p_s=E I_s,\quad \mu=E N.
\tag{LI4}
\]
All events are measured on the independent original records. For fixed \(R\), free exhaustion passes these first visits using the inherited convergence and containment of the complete native source component [WC5–WC9][WC]. More explicitly, the enumeration can be stopped when the native source component leaves a finite box. First exit is a finite-edge event, and an exploration inside the box determines the full selected backbone on its complement. Letting the box grow at fixed \(R\) bounds any discrepancy by the native escape probability. Here and below the expectation after this limit keeps (LI2) with its infinite-free correlations. The transverse window only restricts selected sites.

## The mean counts all affordable layers

The positive interiors of the original source profiles give fixed lower profiles \(g_1,g_3\) of relative source mass \(\alpha_R=C_{g,R}/C_{13,R}\ge \alpha_0>0\). [TH4–TH8][TH] gives a comparison of measures for each layer. The red record dominates \(\alpha_R\) times the auxiliary record with profiles \(g_1,g_3\). The blue record dominates \(\alpha_R\) times its reflection \(\vartheta_s\) in \(x_1=s\). This uses domination of the actual endpoint coefficients with the two-point factors and normalizers retained. The chosen blue edge ordering is the transported red ordering for every \(\vartheta_s\).

Let \(p_{g,s}(x)\) be the auxiliary first-visit mass function. Each \(x\in T_s\) is fixed by \(\vartheta_s\). The two original first-visit mass functions therefore both dominate \(\alpha_R p_{g,s}(x)\). The auxiliary source component is contained in \(Q_{MR}\) with probability at least \(3/4\) on the SQ sequence [TH10][TH]. Consequently
\[
p_s\ \ge\ \alpha_0^2\sum_{x\in T_s}p_{g,s}(x)^2
\ \ge\ \frac{\alpha_0^2(3/4)^2}{|T_s|}
\ \ge\ cR^{-2},
\qquad \mu\ge cD/R^2.
\tag{LI5}
\]
These lower comparisons are only used for individual means. The distinct layers throughout the second moment are still those of the same two unscreened paths.

## Paying for repeated coincidences

Let \(s\ne t\), \(d=|s-t|\). Conditional on red selected sites \(x\in T_s,y\in T_t\), the blue path must contain both for \(I_sI_t=1\). Its two-visit upper bound can be derived directly. In the order \(x\) before \(y\), cut the blue trail at the respective first visits. The concatenation rule and the sum of backbone weights, [Eqs. (5.13) and (5.16)][ARM], sum the three successive segments on their explored complements. Bounding the latter two sums by whole-domain two-point functions gives the unnormalized upper bound \(G_\Gamma(b,x)G_\Gamma(x,y)G_\Gamma(y,d_{\rm src})\), where \(d_{\rm src}\) denotes the terminal blue source. Add the term with \(x,y\) exchanged. In (LI2) the blue two-point source factor cancels the conditional backbone normalizer. The two source convolutions are each \(O(R^3h_R)\) and \(C_{24,R}\asymp R^6 h_R\) by [TH12–TH13][TH]. The resulting upper bound is \(Ch_RG_c(x-y)\). On these windows,
\[
G_c(x-y)\le C\,A_R(1+d)^{-3/2}.
\tag{LI6}
\]
This uses [WC4][WC] inside the SQ margin and axial monotonicity \(G_c(x-y)\le h_R\) outside the margin. The latter is sufficient since \(d\le 2\epsilon R\).

There is precisely one red first-visit pair in the two complete layers. Its probability mass in \(T_s\times T_t\) sums to at most one. Summing the blue two-visit upper bound against that red pair distribution therefore gives
\[
E(I_sI_t)\le C h_RA_R(1+d)^{-3/2}.
\tag{LI7}
\]
There is a second bound \(E(I_sI_t)\le p_s\) because \(I_sI_t\le I_s\). The intersection of these two bounds is what controls repeated hits. Taking \(B_R=C h_RA_R\), summing over \(t\), and then over \(s\), gives
\[
\begin{split}
E N^2 &\le \mu+
 2\sum_s\sum_{d\ge1}\min\{p_s,B_R(1+d)^{-3/2}\}\\
 &\le \mu+C B_R^{2/3}\sum_s p_s^{1/3}
 \le \mu+C(D h_RA_R)^{2/3}\mu^{1/3}.
\end{split}
\tag{LI8}
\]
For \(B_R\ge p_s>0\) the crossover distance is \((B_R/p_s)^{2/3}\). Below it the summand is at most \(p_s\), above it the summable tail has the same total order. For \(B_R<p_s\) the entire tail costs \(O(B_R)\), which also satisfies the stated bound. A zero \(p_s\) contributes zero. The last inequality uses concavity of \(z^{1/3}\). The elementary bound \(N^2\le DN\) remains available for thin windows.

Cauchy–Schwarz, followed by (LI5) and monotonicity of the resulting expression in \(\mu\), yields
\[
\begin{split}
P(N>0)&\ge
 \frac{\mu}{\min\{D,\,1+C(D h_RA_R/\mu)^{2/3}\}}\\
&\ge
 \frac{cD}
 {R^2\,\min\{D,\,1+C d_R\}},
 \qquad d_R=(R^2h_RA_R)^{2/3}
          =R^{1/3}A_R^{4/3}.
\end{split}
\tag{LI9}
\]
Thus (LI1) follows on taking \(H=\lfloor\epsilon R\rfloor\). The proof does not need decorrelation of layers or an upper bound on the actual mean. In particular the extra summability comes from charging each red *pair of selected sites* once before applying the blue two-visit inequality. Counting all native visits on both colors would introduce a different second moment, treated in [TH14–TH24][TH].

## What the lower bound measures

On each record counted by \(N>0\) a red and a blue backbone physically share a vertex. It follows directly that both \(\bar p_R\) and the limiting full-domain probe probability (using a finite-exhaustion liminf if necessary) are at least the right hand side of (LI9). The fixed positive Wick fraction from [WC19–WC21][WC] gives \(\mathfrak B_R(\varphi)\ge w_*P(N>0)\). This particular event needs no transfer factor or additional open edge.

The [sparse-port upper estimate](sparse-backbone-port.md) also gives \(P(N>0)\le CD/R^2\) for these selectors. For \(D\asymp R\) and bounded height the resulting range is \(cR^{-4/3}\le P(N>0)\le C/R\). It isolates the original-weight probability of actual native-backbone coincidence retained by one physical site per layer. The single-layer certificate in [WC13][WC] pays \(cR^{-2}\). The unrestricted current and the broad-sector normalized fourth deficit have stronger previously known lower bounds, including [Eq. (60) and Eq. (64)][OPE]. The new exponent in (LI1) pertains to the compressed native intersection observable. The critical constant lower bound for the full marked connection remains open.

[WC]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md
[TH]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md
[OPE]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/ope-current.md
[ARM]: https://arxiv.org/html/2510.23423v2

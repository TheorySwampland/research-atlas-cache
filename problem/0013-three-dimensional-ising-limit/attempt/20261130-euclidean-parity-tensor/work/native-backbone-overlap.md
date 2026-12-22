# Exact overlap of the two original magnetic backbones

Let \(W=W_R\) be the source-free slab of fixed positive thickness from [the thick-window construction][TH]. Its tangential width and thickness are fixed multiples of \(R\). Take the two **original** independent native backbones \(\Gamma_1,\Gamma_2\) of the two sourced currents, with the fixed four compact reflected profiles and pair priors from [the layer calculation](layer-backbone-intersection.md). All counts below are of physical lattice vertices. Each path contributes once per vertex, including if its exploration returns. Put
\[
 N=|W\cap\Gamma_1\cap\Gamma_2|,\qquad
 \mu=E N,\qquad B_t=\sum_{|z|_\infty\le t}G(z)^2,\qquad J=R^3h^2 .
\]
Here \(h\) denotes the common macroscopic magnetic-leg scale: after summing the exterior legs against either pair of original compact profiles and dividing by its source normalizer, the ordered \(k\)-site chain is bounded by \(Ch\) times its \(k-1\) internal Green functions. Write \(b_s=1+B_{C_0s}\), with \(C_0\) a fixed geometric constant. Choose \(C_0\) large enough to include all differences of two sites of \(W\) when \(s=R\). Distances below use the maximum norm. The zero-field critical free measure is exhausted at fixed \(R\) before scale limits. This is the setup of [the ordered-chain estimate](backbone-gap-transfer.md).

There is a direct lower bound for a physical intersection before any completion:
\[
 \Pr(N>0)\ \ge\
  c\,\frac{\mu}{b_R[1+\log_+(J/\mu)]^2}.                         \tag{N1}
\]
For \(\mu=0\) the right side is zero. In the four separated windows let \(\ell_R=E_g|\Gamma\cap W|\) for the fixed positive red subprofiles \(g_1,g_3\) of [TH4–TH8][TH]. Then \(\mu\ge c\ell_R^2/R^3\). On the remaining \(p_*=3/2\) square-marginal branch, the local cooling estimate gives \(\ell_R\ge R^{3/2-o(1)}\) in this source-free slab. Also \(h=R^{-3/2+o(1)}\), \(J=R^{o(1)}\), and \(b_R=R^{o(1)}\). Consequently, for every \(\delta>0\), \(\Pr(N>0)\ge R^{-\delta}\) eventually on the stated scale sequence. The event is an exact common vertex of the two native paths before any completion. A positive scale-independent lower bound still requires finer estimates. [Local length and thermal-scale input, (T1), (T3)–(T4)](thermally-filled-backbone.md).

## The tagged two-color bound

Let \(U\subset W\) have diameter \(C_0s/2\) or less and write \(N_U=|U\cap\Gamma_1\cap\Gamma_2|\). For \(x\in U\), \(t\ge0\),
\[
 \Pr(x\in\Gamma_1\cap\Gamma_2,\ N_U>t)
       \le C h^2\exp[-c\sqrt{t/b_s}].                                \tag{N2}
\]
Expand the \(k\)-th moment of \(N_U\) with a tagged common site \(x\). In each color order the \(k+1\) labels \(x,y_1,\ldots,y_k\) by first visits. The backbone concatenation rule sums the terminal segment first; at each cut its restricted two-point function is bounded by the full \(G\). The two exterior legs cost \(Ch\) after integrating against the *actual* endpoint coefficients. Equal labels can be consecutive in an ordering and supply the diagonal factor \(G(0)=1\). There are at most \((k+1)!\) chains per color. This is the same one-color ordering used in [the local magnetic-mass estimate, (3)][MASS].

The red and blue orderings need not agree. Fix their two permutations. Apply Cauchy–Schwarz to the sum over \((y_1,\ldots,y_k)\in U^k\) of the product of their chains. For each squared chain remove its end variables toward \(x\), in the order appropriate to *that* permutation. At each removal the sum of a squared leg costs at most \(B_{C_0s}\). The product sum therefore costs at most \(b_s^k\) for every pair of orderings. This gives
\[
 E[\mathbf1_{\{x\in\Gamma_1\cap\Gamma_2\}}\,N_U^k]
       \le C h^2\,((k+1)!)^2 b_s^k .
\]
Choose \(k\) proportional to \(\sqrt{t/b_s}\) with a small constant, and use the \(k=0\) estimate at small \(t\). This proves (N2). No conditioning on a successful intersection has been used.

Summing (N2) over \(x\in W\) with \(U=W\) gives \(E[N\mathbf1_{\{N>t\}}]\le CJ\exp[-c\sqrt{t/b_R}]\). Taking \(t=C b_R[1+\log_+(J/\mu)]^2\) retains at least \(\mu/2\) in the capped count. On \(N>0\) this count is at most \(t\), proving (N1). The same argument without truncation gives the conventional second-moment bound \(E N^2\le CJb_R\); for \(\mu/J\) small, (N1) costs only its squared logarithm in place of a reciprocal power.

The reflection comparison for the mean uses the translation-invariant red edge order and its reflected blue order. On each layer \(x_1=k\) both one-visit probabilities at \(x\) dominate \(c\,\Pr_g(x\in\Gamma)\), as the reflection through that layer fixes \(x\) and the transported lower profiles fit under the blue endpoints with their original normalizer. Independence of the original currents followed by Cauchy–Schwarz over \(W\) proves \(\mu\ge c\ell_R^2/|W|\). Even the original containment and mandatory crossing of every layer give \(\ell_R\ge cR\), hence from (N1) alone a probability at least \(c/[R b_R(1+\log R)^2]\) on the square-marginal branch. A larger measured or proved bulk mass enters quadratically. The earlier first-site-per-layer estimate measured a narrower event than this one. [Layer-source comparison](layer-backbone-intersection.md)

## Exact contacts in separated cells

Tile space by cubes of integer side \(1\le s\le R\), intersected with \(W\) at its boundary. Let \(\mathcal N_s\) be the maximum number of different cubes containing a common native site which can be selected with pairwise set distance at least \(s\). Define
\[
 T_s=C b_s[1+\log_+(J/\mu)]^2,\qquad
 D_{s,R}=\sum_{s\le |z|_\infty\le C_0R}G(z)^2 .
\]
For \(\mu>0\),
\[
 \Pr\!\left(\mathcal N_s\ge
             \max\{1,c\mu/T_s\}\right)
 \ \ge\ c'\,\frac{\mu^2}{T_s\mu+J D_{s,R}} .                         \tag{N3}
\]
Color cubes by their three index residues modulo 3. Fix one color retaining a fixed fraction of the expected mass. In this class put \(Z=\sum_U\min(N_U,T_s)\). Applying (N2) at every tagged site in the retained cubes bounds the total truncation loss by \(CJ\exp[-c\sqrt{T_s/b_s}]\). Increasing the constant in \(T_s\) gives \(E Z\ge c\mu\). The sum of diagonal second moments is at most \(T_s\mu\). In distinct cubes use the two first-visit orders of the *same two paths*: their joint probability of both visiting \(x,y\) is at most \(C h^2G(x-y)^2\). Distinct cubes of this color have separation at least \(s\), so all off-diagonal terms together cost at most \(CJ D_{s,R}\). Paley–Zygmund gives \(Z\ge c\mu\) with the probability in (N3). A single visited cube contributes at most \(T_s\), proving the cell count. The selected cells witness actual intersections without independent resampling in the cells.

For instance a uniform positive probability of \(\zeta M\) such cells follows if \(\mu/T_s\gtrsim M\) and \(J D_{s,R}\lesssim\mu^2\). These are simultaneous quantitative conditions on the same radii. The lower bound \(R^{-o(1)}\) on a single native meeting does not imply these conditions.

## An independent check with a broad source profile

For the fixed Gaussian source template \(w_R\) of [the native mass budget][MASS], use two independent copies of its normalized \(w_R,w_R\) source law. Let \(\lambda_R=(G*w_R)(0)\), \(Q=Q_{\lceil KR\rceil}\) for its fixed large \(K\), and \(\mathcal B_R=\sum_z e^{-|z|^2/(4R^2)}G(z)^2\). The exterior-leg bound is \(C\lambda_R/R^3\), by the bounded convolutions and original normalizer. Formula (2) and its proof in [the mass budget][MASS] give \(E|\Gamma\cap Q|\ge c\lambda_R/(1+\mathcal B_R)\) via the subcritical susceptibility and finite-volume containment. Independence, identical source laws, and Cauchy–Schwarz then give \(\mu\ge c(\lambda_R^2/R^3)/(1+\mathcal B_R)^2\). Since \(B_{C_0R}\le C_K\mathcal B_R\), applying (N1) on \(Q\) gives
\[
 \Pr(\Gamma_1\cap\Gamma_2\cap Q\ne\varnothing)
 \ge c_K\frac{\lambda_R^2/R^3}
 {(1+\mathcal B_R)^3\,\log^2(2+\mathcal B_R)} .                     \tag{N4}
\]
Thus at global square marginal this independent experiment also gives \(R^{-o(1)}\) for literal native coincidence. This check allows the sources inside the counting box. Formula (N1) with the local length input treats the four separated profiles and the source-free window. The physical switching comparison from either pair of source experiments to its own Binder deficit preserves its pair weights. On the broad template the mass budget already gives a stronger lower bound for the Binder deficit via a larger contact event.

[TH]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-non-gaussian-tangent/work/native-thick-overlap.md
[MASS]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/magnetic-backbone-mass-budget.md

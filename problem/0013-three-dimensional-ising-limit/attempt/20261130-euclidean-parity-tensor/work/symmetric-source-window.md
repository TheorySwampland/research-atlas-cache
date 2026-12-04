# Native intersection at every radius for a fixed source geometry

The thick-slab estimate (T4) for the inherited four endpoint profiles uses containment on their selected critical radii. A symmetric choice of four fixed profiles supplies a source-free crossing on **every** sufficiently large integer radius on the same square-marginal branch. It gives two independent ordered native backbones \(\Gamma_1,\Gamma_2\) for which
\[
 \forall\varepsilon>0,\qquad
 \Pr\{\Gamma_1\cap\Gamma_2\cap W_R\ne\varnothing\}
             \ge c_\varepsilon R^{-\varepsilon}.                     \tag{S1}
\]
Here the law is the ordinary four-source law tilted just by the two original magnetic legs, \(W_R\) is a fixed-shape macroscopic slab disjoint from all four supports, and the bound is before any auxiliary vacuum is added. The fixed template uses a finite sum of translated bumps for each *terminal* profile. It keeps the original partner of every sampled endpoint. Assume \(G(z)=(1+|z|)^{-3/2+o(1)}\) and \(L(\beta_c e^{-v})=v^{-2/3+o(1)}\) as in [the thermal comparison (T1)–(T2)](thermally-filled-backbone.md). All exponents in the proof are uniform on fixed compact sets of rescaled separations bounded away from zero.

## A crossing of a prescribed face

In units of \(R\), center the first red profile at \(a_0=(-4,0,0)\), taking a nonnegative, nonzero, smooth bump of maximum one, invariant under signed coordinate permutations, supported in \(Q_{1/10}(a_0)\). Use the sum of its eight translates to the points \(a_0+20e\), \(e\in\{-1,1\}^3\), as the terminal red profile. Scale both by evaluation at \(x/R\). In each color independently randomize a fixed translation-covariant local exploration order by a uniform signed coordinate permutation, once for the entire path. This is a fixed sampling rule at every radius. It preserves the cubic symmetry of the red path law even when the initial deterministic tie-breaking order has a preferred direction. The underlying red current and its two-point endpoint distribution are unchanged.

The red path starts inside \(Q_{4R}(R a_0)\) and has to leave that cube before reaching its sampled terminal. The first visited vertex of its boundary is on the face \(x_1=0\) with probability at least \(1/6\), since the six faces are equivalent and cover the boundary. All its other coordinates there are at most \(4R\) in absolute value. This uses the first visit to a specified finite cube boundary and requires no path confinement outside the cube. Define
\[
 W_R=\{x: |x_1|\le R/5,\quad |x_2|,|x_3|\le5R\}.
\]
Take \(s=\lfloor R/20\rfloor\). For every candidate first hit \(u\) on that face, \(Q_{2s}(u)\subset W_R\); the source profiles stay at distance at least \(3R\) from \(W_R\). Each original source normalization is \(R^{6-3/2+o(1)}\) and the source convolutions near \(W_R\) are at most \(R^{3-3/2+o(1)}\). Hence (T1) applies with prefactor \(R^{-3/2+o(1)}\), without any fixed-factor comparison of legs at different radii. For every small fixed \(\delta>0\) take \(k=\lfloor R^{3/2-\delta}\rfloor\), \(v=R^{-3/2+\delta/2}\). The probability that some face site is visited but has fewer than \(k\) distinct red sites in its cube is at most
\[
 C R^{2-3/2+o(1)}
      \exp\{C v k-cR/(1+L(\beta_c e^{-v}))\}=o(1).
\]
It follows that \(\ell_R=E|\Gamma_1\cap W_R|\ge c k\) for all sufficiently large integer \(R\). The argument applies to finite free comparisons with the entire geometry fixed before exhaustion. The symmetry and translation statements use the resulting infinite free state.

## Reflecting the second original source

Use a fixed smooth blue starting profile equal to one on \(Q_{3/5}((4,0,0))\) and supported in the cube of radius one there. Take the sum of translates of such a blue bump to the centers \((4,0,0)+20e\) as its terminal profile. The minimum separation between the supports of any two *different* red/blue endpoint labels is a fixed positive multiple of \(R\). The initial pair of red supports is also separated, as is the blue pair. Both endpoints of both colors are outside \(W_R\).

For each \(x\in W_R\), reflection in the lattice plane through \(x\) perpendicular to the first axis fixes \(x\). Each reflected red endpoint bump is covered by the corresponding blue profile since its displacement from the blue center is at most \(2R/5\). The finite mixture of exploration orders is reflection invariant. Unnormalized path weights transform covariantly. After dividing by the original blue normalization, the ordinary blue visit probability at \(x\) therefore dominates \(c_R p_x\), where \(p_x=\Pr(x\in\Gamma_1)\) and \(c_R\) is the red-to-blue ratio of the two-point integrals. The square-marginal magnetic legs give \(c_R\ge R^{-o(1)}\). The blue sampling is a single original experiment, independent of the red one; the reflection varies only in this pointwise comparison.

Let \(N=|\Gamma_1\cap\Gamma_2\cap W_R|\). The two colors and Cauchy–Schwarz give \(E N\ge c_R\ell_R^2/|W_R|\ge R^{-2\delta-o(1)}\). The two-visit ordered backbone upper bound, with the true source normalizers, gives for each color
\(\Pr(x,y\in\Gamma_i)\le R^{-3/2+o(1)}G(x-y)\). Consequently \(E N^2\le R^{o(1)} B_{C R}=R^{o(1)}\). Cauchy–Schwarz now proves (S1) since \(\delta\) can be arbitrarily small. Each actual meeting joins the original four terminals in their two-current union. The probability can still decay to zero. The lack of a uniform lower bound for such physical events remains the obstruction to a non-Gaussian subsequential limit.

For a single compact nonnegative Binder test, choose a smooth \(F\) covering the four endpoint supports with positive margin. Their two leg integrals and \(G(F_R,F_R)\) all have exponent \(6-3/2\): the latter follows by summing \(G\) over an \(O(R)\) cube for the upper bound and over two separated boxes for the lower bound. Multilinearity and the pointwise nonnegative negative four-spin cumulant, or the original switching identity, give a lower bound for \(d_R(F)\) from the event (S1) times \(R^{-o(1)}\). This corollary preserves the every-radius subpower rate. Earlier inverse-bubble estimates give more direct bounds for a broad Binder probe. Formula (S1) measures the full native paths in a source-free window with all four source supports mutually separated.

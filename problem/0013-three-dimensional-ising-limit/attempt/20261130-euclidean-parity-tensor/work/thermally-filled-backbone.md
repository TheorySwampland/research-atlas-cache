# Local cooling of an ordered backbone

Two independent critical backbones in the reflected, separated four-source experiment of [the layer estimate](layer-backbone-intersection.md) have a common vertex in its source-free thick slab with probability at least \(c_\delta R^{-\delta}\) for every \(\delta>0\) on its square-marginal scales. This counts each distinct vertex of the two original ordered odd-edge trails. Intersection itself connects the physical currents. The following estimate also improves the number of inputs available to the two boundary transfer matrices at a reported near approach.

## How many distinct sites lie near an actual visit?

Write \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}\), \(q(r)=G(\lfloor r\rfloor e_1)\), \(u_R=\sum_{Q_R}G\), \(\bar h_R=u_R/R^3\), \(J_R=R^3\bar h_R^2\), and \(B_r=\sum_{Q_r}G^2\). Here \(Q_r(x)\) is the lattice cube of half-width \(r\) about \(x\). Begin on a finite free host at zero field. Let \(x\) be in the working region. Both source windows are outside \(Q_{4s}(x)\); the working region and this cube have fixed macroscopic clearance from the windows in the applications. Use the original endpoint weights \(f(a)g(b)G_\Lambda(a,b)\) divided by their original two-point sum. Assume this sum is comparable to \(R^6\bar h_R\), and each profile convolution with \(G\) is at most \(C R^3\bar h_R\) locally. The same comparison applies to individual pairs with comparable macroscopic legs. Under this law the critical ordered path \(\gamma\) satisfies, for \(0<v<1/4\),
\[
 \Pr\{x\in\gamma,\ |\gamma\cap Q_{2s}(x)|<k\}
 \le C\bar h_R\exp\!\left(Cvk-\frac{cs}{1+L(\beta_c e^{-v})}\right). \tag{T1}
\]
The cardinality counts vertices, including a revisited vertex just once. \(L\) is the homogeneous free sharp length of the locally weakened coupling. This local comparison extends the [one-site cooling estimate for the full positive source component, (4)][MARG] and the [odd-component cooling estimate][ODD] to the selected path.

For a fixed explored trail \(\gamma\) and its queried set \(I_\gamma\), write
\(z_D(J)=\sum_{\partial\eta=0}\prod_{e\in\eta}\tanh J_e\) on graph \(D\). Its unnormalized backbone weight is
\[
 \rho_J(\gamma)=
 \left(\prod_{e\in\gamma}\tanh J_e\right)
 \frac{z_{\Lambda-I_\gamma}(J)}{z_\Lambda(J)} .
\]
This follows by summing the unqueried even subgraphs once the first-odd-edge queries along the trail have been fixed. The set of admissible trails and their queries is unchanged at positive couplings. The partition-function ratio is nonincreasing in each coupling. For \(e\in I_\gamma\) this follows from the positive coefficients of \(z_\Lambda\). For \(e\notin I_\gamma\), the derivative of \(\log z_D\) equals \(\langle\sigma_{e^-}\sigma_{e^+}\rangle_D-\tanh J_e\); subtraction cancels the second term, and GKS compares the two domains.

Cool just the internal bonds of \(Q_{2s}(x)\) to \(\beta'=\beta_ce^{-v}\). The ratio of the critical to mixed bond factor on each traversed cooled edge is at most \(e^{Cv}\). The edge-self-avoiding trail uses at most \(6k\) such edges in the event of (T1). Sum its critical weights using the bound \(e^{Cvk}\rho_{\rm mix}(\gamma)\). The chain rule at the first visit to \(x\) bounds the sum of the mixed weights by \(G_{\rm mix}(a,x)G_{\rm mix}(x,b)\). This argument changes only the weight used in the upper bound. The denominator is the original critical one. [Backbone expansion and first-visit chain rule, (5.13)–(5.18)][ARM]

By the definition of \(L(\beta')\) there is a finite set containing the origin with diameter \(O(1+L(\beta'))\) whose free Simon–Lieb exit coefficients sum to at most \(1/2\). Starting at \(x\), apply its translated version successively to \(G_{\rm mix} f\) as long as that set and its incident exit edges are inside the cooled cube. At least \(\lfloor cs/(1+L(\beta'))\rfloor\) steps are admissible on every branch of this expansion. The endpoint weight vanishes inside those sets. Bound the terminal convolution by \(\sup G f\) in the retained working region using GKS. This gives exponential suppression with no boundary-area factor; do the same for the other leg. Dividing by the critical source normalization proves (T1). All cubes and their fixed margins may be kept inside the finite host. First take its free exhaustion at fixed \(R,s\), using the original path localization from the layer estimate. [Sharp length, definition 1.1][SHARP]

For the exponent statements use the remaining branch with \(G(z)=(1+|z|)^{-3/2+o(1)}\) and the corresponding homogeneous cold-side input
\[
 L(\beta_c e^{-v})=v^{-2/3+o(1)}\qquad(v\downarrow0).                \tag{T2}
\]
The conditional thermal implication on the axial endpoint \(p_*=\liminf[-\log q(r)]/\log r=3/2\) is proved in the [cache's two-axis estimates][AXIS] and recorded explicitly in [the crossover calculation][GHOST]. It concerns a homogeneous subcritical two-point observable, independent of either path. These exponents concern that branch; (T1) uses the measured sharp length at any coupling where it is applied.

## A literal intersection in the source-free slab

Use the fixed original profiles and the auxiliary positive red subprofiles from the [layer proof, (LI2)–(LI5)](layer-backbone-intersection.md). The two endpoints of the auxiliary current lie on opposite sides of a central slab of thickness \(2\epsilon R\). The auxiliary path crosses its middle plane and stays inside a fixed larger cube with probability at least \(3/4\) on the inherited scales. Enlarge the fixed tangential observation cutoff if needed. Center a cube of radius \(2s\), with \(s=\lfloor c_0R\rfloor\) and \(c_0>0\) sufficiently small, at the first crossing of the middle plane. On the containment event this cube lies inside the source-free slab \(W\), where the reflection/subprofile comparison holds. Its cardinality is bounded by \(CR^3\), as is \(|W|\). Only a smaller centered cube supplies the vertices; \(W\) itself can be cut off at fixed tangential width \(CR\).

Use a union bound in (T1) over all possible crossing sites in that macroscopic window. The probability of finding any visited site with fewer than \(k\) local vertices there is at most
\[
 C u_R\exp\!\left(Cvk-\frac{c'R}{1+L(\beta_ce^{-v})}\right).         \tag{T3}
\]
This pays for inspecting the path before centering the cube. For any \(0<\xi<1/4\), choose \(k=\lfloor R^{3/2-\xi}\rfloor\), \(v=R^{-3/2+\xi/2}\). Then \(vk\le1\), and by (T2) the negative term in (T3) is at least \(R^{\xi/3+o(1)}\) in magnitude. Consequently the auxiliary expected occupation \(\ell_R=E|\gamma\cap W|\) is at least \(ck\). More generally any integer \(k\) and \(v\) for which (T3) is at most \(1/4\) give \(\ell_R\ge k/2\).


A second application can use the station count already obtained. For nested central windows \(W_0,W\) with \(Q_{2s}(x)\subset W\) for \(x\in W_0\), put \(n_i=|\gamma\cap W_i|\), \(W_1=W\). Every station in \(W_0\) is thin at this \(s\) on \(\{n_1<k\}\). Summing (T1) and dividing by the number of witnesses yields the finite-radius bound
\[
 \Pr(n_1<k,\ n_0\ge k_0)
 \le \frac{C u_R}{k_0}
  \exp\!\left(Cvk-\frac{cs}{1+L(\beta_ce^{-v})}\right).              \tag{T3a}
\]
Use (T3) first in a narrower central slab with fixed proportional margins. On an event of probability at least one half this gives a deterministic \(k_0=R^{3/2-o(1)}\) by taking \(\xi\) to zero sufficiently slowly. For a second \(s=c_1R\) step, only \(1+\log_+(u_R/k_0)=o(\log R)\) has to be paid to retain fixed positive probability. This applies to the actual thermal length at the selected radius, without specifying a rate for the subpower factors.

For \(x\in W\) let \(p_x\) be its auxiliary path visit probability. Reflection about the layer through \(x\) fixes \(x\). The original red and blue path-visit probabilities separately dominate \(c p_x\) by the subprofile comparison, with mirrored exploration orders. This comparison is pointwise in \(x\), so the reflections varying from layer to layer do not change either path used to measure the joint event. For \(N=|\gamma_{\rm red}\cap\gamma_{\rm blue}\cap W|\), original independence and Cauchy–Schwarz give
\[
 EN\ge c\sum_{x\in W}p_x^2\ge c\ell_R^2/R^3.
\]
For each original color the first-visit chain gives \(\Pr(x,y\in\gamma_i)\le C\bar h_R G(x-y)\), including \(x=y\). Indeed both orders of first visit have two bounded external source legs, with their original two-point normalization. Multiplying the independent colors and summing gives \(E N^2\le C J_R B_{C R}\). Therefore
\[
 \Pr(N>0)\ \ge\ c\,\frac{\ell_R^4}{R^6 J_R B_{CR}}.                \tag{T4}
\]
On the stated branch \(B_{CR},J_R\le R^{o(1)}\). Taking \(\xi\) arbitrarily small proves \(\Pr(N>0)\ge c_\delta R^{-\delta}\) for every fixed \(\delta>0\) and all sufficiently large radii of these window scales. This is an unconditioned actual intersection of two ordered paths; the source partners, original near/far ratio and positive Wick fraction are those of the layer experiment. For comparison, choosing only one first site per layer had upper probability \(C/R\). The estimate needs all distinct visits within the thick slab. A lower bound that decays more slowly than every fixed power still allows the intersection probability to tend to zero. [The overlap estimate](native-backbone-overlap.md) gives a sharper moment bound for this same intersection.

## The number of inputs in a near-approach cell

Use the geometry of [the gap-transfer proof](backbone-gap-transfer.md). Suppose the same two native trails have, with probability \(\rho>0\), at least \(\zeta M\) separated candidate cells of mutual distance \(cR/M\) with one inter-trail gap at most \(g=M^{\alpha+o(1)}\) per cell. Here \(M=R^{o(1)}\to\infty\), and \(\log(2+J_R)\le M^{\lambda+o(1)}\). If \(\alpha>\lambda\), fix small \(\eta>0\) with \(2\eta<\alpha-\lambda\). Choose
\[
 v=M^{-\tfrac32(\alpha-\lambda-\eta)},\qquad
 k=\lfloor M^{(3\alpha-\lambda)/2-2\eta}\rfloor .
\]
Then \(g/(1+L(\beta_c e^{-v}))=M^{\lambda+\eta+o(1)}\), while \(vk\le M^{\lambda-\eta/2}\). Call a selected site thin if its own path has fewer than \(k\) distinct sites in \(Q_{2g}\) about it. Independence of the opposite color and the one-visit upper bound show that the expected number of thin sites in the working region with an opposite site within \(Cg\) is at most
\[
 C J_R(1+g)^3 \exp\{Cvk-cg/(1+L(\beta_c e^{-v}))\}=o(1).           \tag{T5}
\]
Different cells can be selected after observing both paths. On the near-approach event, outside the exceptional set from (T5), both inputs in each cell contain at least \(k\) sites lying within \(3g+3\) of its chosen red center.

Keep the cells satisfying both local row bounds \(K_{ij}\le H=M^{\lambda+o(1)}\) from [the original-report estimate, (G4)–(G5)](backbone-gap-transfer.md); this preserves order \(M\) cells with fixed positive probability. For the resulting \(k\) input sites on each shore use the full row and column estimate \(\|U_i\|\le C K_{ij}\), since they are a subset of the full local path. The common deleted domain and the neighbor charges give the further normalization \(1/(C K_{1j}K_{2j})\) as in [the upstream transfer, (12)][GAP]. The unpunctured finite-volume two-point function between any two inputs on opposite shores is at least \(c q(Cg)\) in the enlarged local box, by the same six-face estimate. It follows on this branch that
\[
 d_R(F)\ge c\min\{1,\ M k^2q(Cg)^2/H^6\}.                           \tag{T6}
\]
The inter-cell norm price is \(1+o(1)\) since the local cubes have polynomial width in \(M\) and the separation is \(cR/M\). The exponent of the second term in (T6) is at least \(1-7\lambda-4\eta-o(1)\), so \(7\lambda<1\) suffices for every fixed \(\alpha>\lambda\). When \(0<\alpha\le\lambda<1/7\), the earlier sparse-input bound (G2) applies. In particular the subpower-log regime \(\log(2+J_R)=M^{o(1)}\) allows every fixed polynomial \(g\le M^A\) when this near-approach supply is available (increase the declared upper bound to \(M^A\) if necessary). The original fourth cumulant estimate uses physical common-domain connections from both original sources. The available qualitative Yukawa refinements alone still leave the absolute near-approach supply unproved.

[MARG]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marginal-root-distribution.md
[ODD]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/visited-ball-mass.md
[AXIS]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/critical-field-alternative.md
[GHOST]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/ghost-crossover-scale.md
[GAP]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-backbone-gap.md
[ARM]: https://arxiv.org/html/2510.23423v2#S5.SS2
[SHARP]: https://arxiv.org/html/2404.05700v2#S1.SS1

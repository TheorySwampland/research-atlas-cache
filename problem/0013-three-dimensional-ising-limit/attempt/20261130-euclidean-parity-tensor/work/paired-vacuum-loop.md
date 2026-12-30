# A paired loop in a single critical vacuum current

Let \(D\) be a finite free subgraph of the cubic lattice, with positive Ising couplings \(J_e\). Draw a sourceless Ising current and retain its set \(\eta\) of odd edges. Independently at every vertex, uniformly match the incident occupied half-edges. The resulting closed trails partition the odd edges. A vertex may belong to several trails. Write \(e\sim f\) when the two occupied bonds are on the same trail, and \(p_D(e)=P_D(e\in\eta)\). The construction adds only local matching randomness to one ordinary parity sample. Pairings on Ising loop configurations are also discussed in the [random wire representation][WIRE]. Below all finite-graph estimates follow from the even-subgraph expansion.

## An exact thermal lower bound

For distinct bonds \(e,f\), put \(E_e=\sigma_u\sigma_v\) for \(e=uv\), \(t_e=\tanh J_e\), and \(w_e=t_e/(1-t_e^2)\). Conditional on \(e\) being odd, expose its entire paired loop by the exploration described below. Let \(D'\) be the graph left after the exposure, and assign a removed edge marginal zero. Then
\[
 P_D(e\sim f)=w_e w_f\,\operatorname{Cov}_D(E_e,E_f)
  +p_D(e)\,E[p_D(f)-p_{D'}(f)\mid e\in\eta]
  \ \ge\ w_e w_f\,\operatorname{Cov}_D(E_e,E_f).                  \tag{V1}
\]
This identifies a specific same-loop event in the uncompleted parity of one current.

Indeed \(\eta\) has weight proportional to \(\prod_{j\in\eta}t_j\) on even subgraphs. Remove an occupied anchor \(e=uv\). The conditional remaining parity has two sources \(u,v\) on \(D-e\). Keep its two half-edges from \(e\) as dangling ends, equivalently attach a forced occupied leaf at each end. Start at the first leaf and stop on the other leaf. At every arrival choose the matching partner uniformly among the remaining occupied half-edges. Such choices, followed by uniform matching of what remains, realize exactly the independent uniform vertex matchings. The other leaf may be visited at its *attachment vertex* earlier in the trail.

One can implement each choice by inspecting an independent random ordering of the untested incident candidates until finding the first odd candidate (a dangling end is always occupied). Record the intervening tested even edges, and remove them together with the traversed odd edges. Given the detailed record including choices of priorities, its constraints consist exactly of these fixed bits. After the trail closes, the removed odd set including \(e\) has empty boundary. The untested bits therefore have the ordinary even-subgraph law on \(D'\). Their subsequent matching can be done uniformly by deferred decisions. It is important to expose the extra tested even edges for this conditional law. Consequently
\[
  E[\mathbf1_{e\in\eta}\mathbf1_{f\in\eta}]
   = P(e\sim f)+p_D(e)E[p_{D'}(f)\mid e\in\eta].
\]
The spin partition function is a constant times \(\prod_j\cosh J_j\) times the parity partition function. Differentiation gives \(p_D(e)=w_e(G_D(u,v)-t_e)\), and a mixed derivative in distinct couplings gives \(\operatorname{Cov}(\mathbf1_{e\in\eta},\mathbf1_{f\in\eta})=w_e w_f\operatorname{Cov}(E_e,E_f)\). Ferromagnetic correlation monotonicity in the remaining bonds gives \(p_{D'}(f)\le p_D(f)\). This proves (V1). As a finite check, enumerating every even subgraph and all its local pairings on the free three-by-three square grid at uniform parity weight \(t=1/3\) gives nonnegative slack in (V1) for all 66 unordered pairs of distinct bonds. The smallest slack is \(1595/8999472\).

## The cyclic upper bound

Now take constant \(J_e=\beta_c\). For an edge \(e_i\) mark either endpoint \(x_i\). Set \(q(r)=G(0,r e_1)\) in the full free state and \(g(z)=q((\lfloor |z|_\infty/2\rfloor-2)_+)\), \(q(0)=1\). For \(k\ge2\) fixed,
\[
 P_D(e_1,\ldots,e_k\text{ on one loop})
 \ \le C_k\sum_{\text{cyclic orders }\pi}
         \prod_{i=1}^k g(x_{\pi(i+1)}-x_{\pi(i)}),\quad \pi(k+1)=\pi(1).
                                                                    \tag{V2}
\]
It suffices to prove this for distinct edges. Repetitions may be inserted consecutively; boundedly displaced endpoints have \(g=1\). To open the first edge use \(p_D(e)=t_e G_{D-e}(u,v)/(1+t_eG_{D-e}(u,v))\) from separating terms containing \(e\). On the two-leaf graph, with leaf-edge parity weights fixed for instance at \(1/2\), the sourced normalizer is \((1/2)^2 G_{D-e}(u,v)\). Its denominator in the path law thus cancels the factor \(G_{D-e}\) in \(p_D(e)\). Conditional on independent priority orders the drawn trail is the usual ordered two-source backbone up to its terminal leaf. Orders may equivalently be pre-sampled locally since the uninspected suffix at a vertex is uniformly ordered after every choice. Cut the backbone in visit order at each tagged bond, sum its two orientations, and remove all path restrictions on each intervening segment. Each segment has unnormalized weight at most a constant times the whole-space two-point function of its marks by the [ordered cut estimate](native-excursion-return.md). The two leaf segments carry the same bounds from their attachment points, by stripping an obligatory leaf edge or bounding its weight by one. Summation over orders proves (V2), uniformly over deleted graphs. For specified groups of marks lying on *different* loops the product of the separate cyclic upper bounds applies: expose a loop as above, then use fresh matching randomness for the remaining occupied half-edges and the uniform bound on the remaining graph, dropping its avoidance constraints. Iterate over groups.

For parallel axial translates \(e,f=e+n e_1\), (V1), (V2), and the [fixed critical bond-energy estimate (1)][ENERGY] give, in the infinite free state on the square-marginal branch,
\[
                         P(e\sim e+n e_1)=n^{-3+o(1)}.               \tag{V3}
\]
Here and below this branch has \(G(z)=(1+|z|)^{-3/2+o(1)}\) and the [corresponding cold-side length](thermally-filled-backbone.md). The lower bound for two windows in the next note uses the reflected *sum* (7) of [ENERGY], without requiring pointwise off-axis thermal lower bounds.

## Diameter through a fixed bond

The same opening gives, for a fixed bond of the homogeneous state,
\[
     P(e\text{ lies on a paired loop of diameter at least }L)
                          = L^{-3/2+o(1)}.                            \tag{V4}
\]
For the upper bound the opened path must make an excursion of radius at least \(L/2-O(1)\) between the neighboring attachment points. The ordered long middle-segment bound [(E2)](native-excursion-return.md), applied after the initial leaf and before the terminal leaf, costs \(C_\epsilon L^{-3/2+\epsilon}\), uniformly in every deleted domain. It allows later occurrences of the terminal attachment. Multiplication by \(p_D(e)\) again cancels the path normalizer. This upper bound also gives local tightness of the explored loop at each fixed edge along free exhaustion. Local parity and auxiliary orders have limiting distributions (finite parity marginals follow by differentiating in finitely many bond weights, or expanding the corresponding products of spin energies). Hence the finite-volume formulas give the stated infinite-volume bounds, and through each occupied bond the paired loop is finite almost surely on this branch.

For the reverse estimate, in the ordinary \(uv\) backbone experiment give \(e\) first priority at \(u\) and choose independent uniform priorities on the other edges. Escape past \(L\) entails that \(e\) was vacant, since otherwise the backbone terminates immediately. Given vacancy the parity is the \(uv\) law in \(D-e\). The opened vacuum trail can be coupled with this path until first reaching \(v\): the terminal leaf cannot affect an earlier choice. The ratio of its occupied-anchor mass to the \(uv\) vacancy probability is exactly \(t_eG_D(u,v)\), by the parity partition functions. Thus the rooted loop tail is at least \(t_eG_D(u,v)\) times this native escape probability. The [thermal derivative and shell estimate](energy-native-excursion.md) gives the matching lower exponent, also with this priority at \(u\). This completes (V4). By translation, the expected number of odd bonds in a box of side \(L\) belonging to a loop of diameter at least \(L\) is \(L^{3/2+o(1)}\).

[WIRE]: https://link.springer.com/article/10.1007/s00220-019-03474-9
[ENERGY]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/critical-energy-correlation.md

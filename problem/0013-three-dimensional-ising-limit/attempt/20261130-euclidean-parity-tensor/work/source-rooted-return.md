# A long return to the starting source of one magnetic backbone

Fix the ordinary critical zero-field free nearest-neighbor model in three dimensions and distinct sources \(a=0,\ b=Re_1\). Use a uniform independent priority order at each vertex when extracting the greedy odd-edge backbone. Write \(H_R(t,D)\) for its reaching distance at least \(D\) from \(a\) and subsequently visiting \(Q_t(a)\) before it stops at \(b\). The return may be to the starting site itself. With \(q(n)=G(0,ne_1)\), \(B_s=\sum_{Q_s}G^2\) and \(K_t=(1+B_{C(1+t)})^3\log(2+t)\), for \(100(1+t)\le D\le R/4\) and \(0\le t\le cR/\log(2+R)\),
\[
 \Pr^{a,b}(H_R(t,D))\ \le\ C(1+t)^{3/2}\sqrt{K_t}\ q(r),
 \qquad r=\max(1,\lfloor c_*D\rfloor).                              \tag{SR1}
\]
The constants \(c,c_*>0\) are fixed. For a fixed smooth nonnegative broad probe with a positive interior cube the normalized physical fourth-cumulant deficit consequently satisfies
\[
 d_r(F)\ \ge\
 \frac{c_F}{B_r K_t}\left(\frac{D}{1+t}\right)^3
                      \Pr^{a,b}(H_R(t,D))^2.                          \tag{SR2}
\]
In particular the target can be tested using a single deterministic two-source experiment. On the all-Gaussian alternative, at \(t=R^{\alpha+o(1)},D=R^{\beta+o(1)}\), \(0\le\alpha<\beta\le1\), the probability is at most \(R^{-3(\beta-\alpha)/2+o(1)}\). The same upper exponent holds for \(t=0\) with \(\alpha=0\). If the return probability at such scales exceeds this exponent by a fixed power on an unbounded sequence, a non-Gaussian field subsequence follows. The Binder test in (SR2) uses the ordinary broad spin observable even though the path readout only uses \(a,b\).

## A fresh plane and a single local volume

Pick one of the six signed coordinates in which the excursion reaches distance \(D\) from \(a\), and use the plane at signed coordinate \(\lfloor D/2\rfloor\) relative to \(a\). The first visit to this plane is taken on the path starting at \(a\), so every previous deletion lies on its near side. The [first-plane reflection inequality (M1)](reflected-native-excursion.md) gives the unnormalized weight bound \(C q(r)\) for a prefix reaching the plane and subsequently arriving at a specified occurrence of \(y\in Q_{3t+2}(a)\). Indeed sum the prefixes to the first plane hit \(p\). The leg to a timed \(y\) costs at most a constant times the residual first-hit two-point function \(G(p,y)\), by the bounded number of possible returns to \(y\). The folded magnetic inequality bounds this by the residual \(G(p,\theta y)\). The sum with that reflected leg is the ordinary \(G(a,\theta y)\le q(r)\). Earlier visits to \(y\) before the plane are allowed. At the fixed source radii one can use symmetric free exhaustion about each chosen plane.

Choose a returning occurrence on a successful report. The contiguous outgoing interval from it until exiting its radius-\(2t\) cube ends before the far terminal. With the [finite-scale sparse-prefix estimate (I2)–(I3)](interlaced-approach.md) there is a threshold \(k_t\ge c(1+t)^{3/2}/\sqrt{K_t}\). A dense interval gives \(k_t\) distinct candidate return tags; for a sparse interval its summed exit weight in the inherited graph is at most \(1/k_t\). Use \(k_t=1\) at bounded \(t\). Summing the \(O((1+t)^3)\) possible tags in either case gives at most
\[
 C\,\frac{(1+t)^3}{k_t}\,q(r)\,
     \frac{\sup_{v\in Q_{3t+2}(a)}G(v,b)}{G(a,b)}.
\]
The normalized last leg includes the actual \(ab\) two-point denominator. MMS bounds its ratio by \(q(R-\lceil3t+2\rceil)/q(R)\). The positive axial transfer representation makes \(\log q(n)\) convex, so \(q(R-m)/q(R)\le q(R)^{-m/R}\) for integers \(0\le m\le R\), since \(q(0)=1\). The critical \(q(R)\ge cR^{-2}\) follows from the infrared bound and [the critical two-point lower bound used in (S3)](thermal-shell-contact.md). The ratio is uniformly bounded on the stated range. This proves (SR1). The [inverse-bubble estimate (2)][BUB] and MMS give \(r^3 q(r)^2\le C_F B_r d_r(F)\), implying (SR2).

For an **exact** return one has a sharper statement at any homogeneous coupling, for all distinct terminals \(a,b\), even when \(D>|a-b|\). For a site plane \(P\) missing \(a\), stop at its first hit and demand a subsequent return to exactly \(a\). The remaining terminal leg after the first such return is bounded by \(G_\beta(a,b)\) by GKS, exactly cancelling the source normalizer. At the plane the first-hit leg back to \(a\) has no extra occurrence factor. Applying (M1)'s folded bound to it yields
\[
 \Pr_\beta^{a,b}(\text{hit }P\text{ and subsequently return to }a)
 \le G_\beta(a,\theta a),\qquad
 \Pr_\beta^{a,b}(H_R(0,D))\le 2d\,q_\beta(2D).                      \tag{SR7}
\]
The second statement uses a cubic lattice of dimension \(d\) with its \(2d\) face planes; it denotes the same return event for the chosen terminals. Earlier visits to \(a\) before the plane are allowed, and histories hitting the true terminal earlier only decrease the numerator. At three-dimensional criticality (SR2) at \(t=0\) therefore applies uniformly in the other terminal with \(r=2D\) and no \(K_t\) factor. Under all-Gaussian scaling the maximal radius of any return to the starting source has uniformly bounded moments of every order below \(3/2\), by summing (SR7) with \(q(n)=n^{-3/2+o(1)}\).

A deterministic local-energy diagnostic uses adjacent \(a,b\). Let \(\delta_D=G(a,b)-G_{Q_D(a)}^{\rm free}(a,b)\). Each native bridge staying inside the cube has individual weight bounded above by its free-cube weight, by deletion monotonicity. Hence \(\delta_D\) is at most the unnormalized mass reaching a face. Equation (M1) applied to these six faces gives \(\delta_D\le 6 q(2D-1)\). The same Binder estimate now gives
\[
 d_{2D-1}(F)\ \ge\ c_F \frac{D^3\,\delta_D^2}{B_{2D-1}} .           \tag{SR8}
\]
On the all-Gaussian alternative this energy difference is at most \(D^{-3/2+o(1)}\). A lower bound \(\delta_D\ge D^{-3/2+\eta}\) for some \(\eta>0\) on unbounded radii would exclude that alternative using only ordinary two-spin expectations in the critical free state and the finite free cube. No lower bound of this strength is established here.

## Paying for the two source stars

The exact-return event \(H_R(0,D)\) admits a physical lower bound using one short magnetic bridge and a two-point function after its exploration. Work first in a finite free host containing a fixed margin about the two stars. Choose three distinct neighbors \(A,B,C\) of \(a\) and one neighbor \(E\) of \(b\), with \(R\) large. Remove \(a,b\) and their incident bonds and call the remaining graph \(H\). Under the ordinary independent-priority \(A,B\) sourced law on \(H\), write \(\gamma\) for its backbone and \(I_\gamma\) for all bonds queried in this extraction. Put \(L_D=\{\max_{v\in\gamma}|v-a|_\infty\ge D\}\). Then
\[
 \Pr^{a,b}(H_R(0,D))\ \ge\
 c\,E^{A,B}_H\!\left[\mathbf1_{L_D}
                  \frac{G_{H-I_\gamma}(C,E)}{G_H(C,E)}\right] .       \tag{SR3}
\]
The constant is uniform in the radii and in the chosen four neighbors. Thus the cost of requiring specific odd stars at the two physical sources is bounded. The quotient retains the possible loss of the continuation to the distant terminal after the short bridge has made its excursion.

Write \(s=\tanh\beta_c\), \(z_H=\sum_{\partial\eta=0}s^{|\eta|}\). In the original \(a,b\) sourced ensemble restrict the odd star bonds at \(a\) to precisely \(aA,aB,aC\) and the odd star bonds at \(b\) to precisely \(bE\). The induced boundary on \(H\) is \(A\triangle B\triangle C\triangle E\), denoting the symmetric difference of their singleton sets. Require that \(aA\) has first priority at \(a\), \(Ba\) first priority at \(B\), and the star bonds \(Ca,Eb\) last at their respective off-source vertices. These extension conditions have jointly a fixed positive probability independent of the restricted orders of bonds inside \(H\).

Start along \(aA\). For a specified consistent \(A\)-to-first-\(B\) backbone prefix \(\gamma\) with the restricted orders in \(H\), its unnormalized mass on \(H\) with the four defects is
\[
                       \rho_H(\gamma)\,G_{H-I_\gamma}(C,E).
\]
This follows directly by exposing the present edges and queried absent edges and summing the remaining parity completions with their two remaining sources. It allows \(\gamma\) to visit \(C\) or \(E\). The two last-priority conditions there ensure that the original exploration continues along exactly this prefix whenever its prescribed next odd bond is present. At its first arrival at \(B\), the next bond is \(Ba\), returning the physical trace to \(a\) before hitting \(b\). Distinct prefixes give disjoint events on this star sector. Integrating their priority orders gives the right side of (SR3) multiplied by
\[
 c_0 s^4 (z_H/z_\Lambda)\frac{G_H(A,B)G_H(C,E)}{G_\Lambda(a,b)} .
\]
This factor is bounded below uniformly. Expanding over at most twelve star bonds gives \(z_\Lambda/z_H\le(1+s)^{12}\). The correlation \(G_H(A,B)\ge c\) follows from a bounded detour avoiding \(a\) and GKS. To bound the remaining ratio, expand \(z_\Lambda G_\Lambda(a,b)\) over all odd subsets of the two stars. Each nonnegative coefficient multiplies an even spin moment on \(H\) with an odd number of neighbors from each star. The magnetic pairing upper bound for this moment gives at most a constant times \(\max_{u\sim a,v\sim b}G_H(u,v)\), since any complete pairing contains a cross-star leg and all other factors are at most one. One can derive this upper bound by successively extracting the path from a source to the first other source and using the chain rule and GKS after each cut. The bounded detours between different neighbors on each star and the GKS lower product bound compare this maximum to \(C G_H(C,E)\). These estimates are uniform along free exhaustion. They prove (SR3) at the exact critical coupling with the original terminal weights.

The quotient in (SR3) is an observable on each realized short trace. By [mixed-domain switching (ST3)](backbone-source-transfer.md) it is the probability that \(C,E\) are joined using only edges of \(H-I_\gamma\) in the union of an \(H\)-source current \(CE\) and an independent \((H-I_\gamma)\)-vacuum current. The latter is precisely the residual current after the ordinary \(AB\) reveal. If this connection fails, the \(CE\) sourced current must traverse an edge of \(I_\gamma\); it thereby hits a vertex of the \(AB\) trace. Consequently
\[
 \Pr^{a,b}(H_R(0,D))\ \ge\
 c\,[\Pr_H^{A,B}(L_D)-
       \Pr_H^{AB,CE}(L_D,\ \text{all four terminals joined})]_+ .     \tag{SR4}
\]
Both terms use the unchanged near-bridge distribution. The joined term only counts reports on which that bridge actually reached distance \(D\). A deterministic lower estimate for the first term is \(1-G_{H\cap Q_D(a)}(A,B)/G_H(A,B)\): paths failing \(L_D\) stay inside \(Q_D\) and deleting all exterior bonds can only increase their individual backbone weights. The total four-terminal joining probability is \(-U_4^H(A,B,C,E)/(2G_H(A,B)G_H(C,E))\) by switching. Using it in place of the restricted joined term is valid but may lose the whole lower bound. Formula (SR3) records which continuation weight has to survive on the long reports.

This near-bridge boundary cost has a positive expression in ordinary thermal observables. Remove all edges of \(H\) crossing the boundary of \(Q_D(a)\), then restore them in any deterministic order. Let \(H_{j-1}\) be the graph immediately before restoring \(e_j=u_jv_j\). The one-bond Boltzmann factor gives the exact identity
\[
 G_H(A,B)-G_{H\cap Q_D(a)}(A,B)
   = \sum_j\frac{s\,\operatorname{Cov}_{H_{j-1}}
      (\sigma_A\sigma_B,\sigma_{u_j}\sigma_{v_j})}
                {1+sG_{H_{j-1}}(u_j,v_j)} .
\]
All terms are nonnegative by GKS. Thus (SR4) supplies an original-law lower using this sum divided by \(G_H(A,B)\), with the explicitly restricted four-terminal joining term subtracted. Its positivity at the size required by (SR2) remains unproved.

## The exact pairing law on the two stars

The integer \(t=0\) readout itself can be recovered from a finite list of boundary pairings without any transfer loss. Condition on the odd-edge graph of the original physical \(ab\) current. Let \(S,T\) be its sets of occupied odd star bonds at \(a,b\), respectively. Their cardinalities are odd and at most five. At each vertex other than \(a,b\), independently choose a uniform perfect matching of all its incident odd half-edges. Regard \(a,b\) as removed, leaving their incident odd bonds as boundary stubs. The off-source matchings decompose the odd graph into strands pairing those stubs and closed trails. Let \(c_\times\) count strands pairing a stub of \(S\) to a stub of \(T\). Let \(l_D\) count strands pairing two stubs of \(S\) which reach distance at least \(D\) from \(a\). Then
\[
 \Pr^{a,b}(H_R(0,D)) =
       E^{a,b}\!\left[\frac{2l_D}{c_\times+2l_D}\right] .            \tag{SR6}
\]
In particular \(c_\times\) is odd and at least one. If the two stars have respectively three and one occupied odd bonds, the quotient equals \(2/3\) times the indicator that the unique \(S\)-to-\(S\) strand is long. This star sector has probability at least a fixed constant uniformly in \(R\): for the specific four bonds used above its probability is \(s^4(z_H/z_\Lambda)G_H(A,B,C,E)/G_\Lambda(a,b)\), bounded below by the already-paid factor by GKS.

For the proof, ignoring even bonds, the original independent orders induce a uniform random permutation of the incident odd bonds at each vertex. At a nonterminal interior visit, the next departure is uniform among the remaining unused odd bonds other than the incoming bond. After any previous departures the surviving relative order remains uniform. The same conditional rule is obtained by revealing the partner of the incoming odd half-edge in a uniform perfect matching. Incoming bonds already used at earlier steps are absent in either exploration. This proves the equality in law of the greedy path up to its first visit to \(b\) and traversal along these independently paired strands, with the unpaired source choosing a uniform remaining stub for each departure. It holds conditionally on the odd graph. The off-source pairing can now be drawn in full before the source is queried.

Each short \(S\)-to-\(S\) choice consumes its two stubs and returns to \(a\), without touching any other strand edge. A long \(S\)-to-\(S\) choice succeeds, and any of the \(c_\times\) cross choices terminates at \(b\). Among the short loops, either stub leads to the same consumed strand. Thus the chance of selecting a long loop before the first cross equals \(2l_D/(c_\times+2l_D)\). For instance, induct on the number of short loops: if the first departure selected a short loop, the two counts in this quotient are unchanged. This proves (SR6) in finite volume. For infinite free exhaustion the start-reachable strands suffice: a reached strand is explored as the usual physical backbone, which is finite at the fixed source radius. More explicitly, conditional on any finite exterior draw each \(S\) stub is chosen first with probability at least \(1/5\). The finite-source backbone escape bound (M2) therefore bounds the chance that any of these finitely many strands goes out past a distant auxiliary box by at most five times the physical path escape probability. This latter probability tends to zero on exhaustion in the critical free state, so the finite-volume formula passes to the limit. Formula (SR6) measures the diameter on the actual strands, including all their possible interior re-visits. Occupation of a large connected component by itself does not control which incident stubs are paired there.

## An unconditional exact-return lower bound

For \(1\le D\le c R\) there is also a direct estimate with no exponent input,
\[
                     \Pr^{a,b}(H_R(0,D))\ge e^{-C(D+1)}.             \tag{SR5}
\]
Take an axis-aligned rectangular lattice polygon through \(a\) with length \(O(D+1)\) and diameter greater than \(D\), in a cube of side \(O(D+1)\) that excludes \(b\). For example use side lengths \(D+1\) in the negative first-coordinate direction and one in the second coordinate. Its bonds can all be made odd while preserving the conditional source parity, with a cost \(e^{-C(D+1)}\) uniform in the revealed exterior. To see this, translate the polygon by one step in the third coordinate, join each polygon vertex to its translate, and include all these bonds in a graph \(F\). The graph left inside \(F\) after deleting the original polygon edges is connected on all its vertices. Conditional on parities outside \(F\), the defect in \(F\), including the source at \(a\), is even in total by feasibility. Prescribing every polygon bond odd changes no defect and leaves a completion on this connected remaining graph. Its conditional probability is at least \((s/2)^{|F|}\). Require the forward bond along the polygon to have first local priority at each polygon vertex, at cost at least \(6^{-|P|}\) for its edge set \(P\). This forces the original greedy path to trace the whole polygon and return to its source before going on to \(b\). On \(D=o(\log R)\) the lower bound is subpower in the terminal separation. At \(D=R^\beta\), \(\beta>0\), it lies below the polynomial threshold in (SR1). A matching lower bound for a macroscopic return is open.

[BUB]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md

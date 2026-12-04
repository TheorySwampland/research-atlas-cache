# Tail of the number of separated close approaches

Use the two independent ordered native paths of the [four-source packing estimate](near-approach-count.md). The source-free window \(W\), its fixed macroscopic margin, and the normalized endpoint laws are as in (C1). Set \(\bar h_R=u_R/R^3\), \(J_R=R^3\bar h_R^2\), and let \(g\ge1\) be the largest distance between opposite-color marks. Require the red marks in different selected pairs to be separated by at least \(s\ge 20(g+1)\). Let \(\mathcal N(s,g)\) be the maximum number of such pairs with marks in \(W\). For fixed \(\mu,\gamma>0\), on the square-marginal branch, whenever \(g\asymp R^\gamma\) and the indicated margin is available,
\[
 \Pr\{\mathcal N(s,g)\ge R^\mu\}\le \exp[-R^{\mu/2-o(1)}].           \tag{P1}
\]
In particular each fixed \(\kappa<\mu/2\) gives an upper bound \(\exp(-R^\kappa)\) for all sufficiently large indicated radii. The earlier first-moment estimate (C2a) gave a power upper bound for this same event. The estimate below also applies to the all-radius symmetric profiles: their source-leg prefactor and \(J_R\) can then be replaced by \(R^{-3/2+o(1)}\) and \(R^{o(1)}\), respectively.

## Factorial moments with the physical separation retained

Let \(q(t)=G(\lfloor t\rfloor e_1)\) and set
\[
 {\cal B}_{s,R}=1+\sum_{c_0s\le |z|_\infty\le C_0R}
                 q(\lfloor |z|_\infty/2\rfloor)^2 .
\]
The constants allow for bounded shifts of the marks inside their witness cubes. This quantity is bounded by \(C(1+B_{C R})\) by axial comparison and shell counting: each shell of radius comparable to \(r\) has \(O(r^3)\) sites, and on a smaller three-dimensional shell of comparable radius \(G(z)\ge q(|z|_1)\ge q(c r)\). In the square-marginal case \({\cal B}_{s,R}=R^{o(1)}\). Define
\[
 L_v=L(\beta_ce^{-v}),\qquad
 A=C(1+g)^3\big[k^{-2}+\exp(Cvk-cg/(1+L_v))\big],\qquad
 A_+=\max(1,A)
\]
for an integer \(k\ge1\) and \(0<v<1/4\). There are fixed constants, independent of \(m,n,R\), such that
\[
 \Pr\{\mathcal N(s,g)\ge n\}
 \le C(1+J_R)\exp\!\left[-c\sqrt{\frac{n}{A_+{\cal B}_{s,R}}}\right].
                                                                         \tag{P2}
\]
Constants can depend on the endpoint and observation geometry. The probability bound can always be truncated at one.

For a selected approach label it dense if both paths have at least \(k\) sites within \(2g\) of their own mark. Otherwise label it by a color with fewer than \(k\) sites there, using either color if both are thin. For any one type let \(N_*\) denote the largest packing consisting of that type. With \((h)_m=h(h-1)\cdots(h-m+1)\), for each integer \(m\ge1\),
\[
 E (N_*)_m
   \le C^m J_R (m!)^2\,{\cal B}_{s,R}^{\,m-1} A_+^m.                 \tag{P3}
\]

For the dense type, choose a maximizing packing by a deterministic rule. Each ordered list of \(m\) distinct packed approaches supplies at least \(k^{2m}\) lists of physical pairs \((x_i,y_i)\) of true sites within \(5g\). The boxes around the red marks are disjoint, so an individual list of physical red sites decodes its original ordered list uniquely in that report. All red chosen sites are mutually separated by at least \(s-4g\), and all blue by at least \(s-6g\). Bound the count of lists by summing their visit probabilities. For ordinary ordered native visits on a single path the bound is \(C\bar h_R\) times the sum over its possible first-visit orders of the products of \(m-1\) magnetic legs, by [the native chain estimate (G3)](backbone-gap-transfer.md). The two colors are independent. For each of the at most \([C(1+g)^3]^m\) choices of offsets \(y_i-x_i\), apply Cauchy–Schwarz to the sum over the \(x_i\)'s for each pair of orders. In each squared-chain sum choose the first site in \(O(R^3)\) ways and sum squared legs along the chain. Every step has the displayed shell cost \({\cal B}_{s,R}\). For the blue chain the fixed offsets make \(x\mapsto y\) a translation in each index. This proves the dense bound with \(A=C(1+g)^3/k^2\).

For the red-thin type, sum the visits to \(m\) candidate red marks \(x_i\) and blue marks \(y_i\) with \(|x_i-y_i|\le g\). In this sum all marks are deterministic before a current is drawn. Cool the internal couplings in **all** the disjoint \(Q_{2g}(x_i)\) in the red graph. On the event counted, the critical red trail traverses at most \(6km\) cooled bonds. Its unnormalized weight is bounded by its mixed-temperature weight times \(e^{C v k m}\), using the monotonicity of the high-temperature partition ratio in [the one-cube proof (T1)](thermally-filled-backbone.md). Divide by the original magnetic source normalization. For each order, apply the backbone chain bound in the mixed graph. For the outgoing leg from *each* \(x_i\), run the cold Simon–Lieb iteration for \(\lfloor c g/(1+L_v)\rfloor\) steps before evaluating its terminal magnetic leg. All the exit sites stay within \(g\) of \(x_i\). For a distinct marked site \(x_j\), the remaining leg is at most \(q(\lfloor |x_i-x_j|_\infty/2\rfloor)\) by the separation and GKS. If the outgoing leg ends at an external source profile, its convolution has the original uncooled macroscopic upper bound. This pays one factor \(C e^{-cg/(1+L_v)}\) per red mark, including the final mark, while retaining the spatial decay in each different-mark leg. A cold site on the other end of a leg needs no independent estimate there. The unchanged incoming external leg and the true normalizer supply the usual \(C\bar h_R\). The same fixed-offset squared-chain calculation now proves (P3), with the second term of \(A\) in place of \(A\). Exchanging colors proves the blue-thin estimate. In particular sparsity is paid for every selected thin site, even on reports selected for having an unusually large packing.

If the total packing has size at least \(n\), one type has size at least \(n/3\). For \(m\le n/6\), its falling factorial then exceeds \((n/6)^m\). In (P3) use \(m!\le m^m\) and take \(m=\lfloor c\sqrt{n/(A_+{\cal B}_{s,R})}\rfloor\); adjust constants when this is less than one. Markov's inequality and the three types give (P2). For \(g=R^{\gamma+o(1)}\), take \(k=\lfloor g^{3/2-\delta}\rfloor\) and \(v=g^{-3/2+\delta/2}\) with any small fixed \(\delta>0\). The branch input \(L_v=v^{-2/3+o(1)}\) makes the exponential term smaller than any power of \(g^{-1}\). Thus \(A_+\le C_\delta(1+g)^{2\delta}\), and (P1) follows by sending \(\delta\) to zero in the bound for each proposed exponent \(\kappa<\mu/2\). All estimates first hold on finite free hosts at fixed scales, with the magnetic source normalization controlled upon exhaustion. Fixed constants per mark have been kept inside \(C^m\).

## A finite-scale bound using the measured bubble

There is a branch-independent bound when \(s\ge80(g+1)\) and the observation region has the enlarged source clearance used in [the finite-scale thermal estimate (B7)](bubble-native-intersection.md). Write \(b_g=1+B_{C_1g}\), \(l_g=\log(2+b_g)\) and take \(\mathcal J=R^3h_1h_2\) from the actual ordered-visit and cooling prefactors \(C h_i\) of the two colors. Then
\[
 \Pr\{\mathcal N(s,g)\ge n\}\le C(1+\mathcal J)
     \exp\!\left[-c\sqrt{\frac{n}{b_g^3 l_g\,{\cal B}_{s,R}}}\right].
                                                                         \tag{P4}
\]
This refinement uses the two-stage choice from (B7) at every label simultaneously. For large \(g\) and \(b_g\le\sqrt g\), use occupancy thresholds
\[
 k_0\ge c g^{3/2}/(b_g^{3/2}\sqrt{\log g}),\qquad
 k_1\ge c g^{3/2}/(b_g^{3/2}\sqrt{l_g})
\]
from (B4) at \(t_0=K\log g\) and \(t_1=K'l_g\). The choices in (B4) permit a per-label factor \(C e^{-c t_i}\) even if only the outgoing magnetic leg is cooled: choose its fixed coefficient in \(k_i\) small enough. There are now five types. For each of the two colors a first-stage failure means there are fewer than \(k_0\) native sites of that color in the \(2g\)-cube of its approach mark. The preceding sparse factorial-moment estimate pays at most \(C g^3e^{-c t_0}\) per label.

If both colors pass the first stage but one has fewer than \(k_1\) sites within \(6g\) of its approach mark, label by a deficient color. Each such pair supplies \(k_0^2\) ordered pairs of first-stage native sites separated by at most \(5g\). In the deficient color every new marked site's \(2g\)-cube lies entirely inside the deficient \(6g\)-cube. Thus all these new labels are second-stage thin. Apply the simultaneous cooling proof to their centers and divide by \(k_0^{2m}\) for \(m\) selected pairs. The per-label factor is at most \(C(g^3/k_0^2)e^{-c t_1}\le C\), using \(g^3/k_0^2\le Cb_g^3\log g\), the critical \(b_g\ge c\log g\), and a sufficiently large fixed \(K'\). Finally a pair passing both stages supplies \(k_1^2\) ordinary pairs at distance at most \(13g\). Its per-label charge in (P3) is at most \(C g^3/k_1^2\le Cb_g^3l_g\). The separation keeps all required same-color cubes disjoint at every stage. Choose a single deterministic type in each tie, and apply the factorial-moment bound to the largest packing of each type. One has size at least \(n/5\), so the previous moment optimization gives (P4). For \(b_g>\sqrt g\), following the trajectory to an exterior endpoint deterministically supplies at least \(c g\) sites in each \(2g\)-cube. The resulting dense-type factor \(Cg\le C b_g^2\) suffices. Bounded \(g\) costs only a constant. This proof does not require the two colors or the individual cells to have independent histories after a successful approach.

## A close portion of macroscopic diameter

Suppose some contiguous subtrail of the red path, contained in \(W\), has maximum-norm diameter at least \(R^\tau\), and every vertex of that subtrail is within \(g\asymp R^\gamma\) of a blue site in \(W\), with \(0<\gamma<\tau\le1\). A signed coordinate realizes that diameter. Choose red sites on that coordinate at level spacings \(20(g+1)\) and one nearby blue site per level. They give a packing of order \(R^{\tau-\gamma}\). Therefore the probability of this event is at most \(\exp[-R^{(\tau-\gamma)/2-o(1)}]\). The two paths may traverse their respective sites in different orders. The same bound at the level of exponents holds conditional on their having an exact common site in the slab of (S1) or (T4), since that conditioning divides the original probability by at worst \(R^{o(1)}\). This controls extended portions of the two native paths staying close on the same realization. A single meeting is compatible with this exclusion. The estimate provides no scale-independent lower bound for a single meeting or the Binder deficit.

## A lower bound for separated exact contacts

Let \(N\) count exact common sites in \(W\), \(\mu=EN>0\), and \(\mathcal N_s\) count the maximum number of occupied side-\(s\) cells with pairwise set distance at least \(s\), as in [the exact-contact estimates (N1)–(N3)](native-backbone-overlap.md). Set \(T_r=C(1+B_{C_0r})[1+\log_+(\mathcal J/\mu)]^2\), with \(C_0\) large enough to cover differences in \(W\) at \(r=R\). For each prescribed integer \(1\le s\le R\),
\[
 \Pr\!\left\{\mathcal N_s\ge\max(1,c\mu/T_s)\right\}
       \ \ge\ c'\mu/T_R .                                             \tag{P5}
\]
Thus the lower bound (N1) for one exact meeting also certifies multiple separated meeting cells whenever \(c\mu/T_s>1\). Both (P5) and the second-moment bound (N3) apply, so one may take their larger lower bound after matching the constant in the contact threshold.

Choose the residue class of cells from (N3) whose expected common-site count is at least \(\mu/27\). Its capped count \(Z=\sum_Q\min(N_Q,T_s)\) has \(E Z\ge c_0\mu\) for a fixed \(c_0>0\), by (N2). On every pair of paths, \(Z\le N\) and \(Z\le T_s\mathcal N_s\). The same tagged estimate (N2) at scale \(R\) gives \(E[N\mathbf1_{N>T_R}]\le c_0\mu/4\) after increasing the common constant in \(T_r\). The event \(Z<c_0\mu/4\) costs at most another \(c_0\mu/4\) in expected \(Z\). The remaining event retains expected \(Z\) at least \(c_0\mu/2\), with \(Z\le T_R\) there. It has probability at least \(c_0\mu/(2T_R)\), and witnesses the indicated number of separated exact contacts on those same two paths. The estimate for each specified scale requires no independence between contact cells.

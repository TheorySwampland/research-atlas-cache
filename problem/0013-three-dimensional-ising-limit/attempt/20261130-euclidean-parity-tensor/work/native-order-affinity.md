# Joint visit orders and a moderate-deviation bound for native intersection

Let \(\Gamma_1,\Gamma_2\) be the two independent ordered critical backbones of [the original four-source experiment](native-backbone-overlap.md), with its thick source-free window \(W\), and set \(N=|\Gamma_1\cap\Gamma_2\cap W|\), \(\mu=EN\). A one-color ordered visitation chain costs at most \(Ch\) for its two exterior legs with that color's native source normalization already paid. Put \(J=R^3h^2\). The previous tagged estimate (N2) bounded the \(k\)-th common-site moment using two independent factorials from the two visit orders. On scales where the squared two-point function is spread over many distinct distance shells, only one factorial is needed through an explicit order cutoff.

Use the maximum norm throughout. Choose \(D=\lceil C_0R\rceil\) at least the diameter of \(W\), and put
\[
 b=B_D=\sum_{|z|\le D}G(z)^2,\qquad
 p(z)=b^{-1}\mathbf1_{\{|z|\le D\}}G(z)^2,\qquad
 \omega=\max_{j\ge0}\sum_{\{2^j\le 1+|z|<2^{j+1}\}}p(z).
\]
Define \(L_k=\lceil\log_2(64(k+1))\rceil\), \(e_k=(2L_k+1)k^2\omega\), and \(n=k+1\). For each fixed \(x\in W\), all integers \(k\ge1\) satisfy
\[
 E[\mathbf1_{\{x\in\Gamma_1\cap\Gamma_2\}}N^k]\le
     C h^2 b^k\, n!\,2^k
       \left[\sum_{d=0}^{k}(d+1)^{n/2}
                        \min\{1,e_k^{\,d/2}\}\right]^2 .             \tag{O1}
\]
In particular, when \(2^{k+3}e_k\le1\), the square bracket is at most two. For all sufficiently small \(\omega\), this covers every \(1\le k\le K=\lfloor c_0\log(1/\omega)\rfloor\) with an absolute \(c_0>0\). The shell condition is directly checkable at finite \(R\). It tends to hold for each fixed \(k\) if \(B_D\to\infty\) and \(B_{2r}/B_r\to1\). These two properties apply in the all-Gaussian contradiction branch: divergence is an input at three-dimensional criticality, and the inverse-bubble fourth-cumulant bound forces the slow variation. Indeed a finite number of shells contribute \(O(1)/B_D\), while each remaining dyadic shell has mass at most \((B_{2r+O(1)}-B_{r-O(1)})/B_D\), which is uniformly small at large \(r\) by monotonicity and the fixed-factor comparison. The truncated last shell is treated with \(B_{2D}/B_D\to1\). The exponent \(G(r)=r^{-3/2+o(1)}\) alone would allow concentration in occasional shells. [Bubble estimate (2) and slow variation (4)][BUBBLE]

## The square root of a path density

In a moment term fix \(k+1\) distinct labels \(0,\ldots,k\). Label \(0\) denotes the prescribed site \(x\), while \(z_1,\ldots,z_k\) are summed over \(W\); repeated **positions** are allowed. The two orders \(\pi,\tau\in S_n\) give products of internal Green functions along two Hamiltonian paths on the same labels. For an order \(\pi\) define a probability mass on \((\mathbb Z^3)^k\) by
\[
 P_\pi(z_1,\ldots,z_k)=\prod_{i=1}^{k}
         p\!\left(z_{\pi(i)}-z_{\pi(i-1)}\right),\qquad z_0=x,
\]
where positions within the permutation are indexed from \(0\). The \(k\) directed increments in a given order uniquely recover the \(k\) unknown positions, even when \(0\) is an internal label. One integrates the increments both backwards and forwards from \(x\). Thus the increments under \(P_\pi\) are independent with common law \(p\). Translation symmetry and evenness of \(G\) are consistent with reversal of the order.

On \(W^k\) the magnetic chain of internal links for \(\pi\) equals \(b^{k/2}\sqrt{P_\pi}\). Use the true ordered-backbone chain upper bound in each color and enlarge the sum over positions to the full lattice. This bounds the left side of (O1) by
\[
       Ch^2 b^k\left\|\sum_{\pi\in S_n}\sqrt{P_\pi}\right\|_2^2.      \tag{O2}
\]
The squared norm sums all pairwise Hellinger affinities. The bound applies also when a label coincides with another one: its diagonal internal leg is \(G(0)=1\), and the ordering upper bound includes a permissible consecutive placement. The auxiliary \(P_\pi\)'s occur only in this evaluation of the deterministic magnetic sum. All source weights on the left are the independent physical source weights.

## Counting allowed orders at fixed physical positions

Call a chain separated if the numbers \(\lfloor\log_2(1+|z_{\pi(i)}-z_{\pi(i-1)}|)\rfloor\) differ by more than \(L_k\) for every pair of its links. On any fixed configuration of \(m\le k+1\) labeled sites there are at most \(2^{m-1}\) such orders. Here and below the same \(L_k\) is used even on shorter chains.

To prove the count, take any separated order on the sites. If \(m\ge3\), the largest jump has length \(t>0\). The sum of lengths of all remaining jumps is smaller than \(t/8\) by the dyadic spacing. Cutting the largest jump leaves two nonempty contiguous groups, each of diameter at most \(t/8\), whose mutual distances are at least \(7t/8\). The diameter of the full labeled configuration lies in \([t,9t/8]\). Thus the two groups are recovered from the *positions alone*: connect any two labels at distance less than half that diameter and take components. Every separated order uses these same two groups contiguously. Applying the same argument inside each group gives at most two orientations per split. For one label the count is one, and for two labels the bound two also covers coincident positions. This proves the claim. No assumption about genericity, random angles or the sharpness of the triangle inequality is needed.

In the sequence of \(k\) increments for order \(\pi\), scan in that order. Retain a dyadic index when its difference from every previously retained index is greater than \(L_k\), and reject it otherwise. Write \(d_\pi\) for the number rejected. Conditional on the past under \(P_\pi\), the chance of a rejection is at most \(k(2L_k+1)\omega\). For any specified \(d\) rejection times, iteration gives the \(d\)-th power of this bound. A union bound over the times gives
\[
              P_\pi(d_\pi\ge d)\le \min\{1,e_k^d\},\qquad d\ge1 .     \tag{O3}
\]
On the other hand, at fixed positions the number of orders with \(d_\pi=d\) is at most \(2^k(d+1)^n\). Removing their \(d\) rejected links gives \(d+1\) ordered nonempty runs. Assign all \(n\) labels to those runs in at most \((d+1)^n\) ways. Each run is separated, and the product of the allowed-order counts over the runs is at most \(2^k\).

Apply Cauchy–Schwarz pointwise to the sum of \(\sqrt{P_\pi}\mathbf1_{\{d_\pi=d\}}\) over its contributing orders. Integrate the resulting \(2^k(d+1)^n\sum_\pi P_\pi\mathbf1_{\{d_\pi=d\}}\), use (O3), and sum the \(L^2\) norms over \(d\) before squaring. Equation (O2) gives (O1). When \(2^{n+2}e_k\le1\), the inequality \(d+1\le 2^d\) bounds the bracket by \(\sum_{d\ge0}2^{-d}=2\). For each fixed \(k\) and \(\omega\to0\), the bracket is \(1+o_k(1)\). Thus the leading squared-chain sum is at most \((1+o_k(1))\,2^k(k+1)!\,b^k\). The argument also applies locally with \(D\) the diameter bound for a smaller region and the corresponding shell masses.

The fixed-order limiting contraction and its coefficient for an individual pair of permutations are worked out in the [hierarchical chain calculation](hierarchical-chain-contraction.md).

## Recovering an ordinary intersection probability

Summing (O1) over the tagged site bounds \(E N^{k+1}\le C J (k+1)!(2b)^k\) throughout the order interval \(1\le k\le K\) above. It follows either by truncating \(E[N\mathbf1_{\{N>T\}}]\), or by Hölder applied to \(E[N\mathbf1_{\{N>0\}}]\), that
\[
 \Pr(N>0)\ \ge\ \frac{c\mu}{b}\,
    \max_{1\le k\le K}\frac{1}{k+1}
    \left(\frac{\mu}{C J}\right)^{1/k} .                            \tag{O4}
\]
Here \(C\) may be chosen so that \(\mu\le C J\) by the single-visit bound for each color. For \(z=1+\log(CJ/\mu)\le K\), choose \(k=\lfloor z\rfloor\). Then
\[
                     \Pr(N>0)\ \ge\ \frac{c\mu}{b\,z}.              \tag{O5}
\]
This saves one power of \(z\) over (N1) in the stated interval. More generally (O4) can be maximized together with (N1). At threshold \(T\) between \(Cb\) and \(cKb\), choosing \(k\) a sufficiently small multiple of \(T/b\) shows \(E[N\mathbf1_{\{N>T\}}]\le C J e^{-cT/b}\). These bounds quantify the mass lost by counting multiple visits in the same two original trajectories.

The bubble factor in this argument has a precise source. Even one **identical** red and blue visit order has full unbounded squared-chain sum \(b^k\). If \(x\) is in the macroscopic interior of \(W\), restricting every step to \(Q_{\lfloor cR/k\rfloor}\) for a small geometry-dependent \(c\) keeps every label in \(W\) and gives at least \(B_{\lfloor cR/k\rfloor}^k\). For fixed \(k\) this is \((1-o_k(1))b^k\) on the slowly varying branch. Thus the ordering gain removes the extra factorial in the indicated range, while the common diagonal magnetic chains still carry the entire bubble. These chains bound the physical visit law from above. A uniform positive lower bound for the native four-terminal connection still requires control of the actual visitation weights or an additional source of contacts.

## Four common sites in incompatible visit orders

There is an explicit four-source test for a Binder deficit at a possibly smaller radius. Count each set of four distinct common sites in \(W\) once, ordered by first visit on the red backbone. Let \(X_\times\) count those whose first-visit order on the blue backbone is \(2413\) or \(3142\) in these labels. No partner is changed in this count. These two permutations are reversals of one another. Each uses the three edges complementary to the red path \(12,23,34\) in the complete graph on four vertices. Unlike the fourth moment of the total occupation, their magnetic contraction has one common distance scale to leading order.

Set \(q(t)=G(te_1)\), \(s_0=1\), \(s_j=2^{3j}q(2^j)^2\) for \(j\ge1\), and take \(D\) the window diameter bound above. For \(D\ge2\), anchored at \(z_1=0\), define
\[
 {\cal T}_D=\sum_{z_2,z_3,z_4}\prod_{1\le a<b\le4}g_D(z_a-z_b),
 \qquad g_D(z)=G(z)\mathbf1_{\{|z|\le D\}} .
\]
At finite \(D\), with constants independent of \(D\),
\[
 {\cal T}_D\asymp\sum_{0\le j\le\lfloor\log_2D\rfloor}s_j^3,\qquad
 EX_\times\le C J\,{\cal T}_D.                                      \tag{O6}
\]
The second inequality cuts each path at the *specified* four first visits. Its one-color upper bound has just that order, with normalization \(Ch\) and the three indicated internal legs. Multiply the two independent color bounds, sum over the first site (\(O(R^3)\) choices) and extend the other three to the lattice. This gives (O6) including the two possible blue orders.

For the diagram upper bound, choose a minimum spanning tree in the maximum-norm metric on the four labeled positions. List its three links in increasing length, breaking ties deterministically. Denote their dyadic radii by \(a\le b'\le c\), using radius one for zero or unit length. When an edge joins two previous clusters, all pairs across them are at distance at least its length, by the minimum spanning tree cut property. The multiplicities of the six pair legs in these three successive mergers are \(1,2,3\) if a pair first grows to a triple, and \(1,1,4\) if the final merger joins two pairs. The number of configurations with the indicated tree, order and radii is bounded by \(C a^3(b')^3c^3\); an anchored tree is determined by its three displacements. Upper-bound a pair kernel by the axial \(q\) of its dyadic radius, using one at radius one. Put \(s(a)=s_{\log_2 a}\), and similarly for \(b',c\). The shell contribution is bounded in the two cases by
\[
 C(a/c)^{3/2}s(a)^{1/2}s(b')s(c)^{3/2},
 \qquad C(ab'/c^2)^{3/2}s(a)^{1/2}s(b')^{1/2}s(c)^2 .
\]
In either case bound the product by a constant times \(s(a)^3+s(b')^3+s(c)^3\) by weighted AM–GM. For a fixed one of the three shell indices, the sum of \((a/c)^{3/2}\) over the other two is bounded by a convergent geometric series with at most a linear factor in the index range. Both cases and all finitely many tree orders thus cost at most the sum in (O6).

For the lower bound take \(r=2^j\) for each sufficiently large \(j\) with \(r\le D\). Put \(z_2\) in the disjoint shell \(r/64<|z_2|\le r/32\), and put \(z_3,z_4\) in \(Q_{\lfloor r/32\rfloor}\). There are at least \(c r^9\) choices. Every difference has lattice \(\ell^1\) distance at most \(r\), so the MMS lower comparison gives at least \(q(r)\) per leg. Summing proves the lower bound; a fixed finite number of small shells can be absorbed using the all-zero configuration. The lower bound is for the deterministic magnetic diagram. It asserts no lower bound on the physical pattern count.

The same axial comparison gives \(\sum_j s_j\le C B_D\). For \(j\) sufficiently large, use the shell \(2^j/16<|z|\le2^j/8\) of volume comparable to \(2^{3j}\), on which \(G(z)\ge q(2^j)\). These shells are disjoint, each covered by a bounded number of dyadic shells in the definition of \(\omega\). Thus (O6) in particular gives
\[
 \frac{EX_\times}{J B_D^3}
 \le C\sum_j\left(\frac{s_j}{B_D}\right)^3
 \le C\left(\max_j\frac{s_j}{B_D}\right)^2
 \le C'\omega^2 .                                                     \tag{O7}
\]
If a sequence of true source scales has \(EX_\times\ge\theta J B_D^3\) for some fixed \(\theta>0\), a shell at \(t=2^j\le D\) must have \(s_j\ge c\sqrt{\theta}\,B_D\). Since \(B_D\to\infty\) at three-dimensional criticality, these radii are unbounded. The axial lower comparison in \(Q_t\) gives \(J_t=t^{-3}(\sum_{Q_t}G)^2\ge c s_j\), and \(B_t\le B_D\). The fixed broad positive probe \(F\) in [the inverse-bubble inequality (2)][BUBBLE] consequently has \(d_t(F)\ge c_F\sqrt{\theta}\) along these radii. This is a sufficient condition for a non-Gaussian subsequential limit expressed through two actual native visit orders. Ordinary fourth moments of the contact count can be carried by coinciding orders even when (O7) tends to zero. The required pattern supply for (O7) has not been established in the critical lattice experiment.

## A normalized hierarchy that attains the bubble cost

There is a positive finite hierarchical model in which the marginal two-point *envelope*, the ordered joint-occupation upper bounds and local filling at every occupied point coexist with a vanishing probability of a common site. This tests the logical strength of these geometric estimates. The model samples sets of sites. It has no Ising spin field, no connected odd-edge path, and no physical switching identity.

Fix \(\tau>0\) and a sufficiently large constant \(j_0\). At radius \(R=4^n\) start with the entire grid cube of side \(R\). Each active cube of side \(4^j\) independently chooses exactly \(K_j\in\{8,9\}\) of its \(64\) children of side \(4^{j-1}\), uniformly without replacement. For definiteness put \(N_j=\lfloor\tau\log(1+j/j_0)/\log(9/8)\rfloor\), take \(K_j=9\) when \(N_j>N_{j-1}\) and \(K_j=8\) otherwise. Large \(j_0\) makes each increment zero or one. Hence \(a_j=\prod_{i\le j}(K_i/8)=(9/8)^{N_j}\asymp(1+j/j_0)^\tau\). The surviving unit cubes represent marked lattice sites.

The one-site probability is \(h_n=8^{-n}a_n\), and each occupied \(j\)-cube has exactly \(8^j a_j\) marked sites. In particular the ball of any occupied point at scale \(r\), \(1\le r\le R\), has between constant multiples of \(r^{3/2}a_{\lfloor\log_4 r\rfloor}\) marks. For the lower bound use its entire containing cube of side \(4^{\lfloor\log_4 r\rfloor}\); for the upper bound cover the ball by a bounded number of cubes of that side. Boundary truncation does not affect the containing cube.

Define the comparison kernel \(G_*(z)=h_{\lfloor\log_4(1+|z|)\rfloor}\) with \(h_0=1\). It obeys \(G_*(z)=|z|^{-3/2+o(1)}\) at infinity, and \(B_*(R)=\sum_{|z|\le R}G_*(z)^2\asymp\sum_{j=0}^n a_j^2\). Thus \(B_*(R)/\log R\) diverges, \(B_*(2R)/B_*(R)\to1\), and the maximal normalized dyadic shell mass is \(O(1/n)\). For several specified site labels, order them by a fixed depth-first ordering of the subdivision tree. Requiring all their ancestral child edges has probability at most the product of the child marginals over the union of these edges. Indeed, uniform sampling without replacement makes the inclusion probability of \(l\) prescribed children at most \((K_j/64)^l\). The first mark costs \(h_n\). When the next mark is added, the new child edges start at the lowest common ancestor of it and the preceding mark in this order. If that ancestor has side \(4^j\), their product costs \(h_j\le G_*(z-z')\). Equal positions cost one. This gives the physical-style upper bound \(h_n\) times one visit chain and hence the upper bound by the sum of chains used in (O2).

Now take two independent copies. In a parent retained by both, the number \(X_j\) of common children is hypergeometric with mean \(m_j=K_j^2/64\). Let \(s_j\) be the probability of some common site starting from a common \(j\)-cube. The exact normalized composition is
\[
 s_0=1,\qquad s_j=1-E(1-s_{j-1})^{X_j}.
\]
For \(0<t\le1\), let \(F_j(t)=1-E(1-t)^{X_j}\). Uniformly in \(j\), \(ct^2\le m_jt-F_j(t)\le Ct^2\): the lower bound uses the event \(X_j=2\) of uniformly positive probability, and the upper bound uses the second factorial moment. Also \(ct\le F_j(t)\le m_jt\). Hence the increment \(1/F_j(t)-1/(m_jt)\) lies between two strictly positive constants. Multiply the reciprocal recursion by \(\prod_{i\le j}m_i=a_j^2\) and sum. With \(\mu_*=R^3h_n^2=a_n^2\) the expected number of common sites, this gives
\[
          s_n\asymp\frac{a_n^2}{\sum_{j\le n}a_j^2}
              \asymp \frac{\mu_*}{B_*(R)}
              \asymp\frac1{\log R}.
\]
Thus even deterministic local mass of order \(r^{3/2}a_{\lfloor\log_4r\rfloor}\) throughout the marked sets does not imply a positive intersection floor from ordered occupation upper bounds and shell spread alone. In this normalized example (O5) has the correct order with \(J=\mu_*\). Obtaining a stronger conclusion for the source currents requires an Ising-specific geometric or correlation estimate beyond those inputs.

[BUBBLE]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md

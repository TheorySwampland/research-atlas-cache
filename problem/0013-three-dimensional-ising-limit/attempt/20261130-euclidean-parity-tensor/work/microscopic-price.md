# Microscopic cycle price under the original source law

Date: 2026-11-30. Status: proved finite-volume estimate in this attempt. This note concerns only Ising problem 0013.

## Result and scope

The raw cycle-code tensor of a source-conditioned FK graph cannot discard microscopic cycles at zero Euclidean spectral price. On the full graph in a three-dimensional box, its price is of volume order with exponentially high probability. On the FK component containing a prescribed connected source pair, its price is proportional to that component's **actual number of vertices**, with a uniform exponentially small lower-tail exception.

The latter statement does not identify source-component mass with ambient box volume. It gives a necessary condition for a proposed raw-price bound of order the source separation. A quotient that removes source-invisible cycles is a different tensor and is not ruled out by this result.

Throughout, the code is binary but the tensor coefficients are in \(\mathbb C\). The price \(H\) is one compatible Euclidean spectral-price system from the Euclidean tensor geometry theorem, with logarithms to base two. Each edge party is placed at its physical edge midpoint. No spatial regrouping of edge parties is used.

## 1. Deterministic cycle extraction

For a finite nearest-neighbor graph \(K\subset\mathbb Z^3\), write
\[
 Z(K)=\{\xi\in\mathbb F_2^{E(K)}:\partial\xi=0\},\qquad
 T_{Z(K)}=\sum_{\xi\in Z(K)}\bigotimes_{e\in E(K)}e_{\xi_e}.
\]

Suppose \(K\) contains \(s\) vertex-disjoint open unit plaquettes \(\gamma_1,\ldots,\gamma_s\). Contract every edge party outside their union against \(e_0^*\). The remaining code is the direct sum of the one-dimensional cycle codes of these plaquettes, so this is an exact local restriction to
\[
 \bigotimes_{j=1}^s\Delta_{\{m_e:e\in\gamma_j\}}(2).
\]
The four edge midpoints of a unit plaquette form a square of side \(1/\sqrt2\). Its perimeter is \(2\sqrt2\), and its normalized mean width is \(\sqrt2\). Hence
\[
 \boxed{H(T_{Z(K)})\ge\sqrt2\,s.}                                      \tag{1}
\]

The local parity-check/copy-tensor construction in [four-region-cycle.md](four-region-cycle.md) gives
\[
 H(T_{Z(K)})\le |E(K)|\le3|V(K)|.                                    \tag{2}
\]
For a source path \(\gamma\) in \(K\), the affine source-code tensor
\[
 T_{\gamma+Z(K)}=\sum_{\xi\in Z(K)}\bigotimes_e e_{\gamma_e+\xi_e}
\]
differs from \(T_{Z(K)}\) by an invertible bit flip on each edge party. Therefore its price is exactly the same. Multiplication by any nonzero normalization scalar likewise leaves the price unchanged.

## 2. Conditional finite energy

Let \(\Lambda\) be a finite rectangular vertex box, with the original free FK-Ising measure at coupling \(\beta>0\). Put
\[
 p=1-e^{-2\beta},\qquad t=\frac{p}{2-p}=\tanh\beta.
\]
Given all other edges, an edge's FK conditional opening probability is \(p\) if its endpoints are already connected, and \(t\) otherwise. In particular it is at least \(t\).

Let \(A\) be an increasing event of positive probability; the application is \(A=\{a\leftrightarrow b\}\). Condition on all edges except an unrevealed edge \(e\). If \(A\) holds with \(e\) closed, the additional conditioning leaves the ordinary conditional opening probability unchanged. If \(A\) holds only with \(e\) open, the conditional opening probability becomes one. The remaining case has zero probability under conditioning on \(A\). Thus
\[
 \phi_{\Lambda,\beta}(\omega_e=1\mid
              \omega_{E\setminus\{e\}},A)\ge t.                       \tag{3}
\]
By averaging, the same bound holds after any adaptive history of already exposed edges, provided \(e\) has not been exposed. It is valid when the next queried edge is selected from that history.

Consequently, for any four unrevealed edges selected before their values are inspected,
\[
 \phi_{\Lambda,\beta}(\text{all four open}\mid\text{history},A)
       \ge\delta,\qquad \delta:=t^4.                                 \tag{4}
\]
The critical specialization is \(\beta=\beta_c\); no critical exponent or cluster-volume estimate is used below.

## 3. Adaptive exploration of the source component

Assume each side of \(\Lambda\) has at least two vertices. Partition each coordinate interval into intervals of length two or three. Their Cartesian products partition \(\Lambda\) into vertex-disjoint blocks \(B\), with
\[
                         8\le |B|\le b:=27.
\]
If all side lengths are even, use only \(2\times2\times2\) blocks and take \(b=8\).

Under \(\phi(\,\cdot\mid A)\), explore the full open component \(K_a\) of \(a\) as follows.

1. Enter the block containing \(a\) at vertex \(a\). Subsequently, enter a previously untested block only when a revealed open inter-block edge reaches it from a vertex already known to be connected to \(a\).
2. At the first entry into a fresh block at vertex \(v\), none of its internal edges has been inspected. Choose by a fixed deterministic rule a unit plaquette lying wholly in that block and containing \(v\). Such a plaquette exists at every vertex because each coordinate interval has length at least two.
3. Inspect the four plaquette edges first. Record a success if all four are open. By (4), its conditional success probability is at least \(\delta\).
4. Inspect the remaining internal edges of that block. Add the internal open component of every reached entry vertex to the set of known source-connected vertices. Query the inter-block edges out of all such vertices. If a later entrance reaches another internal component in an already tested block, update reachability using its already exposed internal graph; do not perform another plaquette test there.
5. Stop when no unqueried edge can leave the known source component.

This is ordinary finite exploration with a specified order of internal queries. Every tested block contains a vertex of \(K_a\), and every block meeting \(K_a\) is eventually tested. If \(N\) is the number of tests and \(M_a=|V(K_a)|\), then
\[
                         M_a/b\le N\le M_a.                           \tag{5}
\]
Every successful tested plaquette belongs to \(K_a\), because its entrance vertex is already connected to \(a\). Successful plaquettes from different blocks are vertex-disjoint. Let \(S\) be the number of successes. Equation (1) gives
\[
                         H(T_{Z(K_a)})\ge\sqrt2\,S.                   \tag{6}
\]

The exploration is performed directly under the source-conditioned FK law. No unweighted replacement of that law, uniform measure on supports, or conditioning after an encounter is made.

## 4. Lower tail at the random number of tests

Write \(I_j\) for the success indicator of the \(j\)-th test. Immediately before that test, its existence and its chosen block and plaquette are known, and
\[
             \mathbb P(I_j=1\mid\text{pre-test history},A)\ge\delta.
\]
Boundary exploration between two tests may reveal additional edges; it does not change the process below. Let
\[
 \eta=-\log(1-\delta+\delta e^{-1}),\qquad
 \alpha=\frac12-e^{-1}>0,
\]
where these logarithms are natural. At each performed test the multiplicative update
\[
 \exp(\eta-I_j)
\]
has conditional expectation at most one. Stop the updates at termination and pad the process by constant values to the deterministic total number of blocks. This produces a nonnegative supermartingale, so
\[
       \mathbb E\exp(\eta N-S)\le1.                                  \tag{7}
\]
In particular \(\eta\ge(1-e^{-1})\delta\), and for every \(n\ge0\),
\[
 \mathbb P(S<\delta N/2,\ N\ge n\mid A)
       \le \exp(-\alpha\delta n).                                    \tag{8}
\]
This argument accounts for the dependence between the stopping size \(N\) and the successes. Conditioning on the final value of \(N\) and asserting independent Bernoulli trials would not be justified.

Define
\[
 c_H=\frac{\sqrt2\,\delta}{2b},\qquad c_T=\frac{\alpha\delta}{b}.
\]
By (5)--(6), the event \(H(T_{Z(K_a)})<c_HM_a\) implies \(S<\delta N/2\). Therefore
\[
 \boxed{
 \mathbb P\bigl(H(T_{Z(K_a)})<c_HM_a,\ M_a\ge m\mid A\bigr)
                  \le e^{-c_Tm},\qquad m\ge0.
 }                                                                    \tag{9}
\]
Together with (2), this says that the raw source-code price is comparable to the actual source-component mass, apart from the stated lower-tail event.

For the expectation, the event that a \(j\)-th test is performed is known before its outcome. Summing conditional success probabilities gives
\[
 \mathbb ES\ge\delta\mathbb EN\ge(\delta/b)\mathbb EM_a.
\]
Thus
\[
 \boxed{
 \frac{\sqrt2\,\delta}{b}\,\mathbb E[M_a\mid A]
 \le\mathbb E[H(T_{Z(K_a)})\mid A]
 \le3\mathbb E[M_a\mid A].
 }                                                                    \tag{10}
\]

If \(|a-b|_1\ge\rho R\), connectivity implies \(M_a\ge\rho R+1\) deterministically. The lower comparison in (9) then fails with probability at most \(e^{-c_T\rho R}\), uniformly in the outer box.

## 5. Full graph and source component are different budgets

For the **full** FK graph \(\omega\) in \(\Lambda\), choose one deterministic unit plaquette per block. These plaquettes are vertex-disjoint. Exposing them successively under \(\phi(\,\cdot\mid A)\) again gives conditional success probability at least \(\delta\). Here the number of trials is deterministic and at least \(|\Lambda|/b\). Equations (1) and (8) imply
\[
 \mathbb P\left(H(T_{Z(\omega)})<c_H|\Lambda|\mid A\right)
                 \le e^{-c_T|\Lambda|},
 \qquad H(T_{Z(\omega)})\le3|\Lambda|.                                \tag{11}
\]
In a box of side comparable to \(R\), this is a raw price of order \(R^3\) with exponentially high conditional probability. Thus a full-graph raw-price upper bound \(CR\) cannot hold on a source-conditioned family of fixed positive probability.

For the **source component**, (9)--(10) instead involve \(M_a\). They give no statement that \(M_a\) is of order \(R^3\). In particular, they do not exclude source components of order \(R\).

More precisely, for any \(C>0\),
\[
 \mathbb P(H(T_{Z(K_a)})\le CR\mid A)
 \le
 \mathbb P\bigl(M_a\le(C/c_H)R\mid A\bigr)
       +\exp\bigl[-c_T(C/c_H)R\bigr].                                \tag{12}
\]
Consequently, retaining fixed positive probability while imposing a raw \(O(R)\) price would require source mass \(O(R)\) on a family of comparable probability. Whether critical source-conditioned clusters admit or exclude such a family is a separate probabilistic question. It is not answered by Euclidean spectral pricing or by finite energy.

## 6. Two colors and the original source-weighted mixture

For a fixed quadruple \((a,b,c,d)\), the original coupling in [shared-parity-routing.md](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md) samples two independent FK graphs and conditions on
\[
 E=\{a\leftrightarrow b\text{ in red}\}
       \cap\{c\leftrightarrow d\text{ in blue}\}.
\]
This conditional law is the product of the two corresponding source-conditioned laws. Apply (9)--(10) to their source components \(K_r,K_b\). If both source distances are at least \(\rho R\), then
\[
 \mathbb P\bigl(
 H(T_{Z(K_i)})\ge c_H|V(K_i)|\text{ for }i=r,b
 \mid E\bigr)\ge1-2e^{-c_T\rho R}.                                  \tag{13}
\]

Let \(w_{abcd}\ge0\) be any prescribed source weights and let
\[
 \mathcal N=\sum_{a,b,c,d}w_{abcd}G_{ab}G_{cd}>0.
\]
Sample the endpoints with probabilities \(w_{abcd}G_{ab}G_{cd}/\mathcal N\), and then use the above conditional FK law. All constants and bounds are uniform in endpoints. Averaging therefore preserves (13) whenever the weight is supported on the stated separated source pairs. It also preserves each expectation comparison (10) without any separation assumption. Equivalently, all estimates may be multiplied by \(w_{abcd}G_{ab}G_{cd}\) and summed before normalizing.

This keeps the actual two-point source bias and its normalizer. In particular, no lower bound on an unweighted family of geometric configurations is substituted for source-weighted probability.

## 7. Consequence for a cycle quotient and the volume limit

The raw code contains a positive density of microscopic source-attached cycles. Their cost persists even in the affine source sector. A proposed \(O(R)\) upper budget must therefore specify which tensor is being compressed.

* For the full raw FK code, the claimed budget is ruled out on every fixed-positive-probability source-conditioned family by (11).
* For the raw source-component code, the budget entails the small-component event in (12). No unproved critical mass lower bound is inserted here.
* For a source-relevant trace or quotient, (11) does not apply automatically. A cycle lying in the kernel of the actual trace map can be removed without changing that trace. A valid quotient construction must preserve the source affine offsets, the original two-point normalizer, and the physical placement used by its price estimate. The present result neither constructs nor rules out such a quotient.

All displayed tensor statements concern finite graphs and finite tensors. The constants are uniform in the outer free box. The original infinite-volume problem can first be treated in a finite box for each fixed source experiment and then exhausted, using the source coupling and its usual finite-volume limits. No spectral price for an unspecified tensor with infinitely many legs is asserted. In particular, a bound involving the full ambient volume must not be carried into the thermodynamic limit as a finite source-scale budget.

## Source

* [Physical cycle extraction and local-network upper budget](four-region-cycle.md).
* [Original source-conditioned FK law and affine cut traces](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md).
* [Euclidean spectral-price theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex).

The new input in this note is the source-component block exploration and its stopped lower-tail estimate. The FK conditional opening formula and the tensor extraction are written out above so that the original conditioning and the random stopping size can be checked directly.

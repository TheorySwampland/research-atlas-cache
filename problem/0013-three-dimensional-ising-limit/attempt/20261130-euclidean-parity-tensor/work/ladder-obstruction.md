# A linear-price ladder with exponentially small connection

## Result

There are finite, actual critical FK source records on the cubic lattice for which the cycle-space tensor has Euclidean price \(O(R)\), while the conditional probability of physical four-source joining decays exponentially in \(R\). The calculation is exact for odd supports and yields an exponential upper bound for the full integer-current supports under the exact FK coupling. Every affine cut-family connection certificate must have an exponentially large second-moment denominator on these records.

The records have positive probability in the original finite-volume critical model. No scale-uniform lower bound for their original source-weighted mass is claimed. The result excludes a deterministic price-to-probability implication, not an averaged critical theorem.

## 1. The graph and the affine cycle parameters

Let \(L_n\) be the width-one ladder with columns \(0,1,\ldots,n\), two vertices per column, a vertical rung in every column, and two horizontal edges between each consecutive pair. It has \(3n+1\) edges and cycle dimension \(n\). Use the same FK source component \(K=L_n\) in both colors. For an explicit finite-volume record, let both whole FK graphs consist of this component and isolated remaining vertices. More generally, since the two source components have the same vertex set and neither color has a FK edge leaving it, other FK components cannot supply an exterior connection.

Place the red sources at the top and bottom of column zero, and the blue sources at the top and bottom of column \(n\). Choose the left vertical rung as red source path and the right vertical rung as blue source path. A uniform cycle has independent fair coefficients on the \(n\) elementary plaquettes. Write these coefficients as
\[
r_1,\ldots,r_n,
\qquad b_1,\ldots,b_n
\]
for the two independent colors. All additions below are modulo two.

For red, both horizontal edges across link \(i\) have parity \(r_i\). Its vertical parities are
\[
1+r_1,\quad r_i+r_{i+1}\ (1\le i<n),\quad r_n.
\]
For blue, the horizontal parities are \(b_i\), and its vertical parities are
\[
b_1,\quad b_i+b_{i+1}\ (1\le i<n),\quad 1+b_n.
\]

## 2. Exact odd-union connection probability

Across link \(i\), both horizontal edges are present in the odd union if and only if
\((r_i,b_i)\ne(0,0)\). If \((r_i,b_i)=(0,0)\), that link separates the left and right sources.

Conversely, if every pair is nonzero, both rails are present from column zero to column \(n\). At least one vertical edge is also present: the red odd graph has precisely the two red sources, so its source component must connect the two rail endpoints. Thus the entire ladder union connects the four sources. Independence gives
\[
\boxed{
P(a,b,c,d\text{ joined in }\eta_r\cup\eta_b\mid K,K)
=(3/4)^n.
}                                                               \tag{LO1}
\]

Disjoint tree arms can be attached to the four corners and the sources moved to their remote endpoints. The arms of a color's source pair are forced odd; the other two arms are forced even. This does not change (LO1). The arms can have length comparable to \(n\), putting the four endpoints at separated macroscopic positions in a box of radius \(R\asymp n\), with a fixed positive near/far ratio chosen once.

## 3. The Euclidean price stays linear

Place every cycle-space tensor leg at its physical edge midpoint. The exact parity-network construction in [four-region-cycle.md](four-region-cycle.md) gives
\[
H(T_{Z(L_n)})\le |E(L_n)|=3n+1.
\]
Tree arms contribute fixed-zero edge factors to the cycle-space tensor, so they have zero price. For the two-color tensor product,
\[
\boxed{H(T_{Z(K_r)})+H(T_{Z(K_b)})\le 6n+2=O(R).}               \tag{LO2}
\]
The affine forced arms likewise give only local basis vectors. No source-trace matching statement follows from this upper price bound.

In particular, the proposed improvement from an \(O(R^3)\) edge budget to an \(O(R)\) raw cycle-tensor budget would still be insufficient. The ladder contains many microscopic cycle choices arranged in series. Their repeated independent obstruction can suppress physical joining while the total Euclidean price remains linear.

## 4. Consequence for every valid affine cut family

Condition on this fixed FK pair. Let \(E_\alpha\) be any compatible physical cut-trace matching events, with individual probabilities \(p_\alpha\). Let \(\nu\) be any probability prior on them, and use the normalized witness
\[
X=\sum_\alpha \nu_\alpha\frac{\mathbf1_{E_\alpha}}{p_\alpha},
\qquad EX=1,
\qquad D=EX^2.
\]
Each \(E_\alpha\) implies odd-union source connection. Therefore
\[
\frac1D\le P(X>0)\le(3/4)^n,
\]
and hence
\[
\boxed{D\ge(4/3)^n.}                                           \tag{LO3}
\]
This includes arbitrary FK-dependent choices of cuts, any number of cut events, and any prior. If there is no compatible cut, no normalized witness is available and its lower bound is zero. A connectivity-respecting quotient from [source-quotient.md](source-quotient.md) also cannot evade (LO3), because its event still implies actual odd connection.

Thus linear raw price cannot uniformly bound the old affine denominator, even after choosing the best cut family.

## 5. The obstruction survives the full integer current

Use exactly the current-to-FK coupling stated in the read-only [shared-parity-routing source](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md): add each edge absent from a current's positive support independently with probability \(1-e^{-\beta}\). The resulting FK graph has parameter \(1-e^{-2\beta}\), and in a source sector its FK marginal is the usual FK law conditioned on source compatibility.

The edge weights make the conditional law explicit. A closed FK edge forces \(n_e=0\), with weight \(e^{-\beta}\). On an open FK edge, summing current weights within each parity gives
\[
\begin{aligned}
\text{odd: }&\sum_{k\text{ odd}}\frac{\beta^k}{k!}=\sinh\beta,\\
\text{even: }&(1-e^{-\beta})+
       \sum_{k\ge2\text{ even}}\frac{\beta^k}{k!}
       =\sinh\beta.
\end{aligned}
\]
This proves uniformity of the compatible affine parity class conditional on the FK graph. Conditional on the FK graph and its parity sample, the remaining integer counts are independent between edges. An odd edge has positive count. On an open, even edge,
\[
u:=P(n_e>0\mid\text{FK open, even parity})
=\frac{\cosh\beta-1}{\sinh\beta}
=\tanh(\beta/2).                                                \tag{LO4}
\]
This \(u\) is specific to conditioning on the FK graph. It must not be replaced by the different even-completion parameter for an unconditioned native parity sample.

For each ladder link \(i\), let \(B_i\) be the event that all four horizontal counts vanish: two edges in each of two colors. It occurs when \(r_i=b_i=0\), and then all four even completions vanish. Thus
\[
P(B_i\mid K,K)=\frac14(1-u)^4.
\]
The events \(B_i\) are independent across links, because the plaquette pairs are independent and the four edge completions used at distinct links are disjoint. Any \(B_i\) separates the source pairs even in the full integer-current union. Consequently
\[
\boxed{
P(a,b,c,d\text{ joined in }n_r+n_b\mid K,K)
\le
\left[1-\frac14\bigl(1-\tanh(\beta/2)\bigr)^4\right]^n.
}                                                               \tag{LO5}
\]
At the actual finite \(\beta=\beta_c\), the bracket is strictly below one. The lower bound (LO1) also applies to full joining because odd edges are positive. The exact full joining probability need not equal either bound.

The later [activation construction](contact-activation.md) uses a different joint coupling: its FK is sampled from native parity independently of the full-current Bernoulli completion. That auxiliary FK need not contain the current, so an exterior completion can leave its component. Equation (LO5) is conditional on the positive-support FK used here and must not be transferred to an auxiliary-FK ladder without estimating its exterior.

## 6. What an averaged argument must add

The original source-weighted law may make such narrow series records rare. These calculations neither prove nor disprove that claim. A successful averaged theorem must quantify their mass or replace the raw price by an invariant that distinguishes serial obstructions from physically redundant connections. An estimate of average total price alone has no such distinction.

The positive result in source-quotient.md uses an additional physical fact: many marked vertices are already connected by the forced source structure. The ladder has no comparable forced connection between its two ends. This is the substantive difference between the two finite examples.

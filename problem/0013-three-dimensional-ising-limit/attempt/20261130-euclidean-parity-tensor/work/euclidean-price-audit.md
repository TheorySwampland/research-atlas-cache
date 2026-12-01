# Euclidean price and the positivity obstruction to crossing

**Status.** A finite-dimensional obstruction, with a quantitative total-variation version. The square price bound in `multi-terminal-partition-tensor.md` is valid, and a center construction improves it for binary colors. The substantially new conclusion is that the tensor paper's crossing rank saving cannot be implemented by nonnegative summands in the fixed color-wire label basis, even with small stochastic error. This is not a lower bound for every representation of a partition kernel. It does not exclude signed decompositions whose cancellation and event-contraction error are separately controlled, and it does not prove a critical Ising lower bound.

## 1. The price calculation survives the audit

Work over \(\mathbb C\), with a Euclidean spectral price system from the original paper. Its mean-width theorem gives
\[
H(\Delta_S(q))=W(S)\log_2 q,
\qquad W(K)=\tfrac12\operatorname{per}(K)
\]
for a planar convex polygon. Thus the four corners of a square of side \(\ell\) have \(W(S)=2\ell\). The paper's ordinary-sum bound is
\[
H(U+V)\le W(S)\log_2\left(2^{H(U)/W(S)}+2^{H(V)/W(S)}\right).
\]
See the primary source's [mean-width theorem and planar polygon formula](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex) and [ordinary-sum inequality](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex).

For the positive color tensor
\[
X_q=\tfrac12\big(E_{12}(q)E_{34}(q)+E_{23}(q)E_{41}(q)\big),
\qquad q\in\mathbb Z_{\ge1},
\]
each summand has price \(2\ell\log_2q\). Consequently the previous bound
\[
H(X_q)\le 2\ell\log_2q+2\ell
\tag{1.1}
\]
is correct. It is an upper bound, not an exact evaluation of \(H(X_q)\).

There is also a simpler bound which is stronger when \(q=2\). Supply one dimension-\(q\) wire from the square's center to each corner and contract the four center indices against the coefficient array of \(X_q\). This supplies *any* four-index tensor of local dimension \(q\). The four wire lengths are \(\ell/\sqrt2\), so
\[
\boxed{\quad
H(X_q)\le
\min\{2\ell\log_2q+2\ell,
                  2\sqrt2\,\ell\log_2q\}.
\quad}
\tag{1.2}
\]
In particular \(H(X_2)\le2\sqrt2\,\ell\). No probability or marked connection lower bound follows from either upper bound. The color tensor also requires the separate sewing correction in `stochastic-partition-sewing.md`; its coefficient positivity alone does not make ordinary tensor contraction equal to partition-probability composition.

## 2. Exact positive crossing requires the full label count

Let the two wire alphabets have sizes \(m,n\), and write \(N=mn\). On the four legs \((X_+,X_-,Y_+,Y_-)\), consider the probability tensor
\[
P(x_+,x_-,y_+,y_-)
=\frac1N\mathbf1_{\{x_+=x_-,\ y_+=y_-\}}.
\tag{2.1}
\]
Its support is indexed by \(i=(x,y)\in[m]\times[n]\). In either of the alternate crossing flattenings
\[
\mathcal F_+:(X_+,Y_+)\mid(X_-,Y_-),
\qquad
\mathcal F_-:(X_+,Y_-)\mid(X_-,Y_+),
\]
the target is \(I_N/N\), after the natural identification of both row and column labels with \((x,y)\).
Explicitly, \(\mathcal F_+\) has row \((x_+,y_+)\) and column \((x_-,y_-)\), whereas \(\mathcal F_-\) has row \((x_+,y_-)\) and column \((x_-,y_+)\). In each case equality of row and column is exactly the same physical condition \(x_+=x_-\), \(y_+=y_-\).

**Theorem 1 (positive crossing obstruction).** Suppose
\[
P=\sum_{k=1}^M A_k,
\qquad A_k\ge0
\]
entrywise in this fixed physical basis. Assign each \(A_k\) either of the two flattenings, and let \(r_k\) be its ordinary matrix rank in the assigned flattening. Then
\[
\boxed{\qquad \sum_{k=1}^M r_k\ge mn.\qquad}
\tag{2.2}
\]

*Proof.* A nonnegative summand must vanish outside the support of \(P\). In either flattening it is therefore a diagonal matrix. Its rank is precisely the number of target-support positions at which it is nonzero. These supports cover all \(mn\) positions. \(\square\)

For two summands this gives \(\max(r_+,r_-)\ge\lceil mn/2\rceil\), which is attained by splitting the target-support positions into two nearly equal sets and assigning one set to each cut. The same obstruction holds if one requires nonnegative factorizations, since the theorem already uses the weaker ordinary matrix rank. It does not require the summands to have equal total mass.

## 3. Small total-variation error does not remove the obstruction

**Theorem 2 (robust positive crossing obstruction).** Let \(Q=\sum_{k=1}^M A_k\) be a probability tensor, with every \(A_k\ge0\), and assign each summand one of the two crossing flattenings as above. If
\[
\|Q-P\|_{\rm TV}\le\varepsilon,
\]
where total variation is \(\tfrac12\sum_z|Q(z)-P(z)|\),
then
\[
\boxed{\qquad
\sum_{k=1}^M r_k\ge (1-2\varepsilon)_+mn.
\qquad}
\tag{3.1}
\]

*Proof.* Let \(D\) be the target support. In the assigned flattening of summand \(k\), denote its diagonal entry at target label \(i\) by \(a_{ki}\), and the sum of its off-diagonal entries in row \(i\) by \(o_{ki}\). These are all nonnegative. The coordinate reshuffling changes neither the target support nor its complement, so
\[
\sum_{k,i}o_{ki}=Q(D^c)=:O\le\varepsilon.
\]
Call \(i\) good if \(a_{ki}>o_{ki}\) for at least one \(k\); otherwise call it bad. At every bad index,
\[
Q(i)=\sum_k a_{ki}\le\sum_k o_{ki}.
\]
It follows that \(Q(\mathrm{bad})\le O\). Total variation controls every event, hence
\[
P(\mathrm{bad})\le Q(\mathrm{bad})+\varepsilon
\le2\varepsilon.
\]
Assign each good index to one summand witnessing its goodness, obtaining disjoint sets \(S_k\). In the principal submatrix of the assigned flattening of \(A_k\) on \(S_k\), every diagonal entry strictly exceeds the sum of the other entries in its row, because the latter sum is at most \(o_{ki}\). This submatrix is nonsingular: in a putative null vector, take an entry of maximal absolute value and use the strict row inequality. Therefore \(r_k\ge|S_k|\). Since \(P\) is uniform on its \(mn\) support positions, at least \((1-2\varepsilon)mn\) indices are good. Summing proves the claim. \(\square\)

The proof covers arbitrary finite \(M\); the constant does not grow with the number of summands. An approximation which is row-stochastic in one crossing flattening and has error at most \(\varepsilon\) in every row also satisfies the hypothesis after averaging the input label uniformly.

For a nonuniform target distribution \(p_i\) on the same matching support, the same proof gives
\[
\sum_k r_k\ge
\min\{|S|:p(S)\ge(1-2\varepsilon)_+\}.
\tag{3.2}
\]
Thus an application with source-weighted boundary labels must use their actual mass distribution. The uniform label count cannot be substituted for a source-weighted effective support without an additional estimate.

## 4. Consequence for the tensor paper's rank exponent

The paper's [shifted-crossing theorem](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex) supplies wire dimensions
\[
\log_2m=at+o(a),\qquad \log_2n=au+o(a)
\]
with \(t,u>0\), and an algebraic decomposition whose two ranks have exponents
\[
\sqrt{t^2+u^2+\delta},\qquad
\sqrt{t^2+u^2-\delta},
\qquad |\delta|<t^2+u^2.
\]
Here \(a\to\infty\) is the tensor-power parameter, independent of the Ising spatial scale \(R\).

For nonnegative summands, Theorem 2 instead requires
\[
\max\{\log_2r_+,\log_2r_-\}
\ge a(t+u)+o(a)
\tag{4.1}
\]
whenever the total-variation error stays bounded strictly below \(1/2\). At \(\delta=0\), the paper's saving from \(t+u\) to \(\sqrt{t^2+u^2}\) is therefore impossible in a positive stochastic version. More generally, both shifted exponents are below \(t+u\) whenever \(|\delta|<2tu\), so the same obstruction applies throughout that shift interval. For a subexponential number of positive summands, the common rank exponent still cannot drop below \(t+u\).

Quantitatively, if a two-summand positive approximation has total rank at most \(2^{a\rho+o(a)}\) with \(\rho<t+u\), then
\[
\varepsilon\ge\frac12\left(1-2^{-a(t+u-\rho)+o(a)}\right).
\tag{4.2}
\]
Thus the rank saving cannot be accompanied by a vanishing stochastic error.

The theorem concerns nonnegativity in the basis whose coordinates represent physical labels. An arbitrary change of basis may produce an algebraic rank saving while introducing signed coefficients or nonstochastic transformations. Such a change does not evade the obstruction to a positive probabilistic implementation.

## 5. The square seed is a different target

The positive \(C_4\) seed mixes two alternate pairings. It is not a positive decomposition of the opposite-pair wire tensor. This distinction can be quantified without a rank calculation. Normalize the coefficient arrays to probability tensors:
\[
P_{\rm opp}=q^{-2}E_{13}(q)E_{24}(q),
\qquad Q_{\rm alt}=q^{-2}X_q.
\]
Their support intersection consists of the \(q\) assignments in which all four colors are equal. At each such assignment both probabilities equal \(q^{-2}\); elsewhere their positive supports are disjoint. Hence
\[
\boxed{\quad
\|P_{\rm opp}-Q_{\rm alt}\|_{\rm TV}=1-\frac1q.
\quad}
\tag{5.1}
\]
Already for binary colors the error is \(1/2\). This statement concerns the displayed color distributions; the actual partition kernels must still retain their distinct pairing labels and use probability-preserving partition sewing.

The opposite-pair partition itself is realized by a very simple finite sourced-parity graph. Take two vertex-disjoint terminal-to-terminal paths, join interior vertices of the paths by one bridge, and make the four terminals the odd boundary. The resulting graph is a connected tree, so its sourced parity is unique: both terminal paths are occupied and the joining bridge is unoccupied, because either side of the bridge contains two sources. The partition kernel is therefore a single deterministic pairing. With \(q\) auxiliary colors on each component its color representation is precisely the opposite-wire tensor above. This example has no expensive partition randomness despite the large positive crossing rank of its color representation. The obstruction concerns the proposed color-wire crossing compression; it is not an intrinsic lower bound for every representation of a physical partition kernel. No lower bound on the critical probability of this tree record is asserted.

## 6. What remains open after positivity fails

A signed decomposition is not excluded, but it must pay a cancellation cost which the spectral price does not record. One finite bound follows from the same argument. Suppose \(P=\sum_k A_k\) exactly with real signed summands, and let
\[
L_{\rm off}=\sum_k\sum_{z\notin D}|A_k(z)|.
\]
Use absolute off-diagonal row sums in the proof of Theorem 2. A good diagonal is still positive and strictly diagonally dominant. On the remaining indices, summing the diagonal inequalities gives \(P(\mathrm{bad})\le L_{\rm off}\). Therefore
\[
\sum_k r_k\ge mn(1-L_{\rm off})_+.
\tag{6.1}
\]
Since the summands cancel to zero outside \(D\), their total negative mass outside \(D\) is exactly \(L_{\rm off}/2\). A rank sum \(o(mn)\) thus needs at least \(1/2-o(1)\) of such negative mass in the normalization \(\sum_zP(z)=1\). This is only a constant lower bound; it does **not** establish that a signed method has an uncontrollable sign problem.

For the Ising attempt, the consequence is specific: a generic positive replacement of the paper's two-wire crossing identity cannot provide the hoped-for asymptotic compression. A restricted family of physical partition kernels might still admit a useful positive factorization, but its rank/error bound must use additional structure of their original source-weighted distribution. Alternatively, a signed construction must control the absolute error after the distinguished connectivity functional and the unchanged source normalizer are restored. Neither missing physical estimate is supplied by a Euclidean price bound.

No favorable-record conditioning, exterior deletion, modification of \(\beta_c\), or replacement of the four-source prior is used in any theorem above. These are finite tensor obstructions and remain separate from the unresolved critical source-connection lower bound.

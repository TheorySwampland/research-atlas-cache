# Joint neutral wiring: only cycles in the contracted record can destroy a cut

The [one-wire comparison](ward-neutral-wire-price.md) cannot be iterated using connection probabilities all measured before the first wire. A batch has an exact rank price, and the geometric condition for losing a cut is a parity test around the quotient cycles.

Retain the same conditioned odd interior edges, original exterior wiring, magnetic labels, and reference optional law \(P\). Fix one set \(A\) of cut queries. In preparing a deterministic neutral wiring batch \(W\) disjoint from \(A\), contract the reference forced graph **without** the queried edges. Wires inside one such block are irrelevant to the optional law and to the equality constraints of the cut. Choose a forest generating the desired new wiring on that quotient and represent it again by \(W\). The reference odd paths through queried edges remain in the support; they were omitted only in this preprocessing. Let \(G\) be the full reference support for the sampled optional occupation. Contract its components to form the wire multigraph (self-loops count). With \(w=|W|\), put
\[
 r_W(G)=k(G)-k(G+W), \qquad d_W(G)=w-r_W(G).
\]
The integer \(d_W(G)\ge0\) is the cycle rank of this multigraph, is increasing with the reference optional edges, and is independent of any choice of spanning forest in the quotient multigraph. Exact rank comparison in the \(q=2\) component weight gives
\[
 \frac{dP_W}{dP}=\frac{2^{d_W(G)}}{\mathbb E_P 2^{d_W(G)}}.            \tag{1}
\]

Let \(B\) be the original separating-cut event. On \(B\), choose a valid binary cut labeling \(\ell\), so edges crossing labels are exactly the occupied queries. All valid labelings are obtained by independent constant flips, one per reference component. No flip changes the difference of the two magnetic labels, since the prescribed magnetic sources belong to the same reference component. For a new wire \(ab\), the needed difference of the two component flips is \(\ell(a)\oplus\ell(b)\). Accordingly the original cut survives all new wires exactly when the edge bits of this linear system sum to zero on every quotient cycle, including loops and length-two cycles. The sums are independent of the choice of \(\ell\). The cut can die only if \(d_W\ge1\), which is weaker than requiring that the two ends of some wire were connected before the batch.

In particular it is unsafe to price all wires by their respective connection probabilities in the unmodified support. Take the entire support to be a single odd path from \(y\) to \(z\) plus an isolated neutral port \(c\); \(a,b\) lie on opposite sides of the queried bridge. With \(W=\{ac,cb\}\), each new wire has disconnected endpoints in the reference support, yet jointly they make a two-edge cycle in the quotient and destroy the cut. This is a conditional current geometry: it does not imply the configuration has order-one probability under the critical law.

## A relative error for the whole batch

Put \(X=2^{d_W}-1\), and \(L=B\setminus B_W\), with \(B_W\) the cut event after adding the batch. Directly from (1),
\[
 P(B)-P_W(B_W)=
 \frac{P(B)\mathbb E X-\mathbb E[\mathbf 1_B X]
                          +\mathbb E[\mathbf 1_L(1+X)]}
      {1+\mathbb E X}.
\]
On \(L\), \(1+X\le2X\). At fixed admissible optional query pattern \(Q\), \(B\) is decreasing in the remaining optional edges and \(X\) increasing. Conditional FK therefore gives \(\mathbb E[\mathbf 1_B X]\le P(B)\sup_Q\mathbb E[X\mid Q]\). It follows that
\[
 \big|P(B)-P_W(B_W)\big|\le
  \frac{P(B)(\mathbb E X+\sup_Q\mathbb E[X\mid Q])}{1+\mathbb E X}.
 \tag{2}
\]
For a single odd bridge no optional queried edge has to be fixed. The bounds retain the original cut budget across each deterministic wiring batch, and do not assume independence between its wires. In particular, both its change of ensemble weight and its cut parity are exact. One remaining task is to find a comparison that leaves deterministic high-cycle structures in place on both reflected sides and controls the exponential rank moment of the rest. For cycles that remain, a bound using their label bits in the original pair of magnetic sources is still needed; cycle count alone does not determine the sign of the shear.

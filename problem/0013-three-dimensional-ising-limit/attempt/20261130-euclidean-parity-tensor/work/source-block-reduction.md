# Exact marginalization outside the source block corridor

## Result

For a fixed FK source component, all cycle variables in blocks outside the two-terminal block corridor can be marginalized at their original weights. The retained odd graph is exactly uniform in its own source-affine cycle class. Any connection certificate made from the two retained graphs is a lower bound for the original four-source connection, with no extra source-weight or cycle-count factor. The operation may discard useful neutral relays, so it does not preserve the original connection probability.

## 1. The two-terminal core

Let \(K\) be a finite connected graph and \(s\ne t\) two vertices. Use its block-cut tree, treating every bridge as an edge block. Represent an articulation terminal by its articulation node, and any other terminal by its unique block node. Let \(B=B(K;s,t)\) be the union of the edge blocks on the unique tree corridor between the two terminal representations. In the case where both terminals lie in one block, retain that whole block.

Equivalently, \(B\) is the union of all simple \(s\)-to-\(t\) paths. A simple source path cannot enter an off-corridor block and leave it through the same articulation without repeating a vertex. Conversely, in a two-vertex-connected block, every edge lies on a simple path between its distinct corridor entry and exit vertices. To see the latter assertion for an edge \(uv\), use two vertex-disjoint paths from the entry/exit pair to \(\{u,v\}\), and concatenate them through \(uv\); the cases where an endpoint is already an entry or exit are immediate. These within-block paths concatenate along the block-cut corridor. Bridge blocks have their unique crossing path.

Let \(\mathcal O\) be the set of blocks outside this corridor. Since every simple cycle lies within one block and the edge sets of different blocks are disjoint,
\[
Z(K)=Z(B)\oplus\bigoplus_{C\in\mathcal O}Z(C).                 \tag{BR1}
\]
The decomposition is by restriction to the indicated edge sets. In particular every off-corridor restriction is even at its articulation vertex as well as its other vertices. Bridge cycle spaces are zero.

## 2. The source law survives the marginalization exactly

Choose a simple source path \(\gamma\subset B\). Under the fixed-FK source law,
\[
\eta=\gamma\mathbin\triangle\xi,
\qquad \xi\sim\operatorname{Unif}Z(K).
\]
By (BR1), its restrictions have the independent decomposition
\[
\eta|_B=\gamma\mathbin\triangle\xi_B,
\quad \xi_B\sim\operatorname{Unif}Z(B),
\qquad
\eta|_C=\xi_C\sim\operatorname{Unif}Z(C)\quad(C\in\mathcal O).
                                                               \tag{BR2}
\]
Thus the retained graph has boundary exactly \(\{s,t\}\). It retains all neutral odd components within the retained blocks. Source-corridor bridges are forced odd in \(\eta\); off-corridor bridges are forced even. Every bridge has zero cycle coordinate.

For any function \(f\) of the retained odd graph,
\[
\frac1{|Z(K)|}\sum_{\xi\in Z(K)}
 f((\gamma+\xi)|_B)
=
\frac1{|Z(B)|}\sum_{\xi_B\in Z(B)}f(\gamma+\xi_B).             \tag{BR3}
\]
The omitted factor \(\prod_{C\in\mathcal O}|Z(C)|\) cancels between the sum and the original normalizer. No discarded variable is fixed to zero or otherwise conditioned on. Fixing all of them to zero would instead pay precisely the unnecessary probability factor
\(2^{-\sum_C\dim Z(C)}\).

## 3. A valid lower certificate for the two colors

Apply (BR2) separately to the two fixed FK source components \(K_r,K_b\), with retained cores \(B_r,B_b\). Under the original independent parity draws, put
\[
\widehat\eta_r=\eta_r|_{B_r},\qquad
\widehat\eta_b=\eta_b|_{B_b}.
\]
The two retained affine cycle parameters are still independent and uniform. Since only occupied edges are deleted,
\[
\{a,b,c,d\text{ joined in }
       \widehat\eta_r\cup\widehat\eta_b\}
\subseteq
\{a,b,c,d\text{ joined in }\eta_r\cup\eta_b\}.                 \tag{BR4}
\]
Consequently, if \(q(B_r,B_b)\) is any valid connection lower certificate computed in the retained affine laws, then
\[
P(\text{full integer currents join the four sources}\mid K_r,K_b)
\ge q(B_r,B_b).                                                \tag{BR5}
\]
This includes physical cut matching, the connectivity-respecting quotient, and the one-color-reveal construction of [source-quotient.md](source-quotient.md), including conditional cut families or common-core bounds. In a red-reveal version, reveal the complete retained red odd graph and keep all its neutral components; blue retained cycles remain independently uniform.

Off-corridor components can participate in a relay through the other color. They are therefore not irrelevant to the original connection event. Equation (BR4), rather than equality of probabilities, is the conclusion needed for a lower certificate.

## 4. The tensor factor and its probability marginal

At physical edge parties define
\[
T_{Z(K)}=\sum_{\xi\in Z(K)}\bigotimes_{e\in E(K)}e_{\xi_e}.
\]
The disjoint coordinate decomposition (BR1) gives the exact tensor factorization
\[
T_{Z(K)}=T_{Z(B)}\otimes\bigotimes_{C\in\mathcal O}T_{Z(C)}.
                                                               \tag{BR6}
\]
For one compatible spectral-price system at the same physical edge placements,
\[
H(T_{Z(K)})=H(T_{Z(B)})+
                     \sum_{C\in\mathcal O}H(T_{Z(C)}).         \tag{BR7}
\]
This is an actual removal of independent tensor factors, not a shorter encoding of an unchanged physical matching event.

For the following probability marginal, take tensor coefficients in \(\mathbb R\) or \(\mathbb C\); the binary vector space \(\mathbb F_2\) indexes the cycle labels. Contract each discarded edge leg against \(\mathbf1^*=e_0^*+e_1^*\). If \(d_{\rm off}=\sum_{C\in\mathcal O}\dim Z(C)\), the unnormalized output is
\[
(\operatorname{id}\otimes\mathbf1^{*\otimes E_{\rm off}})
T_{Z(K)}=2^{d_{\rm off}}T_{Z(B)}.                              \tag{BR8}
\]
Equivalently, on normalized probability tensors \(P_Z=T_Z/|Z|\), the output is exactly \(P_{Z(B)}\). Thus the tensor contraction realizes (BR3) without any probability cost. The nonzero scalar in (BR8) also has no spectral price over these coefficient fields. This contraction is not a nonzero marginalization over characteristic-two coefficients, where the scalar may vanish; the probability calculation uses real weights throughout.

## 5. The unchanged outer source measure

For sources \(a,b,c,d\) in the original finite free Ising graph, let \(E\) denote red FK compatibility with \(a,b\) and blue FK compatibility with \(c,d\). The original coupling gives \(P(E)=G_{ab}G_{cd}\). Applying (BR5) record by record yields
\[
-\tfrac12 U_4(a,b,c,d)
\ge
\mathbb E_{\omega_r,\omega_b}
 \left[\mathbf1_E\,
 q\bigl(B(K_r;a,b),B(K_b;c,d)\bigr)\right].                    \tag{BR9}
\]
The expectation is still over the original FK graphs. No FK graph is resampled on a deleted lattice, and \(G_{ab},G_{cd}\) are the original two-point factors. Multiplication by the fixed nonnegative source profiles therefore preserves the original normalized four-source measure.

This reduction can remove arbitrarily many pendant cycle factors before applying a witness. It leaves the ladder obstruction intact: the ladder is one two-vertex-connected block, so its two-terminal core is the whole ladder; attached source arms only add its required bridge corridor. A positive critical-scale expectation in (BR9) is still unproved. The reduction supplies an exact preliminary marginalization, not the missing estimate on the retained source geometry.

## Source

The conditional uniform affine parity law and original source-weighted switching inequality are from the read-only [shared-parity-routing construction](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md). The block decomposition, marginalization, and lower-certificate deductions above are finite-graph arguments.

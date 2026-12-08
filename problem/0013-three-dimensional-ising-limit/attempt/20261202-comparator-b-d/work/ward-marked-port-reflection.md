# Marked-port reflection for a many-port Ward lobe

The [two-port identity](ward-two-port-contrast.md) has a reflection consequence that survives arbitrarily many fixed ports. The test must keep the exterior magnetic mark in its port partition. The cancellation can be made in the actual glued FK law, without paying a gluing factor exponential in the port count.

Use the [bridge-conditioned exterior](ward-companion-complement.md) on the exact original finite-volume source law. Collapse the forced odd components first. Suppose its optional graph is \(L\cup H\), with edge-disjoint halves meeting on a set \(P\) of ports. The transverse labels \(w_+,w_-\) are in \(L\), and the opposite bridge endpoint label \(v\) is in \(H\) and is not one of the two swapped ports \(s,t\). Suppose \(L\) has a coupling-preserving involution \(\tau\) exchanging \(w_+,w_-\) and \(s,t\), fixing \(P\setminus\{s,t\}\) pointwise. The exterior \(H\) need not have a graph symmetry.

## What the signed response can see

For an exterior configuration \(\eta_H\), let \(\alpha\) be its connectivity partition on \(P\cup\{v\}\), treating \(v\) as a fixed label. Set \(B_H=\{\alpha\ne\tau\alpha\}\), where \(\tau\) also fixes \(v\). For an interior configuration \(\eta_L\), set
\[
 B_L=\{s\not\leftrightarrow t \text{ in }L,
       w_+\not\leftrightarrow w_- \text{ in }L,
       \{w_+,w_-\}\leftrightarrow P \text{ in }L\}.
\]
The last condition requires at least one of the two leaf components to hit a port. Connections in these definitions use only occupied edges of the designated half and not extra wires supplied by the other half.

In the **actual glued law** \(P_K\), write \(D=\mathbf 1_{\{w_+\leftrightarrow v\}}-\mathbf 1_{\{w_-\leftrightarrow v\}}\). Then
\[
 E_K[D]=E_K[D\,\mathbf 1_{B_L\cap B_H}],
 \qquad |E_K[D]|\le P_K(B_L\cap B_H).
 \tag{1}
\]
To prove this, fix \(\eta_H\). The conditional law of \(\eta_L\) is FK with boundary wiring given by \(\alpha|_P\). If \(\alpha\) is invariant under the transposition, reflecting \(\eta_L\) preserves that law and exchanges its two global marked-connectivity indicators. This is a cancellation at fixed exterior configuration. Even when \(\alpha\) is not invariant, the part of the interior law on which \(s,t\) are already joined in \(L\) has the same pairing. In that case the interior port partition is itself invariant under the transposition, so the **number** of connected components after gluing does not change on reflection, and both exchanged ports represent a single interior component for testing connection to \(v\). Interior edges already have equal product weights under reflection. Finally \(D=0\) directly if both leaves are joined in \(L\), or if neither leaf reaches any port there. These three discarded classes admit a disjoint decomposition: first take invariant exteriors, then take interiors with joined swapped ports, then discard the pointwise zeros. This proves (1), including the original partition normalization.

For one transposition \(B_H\) has an explicit meaning: \(s,t\) are in distinct exterior components and at least one of them reaches a label in \((P\setminus\{s,t\})\cup\{v\}\) in \(H\). Indeed, if \(s,t\) are joined the interchange fixes the partition; if they are separated the only invariant possibility is that both are singleton blocks on the marked port set. Counting only the unmarked partition on \(P\) would discard the actual one-sided connection to \(v\), already a counterexample with two ports.

## Product bound before full gluing

Let \(A_L\) denote just the last event in \(B_L\), and \(A_H\) the event that \(s\) or \(t\) reaches one of the other marked labels by edges of \(H\) itself. Let \(\nu_p^L,\nu_p^H\) be independent-edge bond laws on the respective optional quotient graphs, with \(p=1-\operatorname{sech}(2\beta_c)\). Then
\[
 |E_K[D]|\le P_K(A_L\cap A_H)\le \nu_p^L(A_L)\nu_p^H(A_H).
 \tag{2}
\]
These are increasing events in physical edges within each half, even under an arbitrary port wiring. Conditional on the other half, opening probabilities are at most \(p\). Sequential exposure bounds \(P_K(A_L\mid \eta_H)\) uniformly by \(\nu_p^L(A_L)\), and the analogous bound integrated over \(\eta_L\) gives the second factor. No assertion of independence of the two halves under \(P_K\) is needed. The reduction to physical-half events is what makes the product possible; connectivity using the glued boundary wires in the definition of either event would not yield this estimate.

For instance suppose any path from either local leaf to a port in \(L\) requires at least \(m\ge1\) optional steps with all of the first \(m\) departure sites singleton forced components. Suppose the analogous first \(n\ge1\) steps are required in \(H\) for either swapped port to reach an additional fixed mark. The first prefix in either half has at most \(12\cdot 5^{m-1}\) or \(12\cdot 5^{n-1}\) possibilities, respectively, since each departure site then has actual cubic degree at most six. The right side of (2) is at most \(144p^2(5p)^{m+n-2}\). Neither port count nor the sizes of the odd components beyond the prefixes enter this bound. Short paths through large collapsed odd components can defeat these prefix assumptions.

Multiply (1) by the original oriented bridge sign and the coefficient \(\cosh(2\beta_c)-1\), then average over the original bridge record. This removes the precisely specified symmetric sectors with any number of fixed ports, and gives a two-sided estimate when the retained geometry has genuine short-range collars. There is no estimate here that most records have such collars or a reflecting lobe, and the same-side companion response still has to be included in the Ward sum.

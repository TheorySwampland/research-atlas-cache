# Shielded detours suppress redundant same-side attachments

The [same-side companion reduction](ward-same-side-companion-bridge.md) leaves the signed imbalance of optional bridges carrying source-free appendages. Large appendages can contain odd components, so the purely even size cutoff does not cover them. There is a different original-law bound when the odd record supplies many bounded-size ways to bypass the queried optional bridge. The detours may use an intervening neutral odd component, provided its outside optional edges can be closed within the same test.

## A detour that preserves the magnetic bridge

Use the actual finite free double current with sources \((yz,\varnothing)\). Fix its total odd support \(\omega\), a magnetic queried edge \(e=uv\), and an even companion \(f=uw\). Let \(\mathcal B_e\) be the event that \(e\) is an actual magnetic bridge. If this event has positive probability, \(e\) is odd, and the odd source path separates at \(e\). Let \(C_u,C_w\) be the forced odd components of \(u,w\) with \(e\) deleted. If they agree, \(f\) cannot be a bridge. If \(C_w\) contains \(v\), then \(f\) cannot be open on \(\mathcal B_e\). Otherwise consider the law conditional on \(\omega,\mathcal B_e,f\text{ open}\).

A shielded detour is chosen from the fixed odd record, not from the realized appendage. Its endpoints lie in \(C_u,C_w\); its internal vertices are in a union \(N\) of forced odd components in the graph with \(e\) deleted, disjoint from \(C_u,C_w\) and the opposite endpoint component. It avoids both \(e,f\). A single optional edge directly between the two forced components is allowed, with \(N=\varnothing\). The test edge set \(Q\) consists of all optional edges incident on \(N\) and all optional edges of the detour. Assume \(|Q|\le b\). The test opens the optional detour edges and closes every other edge in \(Q\). No forced edge crosses the boundary of \(N\): the forced components for \(N\) exclude both endpoints of \(e\). The closed edges therefore isolate the detour from all outside components except its two prescribed attachments.

At any fixed configuration outside \(Q\) compatible with \(\mathcal B_e,f\text{ open}\), first set all edges in \(Q\) closed. The magnetic bridge survives this deletion and the forced magnetic source paths are unchanged. The components \(C_u,C_w\) are already connected through \(f\) with \(e\) absent. Opening the detour only adds connections within this already connected side and to isolated vertices or forced components in \(N\). In particular it does not connect to the opposite magnetic side without \(e\). The prescribed test state is therefore compatible with \(\mathcal B_e\) for every admissible outside configuration, and makes \(f\) redundant. Using \(b\) as a bound on the full test set is essential: just opening a path with a live outside connection could bypass \(e\) and would not give a conditional lower bound.

## Relative exponential bound in the original law

At fixed \(\omega\) and fixed outside optional support, the original FK law gives each optional edge conditional opening probability between \(q=\tanh^2\beta_c\) and \(p=1-\operatorname{sech}(2\beta_c)\). With \(d=\min(q,1-p)>0\), the prescribed state of \(Q\) has probability at least \(\delta=d^b\) before imposing \(\mathcal B_e\). Conditioning on \(\mathcal B_e\) cannot reduce this particular probability, since the whole prescribed state implies \(\mathcal B_e\) at the fixed outside configuration. The estimate also holds after conditioning only on a partial outside exposure, by averaging over the rest.

For \(k\) tests whose full edge sets \(Q\) are disjoint, choose the tests measurably in \(\omega,e,f\) and expose them in order. Each conditional success probability is at least \(\delta\) on the original bridge-and-open law, including after previous failures. One success precludes \(f\) being a bridge in the actual support. Therefore
\[
 P(f\text{ is a bridge},\mathcal B_e\mid\omega)
 \le (1-\delta)^k P(f\text{ open},\mathcal B_e\mid\omega).
 \tag{1}
\]
There is no conditioning on \(U\) in (1). Such conditioning could rule out a local change that moves the set \(U\) while preserving \(\mathcal B_e\), so the estimate must be used after reinserting the original weights on \(U\) from the same-side reduction. The actual event of a bridge in \(U\) in that reduction is a bridge in full support, since restoring \(e\) only attaches at \(u\).

In particular, if there are \(k\) extra optional edges directly between \(C_u,C_w\), no shielding is needed. Conditional on \(f\) open their endpoints are already connected, so each opens with probability \(p\) at every history. They do not affect \(\mathcal B_e\). The factor in (1) is then exactly replaceable by \((1-p)^k\). Paths via bounded neutral odd components can supply tests even if there are no such parallel edges.

For a fixed test budget \(b\) and any polynomial Ward prefactor, the original conditional records with \(k\ge K\log R\) contribute a negligible absolute error to the corresponding optional-bridge terms, with \(K\) chosen large enough. This includes appendages carrying odd components and compares to the original magnetic bridge weight. The signed contribution of poorly bypassed appendages, mixed companion parity and the probability of the geometric contact condition at a macroscopic cut remain to be estimated.

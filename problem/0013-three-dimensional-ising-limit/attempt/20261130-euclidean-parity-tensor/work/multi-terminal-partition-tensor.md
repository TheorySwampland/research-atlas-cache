# Multi-terminal partition tensors for source-conditioned parity

**Status.** Exact finite-graph theorem. This extends the two-terminal network factorization to arbitrary connected pieces with several shared ports. It retains the full connectivity partition of each piece, including even-cycle relays that a root-unit cut test can miss. It gives an exact normalized tensor contraction and a safe total-variation criterion for approximate compression. No critical-scale estimate is proved.

## 1. Multi-terminal boundary factorization

Let a finite connected graph \(K\) have an edge partition
\[
E(K)=\bigsqcup_{i=1}^m E(H_i),
\]
where every \(H_i=(V_i,E(H_i))\) is connected. Let \(S\) contain every vertex shared by two or more pieces and every source vertex. Assume every vertex outside \(S\) belongs to exactly one \(V_i\). Fix an even source set \(A\subseteq S\), and sample
\[
\eta\sim\operatorname{Unif}\{\omega\in\mathbb F_2^{E(K)}:\partial\omega=A\}.
\]
All boundaries and syndrome coordinates below are over \(\mathbb F_2\).

Put \(B_i=V_i\cap S\), and write
\[
\operatorname{Even}(B_i)=
\left\{b\in\mathbb F_2^{B_i}:\sum_{v\in B_i}b(v)=0\right\}.
\]
Since \(H_i\) is connected, every even boundary vector on \(B_i\) is realized by an edge set in \(H_i\). Choose a linear section
\[
s_i:\operatorname{Even}(B_i)\longrightarrow\mathbb F_2^{E(H_i)},
\qquad \partial s_i(b)=b.
\]
Let \(Z(H_i)=\ker\partial_{H_i}\) and \(\beta_i=\dim Z(H_i)\).

The compatible coarse boundary-syndrome space is
\[
\mathcal C_A=
\left\{(b_i)_i\in\bigoplus_i\operatorname{Even}(B_i):
\sum_{i:v\in B_i}b_i(v)=\mathbf1_A(v)
\text{ for every }v\in S\right\}.
\]

**Theorem 1 (exact multi-terminal factorization).** The map
\[
\eta\longmapsto
\left((b_i)_i,(\xi_i)_i\right),
\qquad
b_i=\partial(\eta|_{H_i}),\quad
\xi_i=\eta|_{H_i}+s_i(b_i),
\]
is a bijection
\[
\{\eta:\partial\eta=A\}
\cong
\mathcal C_A\times\prod_i Z(H_i).
\]
Consequently, under the uniform sourced-parity law,
\[
(b_i)_i\sim\operatorname{Unif}(\mathcal C_A),\qquad
\xi_i\sim\operatorname{Unif}Z(H_i)
\]
are mutually independent, and
\[
\eta|_{H_i}=s_i(b_i)+\xi_i.
\]

*Proof.* At every internal vertex of \(H_i\), the restricted parity has zero boundary, so its boundary is supported on \(B_i\). The sum of all boundary coordinates of an edge set is zero, hence \(b_i\in\operatorname{Even}(B_i)\). At a shared vertex \(v\), the global boundary equation is exactly \(\sum_{i:v\in B_i}b_i(v)=\mathbf1_A(v)\), so \(b\in\mathcal C_A\). Subtracting the chosen section leaves a cycle \(\xi_i\in Z(H_i)\).

Conversely, every \(b\in\mathcal C_A\) and every tuple of cycles \(\xi_i\) gives
\[
\eta=\bigcup_i\bigl(s_i(b_i)+\xi_i\bigr)
\]
with boundary \(A\). Edge-disjointness makes this reconstruction unique. Thus every coarse syndrome has exactly \(\prod_i2^{\beta_i}\) lifts, proving the uniform product law. \(\square\)

This is the multi-terminal analogue of the two-terminal substitution
\(\eta_e=\tau_e\gamma_e+\xi_e\). The coarse object is now an affine code on all shared ports, rather than a single coarse graph parity.

## 2. The local connectivity-partition kernel

Reveal a background graph \(B_0\) before drawing the remaining blue cycles. It may contain the red odd graph, the independent full-current completion, and any neutral cycle factors already revealed by a valid marginalization. Contract every connected component of \(B_0\). For each piece \(H_i\), let \(\mathcal P_i\) be the set of background-component classes meeting \(V_i\).

For a local parity \(\eta_i=s_i(b_i)+\xi_i\), let
\[
\pi_i(\eta_i)\in\operatorname{Part}(\mathcal P_i)
\]
be the partition induced by connected components of the graph on \(\mathcal P_i\) whose edges are the images of occupied edges of \(\eta_i\). Classes not joined by an occupied edge remain singleton blocks. Define
\[
K_i(b_i,\pi)=
2^{-\beta_i}
\#\left\{\xi_i\in Z(H_i):
\pi_i(s_i(b_i)+\xi_i)=\pi\right\}.
\]
For every \(b_i\), this is a probability distribution:
\[
K_i(b_i,\pi)\ge0,\qquad
\sum_{\pi\in\operatorname{Part}(\mathcal P_i)}K_i(b_i,\pi)=1.
\]

A necessary support condition is especially useful. Every block \(D\) of \(\pi_i\) must contain an even number of odd boundary marks:
\[
\boxed{\quad
\sum_{\substack{v\in B_i\\ [v]_{B_0}\in D}}b_i(v)=0
\pmod2.
\quad}
\tag{2.1}
\]
Indeed, each connected component of an edge set contains an even number of its odd-degree vertices. Condition (2.1) is necessary but need not determine the kernel: the cycle variables decide which even groups of ports are actually joined.

Let \(o\) be the background class containing the red source pair, and let \(s\) be the background class of one blue source. The global connected components of \(B_0\cup\eta\), after contraction of \(B_0\), are exactly the join
\(\pi_1\vee\cdots\vee\pi_m\) of the local partitions. Write
\[
J_o(\pi_1,\ldots,\pi_m)
=\mathbf1_{\{o\text{ and }s\text{ lie in the same block of }
                         \pi_1\vee\cdots\vee\pi_m\}}.
\]

**Theorem 2 (exact partition-tensor contraction).** Conditional on \(B_0\) and the source graph \(K\), the connection probability under the remaining uniform blue affine cycle law is
\[
\boxed{
p(B_0,K)=
\frac1{|\mathcal C_A|}
\sum_{b\in\mathcal C_A}
\ \sum_{\pi_1,\ldots,\pi_m}
J_o(\pi_1,\ldots,\pi_m)
\prod_{i=1}^m K_i(b_i,\pi_i).
}
\tag{2.2}
\]
If \(o=s\), the expression is one. If only a subgraph of the original blue graph is decomposed, (2.2) is a sufficient connection probability and hence a lower bound for the full graph.

*Proof.* Theorem 1 makes the local cycle variables independent conditional on the complete coarse syndrome \(b\). Their induced partitions therefore have product law \(\prod_iK_i(b_i,\pi_i)\). Contracting the revealed background first, the union of the local occupied edge sets connects the two distinguished classes exactly when the join of their partitions does. Average this indicator first over the local partitions and then over the uniform coarse code \(\mathcal C_A\). \(\square\)

The original source weights are outside this conditional identity. If \(B_0,K\) are sampled under the prescribed source-weighted law, the unconditional connection probability is the expectation of (2.2) under that unchanged law. No favorable-record conditioning or source-normalizer replacement occurs.

## 3. A three-port test that the root-unit cut misses

Take one triangle \(H\) with boundary ports \(a,b,c\). Its cycle space has dimension one. Fix the boundary syndrome \(b_i=(1,1,0)\), with coordinates \(a,b,c\), and choose \(s_i(b_i)=\{ab\}\). The two equally likely local parities are
\[
\eta^{(0)}=\{ab\},\qquad
\eta^{(1)}=\{ac,bc\}.
\]
Their induced partitions are
\[
\pi(\eta^{(0)})=\{\{a,b\},\{c\}\},\qquad
\pi(\eta^{(1)})=\{\{a,b,c\}\}.
\]
Thus
\[
K_i(110,\{\{a,b\},\{c\}\})=
K_i(110,\{\{a,b,c\}\})=\tfrac12.
\]
If the rest of the revealed coarse graph has already anchored \(\{a,b\}\) to the blue source component, while \(c\) is the red-root class, this piece joins the two source components with exact conditional probability \(1/2\). The success is the neutral local cycle: the boundary syndrome is unchanged, but the cycle joins the third port to the already blue-anchored pair.

The corresponding root-unit affine test on the local cut \(F=\{ac,bc\}=\delta(\{c\})\) is incompatible. If \(x=\eta_{ac}\) and \(y=\eta_{bc}\), the endpoint trace on the three classes is
\[
T_F(x,y)=(x,y,x+y).
\]
For the fixed affine syndrome \(110\), the attainable cut traces are \(\{000,110\}\), so the root unit \(e_c=001\) is absent. This is a local trace obstruction; the cut is not asserted to be an admissible source-separating bond in every global decomposition. The point is that the full partition kernel detects a physical connection carried by an even cycle, while this particular root-unit trace test does not.

This is a strict finite example of information lost by reducing a local piece to one marked cut and one root-unit event. It is not a claim about how often this triangle configuration occurs under the critical Ising source law.

## 4. Tensor interpretation and a safe compression norm

The coarse boundary law is the normalized affine-code tensor
\[
T_{\mathcal C_A}=\sum_{b\in\mathcal C_A}\bigotimes_i e_{b_i}.
\]
Each local partition kernel is a nonnegative stochastic tensor
\[
\mathsf K_i=\sum_{b_i,\pi}K_i(b_i,\pi)\,
                         e_{b_i}\otimes e_\pi.
\]
The scalar (2.2) is their contraction with the distinguished connectivity functional \(J_o\), divided by \(|\mathcal C_A|\). This is the natural multi-terminal tensor network for the physical connection event: it retains the affine source syndrome, every local connectivity partition, and the root/source output.

The Euclidean spectral price from the tensor paper can be applied to the coarse code tensor and to candidate factorizations of the local kernels at specified port placements. It can therefore guide which boundary channels are geometrically expensive. But price alone cannot bound (2.2): multiplying a nonzero local tensor by an arbitrarily small scalar does not change its price. The row-stochastic normalization and the distinguished functional \(J_o\) must remain explicit.

There is a simple error criterion for any proposed approximate compression. Suppose \(\widetilde K_i\) is also row-stochastic and
\[
\sup_{b_i}
\left\|K_i(b_i,\cdot)-\widetilde K_i(b_i,\cdot)\right\|_{\rm TV}
\le\varepsilon_i.
\]
Let \(\widetilde p(B_0,K)\) be the contraction obtained by replacing every \(K_i\) with \(\widetilde K_i\). Product total variation and the bound \(0\le J_o\le1\) give
\[
\boxed{\quad
|p(B_0,K)-\widetilde p(B_0,K)|
\le\sum_i\varepsilon_i.
\quad}
\tag{4.1}
\]
The estimate is uniform in the coarse syndrome and hence survives its original uniform average. Thus a tensor-inspired compression is safe for this probability problem if it preserves stochasticity and controls row-wise total-variation error. A price or rank estimate without this normalization is not enough.

For a tree decomposition with adhesion size \(w\), a direct exact dynamic program can pass the pair
\[
(\text{boundary syndrome},\text{connectivity partition})
\]
across each separator. There are at most \(2^w\,\mathrm{Bell}(w)\) such states. This is useful at bounded adhesion, but the natural separators of an \(R\)-scale three-dimensional box have size \(O(R^2)\). The open opportunity is to use the Euclidean tensor geometry to compress these boundary states while retaining (4.1), rather than to discard the probability normalization.

## 5. The critical Ising target

For the actual four-source experiment, first condition on the original source-weighted FK records, reveal the red odd graph and the independent full-current completion, and retain the remaining blue affine cycle law. Apply (2.2) to a multi-terminal decomposition of the blue source graph. Then average over every original record, including those with no useful local piece.

A sufficient new estimate would be
\[
\limsup_{R\to\infty}
\mathbb E_{\mathrm{src},R}\bigl[p(B_0,K)\bigr]>0
\]
along an unbounded exact-critical scale sequence, with the prescribed two-point source normalizers and the already-paid positive Binder comparison fraction unchanged. The triangle calculation shows why the local partition kernels may be stronger than the current root-unit bond family: they retain even cycles that join a background root to a blue-anchored boundary group. It does not show that those cycles have enough source-weighted mass at criticality.

The next physical task is to estimate the original-law distribution of local partition kernels on multi-terminal pieces, especially the probability that a neutral cycle joins a root class to a boundary group already attached to the blue source. No such critical estimate is proved here.


## 6. A four-port crossing seed

There is a small local model directly analogous to the alternate-pairing structure in the tensor paper's shifted-crossing theorem. Let \(H=C_4\) have cyclic boundary ports \(1,2,3,4\), and fix boundary syndrome
\[
b=(1,1,1,1).
\]
The two affine parity configurations are the alternating edge sets
\[
\eta_+=\{12,34\},\qquad
\eta_-=\{23,41\},
\]
each with probability \(1/2\). Their connectivity partitions are the two pairings
\[
\pi_+=\{\{1,2\},\{3,4\}\},\qquad
\pi_-=\{\{2,3\},\{4,1\}\}.
\]
Thus the local partition kernel is exactly
\[
K(1111,\pi)=\tfrac12\mathbf1_{\{\pi=\pi_+\}}
             +\tfrac12\mathbf1_{\{\pi=\pi_-\}}.
\]

Attach an auxiliary \(q\)-valued color to each connected component. The tensor imposing equality of colors within each block of a partition is
\[
P_\pi(q)=\bigotimes_{D\in\pi}\Delta_D(q).
\]
The corresponding positive color tensor is
\[
\mathsf X_q
=\tfrac12\left[
 E_{12}(q)\otimes E_{34}(q)
 +E_{23}(q)\otimes E_{41}(q)
\right].
\tag{6.1}
\]
Place the four ports at the corners of a square of side \(\ell\). Each summand has price \(2\ell\log_2q\), and the shared-bit price of the four sites is \(W(\square)=2\ell\). The ordinary-sum inequality for Euclidean prices therefore gives
\[
\boxed{H(\mathsf X_q)\le 2\ell\log_2q+2\ell.}
\tag{6.2}
\]
For binary colors this is \(H(\mathsf X_2)\le4\ell\). The factor \(1/2\) does not change the price; it remains essential in the normalized probability kernel.

Equation (6.1) is a positive two-channel crossing seed: the four ports are paired in one of two alternating ways. It is structurally analogous to the two alternative factorizations in the paper's shifted-crossing theorem, but it is **not** that theorem's identity. In particular, the shifted-crossing decomposition is algebraic over a field and does not by itself guarantee nonnegative summands or row-stochastic local kernels. A transfer to the Ising probability contraction must preserve positivity and normalization, or pay a row-wise total-variation error as in (4.1).

The useful next question is whether a large four-terminal Ising piece admits a positive partition-kernel decomposition whose terms factor across alternate port cuts, with the Euclidean price controlling the required boundary channels and a summable stochastic error. The \(C_4\) calculation supplies the exact finite seed; no such large-piece decomposition or critical source-weighted estimate is proved here.

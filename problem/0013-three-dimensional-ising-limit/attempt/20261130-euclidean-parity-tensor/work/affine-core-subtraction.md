# Affine core subtraction for a connection witness

**Status.** A proved finite conditional certificate, with an exact transfer to the original source-weighted FK average. The certificate can be strictly stronger than every nonnegative mixture of the original normalized affine witnesses. A three-event example is realized by actual marked cuts of a source-compatible FK graph pair. No scale-uniform critical Ising estimate is proved here. The growing-rank example below is an abstract affine family; its realization by actual source-compatible FK cut traces has not been established.

**Change of target.** A large affine constraint rank need not prevent a constant connection lower bound. A rare event shared by many witnesses can dominate their old second moment while accounting for little of their union. Subtract that common event exactly, retain its original probability, and estimate the residual witnesses. This uses affine offsets and a joint intersection; homogeneous tensor prices alone cannot perform the subtraction.

## 1. The conditional probability space

Fix the original four source vertices, two source-compatible FK base graphs, and all rules used to choose cut traces. Let

\[
V=Z(K_r)\oplus Z(K_b)
\]

be the combined binary cycle space. Conditional on this record, the cycle variable \(z\) is uniform on \(V\). A candidate cut pair \(\alpha\) has a matching event

\[
E_\alpha=\{z:L_\alpha z=d_\alpha\}.
\]

Only nonempty events are included in the candidate family. By the existing marked-cut routing argument, each \(E_\alpha\) implies connection of the four sources in the original two-current union. Write \(\mathcal C\) for that physical connection event. The statements below use only

\[
E_\alpha\subseteq\mathcal C.
\tag{1.1}
\]

All choices of the family, its weights, and its common core may depend on the fixed FK record and the source vertices, but not on the subsequently sampled cycle variable \(z\). The actual source bias and the FK law are retained when these conditional estimates are averaged. In the adaptive construction of [source-quotient.md](source-quotient.md), first include the full red reveal in the fixed record and instead take \(V=Z(K_b)\); the same proof then applies before the blue draw, and the full original red law is included in the final expectation.

Let \(U_\alpha=\operatorname{row}L_\alpha\), \(r_\alpha=\dim U_\alpha\), and

\[
p_\alpha=P(E_\alpha)=2^{-r_\alpha},\qquad
f_\alpha=p_\alpha^{-1}\mathbf1_{E_\alpha}.
\]

For a probability vector \(\nu\) on the finite candidate family, put

\[
X=\sum_\alpha\nu_\alpha f_\alpha,
\qquad EX=1,
\qquad D=EX^2.
\]

The usual second-moment certificate is \(P(\mathcal C)\ge D^{-1}\). Duplicate affine events may be merged by adding their weights; doing so does not change \(X\), \(D\), or any bound below.

For a pair of candidates, let \(L_{\alpha\gamma}\) be the stacked map, \(r_{\alpha\gamma}\) its rank, and \(I_{\alpha\gamma}\) the indicator that the stacked affine system is solvable. Then

\[
p_{\alpha\gamma}:=P(E_\alpha\cap E_\gamma)
=I_{\alpha\gamma}2^{-r_{\alpha\gamma}},
\]

\[
D=\sum_{\alpha,\gamma}\nu_\alpha\nu_\gamma
I_{\alpha\gamma}2^{r_\alpha+r_\gamma-r_{\alpha\gamma}}.
\tag{1.2}
\]

These are the original conditional probabilities, not probabilities under a law conditioned on a successful match.

## 2. Fourier form and the role of the affine offset

For \(u\in V^*\), write \(\chi_u(z)=(-1)^{u(z)}\). Choose any solution \(z_\alpha\in E_\alpha\). The value

\[
\varepsilon_\alpha(u)=(-1)^{u(z_\alpha)},\qquad u\in U_\alpha,
\]

does not depend on the chosen solution. Character orthogonality gives

\[
f_\alpha(z)=\sum_{u\in U_\alpha}
\varepsilon_\alpha(u)\chi_u(z).
\tag{2.1}
\]

Hence Parseval gives the exact identity

\[
\boxed{
D=1+\sum_{u\ne0}
\left(\sum_{\alpha:u\in U_\alpha}
\nu_\alpha\varepsilon_\alpha(u)\right)^2.
}
\tag{2.2}
\]

The signed Fourier coefficients retain information absent from the homogeneous row-space arrangement. In (1.2), the same information is carried by affine compatibility. Formula (2.2) is an exact reformulation, not itself a new bound.

There is a sharp limitation on using only homogeneous relation tensors or their spectral prices. Take a surjective map \(A:V\to\mathbb F_2^r\), \(N=2^r\) candidate labels with the same map, and uniform candidate weights. If all offsets are zero, then \(D=2^r\). If the offsets run once through every element of \(\mathbb F_2^r\), then \(X\equiv1\) and \(D=1\). Their full affine relation tensors

\[
\sum_z e_z\otimes\bigotimes_{\alpha=1}^N e_{Az+d_\alpha}
\]

are related by separate permutations of the output bases. Every local-invertible invariant, including every spectral price in the Euclidean framework, therefore agrees between the two examples. Their conditional witness probabilities do not agree. This is an algebraic counterexample to an offset-blind bound; it does not assert that both offset families arise from the same physical source graph.

All tensor coefficients in this discussion may be taken in \(\mathbb C\), while indices and constraint maps use \(\mathbb F_2\). These are different roles. In particular, \(\mathbb F_2\) is not a subfield of \(\mathbb C\). The binary XOR tensor \(\sum_{x,y\in\mathbb F_2}e_x\otimes e_y\otimes e_{x+y}\) is equivalent over \(\mathbb C\) to \(\Delta_3(2)\), not \(\Delta_3(4)\).

## 3. Remove a common affine core

Let \(C\) be a known nonempty affine event with

\[
C\subseteq\bigcap_{\alpha:\nu_\alpha>0}E_\alpha,
\qquad q=P(C).
\]

The full intersection is one choice. If \(C\) is defined by a stacked compatible affine system of rank \(r_C\), then \(q=2^{-r_C}\). If that system is incompatible, its probability is zero and there is no nonempty core to subtract.

On \(C\), the random variable \(X\) is the deterministic number

\[
a=\sum_\alpha\frac{\nu_\alpha}{p_\alpha}.
\]

Define

\[
Y=X-a\mathbf1_C.
\]

It vanishes on \(C\), agrees with \(X\) outside \(C\), and is supported on \(\mathcal C\setminus C\). Moreover \(Y\ge0\), even though its expression as a combination of normalized affine indicators has one negative coefficient. No signed physical probability is introduced. Its two moments are

\[
EY=1-aq=:m,\qquad
EY^2=D-a^2q=:s.
\tag{3.1}
\]

The equality for the second moment uses \(E[X\mathbf1_C]=aq\); it subtracts the entire contribution of the common core, including all its mixed terms.

**Core-subtraction certificate.** If \(s>0\), then

\[
\boxed{
P(\mathcal C)\ge q+\frac{(1-aq)^2}{D-a^2q}.
}
\tag{3.2}
\]

Indeed, Cauchy--Schwarz on the original conditional measure gives
\((EY)^2\le P(\mathcal C\setminus C)EY^2\), and \(C\subseteq\mathcal C\). Add \(q\). The denominator is positive whenever \(m>0\).

If \(s=0\), then \(Y=0\) almost surely and necessarily \(m=0\). In this case use the bound \(q\), assigning value zero to the residual ratio. If \(aq=1\), the weighted average \(\sum_\alpha\nu_\alpha q/p_\alpha\) equals one; since each summand ratio is at most one, every positive-weight candidate agrees with \(C\) up to null sets. Thus this is precisely the all-core case and \(D=1/q\). The old and new bounds both equal \(q\).

For an empty core, set \(q=0\), \(m=1\), and \(s=D\); (3.2) reduces to the old certificate.

For \(s>0\), the improvement over the same old witness is exactly

\[
\boxed{
q+\frac{(1-aq)^2}{D-a^2q}-\frac1D
=\frac{q(D-a)^2}{D(D-a^2q)}\ge0.
}
\tag{3.3}
\]

The gain is strict when \(q>0\) and \(D\ne a\). The right side of (3.2) is at most one, because \(m^2\le(1-q)s\).

This is an improvement of the finite witness, not merely a rewriting of \(D\). It uses an additional valid event whose probability is known exactly and removes its otherwise disproportionate contribution to the old second moment.

## 4. A convenient weight and a residual-overlap criterion

Let there be \(N\) nonempty candidates and choose

\[
S=\sum_\alpha p_\alpha,
\qquad \nu_\alpha=p_\alpha/S.
\]

Then \(X=S^{-1}\sum_\alpha\mathbf1_{E_\alpha}\), \(a=N/S\). Put

\[
t=\sum_\alpha(p_\alpha-q),
\qquad
O=\sum_{\alpha\ne\gamma}(p_{\alpha\gamma}-q).
\tag{4.1}
\]

Every summand is nonnegative because \(C\) is contained in every event and every pair intersection. Direct expansion of \(\sum_\alpha\mathbf1_{E_\alpha\setminus C}\) gives

\[
m=t/S,\qquad s=(t+O)/S^2.
\]

Consequently

\[
\boxed{
P(\mathcal C)\ge q+\frac{t^2}{t+O}.
}
\tag{4.2}
\]

For \(t=0\), use only \(q\). Here \(t\) is the total probability mass of the residual witnesses, counted with multiplicity, and \(O\) is their ordered-pair overlap mass. The common core contributes neither term.

For a nonempty full affine intersection, all stacked subsystems are compatible, so

\[
q=2^{-r_C},\qquad
t=\sum_\alpha(2^{-r_\alpha}-2^{-r_C}),
\qquad
O=\sum_{\alpha\ne\gamma}(2^{-r_{\alpha\gamma}}-2^{-r_C}).
\tag{4.3}
\]

Thus the exact joint rank of the entire affine family now has an operational use beyond pairwise ranks. It identifies a probability contribution that can be subtracted from every pair intersection. This use still requires the full affine compatibility, not only the homogeneous tensor.

A sufficient finite estimate is \(t\ge t_0>0\) and \(O\le C_0t\), yielding \(P(\mathcal C)\ge t_0/(1+C_0)\). Neither statement has been proved for the critical FK family. Unlike a uniform bound on the individual ranks, this criterion permits every individual matching event to have exponentially small probability.

## 5. Pairwise intersection equal to the core

Suppose

\[
E_\alpha\cap E_\gamma=C\quad(\alpha\ne\gamma).
\tag{5.1}
\]

Then the residual events \(E_\alpha\setminus C\) are disjoint and \(O=0\). Formula (4.2) gives the exact union probability

\[
\boxed{
P\left(\bigcup_\alpha E_\alpha\right)
=q+t=\sum_\alpha p_\alpha-(N-1)q.
}
\tag{5.2}
\]

No equal-rank assumption is needed. With \(\nu_\alpha=p_\alpha/S\), the residual variable \(Y\) is constant, equal to \(1/S\), on the residual union, so Cauchy--Schwarz is an equality.

If \(C\) is the compatible full affine intersection, condition (5.1) can be checked by the rank equalities

\[
r_{\alpha\gamma}=r_C\quad\text{for every distinct pair}.
\tag{5.3}
\]

Since \(C\) is already contained in each pair intersection, equal probabilities imply equal events. Conversely (5.1) gives these rank equalities.

Candidates equal to the core have empty residuals and may be discarded after retaining the core itself. Duplicate non-core events should first be merged; otherwise they do not satisfy (5.1). This changes neither the union nor its original conditional probability.

## 6. A strict improvement with growing constraint rank

This section is an abstract binary affine example, not a claimed FK construction.

Take \(V=\mathbb F_2^m\), \(M=2^m\), and choose \(N\) distinct nonzero vectors \(v\). Let

\[
E_v=\{0,v\},\qquad C=\{0\}.
\]

Each \(E_v\) is the kernel of a rank-\((m-1)\) map, so it is a homogeneous affine witness with

\[
p_v=2/M,\qquad q=1/M,
\qquad E_v\cap E_w=C\quad(v\ne w).
\]

For the uniform prior on the original \(N\) witnesses,

\[
X(0)=M/2,\qquad X(v)=M/(2N),
\qquad
D=\frac M4\left(1+\frac1N\right).
\tag{6.1}
\]

This is also the optimal \(D\) among nonnegative priors on these original witnesses: for arbitrary \(\nu\), the first value remains \(M/2\), and

\[
D=\frac M4\left(1+\sum_v\nu_v^2\right),
\]

which is minimized by the uniform prior. The best old bound is therefore \(4N/[M(N+1)]\).

The core-subtraction certificate instead gives

\[
\boxed{
P\left(\bigcup_v E_v\right)=\frac{N+1}{M}.
}
\tag{6.2}
\]

If \(N\) is a fixed positive fraction of \(M\), the old optimized bound tends to zero and the new bound stays positive. If every nonzero vector is included, the new bound is one. The extra event \(C\) itself is also a valid connection witness whenever all \(E_v\) are valid, because it is contained in their union.

This example demonstrates the possibility of a real gain from joint affine data. It does not show that such a family occurs with positive original FK weight, or that arbitrary affine maps can be realized by the particular marked-cut maps permitted in Ising.

### A finite marked-cut realization of the three-line example

The case \(m=2,N=3\) can be realized by genuine source-compatible FK base graphs and the actual cut rule.

Let the red graph be a tree whose \(a\)-to-\(b\) path passes through a vertex \(z_0\). Let the blue graph consist of a \(c\)-to-\(d\) path through the same \(z_0\), with a theta graph attached by a bridge on its \(c\)-side. The theta graph has two endpoints \(u,v\) and three internally disjoint paths \(P_1,P_2,P_3\) between them. Subdivide the paths so that each has an internal degree-two vertex. The source paths avoid the interior of the theta graph, and the theta graph is disjoint from the red source path. This finite graph pair can be embedded in the cubic lattice after subdivisions; its maximum degree is at most four.

The red cycle space is zero. In the blue cycle space, let \(x_j\) denote the common parity on path \(P_j\). The two endpoint parity constraints give

\[
V=\{(x_1,x_2,x_3)\in\mathbb F_2^3:x_1+x_2+x_3=0\}.
\]

Fix a red source-separating cut whose only occupied cut edge is adjacent to \(z_0\), and mark it at \(z_0\). Its trace is deterministically \(e_{z_0}\). For the blue baseline cut, take the source-path portion containing \(c\) and \(z_0\), together with the attached theta graph; exclude the rest of the source path toward \(d\). Mark the baseline source-path crossing at \(z_0\).

For candidate \(j\), additionally remove one internal degree-two vertex of \(P_j\) from that blue cut set. This produces two extra cut edges on \(P_j\). Mark them at their two distinct neighbors on that path, denoted \(s_j,t_j\), neither equal to \(z_0\). These are actual lattice endpoints of the respective cut edges. The two extra crossings must not both be marked at the removed vertex, which would cancel their parities. The blue cut trace is exactly

\[
e_{z_0}+x_j(e_{s_j}+e_{t_j}).
\]

Equality to the red trace is therefore the valid matching event

\[
E_j=\{x_j=0\}\subset V,\qquad j=1,2,3.
\]

Each has probability \(1/2\); every pair intersection is the zero cycle state of probability \(1/4\). Their union is all four cycle states. With the uniform prior, \(D=4/3\), so the old optimized nonnegative-mixture bound is \(3/4\). Core subtraction gives one exactly.

In this graph pair, the source paths already force physical connection at \(z_0\) for every cycle state. The example checks that the improved certificate is realizable by the permitted physical cut maps and can recover connection mass lost by the old second moment. It does not establish a new connection event or a positive critical-scale frequency. Each fixed finite FK record has positive weight at \(\beta_c>0\), but requiring longer source paths or a growing realization does not preserve a scale-independent fraction of the original source measure.

### Composition over disjoint theta blocks

Attach \(k\) disjoint theta blocks by separate bridges on the blue source path's \(c\)-side, with all blocks disjoint from the red path and from one another. Subdivide and embed them in the cubic lattice as above. The source paths still meet at \(z_0\), and the combined cycle space factors as

\[
V=\bigoplus_{i=1}^k V_i,
\qquad
V_i=\{x_{i1}+x_{i2}+x_{i3}=0\}\simeq\mathbb F_2^2.
\]

In block \(i\), write \(E_{ij}=\{x_{ij}=0\}\), \(j=1,2,3\), and \(C_i=\{0\}\). For a candidate tuple \(\mathbf j=(j_1,\ldots,j_k)\), remove one internal vertex from the selected theta path in each block of the same blue cut. Use two distinct additional marks per block, with marks also distinct between blocks. Equality to the fixed red trace is then exactly the full matching event

\[
E_{\mathbf j}=\bigcap_{i=1}^k E_{i,j_i}.
\tag{6.3}
\]

There are \(3^k\) such physically admissible events, each of rank \(k\) and probability \(2^{-k}\). Every cycle record lies in at least one event because every even three-bit vector has a zero coordinate. Thus their union is the whole conditional space.

For a single block, the Gram matrix of the three normalized line indicators is \(G_1=I_3+J_3\), with diagonal two and off-diagonal one. Independence of the blocks gives

\[
G_k=G_1^{\otimes k}.
\]

The group \(S_3^k\) permutes the candidate tuples transitively and preserves this matrix. Since \(\nu\mapsto\nu^{\mathsf T}G_k\nu\) is convex, averaging any nonnegative prior under this group cannot increase its value and produces the uniform prior. The base row sum is four, so the optimized old denominator is

\[
\boxed{
\inf_{\nu\ge0,\ \sum\nu=1}D_\nu=(4/3)^k,
\qquad
\sup_{\nu\ge0,\ \sum\nu=1}D_\nu^{-1}=(3/4)^k.
}
\tag{6.4}
\]

This is a physical FK-cut realization of exponential loss in the entire old nonnegative-prior class for this selected witness family.

Subtracting only the single global core is insufficient. For the uniform prior, that core has \(q=4^{-k}\), while \(a=2^k\) and \(D=(4/3)^k\). The one-step bound is

\[
4^{-k}+\frac{(1-2^{-k})^2}{(4/3)^k-1},
\tag{6.5}
\]

which still tends to zero as \(k\to\infty\). Independent common cores must be removed at their respective blocks.

For every block the exact pointwise identity is

\[
\sum_{j=1}^3\mathbf1_{E_{ij}}-2\mathbf1_{C_i}\equiv1.
\]

Multiplication yields

\[
\boxed{
\prod_{i=1}^k
\left(\sum_{j=1}^3\mathbf1_{E_{ij}}-2\mathbf1_{C_i}\right)
\equiv1.
}
\tag{6.6}
\]

Every term in the expanded product is an affine intersection that chooses either one line event or the core in each block. Since \(C_i\subset E_{ij}\), each such term is contained in some full event (6.3). Therefore every expanded feature is a legitimate connection witness. This is the support justification for the signed product certificate: an individual block-core event, with all other blocks unrestricted, need not be a valid connection witness in a general problem. Only the fully intersected features are required to be valid.

The final random variable in (6.6) has first and second moments one and hence gives connection probability one. Compared with (6.4), the improvement is exponential. It is a statement about the selected cut family. A different baseline cut that never enters the dangling blocks, or direct recognition of the mandatory common source vertex, already proves connection with probability one on this record. The example shows that the old denominator is not a reliable measure of physical difficulty until source-irrelevant affine factors are removed; it does not establish new critical Ising connection mass.

### Exact removal of a covered neutral factor

The same mechanism has a useful conditional formulation. Suppose a fixed source record admits a direct-sum parameterization

\[
V=V_{\mathrm{src}}\oplus\bigoplus_i V_i
\]

and the supplied valid witnesses include every product event

\[
F_\alpha(z_{\mathrm{src}})
\cap\bigcap_i E_{i,j_i}(z_i).
\]

Assume that for each block its candidate events cover \(V_i\). Then for every \(z_{\mathrm{src}}\in F_\alpha\) and every tuple of neutral coordinates, at least one full supplied witness occurs. It follows pointwise that the quotient event \(F_\alpha\), with the neutral coordinates unrestricted, is itself a valid connection certificate. No probability is lost in removing those factors.

If the block cover is certified by an exact signed identity, as in (6.6), its expanded terms give an explicit linear-algebraic proof of the same support implication. The neutral parameter law remains uniform, and the affine offsets in both the source and neutral factors are retained. This statement requires the product witness family and the covering property; a decomposition of the cycle space alone does not provide either one.

This is a sufficient condition for a source-aware quotient that is stronger than deleting local cycles merely because their geometric size is small. The present theta construction satisfies it exactly. Its occurrence or a robust approximate version in source-weighted critical FK graphs remains open.

A separate exact preliminary reduction is available for blocks outside the two-terminal source corridor: [source-block-reduction.md](source-block-reduction.md) integrates out their independent cycle factors and uses connection in the retained subgraphs as a lower event. That construction needs no product-cover hypothesis, because it may discard helpful relays and proves only a lower bound for the original connection probability. Neither reduction asserts that all small cycles can be removed without affecting the relevant event.

## 7. Why signed auxiliary coefficients are legitimate

Let \(\mathscr S\) be the real linear span of the available affine indicators. Every \(Y\in\mathscr S\) is supported in their union, hence in \(\mathcal C\). For any such \(Y\) with \(EY=1\), Cauchy--Schwarz gives

\[
P(\mathcal C)\ge(EY^2)^{-1},
\]

even if the coefficients or the values of \(Y\) have signs. The physical sampling measure remains positive and unchanged.

If \(G_{\alpha\gamma}=E(f_\alpha f_\gamma)\) is the Gram matrix of normalized indicators, optimizing over real coefficients \(w\) with \(\sum_\alpha w_\alpha=1\) gives

\[
\inf_w E\left(\sum_\alpha w_\alpha f_\alpha\right)^2
=\frac1{\mathbf1^{\mathsf T}G^+\mathbf1},
\tag{7.1}
\]

where \(G^+\) is the Moore--Penrose inverse. The vector \(\mathbf1\) belongs to \(\operatorname{im}G\): a null vector of \(G\) represents the zero random variable, whose expectation is its coefficient sum. Equivalently, the optimized lower bound is \(\|P_{\mathscr S}1\|_2^2\).

Adding the core indicator to \(\mathscr S\) permits the explicit subtraction above. For a family satisfying (5.1), the union indicator itself belongs to this enlarged span, so the optimized certificate is exact. Computing an arbitrary Gram inverse is not proposed as a critical-scale proof. The common-core formula is a structural instance for which the improvement is explicit and has a simple rank interpretation.

## 8. Average under the original four-source law

Let \(\mathbb P_R^{\mathrm{src}}\) denote the original law of the source vertices and source-compatible FK base graphs. In particular it includes the actual two-point source weights and normalizers. Conditional on this record, retain the same uniform cycle-space law as above.

Let

\[
p_R=E_{\mathbb P_R^{\mathrm{src}}}
\bigl[P(\mathcal C\mid\text{source and FK record})\bigr]
\]

be the original averaged connection probability, with any additional original current randomness restored after the parity coupling. Every parity witness still implies the full-current connection, so the same lower bounds apply.

The candidate family and the core may fail to exist on some records. Let \(F_R\) be any measurable set of records where they are supplied. No renormalization onto \(F_R\) is made. With \(m=1-aq\), \(s=D-a^2q\), and the zero-residual convention above, the pointwise certificate gives

\[
p_R\ge E_{\mathrm{src}}\left[
\mathbf1_{F_R}\left(q+\frac{m^2}{s}\right)\right].
\]

Applying Cauchy--Schwarz to the outer measure once more yields

\[
\boxed{
p_R\ge E_{\mathrm{src}}[\mathbf1_{F_R}q]
+\frac{\left(E_{\mathrm{src}}[\mathbf1_{F_R}m]\right)^2}
{E_{\mathrm{src}}[\mathbf1_{F_R}s]}.
}
\tag{8.1}
\]

When the last denominator is zero, its numerator is zero and only the core contribution is retained. When the denominator is infinite, (8.1) supplies no positive residual bound.

For the weight from Section 4, one may instead use

\[
\boxed{
p_R\ge E_{\mathrm{src}}[\mathbf1_{F_R}q]
+\frac{\left(E_{\mathrm{src}}[\mathbf1_{F_R}t]\right)^2}
{E_{\mathrm{src}}[\mathbf1_{F_R}(t+O)]}.
}
\tag{8.2}
\]

The second expression follows by integrating (4.2) directly; it is not obtained by replacing a random \(S\) by its mean in (8.1).

For example, if on an unbounded sequence of exact-critical scales

\[
\mathbb P_R^{\mathrm{src}}(F_R)\ge\delta>0,
\quad
E[t\mid F_R]\ge t_0>0,
\quad
E[t+O\mid F_R]\le C_0<\infty,
\]

then (8.2) gives

\[
\limsup_R p_R\ge\delta\,t_0^2/C_0>0.
\tag{8.3}
\]

The factor \(\delta\) is the original source-normalizer fraction and has not been discarded. Equivalently one may state hypotheses directly on the two unconditioned expectations in (8.2).

For four fixed nonnegative source profiles \(M_1,\ldots,M_4\), with the designated pairing \(12\mid34\), the switching identity reads

\[
-\kappa_4(M_1,M_2,M_3,M_4)
=2\langle M_1M_2\rangle\langle M_3M_4\rangle\,p_R.
\tag{8.4}
\]

Thus a lower bound in (8.3) gives a positive normalized separated Wick deficit in exactly that source geometry. To obtain the Binder quantity of the fixed common smooth envelope, use the already established positive-source comparison and retain its normalizer fraction. When the four profiles are the same profile \(M_R\), the normalization is exact:

\[
B_R=3-\frac{\langle M_R^4\rangle}{\langle M_R^2\rangle^2}
=2p_R.
\]

For distinct separated profiles, do not silently identify their \(p_R\) with that common-profile Binder quantity; the fixed positive comparison constant must be paid. With that comparison, (8.3) yields the required positive Binder limsup and the existing non-Gaussian-subsequence transfer.

All finite conditional identities are proved before the free-volume limit, with the source supports and lattice scale fixed. The critical average, fixed positive near/far ratio, and unbounded scale limit remain those of the original problem. No subcritical replacement, moving source window, or auxiliary favorable law is introduced.

## 9. Remaining physical estimate

The new finite certificate shifts the concrete task from forcing every cut to have bounded rank to finding a source-weighted family with enough **residual witness mass** and controlled **residual overlap** after a common affine core is removed. An actual improvement toward non-Gaussianity would be a proof of the expectations in (8.2) with a positive lower numerator and bounded upper denominator on an unbounded critical sequence.

No such estimate is presently supplied. The theta construction and its growing tensor product establish admissibility and a strict improvement on actual fixed FK records. They do not realize the general binary-line family at the start of Section 6, prove typicality at criticality, or defeat the existing support and parity obstructions. The Euclidean price formulas remain available to express the finite ranks; they do not price the affine phase or the outer FK probability.

### Input

- [Original affine cut-routing certificate](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md), equations (3)--(5).
- [Current parity relation tensor](parity-relation-tensor.md). The coefficient-field distinction and binary XOR correction stated above must be retained.
- [Actual retained shared-mass cancellation](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-ope-scale/work/shared-mass-cancellation.md), for the separate BT27 route; none of its cancellation terms is bypassed by this finite affine calculation.

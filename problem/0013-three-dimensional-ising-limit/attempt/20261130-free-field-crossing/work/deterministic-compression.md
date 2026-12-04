# A compressed erasure converse for every binary code

On the balanced free-field input block, any binary partial-swap code meeting the physical creation cap has crossed rank exponent at least
\[
 \boxed{1.67066989\ldots}
\]
even when both complex input subspaces are chosen after the code, subject only to log dimension \(n-o(n)\) on each leg of \(n\) qubits. The uniform-random-code construction gives upper exponent \(1.73452704\ldots\). The bound here also raises the universal worst-cut exponent to \(1.62180250\ldots\). These are statements about the binary code construction of the two positive Grams. Optimality among all solutions to positive crossing remains open.

The argument first retains individual prefix Bell outcomes under a tilted measure. For each retained prefix a low-weight word of a shortened code supplies a sufficient set of suffix Bell lines. The two ingredients cost separate exponents despite the arbitrary, mutually correlated choices of the code and the input bases.

## Bound at two rates

Write \(D=2^n\) and \(\tau(H)=D^{-1}\operatorname{Tr}H\). Let \(C\le\mathbb F_2^n\) be any code of dimension \(k\) with \(k/n\to R\). On the paired qubits, set
\[
 A_C=\sum_{u\in C}F_u,\qquad
 Z_C=\sum_{0\ne u\in C}2^{|u|}\prod_{i\in u}\Phi_i,
 \qquad A_C-\Gamma Z_C=I .
\]
Here \(F_u\) is the partial swap, \(\Phi_i\) the Bell-line projector and \(\Gamma\) transposition on the external leg. Let \(r_A,r_Z\) be the ranks compressed to \(X\otimes Y,\bar X\otimes Y\), respectively, for arbitrary \(X,Y\) of densities \(\delta_X,\delta_Y\) with \(-\log_2(\delta_X\delta_Y)=o(n)\). Put \(p=1/4\). A word supported on the locations of the identity Bell labels certifies support of \(Z_C\).

Take parameters \(p<q<1\), \(0<r<R<1-q=s\). Suppose \(\Delta(r)\) is a continuous upper bound on the limiting relative minimum distance of binary linear codes of asymptotic rate \(r\). Then
\[
 \liminf\frac1n\log_2 r_Z\ \ge\ 2-
 \big[\alpha D_2(q\Vert p)+(1-\alpha)(-\log_2 p)\Delta(r)\big],
 \qquad \alpha=\frac{R-r}{s-r}.                                   \tag{1}
\]
All logs are base two. The case \(r=0\) holds with \(\Delta(0)=1/2\), interpreted through the Plotkin averaging bound when the residual dimension diverges. The endpoint \(R=s\) follows by monotonicity under taking subcodes, followed by a limit. If \(R>s\), the bound at \(s\) continues to hold by the same monotonicity.

## Retained mass of a partial Bell event

Use the Pauli Bell basis \(|B_V\rangle=(I\otimes V)|\Phi_D\rangle\), with \(V\) a tensor product of \(I,\sigma_x,\sigma_y,\sigma_z\). Each of its \(4^n\) states has native weight \(4^{-n}\). For \(Q=P_{\bar X}\otimes P_Y\), the squared projected norm is
\[
 b_Q(V)=\tau(P_X V^*P_Y V)\in[0,1].
\]
The conjugation of the external subspace cancels the transpose in the Bell trace. Compressed rank divided by \(4^n\) is at least \(\mathbb E_V b_Q(V)\mathbf1_{V\text{ certifies support}}\): the support projector dominates its retained trace in rank, and a finite positive operator has the same compressed rank as its support projector.

We use two facts from [expurgated-crossing.md](expurgated-crossing.md). For each pair \(X,Y\) there is a Pauli \(U\) supported on \(J\) with \(|J|=o(n)\), such that, writing \(Y'=UY\), the overlap \(\beta=\tau(P_XP_{Y'})\) is \(2^{-o(n)}\). Indeed take independent Pauli depolarizing noise of rate \(e\to0\) with \(-\log_2(\delta_X\delta_Y)=o(e^2n)\) and \(en\to\infty\). Quantum reverse hypercontractivity gives mean overlap at least \((\delta_X\delta_Y)^{1/e}\), whereas support larger than \(2en\) costs \(\exp[-\Omega(en)]\). Shorten to \(C_J=\{u\in C:u_J=0\}\), whose dimension drops by at most \(|J|\). Its crossed support is invariant under \(I\otimes U\) and is contained in the original crossed support. It suffices throughout to lower-bound the trace retained by \(Q'=P_{\bar X}\otimes P_{Y'}\) on the support of \(C_J\). [Quantum reverse hypercontractivity, Corollary 14](https://arxiv.org/abs/1504.06143)

Second, for two leg projectors \(P,S\), let \(\beta_S=\tau(PS)\). If \(V\) is fixed to identity on any specified sites \(K\) and is uniformly random Pauli on all other sites, then
\[
 \mathbb E_V\tau(PV^* S V)
 =2^{|K|}\operatorname{Tr}\!\left[
 \frac{\operatorname{Tr}_{K^c}P}{D}
 \frac{\operatorname{Tr}_{K^c}S}{D}\right]\ \ge\ \beta_S^2 .    \tag{2}
\]
The left identity follows by Pauli twirling on \(K^c\). The vectorizations of \(P/\sqrt D,S/\sqrt D\) have inner product \(\beta_S\) and reduced density matrices on their row sites \(K\) equal to the two factors on the right. For reductions \(\rho,\sigma\), the absolute inner product is bounded by \(\|\sqrt\rho\sqrt\sigma\|_1\) using polar decompositions of the two coefficient matrices across that bipartition. The square of this trace norm is at most \(2^{|K|}\operatorname{Tr}(\rho\sigma)\) by Cauchy–Schwarz on the singular values. This proves (2) also for mixed choices of sites and subnormalized vectors.

## Prefix conditioning

Choose a prefix of length \(m=\lfloor\alpha n\rfloor\), with suffix length \(\ell=n-m\). Write \(W\) for an individual prefix Pauli, extended by identity on the suffix, and \(\beta_W=\tau(P_X W^*P_{Y'}W)\). Draw its sites independently with identity probability \(q'\in(q,1)\) and probability \((1-q')/3\) for each remaining label. On each prefix site this channel acts as
\[
 \gamma\,\mathrm{id}+(1-\gamma)\mathcal D_0,\qquad
 \gamma=(4q'-1)/3\ge0
\]
where \(\mathcal D_0\) fully depolarizes that site. Consequently it is a convex mixture of channels fixing one set of sites and fully depolarizing its complement, with every suffix site fixed. Applying (2) to each channel gives \(\mathbb E_{q'}\beta_W\ge\beta^2\).

Let \(G\) require the fraction of prefix identity labels to differ from \(q'\) by at most \(\eta\), where \(0<\eta<q'-q\) is fixed. Its complementary probability decays exponentially in \(n\). As \(0\le\beta_W\le1\), Cauchy–Schwarz implies
\[
 \mathbb E_{q'}[\mathbf1_G\beta_W^2]\ge
 (\mathbb E_{q'}[\mathbf1_G\beta_W])^2\ge 2^{-o(n)} .               \tag{3}
\]
The good prefix can depend on the code through the subsequent choice of the suffix witness. The tilt itself uses independent per-site outcomes.

For a fixed \(W\in G\), shorten \(C_J\) further by imposing zero at all nonidentity prefix sites. The dimension of the remaining subcode is at least
\[
 k-|J|-m(1-q'+\eta)\ge r\ell+c n
\]
for some \(c>0\) and all sufficiently large \(n\), by \(R=\alpha(1-q)+(1-\alpha)r\). If its map to the suffix has nonzero kernel then one nonzero word is already supported on prefix identity sites. Otherwise this map is injective and its image contains a binary code of dimension \(\lfloor r\ell\rfloor\) on the suffix. Thus the shortened code contains a nonzero word with suffix weight \(w(W)\le \ell(\Delta(r)+o(1))\). The remainder is uniform over \(W,C,X,Y\): a sequence violating it would itself contradict the assumed asymptotic distance bound. At \(r=0\) use the mean weight over nonzero words in the residual subcode, bounded by \(\ell/[2(1-2^{-c n})]\).

Require identity on this word's suffix support \(H(W)\). Conditional on \(W\), uniform suffix labels meet that requirement with probability \(p^{w(W)}\). Every completion now certifies crossed support. The conditional mean retained mass is at least \(\beta_W^2\): in (2) set \(P=P_X\), \(S=W^*P_{Y'}W\) and \(K=\text{prefix}\cup H(W)\). The remaining suffix sites are fully depolarized. This step permits a different, code-dependent suffix witness for each individual prefix outcome.

The probability ratio between the uniform prefix and the tilted prefix, for identity fraction \(x\), is \(2^{-m[x\log_2(q'/p)+(1-x)\log_2((1-q')/(1-p))]}\). On \(G\) it is at least \(2^{-m[D_2(q'\Vert p)+\eta|\log_2(q'(1-p)/(p(1-q')))|]}\). Integrating the suffix lower bound against the native prefix law and using (3) bounds the retained fraction below by
\[
 2^{-m[D_2(q'\Vert p)+O_{q'}(\eta)]}\,
 p^{\ell(\Delta(r)+o(1))}2^{-o(n)} .
\]
First let \(n\to\infty\), then \(\eta\downarrow0\) and \(q'\downarrow q\), proving (1). Every selection made after drawing the prefix was confined to a sufficient support event for that very prefix. No concentration assumption on the code or independence of the chosen subspaces enters the argument.

## A certified choice for the scalar shell

Taking \(q=1/2\), \(r=0\) in (1) first recovers \(n^{-1}\log_2 r_Z\ge1+R\log_2 3-o(1)\) for \(0<R\le1/2\). This extends the native straight-line converse to arbitrary product restrictions of subexponential density loss.

For the stronger bound take the first McEliece–Rodemich–Rumsey–Welch linear programming distance bound. Its equivalent inverse form at \(r=h_2(x)\), \(0<x<1/2\), is \(\Delta(r)\le1/2-\sqrt{x(1-x)}\). It bounds every family of binary codes; here it is used only on the suffix images of linear codes. [Original paper](https://doi.org/10.1109/TIT.1977.1055688) · [Statement and proof, §8.2](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/web-coding-book.pdf#page=178)

Fix \(x=1/86\), \(r=h_2(x)\), \(q=33/70\), and \(s=1-q=37/70\). Let \(L(R)\) be the affine interpolation between
\[
 (r,\ 1-2\sqrt{x(1-x)}),\qquad (s,\ D_2(q\Vert1/4)).
\]
Then \(L(R)=b-jR\) with \(b=0.9154282972\ldots\) and \(j=1.4205033528\ldots\). Formula (1) gives \(n^{-1}\log_2r_Z\ge 2-L(R)-o(1)\) on \((r,s)\). The compressed creation trace gives \(r_A\ge D^2\delta_X\delta_Y2^{-k}\) since \(\|A_C\|=2^k\) and each product-restricted swap trace is nonnegative. Its balanced physical cap \(a=2^{2/3}\) thus forces \(\liminf k/n\ge R_0=2-a\). As \(r<R_0<s\) and the crossed lower bound increases with \(R\), including at higher rates by taking a subcode, the two consequences are
\[
 \begin{aligned}
 \liminf n^{-1}\log_2 r_Z &\ge 2-L(R_0)=1.67066989179\ldots,
       &&\limsup n^{-1}\log_2 r_A\le a,\\
 \liminf n^{-1}\log_2\max(r_A,r_Z)&\ge 2-\frac{b}{1+j}=1.62180250806\ldots .
 \end{aligned}
\]
For the second line the intersection \(R=b/(1+j)\) lies strictly between \(r\) and \(s\); below this rate creation alone suffices, while above it a subcode suffices. The explicit interpolation parameters certify the bounds without a numerical optimality assumption. The proof uses the group support of a binary linear code. General nonnegative partial-swap weights and unrestricted positive Grams have different support structures.

The [verifier](../script/verify_deterministic_compression.py) checks shortened suffix witnesses, individual prefix Choi overlaps, the conditioning and tilt inequalities under complex subspace choices, and the displayed interpolation constants. The [record](../output/deterministic-compression-verification.json) distinguishes the finite checks from the asymptotic distance theorem.

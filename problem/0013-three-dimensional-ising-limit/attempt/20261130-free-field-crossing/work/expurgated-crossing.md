# Typical crossing rank and the erasure exponent

For the partial-swap code of [code-crossing.md](code-crossing.md), the fraction of the crossed space occupied by its Gram is **exactly the ambiguity probability of a binary erasure channel** with erasure probability \(p=1/4\). This gives the full typical tradeoff for uniform binary subspaces. At the balanced free-field creation cap \(a=2^{2/3}\), the optimum typical crossed exponent is \(1.73452704\ldots\); arbitrary high-dimensional complex restrictions on the two legs preserve it even if chosen after seeing the code. At smaller code rates the weight-spectrum estimate improves the constructive upper bound. Exceptional deterministic code families remain a separate optimization problem.

Random linear-code distance spectra and erasure-channel concentration have an established coding-theory literature. The derivation below uses fixed-dimensional binary subspaces and includes the weighted flags needed for the two physical leg restrictions. [Barg and Forney, IEEE Trans. Inf. Theory 48 (2002)](https://user.eng.umd.edu/~abarg/reprints/rce.pdf) · [Chan, Fu and Xiong, Des. Codes Cryptogr. 93 (2025)](https://doi.org/10.1007/s10623-024-01516-5)

## Rank law

On two legs of \(n\) qubits, let \(C\) be a uniformly random \(k\)-dimensional subspace of \(\mathbb F_2^n\), with \(k/n\to R\in(0,1)\). Write \(F_u\) for the partial swap on the sites in \(u\) and \(\Phi_i\) for their Bell-line projectors. The positive Grams \(A=\sum_{u\in C}F_u\) and \(Z=\sum_{0\ne u\in C}2^{|u|}\prod_{i\in u}\Phi_i\) solve \(A-\Gamma Z=I\). For a subset \(T\) of sites, let \(N_C(T)\) count nonzero words supported in \(T\). Then
\[
 \frac{r_A}{4^n}=2^{-k}\sum_{u\in C}2^{-|u|},\qquad
 \frac{r_Z}{4^n}=\Pr_p\{N_C(T)>0\},
\]
where each site is included in \(T\) independently with probability \(p\). The flag \(T\) has multiplicity \(3^{n-|T|}\). A decoder seeing the complement of \(T\) has multiple compatible codewords exactly when \(N_C(T)>0\).

Let \(b=p/(1+p)=1/5\), \(t_*=2p/(1+p)=2/5\), \(R_x=1-h_2(b)\), \(R_c=1-t_*\), and \(\delta(R)=h_2^{-1}(1-R)\) on \([0,1/2]\). Entropies, divergences and logarithms are in bits. In probability,
\[
 \frac{\log_2 r_A}{n}\to\max(2-R,\log_2 3),\qquad
 \frac{\log_2 r_Z}{n}\to 2-E(R),
\]
\[
 E(R)=\begin{cases}
 -\delta(R)\log_2p,&0<R\le R_x,\\
 1-R-\log_2(1+p),& R_x\le R\le R_c,\\
 D_2(1-R\Vert p),&R_c\le R\le 1-p,\\
 0,&1-p\le R<1.
 \end{cases}                                                     \tag{1}
\]
Below \(R_x=0.27807191\ldots\) the first line strictly improves the earlier first-moment upper bound on \(r_Z\). In particular, at \(R=0.1\) the achievable crossed exponent falls from \(1.42192809\ldots\) to \(1.3679613\ldots\); the creation exponent there is \(1.9\).

In the open middle interval define
\[
 \lambda=\frac{2^k-1}{2^n-1},\qquad M=\lambda((1+p)^n-1).
\]
For some \(c>0\), with probability at least \(1-2^{-cn}\),
\[
 r_Z=4^n M(1+O(2^{-cn})).                                      \tag{2}
\]
When also \(R<1-\log_2(3/2)\), the creation rank is \(4^n2^{-k}(1+O(2^{-cn}))\) with the same type of probability. In this overlap the typical rank product is \(10^n(1+O(2^{-cn}))\). This includes both the symmetric optimum \(R=\tfrac12\log_2(8/5)\), with common exponent \(\log_2\sqrt{10}\), and the balanced physical choice \(R_0=2-a\), with exponents
\[
 a,\qquad 2-E(R_0)=3-a+\log_2(5/4)=1.73452704\ldots.           \tag{3}
\]
The ensemble concentration also survives conditioning on any event of probability \(2^{-o(n)}\), including ordinary high-probability distance expurgation. Improving (3) at the same rate by a fixed exponent would require selection from a set of exponentially small probability.

## Why the middle union bound is sharp

Put \(W=\mathbb E_p N_C(T)=\sum_{0\ne u\in C}p^{|u|}\), so \(\mathbb E_C W=M\). Including the zero word, the joint measure on \((u,T)\) proportional to \(\Pr_p(T)\mathbf1_{u\subseteq T}\) has independent site pairs with masses \((1-p,p,p)/(1+p)\) at \((0,0),(0,1),(1,1)\). The total unnormalized mass is \((1+p)^n\). The marginal weights \(|u|,|T|\) therefore have binomial laws with parameters \(b,t_*\), respectively.

For distinct nonzero words the inclusion indicators have nonpositive covariance: after one inclusion the probability of the other is \((2^k-2)/(2^n-2)\le\lambda\). Keep weights \(|u|/n\in[b-\epsilon,b+\epsilon]\). The omitted expected mass is exponentially small relative to \(M\) by the tilted binomial tail. The variance of the retained mass is at most \(p^{(b-\epsilon)n}M\). Its ratio to \(M^2\) decays exponentially whenever \(R>R_x\) and \(\epsilon\) is sufficiently small, since \(-b\log_2p=h_2(b)-\log_2(1+p)\). Chebyshev for the retained part and Markov for the omitted part give relative error \(O(2^{-cn})\) with exponentially high probability for \(W\).

Now \(0\le N-\mathbf1_{N>0}\le\binom N2\). When \(|T|\le(t_*+\epsilon)n\), nonpositive covariance gives
\[
 \mathbb E_C\binom{N_C(T)}2\le\tfrac12\lambda 2^{(t_*+\epsilon)n}\mathbb E_C N_C(T).
\]
Its coefficient decays exponentially for \(R<1-t_*\). Above the cutoff use \(N\) itself; that tail is also exponentially small relative to \(M\) in joint expectation by the tilt. Markov on \(W-r_Z/4^n\) proves (2). Thus typical contributing words have weight about \(n/5\) and typical contributing flags have size about \(2n/5\). Their collision correction is exponentially small in this rate interval.

## End of the tradeoff

Below \(R_x\), first moments exclude words of weight below \((\delta-\epsilon)n\) with exponentially high probability. For sufficiently small \(\epsilon>0\), the count at weight \(\lceil(\delta+\epsilon)n\rceil\) has exponentially large expectation and variance at most its expectation, so at least one such word occurs with exponentially high probability. This gives \(r_Z/4^n\ge p^{\lceil(\delta+\epsilon)n\rceil}\). The expected truncated union sum is at most
\[
 2^{n[R-1+\max_{x\ge\delta-\epsilon}(h_2(x)+x\log_2p)+o(1)]}.
\]
By Markov it exceeds this bound times \(2^{\epsilon n}\) with probability at most \(2^{-\epsilon n}\). The concave objective peaks at \(b<\delta\), so sending \(\epsilon\downarrow0\) gives the first branch of (1).

At high rates, with \(t=|T|\) the ensemble failure probability conditional on \(T\) is at most \(\min(1,\lambda 2^t)\). The binomial method of types gives ensemble exponent at least \(\min_x[D_2(x\Vert p)+(1-R-x)_+]\). For \(1-t_*<R<1-p\), the minimum is at \(x=1-R\): below the kink the unconstrained stationary point is \(t_*\), above it the unconstrained minimum is \(p\). Conversely, every individual code fails when \(t>n-k\) by dimension counting. The binomial tail reaches the same exponent, including zero above capacity. Markov gives the exponent in probability. Boundary rates follow by coupling uniform nested subspaces and squeezing by nearby rates since each branch joins continuously. Finally \(r_A\ge\max(4^n2^{-k},3^n)\) by the trace and the all-symmetric sector; its mean is \(4^n2^{-k}[1+\lambda((3/2)^n-1)]\). This proves the creation law. Below \(1-\log_2(3/2)\) the nonzero trace terms are exponentially small by Markov.

## Fixed complex product restriction

Choose arbitrary complex subspaces \(X,Y\) in the separate legs, each of dimension \(2^{n-o(n)}\), independently of \(C\). Let \(Q=P_{\bar X}\otimes P_Y\), using the basis of \(\Gamma\). For the complete two-leg flag projector \(P_T\), set \(b_Q(T)=\operatorname{Tr}(QP_T)/3^{n-|T|}\in[0,1]\). Compressed crossed rank satisfies
\[
  r_{Z|Q}/4^n\ \ge\ \mathbb E_p[b_Q(T)\mathbf1_{N_C(T)>0}].       \tag{4}
\]
Indeed \(Z\) dominates a positive multiple of its support projector at each finite \(n\), while a compressed projector has norm at most one. The upper bound \(r_{Z|Q}\le r_Z\) also holds.

With \(w_Q(u)=\mathbb E_p[b_Q(T)\mathbf1_{u\subseteq T}]\le p^{|u|}\), the mean weighted union sum is precisely
\[
 M_Q=\lambda[(1+p)^n\mathbb E_{t_*}b_Q-\mathbb E_p b_Q].
\]
Let \(\tau_t=t\Phi+(1-t)(I-\Phi)/3\). At \(t=t_*\) its depolarizing parameter is \(\gamma=(4t_*-1)/3=1/5\). The normalized Choi identity and quantum reverse hypercontractivity give
\[
 \mathbb E_{t_*} b_Q=\operatorname{Tr}(Q\tau_{t_*}^{\otimes n})
 \ge(2^{-n}\dim X\,2^{-n}\dim Y)^{1/(1-\gamma)}=2^{-o(n)}.
\]
The normalized trace, transpose convention and applicable projection inequality are detailed in [compressed-swap-converse.md](compressed-swap-converse.md). Thus \(M_Q\ge M2^{-o(n)}\). Both discarded tail means and the collision estimate above are bounded by their unweighted counterparts, and the weighted retained variance is again at most \(p^{(b-\epsilon)n}M\). Their exponential margins absorb \(M/M_Q=2^{o(n)}\). The right side of (4) is consequently \(M_Q(1+O(2^{-cn}))\) with exponentially high probability throughout the open middle interval. The exponent of the compressed crossed rank is \(2-E(R)\) there. This covers deterministic Fock-space padding and arbitrary fixed local bases, allowing entanglement among sites within a leg.

The compressed creation rank is at least \((\dim X)(\dim Y)2^{-k}\) by the positive swap trace, and at most its native rank. The cap therefore requires \(\liminf k/n\ge R_0\). Monotonicity of crossed support extends the typical lower bound in (3) to all higher rates: a uniform random subcode of a uniform code is uniform, and its support projector sits inside the larger support also after compression. For rates approaching \(R_0\) from below, use any fixed subcode rate \(R_0-\epsilon\) and then let \(\epsilon\downarrow0\). The same monotonicity and creation bound prove optimality of the symmetric exponent over typical rate choices. These are balanced-block statements about this ensemble. The next argument allows the restrictions to be chosen from the sampled code.

## Allowing both restrictions to depend on the sampled code

**Theorem.** For any prescribed \(d_n=o(n)\), the two limiting exponents in (1) hold in probability simultaneously for all pairs of complex leg subspaces obeying \(-\log_2(\delta_X\delta_Y)\le d_n\). Here \(A\) is compressed on \(X\otimes Y\) and \(Z\) on \(\bar X\otimes Y\). The subspaces can depend on the entire sampled code. Formula (2) gives relative error for the native crossed rank. Under adaptive compression the conclusion is equality of exponents.

**Aligning the legs on few sites.** For any such pair choose \(e_n\to0\) so slowly that \(e_nn\to\infty\) and \(d_n=o(e_n^2 n)\), for example \(e_n=(d_n/n)^{1/3}+n^{-1/4}\) for sufficiently large \(n\). On each site independently, apply identity with probability \(1-e_n\), and otherwise draw a uniform element of \(\{I,X_{\rm Pauli},Y_{\rm Pauli},Z_{\rm Pauli}\}\). If \(U\) is the resulting Pauli string, its averaged channel on the second leg is \(\mathcal D_{1-e_n}^{\otimes n}\). Reverse hypercontractivity yields
\[
 \mathbb E_U 2^{-n}\operatorname{Tr}(P_X U P_Y U^*)\ge (\delta_X\delta_Y)^{1/e_n}\ge 2^{-d_n/e_n}.
\]
The probability of more than \(2e_n n\) nonidentity sites is \(\exp[-\Omega(e_n n)]\) by the binomial tail bound. Its contribution to the expectation is smaller than half the right-hand side for large \(n\). There is a string supported on \(J\) with \(|J|\le 2e_n n=o(n)\) for which
\[
 \beta=2^{-n}\operatorname{Tr}(P_X P_{Y'})\ge \tfrac12 2^{-d_n/e_n}=2^{-o(n)},\qquad Y'=UY .
\]
This deterministic alignment step holds uniformly over the allowed dimensions.

**Retaining a single upper flag event.** Write \(D=2^n\), \(d_u=2^{|u|}\), \(P=P_X\), \(S=P_{Y'}\), and \(\sigma_P=\operatorname{Tr}_{u^c}P/D\), \(\sigma_S=\operatorname{Tr}_{u^c}S/D\). The state conditioned on the event \(u\subseteq T\) under the native flag law has density
\(\Phi_u\otimes I_{u^c}/4^{n-|u|}\), where \(\Phi_u\) is the normalized Bell line on the paired \(u\) registers. The Bell trace formula \(\operatorname{Tr}[(B\otimes E)\Phi_u]=d_u^{-1}\operatorname{Tr}(B^{\mathsf T}E)\) therefore gives
\[
 \mathbb E_p[b_{Q'}(T)\mid u\subseteq T]
 = d_u\operatorname{Tr}(\sigma_P\sigma_S)\ \ge\ \beta^2,
 \qquad Q'=P_{\bar X}\otimes P_{Y'} .                              \tag{6}
\]
In particular the first projector is conjugated exactly once before the Bell transpose. To prove the inequality, vectorize \(P/\sqrt D,S/\sqrt D\) with the row index as the physical leg. The inner product of these subnormalized vectors is \(\beta\). Their reductions to the row sites in \(u\) are \(\sigma_P,\sigma_S\) since the matrices are projections. As coefficient matrices across this bipartition, write the vectors as \(\sqrt{\sigma_P}V,\sqrt{\sigma_S}W\) with partial isometries \(V,W\). Their overlap is bounded by \(\|\sqrt{\sigma_P}\sqrt{\sigma_S}\|_1\), since \(WV^*\) is a contraction. Cauchy–Schwarz on at most \(d_u\) singular values bounds its square by \(d_u\operatorname{Tr}(\sigma_P\sigma_S)\), proving (6). The case \(u=\varnothing\) also gives the expected product-density bound.

**Shortening and collision loss.** Let \(C_J=\{u\in C:u_J=0\}\). The support projector of \(Z(C_J)\) acts as the identity on the paired sites in \(J\) tensored with its support on the remaining sites (and is zero if the shortened code is trivial). Consequently conjugating \(Y\) by this \(U\) preserves its retained trace, and this is a lower bound on the compressed rank of \(Z(C)\). Put \(W_J=\sum_{0\ne u\in C_J}p^{|u|}\), and let \(L(C)=\mathbb E_p[N_C-\mathbf1_{N_C>0}]\). Pointwise \(N_{C_J}-\mathbf1_{N_{C_J}>0}\le N_C-\mathbf1_{N_C>0}\). By (4) and (6),
\[
 r_{Z|Q}/4^n\ \ge\ \beta^2 W_J - L(C).                            \tag{7}
\]

In the open middle interval, \(L(C)\le M2^{-cn}\) except with probability \(2^{-cn}\) for some \(c>0\), as proved above. For each deterministic \(|J|\le 2e_n n\), the mean of \(W_J\) equals \(M_J=\lambda[(1+p)^{n-|J|}-1]=M2^{-o(n)}\), uniformly in \(J\). In the previous retained-weight variance bound \(p^{(b-\epsilon)n}M\), removing words meeting \(J\) only decreases the upper bound, and the removed-from-typical-weight tail mean for this shortened sum is bounded by the same exponentially small unshortened tail. Thus \(W_J\ge M_J/2\) except with probability \(2^{-c'n}\), with a uniform \(c'>0\). There are only \(2^{o(n)}\) possible \(J\) at this cutoff. The simultaneous good event depends on the code and size cutoff alone. On that event (7) gives \(r_{Z|Q}/4^n\ge M2^{-o(n)}\) for every allowed pair of subspaces, while (2) gives the upper bound.

Below \(R_x\), for any fixed sufficiently small \(\epsilon>0\), count the codewords of weight \(w=\lceil(\delta+\epsilon)n\rceil\) avoiding \(J\). Their mean \(\lambda\binom{n-|J|}{w}\) grows exponentially, uniformly in the same size range for \(J\); their variance is at most their mean. A union bound gives at least one such word for every possible \(J\) with exponentially high probability. Its upper flag event already has retained mass at least \(\beta^2p^w\) by (6). Letting \(\epsilon\downarrow0\) matches the native expurgated exponent. From \(R_c\) upward the arbitrary-subspace sphere converse in [compressed-swap-converse.md](compressed-swap-converse.md) already attains the native exponent. At \(R_x\) take a uniform nested subcode of slightly smaller rate and use support monotonicity. Uniformity in the subspaces ensures the bound transfers even when their choice sees the whole larger code.

For creation, the all-symmetric projector \(P_{\rm sym}=\bigotimes_i(I+F_i)/2\) lies in the support of \(A\) for every code. Its normalized local density \((I+F_i)/6\) has partial transpose \((I+2\Phi_i)/6=\tau_{1/2}\). Consequently \(3^{-n}\operatorname{Tr}[(P_X\otimes P_Y)P_{\rm sym}]=\operatorname{Tr}[(P_{\bar X}\otimes P_Y)\tau_{1/2}^{\otimes n}]\ge(\delta_X\delta_Y)^{3/2}\) by reverse hypercontractivity at \(\gamma=1/3\). This preserves the \(\log_2 3\) branch as well as the established \(2-R\) trace bound. Native rank upper bounds close both branches.

The quantifier \(d_n=o(n)\) specifies a dimension floor alone, with no independence assumption on the selection rule. For any such floor and fixed exponent tolerance, the failure probability is exponentially small for large \(n\): in the open regimes this follows from the uniform tail, variance and union estimates, and at transition rates by a fixed nearby rate for that tolerance. Hence any code-adaptive sequence satisfying a prescribed subexponential density loss obeys the same limiting exponents. The statement leaves optimal selection of exponentially rare codes open.

## A stronger converse for every code on the standard dyadic square

The coarse dimension-counting converse \(E\le D_2(1-R\Vert p)\) can be strengthened below rate \(1/2\), including for codes chosen from exponentially rare sets. On the full qubit legs, for every sequence of deterministic binary codes,
\[
 \liminf_n n^{-1}\log_2 r_Z\ge 1+R\log_2 3,\qquad 0<R\le1/2.       \tag{5}
\]
This is the straight-line bound for erasure ambiguity, obtainable here by shortening just the prefix.

For large \(n\), take a prefix of length \(m=\min(2k,n)\) and put \(s=\lceil\sqrt n\rceil\). Condition on exactly \(t=m-k+s\) flags in the prefix. Whatever their locations, requiring a word to vanish on the remaining prefix positions leaves a subcode of dimension at least \(s\). The average suffix weight over that subcode, including its zero word, is at most \((n-m)/2\) because each nonzero coordinate functional is balanced. There is therefore a nonzero member of suffix weight at most \((n-m)/[2(1-2^{-s})]\). The suffix erases all these coordinates with probability at least \(p^{(n-m)/[2(1-2^{-s})]}\), independently of the prefix. Each occurrence certifies ambiguity. Since \(m/n\to2R\) and \(t/m\to1/2\), the total ambiguity cost in bits per site is at most
\[
 2R D_2(1/2\Vert1/4)+(1-2R)=1-R\log_2 3 .
\]
This proves (5), even at \(R=1/2\). For \(R>1/2\) take a subcode of dimension \(\lfloor n/2\rfloor\), or use the stronger increasing sphere bound from the native dimension count up to capacity. At the physical creation cap, every subsequential rate limit is at least \(R_0\). Together with the constructions, (5) gives the narrower native balanced interval
\[
 1+(2-2^{2/3})\log_2 3=1.65395386\ldots
 \ \le\ \text{optimal crossed exponent}\ \le\ 1.73452704\ldots .
\]
Likewise the worst-cut exponent for any binary code is at least \(2-1/\log_2 6=1.61314719\ldots\), by equating (5) with the creation bound \(2-R\). Above rate \(1/2\), subcode monotonicity already exceeds this value.

Both deterministic conclusions also apply after **standard balanced coordinate padding** into the least dyadic square. In the usual binary order both legs contain the first half of the basis, namely the cylinder with first bit zero. On its product projection, the normalized retained trace of each Bell flag sector is \(1/2\) when the first bit is flagged and \(1/6\) otherwise: the two one-site traces against \(|00\rangle\langle00|\) are both \(1/2\), and their sector dimensions are one and three. The other sites are unrestricted. Thus (4) retains at least \(r_Z/6\) for **every** sampled or selected code, and the trace bound for \(A\) retains the rate constraint. More generally every normalized flag sector has maximally mixed marginals, so \(b_Q(T)\ge\delta_X+\delta_Y-1\). This suffices when the latter quantity is at least \(2^{-o(n)}\). For unrestricted product subspaces of densities \(2^{-o(n)}\) the deterministic converse established in [compressed-swap-converse.md](compressed-swap-converse.md) remains applicable at \(1.63179888\ldots\). For typical codes the adaptive-restriction theorem above gives (3) for those subspaces too.

The [verifier](../script/verify_expurgated_crossing.py) enumerates finite subspaces and checks the erasure identity, first moments, flag collisions, the compression tilt, and the finite shortened-prefix bound against exact rational expressions. It also checks complex conjugation, single-word retention, Pauli alignment, shortened supports and the symmetric-sector trace numerically on two three-qubit projection pairs, including initially orthogonal legs. Its [record](../output/expurgated-crossing-verification.json) displays the limiting rate branches.

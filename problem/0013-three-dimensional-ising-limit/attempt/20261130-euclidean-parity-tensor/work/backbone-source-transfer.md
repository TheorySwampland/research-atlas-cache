# Exact source transfer after a blue backbone reveal

**Status.** The finite-volume switching identity identifies the exchanged total-current law and its exact variation cost. The ensuing path-weight proof recovers the factor-two comparison for two original backbones with one vacuum parity and completion \(\alpha=\tanh^2\beta_c\). The earlier complete-component avoidance argument already implies that comparison, including its scalar deletion correction. Formula (BP9) below gives the stronger conditional consequence and its attribution. A scale-uniform critical lower bound for this probe remains open.

## 1. The conditional union law

Use the actual blue backbone \(\gamma\), explored set \(D=\bar\gamma\), and remaining graph \(H=H_\gamma=\Gamma\setminus D\) from [the domain-transfer note](backbone-domain-transfer.md). Retain all vertices. Set \(U=V(\gamma)\) and \(F=D\setminus E(\gamma)\). Every edge of \(D\) touches \(U\). The explored blue current \(e_\gamma\) is odd on the backbone and even on \(F\); conditional on \(\gamma\), it is independent of both remaining currents. Its positive supports on \(F\) are independent Bernoulli variables with
\[
v=1-\operatorname{sech}\beta_c.
\]

For fixed endpoints and backbone, write
\[
\nu_\gamma=\mathcal L(n_\Gamma^{ac}+n_H^{\varnothing}),\qquad
T=\{a\leftrightarrow c\text{ in the restriction of this sum to }H\},
\qquad r_\gamma=\frac{G_H(a,c)}{G_\Gamma(a,c)}.
\tag{ST1}
\]
The sum here is an integer current, with the \(H\)-current extended by zero outside \(H\). When \(r_\gamma>0\), also define the total-current law
\[
\mu_\gamma=\mathcal L(n_\Gamma^{\varnothing}+n_H^{ac}),
\tag{ST2}
\]
with independent currents. The source is on \(H\), while the sourceless current is on \(\Gamma\).

For every bounded function \(\Phi\) of the total current, mixed-domain switching gives
\[
\boxed{\quad
\mathbb E_{\nu_\gamma}[\mathbf1_T\Phi]
=r_\gamma\mathbb E_{\mu_\gamma}[\Phi].
\quad}
\tag{ST3}
\]
Indeed, switch the source pair \(\{a,c\}\) along a connection contained in \(H\). At fixed total current, the standard coloring argument gives the same unnormalized sum with source assignments \((ac,\varnothing)\) and \((\varnothing,ac)\); in the latter assignment the \(H\)-current itself supplies the required connection. The quotient of the two normalizers is
\[
\frac{Z_\Gamma^{\varnothing}Z_H^{ac}}
     {Z_\Gamma^{ac}Z_H^{\varnothing}}
=\frac{G_H(a,c)}{G_\Gamma(a,c)}.
\]
This is the union-law form of mixed-domain switching, whose connection specialization appears in [Eq. (5.11) of the primary source][ARM].

Consequently \(\nu_\gamma(\,\cdot\mid T)=\mu_\gamma\), and
\[
\nu_\gamma=r_\gamma\mu_\gamma
                 +(1-r_\gamma)\nu_\gamma(\,\cdot\mid T^c).
\tag{ST4}
\]
The two components are supported on disjoint events. With total variation defined as the supremum over measurable events,
\[
d_{\rm TV}(\nu_\gamma,\mu_\gamma)=1-r_\gamma.
\tag{ST5}
\]
Adjoining the same independent explored-blue current preserves (ST3)--(ST5): it is supported on \(D\), so \(T\) remains measurable from the restriction of the augmented total current to \(H\). No color-resolved assertion is made. Switching preserves total counts and occupied unions, but need not preserve the separate native red and blue parities.

## 2. The deletion branch consists entirely of joining configurations

Let \(J\) be the original full four-source joining event after adjoining \(e_\gamma\), and let \(p_\gamma\) be its original conditional probability. The occupied backbone connects \(b\) to \(d\), so \(J\) is equivalently connection from \(a\) to \(U\) in the full augmented union.

On \(T^c\), every red odd \(a\)-to-\(c\) path uses a deleted edge. That edge touches \(U\), proving \(T^c\subseteq J\). Define \(\widetilde p_\gamma\) by testing the same full joining event under (ST2), with the same independent law of \(e_\gamma\). Then
\[
\boxed{\quad
p_\gamma=1-r_\gamma+r_\gamma\widetilde p_\gamma.
\quad}
\tag{ST6}
\]
Equivalently, \(1-p_\gamma=r_\gamma(1-\widetilde p_\gamma)\). If \(G_H(a,c)=0\), the original conditional joining probability is one; the product \(r_\gamma\widetilde p_\gamma\) is defined as zero without introducing a nonexistent sourced law on \(H\). If either source lies on \(U\), both joining probabilities are already one whenever the transferred law exists.

This strengthens the deletion-gap lower certificate to an exact additive decomposition. Any conditional lower bound \(q_\gamma\le\widetilde p_\gamma\) gives
\[
p_\gamma\ge1-r_\gamma+r_\gamma q_\gamma,
\tag{ST7}
\]
without subtracting overlap between the two contributions. For any union observable \(0\le\Phi\le1\),
\[
|\mathbb E_{\nu_\gamma}\Phi-\mathbb E_{\mu_\gamma}\Phi|
\le1-r_\gamma\le p_\gamma.
\tag{ST8}
\]
If the probability of no joining is positive, the two augmented total-current laws conditioned on \(J^c\) agree exactly. Thus avoidance permits this transfer of the existing source assignment. It does not identify either individual current with a whole-graph sourced current conditioned to avoid the backbone.

## 3. A factor-two comparison with a whole-graph backbone probe

The remaining \(H\)-source restriction can be removed at constant cost for a specific increasing probe that retains only its native source backbone. For two deterministic native paths \(\lambda:a\to c\) and \(\gamma:b\to d\), define
\[
Q_\Gamma(\lambda,\gamma)
=\mathbf P_{m,\zeta_v}
 \bigl(a\leftrightarrow b
       \text{ in }\lambda\cup\gamma\cup\operatorname{supp}(m)
                          \cup\zeta_v\bigr).
\tag{BP1}
\]
Here \(m\sim\mathbf P_\Gamma^{\varnothing}\) is a single sourceless current on the original whole graph and \(\zeta_v\) is independent Bernoulli edge completion on \(\Gamma\) with \(v=1-\operatorname{sech}\beta_c\). Equivalently, (BP1) uses
\[
\lambda\cup\gamma\cup\eta_\Gamma^{\varnothing}\cup\zeta_\alpha,
\qquad
\eta_\Gamma^{\varnothing}\sim\mathcal P_\Gamma^{\varnothing},
\quad \zeta_\alpha\sim\operatorname{Ber}(\alpha)^{\otimes E},
\quad \alpha=\tanh^2\beta_c,
\tag{BP1a}
\]
independently, where \(\mathcal P_\Gamma^{\varnothing}(\eta)\propto
(\tanh\beta_c)^{|\eta|}\mathbf1_{\{\partial\eta=\varnothing\}}\) is the actual sourceless native-parity law. This follows by expressing the support of \(m\) as its native parity plus an independent \(\operatorname{Ber}(v)\) field and combining the two completion fields. This is one vacuum parity with two even-completion layers, not two independent sourceless currents. Omitting \(\zeta_v\) gives a weaker probe for which all conclusions below also hold.

At fixed blue backbone, let
\[
\begin{split}
u_\gamma&=\sum_{\lambda:a\to c}
    \frac{\rho_\Gamma^{ac}(\lambda)}{G_\Gamma(a,c)}
           Q_\Gamma(\lambda,\gamma),\\
t_\gamma&=\sum_{\lambda:a\to c}
    \frac{\rho_\Gamma^{ac}(\lambda)}{G_\Gamma(a,c)}
           \mathbf1_{\{E(\lambda)\cap D\ne\varnothing\}}.
\end{split}
\tag{BP2}
\]
Thus \(u_\gamma\) uses an actual whole-graph red backbone and the independent whole-graph parity/completion law in (BP1a).

If a red path uses any edge of \(D\), it touches \(U\). On this branch \(Q_\Gamma=1\), and the original physical red current already joins the blue backbone. Consequently \(t_\gamma\le p_\gamma\).

For every consistent red path avoiding \(D\), backbone monotonicity gives
\[
\rho_\Gamma^{ac}(\lambda)\le\rho_H^{ac}(\lambda).
\tag{BP3}
\]
The precise hypothesis in [Eq. (5.15) of the primary source][ARM] is avoidance by the **path edges**, \(E(\lambda)\cap D=\varnothing\); it does not require avoidance by the entire explored set \(\bar\lambda\). This distinction is essential. The ordering on \(H\) is the restriction of the fixed ordering on \(\Gamma\), so a retained consistent path remains consistent.

Summing (BP3), the contribution of avoiding red paths to \(u_\gamma\) is at most
\[
\begin{aligned}
u_\gamma-t_\gamma
&\le\frac{G_H(a,c)}{G_\Gamma(a,c)}
 \sum_{\lambda:a\to c\text{ in }H}
   \frac{\rho_H^{ac}(\lambda)}{G_H(a,c)}
                   Q_\Gamma(\lambda,\gamma)\\
&\le r_\gamma\widetilde p_\gamma
 =p_\gamma-(1-r_\gamma).
\end{aligned}
\tag{BP4}
\]
The second inequality also retains all the completion in (BP1). To see this, express the support of the existing \(H\)-sourced current as
\(\eta_H^{ac}\cup\zeta_H\), with \(\zeta_H\) an independent \(\operatorname{Ber}(v)\) field on every \(H\)-edge. Bits on odd edges are redundant, so this representation is exact. The native backbone \(\lambda\) depends only on \(\eta_H^{ac}\); hence \(\zeta_H\) remains independent after conditioning on that backbone. The original explored-blue even counts supply an independent \(\operatorname{Ber}(v)\) field on \(F\). These two fields combine on the disjoint sets \(H\) and \(F\); the remaining edges belong to the occupied blue backbone, where any additional completion bits are redundant. Thus an independent full-graph \(\zeta_v\) is already available in the transferred union. It is independent of the whole-graph vacuum provided by (ST3). Dropping only the retained source native support outside \(\lambda\) produces (BP1), proving the second inequality in (BP4).

Combining the two branches proves
\[
\boxed{\quad
p_\gamma\ge
\max\{t_\gamma,\ u_\gamma+1-r_\gamma-t_\gamma\}
\ge\frac{u_\gamma+1-r_\gamma}{2}
\ge\frac{u_\gamma}{2}.
\quad}
\tag{BP5}
\]
The independent deletion lower bound \(p_\gamma\ge1-r_\gamma\) remains available. If \(r_\gamma=0\), there is no avoiding red source path, hence \(t_\gamma=u_\gamma=p_\gamma=1\), and the displayed conclusion still holds.

The probe in (BP1)--(BP2) is a comparison law. Its successful configurations need not be subsets of the original two-current configurations under a common naive coupling. The constant factor follows from switching and the explicit payment for red backbones that use deleted edges. Its completion is accounted for by the original currents as above. This argument does not justify adding a fresh independent vacuum to an arbitrary earlier crossing event.

## 4. What the whole-graph vacuum can activate

There is a useful exact form of the residual probability in (ST6). Use the independent-current realization in (ST2). Let \(\xi\) be the full native parity of \(n_\Gamma^{\varnothing}\), and let \(K\) be the component of \(a\) in
\[
\operatorname{supp}\bigl((n_\Gamma^{\varnothing}+n_H^{ac})|_H\bigr).
\]
It always contains \(c\). For \(K\cap U=\varnothing\), let
\[
\partial_F(K,U)=\{e\in F:e\text{ has one endpoint in }K
                              \text{ and the other in }U\},
\qquad N_F(K,U)=|\partial_F(K,U)|.
\]
Condition on \(\xi\) and both currents inside \(H\). If \(K\) already meets \(U\), joining is certain. Otherwise every route from \(K\) to \(U\) must either already be in \(H\), which is excluded by the definition of \(K\), or first cross an edge of \(\partial_F(K,U)\). A backbone edge has both endpoints in \(U\), so cannot be such a first edge.

If \(\xi\) is odd on one crossing edge, joining is certain. On the remaining branch all crossing edges have even whole-graph vacuum counts. Their positive supports and those of the independent original explored-blue counts are independent across edges, each with probability \(v\). Their union therefore activates each crossing edge with probability
\[
\alpha=1-(1-v)^2=\tanh^2\beta_c.
\]
It follows that
\[
\boxed{\quad
\widetilde p_\gamma
=\mathbb E_{\mu_\gamma}\!
 \left[1-\mathbf1_{\{K\cap U=\varnothing\}}
          \mathbf1_{\{\xi\cap\partial_F(K,U)=\varnothing\}}
          (1-\alpha)^{N_F(K,U)}\right].
\quad}
\tag{ST9}
\]
The expectation on the right needs only the full vacuum parity and the two currents inside \(H\); the relevant outside even counts have been integrated out. It is an exact reformulation of the original residual branch, not an independently added Bernoulli completion.

Dropping only the favorable odd-parity crossing gives the lower certificate
\[
\widetilde p_\gamma\ge
\mathbb E_{\mu_\gamma}\!
 \left[\mathbf1_{\{K\cap U\ne\varnothing\}}
 +\mathbf1_{\{K\cap U=\varnothing\}}
       \bigl(1-(1-\alpha)^{N_F(K,U)}\bigr)\right].
\tag{ST10}
\]
The expression is nondecreasing when \(K\) grows. It remains a valid, possibly weaker, bound when \(K\) is replaced by the \(a\)-component of the single sourced current \(n_H^{ac}\), averaging only its actual \(H\)-law. The \(H\)-source has not been moved back to \(\Gamma\).

Formula (ST9) identifies the possible benefit of the whole-graph vacuum: it can activate the tested boundary edges at parameter \(\alpha\), even when the retained graph isolates the backbone vertices. It does not guarantee that the retained sourced component reaches one of those boundary neighbors. A constant activation parameter cannot replace the missing critical approach probability.

## 5. Original source-weight accounting

Keep the compact source profiles, independent endpoint sampling, finite free graph, and normalizers from the existing attempt. Set
\[
\rho_\Gamma^{bd}(\gamma)
=G_\Gamma(b,d)\mathbf P_\Gamma^{bd}(\text{backbone}=\gamma),
\qquad C=C_{13,\Gamma,R}C_{24,\Gamma,R}.
\]
The original endpoint-and-backbone probability weight is
\[
\omega(a,b,c,d,\gamma)
=C^{-1}\prod_{i=1}^4f_{i,R}(x_i)\,
          G_\Gamma(a,c)\rho_\Gamma^{bd}(\gamma).
\]
Summing (ST6) gives the exact identity
\[
\boxed{\begin{aligned}
\bar p_{\Gamma,R}&=\mathfrak d_{\Gamma,R}
  +\frac1C\sum_{a,b,c,d}\prod_i f_{i,R}(x_i)
       \sum_\gamma \rho_\Gamma^{bd}(\gamma)
                 G_{H_\gamma}(a,c)\widetilde p_\gamma,\\
\mathfrak d_{\Gamma,R}
&=\frac1C\sum_{a,b,c,d}\prod_i f_{i,R}(x_i)
       \sum_\gamma\rho_\Gamma^{bd}(\gamma)
          [G_\Gamma(a,c)-G_{H_\gamma}(a,c)].
\end{aligned}}
\tag{ST11}
\]
The total transferred mass is \(1-\mathfrak d_{\Gamma,R}\). Every omitted unit of original mass is present in the first term as certain joining. No extra normalization is permitted in the second term of (ST11).

The whole-graph probe has the original-prior average
\[
\bar u_{\Gamma,R}
=\frac1C\sum_{a,b,c,d}\prod_i f_{i,R}(x_i)
   \sum_{\substack{\lambda:a\to c\\\gamma:b\to d}}
    \rho_\Gamma^{ac}(\lambda)\rho_\Gamma^{bd}(\gamma)
                      Q_\Gamma(\lambda,\gamma).
\tag{BP6}
\]
Both backbone normalizers cancel against their corresponding original two-point source weights; neither path nor endpoint has been selected by success. Averaging (BP5) therefore gives
\[
\boxed{\quad
\bar p_{\Gamma,R}\ge
\frac{\bar u_{\Gamma,R}+\mathfrak d_{\Gamma,R}}{2}
\ge\frac{\bar u_{\Gamma,R}}{2}.
\quad}
\tag{BP7}
\]
For the inherited critical source geometry, a fixed positive lower bound on this actual whole-graph probe would now suffice for the original non-Gaussian certificate. The reduction itself is finite-volume and dimension-independent; it does not prove that critical lower bound.

For a probability-law comparison, it is legitimate to condition the complete original endpoint/backbone/total-current law on \(T\). Its endpoint/backbone weight is exactly
\[
\frac{\prod_i f_{i,R}(x_i)\,
       G_{H_\gamma}(a,c)\rho_\Gamma^{bd}(\gamma)}
     {C(1-\mathfrak d_{\Gamma,R})},
\]
and its conditional current law is (ST2). Its total variation distance from the complete original law equals \(\mathfrak d_{\Gamma,R}\le\bar p_{\Gamma,R}\). Thus a hypothetical sequence with vanishing original joining probability permits this source transfer at vanishing total variation cost, with the displayed change of record weights. The conditioned backbone and endpoint law must not subsequently be treated as the original independent source prior.

All statements precede the infinite-free limit. At fixed \(R\), the original \(\bar p_{\Gamma,R}\) converges by the spin-correlation switching identity. A lower certificate obtained from (ST11), for example by inserting (ST10), passes using its finite-exhaustion limsup. No limiting law of the entire backbone, deleted domain, or component \(K\) is assumed.

In particular,
\[
\bar p_R\ge\tfrac12\limsup_{\Gamma\uparrow\mathbb Z^3}
       (\bar u_{\Gamma,R}+\mathfrak d_{\Gamma,R}).
\tag{BP8}
\]
The inherited Wick-fraction lower bound then gives
\(\mathfrak B_R(\varphi)\ge (w_*/2)
\limsup_\Gamma\bar u_{\Gamma,R}\) along the same selected scales. No change of temperature, source ratio, variance normalization, or exterior is involved.

## 6. Why literal support restriction incurs a different cost

For comparison, conditioning a whole-graph sourced red current to have no occupied edge in \(D\) has probability
\[
\mathbf P_\Gamma^{ac}(n|_D=0)
=\frac{Z_H^{ac}}{Z_\Gamma^{ac}}
=\frac{Z_H^{\varnothing}}{Z_\Gamma^{\varnothing}}
  \frac{G_H(a,c)}{G_\Gamma(a,c)}.
\tag{ST12}
\]
Its conditional law is indeed \(\mathbf P_H^{ac}\), but (BD5) controls only the final two-point ratio. It gives no lower bound on the vacuum partition ratio.

A finite tree makes the distinction exact. Take disjoint source paths \(a\)--\(c\) and \(b\)--\(d\), connect them by an \(L\)-edge chain attached at the terminal \(d\), and let the blue path have \(m\) edges. The blue exploration stops at \(d\), so its explored set is just the blue path; the connecting chain remains in \(H\). Tree correlations give \(G_H(a,c)=G_\Gamma(a,c)\), while
\[
\frac{Z_H^{\varnothing}}{Z_\Gamma^{\varnothing}}
=(\operatorname{sech}\beta_c)^m.
\]
Both currents are even on each connecting-chain edge, independently, and the original full joining probability is exactly \((\tanh^2\beta_c)^L\). Thus the joining probability can be arbitrarily small while the two-point ratio is one and literal support restriction has arbitrarily small mass. In this same example (ST3) transfers the union law with no loss at all. The strengthened probe (BP1) also has joining probability exactly \(\alpha^L\), because a finite tree has empty sourceless native parity; omitting its retained completion layer would give only \(v^L\). This example diagnoses the normalization error and the benefit of preserving both completion layers; it is not a critical lattice counterexample.

## 7. Remaining critical input and relation to compression

There are now two legitimate next targets: the sum of the deletion and transferred boundary contributions in (ST7)--(ST11), or the whole-graph backbone/parity/completion probability in (BP6). A proof must show that one stays positive at the inherited critical scales. Neither a lower bound on a whole-space Green function nor the scalar fact \(G_H(a,c)\approx G_\Gamma(a,c)\) by itself supplies the missing critical approach or joining estimate. In particular, the single vacuum parity plus \(\alpha\)-completion in (BP1a) is not a double sourceless current. Its point-connection probability cannot be replaced by the square of the spin correlation using the double-current switching identity.

The [global marked compression theorem](global-marked-compression.md) controls a different physical error: it deletes designated native edges while retaining original completion. Its deletion eligibility uses the separate native parities, which are not determined by the total current preserved by (ST3). Therefore (ST8) does not automatically transport that theorem to the exchanged source assignment. Union observables, full source joining, and the corresponding marked terminal channel do transfer; a color-dependent compression would require its own coupled construction.

## Comparison with the earlier complete-component estimate

The [fixed-endpoint path-defect note, Eqs. (9)–(12)][FIXED], already implies the factor-two inequality. The last bound in (BP7) should be credited to that earlier comparison as well. Its avoidance proof also gives a stronger bound at the fixed-blue-backbone level. The derivation in (ST3) describes the full transferred total-current law, and (BP3)–(BP5) separately count the red paths using an explored edge.

Let \(S\) be the complete marked blue native component, including its internal parity record. It contains \(\gamma\). Independently sample the whole-domain red \(ac\)-sourced current plus a vacuum current. Write \(h(S)\) for the probability that their component of \(a\) hits \(S\). The full support of their union contains the red native backbone, the vacuum parity, and the independent completion of (BP1a) in the same coupling. Any relay component touching both the red backbone and \(\gamma\) then belongs to the augmented red source component and meets \(S\). Therefore \(u_\gamma\le h(S)\) on every such \(S\).

Put \(D_S=\Gamma\setminus V(S)\), \(r_S=G_{D_S}(a,c)/G_\Gamma(a,c)\), using zero if either red endpoint is removed. For \(r_S>0\), draw \(T\) as the component of \(a\) in the correctly normalized \(ac\)-sourced-plus-vacuum union on \(D_S\). Let \(m(S,T)\) count physical bonds between the two vertex sets and set
\[
v_\gamma=E\!\left[
 r_S E_{T\mid S}(1-\alpha)^{m(S,T)}\,\middle|\,\gamma
\right],
\qquad v_\gamma\le E[r_S\mid\gamma]\le r_\gamma .
\]
The integrand on \(r_S=0\) is zero. The final domain comparison holds because every edge of \(\bar\gamma\) touches \(S\).

For clarity, the older avoidance identities give \(1-h(S)=r_SE_T A^2\) and \(1-\rho(S)=r_SE_T AB\), where \(\rho(S)\) is physical conditional joining, \(A\) is the vacuum partition ratio defined in the cited note, and \(B^2=(1-\alpha)^{m(S,T)}\). The internal native record already wires \(S\), its exterior has the sourceless law on \(D_S\), and crossing blue counts are even. These identities therefore hold after revealing the internal parity that determines \(\gamma\). Both avoidances vanish on exceptional records with \(r_S=0\). Cauchy–Schwarz in the joint conditional measure of \(S,T\), retaining the weight \(r_S\), gives
\[
\boxed{\ (1-p_\gamma)^2
\le (1-E[h(S)\mid\gamma])v_\gamma
\le (1-u_\gamma)v_\gamma .\ }
\tag{BP9}
\]
In particular \(p_\gamma\ge1-\sqrt{r_\gamma(1-u_\gamma)}
\ge (u_\gamma+1-r_\gamma)/2\). Thus the older component calculation already pays the fixed factor and the scalar deletion correction. Formula (BP9) retains the crossing-bond factor and the conditional original weight of the larger native component. The exact total-current transfer, route-rank and sparse-intersection results in this attempt give additional information about the laws and the geometry inside this comparison.

[ARM]: https://arxiv.org/html/2510.23423v2
[FIXED]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md

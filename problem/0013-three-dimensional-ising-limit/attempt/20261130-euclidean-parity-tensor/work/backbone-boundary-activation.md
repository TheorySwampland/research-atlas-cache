# Boundary activation after backbone exposure

**Status.** A new finite-volume lower estimate. The true explored blue even counts give an exact boundary response. A first-contact argument then restores the whole outside vertex boundary at the constant cost \(\alpha=\tanh^2\beta_c\). Combining mixed-domain switching with Simon–Lieb produces a lower certificate whose mass and upper energy involve only whole-domain spin correlations. The random boundary energy, including its original source weight, remains to be bounded at criticality. No scale-uniform joining floor is claimed.

## 1. The actual conditional completion

Use the original finite free graph \(\Gamma\), sources \(ac\mid bd\), and actual blue backbone from [backbone-domain-transfer.md](backbone-domain-transfer.md). Assume \(\Gamma\) is connected and \(\beta=\beta_c>0\). Put
\[
U=V(\gamma),\qquad D=\bar\gamma,\qquad
F=D\setminus\gamma,\qquad H=\Gamma\setminus D.
\tag{BA1}
\]
Every edge of \(D\) touches \(U\). Edges of \(\gamma\) have both endpoints in \(U\), and their occupied support connects all of \(U\). A repeated backbone vertex causes no change to these statements.

Conditional on the backbone record, the normalized original law factors as
\[
\mathbf P_\Gamma^{ac}(dn_r)\,
\mathbf P_H^\varnothing(dn_0)\,
\prod_{e\in\gamma}\operatorname{Poi}_{\rm odd}(\beta)(dn_e)\,
\prod_{e\in F}\operatorname{Poi}_{\rm even}(\beta)(dn_e),
\tag{BA2}
\]
where \(n_0=n_b|_H\), and the last two factors are the actual remaining blue counts. Here
\[
\operatorname{Poi}_{\rm even}(\beta)(2k)
=\frac{\beta^{2k}}{(2k)!\cosh\beta},\qquad
\operatorname{Poi}_{\rm odd}(\beta)(2k+1)
=\frac{\beta^{2k+1}}{(2k+1)!\sinh\beta}.
\]
The exploration record fixes every tested parity. Factoring the current weight therefore gives (BA2); the odd trail has boundary \(bd\), leaving empty source boundary in \(H\). The imported backbone fact is [Definition 5.6 and Lemma 5.7][ARM]. All completion claims below follow from this displayed factorization.

Write
\[
v=1-\operatorname{sech}\beta,\qquad
\alpha=1-(1-v)^2=\tanh^2\beta.
\tag{BA3}
\]
The blue support on \(F\) is independent Bernoulli with parameter \(v\). It has parameter \(v\), even though the union of two independently completed even counts has parameter \(\alpha\).

Let \(C\) be the \(a\)-component of the support of \(n_r+n_0\) on all of \(\Gamma\), extending \(n_0\) by zero outside \(H\). In particular, the red edges in \(D\) are retained, and \(C\) contains \(c\). On \(C\cap U=\varnothing\), let \(N_F(C,U)\) count physical edges of \(F\) between \(C\) and \(U\). The exact full joining probability is
\[
\boxed{
p_\gamma=
\mathbf E_{\Gamma,H}^{ac,\varnothing}
\left[1-\mathbf1_{\{C\cap U=\varnothing\}}
             (1-v)^{N_F(C,U)}\right].
}
\tag{BA4}
\]
Indeed, if \(C\) misses \(U\), the first newly occupied \(F\)-edge leaving \(C\) already lands in \(U\), because every such edge touches \(U\). If all these edges are closed, no path from \(C\) can reach any new component. If one is open, it reaches the connected actual blue backbone. This proves both directions of (BA4), without a relay approximation.

## 2. A directly computable explored-edge certificate

For \(y\notin U\), set
\[
k_y=|\{e\in F:e=\{y,u\},\ u\in U\}|,
\qquad w_y=1-(1-v)^{k_y}.
\]
On \(U\), set \(w_y=1\). Let \(T=U\cup\{y\notin U:k_y>0\}\), and let \(C_H\) be the \(a\)-component of \((n_r+n_0)|_H\). For distinct \(y\notin U\), the sets of \(F\)-edges used in \(k_y\) are disjoint. Thus their activation indicators \(\psi_y\) are independent Bernoulli variables with parameters \(w_y\), independent of \((n_r,n_0)\); on \(U\), \(\psi_y=1\).

Consequently the following physical event has exactly the displayed probability and implies joining:
\[
q_{\partial,\gamma}
=\mathbf P(\exists y\in C_H\cap T:\psi_y=1)
=\mathbf E\left[1-\prod_{y\in C_H\cap T}(1-w_y)\right]
\le p_\gamma.
\tag{BA5}
\]
It includes the previous direct attachment event to \(U\), and also reaches an explored-even edge from its outside endpoint when the backbone endpoint is isolated in \(H\).

For every vertex \(y\), the mixed-domain switching identity gives
\[
E_y=\{a\leftrightarrow y\text{ in }(n_r+n_0)|_H\},\qquad
m_y=\mathbf P(E_y)
=\frac{G_H(a,y)G_\Gamma(y,c)}{G_\Gamma(a,c)}.
\tag{BA6}
\]
This includes \(m_a=1\) and \(m_c=G_H(a,c)/G_\Gamma(a,c)\). For distinct \(y,z\), define
\[
K_H(y,z)=\min\left\{m_y,m_z,
\frac{G_H(y,z)\langle\sigma_a\sigma_c\sigma_y\sigma_z\rangle_\Gamma}
     {G_\Gamma(a,c)}\right\},\qquad K_H(y,y)=m_y.
\tag{BA7}
\]
It bounds \(\mathbf P(E_y\cap E_z)\). The proof in BD6 also covers a target equal to \(a\) or \(c\): source sets are combined by symmetric difference, and repeated spins in the four-spin product cancel. For example, when \(y=a\), switching gives exactly \(\mathbf P(E_a\cap E_z)=m_z\). No distinctness from the original sources is needed with this convention.

For any nonnegative backbone-measurable weights \(\lambda_y\), (BA5) therefore yields
\[
p_\gamma\ge
\frac{(\sum_{y\in T}\lambda_y w_y m_y)^2}
{\displaystyle
 \sum_{y\in T}\lambda_y^2 w_y m_y+
 \sum_{y\ne z\in T}\lambda_y\lambda_z w_yw_z K_H(y,z)}.
\tag{BA8}
\]
This is Cauchy–Schwarz for \(\sum_y\lambda_y\psi_y\mathbf1_{E_y}\). The diagonal contains \(w_y\), not \(w_y^2\). A zero numerator gives the zero certificate.

## 3. Restoring the entire boundary at one constant cost

There is a stronger way to use completion. Let
\[
S=\Gamma[V\setminus U],\qquad
B=\{y\in V\setminus U:\exists u\in U,\ \{y,u\}\in E(\Gamma)\}.
\tag{BA9}
\]
All edges of \(S\) belong to \(H\). Assume \(a,c\notin U\); otherwise \(p_\gamma=1\). Define
\[
T_B=\{C_H\cap B\ne\varnothing\}.
\]
The event \(T_B\) is exactly the event that the \(a\)-component formed using only \(S\)-edges hits \(B\). A path in \(H\) that reaches \(B\) after visiting \(U\) must already have visited another vertex of \(B\) before its first entrance to \(U\). This equivalence is needed for the completion independence.

Condition on both original native parities and all original counts on \(S\). On \(T_B\), select a reached \(y\in B\) by a fixed deterministic rule and select one fixed edge \(e=\{y,u\}\), \(u\in U\). Neither selection uses completion counts on edges crossing from \(S\) to \(U\). If either native parity on \(e\) is odd, \(e\) is occupied. If both are even, the two original even counts open their union with probability \(\alpha\), independently of the conditioning. An occupied selected edge joins the reached component to \(\gamma\). Thus
\[
\boxed{p_\gamma\ge\alpha\,
\mathbf P_{\Gamma,H}^{ac,\varnothing}(T_B).}
\tag{BA10}
\]
This uses one selected edge. It does not assert independence of the several events \(E_y\), nor independent boundary selectors after conditioning on the entire \(H\)-sum. It covers both explored and unexamined boundary edges and pays both actual even counts exactly once.

For \(Z=\sum_{y\in B}\lambda_y\mathbf1_{E_y}\), define
\[
M_H(\lambda)=\sum_{y\in B}\lambda_y m_y,\qquad
\mathcal E_H(\lambda)=\sum_{y,z\in B}\lambda_y\lambda_zK_H(y,z).
\]
Since \(Z>0\) implies \(T_B\),
\[
p_\gamma\ge\alpha\,
\frac{M_H(\lambda)^2}{\mathcal E_H(\lambda)}.
\tag{BA11}
\]
In contrast to (BA8), the constant is outside the ratio. This follows from the selected first-contact edge, rather than independent activation of every moment witness.

## 4. Simon–Lieb removes the deleted-domain lower mass

Fix any \(x\in U\). The relevant Simon–Lieb inequality is
\[
G_\Gamma(a,x)
\le\sum_{y\in B}G_S(a,y)G_\Gamma(y,x)
\le\sum_{y\in B}G_H(a,y)G_\Gamma(y,x).
\tag{BA12}
\]
For completeness, its first inequality follows from the same mixed-domain switching already used in (BA6). In a source-\(ax\) current on \(\Gamma\), the initial segment of an odd source path before leaving \(S\) reaches some \(y\in B\). Add a sourceless current on \(S\) solely in this proof of the spin inequality, take a union bound over \(y\), and apply the switching identity with domains \(\Gamma,S\). Multiplication by \(G_\Gamma(a,x)\) gives the first inequality. Griffiths monotonicity gives the second since \(S\subset H\). This proof is an auxiliary correlation calculation; the joining experiment remains the original two currents.

Choose normalized weights
\[
\theta_y^{(x)}=
\frac{G_\Gamma(a,c)G_\Gamma(y,x)}
{G_\Gamma(a,x)G_\Gamma(y,c)},\qquad y\in B.
\tag{BA13}
\]
The denominators are positive in the connected finite graph. Then (BA6) and (BA12) give the actual lower estimate
\[
\boxed{M_H(\theta^{(x)})\ge1.}
\tag{BA14}
\]
Thus no pointwise lower comparison \(G_H(a,y)\gtrsim G_\Gamma(a,y)\) is required.

Define the whole-domain upper kernel
\[
\begin{split}
\widehat m_y&=\frac{G_\Gamma(a,y)G_\Gamma(y,c)}{G_\Gamma(a,c)},\\
\widehat K_\Gamma^{ac}(y,y)&=\widehat m_y,\\
\widehat K_\Gamma^{ac}(y,z)&=
\min\left\{\widehat m_y,\widehat m_z,
\frac{G_\Gamma(y,z)\langle\sigma_a\sigma_c\sigma_y\sigma_z\rangle_\Gamma}
     {G_\Gamma(a,c)}\right\}\quad(y\ne z),\\
\mathscr E_\gamma^{(x)}&=
\sum_{y,z\in B}\theta_y^{(x)}\theta_z^{(x)}
\widehat K_\Gamma^{ac}(y,z).
\end{split}
\tag{BA15}
\]
Griffiths' inequality \(G_\Gamma(y,c)\ge G_\Gamma(y,x)G_\Gamma(x,c)\) also pays a uniform bound for these weights:
\[
\theta_y^{(x)}\le
\frac{G_\Gamma(a,c)}{G_\Gamma(a,x)G_\Gamma(x,c)}.
\tag{BA15a}
\]
For the fixed choice \(x=b\), this bound is independent of the distance of \(y\) and stays finite in the fixed-\(R\) exhaustion. Its dependence on \(R\) remains part of the estimate.

Domain monotonicity is used only in the upper direction, giving \(K_H\le\widehat K_\Gamma^{ac}\). Equations (BA11)–(BA15) prove
\[
\boxed{
p_\gamma\ge\frac{\alpha}{\mathscr E_\gamma^{(x)}},
\qquad \mathscr E_\gamma^{(x)}\ge1.
}
\tag{BA16}
\]
All entries in this certificate are whole-domain correlations and the actual geometric set \(B\). The four-spin factor can be bounded by the Lebowitz sum. Its neutral term is retained:
\[
\widehat K_\Gamma^{ac}(y,z)
\le G_\Gamma(y,z)^2+
\frac{G_\Gamma(y,z)}{G_\Gamma(a,c)}
\bigl[G_\Gamma(a,y)G_\Gamma(c,z)
     +G_\Gamma(a,z)G_\Gamma(c,y)\bigr]
\quad(y\ne z).
\tag{BA17}
\]
For a simpler bound, \(Z\le(\sum_B\theta_y)\mathbf1_{T_B}\) gives
\[
p_\gamma\ge\frac{\alpha}{\sum_{y\in B}\theta_y^{(x)}}.
\tag{BA18}
\]
The full finite-graph boundary is paid in either denominator. Restricting the sum to an arbitrarily chosen source-free window would invalidate the mass bound (BA14).

## 5. Adding the deletion gain without double counting

The exact source transfer in [backbone-source-transfer.md](backbone-source-transfer.md) makes a stronger combination possible. Set
\[
A=\{a\leftrightarrow c\text{ inside }H\},\qquad
r=\frac{G_H(a,c)}{G_\Gamma(a,c)},\qquad q=1-r.
\]
On \(A^c\), an odd red source path must use an explored edge. Its portion before the first entrance into \(U\) reaches \(B\), so \(A^c\subset T_B\). Switching transfers the conditional sum law on \(A\) to
\[
\mu=\mathbf P_H^{ac}\otimes\mathbf P_\Gamma^\varnothing,
\]
with the same independent original explored blue counts retained. Hence
\[
p_\gamma=q+r\widetilde p_\gamma,\qquad
\mathbf P_{\Gamma,H}^{ac,\varnothing}(T_B)
=q+r\mathbf P_\mu(T_B).
\tag{BA19}
\]
If \(r=0\), the terms multiplied by \(r\) are read as zero and joining is certain.

The first-contact proof of (BA10) also holds for \(\mu\). For a selected boundary edge in \(H\), its two counts belong to the transferred currents. For a selected edge in \(F\), its two counts belong to the whole-domain vacuum and the retained original blue explored completion. Conditional on their native parities, an odd count forces opening and two even counts open with probability \(\alpha\). Thus \(\widetilde p_\gamma\ge\alpha\mathbf P_\mu(T_B)\), and
\[
\boxed{
p_\gamma\ge(1-\alpha)q+
\alpha\mathbf P_{\Gamma,H}^{ac,\varnothing}(T_B)
\ge (1-\alpha)q+\frac{\alpha}{\mathscr E_\gamma^{(x)}}.
}
\tag{BA20}
\]
This identity-based combination pays the overlap. The unconditional sum \(q+\alpha\mathbf P(T_B)\) is not justified. Taking the maximum of (BA20), \(q\), and the earlier certificates is always valid.

## 6. Original source averaging

Let \(\nu_{\Gamma,R}\) retain the original endpoint prior
\[
\pi_{\Gamma,R}(a,b,c,d)=
\frac{\prod_i f_{i,R}(x_i)G_\Gamma(a,c)G_\Gamma(b,d)}
     {C_{13,\Gamma,R}C_{24,\Gamma,R}}
\]
and the actual conditional blue backbone law. The anchor can be spread over the actual backbone before source averaging. For any probability vector \(\kappa\) on \(U\), set
\[
\begin{split}
\theta_y(\kappa)&=\sum_{x\in U}\kappa_x\theta_y^{(x)},\\
A_\gamma(x,x')&=\sum_{y,z\in B}
\theta_y^{(x)}\theta_z^{(x')}
\widehat K_\Gamma^{ac}(y,z),\\
\mathscr E_\gamma(\kappa)&=
\kappa^{\mathsf T}A_\gamma\kappa.
\end{split}
\tag{BA20a}
\]
Linearity and (BA14) give \(M_H(\theta(\kappa))\ge\sum_x\kappa_x=1\). Therefore the same second-moment proof gives \(\mathscr E_\gamma(\kappa)\ge1\) and (BA20) with this energy. Any chosen backbone-measurable \(\kappa\) supplies a valid certificate.

More effectively, define
\[
\mathscr E_\gamma^*
=\min_{\kappa\in\operatorname{Prob}(U)}
\kappa^{\mathsf T}A_\gamma\kappa,
\qquad
1\le\mathscr E_\gamma^*
\le\min_{x\in U}\mathscr E_\gamma^{(x)}.
\tag{BA20b}
\]
The minimum exists by continuity on the finite-dimensional compact simplex. A fixed deterministic minimizing selection depends only on the endpoint-and-backbone record. No positive-semidefiniteness or convexity of the entrywise upper kernel is assumed; only its upper moment bound for nonnegative weights is used. The simplex includes the single-anchor choices, including \(x=b\), and additionally allows anchor mass to be spread across \(U\).

On records where \(\{a,c\}\cap U\ne\varnothing\), set \(\mathscr E_\gamma=1\) and \(q_\gamma=1\). On other records use \(\mathscr E_\gamma=\mathscr E_\gamma^*\) and \(q_\gamma=1-G_H(a,c)/G_\Gamma(a,c)\). The original endpoint-and-backbone measure is unchanged. Then
\[
\boxed{
\bar p_{\Gamma,R}\ge
(1-\alpha)E_{\nu_{\Gamma,R}}q_\gamma+
\alpha E_{\nu_{\Gamma,R}}\frac1{\mathscr E_\gamma}
\ge(1-\alpha)E_{\nu_{\Gamma,R}}q_\gamma+
\frac{\alpha}{E_{\nu_{\Gamma,R}}\mathscr E_\gamma}.
}
\tag{BA21}
\]
The last step is Jensen; it is weaker when a rare long backbone dominates the mean energy. Directly controlling the reciprocal-energy expectation is sufficient and avoids requiring a finite mean in the exhaustion limit.

Writing \(\rho_\Gamma^{bd}(\gamma)=G_\Gamma(b,d)\mathbf P_\Gamma^{bd}(\gamma)\), the energy that must be paid is explicitly
\[
E_{\nu_{\Gamma,R}}\mathscr E_\gamma
=\frac{\displaystyle
\sum_{a,b,c,d}\prod_i f_{i,R}(x_i)G_\Gamma(a,c)
\sum_{\gamma:b\to d}\rho_\Gamma^{bd}(\gamma)
\mathscr E_\gamma}
{C_{13,\Gamma,R}C_{24,\Gamma,R}}.
\tag{BA22}
\]
No backbone, endpoint, or favorable-event normalizer has been canceled without its numerator. To use a family \(\mathcal F_R\) of controlled backbones, one must instead retain, for example,
\(\alpha E_\nu[\mathbf1_{\mathcal F_R}/\mathscr E_\gamma]\).
In particular, for \(K\ge1\), the exact paid implication is
\[
E_\nu[\mathscr E_\gamma^{-1}]
\ge\frac{\nu(\mathscr E_\gamma\le K)}{K}.
\tag{BA22a}
\]
A bounded-energy quantile with positive original mass suffices; no bound on the mean energy is necessary.

At fixed \(R\), take the prescribed free-volume exhaustion. If \(Q_{\Gamma,R}\) denotes the right side of the first inequality in (BA21), then
\[
\bar p_R\ge\limsup_{\Gamma\uparrow\mathbb Z^3}Q_{\Gamma,R}.
\tag{BA23}
\]
This requires no assertion that the entire backbone record converges. The already-paid source-to-Wick and marked-deficit conversions apply to this lower certificate as in BD15.

## 7. Strict improvement and its exact cost

Consider a finite tree with disjoint red and blue source paths. Join a vertex \(y_0\) of the red source path to an internal vertex \(u\) of the blue source path by a chain of \(L\ge1\) edges. Order the blue exploration so that the last chain edge, incident to \(u\), is tested before the outgoing odd backbone edge. That last edge is blue-even and belongs to \(F\); the other chain edges belong to \(H\). The blue backbone is deterministic.

Deleting the last chain edge disconnects the red path from every vertex of \(U\). Therefore
\[
G_H(a,x)=0\quad(x\in U),\qquad
G_H(a,c)=G_\Gamma(a,c).
\]
Both the previous direct-backbone attachment mass and the deletion-gap certificate vanish. Nevertheless, \(B\) has one vertex \(y\), the penultimate chain vertex, and
\[
\mathbf P(T_B)=\tanh^{2(L-1)}\beta,
\qquad
p_\gamma=\tanh^{2L}\beta.
\tag{BA24}
\]
Each chain edge is even in both original currents and has independent union opening probability \(\alpha\). Hence the first-contact estimate (BA10) is exact. The explored-blue-only certificate (BA5) gives \(v\tanh^{2(L-1)}\beta\), while (BA4) recovers the exact full probability by also keeping the original red count on the final edge.

For \(x=u\), the whole-domain energy in (BA15) is exactly
\[
\mathscr E_\gamma^{(u)}=\tanh^{-2(L-1)}\beta.
\tag{BA25}
\]
Thus (BA16) also recovers (BA24). For \(L=1\), its energy is one and the new certificate is \(\alpha>0\), while both earlier certificates are zero. For growing \(L\), the exact energy pays the full exponential loss. This is a finite-graph validation, not a claim that these tree records have fixed mass in the critical cubic lattice.

## 8. The remaining critical estimate

The previous domain obstruction has been narrowed: the lower mass is now at least one by (BA14), using only a whole-domain correlation inequality and true boundary activation. The cost appears in the explicit random boundary energy (BA15), or its reciprocal average in (BA21).

The current SQ bounds control whole-domain correlation sums in a fixed source-free window. They do not, by themselves, bound (BA22): \(B\) is the entire actual backbone boundary and can leave that window. The uniform weight bound (BA15a) prevents a separate divergence from the distance of \(y\) when \(x=b\), but its endpoint factor can grow with \(R\) and it does not control the size or correlation energy of \(B\). A cutoff would need a paid estimate on the omitted Simon–Lieb mass or an original-law positive-mass family of retained backbones. The neutral term in (BA17) and the diagonal contribution remain present even on such a family.

A sufficient next target is now quantitative: prove, at fixed \(R\) after exhaustion and on the retained SQ sequence, a positive lower bound for
\[
E_{\nu_{\Gamma,R}}[\mathscr E_\gamma^{-1}],
\]
or a bounded energy on a family whose original endpoint-and-backbone mass stays positive. The finite boundary theorem does not establish either estimate. It supplies a whole-domain mass/energy route and a nontrivial exact improvement over isolated-backbone and deletion-gap certificates.

[ARM]: https://arxiv.org/html/2510.23423v2

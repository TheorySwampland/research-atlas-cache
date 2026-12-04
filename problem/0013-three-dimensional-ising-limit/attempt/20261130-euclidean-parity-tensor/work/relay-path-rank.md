# A local cycle-rank estimate for the backbone relay

The whole-domain relay can be obtained by retaining one color of a double sourceless current. Conditional on the occupied support and the parity of the total current, the remaining random color is uniform on a binary cycle space. Contracting all edges known to survive makes the cost of retaining any particular route equal to a rank on that route. This gives a first-moment lower estimate under two currents with the same pair of sources. The upper second moment uses ordinary two- and four-spin functions.

## Conditional law after dropping one parity

Use the finite free graph \(\Gamma\), \(t=\tanh\beta_c\), \(\alpha=t^2\), and the original endpoint and independent backbone record \(\nu_{\Gamma,R}\) of [RC1–RC3](backbone-relay-cycle-cost.md). Independently of the record, take two native sourceless parities \(\eta_1,\eta_2\) with weight \(t^{|\eta|}/\mathcal Z_\Gamma(t)\) and independent bits \(\zeta\sim\operatorname{Ber}(\alpha)^{\otimes E}\). Set
\[
 \omega=\eta_1\cup\eta_2\cup\zeta,\quad
 \xi=\eta_1\mathbin\triangle\eta_2,\quad
 \omega'=\eta_1\cup\zeta .
 \tag{PR1}
\]
The marginals of \(\omega,\omega'\) are the traced double current \(\mathsf D\) and the relay \(\mathsf Q\), respectively. In the integer-current representation the pair \((\omega,\xi)\) has the law of the support and odd-edge set of the total current. This follows by conditioning on the two native parities. On edges even in both colors the actual union of their even-count completions opens with probability \(\alpha\), independently. Bits on natively occupied edges can be filled independently because they do not affect the full support.

For fixed \((\omega,\xi)\), let \(Z(\omega)\) denote the binary cycle space of the spanning occupied graph. Then \(\eta_1\) is uniform on \(Z(\omega)\), and \(\eta_2=\eta_1\triangle\xi\). To verify this, integrate the completion in the joint weight. On an edge of \(\xi\) exactly one native parity uses the edge and its factor is \(t\). On an edge of \(\omega\setminus\xi\) the two parities both use the edge or both omit it. In the first case the factor is \(t^2\). In the second the edge must open by completion, which also gives \(t^2\). Closed edges give \(1-\alpha\). These factors are constant over all \(\eta_1\in Z(\omega)\). On \(\xi\) every edge is occupied irrespective of completion, so its completion bits remain independent Bernoulli-\(\alpha\), independent also of this uniform parity.

Every edge in \(\omega\setminus\xi\) survives in \(\omega'\). Reveal the completion bits on \(\xi\), let \(B\) be their open edges, and define
\[
 C=(\omega\setminus\xi)\cup B,\qquad T=\xi\setminus B .
 \tag{PR2}
\]
Contract the connected components of \((V,C)\) and retain the residual physical edges \(T\), with their multiplicities, as a multigraph \(K\). Loops can be retained and have degree two at their vertex. All remaining terminal connectivity of \(\omega'\) is exactly that of a uniform element of \(Z(K)\), after applying the same contraction to its terminals.

Indeed, restriction to \(T\) maps \(Z(\omega)\) onto \(Z(K)\). Given an even pattern on \(K\), its lifts on \(T\) leave an even number of unmatched vertices in each component of \(C\). Pair those vertices using paths inside the component and sum the paths modulo two. The lifted pattern is thereby completed to an element of \(Z(\omega)\). Surjectivity and linearity give a uniform image. Also the all-ones vector on \(T\) belongs to \(Z(K)\), being the image of \(\xi\in Z(\omega)\). Thus \(K\) is Eulerian. The only physical contractions used here are edges already known to belong to \(\omega'\). Wiring distinct ports of a backbone is allowed for the final marked connectivity readout. Performing that wiring in the parity space can change its dimension.

## Paying only the cycles traced by a route

For any edge set \(P\subseteq E(K)\) write
\[
 d_K(P)=\operatorname{rank}\bigl(Z(K)\longrightarrow\mathbb F_2^P\bigr)
 = |P|+k(K)-k(K\setminus P),
 \tag{PR3}
\]
where \(k\) counts all connected components including isolated vertices. The expression follows by subtracting the cycle rank of \(K\setminus P\) from that of \(K\). The feasible all-ones trace implies
\[
 \mathbf P(P\text{ entirely retained}\mid\omega,\xi,B)=2^{-d_K(P)} .
 \tag{PR4}
\]
For a double-current connected pair \(x,y\), let \(d_*(x,y)\) minimize (PR3) over paths between their contracted vertices. Use the empty route with rank zero if they coincide. A choice optimizing the rank occurs after the contractions and before revealing the remaining parity. This gives a conditional success probability at least \(2^{-d_*}\), including routes that use the complete exterior.

The same estimate applies directly to any pair of vertices chosen on the two original connected backbones. In the joint \(\nu,\mathsf D\) experiment, let \(E\) denote the event that at least one double-current component meets both, and on \(E\) let \(d_*(\lambda,\gamma)\) be the smallest route rank over all such pairs. For any integer \(s\ge0\), the transfer in [BP7](backbone-source-transfer.md) now gives
\[
 \boxed{\quad
 \bar p_{\Gamma,R}\ \ge\ \frac{\mathfrak d_{\Gamma,R}}2+
 \frac12 E_{\nu,\mathsf D,B}[\mathbf1_E\,2^{-d_*(\lambda,\gamma)}]
 \ \ge\ \frac{\mathfrak d_{\Gamma,R}}2+
 2^{-s-1}\mathbf P_{\nu,\mathsf D,B}(E,\ d_*(\lambda,\gamma)\le s).
 \quad}
 \tag{PR5}
\]
Here \(\mathsf D\) in joint expectations includes its total parity \(\xi\) and \(B\) is sampled as in (PR2). The favorable mass is an unconditional mass under the displayed law. Remote independent components cancel from (PR3) without assigning them a small total cycle rank. Long connected portions of degree two transmit the same parity bit. On a single residual cycle even an arbitrarily long proper arc costs only one bit.

There is a complementary option when many routes are available. For two distinct contracted vertices in the same component of \(K\), any separating closed edge cut contains an inclusion-minimal separating cut \(F\). Its two shores in that component are connected, so (PR3) gives \(d_K(F)=|F|-1\). The zero trace is feasible. Under the uniform parity its probability is \(2^{1-|F|}\). Consequently another conditional lower bound for this particular pair is
\[
 \left(1-\sum_{F\ {\rm minimal\ separating\ cut}} 2^{1-|F|}\right)_+ .
 \tag{PR6}
\]
The sum is over distinct cuts of the residual component. This uses only a union bound and can be combined by maximum with (PR4). With two vertices joined by \(2m\) parallel edges, (PR6) is exact and gives \(1-2^{1-2m}\). All vertices used for a single-pair calculation in (PR6) are contracted by certain physical edges as in (PR2).

## A first moment under two currents with the same sources

Let \(A_{xy}=\{x\}\triangle\{y\}\), and \(G_\Gamma(A)=\langle\prod_{v\in A}\sigma_v\rangle_{\Gamma,\beta_c}\). For fixed \(x,y\) write \(g_{xy}=G_\Gamma(A_{xy})\). In the following expectation first draw two independent integer currents on \(\Gamma\), both with sources \(A_{xy}\), and let \(\omega,\xi\) be the support and odd-edge set of their sum. Draw fresh completion on \(\xi\) as in (PR2). Set
\[
 h_{xy}=g_{xy}^{\,2}
 E_\Gamma^{A_{xy},A_{xy}} E_B[\,2^{-d_*(x,y)}\,].
 \tag{PR7}
\]
Then
\[
 \mathsf Q(x\leftrightarrow y)\ \ge\ h_{xy}.
 \tag{PR8}
\]
To see this, the switching lemma at fixed total current identifies the double-sourceless law on \(x\leftrightarrow y\), with its mass included, with \(g_{xy}^2\) times the total-current law of the two \(A_{xy}\)-sourced currents. The observed \((\omega,\xi)\) are both functions of the total, including when a total on an edge is positive and even. After this switch one must still draw the independent bits on \(\xi\) and apply (PR4). Coloring the new sourced constituents as if their individual parities were the old vacuum parities would not implement the conditional law. For \(x=y\) the formulas give \(h_{xx}=1\).

Index any family of candidate pairs \(i=(x_i,y_i)\) with \(x_i\in V(\lambda)\), \(y_i\in V(\gamma)\), and choose nonnegative finite weights \(a_i\) using only the original endpoint and backbone record. Put \(A_i=A_{x_i y_i}\), \(g_i=G_\Gamma(A_i)\). A two-site upper kernel is
\[
 K_{ij}=\min\{g_i^2,\ g_j^2,\ G_\Gamma(A_i\triangle A_j)^2\}.
 \tag{PR9}
\]
In the forward coupling \(\omega'\subseteq\omega\), so the joint success probabilities under \(\mathsf Q\) are bounded by those under \(\mathsf D\). Write \(E_i=\{x_i\leftrightarrow y_i\}\). On \(E_i\cap E_j\), each occupied component contains an even number of sites of \(A_i\triangle A_j\). At fixed total, toggle both source assignments by \(A_i\triangle A_j\). Every such total is feasible in the new source allocation and has the same number of colorings as before. Comparing normalizers bounds \(\mathsf D(E_i\cap E_j)\) by \(G_\Gamma(A_i\triangle A_j)^2\). The other two upper bounds are single-pair switching. This argument covers coincident and repeated source sites by symmetric difference. On the diagonal \(K_{ii}=g_i^2\).

Apply Cauchy–Schwarz to \(\sum_i a_i\mathbf1_{E_i}\) under \(\mathsf Q\), jointly with the record. Equations (PR7)–(PR9) and the original transfer give
\[
 \boxed{\quad
 \bar p_{\Gamma,R}\ge\frac{\mathfrak d_{\Gamma,R}}2+
 \frac12\,
 \frac{(E_\nu\sum_i a_i h_i)^2}
      {E_\nu\sum_{i,j}a_i a_j K_{ij}} .
 \quad}
 \tag{PR10}
\]
Use zero for the ratio when the denominator vanishes. The first moment retains the local rank survival. The entire upper denominator is given by original whole-graph spin correlations. All averages in (PR5) and (PR10) retain the original normalized record weights
\[
 \nu(a,b,c,d,\lambda,\gamma)=
 \frac{\prod_i f_{i,R}(x_i)\rho_\Gamma^{ac}(\lambda)\rho_\Gamma^{bd}(\gamma)}
 {C_{13,\Gamma,R}C_{24,\Gamma,R}}.
 \tag{PR11}
\]
Equivalently one may apply the moment bound at fixed record and average its ratio with (PR11). Either choice passes by a limsup of the finite-volume right hand side in the prescribed free exhaustion at fixed \(R\). This uses convergence of the original joining probability through its spin correlations.

## An exact test of the local cost

Consider the [chain of \(N\) articulation squares](backbone-relay-cycle-cost.md), with poles at opposite corners of each square. At one block, under the double-sourceless law the probability that \(\xi\) is the full square is \(2t^4/(1+t^4)^2\). This guarantees pole connection in \(\omega\). The total double-current pole connection probability is \(4t^4/(1+t^4)^2\), so conditional on successful connection the full-square parity has probability \(1/2\).

On this full-parity branch the extra bits on \(\xi\) provide an entire two-edge pole-to-pole arc with probability \(1-(1-t^4)^2\). Otherwise the residual cycle has distinct poles, and their uniform-even connection probability is exactly \(1/2\). When \(\xi\) is empty on a successful block, the whole route is certainly retained. Blocks are independent given terminal double-current connection, since the event requires every independent block to connect. Their cycle spaces form a direct sum, including after physical contractions. Therefore the minimum rank in (PR7) has the exact switched law
\[
 d_*(x_0,x_N)\ \sim\
 \operatorname{Bin}\left(N,\frac{(1-t^4)^2}{2}\right).
 \tag{PR12}
\]
In this family the route lower bound exhausts the full retained connection probability. In particular
\[
 \frac{\mathsf Q(x_0\leftrightarrow x_N)}{G_\Gamma(x_0,x_N)^2}
 =E[2^{-d_*}]
 =\left(1-\frac{(1-t^4)^2}{4}\right)^N .
 \tag{PR13}
\]
Thus rank control still needs the actual favorable mass. The square-chain computation exhibits an accumulating price even with only two external ports. Critical three-dimensional non-Gaussianity would follow if the probability in (PR5) stays positive for some fixed \(s\) along the prescribed scales, or if the spin-moment ratio in (PR10) stays positive there. Neither critical estimate is established by (PR1)–(PR13).

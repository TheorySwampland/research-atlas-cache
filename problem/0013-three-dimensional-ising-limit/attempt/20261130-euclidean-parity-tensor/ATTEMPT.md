# Attempt: Euclidean parity tensor

**Target.** The non-Gaussian component of problem 0013 for the zero-field nearest-neighbor critical Ising model on \(\mathbb Z^3\). The full scaling-limit, OS, and conformal clauses remain outside the result of this attempt.

**Route.** Use normalized source partition kernels with an explicit marked Shannon deficit. Preserve the original source-pair relations and the actual native/completion laws. Reveal a native backbone, transfer the existing source assignments by switching, and pay the cost of returning to whole-domain backbone laws.

**Status.** Open. On the square-marginal branch, fix four lattice sources at pairwise distances comparable to \(R\), and a target cube of radius \(1\le s\le cR\) at comparable distance from every source. In the original two independent sourced currents, with any predetermined backbone orders, the probability that both native backbones traverse a common bond in that cube is \(s^3 R^{-3+o(1)}\). It is \(R^{-3+o(1)}\) for one prescribed bond. This holds at every sufficiently large radius, in any target direction. The ordinary fixed-endpoint negative four-spin cumulant has exponent \(-3\) in this geometry. [Native four-source meeting (X3)–(X5)](work/remote-native-meeting.md#four-deterministic-sources-and-an-arbitrary-target-direction).

**Conclusion.** The lower bound comes from a thermal derivative in a single physical source current. For a prescribed bond at \(x\), its traversal probability matches \(G(a,x)G(v,x)/G(a,v)\) to a subpower of the nearer source distance. Consequently a bridge whose endpoints are \(t=R^{\alpha+o(1)}\) apart, \(0\le\alpha<1\), reaches radius \(R\) and returns to its other endpoint with probability \((t/R)^{3/2}R^{o(1)}\). A separate finite-graph identity bounds the chance that two marked bonds lie on the same matched loop of a single vacuum current from below by their bond-energy covariance times a fixed coupling factor. Such a loop can attach to the two native backbones in distinct macroscopic cubes with probability at least \(R^{-o(1)}\) in the comparison law; the source-switching argument states what survives in the original pair. At macroscopic separations the normalized fourth-cumulant lower bound still allows decay to zero. A positive scale-independent Binder lower bound remains open. [Thermal derivative and pointwise bounds (A2), (A10)–(A14)](work/energy-native-excursion.md) · [Vacuum loop identity (V1)](work/paired-vacuum-loop.md) · [Two-window transfer (Y1)–(Y5)](work/macroscopic-loop-relay.md).

For a return along a path with a *distant* terminal, the exact finite pairing tensor isolates the long strands at the starting source and the remaining continuation weight. A separate two-switch estimate gives a quantitative tradeoff between a native excursion and near-side joining of two crossing currents. [Source return (SR1)–(SR8)](work/source-rooted-return.md) · [Switching bound (W1)–(W4)](work/return-switching.md).

## Earlier interlaced order estimate

**Earlier status.** Open. The interlaced visit order can now be produced on two original critical source currents. In a fixed source-free slab, let \(p_g\) be the probability of an approach within \(g\) in its interior. With independent local bond priorities for the native backbones, the probability of four common sites at pairwise distances between \(g\) and \(C g\), first visited in orders \(1234\) and \(2413\), is at least \(e^{-C g}p_g\). This comparison even holds conditional on the whole red path. On the square-marginal branch, throughout \(1\le g=o(\log R)\), an explicit subdivision of \(K_4\) with branch sites at least \(3g\) apart and at least \(g^4\) such quadruples occurs with probability \(R^{-o(1)}\) as a lower bound. The four source weights and partners stay fixed. [First-approach comparison (F1)–(F3)](work/first-approach-order.md) · [Actual subdivision (L3)–(L4)](work/local-interlaced-contact.md).

**Earlier conclusion.** A large return by just one of the paths would suffice for non-Gaussianity. Suppose red leaves a site \(x\) in the observation window by distance \(D=R^{\beta+o(1)}\), then returns within \(t=R^{\alpha+o(1)}\) of it, while blue visits within \(t\) of \(x\) at any time, with \(0\le\alpha<\beta\le1\). On the all-Gaussian alternative this event has probability at most \(R^{-3(\beta-\alpha)/2+o(1)}\). A subpower probability lower bound along any unbounded sequence of the stated source scales would therefore give a non-Gaussian field subsequence. The proved interlacements have comparable diameters; the required lower bound for a long return is still open. The finite-radius estimate also controls the Binder deficit at a fixed multiple of \(D\). [Excursion and return (E1)–(E4)](work/native-excursion-return.md) · [Sharper estimate for a new coordinate level (M1)–(M4)](work/reflected-native-excursion.md).

On an unconditional sequence with a fixed positive Wick fraction, the native meeting probability is at least \(c\log R/[b_R^4\log^4(2+b_R)]\), where \(b_R=1+\sum_{|x|_\infty\le C_0R}G(x)^2\). The estimate for multiple packed near visits also retains their two orders and distinguishes two different separation scales. [Meeting and fixed Wick weight (S2)–(S5)](work/thermal-shell-contact.md) · [Interlaced approaches (I1)–(I6)](work/interlaced-approach.md).

## Earlier four-visit estimate

**Earlier status.** Open. At the exact three-dimensional critical point, four fixed, mutually separated smooth source profiles and a fixed source-free slab \(W_R\) give, at every sufficiently large integer radius,
\[
 \Pr(\Gamma_1\cap\Gamma_2\cap W_R\ne\varnothing)
 \ \ge\ \frac{c}{b_R^4[\log(2+b_R)]^6},\qquad
 b_R=1+\sum_{|x|_\infty\le C_0R}\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\,2}.
\]
The paths are independent ordered backbones of the original sourced currents. Their literal meeting joins the four terminals. The estimate requires no prescribed critical exponent. The critical bubble \(b_R\) diverges. [Finite-radius proof, (B1)–(B6)](work/bubble-native-intersection.md).

**Earlier conclusion.** Keeping both visit orders in the magnetic tensor distinguishes repeated returns in the same order from four visits in the interlaced orders \(1234\) and \(2413\) (or \(3142\)). The latter diagram uses all six edges of \(K_4\). With \(D\) the window diameter bound, \(a_0=1\), and \(a_j=2^{3j}G(2^je_1)^2\), its anchored sum is comparable to \(\sum_{j\le\log_2 D}a_j^3\), while identical orders give \(B_D^3\), \(B_D=\sum_{|x|_\infty\le D}G(x)^2\). A lower bound \(\theta J B_D^3\) on the expected number of genuinely interlaced quadruples would force a normalized fourth-cumulant deficit at least \(c\sqrt{\theta}\) along a sequence of radii. Here \(J=R^3 h_1h_2\) uses the normalized exterior-leg bounds of the two physical source pairs. The required lower bound on these quadruples, and hence the non-Gaussianity claim, remain open. [Four-site criterion, (O6)–(O7)](work/native-order-affinity.md#four-common-sites-in-incompatible-visit-orders) · [All visit orders, (V1)–(V5)](work/primitive-visit-order.md).

For a slowly varying divergent bubble the entire fixed-order magnetic matrix has an explicit recursive limit with row sum \(2^k\) for \(k\) internal links. On the square-marginal branch, \(R^\mu\) separated approaches at a polynomial gap have probability at most \(\exp[-R^{\mu/2-o(1)}]\) in the geometry of (P1). [Order contraction](work/hierarchical-chain-contraction.md) · [Approach probability and exact contact multiplicity](work/packed-approach-tail.md).

## Earlier square-marginal estimate

**Earlier status.** Open. In the remaining square-marginal regime, two independent ordered backbones of the original critical sourced currents satisfy
\[
 \boxed{\Pr(\Gamma_1\cap\Gamma_2\cap W_R\ne\varnothing)
          \ \ge\ c_\varepsilon R^{-\varepsilon}
          \quad\text{for every }\varepsilon>0.}
\]
Here \(W_R\) is a fixed-shape source-free thick slab. The estimate holds in the original reflected four-window experiment on its inherited scales. A second, fixed choice of four mutually separated compact source profiles gives it on **every sufficiently large integer radius** on this branch. In the latter construction each terminal profile is a finite sum of bumps and each path uses one randomized cubic orientation of its exploration order. A shared site already connects the four physical terminals. [Local cooling and intersection](work/thermally-filled-backbone.md) · [Every-radius construction](work/symmetric-source-window.md) · [Native overlap moment](work/native-backbone-overlap.md).

**Earlier conclusion.** Exact native intersection now has a lower bound decaying more slowly than every fixed negative power. Its probability may still tend to zero. For a uniform Binder deficit it also suffices that, with fixed positive probability, the same paths come within \(M^A\) sites in at least \(\zeta M\) cells separated by \(cR/M\), for any fixed finite \(A>0\), if \(M=R^{o(1)}\to\infty\) and \(\log(2+J_R)\le M^{\lambda+o(1)}\) with \(\lambda<1/7\). Here \(J_R=R^{-3}(\sum_{Q_R}G)^2\). Counting actual path sites shows that such a supply requires \(J_R\ge M^{1-o(1)}\). It also rules out a fixed positive probability of \(R^\mu\) approaches for any \(\mu>0\) at polynomial gap \(R^\gamma\) and separation \(R^\sigma\), \(0<\gamma<\sigma\), on the square-marginal branch. The slow-diagonal supply remains open. [Conditional transfer, (T5)–(T6)](work/thermally-filled-backbone.md) · [Two-scale count, (C1)–(C3)](work/near-approach-count.md).

## Earlier magnetic transfer estimate

**Earlier status.** Open. The near-approach transfer can now sum within-cell double-current witnesses without a global same-shore operator norm. The intercell costs use the square and fourth power of the true intercell two-point upper kernel, and an alternative sitewise normalization uses the actual local magnetic potentials. On the square-marginal branch, a positive ordinary probability of \(R^\mu\) approaches at distance \(R^\gamma\) in cells separated by \(R^\sigma\) gives a positive Binder floor when \(\mu>\gamma\), \(\sigma>\gamma\), and \(\mu+6\sigma>8\gamma\). This includes polynomially many cells, unlike the earlier stated slow-diagonal estimate. See [the block-diagonal witness and proof](work/block-diagonal-connection.md).

**Earlier conclusion.** The necessary original-law geometric supply is still missing. The known slow-diagonal Yukawa common-cell estimates do not imply these polynomial approach rates. The new bound also gives a weighted sitewise criterion on arbitrary cell lists without imposing those rates. No constant fourth-deficit lower bound is claimed unconditionally.

**Previous status.** Open. On the square-marginal branch we obtain a stronger conditional lower bound for the original normalized fourth cumulant deficit. Suppose a fixed positive fraction of ordinary four-source reports has at least \(\zeta M\) separated cells in which the same two ordered backbones come within \(g=M^{\alpha+o(1)}\) lattice spacings. Write \(\bar h_R=R^{-3}\sum_{Q_R}G\), \(J_R=R^3\bar h_R^2\), and assume \(\log(2+J_R)\le M^{\lambda+o(1)}\), \(M=R^{o(1)}\to\infty\). A uniform positive Binder deficit follows whenever
\[
 \boxed{\alpha+2\lambda+2\min\{\alpha,\lambda\}<1.}
\]
The earlier near-approach criterion required \(\alpha+12\lambda<1\). Splitting the native backbone at its first visits gives an exponential tail for its local magnetic row sum. Selecting inputs on distinct coordinate levels lowers the operator cost of transmitting a magnetic correlation through the domain with both paths removed. [Near-approach estimate and proof](work/backbone-gap-transfer.md).

**Previous conclusion.** The outstanding geometric input is a scale-uniform probability of sufficiently many such approaches at the stated absolute lattice distance. The latest ordinary FK construction supplies many sites on each of two separated marked lists in a common cluster. Conditional on this positive-probability FK event, a single reconstructed vacuum current connects any pair on the two lists with probability at most \(b^{-1+o(1)}\) for lists of length and separation comparable to \(b\). Allowing the connector to alternate through a slowly growing number of neutral components of the original red current still gives this decay. On the full paths, a bilinear parity tensor and a local calculation with the exterior boundary give sufficient conditions for a genuine connection. [FK recovery bound](work/fk-port-recovery.md) · [Local parity calculation](work/fk-local-cycle-quotient.md) · [Alternating current components](work/relay-portal-tensor.md).

## Native intersection in a thick window

For the independent, reflected compact source priors choose mirror exploration orders and observe first visits in a slab of \(D\) layers. The reflected positive subprofiles give \(E N=\mu\ge cD/R^2\). Once the red first visits on two different layers have been read, there is one ordered site pair for the blue path to match. The native two-visit inequality and the probability of the first match together give
\[
E N^2\le\mu+C(D h_R A_R)^{2/3}\mu^{1/3}.
\]
It follows that \(P(N>0)\ge cD/[R^2\min\{D,1+C R^{1/3}A_R^{4/3}\}]\). The event joins the physical currents before any completion is drawn. The proof keeps the four original source weights and takes free exhaustion at each fixed \(R\). [Layer intersection proof](work/layer-backbone-intersection.md).

Conversely, translating the compact source records parallel to the layers bounds each covariantly selected site's point mass by \(C/R^2\). For \(k_r,k_b\) slots chosen separately from the two backbones on each layer, their chance to share a component of the whole-domain relay satisfies
\[
P(\text{a selected pair joins with displacement }\le\ell)
\le Ck_rk_b(1+\ell)/R,\qquad 0\le\ell\le R.
\]
At bounded \(A_R\), the upper bound over all displacements is \(Ck_rk_b\log R/R\). A positive success probability there requires \(k_rk_b\gtrsim R/\log R\). [Sparse-port proof](work/sparse-backbone-port.md).

## What the boundary energy requires

The first moment for the endpoint anchor \(b\) localizes to \(B\cap Q_{MR}\) with expected loss at most \(C/M\) under the original four-source law. Its reciprocal-energy contribution is nevertheless \(O(h_R)\). Disjoint source-free cubes give a nearby vertex outside the native backbone with a uniform tail. The corresponding diagonal energy term controls the loss even when anchors are chosen after the entire backbone is seen.

For weights \(\kappa_x\) on the blue backbone put \(N_{\rm eff}=(\sum_x\kappa_x^2)^{-1}\). The expected best reciprocal energy over all choices with \(N_{\rm eff}\le K_R\) tends to zero whenever
\[
K_R=o\!\left(\frac{\max\{h_R^{-1/2},\,h_R^{-3/4}/A_R\}}{(\log R)^2}\right).
\]
This excludes \(o(\sqrt R/(\log R)^2)\) effective anchors on every SQ sequence, and \(o(R^{9/8}/(\log R)^2)\) on a bounded-height branch. The estimate concerns the original normalized boundary energy from the preceding round. The deletion gain is separate. [Localized energy proof](work/localized-backbone-energy.md).

## The rank paid by a relay path

Use the forward coupling of the double-vacuum support and the one-parity relay. Reveal the support, the parity of the total current, and the fresh completion on its odd edges. After contracting all edges certain to survive, the remaining relay is a uniform even subgraph of an Eulerian multigraph \(K\). If a route uses edges \(P\), its exact probability of surviving is
\[
2^{-d_K(P)},\qquad d_K(P)=|P|+k(K)-k(K\setminus P).
\]
The all-ones trace is feasible because the quotient is Eulerian. The exponent counts independent cycle bits observed on that route. A long arc of a single cycle pays one bit.

This yields a positive first-moment estimate for a pair \(x,y\) of \(G_\Gamma(x,y)^2\) times the expected survival of a minimum-rank route under two \(xy\)-sourced currents. The upper second-moment kernel uses the ordinary two- and four-spin correlations. On a chain of squares the route calculation reproduces the exact loss. Controlling the original-weight mass of successful routes with small rank on the three-dimensional lattice would give a uniform lower bound. [Conditional relay and moment proof](work/relay-path-rank.md).

## Earlier whole-domain relay comparison

The older fixed-endpoint complete-component argument already implies the factor-two comparison below, including its scalar deletion correction. Its stronger conditional consequence is \((1-p_\gamma)^2\le (1-u_\gamma)v_\gamma\), where \(v_\gamma\le r_\gamma\) retains the source weight and the probability that the bonds between two marked components stay closed. The path-weight proof and exact total-current transfer are recorded alongside this attribution in [BP9](work/backbone-source-transfer.md).

Reveal the original blue backbone \(\gamma\), let \(H=\Gamma\setminus\bar\gamma\), and set
\[
r_\gamma=\frac{G_H(a,c)}{G_\Gamma(a,c)},\qquad
q_\gamma=1-r_\gamma.
\]
Mixed-domain switching gives an exact decomposition
\[
p_\gamma=q_\gamma+r_\gamma\widetilde p_\gamma.
\]
The second branch uses the existing source assignment exchanged to
\(\mathbf P_H^{ac}\otimes\mathbf P_\Gamma^\varnothing\), together with the original explored-blue counts. Failure of the transfer already forces a red path to touch the blue backbone. The augmented total-current laws differ in total variation by exactly \(q_\gamma\); no vacuum partition factor is discarded.

Let \(\lambda\) be a red backbone drawn from its original whole-\(\Gamma\) source law. Independently draw a whole-\(\Gamma\) sourceless native parity \(\eta^\varnothing\) and \(\zeta_\alpha\sim\operatorname{Ber}(\alpha)^{\otimes E(\Gamma)}\). Define
\[
u_\gamma=
P\bigl(\lambda\leftrightarrow\gamma
 \text{ in }\lambda\cup\gamma\cup\eta^\varnothing\cup\zeta_\alpha\bigr).
\]
Backbone monotonicity applies to every \(\lambda\) whose path edges avoid \(\bar\gamma\). Their unnormalized weights are bounded by the corresponding \(H\)-weights. A path using a deleted edge already joins \(\gamma\) in the original experiment. Combining the two branches gives
\[
\boxed{p_\gamma\ge\tfrac12(u_\gamma+q_\gamma).}
\]
The probe retains the full original completion parameter: in the transferred branch, the sourced current on \(H\) and the explored-blue even counts supply an independent \(1-\operatorname{sech}\beta_c\) layer on the whole graph, in addition to the same layer inside the whole-graph vacuum.

Both backbone normalizers cancel against the original two-point source weights before averaging. After the prescribed fixed-\(R\) free exhaustion,
\[
\bar p_R\ge\tfrac12\limsup_\Gamma
(\bar u_{\Gamma,R}+\mathfrak d_{\Gamma,R}),\qquad
\mathfrak B_R(\varphi)\ge
\frac{w_*}{2}\limsup_\Gamma\bar u_{\Gamma,R}.
\]
The corresponding marked Shannon bound is
\[
\frac{\mathcal D_R}{R}\ge
\frac{g_-}{8\ln2}
\bigl(\limsup_\Gamma\bar u_{\Gamma,R}\bigr)^2.
\]
The comparison is finite-volume and dimension-independent. A positive lower bound for the actual critical probe is still needed. See [backbone-source-transfer.md](work/backbone-source-transfer.md).

## Boundary energy without a deleted-domain lower comparison

Let \(U=V(\gamma)\) and let \(B\) be its complete outside vertex boundary. For \(x\in U\), use
\[
\theta_y^{(x)}
=\frac{G_\Gamma(a,c)G_\Gamma(y,x)}
       {G_\Gamma(a,x)G_\Gamma(y,c)},\qquad y\in B.
\]
Simon–Lieb and mixed-domain switching imply that the corresponding attachment witness has mean at least one. Its second moment is bounded by a fully specified whole-domain correlation kernel. Let \(\mathscr E_\gamma\ge1\) be the resulting energy, optimized over probability mixtures of the anchors \(x\in U\).

A first-contact edge opens at the actual two-even-count probability \(\alpha\). Combining this with the exact transfer, while paying the overlap, gives
\[
\boxed{
p_\gamma\ge(1-\alpha)q_\gamma+
\frac{\alpha}{\mathscr E_\gamma}.
}
\]
If a red source already lies on the blue backbone, use the certain-joining branch instead. Every boundary vertex and every original source/backbone weight remains in the estimate. The next sufficient geometric target is a positive original mass of records with bounded \(\mathscr E_\gamma\), or directly a positive lower bound on \(E_{\rm src}[\mathscr E_\gamma^{-1}]\). A mean-energy bound is stronger than necessary and can be spoiled by rare long excursions. See [backbone-boundary-activation.md](work/backbone-boundary-activation.md).

## The remaining relay cost is a cycle-rank tilt

The relay \(\eta^\varnothing\cup\zeta_\alpha\) is not double sourceless current. Put \(t=\tanh\beta_c\),
\[
Z_t=\sum_{\partial\eta=\varnothing}t^{|\eta|},
\qquad c(\omega)=|\omega|-|V(\Gamma)|+k(\omega).
\]
If \(\mathsf D_\Gamma\) is the support law of two independent sourceless currents and \(\mathsf Q_\Gamma\) is the relay law, then
\[
\boxed{\frac{d\mathsf Q_\Gamma}{d\mathsf D_\Gamma}(\omega)
=R_\Gamma(\omega):=Z_t2^{-c(\omega)},\qquad
E_{\mathsf D_\Gamma}R_\Gamma=1.}
\]
Thus ordinary double-current correlation identities become available with an explicit price. For a nonnegative attachment witness \(X\) supported on successful backbone joining, under the original endpoint/backbone law and independent \(\mathsf D_\Gamma\),
\[
\bar u_{\Gamma,R}\ge
\frac{(EX)^2}{E[X^2/R_\Gamma]}.
\]
For pair-connection witnesses with coefficients determined only by the backbone record, \(EX\) is expressed exactly through \(G_\Gamma(x,y)^2\). The denominator retains its cycle-rank weight.

The sharper form first integrates the density onto the sigma-field \(\mathscr F\) generated by that record and the relay's full connectivity partition on its ports. With \(R_{\mathscr F}=E(R_\Gamma\mid\mathscr F)\),
\[
\bar u_{\Gamma,R}\ge
\frac{(EX)^2}{E[X^2/R_{\mathscr F}]},
\qquad
E[X^2/R_{\mathscr F}]\le E[X^2/R_\Gamma].
\]
Independent unused components cancel in this conditional density. They do not generally cancel in the raw importance second moment. The entire exterior remains represented in the port partition.

That weight cannot be removed uniformly over graphs. A chain of \(N\) articulation squares has relay connection divided by double-current connection equal to
\[
\left[1-\frac{(1-t^4)^2}{4}\right]^N.
\]
This finite subgraph example identifies the missing cost; it is not an upper bound for the full critical lattice. The normalized density, moment certificate, and exact example are proved in [backbone-relay-cycle-cost.md](work/backbone-relay-cycle-cost.md).

## Previous continuation: global native-edge compression

Keep the exact support coupling
\[
H=\eta_r\cup\eta_b\cup\zeta,\qquad
\zeta\sim\operatorname{Ber}(\tanh^2\beta_c),
\]
and thin the physical native-union edges in a fixed source-free window independently, retaining every completion edge and the exterior. Restore the two known source-pair relations in the final partition readout. This is a certificate for the original graph; it need not coincide with literal connectivity of the thinned physical support. All four spatial positions and their wire costs remain.

Every cut respecting both source pairs has an even number of occupied edges in each native color. After contracting the certainly retained edges for connectivity, a nonempty cut therefore has at least two distinct editable physical edges. On original joining, there are two paths with disjoint deletion variables. If their total editable length is at most \(M\), the conditional marked loss is bounded by \(\varepsilon^2M^2/4\).

The original full-current envelope pays this random coefficient:
\[
E_{\rm src}[\mathbf1_J M^2]
\le C\sum_{x,y\in W_R}P_{\rm src}(x\leftrightarrow y)
\le C R^3A_R^2\mathcal L_R.
\]
This gives the displayed global bound, with the exact critical coupling and all endpoint normalizers retained. It uses independence only for fresh deletion bits; the two current paths are not assumed independent.

A conditional plaquette argument also pays the number of real edits. With
\(\varepsilon_R=(R^2\log R)^{-1}\),
\[
\boxed{
\delta_R\le C/\log^2R,\qquad
P_{\rm src}(N_{\rm del}<cR/\log R)
\le e^{-c'R/\log R}.
}
\]
The Shannon-deficit continuity theorem then yields
\[
\boxed{
0\le\frac{\mathcal D_R-\mathcal D_R^D}{R}
=O\!\left(\frac{\log\log R}{\log^2R}\right).
}
\]
The fixed-\(R\) thinned deficit uses a liminf; no convergence of complete refined components is assumed. The thinning density vanishes, and no tensor-rank saving or positive retained deficit is inferred from the deletion count. See [global-marked-compression.md](work/global-marked-compression.md) for the proof, exact two-edge-cut sensitivity, and the long-cycle limitation.

## Completion relays have a separate, explicit cost

Conditional on the entire native union, contract its actual components. If \(m_{CD}\) physical edges join two different components, their completion connection has probability
\[
r_{CD}(s)=1-(1-s)^{m_{CD}},
\]
with independent quotient-edge variables. The exact direct-plus-one-component relay certificate is
\[
q_2(s)=1-(1-r_{AB}(s))
\prod_{C\ne A,B}(1-r_{AC}(s)r_{CB}(s)),
\]
with value one when the native source components already coincide. Parallel physical contacts are saturated before relay branches are combined, so shared-edge dependencies are retained.

For routes requiring at most \(L\) completion edges,
\[
q_L(\alpha(1-\varepsilon_c))
\ge(1-\varepsilon_c)^Lq_L(\alpha),
\qquad \alpha=\tanh^2\beta_c.
\]
The inequality \(j(uv)\ge j(u)j(v)\) gives a relative Shannon-deficit bound, both conditionally and after the original native average. It composes with the global native error above. Completion alone can have a linear thinning loss through a single bridge, so the native quadratic estimate is not applied to completion edges. The exact kernel, source-weighted score bound, combined approximation inequality, and paid fixed-relay catalogue are in [completion-quotient.md](work/completion-quotient.md). Their positive critical relay mass remains unproved.

## The blue backbone supplies a legitimate residual vacuum

Reveal the actual blue native backbone \(\gamma\), together with its explored-edge set \(\bar\gamma\), and retain
\(H_\gamma=\Gamma\setminus\bar\gamma\).
The residual blue current is sourceless on this domain, while the red current retains its original source law. Mixed-domain switching therefore gives, for a backbone site \(x\),
\[
m_\gamma(x)=
\frac{G_{H_\gamma}(a,x)G_\Gamma(x,c)}
     {G_\Gamma(a,c)}.
\]
This is a sufficient physical attachment probability using the two original currents. There is also a deletion-gap lower certificate
\[
p_\gamma\ge
1-\frac{G_{H_\gamma}(a,c)}{G_\Gamma(a,c)}.
\]
A second switching yields a joint-attachment upper kernel and a normalized second-moment certificate. The original endpoint factors cancel explicitly before summation; the domain factor \(G_{H_\gamma}\) remains. This removes the earlier need to add a fresh vacuum current, while retaining the price of the explored domain. See [backbone-domain-transfer.md](work/backbone-domain-transfer.md). No lower bound for its original source-weighted domain mass or deletion gap is yet available.

## Previous continuation: a marked information deficit

At fixed endpoints write
\[
S=|a-c|+|b-d|,\qquad
g=S-W(\{a,b,c,d\}),\qquad
j(p)=1-h_2((1-p)/2).
\]
Each original current joins its own source pair. After fair component coloring of the full union, the four colors are therefore \((U,V,U,V)\), with the two-bit noisy-wire parameter equal to the original full joining probability \(p\). Integrating Shannon mutual information over geometric cuts gives the exact identity
\[
\boxed{\mathcal W_1=S-g\,j(p),\qquad
\Delta:=S-\mathcal W_1=g\,j(p).}
\]
The center rectangle has
\[
g_0=R[2\sqrt{1+\rho^2}-1-\rho]>0.
\]
Every endpoint in the actual compact profile moves by at most \(\eta R\), changing \(g\) by at most \(8\eta R\); the prescribed \(\eta<\rho/20\), \(\rho<1/10\) therefore give fixed \(g_-R\le g\le g_+R\). No new endpoint conditioning is introduced.

Let \(\mathcal D_R=E_{\pi_R}[g\,j(p)]\), after fixed-\(R\) free exhaustion and with the original two-point endpoint prior. Then
\[
\frac{g_-}{2\ln2}\bar p_R^{\,2}
\le\frac{\mathcal D_R}{R}
\le g_+\bar p_R,\qquad
\mathfrak B_R(\varphi)\ge
\frac{w_*}{g_+}\frac{\mathcal D_R}{R}
\]
on the inherited SQ scales. An order-\(R\) deficit is thus equivalent to a positive joining floor on this sector and would imply a Binder floor. This is an exact reformulation, not an independently established lower estimate. The proof is in [marked-information-deficit.md](work/marked-information-deficit.md).

The same note transfers the existing marked physical compression bound into this observable. Restore the two source-pair identifications in a physical refinement as known logical relations, retaining all four spatial positions. If its original averaged marked loss is at most \(\delta_R\), then
\[
\boxed{0\le\mathcal D_R-\mathcal D'_R
\le g_+R\,h_2(\delta_R/2).}
\]
The refined deficit is defined by a fixed-\(R\) liminf when no refined-record limit is known. For modifications inside one allowed fixed source-free box,
\[
\delta_R\le
\min\{1,C\ell^2A_R^2\mathcal L_R/R\}.
\]
Whenever this paid loss vanishes, the normalized deficit changes by \(o(1)\). No number-of-classes factor enters; the physical support and adaptive-selection restrictions remain.

## Revealing a source record has an exact information cost

Let \(\mathcal H\) be an original-law record disclosed before drawing the fresh component colors, and \(p_{\mathcal H}=P(J=1\mid\mathcal H)\). The exact mixture identity is
\[
E\,j(p_{\mathcal H})-j(p)
=I(\mathcal H;X_a\oplus X_b).
\]
For a sound rooted conditional certificate \(q_{\mathcal H}\le p_{\mathcal H}\), use its separate normalized synthetic channel and set
\[
\mathcal A_R=E_{\pi_R}\bigl[g\,E(j(q_{\mathcal H})\mid a,b,c,d)\bigr],
\qquad \bar g_R=E_{\pi_R}g.
\]
At finite volume, and with \(\limsup\) for the certificate average after fixed-scale exhaustion,
\[
\boxed{\mathcal D_R\ge
\bar g_R\,j(\mathcal A_R/\bar g_R)
\ge\frac{\mathcal A_R^2}{2\ln2\,\bar g_R}.}
\]
This nonlinear conversion is sharp for the abstract source-channel class. A linear removal-of-reveal bound fails: revealing \(J\) changes \(g j(p)\) to \(gp\), whose ratio can diverge when \(p\) is small. The original source prior and all failed records remain in the average. See [source-reveal-information.md](work/source-reveal-information.md).

## Audit of the earlier probability price

The two-anchor max-information width remains valid and equals \(d\log_2(1+p)\). Its full four-terminal counterpart has the source-wire baseline \(S\) even at \(p=0\), and a term \(-\lambda_2\log_2(1-p)\) from cuts splitting both source pairs. It can diverge as \(p\uparrow1\), followed by a finite value at \(p=1\). The Shannon deficit avoids this instability within the calibrated source-color family.

For independent uniform edge labels and independent local stochastic readouts, the proved cut-set theorem is
\[
\mathcal W_\infty\le\sum_e |e|\log_2q_e.
\]
A lower bound on the minimum realization budget does not imply an information-width lower bound: even the two-vertex noisy channel has minimum nontrivial label budget \(d\) for every \(p>0\), while its information width tends to zero. The model assumptions, exact four-terminal formula, and counterexample are in [probabilistic-euclidean-price.md](work/probabilistic-euclidean-price.md). No probability-preserving shifted-crossing theorem is inferred.

## Previous continuation: stable rooted readout

The rooted target-set decoder in [rooted-target-set-decoder.md](work/rooted-target-set-decoder.md) is exact. For \(n_0\) nuisance terminals its sharp constant is
\[
L_{n_0}=\sum_{r=0}^{n_0}\binom{n_0}{r}2^{n_0-r}F_r
\sim\frac{2n_0!}{(\ln2)^{n_0+1}},
\qquad F_r=\sum_jS(r,j)j!.
\]
With no nuisance terminals, a root colored \(0\) and all targets colored \(1\) read the hit probability from one raw equality coefficient with constant one.

In finite free volume, reveal the red parity and the independent full-current completion, and use the red-source component as target. It has \(W\ge |a-c|\ge cR\); no uniform upper width is asserted. The properly supplemented blue auxiliary FK graph retains the conditional uniform blue parity. Logical identification of the always-connected blue source pair supplies a root, and an overlap with the target is handled as a certain hit. The resulting direct-hit event is sufficient for full joining but can omit neutral relays. This is a stable final readout after marginalization, not an efficient compositional compression or a free spatial contraction.

## Previous continuation: high-color conditioning

For an \(n\)-class interface, the raw \(q\)-color tensor is non-injective when \(q<n\). Taking \(q\ge n\) restores the full partition law by Möbius inversion, but the exact Lipschitz constant for reading the marked two-terminal join probability is
\[
L_n=\sum_{m=2}^{n}[S(n,m)-S(n-1,m)](m-2)!,
\qquad L_n\ge(n-2)!.
\]
In fact \(L_n\sim 2n!/[n(n-1)(\log2)^{n-1}]\). Thus high color count trades exact information loss for factorial instability. The derivation and a finite exact verifier are in [partition-color-conditioning.md](work/partition-color-conditioning.md).

This sharpens the next route: contract a legitimately revealed background first and count the *effective* incident classes \(k\), not merely the physical ports. The same decoder constant is then \(L_k\). No scale-uniform source-weighted bound on \(k\) has been proved.

## Previous continuation

Let \(P\) be the normalized tensor of two opposite wires with alphabet sizes \(m,n\). If a probability tensor \(Q=\sum_kA_k\), with \(A_k\ge0\), approximates \(P\) within total variation \(\varepsilon\), and \(r_k\) is each summand's rank across one of the two alternate crossing cuts, then
\[
\boxed{\sum_k r_k\ge(1-2\varepsilon)_+mn.}
\]
Thus the paper's algebraic exponent \(\sqrt{t^2+u^2}\) cannot replace \(t+u\) in a universal positive implementation with small error. This is a statement about the fixed color-wire basis, not a lower bound for all partition encodings. The square seed's previous price upper bound was correct; a center-star construction improves the binary bound to \(2\sqrt2\,\ell\).

There is an earlier information loss even before taking a spectral price. The raw binary color tensors of a three-port cycle and a three-path theta graph agree exactly, while their marked connection probabilities are \(1/2\) and \(1/4\). Series and parallel composition gives equal entire raw terminal tensors with connection probabilities tending to \(1-e^{-1}\) and zero. Component-normalized color laws fix final pair readout, but a realizable three-cycle star and theta graph still have identical normalized color laws and different probabilities \(3/8,1/2\) after a future wiring. Full partition join, with closed components given weight one, remains faithful.

For the actual critical source law, the inherited full-current envelope yields a new cost for a fixed four-odd-port row:
\[
\alpha_R\le C A_R^2/R^3\le C/R^2.
\]
The bound includes the row's coarse-syndrome probability. A catalogue of \(M_R\) fixed macroscopic four-port sets costs at most \(CM_RA_R^2/R^3\), even when its member is selected adaptively. Constant contribution through this construction requires \(M_R\gtrsim R^3/A_R^2\gtrsim R^2\); fixed separated port bundles have a corresponding physical endpoint budget. These are not universal tensor-rank bounds.

A useful approximation theorem goes in the other direction. Replace any number of local partitions supported in one fixed source-free \(Q_\ell\) by stochastic refinements, so every retained connection remains physical. With the original source law and all exterior connections retained,
\[
\boxed{0\le E_{\rm src}J-E_{\rm src}\widetilde J
 \le \min\{1,C\ell^2A_R^2\mathcal L_R/R\}.}
\]
The worst row-wise total variation can be one. The error is small whenever the original probability of a macroscopic current arm from that box is small. Adaptive selection has a separate paid bound: if a selected box has arm probability \(\delta\) and each fixed box has probability at most \(p\), then
\[
I(\mathcal H;X)\ge\delta\log(1/p)-h_2(\delta).
\]
No low-information useful selector or scale-uniform retained connection lower bound has been constructed.

## Earlier composition

Suppose a blue graph is obtained by inserting connected two-terminal pieces \(H_e\) into a coarse graph \(M\). Its sourced affine law factors exactly as
\[
 \eta_e=\tau_e\gamma_e+\xi_e,\qquad
 \tau\sim\operatorname{Unif}(\gamma_M+Z(M)),\qquad
 \xi_e\sim\operatorname{Unif}Z(H_e),
\]
with independent local cycle variables and with the coarse parity averaged at its original weight. If \(I(\tau)\) consists of the occupied coarse edges in its source component, valid local root-unit certificates give
\[
 p_R\ge E_{\rm src}E_{\tau\mid\mathcal H}
 \left[1-\prod_{e\in I(\tau)}(1-2^{1-k_e})\right].
\]
Unusable local pieces contribute zero. This applies even when the original graph is a single two-connected block. On two parallel chains of \(m\) diamonds, the best single global root-unit bond has value \(1/2\), while the composition gives \(1-2^{-m}\); retaining the two anchored even end pieces recovers the exact odd-union value \(1-2^{-m-2}\). These are finite conditional examples.

The new physical-law estimate is complementary. In the fixed source-free macroscopic window, with the complete two-current support \(\mathcal H_{\rm cur}\), switching and the retained endpoint normalizers give
\[
 P_{\rm src}(x\leftrightarrow y\text{ in }\mathcal H_{\rm cur})
 \le [G_c(x-y)+Ch_R]^2.
\]
On the inherited SQ sequence this implies, for \(L\asymp R\),
\[
 P_{\rm src}(Q_\ell\leftrightarrow\partial Q_{8L})
 \le \min\{1,C\ell^2A_R^2\mathcal L_R/R\},
 \quad A_R=R^{3/2}h_R,\quad
 \mathcal L_R=1+\log_+(R/A_R^2).
\]
Consequently a background touching every box of radius \(\ell=o(\log R)\) has vanishing original mass on a bounded-height branch. This pays the failure of that proposed sprinkling route; it does not show that source joining itself vanishes.

## Current finite result

The full two-current support has the exact native representation
\[
 \operatorname{supp}(n_r+n_b)\stackrel{\rm law}{=}
 \eta_r\cup\eta_b\cup\zeta,
 \qquad \zeta\sim\operatorname{Ber}(\tanh^2\beta_c)
\]
on all physical edges, independently of the native parities. Build the auxiliary FK graphs by independent parity supplementation, then reveal \(\eta_r,\zeta\). This leaves the blue affine cycle law uniform. The auxiliary FK in this construction need not contain the full current.

In a blue source-corridor block, let a source-separating cut have two connected shores. If its endpoint marks use \(k_B\) revealed background-component classes, including the red source class, its cycle trace rank is exactly \(k_B-1\) and its root-unit probability is
\[
 q_B=2^{1-k_B}
\]
with automatic affine compatibility. Optimize the class count before drawing the blue cycle. Different source blocks have independent cycle variables, giving
\[
 \boxed{p_R\ge E_{\rm src}\left[1-\prod_B(1-q_B)\right].}
\]
The expectation retains every original source, red, and completion weight. This is a proved lower certificate. No constant lower estimate for its right side has been obtained at criticality.

## Local affine refinement

Let \(E_\alpha\) be valid affine connection witnesses in the remaining uniform binary space, let \(C\subseteq\bigcap_\alpha E_\alpha\), and write
\[
 q=P(C),\qquad
 t=\sum_\alpha\bigl(P(E_\alpha)-q\bigr),\qquad
 O=\sum_{\alpha\ne\gamma}\bigl(P(E_\alpha\cap E_\gamma)-q\bigr).
\]
Then
\[
 \boxed{P(\text{connection})\ge q+\frac{t^2}{t+O}.}
\]
The residual fraction is zero when its denominator is zero. All terms are exact compatible-affine-rank probabilities in the original conditional measure.

After a full red odd-graph reveal, aggregate its actual connected components by \(Q_{\eta_r}\), with source class \(o\). Every red source cut satisfies \(Q_{\eta_r}T_r\eta_r=e_o\). A blue cut therefore supplies the valid affine event
\[
 Q_{\eta_r}T_b(\gamma_b+\xi_b)=e_o,\qquad
 \xi_b\sim\operatorname{Unif} Z(K_b).
\]
The reveal is averaged over its entire original law. It does not condition on successful connection.

On a measurable family \(F_R\) of records, the sufficient quantitative target is
\[
 \mathbb E_{\rm src}[\mathbf1_{F_R}t]\ge c_0>0,\qquad
 \mathbb E_{\rm src}[\mathbf1_{F_R}(t+O)]\le C<\infty.
\]
Here the expectation includes the original source bias and, when used, the original red reveal. These estimates would give a constant connection floor. They remain unproved.

## Reading map

* [First-visit intersection across a source-free slab](work/layer-backbone-intersection.md).
* [Original-law limits on sparse backbone ports](work/sparse-backbone-port.md).
* [Localization and the necessary number of boundary anchors](work/localized-backbone-energy.md).
* [Local route rank and a spin-correlation second moment](work/relay-path-rank.md).
* [Whole-domain backbone relay and its constant-factor source comparison](work/backbone-source-transfer.md).
* [Actual boundary activation and optimized whole-domain correlation energy](work/backbone-boundary-activation.md).
* [Relay cycle-rank density and paid double-current moment certificate](work/backbone-relay-cycle-cost.md).
* [Global native-edge thinning and its original critical-law error](work/global-marked-compression.md).
* [Neutral completion relays and relative thinning stability](work/completion-quotient.md).
* [Actual blue-backbone residual and mixed-domain source transfer](work/backbone-domain-transfer.md).
* [Marked Shannon deficit, source geometry, and paid compression continuity](work/marked-information-deficit.md).
* [Source disclosure cost and sharp removal-of-reveal bound](work/source-reveal-information.md).
* [Two-anchor max-information width and the limits of its network cut bound](work/probabilistic-euclidean-price.md).
* [Sharp rooted target-set readout and its direct-hit source certificate](work/rooted-target-set-decoder.md).
* [Positive crossing rank obstruction, stochastic error, and verified Euclidean price](work/euclidean-price-audit.md).
* [Probability-preserving partition sewing and realizable binary-color counterexamples](work/stochastic-partition-sewing.md).
* [High-color injectivity and the exact marked-decoder condition number](work/partition-color-conditioning.md).
* [Original-law port cost, marked compression error, and adaptive selection](work/marked-partition-estimate.md).
* [Two-terminal composition within one source block, and neutral reveal](work/within-block-composition.md).
* [Multi-terminal boundary syndromes, partition tensors, and safe stochastic compression](work/multi-terminal-partition-tensor.md).
* [Original-source-law bound and the cost of dense sprinkling](work/critical-bond-cost.md).
* [Exact source survival, closed cuts, and the ordinary-capacity obstruction](work/source-marked-capacity.md).
* [Connected-shore cut: exact rank and automatic compatibility](work/quotient-rank.md).
* [Normalized source-block composition and non-forced example](work/normalized-gluing.md).
* [Full-current activation, auxiliary FK coupling, and paid thick-window substitution](work/contact-activation.md).
* [Current target and source-weighted transfer](work/multiway-cut-family.md).
* [Affine core subtraction, exact improvement, and physical theta example](work/affine-core-subtraction.md).
* [Sound source quotient and the one-color reveal](work/source-quotient.md).
* [Exact marginalization outside the source block corridor](work/source-block-reduction.md).
* [Signed Fourier geometry and the witness Gram matrix](work/signed-affine-geometry.md).
* [Exact relation-tensor price, with the corrected coefficient convention](work/parity-relation-tensor.md).
* [Four-region finite calculation and its limits](work/four-region-cycle.md).
* [Linear-price ladder with exponentially small full-current connection](work/ladder-obstruction.md).
* [Microscopic price under the original source-conditioned FK law](work/microscopic-price.md).
* [Result and remaining gap](output/status.md).

## Correction in this continuation

The triangle example does not improve on the admissible root-unit family: the source-separating bond \(\delta(\{a\})\), with one physical endpoint marked per edge, already gives its exact probability \(1/2\). The earlier comparison used a non-source-separating cut and a two-endpoint trace. It is withdrawn. The multi-terminal note also now makes conditional uniformity, arbitrary-subgraph marginalization, the common partition ground set, and the marked effective interface explicit. Its raw color tensor is kept distinct from a stochastic partition state.

The inherited “Gaussian native containment” concerns a Gaussian source profile, not an assumed Gaussian field or scaling limit. NMT4 is a proved original-law containment theorem; TH transfers it to compact separated sources using SQ normalizer comparisons. The earlier description as an additional Gaussian-containment hypothesis is corrected. This changes the assumption statement, not the previously calculated lower-bound order.

The initial binary three-output example has one shared bit, \(\Delta_3(2)\), not \(\Delta_3(4)\). Binary indices do not require tensor coefficients in characteristic two; the Fourier calculation is over \(\mathbb C\), and no \(\mathbb F_2\)-to-\(\mathbb C\) field extension exists. The disjoint-cycle packing bound also does not identify the matching rank. Both points are corrected in their original notes.

## Boundary

* Write only this attempt directory; leave the problem statement and previous research units unchanged.
* Preserve exact critical coupling, the original free-volume prescription, affine offsets, and the original source weights.
* A favorable family must retain its original probability in every average.
* Distinguish finite algebra and conditional examples from an estimate for the critical lattice law.

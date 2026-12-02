# Completion relays and their asymmetric thinning cost

**Status.** Exact conditional reduction and a relative stability theorem for short completion routes. Contracting the entire native union gives independent percolation edges with the correct physical multiplicities. The direct edge and every one-component relay form an explicitly solvable positive kernel. A route using at most \(L\) completion edges survives independent completion thinning with relative probability at least \((1-\varepsilon)^L\), independently of the number of native components. Its marked Shannon deficit has a corresponding relative bound. Fixed macroscopic relay templates have a paid vanishing original-law mass. No improved critical source-joining lower bound is obtained from the existing native-window inputs.

## 1. The actual conditional quotient

Work first on a finite free nearest-neighbor graph \(\Gamma\) at the fixed \(\beta_c\), with original source pairs \(ac\mid bd\). The exact [full-current coupling](contact-activation.md), (CA1)--(CA2), is
\[
H_{\rm cur}=H_0\cup\zeta,\qquad
H_0=\eta_r\cup\eta_b,\qquad
\zeta\sim{\rm Ber}(\alpha)^{\otimes E(\Gamma)},\qquad
\alpha=\tanh^2\beta_c.
\tag{CQ1}
\]
The two original native parities and all their neutral components remain in \(H_0\). The completion is independent of the complete native record.

Condition on \(H_0\), and contract its actual connected components. Let \(A,B\) be the components containing the red and blue source pairs. If \(A=B\), joining is already certain. Otherwise, for two distinct native components \(C,D\), let \(m_{CD}\) be the number of physical lattice edges between them. Every such edge is absent from both native parities. The event that at least one is activated by completion has probability
\[
r_{CD}(s)=1-(1-s)^{m_{CD}}.
\tag{CQ2}
\]
These quotient-edge events are independent, because their sets of physical edges are disjoint. At \(s=\alpha\) this is exactly the full-current connection law conditional on \(H_0\), including all exterior components of \(\Gamma\). Loops inside a native component are irrelevant to connectivity.

For \(0\le s\le\alpha\), use the same original native law and thin \(\zeta\) to density \(s\). This is a lower-support certificate coupled to the actual current support. It is not the current law at a new temperature. All variation in \(s\) below has this meaning.

## 2. An exact one-component relay kernel

Suppose \(A\ne B\). Retain the quotient edge \(AB\), and, for each other native component \(C\), the two edges \(AC,CB\). This is a graph with two distinguished vertices and independent two-edge branches. Its exact joining probability is
\[
\boxed{
q_2(s\mid H_0)
=1-\bigl(1-r_{AB}(s)\bigr)
 \prod_{C\notin\{A,B\}}
       \bigl(1-r_{AC}(s)r_{CB}(s)\bigr).
}
\tag{CQ3}
\]
Set \(q_2=1\) on \(A=B\). The events associated with different branches use disjoint quotient edges, even when the native components are spatially large. Consequently (CQ3) is an exact normalized positive reduction, not an independence assumption about the original native components.

Equivalently, \(q_2\) is the probability of a connection using at most two completion edges after native components are contracted. The connecting path inside a native component may be arbitrarily long; no physical edge length has been contracted in the placed four-source information observable.

This certificate pointwise dominates the direct-contact certificate (CA8): the native quotient source components contain the individual native source components, an original direct contact is retained, and native union joining through alternating neutral components is recognized as \(A=B\). The inclusion can be strict even when the two individual source components have no direct contact. General paths using three or more completion edges can still improve full joining, so \(q_2\) is not asserted to equal its probability.

The saturation in (CQ2) matters. A relay with \(m\) contacts to one source component and \(n\) to the other has exact success
\[
[1-(1-s)^m][1-(1-s)^n].
\]
Counting \(mn\) candidate two-edge paths as independent would be incorrect: they share their entrance and exit edges. Formula (CQ3) performs the parallel-edge reduction first, retaining these dependencies.

Set \(\Lambda_s=0\) on \(A=B\). On \(A\ne B\), put
\[
\Lambda_s=r_{AB}(s)+
 \sum_{C\notin\{A,B\}}r_{AC}(s)r_{CB}(s).
\]
The elementary product inequalities give
\[
\boxed{
q_2(s\mid H_0)\ge
1-e^{-\Lambda_s}
\ge\frac{\Lambda_s}{1+\Lambda_s}.
}
\tag{CQ4}
\]
Thus a relay score with a controlled first and second moment would be useful. Under the unchanged endpoint-and-native law, let
\[
u_0=P(A=B),\qquad
\mu=E[\mathbf1_{\{A\ne B\}}\Lambda_\alpha],\qquad
V=E[\mathbf1_{\{A\ne B\}}(\Lambda_\alpha+\Lambda_\alpha^2)].
\]
Weighted Cauchy--Schwarz proves
\[
\boxed{\bar p_{\Gamma,R}\ge E q_2(\alpha\mid H_0)
       \ge u_0+\frac{\mu^2}{V}.}
\tag{CQ5}
\]
The fraction is zero if \(V=0\). No favorable-native-record denominator is removed. In particular, \(\mu\ge c>0\) and \(V\le C\) would give a connection floor. Neither estimate is supplied by the present critical input.

## 3. Short completion routes survive thinning relatively

For any integer \(L\ge0\), let \(E_L(s)\) be the event that \(A\) and \(B\) can be joined using at most \(L\) completion edges, with native components traversed freely. Set
\[
q_L(s\mid H_0)=P_s(E_L(s)\mid H_0).
\]
For \(L=2\), this is (CQ3); for increasing \(L\), it increases to full joining on each fixed finite graph.

**Proposition (relative thinning).** For \(0\le s'\le s\le\alpha\) and \(s>0\),
\[
\boxed{
q_L(s'\mid H_0)\ge (s'/s)^L q_L(s\mid H_0).
}
\tag{CQ6}
\]
Indeed, obtain density \(s'\) by retaining each density-\(s\) completion edge independently with probability \(s'/s\). On \(E_L(s)\), choose a witnessing path by a deterministic rule before reading the thinning randomness. Its at most \(L\) distinct completion edges all survive with probability at least \((s'/s)^L\). Their survival is sufficient for \(E_L(s')\). Native edges never incur this thinning cost.

This proof is uniform in the native record, its number of components, their diameters, and all contact multiplicities. It gives, at the physical density,
\[
q_2(\alpha(1-\varepsilon)\mid H_0)
\ge (1-\varepsilon)^2q_2(\alpha\mid H_0).
\tag{CQ7}
\]
The claim concerns the short-route certificate. It does not replace the full joining probability on the right by \(q_L\).

There is also a relative marked-information bound. For the binary source channel, use
\[
j(p)=1-h_2((1-p)/2)
=\sum_{k\ge1}c_kp^{2k},\qquad
c_k=\frac1{\ln2\,(2k)(2k-1)},\qquad \sum_kc_k=1.
\]
For \(u,v\in[0,1]\),
\[
\boxed{j(uv)\ge j(u)j(v).}
\tag{CQ8}
\]
To prove this, let \(K\) have probabilities \(c_k\). The functions \(u^{2K}\) and \(v^{2K}\) both decrease with \(K\), so their covariance is nonnegative. Their product expectation is \(j(uv)\).

At fixed source positions in the existing crossed sector, the positive gap \(g=S-W_4\) is unchanged by thinning. Monotonicity of \(j\), (CQ6), and (CQ8) imply
\[
\boxed{
g\,j(q_L(\alpha(1-\varepsilon)\mid H_0))
\ge j((1-\varepsilon)^L)\,
    g\,j(q_L(\alpha\mid H_0)).
}
\tag{CQ9}
\]
These are the deficits of separate normalized certificate channels, as in [source-reveal-information.md](source-reveal-information.md). They are not the information of the actual union colors after conditioning on successful joining. Since the factor in (CQ9) is record-independent, the inequality survives the complete original endpoint-and-native average. Thus a positive conditional short-route deficit, if established, could tolerate a fixed amount of completion thinning without losing its order in \(R\). This stability theorem does not establish the positive deficit.

The same relative bound holds directly for the **unrevealed** certificate channel. At each fixed endpoint tuple \(\mathbf a=(a,b,c,d)\), define
\[
p_L(s\mid\mathbf a)
=E_{\eta_r,\eta_b\mid\mathbf a}q_L(s\mid H_0).
\]
The native law in this expectation is always the original critical law. Since the factor in (CQ6) is independent of that record,
\[
p_L(\alpha(1-\varepsilon)\mid\mathbf a)
\ge(1-\varepsilon)^Lp_L(\alpha\mid\mathbf a).
\tag{CQ9a}
\]
Now evaluate information after this native average, and only then average the endpoint prior:
\[
\mathcal D^{(L)}_{\Gamma,R}(s)
=E_{\pi_{\Gamma,R}}\!
 [g(\mathbf a)\,j(p_L(s\mid\mathbf a))].
\]
Applying (CQ8) at each endpoint tuple yields
\[
\boxed{
\mathcal D^{(L)}_{\Gamma,R}(\alpha(1-\varepsilon))
\ge j((1-\varepsilon)^L)\,
      \mathcal D^{(L)}_{\Gamma,R}(\alpha).
}
\tag{CQ9b}
\]
This relative stability comparison needs no removal-of-reveal penalty. The quantity on its right is already the information of the native-averaged certificate channel; it is not the generally larger average conditional information in (CQ9). The full source information deficit dominates \(\mathcal D^{(L)}_{\Gamma,R}(\alpha)\), because the full joining probability dominates \(p_L\).

The two kinds of thinning can be combined with the actual global error estimate in [global-marked-compression.md](global-marked-compression.md). First thin completion with rate \(\varepsilon_c\), obtaining
\[
H_s=\eta_r\cup\eta_b\cup\zeta_s,\qquad
s=\alpha(1-\varepsilon_c).
\]
Its full joining probability dominates \(p_L(s\mid\mathbf a)\). Then independently thin the native physical edges in the allowed source-free window with rate \(\varepsilon_n\), keep all of \(\zeta_s\), and restore the two source-pair relations. Apply the native two-path argument to this intermediate support. Every restored source cut still has at least two editable native edges, and \(H_s\subseteq H_{\rm cur}\) under the same original native and endpoint law. Thus the original full-support pair envelope pays its native marked loss:
\[
\delta_{n,R}\le
\min\{1,C\varepsilon_n^2R^3A_R^2\mathcal L_R\}.
\]
Define both the final restored deficit and \(\mathcal D_R^{(L)}\) by the fixed-\(R\) liminf of their finite-volume values; bound the corresponding native loss by its fixed-\(R\) limsup. The entropy continuity estimate then gives
\[
\boxed{
\mathcal D_R^{\rm final}
\ge j((1-\varepsilon_c)^L)\,
       \mathcal D_R^{(L)}(\alpha)
   -g_+R\,h_2(\delta_{n,R}/2).
}
\tag{CQ9c}
\]
The native error is applied to the **full intermediate joining event**, which dominates the short-route certificate, not to preservation of the route-length cutoff after native deletion. The final restored channel need not have a path using only \(L\) completion edges. No extra completion is resampled after observing a favorable native or pivotal record. For fixed \(L\) and \(\varepsilon_c<1\), vanishing paid native loss would preserve any given positive \(\mathcal D_R^{(L)}(\alpha)/R\); that positive lower input is still unproved.

## 4. Completion can have a first-order loss

Let \(\theta_{H_0}(s)\) be the full conditional connection probability. Conditioning on one physical edge at a time gives the exact derivative
\[
\theta'_{H_0}(s)
=\sum_{e\notin H_0}P_s(e\text{ is pivotal}\mid H_0)
=\sum_{\{C,D\}}m_{CD}(1-s)^{m_{CD}-1}
 P_s(CD\text{ is pivotal in the quotient}\mid H_0).
\tag{CQ10}
\]
Pivotality in each expression is evaluated with that edge or quotient bundle removed, so it is independent of the corresponding opening bit. The second expression groups physical parallel edges before applying the chain rule.

Consequently
\[
\boxed{
E[\theta_{H_0}(\alpha)-\theta_{H_0}(\alpha(1-\varepsilon))]
=\int_{\alpha(1-\varepsilon)}^\alpha
 E\!\sum_{e\notin H_0}P_s(e\text{ pivotal}\mid H_0)\,ds.
}
\tag{CQ11}
\]
The outer native and endpoint law is fixed throughout. At finite volume the integrand is a finite polynomial and the interchange is immediate. In particular, the first-order coefficient at \(\varepsilon=0\) is
\[
\alpha\,E\sum_{e\notin H_0}P_\alpha(e\text{ pivotal}\mid H_0).
\]
It counts the expected open pivotal completion edges of the actual full-current support. It is not bounded here uniformly on growing scales.

The linear order cannot generally be improved. A finite graph made of two disjoint sourced paths joined by one bridge has no native occupation of that bridge: each source pair lies on its own side and a parity crossing of the bridge is forbidden. Full joining occurs precisely when completion opens the bridge. Thus \(\theta(s)=s\), and thinning loses exactly \(\alpha\varepsilon\). The source-pair relations remain true throughout. This is a finite-graph example, not an upper bound for the three-dimensional critical lattice.

For \(E_L\) the same differentiation, or (CQ6), gives
\[
s\,\partial_s q_L(s\mid H_0)\le Lq_L(s\mid H_0).
\tag{CQ12}
\]
Indeed, every open pivotal edge for \(E_L\) lies on every witnessing path, including one with at most \(L\) completion edges. This is the controlled pivotal budget behind (CQ6). Full joining need not have a scale-independent bound on its required number of completion edges. Completion thinning therefore requires a separate analysis from the native parity thinning argument.

## 5. A fixed macroscopic relay catalogue has a paid cost

Consider a deterministic template consisting of two distinct physical edges \(e=\{u,x\}\), \(f=\{y,v\}\). Require that \(u\in A\), \(v\in B\), and \(x,y\) belong to one native component \(C\notin\{A,B\}\). Let the fixed inner ports \(x,y\) be source-free and separated by a distance comparable to \(R\). Both edges are then absent from \(H_0\). Conditional completion activation costs exactly \(\alpha^2\).

The native template event implies \(x\leftrightarrow y\) in \(H_0\), hence in the full current support. The original-law envelope [CB4--CB6](critical-bond-cost.md) therefore gives on the inherited SQ scales
\[
\boxed{
P_R(\text{template succeeds})
\le \alpha^2P_R(x\leftrightarrow y\text{ in }H_{\rm cur})
\le C\alpha^2 A_R^2/R^3.
}
\tag{CQ13}
\]
The observation ports have the same source-free margins required by that envelope. This calculation first pays the independent completion and then bounds the native event by a full-support event. It never treats a conditional native-component law as a vacuum-current law.

For a deterministic catalogue of \(M_R\) such templates, even an adaptive choice from the catalogue has total success probability at most
\[
\min\{1,C\alpha^2 M_RA_R^2/R^3\}.
\tag{CQ14}
\]
No independence between templates is needed. A constant contribution through this particular macroscopic-port construction therefore requires
\(M_R\gtrsim R^3/A_R^2\gtrsim R^2\).
This does not bound every relay in (CQ3): its attachment ports are random, some are close together, and its components can have many contacts. Treating a random component as one abstract label does not turn it into one fixed physical template.

## 6. Original weighting and the remaining estimate

All averages use the same endpoint prior
\[
\pi_{\Gamma,R}(a,b,c,d)
=\frac{\prod_{i=1}^4f_{i,R}(x_i)\,
        G_\Gamma(a,c)G_\Gamma(b,d)}
       {C_{13,\Gamma,R}C_{24,\Gamma,R}}
\]
where \((x_1,x_2,x_3,x_4)=(a,b,c,d)\), followed by the two original native source laws. Define
\[
\mathscr A^{(L)}_{\Gamma,R}
=E_{\pi_{\Gamma,R},\,\eta_r,\eta_b}
       [g(a,b,c,d)\,j(q_L(\alpha\mid H_0))].
\]
The full source probability dominates \(E q_L\). The sharp removal-of-reveal theorem gives
\[
\mathcal D_{\Gamma,R}\ge
\bar g_{\Gamma,R}\,
j\!\left(\frac{\mathscr A^{(L)}_{\Gamma,R}}
              {\bar g_{\Gamma,R}}\right).
\tag{CQ15}
\]
First take free exhaustion at fixed \(R\). The left side and \(\bar g\) have their established limits; a limsup suffices for the bounded certificate average on the right. On the inherited SQ scales, switching retains
\(D_R(f_1,f_2,f_3,f_4)=2C_{13,R}C_{24,R}\bar p_R\)
and the same positive Wick fraction. No quotient-component convergence is required.

The actual unestimated quantity is the original mass of useful neutral relay records, for example \(\mu,V\) in (CQ5) or \(\mathscr A^{(2)}_{\Gamma,R}/R\). The existing TH bounds concern visits of the individual native source components. They do not give a lower mean or bounded second moment for joint attachments to neutral components of the full native union. Replacing those attachments by independent vacuum connections or by an unweighted quotient count would change the measure.

The new reduction can therefore improve a conditional certificate and preserve it under controlled completion thinning, while the presently paid critical lower bound remains the inherited one. Equations (CQ13)--(CQ14) exclude obtaining constant original mass from a fixed small catalogue of macroscopic relays; they do not exclude random source-adapted relay networks.

## Verification

The quotient independence follows from disjoint sets of physical Bernoulli edges. The relay formula is an exact product of independent branch failures. The thinning argument uses a retained witness path, the information inequality uses a positive power series, and the derivative follows by one-edge conditioning. The catalogue estimate uses the already-proved original-law connectivity envelope. No numerical experiment or additional critical exponent is used.


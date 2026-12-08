# Two-port neutral paths pay two separate connections

For the [conditioned doubled-current law](ward-neutral-wire-local-coupling.md), there is a sharper comparison when a changed neutral piece touches the rest of the support at only two ports. Reaching a port from the test is not enough: the response to replacing the piece costs the product of its **internal transmission change** and an **external return**. Neither factor requires an estimate on a high-degree quotient of the entire host.

Split the finite conditioned record into edge-disjoint graphs \(H\) and \(K\) with exactly the two vertices \(s,t\) in common. Every queried edge and both magnetic source vertices belong to \(H\), with no queried edge in \(K\). The boundary identifications must satisfy this separation after including all forced exterior information; neutral pieces sharing additional forced components cannot be separated by pretending their ports are distinct. Fixed forced edges may be contracted within either graph for the partition function, but not for deciding a queried cut. Let \(P\) be the exterior optional FK law on \(H\) with the original conditioned edge parameters and no added \(st\) connection. Define \(C=\{s\leftrightarrow t\text{ in }H\}\), including forced edges in that connectivity.

Sum the isolated \(q=2\) partition weights in \(K\), with \(s,t\) distinct as vertices, into \(z_0,z_1\) according as the two ports are disconnected or connected. Write \(\lambda=z_1/(z_0+z_1)\), the port connection probability in the internally forced, otherwise free piece. Gluing to any fixed exterior support subtracts two from the sum of component counts unless both graphs already connect \(s,t\), when it subtracts only one. Thus the exterior law after gluing is tilted by \(1+\lambda{\bf1}_C\); conditional on the exterior, the interior transmits with probability \(\lambda\) on \(C^c\) and \(2\lambda/(1+\lambda)\) on \(C\). This also proves exact one-port removal (the component correction is then constant), and applies to forced wires in either piece. For partition weights, a single effective \(st\) edge with opening parameter \(2\lambda/(1+\lambda)\) is equivalent to the whole interior.

## A forced magnetic bridge

Let \(B\) be the event that a specified forced occupied edge \(e\) separates the two magnetic sources when removed, with the two sources connected before removal. Assume the conditioned original odd record already connects the two sources in \(H\); in particular the pre-removal connectivity is automatic. This holds when the two magnetic sources are the only odd vertices of a forced parity subgraph and the replaced piece has no magnetic vertices in its interior and contributes even parity at both ports. It is also enough to define \(B\) with a fixed forced path explicitly retained in \(H\). Then \(B\) is decreasing in exterior optional edges. Let \(D\subset B\) be the configurations for which wiring \(st\) destroys the bridge. On \(D\) both ports belong to opposite sides of the bridge in its original component, so \(D\subset C\), even when \(C\) itself is not forced. Consequently the bridge probability \(b_\lambda\) in the full record satisfies
\[
 b_\lambda
 =\frac{b+\lambda[P(B\cap C)-2P(D)]}{1+\lambda c},
 \qquad b=P(B),\quad c=P(C).
\]
In particular, for two actual neutral pieces with effective strengths \(\lambda,\lambda'\),
\[
 b_{\lambda'}-b_\lambda
 =-(\lambda'-\lambda)
 \frac{bc-P(B\cap C)+2P(D)}{(1+\lambda c)(1+\lambda'c)}.
\]
The exact coefficient is nonnegative by FK since \(B\) decreases and \(C\) increases. It is at most \(2bc\), since \(P(D)\le P(B\cap C)\le bc\). This gives a relative bridge bound
\[
 |b_{\lambda'}-b_\lambda|\le 2b\,c\,|\lambda'-\lambda|.
\]
A strong-looking piece on a dangling part has exactly zero effect when the exterior never connects the ports. The estimate does not apply unchanged to optional queries: it holds after conditioning them if the bridge test is decreasing there, but a changed piece can also reweight the distribution of the query pattern.

## A summable test for thin routes

Both factors can be bounded on their **separate** forced quotients. For instance, if an interior necessary connection has to traverse \(L\) optional edges in series, with parameters \(p_i\), then the connection probability of the free series after contracting forced edges is exactly \(\prod_i p_i/(2-p_i)\). With internal bridges in series, the separated component-count formula gives the product, even if one-port subgraphs are attached along the series. If both versions of the piece obey this bound (with the smaller common \(L\) and a common upper bound on the individual parameters), the absolute difference does too. If the exterior connection also has a length penalty, multiply the two penalties instead of summing them. For instance with bounded degree on each corresponding quotient and subcritical weighted path counting, independent optional path bounds on each side give \(O(\lambda_0^{L_K}\lambda_1^{L_H})\) for the relative error, for \(\lambda_0,\lambda_1<1\). This includes configurations in which the changed ports are already near the test endpoints, so the previous single-hit bound is vacuous.

In an original fixed-record sum with magnetic weights \(w_j\), the absolute error for these replaceable pieces is bounded by \(2\sum_j |w_j|b_jc_j|\lambda_j'-\lambda_j|\), with exact zero for one-port pieces. To obtain an original Ward estimate one must identify enough genuine one- or two-port pieces **before** conditioning on optional edges used in either transmission. A realized open cluster with two exits is not by itself such a decomposition: selection can bias both optional laws. We have not bounded the weight of records with three or more ports, nor computed the signed surviving Ward coefficient.

# The excursion probability for two neighboring sources

Let \(e=\{0,e_1\}\) and sample the ordinary \(0,e_1\) sourced current in the critical three-dimensional zero-field nearest-neighbor infinite free state. From \(0\) read its native odd-edge trail to the **first** arrival at \(e_1\), using any predetermined local priority orders. Let \(p(D)\) be the probability of reaching the boundary of \(Q_D(0)\) before that arrival. On the square-marginal branch, for every such priority prescription,
\[
                       p(D)=D^{-3/2+o(1)}                             \tag{A1}
\]
at **all** integer radii \(D\to\infty\). The bounds are uniform in the orders, so (A1) also holds for independently randomized orders. This gives a matched physical lower and upper exponent for a long native return to a microscopic source neighborhood. The endpoints in this experiment are prescribed adjacent sources; a middle piece cut from a remote four-source trajectory has an additional past and a terminal continuation.

## The energy derivative forces the native trail to cross a remote bond

Work first in a finite free box. For a lattice bond \(f=ij\) write \(E_f=\sigma_i\sigma_j\), and \(G_e=E E_e\). The weight of a legal backbone \(\gamma\) from the two sources is
\[
   \rho(\gamma)=\prod_{b\in\gamma}\tanh J_b\,
                  z_{\Lambda-I_\gamma}(J)/z_\Lambda(J)
\]
in the high-temperature expansion. The partition ratio is nonincreasing in each \(J_f\). For an unqueried bond this follows from GKS by subtracting the two nearest-neighbor expectations in the logarithmic derivative; the two \(-\tanh J_f\) terms cancel. For a queried bond the numerator has no dependence on it and the denominator is increasing. Therefore
\[
  0\le \operatorname{Cov}(E_e,E_f)=\partial_{J_f}G_e
        \le c_{\beta_c}\,G_e\,\Pr^{0,e_1}\{f\in\gamma\},
       \qquad c_{\beta_c}=(\partial_J\log\tanh J)|_{\beta_c}.         \tag{A2}
\]
Differentiate the finite sum of actual positive weights; an edge can contribute from the traversed-bond factor only once. Thus a positive remote energy response must be supplied by a traversal in the original odd-edge backbone, for each fixed choice of priorities. [Backbone ratio and its monotonicity](thermally-filled-backbone.md) · [Backbone expansion, (5.13)–(5.16)](https://arxiv.org/html/2510.23423v2#S5).

A finite set of energy covariances has its ordinary infinite-volume limit. The native readout passes to this limit by stopping at the boundary of an increasing fixed cube before free exhaustion. The possible discrepancy is bounded by the escape of the positive source component at fixed source separation, as in the [fixed-scale native exhaustion argument](layer-backbone-intersection.md). Equivalently one can pass to the limit by using the finite-volume version of (A6): on its left, hitting the boundary of a fixed cube before the terminal is a local event involving only finitely many edge parities and orders, and the right-hand side uses spin correlations and upper bounds by infinite-volume magnetic legs.

## An ordinary physical thermal shell

Put \(q(j)=G(je_1)\), \(u_r=\sum_{Q_r}G\), \(H_r=u_r/r^{3/2}\), \(A_r=\max_{s\le r}H_s\), \(B_r=\sum_{Q_r}G^2\). Write \(K(z)=\operatorname{Cov}(\sum_{e'\ni0}E_{e'},\sum_{f\ni z}E_f)\). The upstream critical thermal-shell estimate supplies, at **every** sufficiently large \(R\), an integer \(n\) with
\[
 cR[H_R/(A_R B_R)]^{2/3}\le n\le c'R,\qquad
 \sum_{|z-ne_1|_\infty\le n/4}K(z)\ \ge\ c H_R^4/(A_R^2 B_R^2).
                                                                         \tag{A3}
\]
This uses the thick-shell part of its bound on the minimum of two energy observables. It involves the actual zero-field spin energy and requires no power law for the thermal exponent. [Thermal shell (1)][THERM]

All summands are nonnegative. One of the six bonds incident to \(0\) supplies at least one sixth of (A3). Rotate the covariance (including its remote window) to put that bond at \(e=\{0,e_1\}\). This step affects no choice of exploration priorities: (A2) applies to the resulting fixed covariance for **any** orders. Let \(Q'\) be the rotated remote window enlarged by one lattice unit, and \(N=|\gamma\cap Q'|\) count distinct sites. Each traversed bond counted at a remote \(z\) is incident there, with at most six choices per site. From (A2)–(A3),
\[
                 E^{0,e_1}N\ge m_R:=c\, H_R^4/(A_R^2 B_R^2) .       \tag{A4}
\]
The constant absorbs the fixed positive \(G_e\). Every site of \(Q'\) lies at distance between \(cn\) and \(Cn\) from both endpoints for large \(n\).

## Removing the occupation bias

Let \(V_n=1+u_{\lceil C n\rceil}\), \(L_n=C n^3 q(\lfloor cn\rfloor)^2/G_e\), with fixed geometric constants. For every integer \(k\ge1\),
\[
                  E N^k\le k!\,C^k L_n V_n^{k-1}.                   \tag{A5}
\]
Expand in ordered lists of \(k\) tagged vertices, with repetitions permitted. Sort the labels by first visit, including coincident labels consecutively, and sum over at most \(k!\) orders. In each chain the two external source legs cost at most \(q(\lfloor cn\rfloor)^2/G_e\) by GKS and axial comparison; there are \(O(n^3)\) choices for one location and each internal magnetic row costs at most \(u_{\lceil C n\rceil}\). Every segment after a cut has the magnetic upper bound in its inherited graph. Equal positions cost the diagonal kernel \(G(0)=1\).

Taking successive moments in (A5) gives \(E[N\mathbf1_{\{N>T\}}]\le C L_n\exp[-cT/V_n]\) for \(T\ge C V_n\). For example use \(N^{k+1}/T^k\), then choose \(k\) a sufficiently small multiple of \(T/V_n\). The polynomial factor from \((k+1)!\) is absorbed by decreasing the exponential constant. Set \(T=C V_n[1+\log_+(CL_n/m_R)]\) with \(C\) sufficiently large. At least half of (A4) is retained and \(N\le T\) there. This gives the finite-radius lower bound
\[
      p(\lfloor n/2\rfloor)\ \ge\
              \frac{c m_R}{V_n[1+\log_+(CL_n/m_R)]}.                 \tag{A6}
\]
The rotated window and the count entered only to prove this excursion event on the unrotated original adjacent-source law.

On the square-marginal branch the directional bounds give \(H_R,\ 1/H_R,\ A_R,\ B_R=R^{o(1)}\) as upper bounds, \(n=R^{1+o(1)}\), \(m_R\ge R^{-o(1)}\), \(V_n=n^{3/2+o(1)}\), \(L_n=n^{o(1)}\) as an upper bound. Thus (A6) gives \(p(\lfloor n/2\rfloor)\ge n^{-3/2-o(1)}\) on these located radii. To get all radii take \(R=\lceil D^{1+\epsilon}\rceil\) for fixed \(\epsilon>0\). Its located \(n/2\) exceeds \(D\) eventually, and the nested escape events give \(p(D)\ge D^{-(1+\epsilon)3/2-o(1)}\). Send \(\epsilon\) down to zero. The opposite bound \(p(D)\le6q(D)/G_e=D^{-3/2+o(1)}\) is [(M2)](reflected-native-excursion.md). This proves (A1). In particular this microscopic bridge has a polynomial return tail at the same exponent as the outer-scale cost in the earlier four-source [upper estimate (E2)](native-excursion-return.md). Coupling such a bridge into a section of the macroscopic sourced path while preserving both exterior legs remains a distinct step.

## Two separated source windows at a smaller scale

Let \(1\ll t=D^{\alpha+o(1)}\) with \(0\le\alpha<1\) and choose two fixed nonnegative smooth profiles of compact, mutually separated supports, each positive on a ball. At scale \(t\), take the genuine endpoint law proportional to \(f(a/t)g(v/t)G(a,v)\), then its ordinary native backbone. On the square-marginal branch,
\[
 \Pr\{\gamma\text{ reaches distance }D\text{ from its starting endpoint}\}
                 =(t/D)^{3/2}D^{o(1)} .                              \tag{A7}
\]
In particular the return exponent stays sharp when the two sources prescribing the mouth move a growing distance apart. The two profiles and the incident priorities may be fixed once for the entire experiment. For bounded \(t\) the same proof applies whenever each lower source box used below contains the required lattice sites; (A1) covers the adjacent fixed pair separately.

To verify the source transfer, the [critical energy calculation, (4) and (8)][GRAM] gives two ingredients. First, at *every* sufficiently large integer \(n\), the thick directed cube in (A3) has total thermal mass at least \(n^{-o(1)}\) on the square-marginal branch. Its proof of (8) takes the larger comparison radius \(n^{1+\epsilon}\) for any fixed \(\epsilon>0\), and then lets \(\epsilon\downarrow0\). Retain one source-bond orientation as above. Second, for each remote bond \(h=\{i,j\}\) there are unit Hilbert-space vectors \(v_s^{(h)}\) with the exact identity
\[
 C_h(a,b):=\operatorname{Cov}(E_h,\sigma_a\sigma_b)
 =\rho_h(a)\rho_h(b)\|v_a^{(h)}-v_b^{(h)}\|^2,\qquad
     \rho_h(s)=[G(i,s)+G(j,s)]/2 .
\]
To a given \(a\) translate the entire remote cube and the selected neighboring bond \(aa'\) supplying its thermal lower bound. Summing over the remote \(h\)'s in this translated cube with their bounded multiplicity gives \(\sum_h C_h(a,a')\ge n^{-o(1)}\). For any \(v\) in the other \(t\)-scale window and \(n=\lceil3D\rceil\), the distances of \(a,a',v\) from each remote endpoint are comparable to \(n\). Their three \(\rho_h\)'s are between \(n^{-3/2-o(1)}\) and \(n^{-3/2+o(1)}\) uniformly. The two neighboring \(\rho_h(a),\rho_h(a')\) are also directly comparable by single-step GKS. The triangle inequality in this actual thermal tensor gives
\[
 C_h(a,a')\le 2\frac{\rho_h(a')}{\rho_h(v)} C_h(a,v)
               +2\frac{\rho_h(a)}{\rho_h(v)} C_h(a',v).
\]
The two coefficients are at most \(n^{o(1)}\). Consequently these two source-pair responses together retain at least \(n^{-o(1)}\) total remote mass. This statement concerns a sum over the two possible starts.

Choose \(a\) from a lower box of the first source profile, shrunk by one lattice step so \(a'\) also has a fixed positive weight; choose \(v\) in a lower box of the second profile. There are at least \(c t^6\) such pairs. All translated remote cubes lie in a single enlarged observation region \(S\) of volume \(O(D^3)\) at distance greater than \(D\) and at most \(CD\) from both source supports. Translate the remote cube rather than changing either source profile. Each possible actual \((a,v)\) occurs in the two-start sum at most twice, since the chosen bond orientation is fixed for this \(n\). By positivity and the preceding estimate,
\[
 \sum_{a,v}f(a/t)g(v/t)\sum_{h\text{ incident to }S} C_h(a,v)
                       \ge c t^6 D^{-o(1)} .
\]
Apply (A2) with endpoints \((a,v)\); its proof applies for arbitrary distinct sources. Count nearby sites in a one-step enlargement of \(S\). The true pair normalizer is \(t^{6-3/2+o(1)}\), by the uniform directional magnetic bounds on the fixed separated profiles. The resulting mean number of occupied remote sites is at least \(t^{3/2} D^{-o(1)}\). In (A5) integrated against the same profiles the prefactor \(L_n\) is at most \(t^{3/2}D^{o(1)}\), since the endpoint convolutions cost at most \(Ct^3D^{-3/2+o(1)}\) each before division by that one normalizer. The tagged moment truncation costs \(D^{3/2+o(1)}\) and proves the lower bound in (A7). For the upper bound integrate (M2) against the true endpoint law; its denominator cancels the endpoint two-point weight, giving \(C t^6q(D)/\sum f gG\). This has precisely the required exponent.

There is also a branch-free polynomial lower bound for the microscopic-source experiment:
\[
                       p(D)\ge c D^{-15}/\log(2+D).                  \tag{A8}
\]
For this estimate use [the unrestricted thermal bound after (9)][GRAM]. Explicitly its choice of comparison radius \(R=\lceil C D^{10/3}\rceil\) gives \(h_R^2/(1+B_{CR})^2\ge cD^{-16}\), \(h_R=u_R/R^3\), using \(u_R\ge cR^{6/5}\) and \(1+B_{CR}\le C\sqrt{u_R}\). With \(n=\lceil3D\rceil\) and an enlarged fixed constant, the same choice satisfies its condition (5). Its thick-shell estimate (8) therefore gives a sum at least \(c D^{-13}\). Use (A4)–(A6) on that shell with \(V_n\le C D^2\) from the integrated infrared bound and \(L_n\le C D^3\). This proves (A8) without choosing a magnetic exponent. It measures a long excursion on the original adjacent-source law and improves the exponential cost of forcing one particular lattice route.

## Moving one endpoint while the other three stay far away

In fact the exponent in (A7) holds for **each fixed pair** of lattice endpoints \(a,v\) with \(|a-v|_\infty=t\to\infty,\ t=D^{\alpha+o(1)},\ 0\le\alpha<1\), uniformly in its direction. A local comparison removes the two-start sum in the preceding argument. There is a fixed constant \(L\) such that whenever \(a'\sim a\), \(v,i,j\notin Q_L(a)\) are distinct, and \(h=ij\) is a bond,
\[
               C_h(a',v)\ \le\ C C_h(a,v) .                           \tag{A9}
\]
All couplings in the fixed source neighborhood are the usual positive critical ones. The cost in (A9) is independent of the positions of the three exterior labels.

For completeness take independent spin copies \(\sigma,\sigma'\), set \(\eta_x=\sigma_x\sigma'_x\), and condition on \(\eta\). Then \(\sigma\) is Ising at coupling \(2\beta_c\) on bonds joining equal \(\eta\), with independent color domains. Draw the ordinary Edwards–Sokal bond configuration for this conditional spin law. The identity
\[
 C_h(a,v)=\tfrac12 E[(\sigma_i\sigma_j-\sigma'_i\sigma'_j)
                       (\sigma_a\sigma_v-\sigma'_a\sigma'_v)]
\]
shows that \(C_h(a,v)/2\) is the joint probability that \(\eta_i\ne\eta_j,\eta_a\ne\eta_v\) and both same-color endpoint pairs are open-connected. The two paths have opposite \(\eta\) colors. The joint law on \(\eta\) and its compatible open-bond graph has weight \(2^{k(\omega)}\prod_{xy:\eta_x=\eta_y}e^{-2\beta_c}\prod_{b\in\omega}(e^{4\beta_c}-1)\), up to normalization. Thus any feasible modification of the site colors in a fixed cube and the bonds incident to it has conditional probability at least a fixed positive constant given their exterior, since modifying finitely many bonds changes the component count by a bounded amount. The equality of \(\eta\) is enforced on open bonds. This is the [two-color local completion for the thermal observable][COMP]; here the second magnetic endpoint stays outside the modified cube.

Take, for example, \(Q=Q_{10}(a)\) and \(L=12\). If a filling for the event rooted at \(a'\) exists, select two simple disjoint colored paths witnessing it. Keep the path from \(a'\) from its last exit port \(c\) onwards, including the departing crossing bond. If the opposite-color path between the two other exterior endpoints visits \(Q\), keep it up to its first port \(d_1\) and after its last port \(d_2\), together with its entering and departing crossing bonds. All these exterior pieces are from the same original filling. When \(d_1,d_2\) are distinct, \(c,d_1,d_2\) are three distinct outer boundary vertices. It suffices to connect \(a\) to \(c\) and \(d_1\) to \(d_2\) along two vertex-disjoint paths inside \(Q\).

Here are the needed paths including at corners. Take the annulus of cubical shells of radii \(4,\ldots,10\) about \(a\), with their connecting bonds. Each shell remains connected after deleting up to two vertices: at any shell vertex \(w\) its consecutive neighbors on the surface are joined in the incident unit squares by their opposite corners. These neighbors and corners form a simple cycle avoiding \(w\), still connected when one other vertex is removed. Starting with any path, this cycle lets one bypass first one removed vertex, then the other while avoiding the first. Adjacent shells have at least three vertex-disjoint radial connecting bonds, so the whole annulus remains connected after two deletions. By the set version of Menger's theorem the three given outer ports are linked by vertex-disjoint paths in this annulus to the three inner gates \(a+(4,0,0),\,a+(-4,0,0),\,a+(0,4,0)\), in some order. From the gate assigned to \(c\) go radially straight to \(a\) at height \(z=a_3\). From each remaining gate step once inward, rise one step in \(z\), and join them in that upper plane inside the strict inner cube. The two completed paths are vertex-disjoint. If the second path has no port, use just the first connection. If it has one port (it touches the cube at just that one vertex), keep that vertex with both original crossing bonds and use dummy distinct ports in the same construction to ensure that the first connection avoids it.

Assign the original two colors to the indicated disjoint pieces, open the required bonds, and close every other affected bond. This is a feasible filling for the event rooted at \(a\). Given each exterior admitting the original event, the conditional probability of the new event is therefore at least a uniform constant. Compare conditional expectations and exhaust the graph to prove (A9). The auxiliary two-color law is used to compare **physical spin derivatives**. The backbone lower bound comes from (A2) in a single native sourced current.

Now for each fixed \(a,v\), select the advantageous neighboring bond \(aa'\) and its thermal shell at \(n=\lceil3D\rceil\). The Gram triangle comparison and (A9) imply \(\sum_h C_h(a,v)\ge D^{-o(1)}\); all exterior labels are clear of the local modification. Equations (A2), (A5) and the same truncation use the actual \(G(a,v)=t^{-3/2+o(1)}\) in both the lower occupation and the tagged prefactor. As before (M2) provides the matching upper bound. This proves
\[
 \Pr^{a,v}\!\{\Gamma\text{ reaches }\partial Q_D(a)\}
                   =(t/D)^{3/2}D^{o(1)}                              \tag{A10}
\]
for the stated fixed pairs. The proof holds for each fixed priority prescription. In particular the thermal lower bound is attained on an ordinary uncut single bridge, even though the corresponding return inside a macroscopic four-source record still has to survive its two exterior legs and its history of deleted bonds.

## A prescribed remote site or smaller target cube

The shell argument also fixes the angle and the size of the target. Let \(n\to\infty\) be integral, \(\nu\) a signed coordinate axis, \(|a-v|_\infty=t=n^{\alpha+o(1)}\) with \(0\le\alpha<1\), and put \(S=a+n\nu+Q_s\) for \(1\le s\le n/20\). On the square-marginal branch,
\[
 \Pr^{a,v}\{\Gamma\cap S\ne\varnothing\}
       =\frac{s^{3/2}n^{-3+o(1)}}{G(a,v)}
       =\left(\frac{(1+t)s}{n^2}\right)^{3/2} n^{o(1)} .            \tag{A11}
\]
The subpower factors are in the outer distance \(n\); the statement includes bounded \(s\). For \(h=\{a+n\nu,a+(n+1)\nu\}\) there is even the fixed-edge estimate
\[
             \Pr^{a,v}\{h\in\Gamma\}
                    = n^{-3+o(1)} /G(a,v).                           \tag{A12}
\]

Indeed [the reflected thermal calculation, (7)][GRAM] permits **any** nonempty deterministic set \(P\) in its small central patch. Choose \(P=Q_{\lfloor s/8\rfloor}\) and normalize its reflected double sum by \(|P|\). Each displacement has multiplicity at most \(|P|\); all translated positions lie within \(s/2\) of \(a+n\nu\). Comparing at radius \(n^{1+\epsilon}\) as in that source and letting \(\epsilon\downarrow0\) gives \(\sum_{z\in a+n\nu+Q_{\lfloor s/2\rfloor}}\operatorname{Cov}(\mathcal E_a,\mathcal E_z)\ge c(1+s)^3 n^{-3-o(1)}\). For bounded \(s\) take \(P=\{0\}\). This estimate is uniform in the size of \(P\). Keep a root bond supplying a sixth of that sum. Apply the Gram transfer and (A9) to each remote bond, preserving the chosen target cube and the same actual fixed pair \((a,v)\). For bounded \(t\) where \(v\) lies inside the fixed modification radius, directly compare the two-root pair to the neighboring pair by the same local completion: keep each opposite-color path from its last port in a common fixed cube containing both roots onward. Join those two exterior ports to the unordered two desired interior sites by disjoint paths, which exist by two-vertex connectivity and set-Menger. This costs a uniform finite constant for the bounded range of separations in question. Equation (A2) therefore gives for \(N_S=|\gamma\cap S|\)
\[
                  E N_S\ge c (1+s)^3 n^{-3-o(1)}/G(a,v).
\]
The marked bond at \(z\) itself uses \(z\) on the path; if an enlarged cube is used for an intermediate convention, the original smaller reflected patch leaves the necessary one-site margin.

Use (A5) with the anchor restricted to \(S\), with prefactor \(L=C(1+s)^3 q(\lfloor cn\rfloor)^2/G(a,v)\) and internal row sum \(1+u_{Cs}\). The ratio of \(L\) to the preceding lower mean is at most \(n^{o(1)}\). Its truncation thus gives the lower estimate in (A11). To prove the matching upper, read the red path at its first visit to \(S\), then until it first leaves the radius-\(2s\) cube about that site. The magnetic terminal is distant. In the dense case choose one of \(k_s=\lfloor s^{3/2-\delta}\rfloor\) distinct sites in this interval; they belong to a cube of \(O((1+s)^3)\) sites at distance at least \(cn\) from both endpoints. The ordered two-leg bound charges \(q(\lfloor cn\rfloor)^2/G(a,v)\) per site and division by \(k_s\) is valid. In the sparse case sum over the possible first site and apply [the outgoing interval cooling bound (I2)](interlaced-approach.md) with \(v_s=s^{-3/2+\delta/2}\). Its summed sparse cost is at most \(1/k_s\) for large \(s\); the remaining endpoint leg from any exit is still at distance at least \(cn\). Bounded \(s\) uses \(k_s=1\). Send \(\delta\downarrow0\) to finish (A11).

For (A12), the input [fixed axial bond-energy estimate (1)][GRAM] gives \(C_h(a,a+\nu)=n^{-3+o(1)}\) at every \(n\). The same one-endpoint transport and (A2) now lower-bound traversal of this **particular** bond. The ordinary magnetic leg from each source to either endpoint gives the upper bound. The observed matches in (A11)–(A12) thus include genuinely microscopic targets. Their two physical sources prescribe the returning bridge in advance.

## Arbitrary target direction and magnetic triangle

The target bond can in fact be prescribed at every angle, and the source separation can be as large as either exterior leg. Fix a bond \(h=\{x,x+\omega\}\) and any distinct magnetic sources \(a,v\). Write \(r=\min(|a-x|_\infty,|v-x|_\infty)\). On the square-marginal branch, uniformly as \(r\to\infty\), for every fixed deterministic choice of local priorities,
\[
 r^{-o(1)}\frac{G(a,x)G(v,x)}{G(a,v)}
 \ \le\ P^{a,v}(h\in\Gamma)
 \ \le\ C\frac{G(a,x)G(v,x)}{G(a,v)}.                              \tag{A13}
\]
In particular a fixed macroscopic triangle with all sides comparable to \(R\) has bond-traversal probability \(R^{-3/2+o(1)}\). The bound applies to fixed endpoints, including triangles pointing in different directions as \(R\) varies. The subpower in (A13) depends only on the nearer distance to the mark.

Choose the nearer source as the thermal root, say \(a\). This choice is purely in the symmetric spin covariance and does not reverse the native path or its priority prescription. Translate \(a\) to zero and use a cubic lattice symmetry so \(x=(k,b,c)\), \(k\ge b,c\ge0\). If \(b\ge1\), reflection across the diagonal plane \(z_1-z_2=k\) sends \((k,b,c)\) to \((k+b,0,c)\). The full stars at zero and at \(x\) lie in its closed lower half-space, since their largest coordinate differences are at most \(1\) and \(k-b+1\), respectively. Use the corresponding reflection in coordinates 1 and 3 to absorb \(c\) if it is positive. This sends \(x\) to \(m e_1\), \(m=|x|_1\), while transporting its marked bond vector \(\omega\) to some signed coordinate vector \(\xi\). Apply [the Messager–Miracle-Solé inequality for spin monomials, (5.2)][MMS] at each reflection to the two spins on the root bond \(\{0,\xi\}\) and the two on the current image of \(h\). The root bond stays fixed and the remote one is reflected. Terms on a mirror can be included since those spins are fixed by reflection. All bond means are equal by lattice symmetry, so the same inequality holds for the covariances. Thus, restoring the original coordinates and writing \(a'\) for the neighbor given by the root bond,
\[
 C_h(a,a')\ \ge\ \operatorname{Cov}(E_{\{0,\xi\}},E_{\{0,\xi\}+m e_1})
            \ \ge\ r^{-o(1)}G(a,x)^2.
\]
The last inequality uses [the fixed axial energy bound (1)][GRAM], which holds for longitudinal and transverse bonds, and the square-marginal magnetic asymptotic. This proof prescribes the orientation of the remote bond itself. Summing the reflection termwise also gives \(K(x)\ge K(|x|_1 e_1)\) for the isotropic local energy covariance.

If \(|v-a|_\infty>L\), apply the Gram triangle and (A9) before taking any asymptotics in the farther leg. The single-step comparison \(G(z,y')\ge G(z,y)G(y,y')\) for neighbors makes \(\rho_h(z)\asymp G(z,x)\) at every \(z\), and \(\rho_h(a')\asymp\rho_h(a)\). Hence
\[
 C_h(a,v)\ge c\,\frac{G(v,x)}{G(a,x)} C_h(a,a')
          \ge r^{-o(1)}G(v,x)G(a,x).
\]
For bounded source separation covered by the modification cube, the two-root completion in the proof of (A11) compares \(C_h(a,v)\) directly with \(C_h(a,a')\) at a fixed cost and the two magnetic legs are comparable by boundedly many single steps. This covers every distinct source pair as \(r\to\infty\). Apply (A2) for the lower bound in (A13). For its upper bound, cut the actual oriented bond and sum the two orientations, retaining the original denominator and using the same single-step comparison.

There is an exact-scale consequence requiring no magnetic exponent or cold-side hypothesis. In the homogeneous infinite critical state, whenever \(r\) exceeds a fixed constant and \(a\ne v\),
\[
 \frac{G(a,v)P^{a,v}(x\in\Gamma)}{G(a,x)G(v,x)}
 \ \ge c\max_{z\in\{a,v\}}
    \frac{K(|x-z|_1 e_1)}{G(z,x)^2}.                               \tag{A14}
\]
Indeed for each \(h\ni x\) and \(a'\sim a\), the Gram triangle and (A9) gave \(C_h(a,v)\ge c[G(v,x)/G(a,x)]C_h(a,a')\). For a bounded magnetic source separation the two-root completion and single-step comparison give exactly this bound as well. Sum over both local stars and use (A2) on each \(h\), with \(\mathbf1_{h\in\Gamma}\le \mathbf1_{x\in\Gamma}\). The double sum on the right is \(K(x-a)\), bounded below by \(K(|x-a|_1e_1)\) by the same reflection. Repeating in the symmetric spin derivative with the other endpoint as root gives the maximum. The native order is fixed in both applications.

As a consequence, (A11) holds for a cube centered at any \(x\) whose distances to both magnetic sources are comparable to \(n\), even if \(|a-v|_\infty\asymp n\), provided the cube and its threefold enlargement retain that separation. Sum (A13) for one prescribed incident bond per site in the target cube to get its first occupation moment. The factorial moment and dense/sparse upper arguments used above now give \(s^{3/2}n^{-3+o(1)}/G(a,v)\) with the same outer-distance error. For a cube occupying a fixed small fraction of \(n\) and a macroscopic magnetic pair this yields a subpower lower bound on an ordinary hit of the prescribed cube.

[MMS]: https://arxiv.org/html/1912.07973v4#S5.E2
[COMP]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-non-gaussian-tangent/work/remote-anchor-contrast.md#3-a-canonical-actual-thermal-target-after-fixed-local-surgery
[GRAM]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/critical-energy-correlation.md
[THERM]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/thermal-shell-separation.md

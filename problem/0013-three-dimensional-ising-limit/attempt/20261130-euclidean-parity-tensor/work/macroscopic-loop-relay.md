# Four sources connected through two macroscopic windows

Use the square-marginal critical branch in three dimensions:
\(G(z)=(1+|z|)^{-3/2+o(1)}\) uniformly in direction and \(L(\beta_c e^{-v})=v^{-2/3+o(1)}\).
There are four fixed disjoint smooth nonnegative source profiles, paired in the ordinary two-point source law, and two cubes \(A,B\) of radius \(\lfloor R/20\rfloor\) centered at \(0,100R e_1\). They are disjoint from all four source supports. Let \(\Gamma_1,\Gamma_2\) be the two independent original source backbones. In an independent sourceless current, uniformly pair the odd half-edges at each vertex as in [the vacuum-loop identity](paired-vacuum-loop.md). Write \(U\) for the event that **a single paired loop** touches \(\Gamma_1\) in \(A\) and \(\Gamma_2\) in \(B\). At every sufficiently large integer \(R\),
\[
                  P_{\rm comparison}(U)\ge c_\epsilon R^{-\epsilon}
                     \quad\text{for every }\epsilon>0.              \tag{Y1}
\]
The two attachments can be a macroscopic distance apart. The extra current is used in a comparison experiment with a proved transfer to the original two-current law, given in (Y5).

## Positive ordinary visit density in each cube

Take the red seed from [the symmetric source construction](symmetric-source-window.md), including its translation-covariant, cubically symmetric choice of priority law. Its starting bump is centered at \((-4,0,0)\) in units of \(R\), and its terminal bump has eight components translated from that center by \(20(\pm1,\pm1,\pm1)\). The proof there gives
\[
 E|\Gamma_{\rm seed}\cap W|\ge R^{3/2-o(1)},\qquad
 W=\{|x_1|\le R/5,\ |x_2|,|x_3|\le5R\}.
\]
For every one of the seed bumps take a smooth larger bump equal to one on the rectangle of half-widths \((0.7,6.3,6.3)\) about its center and supported in the rectangle of half-widths \((1,7,7)\). Use their sum for the corresponding source profile. Each larger profile dominates *every* integer translate of its original profile by \(s\) in \(T=\{|s_1|\le R/2,\ |s_2|,|s_3|\le6R\}\), after scaling to the lattice. Use this fixed enlarged pair for red and the same enlarged pair translated by \(100Re_1\) for blue. The four labeled supports are mutually separated on scale \(R\).

Both enlarged and original pair normalizers have order \(R^{6-3/2+o(1)}\) on this branch. At each fixed \(s\) the positive weighted source sum for visiting \(x\) in the enlarged red experiment dominates the translated seed sum. Average the resulting normalized inequalities over \(s\). For \(x\in A\), \(x-W\subset T\), and translation covariance gives
\[
 p_1(x):=P(x\in\Gamma_1)\ge
 \frac{Z_{\rm seed}}{Z_{\rm red}}\frac{E|\Gamma_{\rm seed}\cap W|}{|T|}
       \ge R^{-3/2-o(1)}.                                             \tag{Y2}
\]
Translation gives the same bound for \(p_2(y)\) on \(B\). Each enlarged pair also has the usual ordered two-visit bound, in its own cube,
\[
 P(x,x'\in\Gamma_i)\le C h_i\,g(x-x'),\qquad h_i\le R^{-3/2+o(1)}.
\]
Indeed the two external endpoint convolutions cost at most \(R^{3-3/2+o(1)}\) each and are divided by the pair's one original source normalizer. The bounded-displacement envelope \(g\) is defined in (V2). This construction pays for the change to the two fixed broader profiles before testing any path.

## First and second moments of the marked connection

For each \(x\in A,y\in B\), use all bonds \(e\ni x,f\ni y\). Let \(Z\) count the resulting marked pairs for which the two visits in (Y2) occur and \(e\sim f\) in the independent vacuum current. Put \(\mathcal E_x=\sum_{e\ni x}E_e\) and \(K(z)=\operatorname{Cov}(\mathcal E_0,\mathcal E_z)\). With \(w=\tanh\beta_c/(1-\tanh^2\beta_c)\), independence and (V1) give
\[
 E Z\ge w^2\inf_A p_1\,\inf_B p_2 \sum_{x\in A,y\in B}K(y-x)
                       \ \ge R^{-o(1)}.                              \tag{Y3}
\]
For the last inequality apply the upstream [thermal reflection estimate (7)][ENERGY] with \(P=A\), reflected to \(B\) about \(x_1=50R\). Use comparison radius \(S=\lceil(100R)^{1+\delta}\rceil\). Its condition (5) holds eventually for every fixed \(\delta>0\), since \(u_S=\sum_{Q_S}G=S^{3/2+o(1)}\) and \(1+B_{CS}=1+\sum_{Q_{CS}}G^2=S^{o(1)}\). Its lower bound is \(c|A|^2(u_S/S^3)^2/(1+B_{CS})^2\). Sending \(\delta\downarrow0\) proves the needed \(R^{3-o(1)}\) lower bound on the double sum. No pointwise thermal lower estimate off the axis is needed.

For \(x,x'\in A,\ y,y'\in B\), let \(g_A=g(x-x')\), \(g_B=g(y-y')\), and \(q_R=q(\lfloor R\rfloor)\); it bounds every \(g\) for a step between cubes. If all four bonds lie on one paired loop, its cyclic orders cost at most \(C(q_R^2g_Ag_B+q_R^4)\) by (V2). If the two requested pairs lie on different loops, their joint cost is at most \(Cq_R^4\) by successive exposures in the residual vacuum. Coinciding bonds in one cube are covered by consecutive repeated tags, and endpoint shifts on a given bond cost only a fixed change in the envelope. Multiply by the two native two-visit bounds. There are \(O(R^6)\) choices of the first anchor in each cube and boundedly many orientations. For the two remaining sites use \(\sum_{Q_{CR}} g\le C u_{C'R}\), \(\sum_{Q_{CR}}g^2\le C(1+B_{C'R})\), by cubic shell counting and axial comparison. This gives
\[
 E Z^2\le C h_1h_2 R^6
       \big[q_R^2(1+B_{C'R})^2+q_R^4 u_{C'R}^2\big]\le R^{o(1)}.   \tag{Y4}
\]
Apply Cauchy–Schwarz to \(Z\mathbf1_{\{Z>0\}}\) to get (Y1). The conclusion keeps the matching labels: the same vacuum loop must visit both marked windows.

### Deterministic endpoints

The source smoothing in (Y2) can be removed using the [one-bond estimate (A13)](energy-native-excursion.md). Fix two cubes of radius \(cR\) whose centers are a distance comparable to \(R\) apart. Take any four fixed endpoints whose pairwise separations and distances from both cubes are between fixed positive multiples of \(R\). Every prescribed native priority order in both colors then has \(p_1(x),p_2(y)\ge R^{-3/2-o(1)}\), and the two-visit upper bounds used in (Y4) hold with \(h_i\le R^{-3/2+o(1)}\). Moreover the same diagonal energy reflection gives \(K(y-x)\ge K(|y-x|_1e_1)\ge R^{-3-o(1)}\) uniformly across the two cubes. Equations (Y3)–(Y5) therefore apply at **any displacement direction** and with these four deterministic endpoints. One can also prescribe the same chosen incident bond at each attachment for the native and vacuum paths: choose the vacuum bonds first and use (A13) to lower-bound their native traversals. The sum in (Y3) is still over the finitely many incident bond orientations at each site. The second moment and the total-union transfer only become easier under this additional requirement.

## What survives in the original two currents

In the original two-current experiment expose the blue backbone \(\gamma\), with tested-edge set \(I_\gamma\), and denote the native red backbone by \(\lambda\). Define \(D_0=\{E(\lambda)\cap I_\gamma\ne\varnothing\}\). Write \(F\) for the event that the occupied union has a component containing all four sources and a closed edge-simple trail meeting both \(A\) and \(B\) in that component. If \(J\) is the four-terminal joining event, then
\[
 P_{\rm original}(D_0)+P_{\rm original}(F)\ge P_{\rm comparison}(U),
 \qquad
 P_{\rm original}(J)\ge \tfrac12 P_{\rm comparison}(U).             \tag{Y5}
\]
In particular, if the first term were negligible compared with the right-hand side, the original four-source component itself would carry a macroscopic closed trail with this lower probability.

To prove (Y5), condition on the four source positions and the blue backbone and its priority order. The part of the comparison probability with red using a tested blue edge is at most the conditional original probability of \(D_0\); every tested blue edge touches the actual blue path. For a red backbone avoiding these edges, its unnormalized weight only increases on passing to the complementary graph \(H\), with the red priority order restricted. By [(BP3) and (ST3)](backbone-source-transfer.md), the sum of such contributions is at most \(G_H(a,c)/G(a,c)\) times the transferred probability of \(F\), red terminals \(a,c\). In this transferred law the \(H\)-source and whole-graph vacuum are independent, and adjoining the traced blue edges gives a union that contains the two paths and the successful entire paired loop. The existence of the closed edge-simple trail in \(F\) is a function of the *total* occupied union. Therefore (ST3), including the exposed blue edges, bounds this weighted transferred probability by the original conditional probability of \(F\). A zero \(H\)-normalizer means no avoiding path contributes. Sum the branches, average all original source weights, and use \(D_0,F\subseteq J\).

All transfer statements first hold in finite free boxes; for fixed \(R\) the lower bounds pass through exhaustion. One can first restrict the comparison paths and loop to a fixed large box. The loop tightness follows from (V4); the two-source escape upper bound [(M2)](reflected-native-excursion.md) gives path tightness for fixed sources on this branch. For the localized version of (Y5), restrict also the blue record to a fixed box, and in \(F\) require finite connecting paths as witnesses. Finite records transfer with the same argument because the two conditional paths and successful loop supply such witnesses inside the box. Then increase the box. The constants in (Y3)–(Y4) allow a subpower loss, and hence (Y5) still falls short of a scale-independent Binder deficit.

[ENERGY]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/critical-energy-correlation.md

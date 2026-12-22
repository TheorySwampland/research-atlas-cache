# The two-bridge turn under independent punctured currents

In the [centered shear sum](centered-ward-bridge-weights.md), an odd transverse companion has excess weight \(-1\). In a subset of this sector it is a second separating bridge. There is an exact two-arm formula in the lattice with the anchor removed for the contribution where the six-spoke odd mask consists precisely of those two edges. The law of the two arms in this formula requires no root-identification or boundary comparison.

Take a finite free box \(G\), an interior anchor \(x\), \(H=G-x\), and spokes \(e=xu,\ f=xv\), with \(y,z,u,v\) distinct. Let \(\mathcal T_{e,f}\) be the event under the original total current \((yz,\varnothing)\) that the only odd spokes are \(e,f\) and both are source-separating bridges in its occupied support. Write \(Z_J\) for the sourceless single-current partition sum on a graph \(J\), and \(G_J(a,b)\) for its spin two-point function. Put \(c=\cosh(2\beta_c)\), \(s=\sinh(2\beta_c)\). For the support of a current on \(H\), let \(d_B\) be the number of star leaves in an exterior component \(B\), counting an isolated leaf as its own component. Define
\[
 D(H_m)=\prod_{B:\,u,v\notin B,\ d_B>0}\frac{1+c^{d_B}}2 .
\]
For each of the pairings \((yu,zv)\) and \((yv,zu)\), let \(L\) denote the event that the two source components in the union of the paired currents on \(H\) are distinct. Then
\[
\begin{aligned}
 G_G(y,z)\,\mathbb P_G^{yz,\varnothing}(\mathcal T_{e,f})
 = \frac{s^2}{4}\left(\frac{Z_H}{Z_G}\right)^2
 \big[&
 G_H(y,u)G_H(z,v)\,
    \mathbb E_H^{yu,zv}[\mathbf1_L D(H_m)]\\
 &+G_H(y,v)G_H(z,u)\,
    \mathbb E_H^{yv,zu}[\mathbf1_L D(H_m)]\big].
\end{aligned}                                                     \tag{1}
\]
Here \(D(H_m)\) is evaluated on the entire union support, not just on the highlighted magnetic components.

To see this, restrict the total current to \(H\); it has odd-degree set \(\{y,z,u,v\}\). If both spokes are separating bridges, \(u,v\) lie in distinct exterior components, and each of these contains exactly one of \(y,z\). Indeed \(y,z\) cannot already be joined outside the star, and each exterior component contains an even number of the four sources. Conversely, in either of those pairings the two odd spokes are separating bridges exactly when no other spoke into either of their two components is open. Extension of an exterior support by the isolated vertex \(x\) leaves the factor \(2^{k-|V|}\) in the [total-current weight](flat-ward-connected-row-tail.md) unchanged. Adding the two mandatory spokes costs \(1/4\) in this factor and pays \(s^2\) from the two odd multiplicity sums. Even spokes into either magnetic component are forced closed and have weight \(1\). For a neutral component having \(d_B\) eligible even spokes, the empty subset has weight \(1\); a nonempty subset \(S\) has weight \((c-1)^{|S|}/2\), since it merges precisely one exterior component into \(x\)'s. Summing gives the factor displayed in \(D\). The remaining raw sum has sources \((\{y,z,u,v\},\varnothing)\) on \(H\). On either distinct-component pairing event switching to the two specified pair sources preserves the union support and \(D\). Dividing by \(Z_G^2\) proves (1).

The prefactor has no growing box cost: \(Z_G/Z_H=\mathbb E_H\cosh(\beta_c\sum_{w\sim x}\sigma_w)\in[1,\cosh(6\beta_c)]\). Also \(1\le D\le c^4\), since there are at most four remaining leaves. In particular a nonempty turn sector is comparable, both above and below, to the two genuine punctured pair products times their disjointness probabilities. The distinct exterior source components and the four neutral spoke factors are kept on the same law.

In the centered bridge expression the two ordered choices of the separating bridge contribute a combined \(-2 sj\,\mathbb P(\mathcal T_{e,f})\) for spokes \(e=x(x+s e_q)\), \(f=x(x+j e_i)\) (here \(s,j\) denote direction signs, not the hyperbolic sine in (1)). This is a contribution to the centered expression, not the probability of the corner cut: with both bridges in the query that cut does not separate the sources. The diagonal and straight-through configurations do not give this transverse two-bridge term. Equation (1) isolates one native sector without creating four independent arms or replacing the punctured marginal by a conditioned full-lattice path. The other odd masks and even companions still contribute, and the signed comparison between reflected directions at Ward scale is not obtained from the two-sided unsigned estimate.

## Transfer the original avoidance bound without a punctured comparison

Let \(E_0\) mean that every incident edge at \(x\) has zero multiplicity in **both** currents on \(G\). For the \((yu,zv)\) pairing, one current has empty-star probability \(Z_H G_H(y,u)/(Z_G G_G(y,u))\), by precisely restricting its weight to \(H\). Given \(E_0\), the two restrictions are independent with the punctured laws. Consequently
\[
 \left(\frac{Z_H}{Z_G}\right)^2 G_H(y,u)G_H(z,v)
       \mathbb E_H^{yu,zv}[\mathbf1_L D]
 =G_G(y,u)G_G(z,v)\,
       \mathbb E_G^{yu,zv}[\mathbf1_{E_0}\mathbf1_L D].
\]
On \(E_0\), disjointness is the original full-host event and \(D\) reads the exterior support. The swapped pairing has the identical identity. In the unsigned upper bound use \(D\le c^4\) and drop only \(E_0\); there is no division by a conditional disjointness probability and no change of either magnetic weight. After free exhaustion the two full-host products times \(\mathbb P(L)\) are the ordinary separated four-point switching readouts. Thus the [fixed-displacement avoidance input, equation (2)](https://github.com/TheorySwampland/ising-model-cache/blob/44f72c23089c2549d3640db83075ee4fb706f925/research/critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) applies, with its two near roots here a fixed diagonal displacement apart. It is the unconditional avoidance conclusion from that reference, not the conditional intermediate infinite-arm argument, that is used.

For two fixed macroscopic source windows and an anchor buffered from both, the bound after integrating original magnetic weights is \(O((\chi_R/R^3)\epsilon(c_0R))\), where \(\epsilon\to0\) is the envelope for that fixed set of displacements. This follows by separately summing the two full-host two-point legs, whose normalized product is \(O(\chi_R/R^3)\). Summing the bound over a compact \(O(R^3)\) set of anchors still gives \(O(\chi_R\epsilon(c_0R))\) before any extra normalization. To estimate the signed combination one must retain \(E_0,D\) in the exact expression. In particular this bound does not replace that combination with the avoidance envelope.

## Sharper relative cutoff conditional on both color parities

After the last transfer one can condition on the two **individual** parity sets \(\omega_1,\omega_2\) of the independent full-host currents. Multiplicities are independent across edges and colors conditional on those sets. Only edges outside \(\omega_1\cup\omega_2\) are optional in their occupied union, and each such edge is open with the exact probability
\[
 p_2=1-\operatorname{sech}^2\beta_c=\tanh^2\beta_c<0.062 .
\]
The bound uses the same [once-per-bond infrared coupling bracket](ward-bridge-even-exploration.md). A doubly odd edge is forced open here even though it is even in the total parity.

On these fixed parity sets, \(E_0\cap L\) is a decreasing event of the optional occupation variables. Here \(L\) tests whether the two *prescribed source components* are distinct; each paired source is already internally joined by its own odd support. For an increasing event \(A\) in the optional variables, with definition allowed to depend on the parity sets, Harris gives
\[
 \mathbb E[\mathbf1_{E_0\cap L}\mathbf1_A D\mid\omega_1,\omega_2]
 \le c^4\mathbb P(E_0\cap L\mid\omega_1,\omega_2)\,
          \mathbb P(A\mid\omega_1,\omega_2).
\]
Use \(D\) only on \(E_0\cap L\), where it lies between \(1\) and \(c^4\). Thus a uniform upper bound on the last factor controls the cutoff *relative to the same weighted turn probability* after averaging, without dividing by an avoidance error. For example, starting at any of the six leaves, a specified self-avoiding path of length \(h\) with at least \(0.60h\) jointly even edges costs at most \(p_2^{0.60h}\). The union bound is \(C(5p_2^{0.60})^h\), with base strictly below one. The same comparison gives an exponential joint-even exploration size tail by the \(\operatorname{Bin}(6,p_2)\) domination in the preceding cutoff note. These comparisons can be put into both summands of (1) with no reweighting or change of signs in the retained configurations.

This refinement excludes long paths supported primarily by the random even multiplicities in the independent pair representation, even within the rare disjoint sector. It does not exclude long paths with many forced doubly odd edges, and comparing the remaining directions still requires a signed estimate.

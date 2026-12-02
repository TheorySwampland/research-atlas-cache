# Critical bulk pressure as a seam energy response

**Status:** Exact reduction and an estimate on the initial weak-seam interval. No bound on the rest of the interpolation or solution of B.

Let \(p(h)\) be the thermodynamic pressure per spin at \(\beta_c\), with dimensionless field \(h\), and let \(p_R^{\mathrm f}(h)\) be the free pressure per spin of a cube of side \(R\). Partition a torus of side \(L\) (a multiple of \(R\), at least \(3R\)) into those cubes. Only couplings across cube boundaries are changed, from zero to \(t\beta_c\), \(0\le t\le1\). There are \(3L^3/R\) such bonds. Let \(I_{R,L}(h;s)\) average the integral from 0 to \(s\) of their pair-expectation differences between fields \(h\ge0\) and 0. Every integrand is nonnegative by Griffiths monotonicity. Direct differentiation gives
\[
 \Delta p_L(s,h)=\Delta p_R^{\mathrm f}(h)+\frac{3\beta_c}{R}I_{R,L}(h;s).
\]
At \(s=1\) the thermodynamic limit exists, so the averaged integral has a limit \(I_R(h)\) defined by this same identity. There is no need to select Gibbs states for intermediate \(t\).

The free-box zero-field susceptibility per site is at most \(\chi_R\) by volume monotonicity. GHS therefore bounds \(\Delta p_R^{\mathrm f}(h)\) by \(h^2\chi_R/2\). In the bulk, magnetization is nonnegative, nondecreasing and concave on \(h\ge0\); integration gives \(hm_c(h)/2\le\Delta p(h)\le hm_c(h)\). At \(h_R=\lambda/\sqrt{R^3\chi_R}\), the free term is at most \(\lambda^2/(2R^3)\). Consequently the [single scaled bulk field condition](bulk-response-certificate.md) is equivalent to
\[
 I_R(h_R)=O(R^{-2})
\]
on the same lattice scales and at the same single field. The defect in a single endpoint energy is not the target; the target is the averaged increase along the entire interpolation.

Alternatively add the bonds one at a time in any order. Before adding bond \(b\), let \(e_b(h)\) be its pair expectation in the current graph. Its unnormalized contribution is
\(\log(1+\tanh(\beta_c)e_b(h))-\log(1+\tanh(\beta_c)e_b(0))\).
Since \(0\le e_b(0)\le e_b(h)\le1\), this lies between \(\tanh(\beta_c)/(1+\tanh(\beta_c))\) and \(\tanh(\beta_c)\) times the raw difference. The sum gives the same seam pressure, independently of order.

## An initial part with the correct bound

Define the free zero-field flux bound
\[
 S_R=\max_{x\in Q}\sum_{\substack{yz:\ y\in Q,\,z\notin Q\\ |y-z|_1=1}}
 G_Q^{\mathrm f}(x,y)
\]
on one cube \(Q\). The sum includes separate faces at edges and corners. The finite-volume Simon–Lieb inequality on a cut cube (see [Duminil-Copin, Lemma 4.2 and its discussion](https://www.ihes.fr/~duminil/publi/2016EMS_proceedings.pdf#page=12)) bounds the zero-field full torus susceptibility supremum \(U_{R,L}(t)=\max_x\sum_zG_{R,L,t}(x,z)\) by
\[
 U_{R,L}(t)\le\chi_R+t\beta_c S_R\,U_{R,L}(t).
\]
The contribution of targets inside the same cube in this display should not be estimated by assuming their full correlations equal the free ones. One can instead use the Simon cut in an auxiliary graph with a ghost vertex carrying **only an infinitesimal uniform field**, then differentiate the one-spin inequality at zero field. In the cut retaining the cube but not the ghost, the edges to the ghost have weights \(\tanh h\) (or the larger \(h\)), and their contribution after dividing by \(h\) tends to the free cube susceptibility. The seam edges contribute at most \(t\beta_c S_R\) times the full susceptibility supremum. This proves the bound also for targets inside the cube, without adding unearned free correlations.

By the critical infrared pointwise estimate \(G_{\beta_c}(x,y)\lesssim (1+|x-y|)^{-1}\) in dimension three ([Duminil-Copin and Panis, §1.1](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf)), \(S_R\lesssim R\): sum the majorant over the two-dimensional rings of each face about the projection of \(x\). More intrinsically take \(t_0=\min(1,(2\beta_c S_R)^{-1})\), with \(t_0=1\) if \(S_R=0\). Then \(U_{R,L}(t_0)\le 2\chi_R\), uniformly in \(L\). The finite-torus GHS response bound at this \(t_0\) gives \(\Delta p_L(t_0,h_R)\le h_R^2\chi_R\). By nonnegativity of the free term in the pressure identity,
\[
 I_{R,L}(h_R;t_0)\le\frac{\lambda^2}{3\beta_c R^2}.
\]
This pays at least a \(c/R\) interval of the seam interpolation at exactly the target order, without assuming any magnetic exponent or passing to a bulk field in the intermediate system.

It cannot be iterated by treating the fully joined system as retaining a strictly subunit free-cube flux: that would bound the critical infinite-volume susceptibility by \(O_R(\chi_R)\) for each fixed \(R\), contradicting divergence. Moreover GHS alone only bounds each raw energy shift by \(m_x(h)m_y(h)\), since the truncated two-spin covariance decreases in field. Even if the hoped-for bulk magnetization bound were known, the dropped term would leave order \(\chi_R/R^3\) rather than \(R^{-2}\). A full proof on the remaining seam interval needs to retain that cancellation or exploit genuinely smaller surface responses for most of the interpolation.

# Exact translated-source Ward data from one closed lattice collar

On the unchanged critical Ising lattice, a change of variables can be made with **all changed bonds confined to any prescribed positive-width spherical collar**. It translates every buffered interior magnetic probe by the same one-lattice-step displacement and fixes every buffered exterior probe. Thus it has the correct signs and relative normalization on the whole separated probe family, not just a selected bilinear. However, every deterministic implementation has an area-order microscopic likelihood obstruction, as does every sub-area-entropy mixture. This rules out taking the bare localized rewire as the stress direction. The useful datum is its exact, surface-localized response.

## A lattice bijection with no interior seam

Fix radii \(0<r_-<r_+\), and put \(a=1/R\). Choose a smooth radial \(u\) equal to one on a neighborhood of the closed ball of radius \(r_-\) and zero on a neighborhood of the exterior of the ball of radius \(r_+\). Use the compact divergence-free vector field
\[
 v(x)=\tfrac12\nabla\times[u(x)(e_1\times x)] .
\]
It is \(e_1\) in the inner region and zero outside. Its time-\(a\) flow \(F_a\) is volume preserving. For large \(R\) the flow translates each mesh cube contained on the buffered inner side by exactly \(a e_1\), and fixes each cube on the buffered outer side.

In a fixed physical cube containing the entire deformation, tile by lattice cubes \(Q_x\) centered at \(ax\), using half-open faces. Form
\[
 B_{xy}=a^{-3}\operatorname{vol}(F_a(Q_x)\cap Q_y).
\]
This matrix is doubly stochastic. Its positive support has a perfect matching: a collection of rows of cardinality \(s\) has total mass \(s\), hence meets at least \(s\) columns, each of capacity one. The usual augmenting-path argument then finds a matching saturating the rows (otherwise the vertices reachable from an unmatched row by alternating paths violate this condition). Each matching gives a bijection \(\pi\), extended by the identity off the tiled cube. It has uniformly bounded lattice displacement, since \(F_a\) moves any point by at most \(a\|v\|_\infty\). Inner assignments \(x\mapsto x+e_1\) and outer identities are forced in every matching by the single positive entry in those rows.

Take a finite free Ising box containing this cube with a buffer. For the original nearest-neighbor edge set \(E\), its images \(\pi E\) and \(\pi^{-1}E\) differ from \(E\) only on edges with endpoints in the prescribed spherical collar for all sufficiently fine meshes. To see this, forward and inverse maps are rigid translations in a neighborhood of the inner boundary of the collar and identities in a neighborhood of its outer boundary; there is a strictly positive margin because of how \(u\) was chosen. For any edge off the collar the entire local incidence pattern therefore agrees in both directions. In particular there is no diagonal seam or return-flow cut through the inner ball.

## One operator tests all buffered magnetic probes

Let \(P\) be the original Gibbs law and \(\rho_\pm=d(\pi^{\pm1}_*P)/dP\). Both transformed models have the same partition function as \(P\). Each density is the exponential of a zero-field *even* bond energy difference supported inside the single collar:
\[
 \rho_\pm=\exp\!\left[\beta_c\sum_{e\in\pi^{\pm1}E}\sigma_e-
                          \beta_c\sum_{e\in E}\sigma_e\right],
 \qquad \sigma_{\{x,y\}}=\sigma_x\sigma_y .
\]
Write \(J_a=(\rho_+-\rho_-)/(2a)\). For any fixed collection of smooth compact magnetic tests, each fully interior or fully exterior with a positive buffer, its raw mixed response is the exact centered difference of the original moments with **all interior tests** replaced by \(f(\cdot\pm a e_1)\) and exterior ones left fixed. This is an identity by change of variables, with no normalization chosen from particular probes. For each fixed \(a\), free-box exhaustion preserves it. On an actual moment-convergent subsequence, compact smooth derivative bounds and the original Wick moment envelope pass the difference to
\[
 \lim_{a\to0}\mathbb E\!\left[J_a\prod_i\Phi_a(f_i)\right]
   =\sum_{i\ {\rm interior}}\mathbb E\!\left[
          \Phi(\partial_1 f_i)\prod_{j\ne i}\Phi(f_j)\right].
\]
The sign is fixed by the convention for the pushforward. In the two-point test this includes the nonzero signed inside/outside response for strictly decreasing radial covariance, zero outside/outside, and zero inside/inside by translation invariance of the limiting covariance. This is Ward **data** at the physical collar, not yet a limiting stress observable.

## Every such microscopic rewire changes area-order bonds

A unit lattice cube is good if all twelve original edges still map to nearest-neighbor edges. Injectivity and the fact that every simple four-cycle in the cubic nearest-neighbor graph is an elementary square imply that a good cube maps rigidly to a unit cube. Indeed each pair of its three incident edges lies on a square, so their directions use three distinct coordinate axes, and the faces fix the remaining vertices. Two good cubes sharing a face must have the same rigid motion: they already agree on the face, and the other normal choice would fold the cubes onto one another, contrary to injectivity.

Take \(cR^2\) separate vertical columns of face-adjacent cubes over a fixed disk strictly inside the projection of the inner ball. Each has a good cube in the region of exact translation and one in the outer identity region. At least one intervening cube in each column is bad, or rigidity along the whole column makes the two distinct rigid motions equal. An edge can account for at most four such bad cubes. At least \(c'R^2\) old edges map to nonedges and, by bijection, at least as many old bonds are absent in the transformed graph. This argument applies to every permitted deterministic permutation and each inverse, not just the matching chosen above.

Greedily select a fixed fraction of the removed bonds with distinct endpoint pairs having no edge between pairs in either graph; both graphs have bounded degree. Given all other spins, the selected pairs are conditionally independent in both laws. Each pair has conditional coupling \(\beta_c\) in the original and zero in the rewire, with uniformly bounded fields. These two compact families of positive two-spin laws are separated by their log odds ratio (\(4\beta_c\) versus zero); their Hellinger affinity is uniformly at most \(1-c_\beta\). Multiply over the pairs, then use Cauchy–Schwarz for the remaining marginal. Uniformly in the finite free box and after exhaustion,
\[
 \mathbb E_P\sqrt{\rho_\pm}\le e^{-cR^2}.
\]
Consequently \(J_a\to0\) in probability, despite retaining the nonzero signed mixed response. For thresholds \(A_R=e^{o(R^2)}\), \(\mathbb E\min(\rho_\pm,A_R)^2\le A_R^{3/2}\mathbb E\sqrt{\rho_\pm}\). Cauchy–Schwarz with the uniform source moments proves that clipping at such a threshold destroys even the mixed response. No lower bound for the signed likelihood score's variance is needed in this argument.

A finite mixture with weights \(p_j\) has affinity bounded above by \(e^{-cR^2}\sum_j\sqrt{p_j}\). The overlap matrix itself admits a mixture with at most \(O(R^3)\) matchings: repeatedly use the positive support matching, subtract its smallest entry on the matched edges, and renormalize the remaining common row and column sum; each step removes at least one positive entry, and bounded displacement gives only \(O(R^3)\) entries. Hence randomizing over a sparse exact overlap decomposition does not fix the noise. This does not assert the same for mixtures whose order-half Rényi entropy is proportional to area or larger.

## What to compare next on the actual effective action

This is an exact closed-collar geometric reference for comparisons with the physical bond strain. In particular, any proposed local even score can be tested against the whole signed Ward family above, with no freedom to calibrate the inner/outer amplitude separately. Because the original nearest-neighbor law factors across a full separating collar conditional on its spins, the unmodified mixed two-probe response of any collar score equals its pairing with the product of the actual inner and outer conditional means. The unknown is whether a score on the inherited coarse collar, or the actual physical strain direction, can reproduce that pairing without the exponentially rare microscopic weights. The [macroscopic transport bound](macroscopic-metric-source-transport.md) assumes polynomial score norm and does not apply to the raw rewire. Projecting to a noisy record that includes the sources themselves would not establish collar locality.

## A concrete polynomial-size even direction to test

The rewire also specifies a different candidate that does not weight rare configurations: use its **signed bond increments**, not its signed densities. Put \(L_\pm=\log\rho_\pm\), and use
\[
 T_a^{\rm lin} = \frac{L_+-L_- -\mathbb E_P(L_+-L_-)}{2a}.
\]
This is a sum of centered finite-range even operators (range bounded in lattice units for fixed collar width). The range is bounded because the matching has bounded displacement. Its coefficients have size at most \(C/a\) on a graph of bounded degree. The two-spin covariance bound from [iterated metric-source transport](iterated-metric-source-transport.md) applies to these bonds. It gives
\[
 \|T_a^{\rm lin}\|_2^2\le C R^5 B_{CR}\le C R^6,
\]
so the [finite-precision transport](macroscopic-metric-source-transport.md) does apply to this even direction all the way to the fixed macroscopic collar. No exponentially large score is needed for the test.

There is an exact check of whether this direction already has the correct normalization. For a product \(Q\) of fixed buffered sources and \(t\in[0,1]\), let \(P_{t,\pm}\) have bond vector \((1-t)J+tJ^{\pi^{\pm1}}\), and \(F_\pm(t)=\mathbb E_{P_{t,\pm}}Q\). These are ordinary ferromagnetic zero-field graphs throughout, with deletion and addition on the collar only. The linear candidate gives \((F_+'(0)-F_-'(0))/(2a)\). Its error from the exact translated-source response is
\[
 {\cal E}_a(Q)=\frac{1}{2a}\int_0^1(1-t)
       \left[\kappa_{3,P_{t,+}}(Q,L_+,L_+)
                    -\kappa_{3,P_{t,-}}(Q,L_-,L_-)\right]dt .
\]
This is Taylor's formula with the third joint cumulant obtained by differentiating twice in \(t\); the two pressures' normalization is included. In particular the required test is the **signed difference** along the two actual collar paths, not control of their total free energies or separate bounds on two absolute curvatures. The formula gives a target for one-sided upper and lower estimates for each separated source product, with same-side tests calibrated to zero and all inside/outside tests fixed by the same \(1/(2a)\). A nonvanishing limit of \({\cal E}_a\) would identify what the linear local direction misses. The Hellinger obstruction for raw densities does not decide this signed curvature.

# Restoring a real deleted set through its physical cut

This continues [the split-FK lower bound](split-fk-survivor-merge.md). The
purpose of the upper bound is to reject candidate deletion records before
trying to prove that they merge large surviving clusters.

## Two crossings, with the internal graph kept fixed

In a finite free zero-field ferromagnet split the vertices into survivors
\(S\) and the real deleted set \(D\). Write \(H\) for the matrix of physical
cut couplings (row in \(S\), column in \(D\)). The internal pair couplings
on both sides stay unchanged throughout. Let \(A_t\) be the survivor
two-point matrix with cut \(tH\), let \(C_D\) be the **free induced** Ising
two-point matrix on \(D\), and put \(K=HC_DH^{\mathsf T}\). Write
\(\preceq\) for entrywise order, not positive-semidefinite order. One may
first omit each internal connected component of \(D\) with at most one
distinct survivor attachment: its spin sum is constant in the attached
spin, by spin flip, and contributes no response at any \(t\).

For every \(0\le t\le1\),
\[
 0\preceq A_t-A_0\preceq t^2 A_t K A_t.                     \tag{1}
\]
Thus the budget for a deletion record includes transmission **inside the
actual deleted graph**, not just the count of deleted sites or cut edges.
The internal kernel vanishes across different components. Neither
endpoint of (1) involves a modified source law.

For \(x,y\in S\), differentiating along the physical cut and applying
GKS and the Lebowitz inequality bounds \(A'_{t,xy}\) above by
\[
 \sum_{u\in S,v\in D} H_{uv}
   \big[A_t(x,u)G_t(v,y)+A_t(y,u)G_t(v,x)\big].
\]
The domain form of the [Simon–Lieb inequality, Eq. (4.8)](https://arxiv.org/pdf/math-ph/0607025)
applied from \(v\in D\) gives
\[
 G_t(v,y)\le t\sum_{w\in D,z\in S} C_D(v,w)H_{zw} A_t(z,y).
\]
It applies componentwise and with the physical cut at its stated
strength; paths inside \(D\) are not replaced by full-lattice
correlations. Therefore \(0\preceq A'_t\preceq 2t A_t K A_t\). Integrate
and use GKS monotonicity of \(A_u\) for \(u\le t\) to get (1).
With different amplitudes \(t_i\) on the disjoint cuts of the internal
components, the corresponding partial derivative is bounded by
\(2t_i A K_i A\), where \(K_i=H_i C_i H_i^{\mathsf T}\). This permits
sequential restoration without replacing the current survivor law by a
fixed decoupled law.

## A finite boundary test and the leading coefficient

For \(s=t^2\) the cooperative differential inequality is
\(dA_{\sqrt{s}}/ds\preceq A_{\sqrt{s}} K A_{\sqrt{s}}\). If \(s\lambda<1\),
where \(\lambda=\|A_0^{1/2}K A_0^{1/2}\|_{\rm op}\), the finite
matrix comparison gives
\[
 A_{\sqrt{s}}\preceq
 A_0^{1/2}(I-s A_0^{1/2}K A_0^{1/2})^{-1}A_0^{1/2}.        \tag{2}
\]
Indeed the right side solves the equality equation by differentiation
and has nonnegative entries by its Neumann expansion. The vector field
\(A\mapsto AKA\) is coordinatewise increasing on nonnegative matrices.
On the compact interval up to any strict sub-pole \(s\), the sum of
positive coordinate differences between a subsolution and the solution
has derivative bounded by a fixed multiple of itself. This gives the
comparison. The pole only uses the cut attachment vertices \(P\):
\(\lambda=\rho(K_{PP}(A_0)_{PP})\). If \(s\lambda\ge1\), (2) is not a
finite estimate; (1) still holds. The ordinary positive-coupling Riccati
comparison also gives (2) by eliminating the \(D\) block; (1) is the
endpoint bound with **no** pole assumption.

In each fixed graph, the leading coefficient is exactly
\[
 \left.\frac{d}{ds} A_{\sqrt{s}}(x,y)\right|_{s=0}
 =\frac12 \sum_{u,v\in S}K_{uv}\,
          \operatorname{Cov}_{S}(\sigma_x\sigma_y,\sigma_u\sigma_v).
                                                               \tag{3}
\]
To see this, expand the internal spin sum
\(\mathbb E_D\exp(t\,\sigma_S^{\mathsf T}H\sigma_D)\) at zero. It is
even, and its first nonconstant coefficient is
\(t^2\sigma_S^{\mathsf T}K\sigma_S/2\); normalization subtracts the
disconnected product. In particular the diagonal of \(K\) is not an
interaction at this order. On two isolated survivor sites and one
cut edge from each into \(D\), the exact correlation is
\(\tanh(t H_{xu})C_D(u,v)\tanh(t H_{yv})\). The two-crossing upper bound
has the correct coefficient at \(t=0\) for these two distinct probes.
The Taylor remainder in (3) has not been made uniform on growing
deletion records. Internal spin sums at finite \(t\) generate all even
terms; the quadratic coefficient is not a model of that full action.

## Consequence on the original deletion law

For nonnegative probes already restricted to surviving sites and
\(A_R^2=R^3\chi_R\), put \(a_f=A_1f/A_R\) and \(a_g=A_1g/A_R\).
A necessary condition for a nonvanishing normalized survivor loss is a
nonvanishing double-cut budget:
\[
 0\le\Delta_D^{\rm surv}(f,g)
   \le (H^{\mathsf T}a_f)^{\mathsf T}
             C_D(H^{\mathsf T}a_g).                          \tag{4}
\]
If the right side tends to zero in probability on bounded-mass original
records, then these records cannot give the proposed positive fixed
quantile. Apply the test *recordwise* before averaging under the
unchanged marked-current law. Free exhaustion gives (4) on the actual
infinite graph whenever the sums on the right are finite (otherwise the
bound holds with an infinite upper side), by monotone convergence of
the graph correlations and nonnegative terms. For a deletion obtained
from a window rather than its full component use exactly that deletion
in both sides.

For fixed subcritical temperature and positive bounded probes in a
fixed macroscopic window, \(A_1f,A_1g\) have uniformly bounded row-sum
bounds and the free internal correlations are dominated by the original
summable kernel. Thus (4) is \(O(|D|/R^3)\) on the cubic lattice (with
\(\chi_R\) bounded below by its diagonal). In particular no fixed
quantile can come from the bounded-mass branch there. At criticality
the budget does not establish either a nonzero quantile or a vanishing
one for the actual records. A large budget alone does not certify
merging: it is an upper bound and retains the repeated-attachment
terms. Any lower estimate must still pay the genuine split-FK merge
or another original-law event.

The endpoint and sub-pole inequalities were spot-checked by direct
spin enumeration on 100 seven-vertex weighted graphs; this checks the
normalizations only. The derivation above is independent of these checks.

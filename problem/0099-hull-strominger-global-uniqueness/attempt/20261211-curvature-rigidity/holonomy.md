# Restricted holonomy obstruction

## Theorem

For any [Atlas datum](source.md) and any \(a>0\), a normalized solution whose **restricted holonomy group of the tangent Chern connection** is abelian forces the reference metric to be flat and equals \((\omega_0,h_0)\). Conversely this reference pair is a solution at all couplings for a flat reference. In particular every possible additional branch over a flat reference must have nonabelian restricted tangent holonomy. The assertion does not require a finite fundamental group. Restricted holonomy uses parallel transport around contractible loops.

## Background reduction

At one point decompose the tangent fiber into the distinct character spaces of the restricted holonomy of \(g\), using simultaneous diagonalization of commuting unitary matrices. The full holonomy normalizes the restricted group, so it permutes these finitely many spaces. Contractible loops do not permute them. Pass to the finite connected unramified cover associated to the kernel of this permutation representation of the fundamental group. The decomposition then extends by parallel transport to a direct sum of Chern-parallel subbundles \(V_j\) of the holomorphic tangent bundle. The corresponding projections are holomorphic, and the Chern curvature on each \(V_j\) is scalar. For the latter claim, small loops act by a scalar on the block, so their induced transport on \(\operatorname{End}V_j\) is trivial, and that connection has zero curvature.

On this compact cover the pulled-back Ricci-flat Kähler reference makes the tangent bundle and its endomorphisms Hermitian–Yang–Mills with mean curvature zero. The integrated Bochner identity for each holomorphic projection forces it to be parallel for the reference connection as well. This does not require the projections to be orthogonal for the reference.

For each \(j\) the reference Chern connection on \(V_j\) is now a restriction of the reference tangent connection and has zero mean curvature. The induced connection on \(\operatorname{End}V_j\) does too. The latter bundle admits a flat connection from the solution, hence the integral of the reference \(\operatorname{Tr}F^2\wedge\omega_0\) for this endomorphism bundle vanishes by Chern–Weil theory. Primitivity makes the integrand \(|F|^2dV_0\). Thus the reference endomorphism curvature vanishes and the reference tangent curvature is also scalar on each block.

Let \(v\in V_j\) and \(w\in V_k\), \(j\ne k\). Kähler symmetry gives
\[
 R_0(v,\bar u)w=R_0(w,\bar u)v\in V_k\cap V_j=0 .
\]
Therefore \(R_0(v,\bar u)\) vanishes on all blocks other than \(V_j\). Its full trace is zero by Ricci flatness, and it is scalar on \(V_j\), so that block also vanishes. The argument includes a single block by the same trace conclusion. Hence \(R_0=0\) on the cover and downstairs.

## Return to the torus

A compact flat Kähler manifold has a finite covering by a complex torus, by the translation subgroup of a compact Euclidean space form. Before lifting the unknown gauge metric, the reference HYM identity and \(c_2(E)=0\) in real cohomology show \(F_{h_0}=0\). Thus \(h_0\) is HYM for the unknown base metric as well. The trace of the relative metric of two HYM solutions with zero mean curvature is subharmonic, with Laplacian equal to the nonnegative derivative term in [the gauge comparison](gap.md). It is constant on \(X\), and the resulting parallel endomorphism is scalar by stability. The determinant condition gives \(h=h_0\). This use of simplicity precedes any possible loss of stability on a covering.

Lift to the universal cover \(\mathbb C^3\) in flat coordinates. Full holonomy on this cover is now the restricted holonomy downstairs. Choose common orthonormal character lines at one point, even within repeated character blocks. Their orthogonal projections extend to global parallel holomorphic endomorphisms on the universal cover. They are bounded in a constant frame since they have norm one for the lifted solution, uniformly equivalent on this cover to the flat reference by compactness downstairs. Their entries are bounded entire functions, hence constant. Thus the lifted tangent metric is diagonal in a constant frame. It is periodic under the translation lattice of the torus cover, whether or not that frame is rational for the lattice. By [diagonal rigidity for arbitrary lattices](torus/dense-direction.md) the metric is constant. It is therefore background-parallel on \(X\). Its harmonic projection is itself, and the specified class gives \(\omega=\omega_0\). This concludes the proof.

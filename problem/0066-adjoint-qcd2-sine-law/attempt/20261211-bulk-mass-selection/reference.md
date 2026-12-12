# Source and mathematical input

This list gives the versions and the part of the argument using each result. The earlier notes cited in individual sections record provenance. The regulator and long-interval arguments are included here. The proposed theorem has no numerical premise.

## Problem and physical convention

* The [Atlas statement][official] is the revision dated 29 October 2026 at upstream tree `a722fedb`, last change to the file `4d6e859a`. The [revision record][erratum] explains the old choice of reference. For even $N$ the present difference subtracts bare $N/2$ and takes its other label to be bare $N/2+k$ modulo $N$.
* R. Dempsey, S. S. Pufu, B. T. Søgaard and I. R. Klebanov, *More About the Lattice Hamiltonian for Adjoint QCD2*, [arXiv:2409.19164v2][lattice], Section 2.1. The Hamiltonian fixes the staggering and the normalization of $g$. The sector phase here is calculated in [the regulator argument](regulator.md).
* Z. Komargodski, K. Ohmori, K. Roumpedakis and S. Seifnashri, *Symmetries and Strings of Adjoint QCD2*, [arXiv:2008.07567v2][strings], Section 6.4. This is background on the physical prediction. The charged minimum here is obtained by variational inequalities in the specified regulator.

## Current net and interval operation

* C. Edie-Michell and N. Snyder, *Interpolation categories for Conformal Embeddings*, [arXiv:2503.13641v2][es], Theorems 1.5 and 3.8. We use the category attached to the actual adjoint embedding and its multiplicity-free branching.
* C. Edie-Michell and H. Wenzl, *Hecke-Clifford algebras at roots of unity and conformal embeddings*, [arXiv:2504.07201v1][ew], Definitions 3.1 and 3.18, Theorem 4.16 and Corollary 4.17. These supply the strict-partition graph and the vector-module action used to fold it in [the multiplier argument](local-operation.md).
* B. Gui, *Comparison of Extensions of Unitary Vertex Operator Algebras and Conformal Nets*, [arXiv:2505.03235v3][gui], Theorems 6.11 and 6.18 and Example 6.19. These identify the unitary affine extensions and local net Q-systems used here.
* M. Bischoff, *Generalized Orbifold Construction for Conformal Nets*, [arXiv:1608.00253v1][bis], Lemma 5.3. The common Hom space allows simultaneous restriction of the two induced endomorphisms.
* M. Bischoff, S. Del Vecchio and L. Giorgetti, *Quantum Operations on Conformal Nets*, [arXiv:2204.14105v2][bdg], Theorems 6.4, 6.8, 6.10 and 6.11. These give the interval extension, simplex of operations, representations and hyperdimensions. The identification of the relevant extreme points and their maximum for a fixed winding is proved in the manuscript.
* M. Bischoff, S. Del Vecchio and L. Giorgetti, *Galois Correspondence and Fourier Analysis on Local Discrete Subfactors*, [arXiv:2107.09345v2][basis], Proposition 2.8 and Remark 2.9. They give the charged-field basis used in [localization](localization.md).
* H. Baumgärtel, M. Jurke and F. Lledó, *Twisted duality of the CAR-Algebra*, [arXiv:math-ph/0204029][dual], Theorem 7.1. Twisted duality identifies the localized winding after the parity correction.
* S. Carpi, Y. Tanimoto and M. Weiner, *Local energy bounds and strong locality in chiral CFT*, [arXiv:2103.16475v5][stress], and M. Weiner, *Conformal Covariance and Positivity of Energy in Charged Sectors*, [arXiv:math-ph/0507066][weiner]. The proof uses local positive stress generators and diffeomorphism covariance. It gives the occupation test of a normalized field explicitly.

## Canonical pairing and rough gauge

* W. Pusz and S. L. Woronowicz, [*Functional calculus for sesquilinear forms and the purification map*][pw], Reports on Mathematical Physics 8 (1975), 159-170. The parallel-sum formula for affinity underlies [the restriction comparison](comparison.md), which also gives its relative-modular derivation.
* M. Takesaki, [*Conditional expectations in von Neumann algebras*][tk], Journal of Functional Analysis 9 (1972), 306-321. This identifies the modular compatibility of the fixed-point expectation in [the current support theorem](support.md).
* U. Haagerup, M. Junge and Q. Xu, *A reduction method for noncommutative Lp-spaces and applications*, [arXiv:0806.3635v2][hjx], Sections 1.1 and 1.2. The continuous core and dual weights are used with Lebesgue measure on the dual action and a unit window in the logarithm of a density. The two-window slope proof uses the distinction between the core trace and the trace on homogeneous elements.
* I. Chevyrev, T. Klose and A. Mohamed, *A PDE approach to the 2D Yang-Mills measure*, [arXiv:2607.22236v1][ckm], Theorems 2.24 and 6.1. Equation (7) of [the gauge calculation](gauge.md) meets the continuity hypothesis at exponent $1/2$. For example take moment order $p=640$, then $\alpha'=0.472$, $\alpha=0.47$, $\beta=0.78$ and spatial packet exponent $s=2/3$. These satisfy $\alpha<\alpha'<1/2-16/p$, $3/4<\beta<6\alpha-2$ and $1/2<s<3/4$. We need only the interior result on small boxes. The law and the entropy bound for the canonical heat trace are proved separately in [the packet argument](mass-packet.md).

[official]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/66-adjoint-qcd2-sine-law.md
[erratum]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md
[lattice]: https://arxiv.org/abs/2409.19164v2
[strings]: https://arxiv.org/abs/2008.07567v2
[es]: https://arxiv.org/abs/2503.13641v2
[ew]: https://arxiv.org/abs/2504.07201v1
[gui]: https://arxiv.org/abs/2505.03235v3
[bis]: https://arxiv.org/abs/1608.00253v1
[bdg]: https://arxiv.org/abs/2204.14105v2
[basis]: https://arxiv.org/abs/2107.09345v2
[dual]: https://arxiv.org/abs/math-ph/0204029
[stress]: https://arxiv.org/abs/2103.16475v5
[weiner]: https://arxiv.org/abs/math-ph/0507066
[pw]: https://doi.org/10.1016/0034-4877(75)90061-0
[tk]: https://doi.org/10.1016/0022-1236(72)90004-3
[hjx]: https://arxiv.org/abs/0806.3635v2
[ckm]: https://arxiv.org/abs/2607.22236v1

# Source and attribution

## Target and provenance

* [Problem 0013](../../problem.md) is read-only. This attempt addresses a
  continuum crossing method, not the full specified lattice proposition.
* Initial repository snapshot: `5f0521fd92c2329eed8cf6e18a3ece5b83c2e796`.
  The parallel `20261130-euclidean-parity-tensor` attempt was read to
  establish the boundary and was not edited.
* This continues the earlier mixed-Gram and spectral-moment discussion.
  The earlier research unit was first pushed to ising-model-cache by
  mistake (branch `research/critical-3d-ising-crossing`, tip `5e8708e`,
  since deleted); its files are kept unchanged in
  [`prior/critical-3d-ising-crossing/`](prior/critical-3d-ising-crossing/ENTRY.md).
  The present notes give their own definitions and proofs; earlier
  qualitative projector approximations are not used as uniform
  certificates here.

* First benchmark committed as `11b0779efab2fa4adb32ba394f15fe91970d5732`.
  Continuation on 1 December 2026 develops bounded sewing and finite
  primary jets within the same attempt. The concurrent repository
  snapshot was `0325c522ea93ff9f0a8e4279ccd49e620bd282ef`; later unrelated
  updates are preserved when committing this continuation.

* Second step committed as `2bfc952a651778aee8f5ccfb54082c8b5653f27e`.
  The third step continues the same attempt with external-null
  certificates, explicit crossing geometry and moment optimization,
  vacuum normalization, and direct radial tails. Its starting repository
  snapshot was `e0852bc1c96ed41f68565558214edbb4b9a9c6ea`.
  Concurrent changes outside this attempt are preserved.

* The composite continuation on 3 December 2026 starts from
  `ef3f853463374e1f45883b71cb4a5b0c85271699`.
  It extends the single-mode CCR construction to energy-shell
  occupation antichains, derives the complete fixed-degree crossed
  spectrum and a robust approximation bound, and evaluates signed
  attenuation filters after all cancellations. Three new verifiers
  record 54, 94 and 480 exact checks from actual successful runs.
  The newly displayed identities, rank/norm estimates and spectral
  deletion are derived in this attempt. They are not attributed to
  the tensor paper as three-dimensional CFT statements.

## Primary source

The next continuation on 3 December 2026 begins at repository head
`e73004aecaa108633ddd3c2f456dcb9d3b1f0dee`, with this attempt's
previous research committed as
`09526ef78b368c7230344573956a0a5cca02c93e`. It resolves the
fixed-creation approximate-rank question by a product compression
with a binomial ground-contraction gap. It also constructs an
exponential spectator deletion and a positive energy-preserving
change of both cuts. The exact local proofs and entropy arguments
are derived in this attempt. Its three verifiers record 25 and 70
exact checks and an output-filter fixture with 411 exact nonnegative
principal-minor checks plus the matrix, energy and homogeneous-span
identities.

The continuation on 2 December 2026 starts from
`6ffda95f91f4458f7bcd9827c4ee906319555e9f` in the same attempt.
It corrects that commit's mixed rank inference: the even and odd
factorizations use different matrix cuts. The trace-metric formulas
remain, but the unweighted rank sum is withdrawn. A failing structural
SymPy equality and its incorrectly reported success are corrected,
and output records are regenerated from actual executions. No file in
another attempt is changed.

The new worked results are the realignment/negative-spectrum witness,
the exact Gaussian counterfixture, the bosonic CCR construction with
energy shifts, the fixed-chaos Hilbert–Schmidt damping criterion, and
the composite GFF selected-defect tail. The source appendix was
re-read at the pinned commit below to check the two factorization cuts;
the CCR construction is derived here as a free oscillator benchmark,
not attributed to the paper as a three-dimensional CFT theorem.

The composite extension follows the same pinned source motivation:
preserve the full central pairing, the two crossed cuts and the actual
intermediate cost. Normal ordering, Bargmann contraction, the
Fischer/Pieri decompositions and Chebyshev interpolation are standard
ingredients; the notes give explicit coefficient and spectral proofs
for their use here. No claim of abstract novelty or external peer
review is made. The independent final audit removed an invalid
extension of the fixed-degree ancilla lower bound to simultaneously
mixed external and physical particle numbers, and supplied a
two-dimensional counterexample in the verifier.

1. OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*,
   24 November 2026. Inspected at commit
   `3344da59991ed94f9ba711217b29c1d760badfa6`:
   [introduction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex),
   [crossing appendix](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex),
   [curvature argument](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex).
   Source for the algebraic spectral rules, chiral-fermion pairing,
   intermediate-state shift, Pascal factorization and chiral counting.
   The inverse-norm lower bound and physical 3D comparison are derived
   in this attempt. No comment thread was used.
2. Filip Kos, David Poland and David Simmons-Duffin,
   *Bootstrapping Mixed Correlators in the 3D Ising Model*,
   [arXiv:1406.4858](https://arxiv.org/abs/1406.4858).
   Source for the established mixed-correlator/semidefinite-bootstrap
   framework. This attempt does not claim that mixed positivity is new.
3. Miguel F. Paulos, *Analytic Functional Bootstrap for CFTs in d > 1*,
   [arXiv:1910.08563v3](https://arxiv.org/pdf/1910.08563),
   section 3.1, equations (3.9)–(3.10).
   Source for generalized-free crossing and dimensions
   \(2\Delta_\phi+2n+\ell\). The normalized radial residues in this
   attempt are derived directly, without importing block conventions.
4. Edouard Pauwels, Mihai Putinar and Jean-Bernard Lasserre,
   *Data analysis from empirical moments and the Christoffel function*,
   [arXiv:1810.08480v2](https://arxiv.org/abs/1810.08480).
   Primary reference for the established moment/Christoffel method.
   The scalar and matrix atom inequalities, singular cases, and stated
   exponential-moment density result are proved explicitly in the note.
5. Duccio Pappadopulo, Slava Rychkov, Johnny Espin and Riccardo Rattazzi,
   *OPE Convergence in Conformal Field Theory*,
   [arXiv:1208.6449v3](https://arxiv.org/abs/1208.6449).
   Background for genuine radial OPE convergence and energy-tail control.
   It is not used to infer a uniform numerical tail constant over the
   unknown interacting candidate set.
6. Asger Kjærulff Jensen and Péter Vrana,
   *The asymptotic spectrum of LOCC transformations*,
   [arXiv:1807.05130v3](https://arxiv.org/abs/1807.05130).
   Context for norm-sensitive bipartite spectral quantities. No LOCC
   transformation law for CFT crossing is assumed in this attempt.

7. Wei-Kuo Chen, Nikos Dafnis and Grigoris Paouris,
   *Improved Hölder and reverse Hölder inequalities for correlated
   Gaussian random vectors*,
   [arXiv:1306.2410](https://arxiv.org/pdf/1306.2410), Theorem 1 and section 3.
   Primary source for the Gaussian Hölder and hypercontractive ingredient.
   The stronger linear Hilbert-tensor norm, compensated-form domain,
   full-mode threshold and explicit trace constant are calculated directly
   in this attempt, rather than inferred from the product-input bound.
8. David Simmons-Duffin, *TASI Lectures on the Conformal Bootstrap*,
   [arXiv:1602.07982](https://arxiv.org/abs/1602.07982).
   Source for scalar Ward conventions, radial adjoints, and conformal
   representation background. The normalized midpoint operator,
   reversed parameter-operator order, exact four-jet Gram, and frozen-slice
   regression are derived explicitly here.

9. Matthijs Hogervorst and Slava Rychkov,
   *Radial Coordinates for Conformal Blocks*,
   [arXiv:1303.1111v2](https://arxiv.org/abs/1303.1111v2).
   Primary source for the standard radial coordinate and its
   energy/angular interpretation. The explicit crossing-frame involution,
   mixed covariance factors, normalization identities and finite tail
   constants in this attempt are derived directly.
10. Miguel F. Paulos and Zechuan Zheng, *Bounding 3d CFT correlators*,
    [arXiv:2107.01215v2](https://arxiv.org/pdf/2107.01215v2),
    section 5, equation (5.1), with the reduced-correlator convention
    stated earlier in that paper. The displayed homogeneous candidate
    was checked as a possible positive recession direction. The
    negative radial coefficient found after literal conversion at
    external dimension one means that this candidate is not used as
    a positive input here. This limited source check does not assess
    the paper's numerical correlator bounds. The positive auxiliary-
    vacuum counterexample and the normalization repair in this attempt
    are independent of that candidate.

11. Tatsuya Tate, *A spectral analogue of the Meinardus theorem on
    asymptotics of the number of partitions*,
    [arXiv:math/0702857v2](https://arxiv.org/abs/math/0702857v2),
    published in *Asymptotic Analysis* 67 (2010), 101–123.
    Background for spectral bosonic state counting under the paper's
    integrality and geometric hypotheses. The new bivariate spectator
    coefficient is proved here by its explicit partition function,
    canonical concentration and lattice padding, rather than inferred
    from the one-copy theorem.

## Status of the calculation

Wick/Hermite identities, Gaussian-state covariance diagonalization,
Schmidt truncation, Christoffel variational bounds, radial conformal
representation theory and free-field shortening are established
ingredients. The explicit kernels, finite Gram matrices, normalization
counterexample, primary residues and exact witnesses are worked
calculations in this attempt, internally checked rather than claimed
externally peer-reviewed or new as abstract theorems.

The first two steps supplied a compensated bounded-sewing repair, a
global tree cutoff theorem, primary-sensitive four-point jets and a
small-radius local-pair bridge. The third step provides a direct radial
completion at the actual crossing geometry, a crossed odd-sector
control, an explicit four-variable crossing matrix, an exact supremum
for its stated smaller cone, and a finite external-null certificate.
The ordinary free field's spin-two selection is known; the present
calculation makes its shortening input and finite positive interface
explicit and independently checkable. No assumption from the original
tensor paper is silently imported as a three-dimensional CFT theorem.

The norm-capped relaxation and its primary bound assume a declared
channel support condition. The polynomial conformal-defect estimate
also assumes \(1/2\le\delta\le1\). The trace-kernel estimate concerns a
specified coherent projection; its projection operator is not small.
At generic dimension the trace and harmonic sectors are not conformal
submodules.

For the composite GFF, the full local trace-leg multiplication map is
unbounded, although a specified mixed Laplacian vector has an explicit
\(O(\delta-1/2)\) squared norm and a squared-norm tail of the same order.
The corresponding
interacting defect or realigned-even-block estimate remains an input.
The generalized-free result is a control, not a bound on unknown Ising
data. The fixed-chaos mode damping theorem is separate from a local
spacetime preparation, and whitening retains its inverse-metric cost.
No interacting Ising optimization or new Ising exclusion is asserted.

The preceding exact energy-shell rank obstruction did not itself rule out
approximate tensor compression. A true invariant block exhibits a
positive eigenvalue asymptotic to \(27/n\) and an explicit simultaneous
deletion budget. The stronger approximation obstructions apply to
the specified fixed-degree remainder with creation held exact and
to the specified signed attenuation regrouping, respectively.
The joint-harmonic character counts kernels within fixed energy
blocks, not a global kernel that permits cancellations across external
energies.

The new continuation settles the remaining-rank question for the
original energy-shell creation Gram: bounded central operator error
retains full leading entropy, and the shifted physical-rank target
forces error exponential in energy. An explicit spectral deletion
removes exponentially many directions at vanishing central error;
its smaller entropy coefficient leaves the remaining exponent intact.
Its large Frobenius cost shows that the earlier squared-eigenvalue
criterion was sufficient but not necessary.

The finite output-weight construction and energy constraints are
checked. The subsequent alternating-input argument rules out the
shifted physical rank for every output weight on this creation map.
It applies to the free-field occupation model of this attempt.

## Exchange and partition counting

The alternating-input identity, the shifted-shell operator bound,
the variable-energy marker estimate, and the exact high-energy filter
are derived in this attempt. The source paper motivates testing
both cut ranks of one pairing. The rank bounds here are specific
to positive crossing and bosonic multiplication. See
[antisymmetric-crossing.md](work/antisymmetric-crossing.md),
[shifted-rank.md](work/shifted-rank.md),
[adaptive-marker.md](work/adaptive-marker.md) and
[marker-deletion.md](work/marker-deletion.md).

Bell's consecutive-coefficient ratio theorem is stated as Theorem A
in J. P. Bell and S. N. Burris, *Partition Identities I. Sandwich
Theorems and Logical 0–1 Laws*, Electronic Journal of Combinatorics
11 (2004), R49. Both the shell count and the cumulative count here
are reduced Euler products with polynomially bounded multiplicities.
The fixed energy shift in the exact rank-density limit therefore
preserves their leading ratios.
[Article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v11i1r49)

## Ordered fields and positive factors

The tensor paper's [crossing appendix](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex)
isolates a full contraction with a pole-order multiplier, in a chiral
fermion space. In this continuation the tower multiplicities, odd
bosonic kernels, dual fields, exact-shell norm control and scalar
shift obstruction are derived for the original three-dimensional
scalar oscillator Hilbert space. The binary-code and mixed-alphabet
positive constructions use separate, energy-graded maps. Their
rank estimates and the spin-resolved multiplicity argument are in
the proof notes linked from [the report](output/report.md).

The parallel lattice calculation retains the weights of the four
magnetic sources and asks whether two source paths connect through an
ordinary current after sampling an FK cluster. Its path/cluster
estimates and the CFT limit require physical input beyond the
two-cut identities on an abstract Hilbert space.
[Parallel attempt at the inspected revision](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-path-connector.md)


## Rank converse and scaling-limit input

The energy-dependent code, the compressed-swap rank bounds, the
quadratic reduction, and the interpolation and positivity bounds for
symmetric swaps are derived in this attempt. The dimension-free
estimate used for arbitrary product projections is Corollary 14 of
Cubitt, Kastoryano, Montanaro and Temme, *Quantum reverse
hypercontractivity*. The symplectic action on Pauli labels is standard
Clifford theory. [Reverse hypercontractivity](https://arxiv.org/abs/1504.06143) ·
[Dehaene and De Moor](https://doi.org/10.1103/PhysRevA.68.042318)

The angular test uses the positive radial expansion of Hogervorst and
Rychkov and the scalar stress Ward identity in the normalization
specified in [the calculation](work/angular-wick-gap.md). The implication
from a failure of the full Wick hierarchy to an Ising four-point deficit
uses the ferromagnetic comparison in Aizenman and Duminil-Copin,
Eq. (5.43). The angular jet coefficients use the classical Gegenbauer
connection formula. [Radial expansion](https://arxiv.org/abs/1303.1111) ·
[Moment inequality](https://www.ihes.fr/~duminil/publi/20194dising.pdf) ·
[Gegenbauer coefficients](https://dlmf.nist.gov/18.18.E16)

The two-ball calculation uses the fractional Gaussian field domain
decomposition, the Riesz and jump kernel constants, and the fractional
Dirichlet torsion on a ball. The explicit cross-component lower bound
and its comparison to lattice conditional-mean prediction are derived
in [boundary-screening.md](work/boundary-screening.md).
[Fractional Gaussian fields, §5](https://arxiv.org/abs/1407.5598) ·
[Fractional Laplacian conventions](https://arxiv.org/abs/1507.07356) ·
[Dyda, Theorem 1](https://arxiv.org/abs/1103.3387)


## Angular projection and code rank

The solved planar calibration uses the full-plane two- and four-spin
correlations in Chelkak, Hongler and Izyurov, Eq. (1.6). The connection
probability uses the random-current identity, with the pair sources
permuted to the two packet pairs. The fixed-interval polynomial bound,
finite-window Ward weight and lattice reflection estimates are derived
in the linked proof notes. [Planar spin correlation](https://arxiv.org/pdf/1202.2838#page=6) ·
[Duminil-Copin, Eq. (24)](https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf#page=15)

For the random binary code benchmark, the distance and error exponents
are related to the typical-code and erasure-channel literature.
The conversion to the native crossing ranks, shortening argument
for adaptive product restrictions, and mixed-alphabet native norm
bounds are developed here. [Barg and Forney](https://user.eng.umd.edu/~abarg/reprints/rce.pdf) ·
[Chan, Fu and Xiong](https://doi.org/10.1007/s10623-024-01516-5)


## Separating layers and radial multiplicity

The finite-prism determinant follows from the spin monomials on a square,
the two magnetic transfer eigenvectors and the four-spin Lebowitz sign.
The quantum-square limit uses the elementary finite-matrix transfer
product. The rank-twelve pair frame, interior filter and bounds for
conditional responses are derived in this attempt. The Gaussian
multiplet calculation uses the same one-particle normalization as
[gaussian-entropy.md](work/gaussian-entropy.md).

A read-only parallel result already proves a strict finite-cylinder
threshold above two magnetic masses, using an exponential bound on
current avoidance at fixed transverse diameter. The determinant test
here compares two transmitted vector modes to the mirror-odd even
sector. Its numerical value depends on their separate magnetic overlaps.
[Parallel cylinder threshold at inspected revision](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/cylinder-pair-threshold.md)

The binary-code lower bound uses a classical first linear-programming
distance upper bound with a shortened suffix. The additional prefix
tilt and retained Bell mass concern compression on two arbitrary
high-entropy product factors.
[Distance theorem and rate calculation](work/deterministic-compression.md)

## Wide sections and a local stress probe

The critical bulk argument uses Qiu's Theorem A and Stieltjes line
Lemma 4.2, together with the radial Fourier density in Theorem 4.3.
The two-sided scale selection, mass-uniform magnetic determinant,
comparison with the physical alternating norm and many-mode lower bound
are given in the new note. Absolute fourth-cumulant monotonicity follows
from Camia–Jiang–Newman with their corrected proof. The continuum
stress-response calculation uses the normalizations of the earlier Ward
note. The free-field partial-wave decomposition and quantitative losses
are computed directly here.
[Rotation and Stieltjes input](https://arxiv.org/html/2611.35889v1#S4.SS1) ·
[Switching input](https://arxiv.org/abs/1912.07973) ·
[Monotonicity erratum](https://arxiv.org/abs/2611.09151) ·
[Magnetic modes](work/bulk-magnetic-modes.md) · [Sparse interface](work/uniform-window-crossing.md)

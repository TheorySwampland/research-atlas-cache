# Source and decision record for the thirteenth continuation

Date: 2026-10-28. Scope: the existing attempt only. The source repository remains read-only, pinned to fa83ee2114784bf15feb4deebdc192b9a7d71d37. The starting target main was 7e2dbfe7365168624ff4d9e84fc2d619643259ad. No other problem or attempt is changed.

## Inherited input

1. The exact index, original four-charge cone, grading, and normalization are those in ../../problem.md and the pinned source's work/coefficient.md and work/envelope.md. There is one full SU subtraction, and q=xuv/p is imposed throughout.
2. [The complete finite-head transfer](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-dense-assembly-finite-head-transfer-61.md), especially its thermal commutator and scalar polynomial trace formula, supplies polynomiality and the scalar degree bounds. Forming the infinite-shift commutator before compression remains essential.
3. This attempt's cyclotomic-rank-descent.md supplies the polynomial dependence on x^N, including the algebraic ranks zero and one. Its cyclotomic-shallow-entropy.md supplies the scalar-resummed small-rank bound. Those proofs are used as established inputs rather than re-run.
4. The exact scalar-Gaussian norm and its positive target pressure are from scalar-gaussian-coefficient-bridge.md and scalar-gaussian-transform.md. The new norm comparisons do not assume the unproved physical lower-pressure or directional upper-tangent data.

## Established mathematical tool

Newton interpolation, its divided-difference formula, Euler inversion, the elementary partition generating function, and Markov's polynomial derivative inequality are classical, not claimed as new mathematics.

The standard Euler identities used to interpret the optional rank generating series are [DLMF 17.5.1 and 17.5.4](https://dlmf.nist.gov/17.5). The scalar variable x is their q-base; the rank marker z is an auxiliary formal variable, not a new physical charge. The previous upstream [fermionic grand-vacuum identity](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-grandcanonical-particle-hole-64.md) includes x^{N(N-1)/2} in its rank weights and is explicitly distinguished from the current Euler-normalized rank series.

For the derivative estimate, see Kalmykov, Nagy and Totik, [Bernstein- and Markov-type inequalities, arXiv:2104.02348](https://arxiv.org/abs/2104.02348). The classical interval inequality ||p'||_{[-1,1]}<=d^2||p|| is rescaled to [0,1] and iterated. Its finite-dimensional norm-valued version follows by applying the scalar statement to a norming functional. No specialized asymptotic extension or numerical version of that inequality is needed.

## New deduction in this attempt

The first result is stronger than the previous shallow-root statement at x=1. In independent source-mode bookkeeping, an r-insertion coefficient of the **exact normalized numerator** is divisible by (1-x)^r. After division, the positive pure-scalar probability measure bounds it by N^{2r}/prod nu_m! on [0,1]. Combining that with exact polynomiality and Markov's inequality controls every normal layer up to the full SU pole order at only exp[O(N log N)] cost on quadratic original charge windows. Consequently the entire assembled x=1 principal part, including its macroscopically deep layers, has zero quadratic entropy.

The second result is the finite N+1-term assembly into rank-independent integer polynomial Newton kernels. The source-cost onset and complete pole cancellation are consequences of the actual rank polynomial, not generic properties of an arbitrary sequence of indices. Low Newton rank is then removed from its **entire** scalar dependence, not just from selected principal layers.

The third result keeps these removals compatible with the final target: both local all-rank window rates and positive-part scalar-Gaussian norm pressures survive the subtractions. The overlap between the low-rank array and the unit-pole array is explicitly included; it is not subtracted twice without control.

## Decision and limitation

The initial Newton regrouping by itself was not treated as a coefficient lower bound. Its potentially exponentially large signed macroscopic kernels remain a problem. The decisive additional observation was that x=1 admits a positive **reference scalar measure** and an insertion-count vanishing law, which is absent from the coarse effective-rank estimate. This permits removal of the whole unit pole without optimizing a decimal upper cap.

The full physical source is never asserted positive. Nor is the same vanishing law claimed at a general nontrivial scalar root of unity: there only the modes divisible by its order have a vanishing factor 1-x^m. The new x=1 theorem must not silently be extended to those roots.

The surviving array retains nontrivial scalar phases, macroscopic Newton ranks and the regular polynomial part. Their signed asymptotics, the target lower pressure, and transverse charge localization remain unproved. The result is not a counterexample to the original entropy equality.

## Work record

This continuation is analytical. It adds no numerical optimization, sample calculation, old-certificate re-execution, or independent-review task. Internal checking was limited to the new normalization, insertion-count/degree distinction, factorials, pole multiplicity, overlap subtraction and the positive-part qualifier on Gaussian pressure. No formal verification, external review or completed original entropy proof is claimed.

# Source boundary and research decision: cyclotomic rank descent

Date: 2026-10-28. Twelfth continuation. This batch changes only the existing attempt for problem 0081. Its object is the complete original signed coefficient array, not an unsigned Hilbert series.

## Inherited input

The read-only source is `TheorySwampland/n4-sym-superconformal-index`, pinned to `fa83ee2114784bf15feb4deebdc192b9a7d71d37`.

The principal input is [scalar-dense-assembly-finite-head-transfer-61.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-dense-assembly-finite-head-transfer-61.md): its equations (13)--(19) give the rank-independent finite-head operator and the exact normalized trace polynomial, while the final scalar-degree statement gives degree at most $(m+2)K$. The file was read through these formulas. Its companion [scalar-full-source-finite-rank-trace-61.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-full-source-finite-rank-trace-61.md) explains why infinite-shift commutators must precede compression. No new operator-norm hypothesis is added.

The pure scalar identity $\mathcal I_{U(m)}(x)=(x;x)_m^{-1}$ is the same established Cauchy/Schur identity underlying that source's fermion partition function. This batch keeps it intact when estimating the physical perturbation; bounding the scalar source by the full matrix dimension instead would unnecessarily lose an extra power of the effective rank in the scalar logarithmic cost.

The original support, grading and window conventions are those of [coefficient.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/coefficient.md) and the read-only problem statement. No reference entropy is used to prove the new identities or estimates.

## Additional deductions in this batch

The exact finite-head trace is reorganized into one polynomial in $T=x^m$, at each transverse cutoff. This yields divisibility of rank differences by powers of $1-x^k$, normal-jet descent to ranks at most $r+ks$, and actual leading scalar-pole coefficients after the full signed assembly.

A scalar-resummed coefficient majorant then proves subquadratic growth whenever that effective rank is $o(N)$ at original quadratic charge degree. This estimates a specified portion of the actual scalar partial fractions, not an auxiliary total variation. Removing any collection of such packets, uniformly with submacroscopic effective rank, leaves both original local entropy envelopes exactly unchanged. This final assertion is a theorem about the original problem's observable, not a conditional saddle-transfer criterion.

The unresolved quantity is now more specific within this route: pole layers with macroscopic effective rank, including large residual rank at growing root order, and the regular polynomial part. Neither has been shown to match gravity or to be exponentially small.

## Relation to standard mathematics and literature

Finite Newton differences, polynomial interpolation, Cauchy coefficient estimates, and the Cauchy/Schur scalar identity are standard. No priority claim is made for them. The application here is their combined use on the complete source-normalized physical index, with growing transverse degree and the prescribed all-rank local-window limits.

The external root-of-unity literature includes Arabi Ardehali--Murthy, [arXiv:2104.02051](https://arxiv.org/abs/2104.02051), on an angular/R-charge chemical potential approaching roots of unity, and Eleftheriou, [arXiv:2207.14271](https://arxiv.org/abs/2207.14271), on Schur-index asymptotics. Their indexed abstracts were inspected for scope. Neither is used as a proof input for the independent-scalar, full four-charge identities above, and no detailed claim about their full texts is made. The scalar root here is not a synonym for an angular nome root or a Schur specialization.

Repository code search for the root/cyclotomic terminology returned no matches; that limited search is not an exhaustive novelty audit. The actual derivation is explicit and relies on the pinned finite-head input regardless of terminology elsewhere in the source.

## Decision and failure record

The preceding charge-stencil theorem required a nonzero, fully assembled physical contribution. The exact scalar leading-pole formula now identifies one such **same-scalar-root** contribution without a presumed saddle or an uncontrolled sum over string partitions. It is not yet a full four-fugacity saddle packet.

The attempted shortcut of using this leading pole for the missing black-hole-scale lower bound fails in the submacroscopic effective-rank regime: the entire shallow band has zero quadratic entropy. Its formal nonvanishing cannot substitute for the required positive exponential rate. This is a proved limitation of that approximation, not a claim that the full index lacks the proposed entropy.

The scalar-Gaussian lower-pressure and directional upper-tangent conditions from batch nine remain unproved. The batch-eleven detector remains useful if a macroscopically large, fully assembled contribution is found. Gauge-contour total-variation lower limits are not used here to infer signed lower bounds.

No numerical optimization, sampled example, previous-certificate rerun, formal verification, or independent external review was performed. Internal derivation checks were limited to the new rank algebra, the two cyclotomic normalization factors, the retained scalar integral, and the order of the original window limits. Earlier files are preserved unchanged.

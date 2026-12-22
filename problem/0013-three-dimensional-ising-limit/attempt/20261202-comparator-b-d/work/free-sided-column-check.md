# A higher-width check of the same free-sided column

The active target is the [upstream displacement criterion](../../20261207-gap-audit/work/positive-cylinder-displacement.md), not the small improvements in logarithmic exponents. In exactly its finite geometry (free sides, two positive caps, independent lengths \(2W\) and \(4W\), common core), continue its disagreement-cluster experiment beyond \(W=32\). This is the original binomial observable for \(D_W=-\log P_W\); no four-point extrapolation is made.

| \(W\) | Seed IDs | Sweeps measured | Through crossings | No-through fraction |
| ---: | :--- | ---: | ---: | ---: |
| 48 | 17 | 576 | 3 | 0.99479 |
| 64 | 17 | 576 | 5 | 0.99132 |
| 64 | 18 | 576 | 7 | 0.98785 |

At \(W=64\) the pooled estimate is \(1140/1152\), or \(D_W\approx0.01047\). This is consistent with the upstream small-width estimates; the number of independent chains is too small to resolve drift or certify a uniform bound. The completion criterion uses the exact critical temperature and unbounded scales, not the nominal coupling in the finite simulations.

## Reproduction

Use upstream `work/displacement_probe.cpp` in the [pinned source tree](https://github.com/TheorySwampland/research-atlas-cache/tree/bb7d20fe51c1c0e47774204ce2705983db3ef8e8/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit). Compile with `clang++ -O3 -std=c++17` and pass arguments `48 48 96 17 240 12 48`, `64 64 128 17 320 12 48`, and `64 64 128 18 320 12 48`. Column 8 of the [raw batches](../experiment/column-displacement/w48-w64.tsv) is measured sweeps and column 9 counts through crossings. The program records the seeds of the independent spin and bond streams.

## An original-law check without a second variance simulation

The complementary [fixed-aspect magnetic test](../../20261207-gap-audit/work/cylinder-wall-memory.md) can also be run as a one-law test even if cap contact is common. In the untouched positive-cap FK column let \(N\) be the cap-connected window mass and \(Q\) the sum of squared window weights of free clusters. Conditional fair signs give \(\operatorname{Var}(B)=\operatorname{Var}(N)+E Q\). The arbitrary-field covariance comparison used in the upstream proof therefore yields \(EQ\le V_B\), with \(V_B\) the free reference variance. If \(Q>0,\ N/\sqrt Q\le K\) has probability at least \(a>0\), it also holds jointly with \(Q\le2V_B/a\) on a set of probability at least \(a/2\). There \(N/\sqrt{V_B}\le K\sqrt{2/a}\). The same lower-tail concentration argument yields \(EN/\sqrt{V_B}\le K\sqrt{2/a}+\sqrt{2\log(2/a)}\). Thus a constant bounded quantile of the single-sample ratio on unbounded growth scales suffices, without any auxiliary simulation for \(V_B\) or any window being entirely missed. Conversely the all-Gaussian branch on those growth scales demands that \(N/\sqrt Q\) diverge in probability. Set the ratio to infinity at \(Q=0<N\) and zero at \(N=Q=0\).

Neither a uniform ratio quantile nor a uniform no-through probability is proved. The additional data support concentrating on the actual column rather than on further refinements of the bubble-log exponents.

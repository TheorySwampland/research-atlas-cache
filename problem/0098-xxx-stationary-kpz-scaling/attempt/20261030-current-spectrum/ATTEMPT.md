# Current spectrum and stationary spin transport

- **Goal:** determine the fixed infinite-temperature, zero-field XXX stationary KPZ two-point conjecture in [the problem](../../problem.md).
- **Route:** positive current spectra, carrier covariance, and the selected classical flow's physical norming source.
- **Status:** two analytic batches completed; the KPZ conjecture remains unresolved.
- **Conclusion:** the difference-current bound now has explicit growing-target control, and the actual norming-source Gram norm diverges at least as \(\sqrt L\), ruling out a proposed uniform source bound; positive carrier scheduling and deterministic linear classical gauges have sharp limitations, while the required low-frequency KPZ limit remains open.

Started on 2026-10-30 (Asia/Shanghai). Only this attempt directory is writable. The problem statement and the reference repository are read-only.

The latest batch was completed on 2026-10-31 (Asia/Shanghai). The directory keeps its start date.

## Reference

The source is [xxx-spin-chain, commit 7b7fd2f](https://github.com/TheorySwampland/xxx-spin-chain/tree/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling). Its entry, complete problem, report, handoff, and relevant derivation were read before choosing this route. The reference's exact target is a weak Schwartz-test limit with one time-independent length constant; neither a transport exponent nor a static fluctuation theorem settles it.

The existing reference gives an Abel current lower bound of order \(z^{-1/7}(\log(1/z))^{-1/7}\), an upper bound of order \(z^{-5/7}\), and a dyadic second-moment lower bound of order \(T^{8/7}(\log T)^{-1/7}\). Its remaining fundamental-to-giant comparison and selected Ishimori profile are open.

## Record

- [Norming-source Gram](work/norming-source-gram.md): passage from deterministic spectral parameters to random poles, a \(\sqrt L\) squared-norm lower bound for every nonempty bounded band, and persistence after conserved-spin subtraction.
- [Uniform target response](work/uniform-target-response.md): \(zG_{D_a}(0,z)\le C\min\{1,a^{48/17}[1+\log(2a)]^4z^{6/17}\}\), its finite-momentum error, and an explicit admissible growing-target diagonal.
- [Carrier averaging frontier](work/carrier-averaging-frontier.md): unequal fresh-carrier absorption, arbitrary convex averaging, and a sharp obstruction to improving the present primitive/source certificate by positive scheduling.
- [Linear current gauge](work/linear-current-gauge.md): sharp source-cost lower bound for every finite signed linear spin correction, the smooth finite-cylinder obstruction, and a precise spatial-covariance condition that would improve the temporally regularized current bound.
- [Pointwise transport](work/pointwise-transport.md): complete two-frequency spectral argument, quantitative low-frequency mass, and an analytic sharpness construction.
- [Pauli-weight absorption](work/pauli-weight-absorption.md): fresh-row weighted filtration, complete source/contact bound, and the improved difference-current response exponent \(6/17\).
- [Sharp contact capacity](work/sharp-contact-capacity.md): the two logarithmic regions and the complete coefficient \(25/288\).
- [Discrete current corrector](work/discrete-current-corrector.md): exact positive current component omitted by a dispersion-only argument and its regularized corrector cost.
- [Critical current field](work/critical-current-field.md): joint spin/current central limit theorem, exact weak-second-moment tail, and the selected-flow generator consequence.
- [Critical spin cusp](work/critical-spin-cusp.md): sharp small-time covariance, logarithmic truncated spectral moment, and the generator-domain threshold.
- [Research report](output/report.md): result, source boundary, and continuation priority.

The new derivations use the explicitly cited reference estimates and identities as inputs and do not claim a fresh proof of their carrier algebra. The new norming-source conditional step received a targeted check; the complete batch is not independently reviewed. No numerical simulation is used.

## Next step

The difference-current estimate now has explicit target-size growth, but its \(6/17\) response exponent still fails at the critical \(t^{2/3}\) comparison scale. Optimizing positive sizes and averaging weights cannot repair that exponent within the current certificate. The next quantum object is the joint covariance of carrier heights after conserved-spin subtraction, or a fixed-probe current estimate with a more efficient primitive.

For the classical route, the unmodified sum of norming sources cannot satisfy the required bounded Gram estimate, even after total-spin subtraction. A covariance-controlled replacement must retain its physical-spin source and dynamical cost. Separately, the already existing time-regularized current has finite variance; a uniform spatial Fejér bound for that nonlocal current would improve its point-current variance to \(O(T)\). This Fejér bound and the selected flow's exact long-time KPZ profile remain unproved. The report records the precise remaining quantities.

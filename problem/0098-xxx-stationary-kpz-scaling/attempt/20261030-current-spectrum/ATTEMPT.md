# Current spectrum and stationary spin transport

- **Goal:** determine the fixed infinite-temperature, zero-field XXX stationary KPZ two-point conjecture in [the problem](../../problem.md).
- **Route:** positive current spectral measures, exact carrier contact, and critical classical-current fluctuation.
- **Status:** analytic batch completed; the KPZ conjecture remains unresolved.
- **Conclusion:** new pointwise transport and difference-current bounds are \(M_2(t)\ge c t^{5/7}(\log t)^{-1/4}\) and \(zG_{D_a}(0,z)\le C_a z^{6/17}\); the selected classical flow has an exact \(t^2\log(1/|t|)\) spin cusp, while the required low-frequency KPZ limit remains open.

Started on 2026-10-30 (Asia/Shanghai). Only this attempt directory is writable. The problem statement and the reference repository are read-only.

The batch was completed on 2026-10-31 (Asia/Shanghai). The directory keeps its start date.

## Reference

The source is [xxx-spin-chain, commit 7b7fd2f](https://github.com/ACACIA0047/xxx-spin-chain/tree/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling). Its entry, complete problem, report, handoff, and relevant derivation were read before choosing this route. The reference's exact target is a weak Schwartz-test limit with one time-independent length constant; neither a transport exponent nor a static fluctuation theorem settles it.

The existing reference gives an Abel current lower bound of order \(z^{-1/7}(\log(1/z))^{-1/7}\), an upper bound of order \(z^{-5/7}\), and a dyadic second-moment lower bound of order \(T^{8/7}(\log T)^{-1/7}\). Its remaining fundamental-to-giant comparison and selected Ishimori profile are open.

## Record

- [Pointwise transport](work/pointwise-transport.md): complete two-frequency spectral argument, quantitative low-frequency mass, and an analytic sharpness construction.
- [Pauli-weight absorption](work/pauli-weight-absorption.md): fresh-row weighted filtration, complete source/contact bound, and the improved difference-current response exponent \(6/17\).
- [Sharp contact capacity](work/sharp-contact-capacity.md): the two logarithmic regions and the complete coefficient \(25/288\).
- [Discrete current corrector](work/discrete-current-corrector.md): exact positive current component omitted by a dispersion-only argument and its regularized corrector cost.
- [Critical current field](work/critical-current-field.md): joint spin/current central limit theorem, exact weak-second-moment tail, and the selected-flow generator consequence.
- [Critical spin cusp](work/critical-spin-cusp.md): sharp small-time covariance, logarithmic truncated spectral moment, and the generator-domain threshold.
- [Research report](output/report.md): result, source boundary, and continuation priority.

The new derivations are not independently reviewed. They use the explicitly cited reference estimates and identities as inputs and do not claim a fresh proof of their carrier algebra. No numerical simulation is used.

## Next step

The new difference-current estimate controls the full overlap/contact contribution, but still freezes only on lengths larger than \(t^{14/17}\), and its constants are fixed-target constants. The original comparison needs the shorter \(t^{2/3}\) scale on a compatible growing-target diagonal. The classical cusp is a high-frequency statement; the selected flow's low-frequency spin covariance and exact long-time shape remain the other main gap. The report specifies both continuation targets and records which tempting substitutions fail.

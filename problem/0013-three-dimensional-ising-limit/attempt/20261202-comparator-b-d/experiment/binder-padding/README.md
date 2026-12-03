# Padding pilot for the Binder screen

**Decision:** Do not scale up the free/wired screen unchanged. The finite-box fourth deficit is visible, but the deterministic boundary/temperature budget exceeds the cosine shortfall by an order of magnitude at these sizes.

The uniform probe is the central cube of side 6. Boxes have side 12, 24 and 36. The common coupling 0.221654626 is a [numerical estimate](https://arxiv.org/abs/1806.03558), not a certified critical value. For side 24 we also test the two endpoints reported in [Qiu's bracket](https://arxiv.org/abs/2611.31872). The wired variant fixes and identifies the outermost layer; even probe moments are those of the symmetrized plus law. Each stage uses four chains, each discarding 600 sweeps and then taking 1,250 calibration or 2,200 observation sweeps, with separate seeds. Total elapsed time on the connected Mac was 28 s with four workers.

At the common coupling the estimated error budget ρ=1−V_free/V_wired was 0.750, 0.508 and 0.357 for the three box sizes. At side 24 it was 0.798 with the reported temperature bracket. The cosine shortfall from exp(−1/2) was at most 0.057 at the common coupling; independent normalization uncertainty must be added to the reported cosine block SE. At side 36 the direct fourth-deficit estimates were 0.76 (free) and 1.23 (wired). These are finite-box values for one probe, not critical scaling data or a certified bound on the original law.

One can replace ρ by ρ/2 for the upper bound using the wired cosine. Compare the original and wired laws at the wired argument, where the merger bound costs at most ρ/2. Moving the original law's normalized argument down to the wired argument increases its characteristic function by the Lee–Yang product, since both arguments are before its first zero. Thus C_c≤C_wired+ρ/2. Even this smaller error budget is too large in the pilot.

A fixed strictly straddling temperature bracket cannot certify the large-scale limit by this rule: below criticality, susceptibility summability gives \(V_-\le\chi(\beta_-)\sum w_x^2\). Above criticality, plus FKG and wired domination give \(V_+\ge m_+(\beta_+)^2(\sum w_x)^2\). Thus for a fixed shape at scale R, \(V_-/V_+=O(R^{-3})\), even with arbitrary padding; ρ/2 tends to 1/2, whereas a Lee–Yang unit-frequency cosine is at least exp(−2/3). Increasing the sample count does not fix either deterministic error.

## Reproduce

```sh
d=$(mktemp -d)
c++ -std=c++17 -O3 pilot.cpp -o "$d/pilot"
D="$d" python3 run.py
```

The SEs in result.txt are rough within-chain block diagnostics, not certified intervals. No mixing or thermalization bound was supplied. At β=0 the sanity check reproduced V=216, E[S⁴]=139536 and the independent-spin cosine. No OPE observable was measured.

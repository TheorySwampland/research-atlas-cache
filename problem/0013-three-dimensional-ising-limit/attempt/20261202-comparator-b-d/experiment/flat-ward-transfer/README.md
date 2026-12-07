# Exact transfer check of the signed two-wall shear

The [two-wall magnetic test](../../work/two-wall-null-magnetic-test.md) asks whether the original signed shear and the exact translation endpoint agree after one common rescaling, including when the pair of probes moves together in the normal direction. Here both responses and both marginal subtractions are contracted on the actual stationary nearest-neighbor Ising cylinder. This is a small-width, floating-point transfer calculation without Monte Carlo, at the nominal coupling \(0.221654626\), not a critical asymptotic estimate.

## Geometry and contraction

For a periodic \(w\times h\) transverse slice, take walls \(N=2H+1\) steps apart, \(H\) layers to either side of the native shear bond. Put a cosine magnetic layer on one side and a sine layer on the other with momentum \(2\pi k/w\) in the translation direction. The profiles are constant across the other tangential coordinate. Average the two opposite vertical shifts \(\pm\delta\) at a fixed normal separation: the two exterior distances from the walls are \(b+\delta,b-\delta>0\). The two shifts make the test exactly antisymmetric under exchanging the walls; they have identical endpoint targets. These are layer probes on the transverse torus, not a compact three-dimensional test of closed-surface flux.

Let \(M=T/\lambda_{\max}\) be the symmetric transfer operator, \(v\) its unit Perron vector, and \(B'\) the signed seam insertion \(DBD/\lambda_{\max}\) in the [transfer convention](../../work/flat-shear-transfer-current.md). Wall functions \(f,g\) appear as vectors \(vf,vg\). For \(F_\pm=M^{b\pm\delta}(v f_0)\), \(G_\pm=M^{b\pm\delta}(v g_0)\), the raw averaged wedge is
\[
 \langle M^H F_+, B' M^H G_-\rangle
 +\langle M^H F_-, B' M^H G_+\rangle .
\]
The native left marginal vector is \(M^H B'v\); the left magnetic marginal for each wedge is \((F_\pm M^NG_\mp-G_\mp M^NF_\pm)/v\), multiplied pointwise. Solve the centered wall Poisson equation with \(I-M^N\) and use the same subtraction as in [(1)](../../work/two-wall-null-magnetic-test.md). The endpoint is the independently contracted \(2\langle M^{N+2b}(v f_0), (U-U^{-1})(v g_0)/2\rangle\). Both responses omit the same factor \(1/a\). The code applies the vertical bond operator by \(wh\) two-by-two tensor contractions, so its work vectors have size \(2^{wh}\), rather than forming the dense transfer matrix. The raw table includes the numerical Perron and Poisson residuals, and for the shallower source reports the relative one-step Rayleigh residual of its normalized transfer-prepared magnetic state.

## What the check says

For \(k=1\) and \(H=\lfloor w/2\rfloor,\ b=w\), the projected native/endpoint ratio at \(\delta=0\) was \(0.949099,0.949755,0.951229,0.949732,0.949462\) for \(3\times3,4\times3,4\times4,5\times3,6\times3\). Moving the pair up to \(\delta=b-1\) changes this ratio by at most \(1.6\times10^{-5}\) relatively. The wall subtraction itself never changes these values at that precision. The three shorter-buffer tests at \(H=1,b=2\) still have the same sign with relative drift at most \(3.8\times10^{-5}\) for the first mode.

The near equality under cut motion is not evidence that every probe has the same coefficient. At \(6\times3,H=1,b=2,\delta=0\) the two ratios are \(0.949451\) and \(0.955773\) for \(k=1,2\), even though the Rayleigh residuals of the prepared states are each below \(7\times10^{-4}\). Thus near-single-mode transfer behavior and cut independence within one mode do not establish common normalization across modes. The extra requirement is a common low-momentum limit for the signed native coefficient of the *actual magnetically accessible states*, together with control of off-energy-diagonal matrix elements for a fixed buffered profile. Neither follows from a total-momentum bound on the full operator, nor can small cross sections in this experiment test that joint limit.

Run reproducibly with a C++17 compiler, for example:
```sh
c++ -O3 -std=c++17 run.cpp -o /tmp/ising-ward-transfer
/tmp/ising-ward-transfer 6 3 1 2 2
```
See [all contractions](result.tsv) and [source](run.cpp).

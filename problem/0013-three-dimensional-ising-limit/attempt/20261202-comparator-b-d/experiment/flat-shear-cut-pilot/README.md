# Signed planar cut pilot on the original transfer cylinder

The [local planar bond insertion](../../work/flat-shear-transfer-current.md) can be evaluated against the exact shift on the **same** magnetic product, without evaluating the full-wall likelihood. This finite-cylinder pilot measures the cut-position drift after both same-side subtractions. It also tests two independent tangential wavelengths against one scalar calibration.

## Experiment

Use the periodic \(N_x\times N_y\) transverse cylinder with infinite axis length. Write \(P=DKD/\lambda\) in the symmetric transfer representation, with unit Perron vector \(\psi\). Set
\[
 C=\frac{\beta}{2\lambda}D\sum_j
         (Z_jKZ_{j+e_1}-Z_{j+e_1}KZ_j)D .
\]
There is no kernel ansatz here: \(C\) is the bare signed bond response in the original positive transfer model. The two sources are a real Fourier magnetization \(f\) and its exact one-step centered tangential difference \(g\), oriented as in the [two-wall test](../../work/two-wall-null-magnetic-test.md). Use \(a=1\) for these ratios, since the common factor cancels. Let \(u=f\psi\) and \(v=g\psi\); \(f\) and \(g\) use the same normalization, \(\|f\psi\|_2=1\). For source distance \(L=2j+1\), place the insertion with left and right transfer buffers \(l=j-q\) and \(r=j+q\). The exact endpoint response is \(-2\langle v,P^Lv\rangle\), independent of \(q\). The bare native response is
\[
 A_q=\langle P^l u, C P^r v\rangle-\langle P^l v, C P^r u\rangle .
\]
Skew-adjointness of \(C\) makes \(A_q=A_{-q}\). For the antisymmetric part of the wall score, its left marginal in the symmetric transfer representation is \((P^l+P^r)C\psi/2\). This is enough because the test is antisymmetric. The left marginal of the test is \(f(P^L v)-g(P^L u)\) in the same representation. Solve
\[
 (I-P^L)h=f(P^L v)-g(P^L u),\qquad h\perp\psi .
\]
The native response after both marginal nulls is exactly \(A_q-\langle h,(P^l+P^r)C\psi\rangle\), by reversibility and the symmetric wall energy identity. Solving for the test marginal instead of the score marginal avoids forming the two-wall joint matrix.

## Result

At the trial coupling \(\beta=0.22165\), the \(4\times4\) cylinder and \(j=5\) give the following two-null ratios (native divided by exact target). The momentum \(k_x\) is always \(2\pi/4\). The columns use centered \((5,5)\), displaced \((3,7)\), and near \((1,9)\) cuts for the identical source pair.

| \(k_y\) | Exact target | Centered | Displaced | Near |
| --- | ---: | ---: | ---: | ---: |
| \(0\) | \(-4.1273\cdot10^{-7}\) | \(-0.95123134\) | \(-0.95122147\) | \(-0.95094871\) |
| \(2\pi/4\) | \(-3.4531\cdot10^{-9}\) | \(-0.94869312\) | \(-0.94868071\) | \(-0.94837936\) |
| \(\pi\) | \(-1.3657\cdot10^{-10}\) | \(-0.94719997\) | \(-0.94718774\) | \(-0.94688780\) |

For a fixed transverse momentum the sign agrees across placements after an overall orientation choice, but the normalized amplitudes differ. In this finite pilot the larger distinction is between transverse wavelengths: centered ratios differ by about \(0.004\) between \(k_y=0\) and \(k_y=\pi\), even though the shift uses the same longitudinal momentum. The near-cut comparison is deliberately microscopic; using the \((3,7)\) cut at the same source separation retains a much smaller difference. A fixed-width computation with increasing axial buffers strongly suppresses cut drift when both buffers grow, while the different momentum calibrations still separate. This is consistent with transfer filtering on a fixed cylinder, not evidence for any rate at increasing transverse size.

The code uses a matrix-free product \(K\) and double-precision power iteration and Poisson summation. The largest reported relative Perron residual is below \(5\cdot10^{-15}\); reflection gives a second numerical check. These are diagnostics, not certified intervals or an exact-\(\beta_c\) sign theorem. The experiment did not take a joint physical scaling limit. The finite-size question to ask next is whether the **two-wavelength mismatch**, with both physical momenta and both source buffers held fixed as the transverse circumference in sites grows, decreases faster than the individual responses. Measuring only cut drift with large transfer depth at fixed transverse width will not answer it.

Reproduce from this directory:
```sh
c++ -std=c++17 -O3 main.cpp -o /tmp/ising-cut-pilot
```
Run `/tmp/ising-cut-pilot 4 4 0.22165 1` for the \(k_y=2\pi/4\) case. The final optional argument is the integer transverse Fourier index. See [raw output](result.txt).


## Fixed physical geometry across three widths

`scale.cpp` keeps the physical square width equal to one, so \(a=1/N\), and keeps the mode indices \((1,0)\), \((1,1)\) at every \(N\). The centered buffer is \(j=N\) layers on each side, and the offset is \(\lfloor N/2\rfloor\); thus the individual centered physical buffers are fixed and the asymmetric displacement is rounded only to the lattice. Both the native and exact shifts carry the same factor \(1/a\), which cancels from their ratio. All results below use the same trial coupling, \(0.22165\). For \(N=4\) the offset responses are compared at \((2,6)\), not at the earlier \(j=5\) placements.

| \(N\) | Centered ratio, \((1,0)\) | Centered ratio, \((1,1)\) | Absolute difference between modes | Larger absolute cut drift |
| --- | ---: | ---: | ---: | ---: |
| 3 | \(-0.94909926\) | \(-0.94632047\) | \(0.00277879\) | \(0.00001373\) |
| 4 | \(-0.95122799\) | \(-0.94868847\) | \(0.00253952\) | \(0.00005862\) |
| 5 | \(-0.95217824\) | \(-0.95015534\) | \(0.00202290\) | \(0.00002761\) |

The wavelength mismatch decreases on these three jointly scaled cylinders, but does not disappear at these sizes. The cut drift is smaller and nonmonotone; the \(N=3\) physical offset is \(1/3\), not \(1/2\). These points do not determine a power or distinguish a zero limit from a small nonzero limit. Each step is double precision and uses a trial temperature, not an estimate with certified critical-coupling error.

The reduction to \(2^{N^2-1}\) states fixes one bit and uses the global spin-flip symmetry, retaining the even sign for the Perron vector, shear source and Poisson solve, and the odd sign for the magnetic states. In the latter sector the last factor of \(K\) maps a reduced vector \(a_s\) to \(a_s-e^{-2\beta}a_{\bar s}\), where \(\bar s\) complements the retained bits. The exact local [flip identity](../../work/flat-shear-transfer-current.md) gives \(D B D=D K J D\); applying the sparse \(J\) before a single \(K\) avoids one product transfer per bond. The \(N=3,4\) centered and displaced ratios agree with the full-spin direct-bond calculation to within \(10^{-11}\) when run at the same buffers and modes. Odd magnetic propagation is divided by \(0.6\) each step and the identical factor is removed from all compared pairings; the Poisson kernel itself remains the actual transfer. On the Mac, \(N=5\) used 14.44 s elapsed, 87.42 CPU-seconds including system time, and about 1.9 GB peak resident memory. The exponential state count still rules out interpreting this as a route to macroscopic simulation.

```sh
c++ -std=c++17 -O3 scale.cpp -o /tmp/ising-scaled-cut
/tmp/ising-scaled-cut 5 0.22165
```

[Raw scaled data](scale-result.txt).

# Reflected precision excess need not increase along the seam ray

The [all-strength sign](closed-collar-reflected-seam-score.md) controls the reflected excess \(-K_t^{UL}-tB\) from the decoupled endpoint. It does **not** give a sign to its time derivative, even for a fixed nonnegative seam ray between two identical finite ferromagnets. An exact ten-spin certificate finds a negative direction supported entirely on two non-port spins. Neither the bare seam nor any port-local contact subtraction contributes on this test.

## A ray with negative deep derivative

Take identical five-spin slabs indexed by \(0,\ldots,4\). Specify each bond by \(e^{2J}\): the two slabs each have bonds
\[
\begin{array}{c|rrrrrrrrr}
ij&01&02&03&04&12&13&14&24&34\\
1000e^{2J_{ij}}&1885&1313&1184&1979&3658&1197&2213&2626&3403 .
\end{array}
\]
The matched seam couples indices \(0,2,3\), with \(1000e^{2B_i}=2442,2646,2820\), respectively. The seam at time \(t\) has strengths \(tB_i\); take \(t=1\). For the slab vector \(v=(0,-559/200,0,0,1)^{\mathsf T}\) the [exact arithmetic certificate](closed-collar-nonmonotone-certificate.py) gives
\[
 -1.3\times10^{-5}
 < \left.\frac{d}{dt}\,v^{\mathsf T}(-K_t^{UL}-tB)v\right|_{t=1}
 < -4\times10^{-6}.
\]
The law is finite and its covariance strictly positive definite, so the derivative is continuous. In particular the sign is also negative just to the left of the endpoint.

To get the derivative, solve \(G_1 F=(v,0)\) and \(G_1 H=(0,v)\). Then \(v^{\mathsf T}(-K_t^{UL})'v=F^{\mathsf T}G'_t H\) at \(t=1\). Exactly enumerate Gibbs states with integer weights, taking factor \(1000e^{2J}\) for aligned endpoints and \(1000\) otherwise. This yields the two rational inverse images and the rational coefficients
\[
 c_i=\operatorname{Cov}\big((F\cdot\sigma)(H\cdot\sigma),\,s_i z_i\big).
\]
The bare derivative vanishes on \(v\), and the answer is \(\sum_{i\in\{0,2,3\}} B_i c_i\). For each \(2B_i=\log r\), the certificate uses the first 40 terms of \(2\operatorname{atanh}((r-1)/(r+1))\) and a geometric upper bound on the omitted terms. Both endpoints of the displayed negative interval are verified by rational arithmetic.

Thus even on the paired reflected path one cannot replace the connected path response by a positive derivative measure in every signed direction. The original all-strength positivity is compatible with reversals in time. This example is a general ferromagnetic obstruction to a proposed extrapolation of the sign, not a negative derivative theorem for the nearest-neighbor cubic slab.

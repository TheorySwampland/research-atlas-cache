# A positive four-point Wick deficit from angular crossing data

Suppose a reflection-positive candidate scaling limit has a normalized
scalar \(\sigma\) of dimension \(1/2<\delta<1\), a radial Hilbert
space with positive energy, and smooth four-point data at distinct
points. Suppose also that it inherits the ferromagnetic four-point
inequality \(S_4\le W_4\), where \(W_4\) is the Wick sum formed with
its actual two-point function. A stress tensor visible to \(\sigma\)
forces a **positive deficit at one specified configuration**. The same
test can use two finite-radius angular contrasts in place of a stress
tensor assumption.

## Two orientations on concentric spheres

Fix unit vectors \(n,m\), \(u=n\cdot m\), and \(0<r<1\). Set
\[
 F(r,u)=4^{2\delta}S_4(\sqrt r\,n,-\sqrt r\,n,
                        m/\sqrt r,-m/\sqrt r).
\]
The product of the two within-pair two-point functions is one in
these units. Write \(W(r,u)\) for the normalized Wick sum and
\(D(r,u)=W(r,u)-F(r,u)\ge0\). The unit two-point normalization gives
\[
 W(r,u)=1+(4r)^{2\delta}
 \left[(1+r^2-2ru)^{-2\delta}+(1+r^2+2ru)^{-2\delta}\right].        \tag{1}
\]

Radial reflection of the identical antipodal pair gives a positive
spectral expansion with angular kernels \(P_j(u)\), \(P_j(1)=1\)
in three dimensions. In particular
\[
 Q(r,u):=F(r,1)-F(r,u)
 =\sum_{j\ {\rm even}}\int r^\lambda(1-P_j(u))\,d\mu_j(\lambda),
 \qquad d\mu_j\ge0 .                                                  \tag{2}
\]
To see the normalization, reflect the pair at radius \(\sqrt r\)
to \(1/\sqrt r\) and divide out its vacuum amplitude. Dilations then
propagate the pair by \(r^D\). The addition theorem resolves the
rotated inner product within each angular-momentum space. Every
coefficient in (2) is nonnegative and the entire spin-zero sector
drops out. One may first prepare the state at radius strictly below
one and absorb the fixed radial factors into the spectral measure.
The finite-radius expansions converge absolutely.
[Hogervorst and Rychkov, radial coordinates](https://arxiv.org/abs/1303.1111)

Let \(a_T>0\) be the weight of a spin-two state of energy three in
this normalization. Then \(Q(r,u)\ge\frac32(1-u^2)a_T r^3\).
If the CFT has a Ward-normalized local stress tensor with two-point
coefficient \(C_T\) multiplying the inversion tensor on traceless
symmetric tensors, its contribution alone is
\[
 a_T=2^6\,\frac{2}{3}\frac{C_{\sigma\sigma T}^2}{C_T}
     =\frac{6\delta^2}{\pi^2 C_T},\qquad
 C_{\sigma\sigma T}=-\frac{3\delta}{8\pi}.
\]
The factor \(2^6\) comes from the separation of each antipodal pair,
and \(n_{\langle i}n_{j\rangle}m_{\langle i}m_{j\rangle}
=(2/3)P_2(u)\). This assumption on the stress tensor is additional
to scalar Möbius covariance.
[Ward normalization](https://archive.ymsc.tsinghua.edu.cn/pacm_download/660/12506-changcm15.pdf#page=35)

## One geometry with positive weights

Put \(p=2\delta\). For \(0\le v\le1\) write
\(H(v)=(1+r^2-2rv)^{-p}+(1+r^2+2rv)^{-p}\). Then \(H'(0)=0\) and
\(H''(v)\le2p(p+1)(2r)^2(1-r)^{-2p-4}\).
Integrating twice and using (1) gives
\[
 0\le Q_W(r,u):=W(r,1)-W(r,u)
 \le (1-u^2)\,C_\delta(r)\,r^{2\delta+2},\qquad
 C_\delta(r)=4^{2\delta+1}(2\delta)(2\delta+1)(1-r)^{-4\delta-4}.
\]
Combine the inequalities with \(D(r,1)\ge0\):
\[
 \boxed{D(r,u)\ \ge\
 (1-u^2) r^3\left[\tfrac32a_T-C_\delta(r)r^{2\delta-1}\right].}       \tag{3}
\]
For instance fix \(r_0=1/4\) and take
\(r=\min\{r_0,[3a_T/(4 C_\delta(r_0))]^{1/(2\delta-1)}\}\).
At the perpendicular orientation \(u=0\) the normalized deficit is
at least \(3a_T r^3/4\). All four points have fixed positive mutual
separations. Smoothness gives four disjoint balls around them on
whose product the unnormalized deficit remains at least half its
strict lower bound at the centers.

Choose a nonnegative compactly supported smooth unit-integral
function in each ball. Their mixed fourth cumulant is strictly
negative. If all mixed moments of nonnegative test functions inherit
Lebowitz's sign, the sum \(f\) of the four functions has fourth
cumulant at most 24 times this negative mixed cumulant. Even without
that stronger sign assumption on overlapping tests, polarization
yields a nonzero fourth cumulant for some nonempty subset sum of
the four functions. Thus (3) supplies a single real Schwartz test
as in problem 0013. Convergence of the second and fourth smeared
moments along a lattice subsequence transfers the strict deficit at
these same fixed windows; the limiting normalized Wick sum there is
positive and finite. The radius above can be very small when
\(\delta\) approaches \(1/2\).

At \(u=0\), (3) also holds with \((3/2)a_T r^3\) replaced by
\((5/8)\mu_* r^{\lambda_*}\) before subtracting \(Q_W(r,0)\),
if \(\mu_*\) is the total nonzero even-spin weight with energy at
most \(\lambda_*\). Indeed \(P_{2k}(0)=(-1)^k\binom{2k}{k}/4^k\)
and the largest value for \(k\ge1\) is \(P_4(0)=3/8\).
Every such band with \(\lambda_*<2\delta+2\) and \(\mu_*>0\)
forces a fixed-window deficit.

## Finite-radius substitute for an isolated state

At \(u=0\), let \(0<r_1<r_2<1\). By (2), \(\log Q(r,0)\) is convex
in \(\log r\) wherever \(Q>0\), by Hölder's inequality. The slope
\[
 \lambda_{\rm eff}=\frac{\log[Q(r_2,0)/Q(r_1,0)]}{\log(r_2/r_1)}
\]
therefore gives \(Q(r,0)\ge Q(r_1,0)(r/r_1)^{\lambda_{\rm eff}}\)
for \(0<r\le r_1\). If \(\lambda_{\rm eff}<2\delta+2\), this yields
a fixed perpendicular Wick gap by the previous estimate. No assignment
of spin-two mass to a particular primary is required for this test.

There is a version that needs no extrapolation to smaller \(r\).
Let \(b=(r_1/r_2)^{2\delta+2}\). The exactly Gaussian angular contrast
has \(Q_W(r_1,0)\le b Q_W(r_2,0)\). In fact its convergent power
series is \((4r)^{2\delta}\) times
\(2\sum_{k\ge1}r^{2k}[C_{2k}^{(2\delta)}(1)-C_{2k}^{(2\delta)}(0)]\),
whose coefficients are nonnegative by the Gegenbauer bound at one.
Hence, with \(\Delta_Q=Q(r_1,0)-b Q(r_2,0)\),
\[
 \boxed{D(r_1,0)+bD(r_2,1)\ge\Delta_Q .}                              \tag{4}
\]
If the measured slope is smaller than \(2\delta+2\), the right-hand
side is positive. One of these two ball configurations then has a
deficit at least \(\Delta_Q/(1+b)\). For the ordinary free scalar,
\(Q_W(r,0)=32r^3/[(1+r^2)(1-r^2)^2]\); it obeys the Gaussian
inequality strictly and (4) gives no positive lower bound.

An exact lattice form uses \(\pm ne_1\) and either \(\pm Re_1\)
or \(\pm Re_2\), \(R>n>0\). For each geometry normalize by the
common within-pair product, which is positive and independent of
orientation by cubic symmetry. Compute \(Q_W\) with the *actual*
lattice two-point function \(G\). Its numerator is
\(G((R-n)e_1)^2+G((R+n)e_1)^2-2G(Re_2+ne_1)^2\).
At any two tested geometries and for any \(b\ge0\), the left side of
(4) is at least
\[
 Q_1-bQ_2-(Q_{W,1}-bQ_{W,2}).
\]
This finite identity uses only the two Lebowitz signs and the Wick
definition. A uniform positive lower bound for its right side on
infinitely many critical lattice scales would require a new estimate.
Neither a positive \(a_T\) for the lattice limit nor a subthreshold
lattice slope has been derived here.

The [verifier](../script/verify_angular_wick_gap.py) checks the free
kernel, Ward normalization benchmark, coefficient signs, and
finite-radius estimates. [Results](../output/angular-wick-gap-verification.json)

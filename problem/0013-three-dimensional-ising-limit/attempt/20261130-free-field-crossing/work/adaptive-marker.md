# Rank density with a vanishing central error

Take the positive crossed cut \(Z\succeq0\) and the freely reweighted multiplication cut \(C_h^\dagger W C_h\) of [the shifted-shell theorem](shifted-rank.md). Write
\[
 H=C_h^\dagger W C_h-\Gamma Z-I,\qquad \|H\|_{\rm op}\le\eta .
\]
For the three-dimensional free scalar and comparable \(h,E\to\infty\),
\[
 \boxed{\eta\longrightarrow0\quad\Longrightarrow\quad
   \frac{\operatorname{rank}Z}{d(h)D(E)}\longrightarrow1.}                    \tag{1}
\]
On balanced shells a fixed error allowance \(0\le\eta<1\) gives
\[
 \boxed{\liminf_{L\to\infty}\frac{\operatorname{rank}Z}{d(L)D(L)}
            \ \ge\ (1-\eta^2)\frac{16}{729}.}                              \tag{2}
\]
Both conclusions hold uniformly in the output weight. The proof chooses the two marked modes at an energy comparable to the inverse canonical temperature and bounds their occupations before inserting the two raising operators.

## A local coefficient ratio

Use doubled energy units. Let \(a_N=d(N/2)\) and \(A_N=\sum_{j\le N}a_j\). Their generating functions are respectively
\[
 F(z)=\prod_{n\ {\rm odd}}(1-z^n)^{-n},\qquad F(z)/(1-z).
\]
For either sequence \(f\), uniformly for integer \(0\le s\le C N^{1/3}\) with fixed \(C\),
\[
 \frac{f_{N-s}}{f_N}=\exp[-(\zeta(3)/N)^{1/3}s]\,(1+o(1)).                \tag{3}
\]

Here is a derivation including the lattice estimate. Denote the generating function by \(G\), let \(t>0\), and give the integer \(k\) probability \(f_k e^{-tk}/G(e^{-t})\). Its mean \(\mu_t\), variance \(\sigma_t^2\), and a bound on the third derivative of \(\log G(e^{-t+i\theta})\) are
\[
 \mu_t\sim\zeta(3)t^{-3},\qquad \sigma_t^2\sim3\zeta(3)t^{-4},\qquad
 \sup_\theta|\partial_\theta^3\log G(e^{-t+i\theta})|=O(t^{-5}).             \tag{4}
\]
Use the logarithm given by its absolutely convergent power series. For \(F\) the first two cumulants are
\(\sum_{r\ge1}\sum_{n\ {\rm odd}} n^2e^{-rnt}\) and
\(\sum_{r\ge1}r\sum_{n\ {\rm odd}}n^3e^{-rnt}\).
The Riemann sums \(u^{k+1}\sum_{n\ {\rm odd}} n^k e^{-nu}\) are bounded on \(u>0\) and tend to \(k!/2\) at zero. The \(r\)-sums after rescaling are dominated by a constant times \(\sum r^{-3}\). The third derivative is bounded by \(\sum_{r\ge1}r^2\sum_{n\ {\rm odd}}n^4 e^{-rnt}=O(t^{-5})\), where \(r\) runs over all positive integers. The extra single geometric variable from \(1/(1-z)\) contributes only \(O(t^{-1}),O(t^{-2}),O(t^{-3})\) at these three orders.

For the characteristic function \(\phi_t\), the \(r=1\) contribution to the real part of the logarithm gives
\[
 |\phi_t(\theta)|\le\exp[-S(t)+\Re S(t-i\theta)],\qquad
 S(z)=\sum_{n\ {\rm odd}} n e^{-nz}=\frac{\cosh z}{2\sinh^2z}.              \tag{5}
\]
Every omitted contribution has nonpositive real part after normalization. For fixed sufficiently small \(\delta>0\) and \(|\theta|\le\delta t\) the gap in (5) is at least \(c\theta^2 t^{-4}\), by summing odd \(1/t\le n\le2/t\) and using \(1-\cos n\theta\ge c(n\theta)^2\).

For \(\delta t\le|\theta|\le\pi\) the gap is at least \(c_\delta t^{-2}\) for small \(t\). Indeed \(S(t)\sim(2t^2)^{-1}\). In (5), the normalized ratio \(S(t-i\theta)/S(t)\) tends to zero whenever the distance of \(\theta\) from \(\pi\mathbb Z\), divided by \(t\), tends to infinity. This follows from \(|\sinh(t-i\theta)|^2=\sinh^2t+\sin^2\theta\). For the remaining subsequences near zero the ratio tends to \((1-iu)^{-2}\), where \(u=\lim\theta/t\) satisfies \(|u|\ge\delta\). Its real part is strictly below one. Near \(\pm\pi\) the ratio tends to \(-(1-iu)^{-2}\) for the corresponding scaled displacement. Its real part is at most \(1/8\). Compactness of the bounded scaled displacements, together with the limit for unbounded displacements, proves the uniform gap.

Choose \(t=t_N\) by \(\mu_t=N\); strict decrease and (4) give existence for \(N>0\) and \(t_N\sim(\zeta(3)/N)^{1/3}\). Fourier inversion uses the factor \(e^{-i(N-s)\theta}\). At \(\theta=x/\sigma_t\) the centered characteristic function tends to \(e^{-x^2/2}\) for bounded \(x\) by (4), since \(t^{-5}\sigma_t^{-3}=O(t)\). The factor \(e^{isx/\sigma_t}\) tends uniformly to one when \(s=O(1/t)\). Inside \(|\theta|\le\delta t\), (5) supplies an integrable \(e^{-c'x^2}\) majorant. The remaining integral is \(O(e^{-c_\delta/t^2})\). Thus the probability at \(N-s\) is \((1+o(1))/(\sqrt{2\pi}\sigma_t)\) uniformly in the stated range. Taking its ratio to the probability at \(N\), then undoing the exponential weight, proves (3).

## A bounded-occupation product test

Put \(N=2h\), \(S=\lfloor2E\rfloor\). Select any odd \(q\ge3\) and two distinct modes at doubled energy \(q\), whose multiplicity is \(q\). In the shifted domain \(U_{(N-q)/2}\otimes W_{(S-q)/2}\), restrict each of these two mode occupations on each leg to at most a fixed integer \(k\ge0\). Write \(P\) for this real, diagonal product projection and \(M_k=\operatorname{rank}P\).

The capped domain uses the same maps \(V_{st}P\) and \(J P\) as [the unrestricted test](shifted-rank.md). The rectangular partial transpose commutes with these product compressions. In particular the geometric term after taking the transpose is the compression \(P\Gamma(J^\dagger J)P\succeq P\). Each raising operator on its source cap has norm at most \(\sqrt{k+1}\), hence \(\|JP\|_{\rm op}^2\le2(k+1)^2\). The Frobenius proof on the kernel of \(P V_{ii}^\dagger ZV_{jj} P\) gives
\[
 \operatorname{rank}Z\ge M_k\,[1-4\eta^2(k+1)^4]_+.                        \tag{6}
\]
For \(k=0\), the two maps \(V_{ij}P,V_{ji}P\) are isometries with mutually orthogonal ranges. Thus \(\|JP\|_{\rm op}=1\), and the sharper factor is \(1-\eta^2\) for \(0\le\eta<1\).

The external dimension of the capped domain is exactly
\[
 a_{N-q}-2a_{N-(k+2)q}+a_{N-(2k+3)q},                                    \tag{7}
\]
with negative indices interpreted as zero. Removing \(k+1\) quanta in either marked mode proves the formula by inclusion-exclusion. The physical dimension is the same expression with \(a,N\) replaced by \(A,S\).

Choose \(q\) odd and closest to \(c(N/\zeta(3))^{1/3}\), for fixed \(c>0\). Along any subsequence with \(N/S\to\rho\in(0,\infty)\), put \(x=e^{-c}\), \(y=e^{-c\rho^{1/3}}\). Applying (3) to (7) gives the exact limiting fraction
\[
 \frac{M_k}{a_N A_S}\longrightarrow xy(1-x^{k+1})^2(1-y^{k+1})^2.          \tag{8}
\]
For \(\eta\to0\), first fix \(c,k\) and let the energies grow. Equation (6) then keeps the full right side of (8). Taking \(k\to\infty\) afterwards gives \(xy\); taking \(c\downarrow0\) gives one. Every sequence of comparable \(N,S\) has convergent ratio subsequences in a compact subset of \((0,\infty)\), which proves (1).

At a fixed error bound \(0\le\eta<1\), take \(k=0\). For balanced shells \(y=x\), and \(x(1-x)^2\) attains \(4/27\) at \(x=1/3\). This proves (2). For a fixed ratio limit \(\rho\), every \(c>0\) gives the positive lower fraction \((1-\eta^2)xy(1-x)^2(1-y)^2\). With \(\rho\) in a compact positive interval the bound stays uniform. These are lower bounds; the optimal fraction at a fixed nonzero error remains open.

For balanced shells the same estimate quantifies the approach to unit density as a fixed error allowance decreases. Let \(\lambda=\log(1/\eta)\), choose \(k+1=\lceil(\lambda/\eta^2)^{1/5}\rceil\) and \(c=\lambda/(k+1)\). Then \(x^{k+1}=\eta\). For sufficiently small \(\eta>0\), (6) and (8) bound the asymptotic missing fraction by
\[
  (1-e^{-2c})+[1-(1-\eta)^4]+4\eta^2(k+1)^4
  \ \le\ 2c+4\eta+4\eta^2(k+1)^4
  =O\!\left(\eta^{2/5}[\log(1/\eta)]^{4/5}\right).
\]
The energy limit is taken first for each fixed error allowance. This gives a modulus for the lower bound; sharpness of the power is open.

The [diagnostic](../script/verify_adaptive_marker.py) computes the exact Fock and cap counts independently by Euler recurrence and by a truncated product, and records finite values of (7) and the coefficient ratios in its [output](../output/adaptive-marker-verification.json).

# The entire unphased scalar pole has zero quadratic coefficient entropy

Date: 2026-10-28. Thirteenth continuation. This result concerns the actual, fully assembled SU(N) index. It removes the **whole** principal part at x=1, including normal depths proportional to N. The submacroscopic-effective-rank condition in the preceding cyclotomic theorem is not needed at this particular root. No numerical pressure bound or conjectural saddle is used.

## Setting and statement

Use x=x_1, (u,v,p)=(x_2,x_3,p), q=xuv/p, and
\[
 f=x+g,\qquad g=(1-x)h,\qquad
 h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]
The original transverse grading is H=b+c+d for u^b v^c p^d. All Adams operations act on the original variables, including q=xuv/p. Set
\[
 D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
 P_N(x,u,v,p)=D_N(x)\mathcal I_{SU(N)}(x,u,v,p).
\]
The inherited finite-head theorem makes every transverse coefficient of P_N an ordinary scalar polynomial. Thus, coefficientwise in H, the original index is rational in x and its principal part at x=1 is unambiguously defined. Write
\[
 D_N(1-z)=z^{N-1}A_N(z),\qquad A_N(0)=N!,
\]
\[
 B_{N,j}=[z^j]\{P_N(1-z)A_N(z)^{-1}\},\qquad
 \mathcal U_N(x,u,v,p)=\sum_{j=0}^{N-2}
       B_{N,j}(u,v,p)(1-x)^{-(N-1-j)}.                 \tag{1}
\]
Here U_N is the complete scalar principal part, not one residue diagram or just its leading layer.

For A,K nonnegative integers define the original coefficient-prefix norm
\[
 \|F\|_{A,K}=\sum_{0\le a\le A,\ 0\le b+c+d\le K}
              |[x^a u^b v^c p^d]F|.                 \tag{2}
\]
The transverse exponents satisfy b,c,b+d,c+d>=0; consequently each indicated transverse prefix is finite. Individual principal parts need not satisfy the additional constraint a+d>=0, which is not required for (2).

**Theorem.** Uniformly for N>=2 and A,K>=0,
\[
 \log(1+\|\mathcal U_N\|_{A,K})
 =O\!\left(N\log[(N+1)(A+2)(K+2)]\right).          \tag{3}
\]
The implied constant is absolute. In particular, for A_N,K_N=O(N^2),
\[
 N^{-2}\log(1+\|\mathcal U_N\|_{A_N,K_N})\longrightarrow0.
                                                               \tag{4}
\]
Subtracting U_N leaves both original local-window rates unchanged, through every integer rank and with the original subsequent shrinking-window limit.

The argument is not an estimate of the whole index near every scalar phase. It specifically exploits positivity of the **pure scalar reference measure** on 0<x<1. The full physical index remains signed.

## Independent mode bookkeeping and its polynomiality

Temporarily replace the physical h_m by independent commuting variables y_m of transverse cost m. Define
\[
 \mathcal P_N(x;y)=(x;x)_N\int_{U(N)}
 \exp\!\left(\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right)
 \exp\!\left(\sum_{m\ge1}\frac{(1-x^m)y_m}{m}
          (|\operatorname{Tr}U^m|^2-1)\right)dU
 =\sum_\nu T_{N,\nu}(x)y^\nu .                    \tag{5}
\]
This is a formal mode expansion on the strict scalar disk. Substituting y_m=h(x^m,u^m,v^m,p^m) returns exactly P_N. The minus one in (5) is the original, single SU subtraction for g; no additional trace singlet is removed.

Let
\[
 r=|\nu|=\sum_m\nu_m,\quad D(\nu)=\sum_m m\nu_m,
 \quad z_\nu=\prod_m m^{\nu_m}\nu_m!.
\]
The finite-head commutator identity used in batch twelve gives, in this independent-mode bookkeeping,
\[
 T_{N,\nu}(x)=\sum_{\kappa\le\nu}
 \frac{(-1)^{|\nu-\kappa|}}{z_\kappa z_{\nu-\kappa}}
 \prod_m(1-x^m)^{\nu_m-\kappa_m}
 \langle C_\kappa\rangle_{N,x}.                   \tag{6}
\]
The normalized canonical trace of the already formed infinite-shift commutator C_kappa is a polynomial of degree at most N D(kappa), by the upstream finite-head trace formula. Therefore
\[
 T_{N,\nu}\in\mathbb C[x],\qquad
 \deg T_{N,\nu}\le N D(\nu).                     \tag{7}
\]
Formula (6) follows equally by first expanding the singlet exponential in (5), then applying the scalar thermal commutator identity to each remaining trace insertion. No positivity of a physical h_m is assumed. The physical substitution is restored below; the y_m are only bookkeeping.

## Exact source-count vanishing at x=1

For real 0<x<1, the pure scalar Cauchy identity is
\[
 \int_{U(N)}\exp\!\left(\sum_{m\ge1}\frac{x^m}{m}
                 |\operatorname{Tr}U^m|^2\right)dU
 =\frac1{(x;x)_N}.
\]
Thus the first exponential times (x;x)_N defines a positive probability measure mu_{N,x}. Extracting the coefficient in (5) gives
\[
 T_{N,\nu}(x)=\frac{\prod_m(1-x^m)^{\nu_m}}{z_\nu}
 \mathbb E_{\mu_{N,x}}
    \prod_m(|\operatorname{Tr}U^m|^2-1)^{\nu_m}.   \tag{8}
\]
For N>=2, the absolute value of each adjoint character is at most N^2. Also
\[
 0\le\frac{1-x^m}{m(1-x)}\le1.
\]
Consequently
\[
 |T_{N,\nu}(x)|\le
       \frac{N^{2r}}{\prod_m\nu_m!}(1-x)^r
       \quad(0<x<1).                             \tag{9}
\]
Since T is a polynomial, its one-sided decay at x=1 proves exact divisibility:
\[
 T_{N,\nu}(x)=(1-x)^r Q_{N,\nu}(x),\qquad
 Q_{N,\nu}\in\mathbb C[x],\qquad
 \max_{0\le x\le1}|Q_{N,\nu}(x)|
       \le\frac{N^{2r}}{\prod_m\nu_m!}.           \tag{10}
\]
In particular a normal jet of depth s receives at most s **insertions**, even though their total transverse cost D(nu) can be arbitrarily large before a charge cutoff is imposed. This is the additional restriction absent from the earlier effective-rank estimate.

## All-depth normal-jet control

For a transverse prefix use the norm
\[
 \|F\|_{t;K}=\sum_{0\le H\le K}|[u^b v^c p^d]F|t^H,
 \qquad 0<t<1.
\]
It is the coefficient l1 norm on the finite-dimensional truncated graded algebra. Every coefficient of h_nu with H<=K is a polynomial in x of degree at most K. This follows directly from the original source: a monomial of h has scalar degree between zero and its positive transverse cost, and the property is preserved by Adams operations and multiplication.

For real x in [0,1], the source's coefficient norm is bounded by
\[
 \|h_m(x)\|_t\le\bar h(t^m),\qquad
 \bar h(s)=\frac{4s+2s^2}{(1-s)^2}.
                                                               \tag{11}
\]
This includes the dependent q term; it does not treat q as a free fifth variable. With t=e^{-beta},
\[
 \bar h(t^m)\le\frac{6}{m^2\beta^2},\qquad
 \sum_{m\ge1}\bar h(t^m)<\frac{12}{\beta^2}.      \tag{12}
\]
Indeed e^{-y}/(1-e^{-y})^2<=y^{-2}, and sum m^{-2}<2.

For a polynomial of degree d on [0,1], Markov's inequality and iteration give
\[
 \|F^{(j)}\|_{[0,1]}\le(2d^2)^j\|F\|_{[0,1]}.
                                                               \tag{13}
\]
The same statement holds for a polynomial with values in the finite coefficient-norm space: apply the scalar inequality to each norming linear functional. Thus it does not incur a factor for the number of transverse coefficients. Division by j! gives the corresponding Taylor-coefficient bound.

For a particular nu with D(nu)<=K, the polynomial
\[
 Q_{N,\nu}(x)[h_\nu(x)]_{H\le K}
\]
has degree at most (N+1)K. Its uniform coefficient norm on [0,1] is at most
\[
 \frac{N^{2r}}{\prod_m\nu_m!}
        \prod_m\bar h(t^m)^{\nu_m}.              \tag{14}
\]
By (10), only r<=j can enter [z^j]P_N(1-z). Sum (13)--(14) over all such nu. The multinomial identity supplies
\[
 \sum_{|\nu|=r,D(\nu)\le K}
  \frac{N^{2r}}{\prod_m\nu_m!}
  \prod_m\bar h(t^m)^{\nu_m}
 \le\frac{(N^2\sum_m\bar h(t^m))^r}{r!}.         \tag{15}
\]
There is no need to estimate separately a large collection of source diagrams.

Choose beta=1/(K+1). Removing the transverse weight costs at most t^{-K}<e. Since N>=2,
\[
 N^2\sum_m\bar h(t^m)+2((N+1)K)^2
       <20N^2(K+1)^2=:M_{N,K}.
\]
Equations (13)--(15), with the binomial sum of the two exponential series, prove for every j>=0
\[
 \boxed{\ \|[z^j]P_N(1-z)\|_{H\le K}
                \le e\,\frac{M_{N,K}^{\,j}}{j!}.\ }          \tag{16}
\]
All sums at a fixed transverse cutoff are finite. This proof neither truncates an actually contributing mode nor assumes a rank-uniform analytic radius for the original singular index. Markov's inequality is applied only to the exact scalar polynomials after normalization.

## Restoring every polar layer of the SU denominator

On |z|<=1/(16N), for 2<=j<=N,
\[
 \frac{1-(1-z)^j}{z}=\sum_{a=0}^{j-1}(1-z)^a,
 \qquad
 \left|\frac{1-(1-z)^j}{z}\right|\ge j/2.
\]
For example, subtract j and bound each |(1-z)^a-1| by 2a|z|; the resulting relative error is below 1/8. It follows that
\[
 \sup_{|z|\le1/(16N)}|A_N(z)^{-1}|
       \le2^{N-1}/N!\le1.
\]
Cauchy's estimate, used for this finite elementary denominator only, gives
\[
 \sum_{j=0}^s|[z^j]A_N^{-1}|
       \le(s+1)(16N)^s.                          \tag{17}
\]
For 1<=p<=N,
\[
 \sum_{a=0}^A[x^a](1-x)^{-p}
       =\binom{A+p}{p}\le\binom{A+N}{N}.         \tag{18}
\]
Use (16)--(18) in (1), with s=N-2. An explicit version of (3) is
\[
 \boxed{\ \|\mathcal U_N\|_{A,K}\le
 e\,(N-1)(16N)^{N-2}\binom{A+N}{N}
       \sum_{j=0}^{N-2}\frac{[20N^2(K+1)^2]^j}{j!}.\ }       \tag{19}
\]
Taking logarithms proves (3) and (4). The constants are bookkeeping for a vanishing-rate theorem, not optimized numerical bounds. The leading layer remains exactly 1/[N!(1-x)^{N-1}], in agreement with batch twelve.

## Entropy invariance and interpretation

On each fixed intensive four-charge window, take A,K=O(N^2) containing the window. If c_N is the original array and r_N is the array of I_SU(N)-U_N, the total window error is exp[o(N^2)] by (19). For the two added-one absolute window sums X_N,Y_N,
\[
 |X_N-Y_N|\le E_N,\quad X_N,Y_N\ge1,
 \qquad |\log X_N-\log Y_N|\le\log(1+E_N)=o(N^2).
\]
Both all-rank lower and upper limits, and then their shrinking-window limits, coincide. No prior existence or positivity of an entropy limit is needed.

Thus not even the deepest principal layers of the unphased scalar pole can produce a positive quadratic coefficient entropy. This goes beyond the earlier shallow-pole theorem, whose effective rank is N-2 at the last x=1 layer. It does not remove the principal parts at other roots of unity, the regular polynomial part, or their mutual signed cancellation. The original gravitational comparison is not settled.

The companion entropy note also shows that this removal is harmless for the positive part of the **actual scalar-Gaussian norm pressure**, not merely for local windows.

## Provenance

The pure-scalar integral and the polynomial trace of C_nu are inherited from the pinned upstream finite-head construction. Markov's classical polynomial derivative inequality is an established tool; see Kalmykov--Nagy--Totik, *Bernstein- and Markov-type inequalities*, arXiv:2104.02348. The new deductions here are the insertion-count vanishing and its use to remove the whole physical x=1 principal part at quadratic charge, with the original source, SU factor and limiting order intact. No independent numerical or external review is claimed.

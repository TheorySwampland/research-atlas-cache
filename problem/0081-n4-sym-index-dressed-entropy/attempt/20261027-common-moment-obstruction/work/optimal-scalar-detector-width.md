# Sharp scalar-width obstruction for an exact pole-free detector

Date: 2026-10-28. Fifteenth continuation. The next-step suggestion in batch fourteen was to seek a pole-clearing coefficient detector whose scalar shift width is o(N^2). This note proves that **no finite Laurent-polynomial multiplier with that property exists for the complete entropy-equivalent residual obtained by the currently justified removals**. The result is specific to exact multiplication-based pole removal. It is not a prohibition on all local lower-bound methods.

The proof uses the actual nonvanishing of every nontrivial scalar-pole layer established in [two-scalar-pole-persistence.md](two-scalar-pole-persistence.md). It does not infer minimality from an unreduced denominator.

## The strongest simultaneous effective-rank removal

Use I_N, B_ell, D_m and R_{N,J} from the companion note. Choose integers
\[
 0\le J\le r\le N-2,\qquad M=N-J,\qquad L=N-r-1\ge1.
 \tag{1}
\]
The letter r in this note is a **cutoff on effective rank**, not a remainder modulo a root order. Define
\[
 E_m(x)=\prod_{a=2}^{m}(1+x+\cdots+x^{a-1}),\qquad E_1=1.
\]
For every primitive kth root zeta with 2<=k<=M let
\[
 d_k=\lfloor M/k\rfloor,\qquad
 t_k=d_k-\lfloor L/k\rfloor\ge0.
 \tag{2}
\]
Write C_{zeta,j} for the complete coefficient of (1-x/zeta)^{-(d_k-j)} in R_{N,J}. Let
\[
 S_{N,J,r}=(1-\operatorname{PP}_1)R_{N,J}
 -\sum_{k=2}^{M}\sum_{\operatorname{ord}\zeta=k}
       \sum_{j=0}^{t_k-1}
 C_{\zeta,j}(1-x/\zeta)^{-(d_k-j)}.
 \tag{3}
\]
The empty inner sum is zero. This removes the entire x=1 principal part, the low Newton kernels ell<J, and **all** remaining nontrivial-root layers of effective rank at most r. Indeed the effective rank of the layer j is
\[
 m=N-k(d_k-j)=J+(M\bmod k)+kj,
\]
and m<=r is equivalent to j<t_k. Equation (3) is a finite, exact subtraction at every transverse coefficient. The regular polynomial part is not discarded.

**Theorem 1 (exact denominator).** The minimal scalar denominator of S_{N,J,r}, coefficientwise for the full transverse formal series, is exactly
\[
 \boxed{E_L(x),\qquad L=N-r-1.}
 \tag{4}
\]
In particular E_L S_{N,J,r} is a scalar polynomial at each transverse coefficient, and no proper scalar divisor of E_L suffices for the entire array.

**Proof.** Every polar layer of R_{N,J} at a nontrivial root is nonzero by the companion theorem. After t_k of its top layers are subtracted, its order is exactly d_k-t_k=floor(L/k). Contributions at other scalar roots and PP_1 are analytic there. If k>L the entire pole is removed. Finally,
\[
 E_L(x)=\prod_{k=2}^{L}\Phi_k(x)^{\lfloor L/k\rfloor},
 \qquad \deg E_L=\frac{L(L-1)}2,
 \tag{5}
\]
by factoring each (1-x^a)/(1-x). These are precisely the remaining root orders and multiplicities. This proves minimality, including the absence of any further accidental cancellation.

The removed nontrivial-root multiplicity has the exact count
\[
 \sum_{k=2}^{M}\varphi(k)t_k
 =\sum_{m=J}^{r}(N-m-1)
 =\frac{M(M-1)-L(L-1)}2.
 \tag{6}
\]
For a direct interpretation, a layer of effective rank m has k dividing N-m; summing the number phi(k) of primitive roots over k>=2 gives N-m-1. Equation (6) uses the elementary identity sum_{k|a} phi(k)=a. Thus removing every low-effective-rank layer changes the total denominator degree by O(N(r+1)), not by a quadratic amount when r=o(N).

## The combined removal remains entropy-invariant

The previous entropy results apply not only to the separate pieces but to (3).

**Theorem 2.** Suppose r_N=o(N) and 0<=J_N<=r_N. Then replacing the exact signed coefficients of I_N by those of S_{N,J_N,r_N} leaves both original local-window rates s_- and s_+ unchanged at every fixed interior target. It also preserves the upper and lower **positive-part** scalar-Gaussian pressures, locally uniformly on compact positive-strength and strict-transverse-radius parameter sets.

Here is the required overlap control, so that this is not an assumption that several entropy-invariant projections can simply be composed.

Use the earlier prefix norm ||F||_{A,K}, which sums absolute original coefficients over scalar degrees 0<=a<=A and transverse cost 0<=H<=K. Set R=max(2,r). The proofs of the scalar-resummed estimate and Newton-kernel estimate give
\[
 \max_{\ell<J}\|[B_\ell]_{H\le K}\|_1
 \le\exp\{C R\log[(R+2)(K+2)]
                    +C R^{2/3}(K+1)^{2/3}\},
 \tag{7}
\]
with an absolute enlargement of C. Every such polynomial prefix has scalar degree at most (R+2)K.

We need the same subquadratic bound after projecting a low Newton term B_ell/D_{N-ell} to scalar principal parts at arbitrary roots, rather than only at 1. At a primitive kth root use z=1-x/zeta and the normal disk |z|<=1/(16Nk). As in the twelfth continuation, after its vanishing powers of z are extracted, the reciprocal denominator is bounded there by k^N, and its first N Taylor coefficients have summed modulus at most
\[
 (N+1)k^N(16Nk)^N.
\]
The numerator's first N Taylor coefficients have norm at most
\[
 (N+1)[1+(R+2)K]^N\|[B_\ell]_{H\le K}\|_1.
\]
This polynomial-jet bound is essential: taking a supremum of the full high-degree polynomial on the normal circle would unnecessarily lose a quadratic exponent. Expanding each resulting principal factor at x=0 costs at most binom(A+N,N). There are at most N(N+1)/2 scalar roots and at most N low Newton terms. Therefore any selected collection of their completed principal layers obeys
\[
 \log(1+\|\text{projected low Newton array}\|_{A,K})
 \le C R^{2/3}(K+1)^{2/3}
       +C N\log[(N+1)(A+2)(K+2)].
 \tag{8}
\]
This also includes the unit-root overlap.

For the pieces selected from I_N itself, a layer with x-pole power p has original effective rank N-kp. Every layer selected in (3) has this rank at most r. The twelfth-continuation bound therefore applies to their coefficient norms. It was obtained by bounding the sum of the individual Laurent-layer norms, so it also bounds any selected subcollection. The entire unit-pole part of I_N has the thirteenth-continuation bound exp[O(N log N)] on quadratic prefixes.

To check the decomposition explicitly, put E=I_N-R_{N,J}. Then
\[
 I_N-S_{N,J,r}=E+\operatorname{PP}_1 I_N
 -\operatorname{PP}_1 E+\mathcal A I_N-\mathcal A E,
 \tag{9}
\]
where A extracts just the nontrivial-root powers prescribed in (3). Relative to I_N, these powers form a subcollection of its shallow layers of effective rank at most r; its higher pole powers absent in R_{N,J} are not included. The two overlap terms in (9) are controlled by (8).

Combining these estimates proves the uniform prefix bound
\[
 \boxed{\quad
 \log(1+\|I_N-S_{N,J,r}\|_{A,K})
 \le C\{N\log[(N+1)(A+2)(K+2)]
             +(r+2)^{2/3}(K+1)^{2/3}\}.
 \quad}
 \tag{10}
\]
For A,K=O(N^2) and r=o(N), its right side is o(N^2). The two-sided triangle inequality for the added-one absolute window sums proves invariance of both rates, with all integer ranks taken before the window is shrunk.

For completeness, (10) also controls the full Gaussian norm, not just compact charge windows. For a supported array f write
\[
 \|f\|_{N;\tau,u,\lambda}^2
 =\sum_{a,b,c,d}|f(a,b,c,d)|^2
 e^{-2\lambda\cdot(b,c,d)-2\tau(a-N^2u)^2/N^2}.
\]
On a compact set mathfrak K with tau>0 and lambda in K_perp, the transverse cone gives lambda dot(b,c,d)>=kappa(b+c+d) with a uniform kappa>0. Applying (10) shellwise bounds the weighted l1 sum, hence the displayed l2 norm, by scalar and transverse sums of the form
\[
 e^{C N\log(N+1)}
 \sum_{a\ge0}(a+2)^{CN}e^{-\tau(a-N^2u)^2/N^2}
 \sum_{h\ge0}(h+2)^{CN}
       e^{C(r+2)^{2/3}(h+1)^{2/3}-\kappa h}.
\]
The Gaussian sum has logarithm O_K(N log(N+1)), uniformly for u in a compact interval. Young's inequality absorbs the transverse power term into kappa*h/3+C_K(r+2)^2; maximizing CN log(h+2)-kappa*h/3 costs O_K(N log(N+1)). Thus
\[
 \boxed{\quad
 \log(1+\|I_N-S_{N,J,r}\|_{N;\tau,u,\lambda})
 \le C_{\mathfrak K}\{N\log(N+1)+(r+2)^2\}.
 \quad}
 \tag{11}
\]
The logarithmic triangle inequality proves the claimed equality of positive-part norm pressures. As before, possibly negative raw pressures are not claimed invariant. At the strictly positive target of the Gaussian coefficient criterion, this is the required notion of invariance.

## No short exact multiplicative detector exists

A finite Laurent insertion W_N(x,u,v,p) has scalar width
\[
 w_x(W_N)=\max\{a:[x^a u^b v^c p^d]W_N\ne0\}
          -\min\{a:[x^a u^b v^c p^d]W_N\ne0\}.
\]
Its coefficients and its transverse shifts may depend on N. Say it clears the scalar poles of an array if its product with that array is a scalar Laurent polynomial at every transverse coefficient. This is a universal coefficientwise condition on the full array, not a condition on a few preselected charges.

**Theorem 3 (sharp width).** For any nonzero finite Laurent insertion clearing all scalar poles of S_{N,J,r},
\[
 \boxed{\quad
 E_{N-r-1}(x)\mid W_N(x,u,v,p),\qquad
 w_x(W_N)\ge\frac{(N-r-1)(N-r-2)}2.
 \quad}
 \tag{12}
\]
Divisibility is in the scalar Laurent-polynomial ring, coefficientwise in the other original variables. The lower bound is attained by W_N=E_{N-r-1}.

**Proof.** The positive-graded transverse semigroup ring is a domain, and so is its completion: the lowest nonzero homogeneous pieces of two nonzero series have nonzero product. Allowing finitely many Laurent shifts is a localization and does not change that fact. At each scalar root, the leading Laurent coefficient of S is nonzero by Theorem 1. Consequently the leading coefficient of a product W*S cannot vanish unless W itself has the required zero at that root. The order of W must be at least the pole order of S. This reasoning holds even when W mixes transverse charges: a nonzero transverse polynomial cannot annihilate a nonzero transverse formal series.

All roots are nonzero, so multiplying W by a scalar monomial reduces the argument to ordinary polynomials. The required factors at every root multiply to E_L, proving divisibility. Since E_L has nonzero constant and leading coefficients, multiplication by it adds exactly deg(E_L) to scalar width over the transverse coefficient domain. This proves (12). Theorem 1 already supplies attainment.

In particular, under every submacroscopic effective-rank cutoff justified by Theorem 2,
\[
 \min w_x(W_N)=(\tfrac12+o(1))N^2.
 \tag{13}
\]
A universal exact pole-free multiplier of scalar width o(N^2) would require r/N->1. Removing such macroscopic effective ranks is precisely outside the entropy-negligibility theorem. Thus the short-shift pole-clearing alternative proposed after batch fourteen is not available within this class, even after all the known negligible polar layers have been removed.

The conclusion does not exclude a charge-specific detector whose proof uses extra vanishing, an insertion that retains poles, an approximate filter with a separately controlled error, a differential or nonmultiplicative operation, or a direct signed estimate of the remaining polynomial and polar sum. None of those alternatives is automatically supplied by (12).

## The optimal multiplier has a small norm but a macroscopic footprint

The attaining multiplier has a useful exact property:
\[
 E_L(x)=\prod_{a=2}^L(1+x+\cdots+x^{a-1}),\qquad
 \|E_L\|_1=E_L(1)=L!.
 \tag{14}
\]
All coefficients e_d=[x^d]E_L are positive integers, for every 0<=d<=Delta_L=L(L-1)/2; the support is the full interval, by multiplication of the consecutive-interval factors. Hence
\[
 \frac1{L!}\le\frac{e_d}{L!}\le1,
 \qquad
 \sup_{0\le d\le\Delta_L}
 \left|N^{-2}\log(e_d/L!)\right|\le\frac{\log L!}{N^2}\to0
 \tag{15}
\]
whenever L<=N. Every allowed macroscopic shift is unsuppressed at the N^2 exponential scale. A small logarithmic coefficient-norm cost is therefore not the same thing as localization in the scalar charge.

For the actual scalar-Gaussian norm there is an exact recentering identity. With n=N^2 and Q_N=E_L S_N, its filtered amplitude satisfies
\[
 \mathcal J_{\tau,u,\lambda}[Q_N](\theta)
 =\sum_{d=0}^{\Delta_L}e_d e^{id\theta_1}
       \mathcal J_{\tau,u-d/n,\lambda}[S_N](\theta).
 \tag{16}
\]
This is coefficientwise Gaussian completion, with no alteration of the internal signs of S. Minkowski consequently gives
\[
 \|Q_N\|_{N;\tau,u,\lambda}
 \le L!\max_{0\le d\le\Delta_L}
                  \|S_N\|_{N;\tau,u-d/n,\lambda}.
 \tag{17}
\]
A lower bound for the polynomial norm thus transfers to **some** scalar center in an interval of width Delta_L/n, not to the prescribed center u. When r=o(N), that width tends to 1/2. Equation (15) shows why the tails of this multiplier cannot simply be discarded at quadratic exponential accuracy. Neither (16) nor (17) is a positive representation of the original gauge integral.

## Correction to the previous detector normalization

For D_m=prod_{a=2}^m(1-x^a), only
\[
 \|D_m\|_1\le2^{m-1}
\]
is generally valid; coincidences of subset exponents can cancel. The equality written in the fourteenth-continuation report is corrected to this inequality. Its safe transfer bound |q|/2^{m-1} remains valid, because
\[
 \max|r|\ge |q|/\|D_m\|_1\ge |q|/2^{m-1}.
\]
No conclusion or exponent in that report is weakened by the correction. By contrast, (14) is an exact equality because the coefficients of E_L are positive.

## Status

The new result settles an actual research decision: exact pole clearing cannot be both entropy-safe under the known removals and local in the original scalar charge. This is a sharp algebraic obstruction for the original completed array, supported by an exact nonvanishing theorem, not an observation from a numerical search.

The target dressed entropy, an actual signed lower pressure, and the required transverse tangent data remain unproved. The next physical estimate must retain the nontrivial pole/regular-part assembly or provide a different localization mechanism with its own error control. The classical factorization and norm inequalities are not claimed as new general mathematics; the full-source persistence and their application to this exact residual are the present deductions.

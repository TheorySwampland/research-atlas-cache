# Entropy carriers after Newton-rank and unit-pole removal

Date: 2026-10-28. Thirteenth continuation. Two explicit subtractions can be made in the **actual signed coefficient array** without changing the original quadratic-scale local entropy. The same removals preserve the positive part of the actual scalar-Gaussian norm pressure, uniformly on compact parameter sets. No saddle expansion is assumed.

## Exact input and coefficient norm

Use the rank-independent polynomial kernels B_ell of [newton-rank-assembly.md](newton-rank-assembly.md), so
\[
 I_N=\sum_{\ell=0}^{N-1}B_\ell/D_{N-\ell}+(1-x)B_N,
 \qquad D_m=\prod_{j=2}^m(1-x^j),\quad D_1=1.    \tag{1}
\]
Let PP_1 denote the complete scalar principal part at x=1, coefficientwise in the original transverse grading H=b+c+d. Its value on I_N is U_N from [unit-scalar-pole-elimination.md](unit-scalar-pole-elimination.md).

For scalar cutoff A and transverse cutoff K, the norm ||F||_{A,K} is the sum of absolute original coefficients with 0<=a<=A and 0<=H<=K. For a polynomial prefix, ||[F]_{H<=K}||_1 includes all scalar powers. No absolute value is taken before a coefficient has been assembled.

The earlier scalar-resummed estimate gives, for R>=2 and D=(R+2)K,
\[
 \max_{0\le r\le R}\|[P_r]_{H\le K}\|_1\le e^{\mathcal B(R,K)},
\]
\[
 \mathcal B(R,K)=1+R\log[4(D+1)]
                    +6R^{2/3}(K+1)^{2/3}.        \tag{2}
\]
This is equation (12) of cyclotomic-shallow-entropy.md. Its proof retains the pure scalar partition function exactly and bounds only the regular physical perturbation. The estimate includes the algebraic rank zero.

## A bound for the entire Newton kernel

For ell<=R, the inversion formula in the companion note has ell denominator factors in each summand. Set rho=exp[-1/(D+1)]. Since the kernel's scalar degree is at most D, removal of this scalar weight costs at most e. Also 1-rho>=1/[2(D+1)], and every factor 1-rho^j is at least 1-rho. Consequently
\[
 \|[B_\ell]_{H\le K}\|_1
 \le e(\ell+1)[2(D+1)]^\ell e^{\mathcal B(R,K)}
 \le e^{\mathcal A(R,K)},                         \tag{3}
\]
where
\[
 \mathcal A(R,K)=\mathcal B(R,K)+1+\log(R+1)
                           +R\log[2(D+1)].       \tag{4}
\]
The scalar poles in the inversion formula have already canceled algebraically; the weighted estimate is only a convenient way to bound the resulting polynomial. It does not reintroduce a physical singular scalar evaluation.

The pure scalar factor D_m^{-1}, for m>=1, has nonnegative coefficients bounded by the unrestricted partition numbers p(a). The elementary Euler-product estimate gives
\[
 \sum_{a=0}^A p(a)\le e^{3\sqrt{A+1}}.           \tag{5}
\]
For a direct proof, use e^{beta A} prod_{j>=1}(1-e^{-beta j})^{-1}, bound its logarithmic product by 2/beta using e^y-1>=y and sum m^{-2}<2, and take beta=1/sqrt(A+1).

For 1<=J<=N-1 define
\[
 E_{N,J}=\sum_{\ell=0}^{J-1}B_\ell/D_{N-\ell},
 \qquad R=\max(2,J-1).
\]
Equations (3)--(5) prove the complete-prefix estimate
\[
 \boxed{\quad
 \|E_{N,J}\|_{A,K}
 \le (R+1)\exp\{3\sqrt{A+1}+\mathcal A(R,K)\}.
 \quad}                                                        \tag{6}
\]
This controls the **whole** scalar dependence of these kernels, including their regular pieces and all of their polar layers. It is not a restatement of the earlier shallow-root bound.

## Local entropy and a macroscopic-sector limit

If A_N,K_N<=C N^2 and J_N=o(N), (6) gives
\[
 N^{-2}\log(1+\|E_{N,J_N}\|_{A_N,K_N})\longrightarrow0.        \tag{7}
\]
All logarithmic terms in (4) are O_C(N log(N+1)); the only potentially quadratic term is
\[
 6R^{2/3}(K_N+1)^{2/3}/N^2=O_C((R/N)^{2/3}).
\]
Therefore deleting any sublinear number of the complete Newton-rank layers leaves both original local-window entropy rates unchanged. The proof is the two-sided triangle inequality for the added-one absolute window sums, not a positivity assertion about B_ell.

There is also an exact limiting formulation that keeps only genuinely macroscopic indices. For fixed delta>0 remove ell<floor(delta N), and denote the remaining local rates by s^{delta}_- and s^{delta}_+. On a fixed bounded charge neighborhood, (6) implies
\[
 |s^{\delta}_\pm(\alpha)-s_\pm(\alpha)|
 \le C_\alpha\delta^{2/3},\qquad
 \boxed{\lim_{\delta\downarrow0}s^{\delta}_\pm(\alpha)
                         =s_\pm(\alpha).}        \tag{8}
\]
The limit in delta is not asserted to be monotone: the remainder is signed. Uniform closeness suffices for its existence and the displayed value. All rank limits and the shrinking-window limit defining each s^{delta} are taken before delta goes to zero. In particular a positive original entropy cannot be supplied solely by o(N) Newton rank.

## The actual scalar-Gaussian norm

Let n=N^2 and take parameters in a fixed compact subset
\[
 \mathfrak K\Subset(0,\infty)\times\mathbb R\times K_\perp,
\quad K_\perp=\{\lambda_j>0,\ \lambda_2+\lambda_3-\lambda_4>0\}.
\]
For an array f(a,b,c,d), define
\[
 \|f\|_{N;\tau,u,\lambda}^2
 =\sum |f(a,b,c,d)|^2
       e^{-2\lambda\cdot(b,c,d)}
       e^{-2\tau(a-nu)^2/n},
\]
\[
 \Gamma_N(f;\tau,u,\lambda)
       =n^{-1}\log(1+\|f\|_{N;\tau,u,\lambda}).  \tag{9}
\]
For the exact index, Gamma_N differs by at most log(2)/n from max(0,G_{N,tau}), where G is the raw pressure of batch nine. The norm is applied to coefficients after their internal signed cancellations.

All arrays used here retain a>=0 and the transverse cone b,c,b+d,c+d>=0. This is sufficient: on that cone, with H=b+c+d,
\[
 \lambda\cdot(b,c,d)\ge\kappa H,\qquad
 \kappa=\min(\lambda_2,\lambda_3,\lambda_4,
                         \lambda_2+\lambda_3-\lambda_4)>0.     \tag{10}
\]
On K this constant has a uniform positive lower bound. We do not assume that every subtracted principal part separately retains a+d>=0.

**Theorem 2.** Uniformly on mathfrak K, for R=max(2,J-1)<=N,
\[
 \log(1+\|E_{N,J}\|_{N;\tau,u,\lambda})
       \le C_{\mathfrak K}\{N+R^2+R\log(R+2)\}.               \tag{11}
\]
Also the entire unit-pole contribution satisfies
\[
 \boxed{\quad
 \log(1+\|\mathcal U_N\|_{N;\tau,u,\lambda})
           \le C_{\mathfrak K}N\log(N+1).
 \quad}                                                        \tag{12}
\]
These estimates cover the full coefficient sums, not just a preselected compact charge window.

### Proof for the low Newton layers

The scalar coefficient of D_m^{-1} is at most p(a). Equation (3) bounds the transverse shell H=h by exp A(R,h). Thus a weighted coefficient l1 norm, and hence the norm in (9), is bounded by
\[
 (R+1)\left[\sum_{a\ge0}p(a)e^{-\tau(a-nu)^2/n}\right]
        \left[\sum_{h\ge0}e^{\mathcal A(R,h)-\kappa h}\right].
                                                               \tag{13}
\]
The first bracket has logarithm O_K(N+log(N+1)). Indeed p(a)<=exp(3sqrt(a+1)); the inequality 3sqrt(a+1)<=gamma(a+1)+9/(4gamma), with gamma=1/N, followed by completion of the Gaussian square, bounds the sum by exp(O_K(N)) times an O_K(N+1) Gaussian lattice sum.

For the second bracket, (4) is at most
\[
 C R\log(R+2)+C R\log(h+2)
                       +6R^{2/3}(h+1)^{2/3}+C.
\]
Young's inequality bounds the last power term by kappa(h+1)/4+C_kappa R^2. Maximizing CR log(h+2)-kappa h/4 costs O_kappa(R log(R+2)). The remaining sum is geometrically convergent. This proves (11), including convergence of the full norm.

### Proof for the full unit pole

The explicit estimate (19) of unit-scalar-pole-elimination.md implies, for each a,h, the shell bound
\[
 \sum_{b+c+d=h}|[x^a u^b v^c p^d]\mathcal U_N|
 \le e^{C N\log(N+1)}(h+2)^{2N}(a+N+1)^N.        \tag{14}
\]
The absolute constant can be enlarged to cover N=2 and small cutoffs. To see (14), use K=h and A=a in that estimate, bound the finite jet sum by (N-1)(1+M_{N,h})^{N-2}, and bound the scalar binomial by (a+N+1)^N. No cancellation is used to estimate the removed array.

After inserting (10), the transverse sum of (h+2)^{2N}e^{-kappa h} is exp[O_K(N log(N+1))], by elementary exponential-moment or gamma-integral bounds. The scalar sum of (a+N+1)^N e^{-tau(a-nu)^2/n} has the same bound uniformly for u in a compact interval and tau bounded away from zero. One may split a+N+1 into O_K(n) plus |a-nu|, use (v+w)^N<=2^{N-1}(v^N+w^N), and bound |a-nu|^N e^{-tau(a-nu)^2/(2n)} by (nN/(e tau))^{N/2}; the remaining Gaussian lattice sum is O_K(N+1). The weighted l1 bound implies (12).

## Simultaneous removal and the resulting coefficient array

The clean residual can be chosen to have neither low Newton layers nor any x=1 pole:
\[
 \boxed{\quad
 \widehat R_{N,J}=(1-\operatorname{PP}_1)
                      (I_N-E_{N,J}).
 \quad}                                                        \tag{15}
\]
The overlap must be retained: I_N-hat R equals E_{N,J}+U_N-PP_1 E_{N,J}, not just the first two terms.

For completeness that overlap is also negligible. At transverse cutoff K each B_ell, ell<J, has scalar degree at most (R+2)K and norm bounded by (3). Its Taylor coefficients at x=1 through order N are bounded by (N+1)(1+(R+2)K)^N times that norm, simply by the binomial expansion of each scalar monomial. Apply the elementary denominator estimate (17) of the unit-pole note to D_{N-ell}; its pole order is at most N-1. Conversion back to scalar coefficients then costs at most binom(A+N,N). Summing ell<J shows
\[
 \log(1+\|\operatorname{PP}_1 E_{N,J}\|_{A,K})
 \le \mathcal A(R,K)+
            O\!\left(N\log[(N+1)(A+2)(K+2)]\right),           \tag{16}
\]
for R<=N. The same weighted-shell argument as in (13)--(14), splitting the transverse exponential allowance between the power and logarithmic terms, gives
\[
 \log(1+\|\operatorname{PP}_1 E_{N,J}\|_{N;\tau,u,\lambda})
 \le C_{\mathfrak K}\{N\log(N+1)+R^2\}.         \tag{17}
\]
Thus when J_N=o(N), the difference between the original array and (15) is subexponential at scale n both locally and in every compact mixed-norm parameter set. Equation (8) remains true for the simultaneously unit-pole-subtracted residual as well.

The triangle inequality yields the useful general estimate
\[
 |\Gamma_N(f;p)-\Gamma_N(g;p)|
          \le n^{-1}\log(1+\|f-g\|_{N;p}).      \tag{18}
\]
Consequently (15) preserves both all-rank upper and lower **positive-part** Gaussian pressures, locally uniformly in the parameters. At the strictly positive target pressure of batch nine this is sufficient to transfer its lower-pressure and upper-tangent criterion in either direction. An unconditional equality of possibly negative raw G pressures is not asserted.

By (7) of the assembly note, the pre-projection residual has denominator D_{N-J}. After removing PP_1 it has no scalar pole at 1 at all. Its remaining scalar singularities are only nontrivial roots of unity of order at most N-J; its regular polynomial part is still present. The coefficients may now be rational rather than integral, because PP_1 is a rational partial-fraction subtraction. The entropy and norm comparison do not require integrality of the residual.

## What the reduction does and does not establish

The actual entropy problem can now be studied entirely in the macroscopically active Newton-rank sum, with the complete unphased scalar pole removed. This excludes a concrete large class of proposed entropy carriers, including all depths of the real scalar pole and every full sublinear-rank Newton packet. It preserves the original signs, all integer ranks, the added-one window convention and the actual localized-norm target.

It does not show that the remaining macroscopic kernels are positive, that one of them dominates, or that their signed sum has the required lower rate. Their nontrivial scalar phases, regular polynomial part and original transverse-charge localization remain to be controlled. No total-variation lower estimate is used as a signed lower bound, and the gravitational entropy identity remains unresolved.

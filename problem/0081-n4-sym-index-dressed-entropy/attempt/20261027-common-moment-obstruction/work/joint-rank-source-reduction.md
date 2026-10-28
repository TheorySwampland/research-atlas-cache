# Joint macroscopic-rank and extensive-source reduction

Date: 2026-10-28. Fifteenth continuation. The insertion-order elimination extends to arbitrary selections of complete Newton-rank kernels and survives removal of the whole x=1 principal part. This is a statement about the signed coefficient array, not positivity or a calculated gravitational asymptotic. The concurrent fourteenth-batch polynomial detector is preserved; its scalar-locality gap is not claimed solved here.

## Marked Newton kernel

Use the exact marker w, source g_m, and transverse grading H from [source-insertion-entropy.md](source-insertion-entropy.md). For algebraic rank m>=0 put
\[
 P_m(w)=(x;x)_m e^{-w\sum_{j\ge1}g_j/j}
 \int_{U(m)}\exp\sum_{j\ge1}
       \frac{x^j+w g_j}{j}|\operatorname{Tr}U^j|^2dU.           \tag{1}
\]
Rank zero means the integral is one; P_0(w)=exp[-w sum_j g_j/j], while P_1(w)=1. For m>=2, P_m(w)=D_m I_m(w), with D_m=prod_{j=2}^m(1-x^j). The marker is NOT Adams-substituted.

The inherited independent-mode finite-head identity applies with h_j replaced by w h_j. At H<=K, P_m(w) remains a scalar polynomial of degree at most (m+2)K, its rank dependence remains polynomial in x^m of degree at most K, and its marker degree is at most K. This uses the independent-mode identity, not a claim that w is a physical fugacity.

Define
\[
 B_\ell(w)=\sum_{m=0}^{\ell}
 \frac{(-1)^{\ell-m}x^{(\ell-m)(\ell-m-1)/2}}
 {(x;x)_m(x;x)_{\ell-m}}P_m(w),
 \qquad B_{\ell,r}=[w^r]B_\ell(w).                \tag{2}
\]
The monic Newton-division and regularity-at-zero argument of batch thirteen proves, coefficientwise in the original transverse variables,
\[
 B_{\ell,r}\in\mathbb C[x],\qquad
 [B_{\ell,r}]_{H\le K}=0\quad\hbox{if }\ell>K\hbox{ or }r>K,
 \qquad \deg_x[B_{\ell,r}]_{H\le K}\le(\ell+2)K. \tag{3}
\]
Fixed-marker coefficients need not be integers. The previous integrality assertion concerns B_ell(1), after marker orders are summed.

The complete marked assembly is
\[
 \mathcal I_N(w)=(1-x)\sum_{\ell=0}^N
                         \frac{B_\ell(w)}{(x;x)_{N-\ell}}.
                                                               \tag{4}
\]
It is finite in ell at every rank and finite in w at each transverse coefficient. No source or SU factor is omitted.

## Low insertion order in an arbitrary rank selection

For any subset Lambda of {0,...,N}, set
\[
 F_{N,\Lambda,r}=(1-x)\sum_{\ell\in\Lambda}
                         \frac{B_{\ell,r}}{(x;x)_{N-\ell}}.
                                                               \tag{5}
\]
The selection may contain only macroscopic ranks and may depend on N. The bounds do not require cancellation between different ell.

Put n=N^2, D=(N+2)K and A_{N,K}=e(N+1)[8(D+1)^2]^N. For every beta>0,
\[
 \boxed{
 \max_{\ell\le N}\|[B_{\ell,r}]_{H\le K}\|_1
 \le A_{N,K} e^{\beta K}\frac{(15n/\beta^2)^r}{r!}.}
                                                               \tag{6}
\]
The norm includes all scalar powers of the polynomial prefix.

For the proof take rho=exp[-1/(D+1)] and t=exp(-beta). The scalar-resummed majorant of the companion note, at any m<=N, gives
\[
 \|P_m^{(r)}\|_{rho,t}
 \le[4(D+1)]^N(15n/\beta^2)^r/r!.
\]
The scalar prefactor is bounded by prod_{j<=m}(1+rho^j)/(1-rho^j), using 1-rho>=1/[2(D+1)]. Algebraic rank zero obeys the same bound from its singlet exponential. In (2) the Pochhammer denominators together have ell factors, costing at most [2(D+1)]^N; there are at most N+1 summands. Finally (3) permits removal of rho at cost at most e, and removing t costs e^{beta K}. This proves (6). The scalar poles in the inversion formula have already canceled before degree control is used.

For N-ell>=1 the factor (1-x)/(x;x)_{N-ell}=D_{N-ell}^{-1} has nonnegative coefficients bounded by partition numbers. For N-ell=0 it is the polynomial 1-x, of norm two. Thus
\[
 \|F_{N,\Lambda,r}\|_{A,K}
 \le2(N+1)e^{3\sqrt{A+1}}A_{N,K}
                   e^{\beta K}(15n/\beta^2)^r/r!.              \tag{7}
\]
Choose beta=2r/(K+1) for r>=1, and let beta decrease to zero for r=0. The suppression function in the companion note is unchanged, apart from O_C(N log(N+1)) in the logarithm on A,K<=C n. Therefore, uniformly in Lambda_N,
\[
 R_N=o(n)\quad\Longrightarrow\quad
 \log\left(1+\left\|\sum_{r<R_N}F_{N,\Lambda_N,r}
                                  \right\|_{A_N,K_N}\right)=o(n)
                                                               \tag{8}
\]
for quadratic charge prefixes. This controls low insertion order inside any macroscopic-rank selection.

## Principal-part overlap

Let PP_1 denote the complete scalar principal part at x=1, coefficientwise in H. For a polynomial b of degree at most D,
\[
 \sum_{j=0}^N\|[z^j]b(1-z)\|_{H\le K}
             \le(N+1)(D+1)^N\|b\|_1.                        \tag{9}
\]
For D_m, m<=N, write D_m(1-z)=z^{m-1}A_m(z). The factor estimate from batch thirteen gives |A_m^{-1}|<=1 on |z|<=1/(16N). Its Taylor coefficient sum through N is at most (N+1)(16N)^N. Restoring any polar power to scalar coefficients through A costs at most binom(A+N,N). Summing the at most N+1 rank terms proves
\[
 \|\operatorname{PP}_1F_{N,\Lambda,r}\|_{A,K}
 \le(N+1)^3[16N(D+1)]^N\binom{A+N}{N}
                      \max_{\ell\le N}\|[B_{\ell,r}]_{H\le K}\|_1.
                                                               \tag{10}
\]
The ell=N and ell=N-1 terms are polynomial and have no pole. On quadratic prefixes the extra logarithmic cost is O_C(N log(N+1)). Hence 1-PP_1 preserves (8); its overlap is explicitly estimated rather than presumed harmless.

## Full localized norm

Use the actual scalar-Gaussian norm and compact parameter set mathfrak K of the companion note. Uniformly in Lambda and r,
\[
 \boxed{
 \|F_{N,\Lambda,r}\|_{N;parameters}
 +\|\operatorname{PP}_1F_{N,\Lambda,r}\|_{N;parameters}
 \le e^{C_{\mathfrak K}N\log(N+1)}
                           (M_{\mathfrak K}n)^r/r!,}
                                                               \tag{11}
\]
for suitable constants with M_mathfrakK>=1. The complete charge tails are included.

Choose fixed beta below half the uniform transverse coercivity kappa. At shell H=h, (6) is bounded by
\[
 e^{C N\log(N+1)}(h+2)^{2N}e^{\beta h}(M n)^r/r!.
\]
The scalar powers of B_ell,r are nonnegative. Convolution with the scalar partition factor is controlled by the Gaussian shift estimate (17) of the companion note, uniformly for every scalar shift. The remaining sum of (h+2)^{2N} exp[-(kappa-beta)h] is exp[O_mathfrakK(N log(N+1))]. This proves the first term of (11).

For PP_1, (9)--(10) give a shell-and-scalar coefficient bound
\[
 e^{C N\log(N+1)}(h+2)^{3N}(a+N+1)^N e^{\beta h}(M n)^r/r!.
\]
The transverse sum has the same logarithmic order. For the scalar Gaussian sum use a+N+1<=C_mathfrakK n+|a-nu_0|, split its Nth power, and apply
\[
 \sup_y |y|^N e^{-\tau y^2/(2n)}=(nN/(e\tau))^{N/2}.
\]
The remaining Gaussian lattice sum is O_mathfrakK(N+1), so its logarithmic cost is O_mathfrakK(N log(N+1)). The resulting weighted l1 bound implies (11) for l2.

Thus the sums in (8), before or after PP_1, have subquadratic localized log norm for R_N=o(n). For R=floor(epsilon n) their normalized upper cost is O_mathfrakK(epsilon log(e/epsilon)).

## Joint residual and exact rate preservation

Define coefficientwise in H
\[
 \boxed{
 \mathcal R_{N,J,R}=(1-\operatorname{PP}_1)(1-x)
 \sum_{\ell=J}^{N}\frac{1}{(x;x)_{N-\ell}}
                            \sum_{r\ge R}B_{\ell,r}.}        \tag{12}
\]
At each H the insertion sum is finite. Source extraction therefore commutes with the finite rank sum and PP_1. No ungraded boundary-series limit is interchanged with N.

**Theorem.** If J_N=o(N) and R_N=o(N^2), then (12) has the same original all-integer-rank upper and lower local-window rates as I_SU(N) at every fixed target in the original domain. Its two positive-part scalar-Gaussian pressure envelopes also agree, locally uniformly in the stated parameter domain.

Batch thirteen already compares I_N with
\[
 \widehat R_{N,J}=(1-\operatorname{PP}_1)(1-x)
                         \sum_{\ell=J}^N B_\ell(1)/(x;x)_{N-\ell},
\]
with negligible local and localized-norm difference for J_N=o(N). The additional difference is exactly
\[
 \widehat R_{N,J}-\mathcal R_{N,J,R}
 =(1-\operatorname{PP}_1)\sum_{r<R}F_{N,\{J,\ldots,N\},r}.    \tag{13}
\]
Equations (8), (10), (11) and the added-one logarithmic triangle inequalities prove the theorem. No positivity or pre-existing entropy limit is assumed.

For fixed fractions retain ell>=floor(delta N), r>=floor(epsilon n), take the specified rank/window limits, and only then send the fractions to zero. On each bounded target neighborhood either residual rate differs from the original by at most
\[
 C_alpha\delta^{2/3}+O_alpha(\epsilon\log(e/\epsilon)).        \tag{14}
\]
Either order, or any joint approach, in the last two limits recovers the original rates. The residual arrays need not be monotone.

## Symmetric-function meaning of the rank kernel

Let Lambda_sym be the symmetric-function ring with power sums p_m and Hall--Littlewood basis P_lambda(.;x). Define
\[
 \mathcal T_w p_\nu=w^{\ell(\nu)}h_\nu p_\nu,
 \quad h_\nu=\prod_i h_{\nu_i},\qquad
 a_lambda(w)=[P_lambda]\mathcal T_w P_lambda.
\]
The established Hall--Littlewood finite-rank formula is
\[
 Z_N[x+(1-x)w h]
 =\sum_{\ell(lambda)\le N}a_lambda(w)/(x;x)_{N-\ell(lambda)}.
                                                               \tag{15}
\]
It follows from Cauchy and finite-variable orthogonality; see Huang, arXiv:2610.18452v1, equations (2.20)--(2.25). It is not claimed as new here. Restoring the singlet exponential and comparing the triangular assembly (4) identifies
\[
 \boxed{B_\ell(w)=
 e^{-w\sum_m g_m/m}\sum_{\ell(lambda)=\ell}a_lambda(w).}       \tag{16}
\]
The Hall--Littlewood parameter is x, not physical q. At complex x this is not a positive trace decomposition. The insertion count r includes the singlet exponential and is not partition length ell.

At transverse cutoff K, only homogeneous symmetric-function degrees D<=K enter, since h_m starts at degree m. The total dimension is sum_{D<=K}p(D)=exp[O(sqrt(K+1))], hence exp[O(N)] at quadratic charge. This supplies an exact finite signed trace for the residual, but does not bound the sizes or cancellation of its coefficient matrix entries.

## Boundary

The theorem excludes every o(N^2) regular-source order even in macroscopic Newton-rank selections and after whole-unit-pole subtraction. It does not supply a target lower bound for the retained signed sum, a short scalar detector, or a concentration theorem for the concurrent polynomial detector. Nontrivial scalar phases, regular polynomial terms, the actual norm lower pressure and transverse tangent conditions remain unresolved.

A large a_lambda, B_ell or marker coefficient is not a lower bound for their physical sum. The original entropy assertion is neither proved nor refuted. [The source record](source-insertion-source.md) distinguishes all inputs and notes the concurrent continuation; previous proofs and certificates are unchanged.

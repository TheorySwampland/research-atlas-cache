# Subquadratic regular-source order cannot carry quadratic coefficient entropy

Date: 2026-10-28. Fifteenth continuation. This is an unconditional elimination theorem for the actual signed SU(N) coefficient array. It retains the scalar gas exactly. Insertion count below is neither physical charge nor Adams degree. No numerical pressure estimate or signed lower bound is claimed.

## Exact bookkeeping deformation

Use the original independent variables (x,u,v,p), q=xuv/p, and
\[
 f_m=x^m+g_m,\quad g_m=(1-x^m)h_m,\quad
 h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]
All physical Adams substitutions are retained. The transverse grading of x^a u^b v^c p^d is H=b+c+d. Every monomial of g_m has H>=m and nonnegative scalar degree.

For n=N^2 introduce
\[
 \mathcal I_N(w)=(1-x)\int_{U(N)}
 e^{\sum_{m\ge1}x^m|\operatorname{Tr}U^m|^2/m}
 e^{w\sum_{m\ge1}g_m(|\operatorname{Tr}U^m|^2-1)/m}dU,
 \qquad I_{N,r}=[w^r]\mathcal I_N(w).             \tag{1}
\]
The marker w is NOT Adams-substituted: every occurrence of g_m receives w, not w^m. A single high Adams mode is one insertion. This auxiliary grading is not an index of a new physical theory. At w=1, (1) is precisely the original SU(N) index; the scalar singlet subtraction is (1-x), and the remaining singlet subtraction is the minus one in the second exponential. At H<=K only r<=K contributes, so every coefficientwise subtraction below is finite.

Write
\[
 \|F\|_{A,K}=\sum_{0\le a\le A,\ 0\le b+c+d\le K}
                         |[x^a u^b v^c p^d]F|.   \tag{2}
\]
The transverse cone b,c,b+d,c+d>=0 makes this a finite prefix. Absolute values follow complete coefficient assembly.

## Scalar-resummed majorant

The nonnegative original-variable series
\[
 \mathfrak g=\sum_{m\ge1}
 \frac{(1+x^m)\{u^m+v^m+(uv)^m+p^m+q^m+(pq)^m\}}
 {m(1-p^m)(1-q^m)},\qquad q=xuv/p,               \tag{3}
\]
majorizes the absolute coefficients of sum_m g_m/m. Expand its geometric factors in the original chamber. Every fixed-H coefficient has finite, nonnegative scalar degree.

If |F| denotes the series of absolute coefficients, then
\[
 \boxed{|I_{N,r}|\preceq
      \frac{1+x}{(x;x)_N}\frac{n^r}{r!}\mathfrak g^{\,r}.}    \tag{4}
\]
Indeed, at every real unitary U the scalar coefficients of the first exponential in (1) are nonnegative. Bound only the r regular-source factors by | |Tr U^m|^2-1 |<=n and by (3). Replace the external 1-x by 1+x. The remaining scalar coefficient can then be integrated exactly using the pure-scalar Cauchy identity
\[
 \int_{U(N)}e^{\sum_{m\ge1}x^m|\operatorname{Tr}U^m|^2/m}dU
                          =(x;x)_N^{-1}.        \tag{5}
\]
This proves (4) coefficientwise. Positivity is used only for a reference measure and an upper majorant, never for the physical index or a lower bound.

At weights x=rho and u=v=p=t, hence q=rho t, take t=exp(-beta). Uniformly for 0<rho<=1,
\[
 \mathfrak g(rho,t,t,t)
 \le\sum_{m\ge1}\frac{12t^m}{m(1-t^m)^2}
 \le12\zeta(3)/\beta^2<15/\beta^2.               \tag{6}
\]
Use 4 sinh^2(y/2)>=y^2. The value rho=1 is only an evaluation of the positive majorant, not the original singular index.

Choose rho=exp[-1/sqrt(A+1)]. Expanding the Euler product logarithm gives
\[
 rho^{-A}(1+rho)/(rho;rho)_N
                  \le2e^{3\sqrt{A+1}},          \tag{7}
\]
since log (rho;rho)_infinity^{-1}<=2/(-log rho). Therefore, for every beta>0,
\[
 \boxed{\|I_{N,r}\|_{A,K}
 \le2e^{3\sqrt{A+1}+\beta K}(15n/\beta^2)^r/r!.}             \tag{8}
\]
For r=0 let beta decrease to zero. For 1<=r<=K choose beta=2r/(K+1) and use r!>=(r/e)^r. With C_*=15e^3/4,
\[
 \|I_{N,r}\|_{A,K}\le2e^{3\sqrt{A+1}}
       \exp\left\{r\log\frac{C_*n(K+1)^2}{r^3}\right\}.     \tag{9}
\]
For r>K the prefix is zero. No separately contributing Adams mode has been omitted.

## Entropy-invariant insertion removal

Put
\[
 E_{N,R}=\sum_{0\le r<R}I_{N,r},\qquad
 I_N^{\ge R}=\mathcal I_N(1)-E_{N,R}.             \tag{10}
\]
**Theorem 1.** For A_N,K_N<=C n and any R_N=o(n),
\[
 n^{-1}\log(1+\|E_{N,R_N}\|_{A_N,K_N})\longrightarrow0.     \tag{11}
\]
The estimate is uniform at fixed C. It removes the whole scalar dependence of this contribution, including every scalar pole and regular piece, not merely its value on a phase slice.

For a quantitative proof let 0<epsilon<=1 and R<=epsilon n. The function
\[
 \psi_C(t)=t\log\{C_*(C+1)^2/t^3\}
\]
is increasing on 0<t<=1. Thus (9), including the r=0 estimate, gives
\[
 \limsup_N n^{-1}\log(1+\|E_{N,\lfloor\epsilon n\rfloor}\|_{A_N,K_N})
 \le\psi_C(\epsilon)=O_C(\epsilon\log(e/\epsilon)).          \tag{12}
\]
The scalar cost is O_C(N), and summing insertion orders adds only O(log n). This proves (11), even for subquadratic cutoffs approaching n arbitrarily slowly in relative size.

On a fixed intensive window around alpha, take A,K=O_alpha(n) containing it. If X_N,Y_N are the added-one absolute coefficient sums before and after (10), then
\[
 |X_N-Y_N|\le\|E_{N,R}\|_{A,K},\quad X_N,Y_N\ge1,
 \quad |\log X_N-\log Y_N|\le\log(1+\|E_{N,R}\|_{A,K}).      \tag{13}
\]
Both original all-integer-rank lower and upper rates, followed by shrinking the window, are therefore unchanged under (11). No entropy limit or nonzero coefficient subsequence is assumed.

For a fixed positive fraction epsilon denote the residual rates by s_+^epsilon and s_-^epsilon. Equation (12) also yields
\[
 |s_\pm^\epsilon(alpha)-s_\pm(alpha)|\le\psi_{C_alpha}(\epsilon),
 \qquad \lim_{\epsilon\downarrow0}s_\pm^\epsilon(alpha)=s_\pm(alpha).
                                                               \tag{14}
\]
The signed remainders need not be monotone. The displayed error estimate supplies the limit, with the rank and window limits taken first.

## Full scalar-Gaussian norm

Let parameters range over a compact set
\[
 \mathfrak K\Subset(0,\infty)\times\mathbb R\times K_\perp,
 \quad K_\perp=\{\lambda_2,\lambda_3,\lambda_4>0,
                      \lambda_2+\lambda_3-\lambda_4>0\}.
\]
Use the actual coefficient norm
\[
 \|F\|_{N;\tau,u_0,\lambda}^2=
 \sum_{a,b,c,d}|[x^a u^b v^c p^d]F|^2
 e^{-2\lambda\cdot(b,c,d)}e^{-2\tau(a-nu_0)^2/n}.             \tag{15}
\]
The center u_0 is distinct from the fugacity u. On the transverse cone,
\[
 \lambda\cdot(b,c,d)\ge\kappa H,\qquad
 \kappa=\min(\lambda_2,\lambda_3,\lambda_4,
                       \lambda_2+\lambda_3-\lambda_4)>0.     \tag{16}
\]
Its positive lower bound is uniform on mathfrak K. Hence the full weighted sum of coefficients of mathfrak g at scalar weight one is at most 15/kappa^2.

The coefficient of x^a in (1+x)/(x;x)_N is at most 2p(a), where p is the unrestricted partition number. Uniformly for EVERY nonnegative integer shift j,
\[
 \sum_{a\ge0}2p(a)e^{-\tau(a+j-nu_0)^2/n}
                         \le e^{C_{\mathfrak K}N}.            \tag{17}
\]
To prove this, use p(a)<=exp[3sqrt(a+1)] and
\[
 3\sqrt{a+1}\le(a+1)/N+9N/4.
\]
Set y=a+j, replace a by y in the positive linear allowance, and extend the Gaussian lattice sum to all integers. Completing the square costs exp[u_0 N+1/(4tau)] times an O_mathfrakK(N+1) lattice sum. The dropped j-dependent exponential is at most one. This proves (17) also for arbitrarily large shifts and therefore controls the unbounded scalar tail.

Applying (17) to the convolution in (4), using (16) for the full transverse source sum, and using weighted l2<=weighted l1 gives, with M_mathfrakK>=1,
\[
 \boxed{\|I_{N,r}\|_{N;parameters}
       \le e^{C_{\mathfrak K}N}(M_{\mathfrak K}n)^r/r!.}      \tag{18}
\]
Thus convergence of the full norm is proved, not extrapolated from a compact charge window.

**Theorem 2.** If R_N=o(n), locally uniformly in these parameters,
\[
 n^{-1}\log(1+\|E_{N,R_N}\|_{N;parameters})\longrightarrow0. \tag{19}
\]
For R<=epsilon n<=n the normalized limiting upper cost is at most
\[
 \phi_{\mathfrak K}(\epsilon)
     =\epsilon\log(eM_{\mathfrak K}/\epsilon)\longrightarrow0.\tag{20}
\]
This follows from (18), the factorial bound and the insertion-order triangle inequality.

For Gamma_N(F)=n^{-1}log(1+||F||_{N;parameters}),
\[
 |\Gamma_N(F)-\Gamma_N(G)|
       \le n^{-1}\log(1+\|F-G\|_{N;parameters}).              \tag{21}
\]
For the original index Gamma_N differs from the positive part of batch nine's raw scalar-Gaussian pressure by at most log(2)/n. Therefore (19) preserves its two positive-part pressure envelopes uniformly on compact sets. At the strictly positive target it preserves the lower-pressure and directional-upper-tangent criterion. Equality of possibly negative raw pressures at every parameter is not asserted.

## A support constraint on any retained extensive order

An insertion multiindex nu has r=sum nu_m and minimum transverse cost D(nu)=sum m nu_m. On H<=C n, an order r>=epsilon n must contain at least epsilon n/2 insertions with Adams index at most M, for any fixed M with M+1>2C/epsilon. Indeed at most Cn/(M+1) insertions can have index larger than M.

This is an exact support statement, NOT permission to discard the other modes or to replace the source by finitely many couplings. Their signs can still affect the complete sum. It excludes a proposed positive quadratic entropy supplied solely by a subquadratic perturbative expansion or by a few high-cost Adams insertions.

## Boundary

The low-order contribution has been eliminated; noncancellation of the retained extensive orders has not been proved. The positive scalar reference supplies only upper estimates. No physical signed-norm lower pressure, transverse tangent condition or gravitational equality follows from this theorem alone.

The companion [joint reduction](joint-rank-source-reduction.md) controls the same removal inside individual macroscopic Newton-rank selections and after the complete unit-pole projection. [The source record](source-insertion-source.md) distinguishes the imported scalar/finite-head identities from the new factorial and full-tail deductions. No numerical experiment or independent-review claim is made.

# A finite Newton-rank assembly of the original signed index

Date: 2026-10-28. Thirteenth continuation. Newton interpolation reorganizes the complete scalar-normalized index into N+1 explicitly defined rank kernels. Each kernel is an **integer scalar polynomial at every original transverse coefficient**, despite the denominators in its inversion formula. This is an exact finite-rank identity, not a saddle expansion or a positive-sector decomposition.

## Setting

Retain (x,u,v,p), q=xuv/p, f=x+g, g=(1-x)h and H=b+c+d from the preceding notes. Let
\[
 P_r=(x;x)_r\operatorname{PE}[-g]\mathcal I_{U(r)},\qquad
 P_0=\operatorname{PE}[-g],\qquad P_1=1.
\]
For r>=2 this is D_r I_SU(r), where D_r=prod_{j=2}^r(1-x^j). Rank zero and rank one have only the indicated algebraic meanings.

Batch twelve proved that, at each transverse cutoff K,
\[
 [P_r]_{H\le K}=F_K(x,x^r),\qquad
 F_K(x,T)\in\mathbb C[x,x^{-1},u,v,p,p^{-1}][T],
 \quad \deg_TF_K\le K.                            \tag{1}
\]
The coefficient support and interpretation of the finite source prefix are those of the original physical variables. In particular, the coefficients of P_r are integers and have scalar degree at most (r+2)K. These inputs come from the full finite-head trace, after all its signed terms have been assembled.

## Exact rank kernels

Define for every ell>=0
\[
 \boxed{\quad
 B_\ell(x,u,v,p)=\sum_{r=0}^{\ell}
 \frac{(-1)^{\ell-r}x^{(\ell-r)(\ell-r-1)/2}}
 {(x;x)_r(x;x)_{\ell-r}}\,P_r(x,u,v,p).
 \quad}                                                        \tag{2}
\]
The expression initially makes sense as a scalar power series coefficientwise in H. The following theorem proves that its apparent scalar poles all cancel.

**Theorem 1.** For every ell and every original transverse monomial, B_ell is an ordinary integer polynomial in x. Moreover,
\[
 [B_\ell]_{H<\ell}=0,\qquad
 \deg_x[B_\ell]_{H\le K}\le(\ell+2)K.             \tag{3}
\]
The first assertion in (3) means that a kernel with index ell cannot occur below transverse cost ell. It is not a restriction to source order bounded independently of N.

**Proof.** Work first over the field C(x), where 1,x,...,x^K are distinct. Write the unique Newton expansion
\[
 F_K(x,T)=\sum_{\ell=0}^{K}a_{\ell,K}(x)
                    \prod_{j=0}^{\ell-1}(T-x^j).
\]
Because division by each monic factor T-x^j is possible in C[x,x^{-1}], every a_{ell,K} is Laurent-polynomial coefficientwise in the transverse variables. The ordinary divided-difference formula gives
\[
 a_{\ell,K}=\sum_{r=0}^{\ell}
 \frac{[P_r]_{H\le K}}{\prod_{0\le j\le\ell,j\ne r}(x^r-x^j)}.
\]
Multiplication by (-1)^ell x^{ell(ell-1)/2} converts this formula exactly into (2), restricted to H<=K. Thus each coefficient of B_ell is Laurent-polynomial. But (2), whose Pochhammer denominators all have constant term one and whose extra scalar powers are nonnegative, is also regular at x=0. The Laurent polynomial is therefore ordinary.

Every coefficient of the power-series version of (2) is an integer: P_r has integer coefficients, and the inverse Pochhammer factors have integer coefficients. Hence the resulting ordinary polynomial has integer coefficients as well. In particular, no interpretation at a root of unity is needed to prove pole cancellation.

For a transverse monomial of degree h, (1) has T-degree at most h, so its Newton coefficient vanishes for ell>h. This proves the support assertion. For the degree bound, consider each rational summand of (2) as x tends to infinity. Its degree at infinity is at most
\[
 (r+2)K-\frac{r(r+1)}2-(\ell-r)\le(\ell+2)K.
\]
Cancellation cannot increase this bound. Since the full expression is polynomial, (3) follows. The argument also proves compatibility as the source cutoff increases.

## Finite assembly at every physical rank

For T=x^N,
\[
 \prod_{j=0}^{\ell-1}(x^N-x^j)
 =(-1)^\ell x^{\ell(\ell-1)/2}
          \prod_{j=N-\ell+1}^{N}(1-x^j)
\]
when ell<=N, while the left side vanishes if ell>N. Evaluating the Newton expansion consequently yields
\[
 \boxed{\quad
 P_N=\sum_{\ell=0}^{N}B_\ell
                   \prod_{j=N-\ell+1}^{N}(1-x^j).
 \quad}                                                        \tag{4}
\]
This is an identity of complete transverse formal series. At any cutoff K only ell<=min(N,K) survives, but the identity already has just N+1 terms without a source cutoff.

Division by the **original** SU denominator gives
\[
 \boxed{\quad
 \mathcal I_{SU(N)}
 =(1-x)\sum_{\ell=0}^{N}\frac{B_\ell}{(x;x)_{N-\ell}}
 =\sum_{\ell=0}^{N-1}\frac{B_\ell}{D_{N-\ell}}+(1-x)B_N,
 \quad D_1=1.
 \quad}                                                        \tag{5}
\]
All scalar pole factors are now displayed as pure scalar partition functions, and all physical source dependence is inside the polynomial kernels B_ell. The kernels themselves are already-signed sums of original ranks, not presumed positive sectors. Equation (5) retains every regular polynomial contribution: the last term is explicitly polynomial, and polynomial parts may also arise in the earlier rational terms.

This arrangement must not be confused with a rank-N coefficient of the fermionic grand trace, whose scalar weight includes x^{N(N-1)/2}. No canonical rank has been changed in (5).

## Euler normalization of the rank series

As an optional equivalent identity, introduce a formal rank marker z. Euler's two standard sums give
\[
 \sum_{\ell\ge0}B_\ell z^\ell
 =(z;x)_\infty\sum_{r\ge0}\frac{P_r}{(x;x)_r}z^r
 =\operatorname{PE}[-g](z;x)_\infty
                         \sum_{r\ge0}z^r\mathcal I_{U(r)}.
                                                               \tag{6}
\]
These are formal identities coefficientwise in z and H; |x|<1 may be used to realize the scalar Euler factors. At transverse cutoff K, the entire left side is a polynomial in z of degree at most K. No convergence claim for the untruncated rank sum at a particular physical z is needed or asserted.

Euler's identities and Newton interpolation are established algebra. What matters here is that the actual finite-head rank polynomial enforces the complete cancellation of the scalar denominators in (2), after the physical source and SU correction have been restored.

## Exact pole reduction without choosing individual roots

For 0<=J<=N-1 put
\[
 E_{N,J}=\sum_{\ell=0}^{J-1}\frac{B_\ell}{D_{N-\ell}},
 \qquad R_{N,J}=\mathcal I_{SU(N)}-E_{N,J}.
\]
The empty sum for J=0 is zero. Since D_{N-ell} divides D_{N-J} for every ell>=J and ell<N, (5) proves
\[
 \boxed{\quad R_{N,J}=Q_{N,J}/D_{N-J},\quad
 Q_{N,J}\text{ is an integer scalar polynomial coefficientwise in H}.
 \quad}                                                        \tag{7}
\]
Explicitly,
\[
 Q_{N,J}=\sum_{\ell=J}^{N-1}B_\ell
           \prod_{j=N-\ell+1}^{N-J}(1-x^j)
                +(1-x)B_ND_{N-J}.
\]
It has no transverse term below H=J. Thus removal of J complete Newton layers strips the last J scalar Casimir factors from the remaining denominator at once, rather than separately estimating an array of roots and Laurent layers. At J=N-1 the remaining expression is polynomial. For such a macroscopic J, however, the discarded array is not known to have negligible entropy.

The companion [entropy theorem](newton-macroscopic-entropy.md) proves that E_{N,J_N} has zero quadratic coefficient entropy whenever J_N=o(N), including its **whole** scalar dependence, not merely a shallow principal part. It also proves a uniform small-fraction version and compatibility with the scalar-Gaussian signed norm. No lower bound for the macroscopic signed sum in (5) follows simply from the number of its summands.

## Boundary

The polynomiality statements are coefficientwise at the original transverse grading. They do not imply that the complete physical series B_ell is a polynomial in all fugacities, or that source-degree/rank limits can be interchanged. Every finite mode and all internal coefficient signs remain present. The original entropy identity is not proved or refuted by this reorganization.

Source: batch twelve's cyclotomic-rank-descent.md and the pinned upstream scalar-dense-assembly-finite-head-transfer-61.md. The classical Euler sums are DLMF 17.5.1 and 17.5.4. The prior fermionic grand-vacuum identity in scalar-grandcanonical-particle-hole-64.md has different rank weights and is not substituted for (6).

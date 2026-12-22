# Charged lower bound from the thermodynamic joining

For the corrected flux convention and the tangent response of [the mass comparison](response.md), we derive
$$
 \boxed{\ \beta_k=r_k\beta_0,\quad
 \alpha_{N,k}=\frac{2(-\beta_0)}{g}\tan\!\frac{\pi}{2N}\sin\!\frac{\pi k}{N}
 \quad(N\ge3).\ } \tag{1}
$$
Here $r_j=1-2\tan\theta\sin(\pi j/N)$ and $\theta=\pi/(2N)$. At $g=1$ the displayed normalization is literal, and at other $g$ use the dimensionful responses $\beta_k(g)=g\beta_k(1)$. This part allows $\beta_0=0$. The proof of strictness is separate.

## Input to this step

The following are the interfaces to the other parts of the argument. Each is needed for the stated deduction. The new derivations aim to replace the earlier conditional physical assumptions.

1. [Regulator](regulator.md), [arc](arc.md) and [response](response.md) give the ordered limits, $\alpha_{N,k}=(\beta_k-\beta_0)/g$ and the mass sign. At each fixed $Q$ the multiplier is $\eta_Q=Q^2/(p^2+Q^2)$, and each of the two legs of the common real packet has transform $\sqrt{\eta_Q}$. Its compact approximants converge in $L^2$ and hence in CAR norm. The band removal in (9)–(10) of [response](response.md) is after the thermodynamic limit.
2. After parity and spatial translation averaging and passage to a common local subsequence, for each charged tangent sequence write $\varphi_R,\varphi_P$ for its two even, color-averaged, locally normal chiral marginals. By (11) of [comparison](comparison.md) each minimizes the canonical energy. [Mixing](mixing.md) and [support](support.md) give reduction of $p_i=s(\varphi_i)$ by the actual current groups. With $M_i=p_i F^{**}p_i$ its reflected joining is
    $$
    \chi_Z(x,y)=q_{\varphi_R}(p_R x p_R,\mathcal J(p_P y p_P)),
    \quad q_\varphi(x,y)=\langle h_\varphi^{1/4} x h_\varphi^{1/4},h_\varphi^{1/4} y h_\varphi^{1/4}\rangle .
    \tag{2}
    $$
    By (3) of [comparison](comparison.md) and (13) of [support](support.md), $\mathcal J:M_P\to M_R$ is a normal unital completely positive map with $\varphi_R\mathcal J=\varphi_P$ and $\mathcal J(p_P b)=p_R b$ for all currents. The pairing is conjugate linear in the first variable. Simultaneous translation, parity and color invariance of the joining give covariance of $\mathcal J$ by nondegeneracy in the faithful corner.
3. Equations (12)–(15) of [comparison](comparison.md) give the broad winding and the trial $\beta_k\le r_k\beta_0$. The polar inequality of [response](response.md) gives $\beta_0\le0$ and a comparison independent of the trial's character. We use (16) of [comparison](comparison.md) for the normalized central part below.

## A winding eigenoperator for the joining

Take one generating chiral winding $u$ in a fixed interval. There are compact current unitaries $x_s$ on increasing intervals for which $u_s=x_su$ satisfies
$$
 \chi_Z(u_s,u_s)\longrightarrow \zeta^{\pm k},
 \qquad q_{\varphi_i}(u_s,u_s)\longrightarrow1 .
 \tag{3}
$$
This is the calibrated winding of (13) in [comparison](comparison.md), with its possible inverse orientation. The two canonical limits follow by the contraction inequality and their common upper bound one.

For $i=P,R$, write $v_i=p_i u p_i$, $u_{s,i}=p_i u_s p_i=x_{s,i}v_i$. These are contractions initially. The contraction bound for the symmetric realization in (2), or Cauchy–Schwarz in the two canonical norms, gives
$$
 |\chi_Z(u_s,u_s)|^2
 \le q_{\varphi_R}(u_{s,R},u_{s,R})\,q_{\varphi_P}(u_{s,P},u_{s,P})
 \le1 .
$$
Both canonical norms squared thus tend to one. Since
$$
 q_\varphi(w,w)\le\tfrac12\varphi(w^*w+ww^*),
$$
we have $\varphi_i(v_i^*v_i)=1$ and faithfulness gives $v_i^*v_i=p_i$. Hence $(1-p_i)u p_i=0$. Also $u^N$ is a current unitary up to phase by simple-current fusion. Forward invariance under $u$ therefore gives invariance under its inverse. Thus $v_i$ and $u_{s,i}$ are unitary on their corners. For a unitary $w$, $\|w h_\varphi^{1/2}-h_\varphi^{1/2}w\|_2^2=2(1-q_\varphi(w,w))$. The first entry $u_{s,R}$ in (2) can now be commuted through the half density at cost bounded by $\sqrt{2(1-q_{\varphi_R}(u_{s,R},u_{s,R}))}\,\|\mathcal J(u_{s,P})\|$ by Hilbert–Schmidt Cauchy–Schwarz, leaving
$$
 \zeta^{\pm k}
 =\lim_s\varphi_R(u_{s,R}^*\mathcal J(u_{s,P}))
 =\varphi_R(v_R^*\mathcal J(v_P)).
$$
The last equality uses the current multiplicative domain. A contraction with expectation of modulus one in a faithful state is that phase times the identity. We conclude
$$
 \mathcal J(v_P)=\zeta^{\pm k} v_R. \tag{4}
$$

## Two operations on one interval

Use [localization](localization.md) in $M_R$ for $C(x)=p_R x p_R$ and $D(x)=\mathcal J(p_P x p_P)$. On $e$ of that theorem write $C(\psi)=a\lambda(\psi)$, $D(\psi)=b\lambda(\psi)$ with $a>0$, $b$ real central. All equalities on $e$ mean compression. The ratio
$$
 z=e v_R\lambda(u)^*
$$
is an even unitary there. It commutes with the current algebra since the two unitaries implement the same spectral flow. It is translation invariant since $\tau_t u=w_tu$ with $w_t$ in the currents, and (6) of [localization](localization.md) identifies these transporters. Hence $z$ is central by the asymptotic commutation argument. Also $z^N=e$ since $u^N$ lies in the current algebra. On each central part $q_i$ with $z=\zeta^i$, the two winding coefficients relative to $\lambda$ are $\zeta^i$ and $\zeta^{i\pm k}$.

For any nonzero central subprojection $q\le q_i$ take a UCP projection of $qM_R$ onto $q\lambda(F(I))$ with $I$ containing the winding. Such a projection exists by injectivity of the local CAR factor, hyperfinite by finite-mode approximation. The restricted representation is faithful since $F(I)$ is a factor and the representation is nonzero and normal. Compose the projection with $qC$ and $qD$ and pull back by the inverse local isomorphism. These are honest local unital completely positive maps fixing $B(I)$. The projection is bimodular over its range and sends each central input to a scalar between its spectral bounds. Its normality is not required, as the two resulting maps are normal by the order bound in [the local operation theorem](local-operation.md). Applying that theorem on arbitrary joint spectral cuts gives
$$
 0\le a\le r_i,\qquad b\le r_{i\pm k}\quad\text{on }q_i .
$$
This step allows different central phases of the two operations. It would be incorrect to set $i=0$ just because one marginal came from a neutral modulus.

For $N\ge3$ all $r_j$ are nonnegative. Also $r_j r_l\le r_{j-l\bmod N}$. Indeed for $0<A\le B<\pi$ drawn from $\pi j/N$,
$$
 \sin A+\sin B-\sin(B-A)
 =\sin A\sin B\big(\tan(A/2)+\cot(B/2)\big)
 \ge 2\tan\theta\,\sin A\sin B .
$$
A zero angle gives equality directly. Consequently $ab\le r_k e$ in the central order. There is no need to bound the absolute value of $b$ by $r_{i\pm k}$.

## A realizable neutral comparison

When $e=0$ all primary diagonals of (2) vanish and the claimed lower bound follows from $\beta_0\le0$. Otherwise form the positive, generally unnormalized functional
$$
 \sigma(x)=\varphi_R(\lambda(x)),\qquad t=\sigma(1)=\varphi_R(e)>0 .
$$
This is even and invariant under translations and anchor color. Indeed (1)–(2) of [localization](localization.md) and simultaneous color covariance give invariance of $a,e$ and covariance of the normalized fields. The current identification gives $\sigma|_B\le\varphi_R|_B$. More precisely, by the central restriction argument (16) of [comparison](comparison.md),
$$
 e_{\rm ch}(\sigma/t)=e_* .
 \tag{5}
$$
Consequently its full canonical pairing is realized by a physical tangent sequence. The sector of that trial need not be known. By the two finite moduli in (12)–(13) of [response](response.md) its mass response is bounded below by $\beta_0$ even before choosing a neutral competitor.

For a real compact packet $y=\psi(f)$, (2) and the central coefficient bound give
$$
 \operatorname{Re}\chi_Z(y,y)
 \le r_k\,q_{\varphi_R}(\lambda(y),\lambda(y))
 \le r_k\,q_\sigma(y,y).
 \tag{6}
$$
The first inequality uses the same central factor on both sides of the symmetric embedding, with $C(y)=0$ off $e$. The second uses restriction to the represented CAR. For clarity, restrict the unnormalized state on $eM_R$ and its conjugate by $\exp(iu\lambda(y))$ along the unital representation $\lambda$ into that corner. Canonical affinity increases under restriction. The $u^2$ terms have the same ordinary second moment, leaving the inequality in (6). The normalization is $q_\sigma=tq_{\sigma/t}$. No faithfulness of $\sigma$ on the original algebra is required.

Apply (6) to the square-root mass filter at each fixed physical band by the norm approximation in input 1. The neutral comparison is independent of the band. With the physical minus sign and after band removal, every charged tangent response $f_Z$ satisfies
$$
 f_Z\ \ge\ r_k\,t\, f_{\rm can}(\sigma/t)
       \ \ge\ r_k\,t\,\beta_0
       \ \ge\ r_k\,\beta_0 .
$$
Taking the infimum and using input 3 proves (1). The result selects the entire profile for $N\ge3$ given the preceding lemmas, without assuming a finite list of physical phases or exchanging a finite-circle derivative with the bulk derivative. At $N=2$, $r_1=-1$ and the last positivity comparison does not apply.

## Rank two

A sign suffices for the sole required coefficient. For three Majoranas the $SU(2)_2$ net is the even CAR net. The generating winding is odd, representing its unique nontrivial Neveu–Schwarz simple current. These assertions also follow by the two summands $1$ and spin one of the three-fermion NS branching. For any odd $y$ on an interval containing $u$, one has $yu^*\in B$. The support reduction and (4) thus give
$$
 \mathcal J(p_P y p_P)=\mathcal J((p_P yu^*)v_P)
       =-(p_R yu^*)v_R=-p_R y p_R .
$$
Every real one-leg diagonal in (2) is nonpositive. Band removal gives $\beta_1\ge0$. The finite polar bound or the antisymmetric trial gives $\beta_1\le-\beta_0$. Thus if $A=-\beta_0>0$ then
$$
 A/g\le c_2=(\beta_1-\beta_0)/g\le2A/g .
$$
Since $\sin(\pi/2)=1$, this proves precisely the required shape and strict positivity. It does not need the further [earlier rank-two analysis][n2].

[n2]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/output/n2-result.md

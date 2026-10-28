# Persistence of every nontrivial scalar-pole layer

Date: 2026-10-28. Fifteenth continuation. This note proves nonvanishing statements for the **complete original signed array** and its Newton remainder. The device is an exact two-scalar specialization, not a numerical sample or a presumed saddle. Nonvanishing here does not assert a positive quadratic entropy.

## Setting

Keep the original variables (x,u,v,p), q=xuv/p, and transverse grading H=b+c+d for u^b v^c p^d. Let
\[
 D_m(x)=\prod_{a=2}^{m}(1-x^a),\qquad D_1=1,
\]
and retain the rank-independent Newton kernels from [newton-rank-assembly.md](newton-rank-assembly.md):
\[
 I_N=\sum_{\ell=0}^{N-1}\frac{B_\ell}{D_{N-\ell}}+(1-x)B_N.
 \tag{1}
\]
Here I_N is the original SU(N) index. Each transverse coefficient of B_ell is an integer scalar polynomial, and B_ell has no transverse degree below ell. For 0<=J<N put
\[
 R_{N,J}=\sum_{\ell=J}^{N-1}\frac{B_\ell}{D_{N-\ell}}+(1-x)B_N,
 \qquad M=N-J.
 \tag{2}
\]
The earlier work showed that D_M is a common denominator. This note shows that it is the **minimal** denominator and, more strongly, that no intermediate polar layer vanishes identically.

All rational-function and Laurent statements are coefficientwise in the original transverse grading. They do not evaluate the full four-variable index at a singular physical fugacity.

## An exact specialization of the physical array

Define sigma by first extracting v^0 and then p^0. The original support ensures that the p exponents are nonnegative after v^0 extraction. Thus sigma is a multiplicative specialization on the supported formal series. It sets the surviving letter to
\[
 f^{(2)}=x+u-xu,
 \qquad \operatorname{PE}[-f^{(2)}]
 =\frac{(1-x)(1-u)}{1-xu}.
 \tag{3}
\]
This operation is not the substitution of unrelated fugacities into q=xuv/p at an indeterminate point. It is the specified coefficient operation in the original chamber.

The exact U(n) integral at (3) is the Hall--Littlewood specialization of Hatsuda's deformed Schur formula, [arXiv:2503.03952v1, equations (30)--(35)](https://arxiv.org/html/2503.03952v1#S2.SS2):
\[
 I^{U,(2)}_n(x,u)
 =\sum_{\ell=0}^{n}
       \frac{u^\ell}{(u;u)_\ell(x;x)_{n-\ell}}.
 \tag{4}
\]
This formula is an imported exact identity, not a result claimed for this batch. To recall its specialization: the Macdonald norm factor at zero remaining nome is
\(\prod_{i=1}^{\ell(\lambda)}(1-x^{n-i+1})\), and
\(\sum_{\ell(\lambda)=\ell}u^{|\lambda|}=u^\ell/(u;u)_\ell\). Grouping the partition sum by its length gives (4).

The original scalar-normalized numerator is P_n=(x;x)_n PE[-g] I^U_n, where on this slice PE[-g]=(1-u)/(1-xu). Comparing (4) with the unique triangular Newton expansion of P_n proves the exact formula
\[
 \boxed{\quad
 \sigma B_\ell(x,u)
 =\frac{1-u}{1-xu}\frac{u^\ell}{(u;u)_\ell},
 \qquad \ell\ge0.
 \quad}
 \tag{5}
\]
This includes the algebraic zero-rank kernel. For ell>=1, the right side is equivalently
\(u^\ell/[(1-xu)\prod_{a=2}^{\ell}(1-u^a)]\), so its lowest u coefficient is exactly one. Formula (5) is rational in u but is an ordinary scalar polynomial at each u coefficient, in agreement with the full theorem.

Consequently
\[
 \boxed{\quad
 \sigma R_{N,J}
 =\frac{(1-x)(1-u)}{1-xu}
       \sum_{\ell=J}^{N}
       \frac{u^\ell}{(u;u)_\ell(x;x)_{N-\ell}},
 \qquad [u^J]\sigma R_{N,J}=\frac1{D_M(x)}.
 \quad}
 \tag{6}
\]
The second identity is valid also for J=0. It proves that every zero of D_M occurs with its full multiplicity in the complete formal remainder: a common denominator cannot be reduced when this one original transverse coefficient already has numerator one.

## A nonzero secondary residue detects each polar layer

Fix 2<=k<=M, a primitive kth root zeta, and
\[
 d=\lfloor M/k\rfloor,\qquad z=1-x/\zeta.
\]
For 0<=j<d write
\[
 C_{N,J;\zeta,j}=[z^{-(d-j)}]
          R_{N,J}(\zeta(1-z),u,v,p).
 \tag{7}
\]
These are the individual layers after all original source terms and signs have been assembled. Set
\[
 \nu=d-j\ge1,\qquad
 m=N-k\nu=J+(M\bmod k)+kj.
 \tag{8}
\]
In particular J<=m<=N-k.

**Theorem 1.** Every C in (7) is a nonzero transverse formal series. Except for the elementary cases specified below, its nonvanishing is witnessed by an exact second scalar residue:
\[
 \boxed{\quad
 [w^{-1}]\,\sigma C_{N,J;\zeta,j}(\eta(1-w))
 =\frac{(1-\zeta)(1-\eta)}
 {(1-\zeta\eta)\,m^2\,\nu!\,k^{2\nu}}\ne0.
 \quad}
 \tag{9}
\]
Here m>=2, eta is a primitive mth root, zeta*eta!=1, and w=1-u/eta. The notation means that the x Laurent coefficient is taken first; its rational u continuation is then expanded at eta.

**Proof.** In (6), every summand with ell<m is regular in u at eta. Every summand with ell>m has x-pole order
\[
 \left\lfloor\frac{N-\ell}{k}\right\rfloor\le\nu-1,
\]
and cannot contribute to the x coefficient z^{-nu}. The prefactor in (6) is jointly analytic and nonzero at (zeta,eta), by the chosen condition. Thus only ell=m contributes to the u pole of this x coefficient.

The normal leading coefficients of the two Pochhammer denominators are
\[
 [z^\nu](x;x)_{k\nu}\big|_{x=\zeta(1-z)}
       =\nu!k^{2\nu},
 \qquad
 [w](u;u)_m\big|_{u=\eta(1-w)}=m^2.
 \tag{10}
\]
For the first identity, the vanishing factors contribute k^nu nu!, while each of the nu complete nonzero residue blocks contributes k. The second identity is the same computation with one block. Since eta^m=1, the numerator u^m contributes one. This proves (9). No other signed term has a pole of this joint type, so the displayed value cannot be canceled by another term of (6).

A permissible eta always exists when m>=2, except possibly m=k=2. If m!=k, the orders already imply eta!=zeta^{-1}. If m=k>2, take eta=zeta; then zeta^2!=1.

If m=0 or m=1, equation (8) forces j=0. The highest layer is nonzero by [u^J] sigma R=1/D_M in (6). The same argument covers every j=0 exceptional case.

The only remaining case is m=k=2 with j>0. Equation (8) forces N=2q, J=0, j=1 and q>=2. The transverse vacuum is 1/D_N. Write
\[
 D_{2q}(-(1-z))=z^q A_q(z),\qquad
 A_q(0)=q!2^{2q-1}.
\]
For an even denominator index a, the logarithmic derivative at zero of its factor divided by z is -(a-1)/2; for an odd index it is -a/2. Summing a=2,...,2q gives
\[
 \frac{A_q'(0)}{A_q(0)}=-\frac{2q^2-1}{2}.
\]
Therefore
\[
 [z^{-(q-1)}]\frac1{D_{2q}(-(1-z))}
 =\frac{2q^2-1}{2A_q(0)}\ne0.
 \tag{11}
\]
This is a symbolic all-q calculation, not a sampled-rank test. The proof covers every layer of every nontrivial scalar root.

## Exact denominator after deleting specified layers

Let PP_1 be the complete scalar principal part at x=1. Subtracting it does not alter any coefficient in (7). Suppose t_zeta of the highest layers are then removed at each nontrivial scalar root, with 0<=t_zeta<=d. Principal parts at other roots are analytic at zeta, so they cannot change the remaining leading coefficient there. Theorem 1 consequently proves that the exact remaining pole order is
\[
 d-t_\zeta,
\]
not just an upper bound on that order. Its minimal scalar denominator, normalized to have constant term one, is
\[
 \boxed{\quad
 \prod_{\substack{\zeta\ne1\\ \operatorname{ord}\zeta\le M}}
 (1-x/\zeta)^{\lfloor M/\operatorname{ord}\zeta\rfloor-t_\zeta}.
 \quad}
 \tag{12}
\]
The regular polynomial part is retained throughout.

In particular, before any nontrivial-root layers are deleted, the minimal denominator of (1-PP_1)R_{N,J} is
\[
 E_M(x):=\frac{D_M(x)}{(1-x)^{M-1}}
       =\prod_{a=2}^M(1+x+\cdots+x^{a-1}),
 \qquad \deg E_M=\frac{M(M-1)}2.
 \tag{13}
\]
This denominator is detected on a boundary specialization of the exact array. That is sufficient for algebraic minimality of the complete formal series, but it does not turn that boundary specialization into an interior entropy theorem.

## Scope

The genuinely new deductions here are (5) as an identification of the complete Newton kernels on the exact slice, the layer-by-layer nonvanishing theorem with the joint normal coefficient (9), and exact denominator persistence after polar deletion. Formula (4) and the original Newton assembly are credited inputs.

None of these nonzero coefficients has been shown to carry black-hole-scale entropy. The full coefficient on an interior four-charge window can still suffer cancellation between its polar and regular pieces. The companion [optimal-scalar-detector-width.md](optimal-scalar-detector-width.md) uses the persistence theorem to settle the proposed short-shift, exact pole-clearing strategy, not to infer a physical signed lower bound.

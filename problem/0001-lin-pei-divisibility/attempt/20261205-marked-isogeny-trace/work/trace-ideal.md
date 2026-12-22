# The marked trace ideal

Fix \(c=24n\), \(n\ge 1\), and write \(Z_V=P(j)\) with \(j=q^{-1}+744+\cdots\). Set \(D=\dim V_n\) and \(d_n=12/\gcd(12,n)\). Lin–Pei's constant-term calculation gives \(D\equiv P(0)\pmod {24}\), so the [target](../../../problem.md) is \(12\mid nP(0)\). This concerns the Fourier constant of \(Z_V\) and the polynomial constant of \(P\), which can have different values. [Lin–Pei, §§2.1 and 3.1](https://arxiv.org/pdf/2112.10724#page=4)

## Finite trace

Use the affine coarse modular curve with its cusps removed. The map \(\pi_\ell:Y_0(\ell)\to Y(1)\) forgets a cyclic subgroup of order \(\ell\). Work over \(R=\mathbb Z_{(p)}\) with \((\ell,p)=(2,3)\) or \((3,2)\). Set \(A=R[j]\), \(B=R[t,t^{-1}]\), and \(d=\ell+1\). The integral Laurent models used here are specified by

| \(\ell\) | \(j(t)\) | \(\kappa_\ell\) |
| ---: | --- | ---: |
| 2 | \((t+256)^3/t^2\) | 256 |
| 3 | \((t+27)(t+243)^3/t^3\) | 189 |

Here \(t=(\eta(\tau)/\eta(\ell\tau))^{24/(\ell-1)}\). Clearing \(t^\ell\) gives a monic degree-\(d\) equation with constant term a unit of \(R\). Thus \(B\) is the finite free \(A\)-algebra given by that equation, with basis \(1,t,\ldots,t^{d-1}\). The algebra trace is the sum over the \(d\) choices of subgroup on the generic fiber, with multiplicities upon specialization. Primes in the denominators of the level have been excluded by the chosen base. [Explicit modular equations, Appendix E](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/SIGMA/2019/007/sigma19-007.pdf#page=15)

**Proposition.** The trace image is the ideal \((d,j)\subset A\). In both rows \(U_\ell=t+\kappa_\ell\) satisfies \(\operatorname{Tr}_\ell U_\ell=j\).

The trace of \(1\) is \(d\). The next-to-leading coefficient of the monic equation gives \(\operatorname{Tr}_2 t=j-768\) and \(\operatorname{Tr}_3 t=j-756\). This gives one inclusion. For the reverse one, specialize at \(j=0\). For level two the trace of any Laurent polynomial \(g\) becomes \(3g(-256)\). For level three it becomes \(g(-27)+3g(-243)\). Both arguments are units at two and are congruent modulo eight, so the latter trace is congruent to \(4g(-243)\pmod 8\). The formulas also hold on the nonreduced fibers by taking the trace of multiplication on each primary block. This proves the proposition.

Consequently Lin–Pei is equivalent to integral lifts \(\operatorname{Tr}_\ell G_\ell=nP\) at both levels. One can change a lift by any element of the trace kernel. The scalar reconstruction

\[
U_\ell\,n\frac{P(j)-P(0)}j+\frac{nP(0)}d
\]

already exhibits why a geometric or VOA construction of the last summand matters. In particular no integral universal multiplier has trace one. The conjectural field-theory correspondence is not required for the trace calculation.

## The coordinate selected by a subgroup

There is an actual coordinate operation behind the proposal to insert stress on this cover. In a Weierstrass model let \(x_C\) be the \(x\)-coordinate of any nonzero generator of the marked subgroup. The two generators for \(\ell=3\) are negatives and have the same \(x\). Under a change \(x=u^2x'+r\), the chosen \(x_C\) transforms by the same affine rule, so \(x-x_C\) cancels the translation. The abscissas obey, respectively,

\[
4x^3+b_2x^2+2b_4x+b_6=0,\qquad
3x^4+b_2x^3+3b_4x^2+3b_6x+b_8=0 .
\]

The first follows by imposing \(2y+a_1x+a_3=0\), and the second is the third division polynomial. Their leading coefficients are units at the respective working primes. Vieta's formula gives \(\sum_C x_C=-b_2/4\) and \(-b_2/3\). In either case the arithmetic **mean** is \(-b_2/12\). The cover gives an integral origin for \(x\), while taking its normalized mean restores the original denominator. This check does not produce a scalar VOA amplitude. [Division polynomials, §2](https://www.numdam.org/item/JTNB_2014__26_3_595_0.pdf#page=4) · [Earlier stress extension, equations (3)–(6)](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/modular-stress-extension.md)

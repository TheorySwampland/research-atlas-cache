# Integer kernel descent for the complete mixed source

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 9. This note uses the new [complete mixed-coordinate theorem](complete-mixed-coordinates.md) to apply coefficient arithmetic to the entire original source. It retains the physical, exterior and secondary contributions, both coefficient extractions and the original scalar `c`. The read-only source is still pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`.

The new coefficient identities replace the large first-extraction kernel by smaller integer polynomials, with explicit integral coefficient remainders. The dyadic identity strengthens the preceding coefficient pairing by giving the surviving coefficients in closed form. The ternary identity identifies both surviving classes. Neither identity makes an uncontrolled observed remainder integral.

## 1. Apply the kernel to the entire source

Put `N=2h`, where `h=nm` and the original auxiliary prime satisfies `m>max(2n,3)`. Use the actual one-dual matrices of the companion theorem,

\[
\mathcal C_a(y)=\sum_{k=0}^{a}B^C_{a,k}\,y^{a-k}(1-y)^{2k-N},
\qquad
\mathcal R_a(y)=\sum_{k=0}^{a}B^R_{a,k}\,y^{a-k}(1-y)^{2k-N}.
\tag{1}
\]

Both series already include one original `c`. Their integer coordinate changes preserve the original matrix lattices; in particular `B^C_{a,a}=c C_{a,0}` and `B^R_{a,a}=c R_{a,0}` in the source's uncleared matrix notation. Define the complete observed coefficients

\[
\mathcal T_s=
\sum_{\substack{a+b=N\\0\le k\le a,
\ 0\le l\le b\\k+l=s}}
\operatorname{Tr}_H(B^C_{a,k}B^R_{b,l}),
\quad 0\le s\le N,
\qquad
\mathcal D_0=\sum_{a+b=2N}
\operatorname{Tr}_H(B^C_{a,a}B^R_{b,b}).
\tag{2}
\]

The exact scalar is

\[
\boxed{\mathcal E:=c^2\frac{E_0}{m}
=\sum_{s=0}^{N-1}K_s\mathcal T_s-\mathcal D_0,
\qquad K_s=\binom{4h-s-1}{s}.}
\tag{3}
\]

The coefficient at `s=N` is zero. There is no restriction to the physical grade `a=b=h`. The whole second coefficient `D_0` has the fixed-top expression and both boundary families already obtained in [the complete second-source theorem](complete-second-source.md).

For a polynomial `f(z)`, write `T[f]=sum_s [z^s]f T_s`. Equation (3) can then be written `E=T[K]-D_0`. This is only a convenient linear notation for the existing finite observed source; it does not discard its original state or matrix marks.

## 2. A recurrence identifies the whole kernel

Define integer polynomials

\[
F_0(z)=0,\quad F_1(z)=1,\quad
F_{r+1}(z)=F_r(z)+zF_{r-1}(z).
\]

Induction using Pascal's identity gives

\[
F_r(z)=\sum_{j=0}^{\lfloor(r-1)/2\rfloor}
\binom{r-j-1}{j}z^j,
\qquad \boxed{K(z)=F_{4h}(z).}
\tag{4}
\]

For two independent variables, let

\[
U_0(t,d)=0,\quad U_1(t,d)=1,\quad
U_{r+1}(t,d)=tU_r(t,d)-dU_{r-1}(t,d).
\]

The same induction gives

\[
U_r(t,d)=\sum_{j=0}^{\lfloor(r-1)/2\rfloor}
\binom{r-j-1}{j}(-d)^j t^{r-j-1-j}.
\tag{5}
\]

These are polynomial identities over `Z`; no division of an operator or source relation is involved. Set

\[
A=\begin{pmatrix}1&z\\1&0\end{pmatrix},\qquad
L_r(z)=\operatorname{Tr}(A^r).
\]

Cayley--Hamilton on `A^b`, whose determinant is `(-z)^b`, proves

\[
\boxed{F_{br}(z)=F_b(z)U_r(L_b(z),(-z)^b).}
\tag{6}
\]

For example, this follows by applying the characteristic recurrence of `A^b` to the lower-left entry of `(A^b)^r`; its initial values are zero and `F_b`. Thus (6) holds for every positive `b,r`, without a finite-parameter extrapolation.

## 3. Exact dyadic descent with a retained fourfold remainder

Suppose `h` is odd, the branch relevant to the full two-primary target. The exact step-four data are

\[
F_4(z)=1+2z,\qquad L_4(z)=1+4z+2z^2=1+2w,
\qquad w=2z+z^2.
\tag{7}
\]

For `e>=0`, define the explicitly integral polynomial

\[
A_e(w)=\sum_{j=1}^{e}4^{j-1}\binom ej(w+w^2)^j,
\qquad A_0=0.
\tag{8}
\]

The identity `(1+2w)^2=1+4(w+w^2)` gives

\[
(1+2w)^{2e}=1+4A_e(w).
\tag{9}
\]

In (5) with `r=h`, every exponent `h-1-2j` is even. Substituting (9) in (6) therefore proves the exact integer polynomial identity

\[
\boxed{F_{4h}(z)=(1+2z)F_h(-z^4)+4R_{4,h}(z),}
\tag{10}
\]

\[
R_{4,h}(z)=(1+2z)
\sum_{j=0}^{(h-1)/2}
(-z^4)^j\binom{h-j-1}{j}
A_{(h-1-2j)/2}(2z+z^2).
\tag{11}
\]

The remainder has integer coefficients and degree at most `2h-1`. Formula (11), rather than division of an unknown source value by four, specifies its numerator. In particular,

\[
\begin{aligned}
K_{4j}&\equiv(-1)^j\binom{h-j-1}{j}\pmod4,\\
K_{4j+1}&\equiv2(-1)^j\binom{h-j-1}{j}\pmod4,\\
K_{4j+2}&\equiv K_{4j+3}\equiv0\pmod4.
\end{aligned}
\tag{12}
\]

The first line gives a closed smaller kernel for the surviving class. The previous physical calculation had kept `K_{4j}` itself. Applying (10) to the complete source gives

\[
\boxed{
\mathcal E=
\sum_{j=0}^{(h-1)/2}(-1)^j\binom{h-j-1}{j}
\bigl(\mathcal T_{4j}+2\mathcal T_{4j+1}\bigr)
-\mathcal D_0+4\mathcal T[R_{4,h}].}
\tag{13}
\]

The `T_{4j+1}` term remains. For the isolated physical component, an additional same-grade adjunction made its two ordered cross traces equal and supplied another factor two. The complete `C/R` mixed trace has different grade and reflection placements; that physical argument does not identify its two matrix families. Equation (13) makes no such replacement.

## 4. Exact ternary descent with both surviving classes

Suppose `h=1 mod 3`, the prime branch already used for the actual sparse source. Put

\[
q=(4h-1)/3.
\]

The step-three matrix has trace `1+3z` and determinant `-z^3`. Applying its characteristic recurrence to the subsequence `F_{3r+1}` yields the exact identity

\[
F_{3q+1}(z)=U_{q+1}(1+3z,-z^3)
-zU_q(1+3z,-z^3).
\tag{14}
\]

Indeed the two initial values are `F_1=1` and `F_4=1+2z`; the right side has these values and the same step-three recurrence. Define

\[
B_e(z)=\sum_{j=1}^{e}3^{j-1}\binom ej z^j,
\qquad B_0=0,
\qquad (1+3z)^e=1+3B_e(z).
\tag{15}
\]

Substitution in (5) proves

\[
\boxed{F_{4h}(z)=F_{q+1}(z^3)-zF_q(z^3)+3R_{3,h}(z),}
\tag{16}
\]

\[
\begin{aligned}
R_{3,h}(z)={}&
\sum_{j=0}^{\lfloor q/2\rfloor}
\binom{q-j}{j}z^{3j}B_{q-2j}(z)\\
&-z\sum_{j=0}^{\lfloor(q-1)/2\rfloor}
\binom{q-j-1}{j}z^{3j}B_{q-1-2j}(z).
\end{aligned}
\tag{17}
\]

Again the remainder is integral, with degree at most `2h-1`. This gives the complete ternary source decomposition

\[
\boxed{
\begin{aligned}
\mathcal E={}&
\sum_{j=0}^{\lfloor q/2\rfloor}\binom{q-j}{j}\mathcal T_{3j}
-\sum_{j=0}^{\lfloor(q-1)/2\rfloor}
\binom{q-j-1}{j}\mathcal T_{3j+1}\\
&-\mathcal D_0+3\mathcal T[R_{3,h}].
\end{aligned}}
\tag{18}
\]

In particular, the class `s=2 mod 3` has a threefold coefficient, while both other classes and the entire second extraction survive. The second sum has a minus sign. This descent uses the complete coordinate theorem and is distinct from the paired-endpoint `Q_s` construction in the earlier twisted functional.

## 5. The complete original-cost statement

Write `E_2` for the first sum minus `D_0` in (13), and `E_3` for the first two sums minus `D_0` in (18). Let `lambda_s` be any valid lower bound for the valuation of the **complete observed** `T_s`, after collecting its actual source contributions. These bounds may be negative. For example, costs of the original matrices give

\[
v_\pi(\mathcal T_s)\ge\lambda_s^{\rm map}:=
\min_{\substack{a+b=N\\k+l=s}}
\{-d(B^C_{a,k})-d(B^R_{b,l})\},
\tag{19}
\]

One may take `lambda_s=lambda_s^map`, or use a stronger bound obtained after collecting the full numerator. Here `d(M)` is the least signed exponent clearing the actual matrix on the original `H` lattice, and zero terms are omitted. No inverse Gram for a high neutral grade appears.

For `rho_p=v_pi(p)`, the exact decompositions imply

\[
\boxed{
\begin{aligned}
v_\pi(\mathcal E)&\ge
\min\{v_\pi(\mathcal E_2),
2\rho_2+\min_s(v_\pi([z^s]R_{4,h})+\lambda_s)\},\\
v_\pi(\mathcal E)&\ge
\min\{v_\pi(\mathcal E_3),
\rho_3+\min_s(v_\pi([z^s]R_{3,h})+\lambda_s)\}.
\end{aligned}}
\tag{20}
\]

Each line is used on its stated prime branch. Keeping `E_p` as a single collected numerator permits cancellations between the first and second extractions; the bound does not split them prematurely.

Under the original literal finite-map hypothesis `c K_{a,i}` integral on the required original carrier, every traced matrix used to recover (1) is integral. The coordinate changes are integer, so all `T_s` and both coefficient remainders in (20) are integral. Only under that premise, or another sufficient actual observed bound, do the equalities specialize to

\[
\mathcal E\equiv\mathcal E_2\pmod{4R},\qquad
\mathcal E\equiv\mathcal E_3\pmod{3R}.
\tag{21}
\]

The original scalar `c^2` has not been cancelled. The surviving `E_p` is not proved to vanish, and no uniform conductor is supplied. The second coefficient's two boundary families, its endpoint `c I_H`, the canonical state tuple and both original comparison records all remain. These are arithmetic reductions of the whole actual mixed source, not a declaration that a coefficient-divisible state is a native circle.

## 6. The full constant coordinate has a character evaluation

The companion theorem identifies the actual lowest coordinate as
`T_0=c^2 D sum_(a+b=2h) d_a alpha_b`, where `d_a=dim U_a` and
`alpha_a=Tr_(U_a) r`. Its two grade variables must be convolved before taking
the constant coefficient. This term has a useful exact residue when the
allowed auxiliary prime additionally satisfies `m=1 mod 4`.

Let `chi(q)=Z_V(q)=q^(-n) sum_j dim(V_j) q^j` be the normalized seed
character. The actual cycle and reflection traces, as used in
[the ordinary reflected-current calculation](reflected-current-trace.md),
give

\[
\chi_U(q)=\frac{\chi(q)^m+(m-1)\chi(q^m)}m,
\qquad
\chi_r(q)=\chi(q)\chi(q^2)^{(m-1)/2},
\qquad
\sum_{a+b=2h}d_a\alpha_b=[q^0](\chi_U\chi_r).
\tag{22}
\]

For `m=1 mod 4`, the first expression is `chi^m` modulo four.
Integral Laurent series satisfy `chi(q^2)=chi(q)^2 mod 2`; raising two
series congruent modulo two to an even exponent makes them congruent
modulo four. Since `(m-1)/2` is even, `chi_r=chi^m mod 4` as well.
Apply the already accepted character-polynomial congruence to the actual
tensor power `V^(tensor 2m)`: its normalized character is `P_V(j)^(2m)`,
so its constant coefficient is `P_V(0)^(2m)=D^(2m) mod 24`.
It follows that

\[
\boxed{\sum_{a+b=2h}d_a\alpha_b\equiv D^2\pmod4,
\qquad \mathcal T_0\equiv c^2D^3\pmod{4c^2R}
\quad(m\equiv1\pmod4).}
\tag{23}
\]

The inherited character congruence is part of the fixed
[source reduction](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/output/result.md),
not an assumption of the target divisibility. Equation (23) therefore
evaluates the full constant-label coordinate using only established
character data. The original factor `c^2` stays in the displayed ideal.

This coordinate detects the parity of `D`, but its dyadic residue alone
loses the case `D=2 mod 4`, since then `D^3=0 mod 4`. Thus the remaining
Casimir coordinates and second extraction must retain the second bit;
they cannot be replaced by the constant coordinate. This is a statement
about the actual whole-source coordinate, not an example with a
synthetic character.

## 7. Verification and use

The [small symbolic checker](../script/check-complete-kernel-descent.py) verifies the universal companion-matrix characteristic identity, its step-three and step-four data, the recurrence initial conditions used in (6) and (14), and the exact polynomial factors behind (9) and (15). The all-index proofs are the recurrences and binomial expansions displayed above. No VOA examples, rank fixtures, prime scan or separate independent review are used for this note.

The immediate remaining task is to estimate the collected `E_2` and `E_3` using the actual Casimir traces and the already compressed second coefficient. Formula (13) identifies precisely which full-source observations must participate in a dyadic cancellation, while (18) does the same at three. Their retained remainders quantify the cost of using these reduced tests when the actual maps are not integral at the original normalization.

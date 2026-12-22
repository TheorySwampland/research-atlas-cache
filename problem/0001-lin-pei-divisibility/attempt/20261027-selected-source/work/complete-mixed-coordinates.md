# Integral coordinates for the entire mixed coefficient

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 9. This note starts from the entire original mixed source, including all positive charged levels, rather than from its ordinary physical summand. The read-only source is fixed at `adaae4f7dae63e75d0921576afbdae399a83a47b`; its [complete mode carrier](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-exterior-norm-return.md#actual-complete-mode-carrier) fixes every grade, reflection and original dual insertion used below.

The complete first and second coefficient extractions admit the same integral matrix coordinates on the original charged top. Their first kernel is exactly the binomial kernel previously available only for the physical square. Thus its coefficient arithmetic now acts on the full physical/exterior/secondary scalar. The coordinates also are actual uncontracted Casimir traces; their construction needs neither an inverse neutral Gram matrix nor a half projector. This does not yet prove the valuation required by Lin–Pei.

## 1. Original matrices and their actual adjunction

Put

\[
N=2h,
\qquad \epsilon=(-1)^h,
\qquad H=P^+_h,
\qquad D=\dim H,
\qquad c=\pi^\delta.
\]

Keep the original charged primary bases \(u_k,v^j\), paired by the invariant form, and the physical neutral reflection \(r\). For every neutral grade \(a\ge0\) and integer \(i\), define

\[
\begin{aligned}
(cK_{a,i})_{jk}
&=\epsilon(cv^j)_{N-a+i-1}(u_k)_{a-i-1}|_{U_a},\\
\mathbf C_{a,i}&=c\operatorname{Tr}_{U_a}K_{a,i},
&\mathbf R_{a,i}&=c\operatorname{Tr}_{U_a}(rK_{a,i}).
\end{aligned}
\tag{1}
\]

For \(i<0\), the rightmost mode in (1) lands in \(P^+_{h+i}=0\), so both matrices are zero. For positive \(i\), (1) is the literal original charged-level path. Extending its index for a field identity does not enlarge the integral premise needed for the final formula: only original indices will be used to reconstruct its coordinates.

Let \(\sigma\) be the charged reflection over the coefficient field, and put \(F_{jk}=B(u_j,\sigma u_k)\). On \(H\otimes U_a\), use the form \(F\otimes B_{U_a}\). It is symmetric and nondegenerate; it is not assumed integral or unimodular. Write \(\dagger_F\) for its top adjoint. The actual primary adjunction gives

\[
\boxed{
(cK_{a,i})^\dagger=r(cK_{a,i})r,
\qquad
\mathbf C_{a,i}^{\dagger_F}=\mathbf C_{a,i},
\qquad
\mathbf R_{a,i}^{\dagger_F}=\mathbf R_{a,i}.}
\tag{2}
\]

Indeed, set \(p=N-a+i-1\), \(q=a-i-1\), so \(p+q=N-2\). The two primary adjunction signs cancel, and

\[
((cK_{a,i})^\dagger)_{jk}
=\epsilon\sum_{l,t}(F^{-1})_{jl}F_{tk}
(u_l)_p(cv^t)_q
=(r(cK_{a,i})r)_{jk}.
\]

Here \(\sigma u_k=\sum_tF_{tk}v^t\) and
\(\sigma v^j=\sum_l(F^{-1})_{lj}u_l\). Partial trace over \(U_a\) is invariant under its adjunction and under conjugation by \(r\), proving the second identity in (2). For the third, apply adjunction to the whole product \(r(cK_{a,i})\). This field proof introduces no transpose into the final reconstruction and makes no assertion that \(F^{-1}\) is integral.

## 2. A finite-difference proof of the palindromic numerator

For either choice \(\mathbf A=\mathbf C\) or \(\mathbf A=\mathbf R\), fix \(a\) and write \(A_i=\mathbf A_{a,i}\). The original two orders of the mode product give

\[
\boxed{
A_i-A_{2a-N-i}=G_a(i),\qquad \deg_iG_a<N.}
\tag{3}
\]

Every coefficient of \(G_a\) is an actual neutral singular trace. More precisely, define

\[
\begin{aligned}
(M^C_{a,l})_{jk}
&=\epsilon\operatorname{Tr}_{U_a}o((cv^j)_lu_k),\\
(M^R_{a,l})_{jk}
&=\epsilon\operatorname{Tr}_{U_a}(r\,o((cv^j)_lu_k)).
\end{aligned}
\]

Then

\[
G_a(i)=\sum_{l=0}^{N-1}\binom{N-a+i-1}{l}M^{A}_{a,l}.
\tag{4}
\]

To see the original order and sign, put \(i^*=2a-N-i\). The reflected top transpose of the reversed block has original mode order \(\epsilon(u_k)_q(cv^j)_p\). Subtracting it from (1) gives \(\epsilon[(cv^j)_p,(u_k)_q]\), whose commutator is (4). After taking either of the two traces, (2) removes that top transpose exactly. The state in its \(l\)-term has weight \(N-l-1\); terms \(l\ge N\) vanish. Thus (3) includes the full singular polynomial, including its vacuum term, and its original reverse branch.

Define, for every integer \(j\),

\[
P_j=\sum_{t=0}^{N}(-1)^t\binom Nt A_{j-t}.
\]

Because \(N\) is even, substituting \(t=N-r\) and then (3) gives

\[
\begin{aligned}
P_{2a-j}
&=\sum_{r=0}^{N}(-1)^r\binom Nr A_{2a-N-(j-r)}\\
&=P_j-\sum_{r=0}^{N}(-1)^r\binom Nr G_a(j-r)
=P_j.
\end{aligned}
\tag{5}
\]

The last equality is the vanishing of an \(N\)-th difference of a polynomial of degree less than \(N\). Since \(A_i=0\) for \(i<0\), one has \(P_j=0\) for \(j<0\). Equation (5) then gives \(P_j=0\) for \(j>2a\). Consequently

\[
\boxed{
\mathbf A_a(y):=\sum_{i\ge0}\mathbf A_{a,i}y^i
=\frac{P^A_a(y)}{(1-y)^N},
\qquad
P^A_a(y)=y^{2a}P^A_a(y^{-1}),
\qquad \deg P^A_a\le2a.}
\tag{6}
\]

This proves the numerator statement directly with finite integer sums. It does not divide a reflected state relation by two. In particular, all the original positive-level partners are encoded, rather than discarded.

There is also a useful support observation behind (5). In the first extraction \(a+b=N\), \(i+j=N\), the two reversed levels satisfy
\((2a-N-i)+(2b-N-j)=-N\). They cannot both be nonnegative. Thus direct commutator expansion has no product of two reversed branches. Formula (6) collects this support structure globally and avoids keeping a separate case list of the surviving branches.

## 3. Two-way integer reconstruction on the original carrier

The palindromic polynomials of degree at most \(2a\) have the following integral basis:

\[
y^{a-k}(1-y)^{2k},\qquad 0\le k\le a.
\]

Each polynomial is palindromic of degree \(2a\). Ordered by its lowest exponent \(a-k\), its coefficient at that exponent is one. Successively matching the coefficients of \(y^0,\ldots,y^a\) therefore gives an integer triangular inverse. Define the original top matrices \(B^A_{a,k}\) by

\[
\boxed{
\mathbf A_a(y)=\sum_{k=0}^{a}
B^A_{a,k}\,y^{a-k}(1-y)^{2k-N}.}
\tag{7}
\]

The forward and inverse coefficient formulas are both integral:

\[
\boxed{
\mathbf A_{a,i}
=\sum_{k=\max(0,a-i)}^{a}
(-1)^{i-a+k}\binom{2k-N}{i-a+k}B^A_{a,k},}
\tag{8}
\]

\[
\boxed{
B^A_{a,k}
=\sum_{i=0}^{a-k}(-1)^{a-k-i}
\left[
\binom{N-2k-1}{a-k-i}
-\binom{N-2k-1}{a-k-i-1}
\right]\mathbf A_{a,i}.}
\tag{9}
\]

All binomials with negative upper entries have their usual integral meaning, and a binomial with lower entry \(-1\) is zero. Formula (9) also follows by substituting the formal inverse of \(z=y/(1-y)^2\); the displayed difference of two binomials is the integer form of the resulting coefficient. The triangular basis proof is an independent explanation of integrality, so no Lagrange coefficient denominator is retained or cancelled in the lattice statement.

In particular,

\[
\boxed{
B^A_{a,a}=\mathbf A_{a,0},\qquad
\sum_{i\ge0}R\mathbf A_{a,i}
=\sum_{i=0}^{a}R\mathbf A_{a,i}
=\sum_{k=0}^{a}RB^A_{a,k}.}
\tag{10}
\]

The equality concerns the actual generated matrix lattices, without saturation. For the entire first extraction, \(0\le a\le N\), so every reconstruction input in (9) already satisfies \(0\le i\le a\le N\) and belongs to the original complete carrier. For the second extraction only \(B^A_{a,a}\) is used, so its only input is the original level \(i=0\), even for \(N<a\le2N\). There is no enlargement of the original source range.

## 4. These coordinates are actual uncontracted Casimir traces

Before contracting the charged top matrix indices, put

\[
C_d^{jt}=(cv^j)_{N-d-1}u_t,
\qquad
\mathsf E_0^{jt}=C_0^{jt},
\qquad
\mathsf E_k^{jt}=
\sum_{d=k+1}^{2k}\binom{k-1}{d-k-1}C_d^{jt}\quad(k\ge1).
\tag{11}
\]

Use the same \(\mathsf O_k^{jt}\) as in the [integral \(E/O\) coordinate decomposition](integral-reflection-block.md), with \(\mathsf O_0^{jt}=C_1^{jt}\). This last state need not vanish before the charged top indices are contracted.

For either of the original trace functionals
\(\tau_a(x)=\operatorname{Tr}_{U_a}o(x)\) or
\(\tau_a^r(x)=\operatorname{Tr}_{U_a}(r\,o(x))\), ordinary invariant-form adjunction gives

\[
\tau(C_d^{jt})=(-1)^d\sum_{e=1}^{d}\binom{d-1}{e-1}\tau(C_e^{jt})
\quad(d\ge1).
\tag{12}
\]

For the marked functional, take the adjoint of the entire product and then use trace cyclicity and \(r^\dagger=r\); no commutation of \(r\) with a Casimir is required. Thus the generating trace series is invariant under \(t\mapsto-t/(1+t)\). Its exact integral decomposition in \(u=t^2/(1+t)\) has zero odd part:

\[
\tau(\mathsf O_k^{jt})=0\quad(k\ge0).
\tag{13}
\]

These are actual zero scalars over the characteristic-zero coefficient field, not a division of an integral state relation.

The ordinary two-point OPE, with the reflection left in its original position, gives its expansion at \(y=1\):

\[
\mathbf A_a(y)_{jt}
=y^a(1-y)^{-N}
\sum_{d\ge0}\epsilon\tau(C_d^{jt})
\left(\frac{1-y}{y}\right)^d.
\tag{14}
\]

Indeed, \(\epsilon\operatorname{Tr}_{U_a}(Y(cv^j,1)Y(u_t,y))\), with the same optional left mark \(r\), has original mode expansion \(y^{-a}\mathbf A_a(y)_{jt}\). The collision expansion is \(Y(Y(cv^j,1-y)u_t,y)\), giving exactly (14). This is the usual formal rationality/associativity identity; it does not move the mark through a field.

Substitute (13) and
\(u=((1-y)/y)^2/(1+(1-y)/y)=(1-y)^2/y\) into (14). Comparing with the unique expansion (7) proves

\[
\boxed{
(B^C_{a,k})_{jt}=\epsilon\operatorname{Tr}_{U_a}o(\mathsf E_k^{jt}),
\qquad
(B^R_{a,k})_{jt}=\epsilon\operatorname{Tr}_{U_a}(r\,o(\mathsf E_k^{jt})).}
\tag{15}
\]

For \(k>a\), both traces in (15) are zero. This is a traced statement, including the uncontracted original top indices; it does not claim zero action on every charged module. In particular, if \(d_a=\dim U_a\) and \(\alpha_a=\operatorname{Tr}_{U_a}r\), the lowest coordinates are

\[
\boxed{B^C_{a,0}=c\,d_aI_H,
\qquad B^R_{a,0}=c\,\alpha_aI_H.}
\tag{16}
\]

The scalar \(\epsilon\) in (15) cancels the original primary vacuum pairing sign. Every matrix still contains exactly one original \(c\).

## 5. One formula for the complete physical/exterior/secondary scalar

Let

\[
\mathcal D_1=
\sum_{\substack{a+b=N\\i+j=N}}
\operatorname{Tr}_H(\mathbf C_{a,i}\mathbf R_{b,j}),
\qquad
\mathcal D_0=
\sum_{a+b=2N}\operatorname{Tr}_H(\mathbf C_{a,0}\mathbf R_{b,0}).
\]

The original complete evaluator is
\(c^2E_0/m=\mathcal D_1-\mathcal D_0\).
In the first sum, substitute (7) for both factors. If \(s=k+l\le a+b=N\), its required scalar coefficient is

\[
[y^N]y^{N-s}(1-y)^{2s-2N}
=[y^s](1-y)^{2s-2N}
=\begin{cases}
\binom{2N-s-1}{s},&0\le s<N,\\
0,&s=N.
\end{cases}
\tag{17}
\]

The second case is \([y^N]1=0\), since \(N>0\). No endpoint has been discarded to obtain it. Define \(K_s=\binom{2N-s-1}{s}\) for \(s<N\), and \(K_N=0\). We obtain

\[
\boxed{
\begin{aligned}
c^2\frac{E_0}{m}
={}&\sum_{a+b=N}\sum_{k=0}^{a}\sum_{l=0}^{b}
K_{k+l}\operatorname{Tr}_H(B^C_{a,k}B^R_{b,l})\\
&-\sum_{a+b=2N}
\operatorname{Tr}_H(B^C_{a,a}B^R_{b,b}).
\end{aligned}}
\tag{18}
\]

Equation (18) is the entire \(c^2(\mathcal P+\mathcal O+2\Psi)\), including every original charged level and both coefficient extractions. It is not only the physical equal-grade square. The second line is exactly the [complete second-source scalar](complete-second-source.md) from the preceding batch, so its retained finite-top polynomial/boundary formula can be inserted without changing any mark or endpoint.

The first kernel is now the same
\(K_s=\binom{4h-s-1}{s}\)
that appeared previously in the physical Casimir formula. Its binary and ternary arithmetic therefore applies to the **complete** mixed source. If

\[
T_s=\sum_{\substack{a+b=N\\k+l=s}}
\operatorname{Tr}_H(B^C_{a,k}B^R_{b,l}),
\]

then (18) reads \(c^2E_0/m=\sum_{s<N}K_sT_s-\mathcal D_0\). For example \(T_0=c^2D\sum_{a+b=N}d_a\alpha_b\), in agreement with the full constant-label physical plus secondary row of the original source. It is not merely \(c^2D^2\alpha_h\).

## 6. What the integral reconstruction gives arithmetically

All matrices in (7) are actual \(F\)-self-adjoint matrices, since (9) is an integer linear combination of (2). The relevant lattice and the form are the original ones. If \(d(A)\) denotes the least signed exponent such that \(\pi^{d(A)}A\) is integral on the original \(H_R\), (10) yields the exact equality of best uniform costs

\[
\boxed{
\max_{k\le a}d(B^A_{a,k})
=\max_{0\le i\le a}d(\mathbf A_{a,i})
=\sup_{i\ge0}d(\mathbf A_{a,i}).}
\tag{19}
\]

For \(a\le N\), replacing the supremum by the entire original finite range \(0\le i\le N\) leaves the same value. This is an equality of generated matrix lattices, so it preserves negative as well as positive costs. No Gram denominator or factorial has been added.

A direct sufficient scalar bound from (18) is

\[
\boxed{
v_\pi\!\left(c^2E_0/m\right)\ge
\min\left\{v_\pi(\mathcal D_0),
\min_{\substack{a+b=N,\ k\le a,\ l\le b\\k+l<N}}
\left[v_\pi(K_{k+l})-d(B^C_{a,k})-d(B^R_{b,l})\right]
\right\}.}
\tag{20}
\]

The whole numerator in (18) may be evaluated before taking its valuation; doing so retains any further source cancellation. Stronger trace-ideal estimates can use the simultaneous actual adjunction (2). The reconstruction concerns traced matrices and their scalar evaluator. It does not by itself imply integrality of every untraced \(cK_{a,i}\), of charged reflection, or of the canonical state representatives.

Likewise, coefficient divisibility alone does not allow a term with an unknown negative trace valuation to be removed. Any modular use of \(K_s\) must retain the exact integer remainder with its actual signed costs. The original normalized tuple, its physical/exterior/secondary records and its \(10h/16h\) state-comparison costs remain fixed. Equation (18) evaluates their complete scalar together; it is not an unrecorded modification of one row.

The remaining problem is now an arithmetic statement about the simultaneous original Casimir trace matrices in (15), their complete weighted numerator in (18), and the actual second-source boundaries. The universal divisibility target is not asserted.

## Necessary coefficient verification

The companion checker verifies the two-way triangular transform (8)–(9) with a formal indeterminate \(M=N-2a\), rather than fitting VOA parameters. It also checks the convolution kernel as a polynomial identity in formal \(N\), including the exact zero endpoint separately. These are necessary algebraic sign and coordinate checks; the all-index proofs are the finite-difference argument, integral triangular basis and coefficient extraction above. There is no new VOA-family scan or separate independent-review task.

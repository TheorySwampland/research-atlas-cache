# Finite endpoint criterion and its original Gram obstruction

**Second-batch update (2026-10-29 UTC).** The additional full normal-product collision rows in [source-relation.md](source-relation.md) give an explicit original primitive for \(W_n-\beta_nq_\omega\). Hence physical grading alone already implies \(\chi(W_n)=0\) in this source. The finite Hasse implications below remain valid but are superseded as a requirement for that selected vanishing; they do not supply the missing physical half-cap comparison.

Research date: 2026-10-28 (Owner's timezone). This is a new conditional endpoint result for the original unscaled Lin–Pei route. It does not construct the missing physical Bockstein cochain or a selected character.

## Source

All source citations below refer to `TheorySwampland/lin-pei-divisibility` at commit `edd7239f8a61783a03d6cfcba003655f43e8bae1`, in `research/lin-pei-divisibility-3/work/`.

* [selected-endpoint-gram-distribution.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-endpoint-gram-distribution.md), “The current correction cancels in the original Gram row,” equations (1)–(8): the exact second-order original Gram equation.
* [selected-endpoint-integration.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-endpoint-integration.md), equations (4)–(8): full-mode reconstruction from actual endpoint state equations.
* [theta-period-trace-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/theta-period-trace-source.md), “The defect-trace generating series,” equations (10)–(13): the original normal-product trace and rectangular trace identities.
* [divided-translation-period.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/divided-translation-period.md), “The all-Hasse trace relation retains the endpoint,” equation (12), and “Physical covariance cancels every higher trace contact,” equation (22): the full integral Hasse trace relation, after the actual endpoint returns have been proved to cancel in trace.
* [unscaled-selected-period.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/unscaled-selected-period.md), equations (4)–(5): the canonical original weighted period and its actual extension-trace interpretation.

The new result is the triangular reparameterization below and its finite unit-pivot consequence. The supplied all-contact trace identity is an input. No claim about automatic existence of the endpoint lift is used.

## Fixed input

Let R be the original DVR of residue characteristic p, S the original conformal seed, and M an R-module. Fix a genuine character of the complete original sphere carrier and its creation-normalized extension E. Assume physical grading, so the actual stress value is zero. Write

\[
X_r(v)=v_{r-1}e,\qquad
E_r(q)=\operatorname{Tr}_S(L_{-r}X_rq^{L_0}),\qquad r\ge2.
\]

The original finite free grades and their literal duals are used in each trace. In particular,

\[
E_r\in q^rM[[q]],\qquad
\theta(q)=\sum_{r\ge2}E_r(q),\qquad
E_2(q)=q^2\theta(q).
\tag{1}
\]

The first equality is physical grading, the second includes the proved current-contact cancellation and the zero stress value, and the third is rectangular cyclicity of the original creation map. These are not ordinary zero-mode traces substituted for extension data.

Assume actual operators D_0,...,D_J on the same extension, with original endpoint restrictions, physical degrees, D_1=L_{-1}, full state-mode covariance, and the additive distribution law through total order J. The inherited all-contact calculation then gives, for 0≤j≤J and r≥2,

\[
(-1)^j\binom{r+j-1}{j}q^jE_r
=\sum_{\ell=0}^j(-1)^{j-\ell}
\binom{r+\ell-2}{\ell}
\binom{r+j-1}{j-\ell}E_{r+\ell}.
\tag{2}
\]

The full higher endpoint trace return is zero here because of the source's proved physical covariance calculation. It is not set to zero as a state or omitted from the incoming complex.

## Triangular reparameterization

Put a=1−q, which is a unit of R[[q]]. Multiply (2) by t^j and sum through order J. The literal integral binomial-series identity gives

\[
(1+qt)^{-r}E_r
=\sum_{\ell=0}^{J}
\binom{r+\ell-2}{\ell}
t^\ell(1+t)^{-r-\ell}E_{r+\ell}
\pmod{t^{J+1}}.
\tag{3}
\]

For a fixed \ell, this is the expansion of (1+t)^(−r−\ell); no integer denominators are introduced. Multiply by (1+t)^r and substitute t=y/(1−y). This is an invertible change of truncated formal parameter over R, with inverse y=t/(1+t). Because

\[
\frac{1+t}{1+qt}=\frac1{1-(1-q)y},\qquad
\frac t{1+t}=y,
\]

comparison of y^\ell gives the exact integral triangular family

\[
\boxed{
\binom{r+\ell-2}{\ell}E_{r+\ell}
=\binom{r+\ell-1}{\ell}(1-q)^\ell E_r,
\qquad 0\le\ell\le J.
}
\tag{4}
\]

Conversely, the inverse change of parameter recovers (2) through the same order. Thus (4) does not discard part of the available finite trace relation.

At r=2 this is especially simple:

\[
\boxed{E_{j+2}=(j+1)(1-q)^jE_2\qquad(0\le j\le J).}
\tag{5}
\]

For any j+1 that is a local unit, the grading E_(j+2)∈q^(j+2)M[[q]] and (1) imply θ∈q^jM[[q]]. Therefore an endpoint action through J=n−1 already annihilates the selected period whenever p does not divide n. On the requested odd-n dyadic branch, n is precisely this local unit. The next result improves the required order further by using all r.

## Finite unit-pivot theorem

Fix an integer N≥2. Set

\[
J_* = \max_{2\le r\le N}p^{v_p(r)}
=p^{\lfloor\log_pN\rfloor}.
\tag{6}
\]

If the actual endpoint action exists through J_*, then

\[
\boxed{E_r(q)=0\pmod{q^{N+1}}\quad(r\ge2),\qquad
\theta(q)=0\pmod{q^{N+1}}.}
\tag{7}
\]

No annihilator of M or of the sphere carrier is needed for this finite-window implication.

**Proof.** For 2≤r≤N, write r=p^a u with p∤u and choose j_r=p^a≤J_*. The coefficient

\[
b_r=\binom{r+j_r-1}{j_r}
=\binom{(u+1)p^a-1}{p^a}
\]

is a local unit. Indeed its base-p digit formula is b_r≡u mod p: the lower a digits of the upper index are p−1, while its digit at position a is u modulo p. This statement also covers a=0, when b_r=r.

Work in M[[q]]/q^(N+1)M[[q]]. Every E_s with s>N is zero by the original physical grading. Descend from r=N to r=2. Equation (4) with \ell=j_r reads

\[
b_r(1-q)^{j_r}E_r
=\binom{r+j_r-2}{j_r}E_{r+j_r}.
\tag{8}
\]

The right side is zero either by grading or by the already completed higher-r step. The two factors on the left are actual units on this power-series module: b_r∈R^× and (1−q)^(j_r) has constant coefficient one. Therefore E_r=0 in the same quotient. The coefficientwise finite sum in (1) gives θ=0 there. This proves (7).

Only local units and formal-series units have been inverted. No power of p, two, nD, or the original holomorphic clearing scalar α is divided or canceled. The parameter order controls which actual endpoint operator must exist; it does not multiply the original marked cycle.

## Consequence for the original selected period

Retain the original reflected source, the conductor of every lower dual, and the fixed canonical aggregate

\[
W_n=\frac D6\sum_{r=0}^{n-2}(n-r-1)\Theta_{r,\omega}.
\]

The actual character-trace comparison is

\[
\chi(W_n)=\frac D6[q^{n-2}]\frac{\theta(q)}{(1-q)^2}.
\tag{9}
\]

For n≥4, take N=n−2 in (6). A genuine physically graded character with an actual endpoint action through

\[
\boxed{J_*=p^{\lfloor\log_p(n-2)\rfloor}}
\tag{10}
\]

has χ(W_n)=0. The asserted domain of D/6 is the original one in (9); no larger dual lattice or alternate normalization is substituted. On the residual dyadic branch D=2d, D/6=d/3 is already integral, and the original selected target is unchanged.

The low window is slightly stronger without any additional Hasse premise. The original first-order conformal trace relation gives E_3=2(1−q)E_2. Thus (1) implies

\[
\theta=(1+2(1-q))E_2\pmod{q^4}
=q^2(1+2(1-q))\theta\pmod{q^4}.
\]

The multiplier 1−q²(1+2(1−q)) is a formal-series unit, so θ∈q⁴M[[q]] for every physically graded genuine character. Consequently χ(W_n)=0 already for n≤5, with the empty sum convention at n=1, without any additional higher endpoint hypothesis. This observation also does not construct the missing selected character.

In particular, for odd n≥5 the new dyadic bound is 2^floor(log2(n−2)). This replaces the previously stated sufficient order p^s>n with s≥k+v_p((n−1)!) by a condition independent of k, while leaving the actual character, physical grading, and source unchanged. It does not prove that these finitely many endpoint operators exist.

## The original second-order Gram filter

For a∈S_2 put s(a)=a_1e and t_1=L_(−1)e. An actual second endpoint state t_2 must satisfy

\[
2t_2=Tt_1,\qquad L_1t_2=t_1,\qquad
a_3t_2=3a_2t_1-3s(a).
\tag{11}
\]

The complete opposite adjoint and current sign give

\[
a_2t_1=B(L_1a,t_1),\qquad
a_3t_2=B(a,t_2)+B(L_1a,L_1t_2),\qquad
B(L_1a,t_1)=2s(a).
\]

Substitution, including the positive-L_1 contact, proves

\[
\boxed{\beta_{2,M}(t_2)=s.}
\tag{12}
\]

If the original Gram map β_2 has entries in 2R, define the integral lattice map β_2/2 before tensoring with M. Equations (11)–(12) imply the exact necessary condition

\[
\boxed{s=(\beta_2/2\otimes M)(Tt_1).}
\tag{13}
\]

This condition can be stated as an explicit original sphere-cycle filter. For a∈S_2 define the original integral functional

\[
\lambda_a(u)=\tfrac12B(a,Tu)=\tfrac12B(L_1a,u),\qquad u\in S_1.
\]

Its integrality follows from the original grade-two Gram divisibility, not from division of a torsion value. With Q denoting the source's actual nonnegative-mode vacuum-right cycle, set

\[
\boxed{\Gamma_a=Q(a,1;\varphi_0)-Q(\omega,0;\lambda_a).}
\tag{14}
\]

For the fixed genuine character, evaluation gives exactly

\[
\chi(\Gamma_a)=s(a)-\lambda_a(t_1).
\]

Thus every D_2-liftable physically graded character must annihilate all Γ_a. These cycles specify a subgroup of the original source carrier that must be killed before any higher Hasse recursion can succeed. For a=ω, L_1ω=0 and Γ_ω=q_ω, recovering the physical stress condition.

This obstruction subgroup is actual two-torsion in the original sphere carrier. To see this without treating a character value as a definition, apply the accepted integral sphere-extension comparison to the universal character id_H:H→H. The original complete current identity is

\[
2s(a)=B(L_1a,t_1)=2\lambda_a(t_1).
\]

The universal character evaluates Q(a,1;φ_0) as s(a) and Q(ω,0;λ_a) as λ_a(t_1). Therefore

\[
\boxed{2\Gamma_a=0\quad\text{in the actual original }H.}
\tag{15}
\]

Equivalently, this follows by evaluating the same complete current relations on every character and using separation of the original finite torsion H by Hom_R(H,K/R). The identity is a relation in the original carrier; no quotient source or modified boundary is introduced. Endpoint liftability imposes the additional condition that χ kill this already specified two-torsion subgroup.

For the supplied original β_2⊂4R, λ_a belongs to 2S_1^∨. Consequently, if 2χ=0, the second term of (14) has zero character value and D_2 forces s(a)=0 for every original weight-two state. More generally t_1=0 forces s=0 over every coefficient module, including K/R. Injective coefficient enlargement cannot repair a nonzero value of Γ_a.

The physical target χ(W_n)=n²D²/24 mod R has order two on the odd-n, D≡2 mod4 branch. That alone does not prove that the entire character has order two. The conclusion “all s(a)=0” must therefore only be used when 2χ=0 has separately been proved, or when the direct condition (13) supplies it.

## Additional improvement for a globally order-two character

This section assumes the extra hypothesis 2χ=0 on the whole original sphere carrier. Consequently every coefficient of every E_r is killed by two. This hypothesis does not follow from the order of the selected value.

Suppose the endpoint action exists through J=2^s, s≥0, and put P=2J. Then

\[
\boxed{\theta(q)\in q^{6J-2}M[[q]].}
\tag{16}
\]

Here the displayed module can be replaced by its subgroup killed by two. The endpoint states themselves need not all be killed by two; only the original E_r trace values are used after the full-contact trace identity has been established.

**Proof of the block identity.** Use (4) on the two-torsion trace values. For odd r and \ell=1 the left coefficient r−1 is even, whereas the right coefficient r is odd. Since 1−q is a formal-series unit, E_r=0 for every odd r.

Write a=1−q. Fix A≥0 and start with r_0=PA+2. For any even displacement d with 0≤d≤P−2, write d as a sum of its distinct binary powers 2^k, 1≤k≤s. Add these powers one at a time. At each step r is even and the bit 2^k of r−2 is zero; the lower s+1 bits of PA were initially zero, and no bit is added twice. For \ell=2^k≤J, both coefficients

\[
\binom{r+\ell-2}{\ell},\qquad
\binom{r+\ell-1}{\ell}
\]

are odd: the base-two no-carry condition sees the same bit at k in r−2 and r−1. Hence (4) gives E_(r+\ell)=a^\ell E_r on the two-torsion values. Iterating proves

\[
\boxed{
E_{PA+2b}=a^{2b-2}F_A,
\qquad F_A:=E_{PA+2},\qquad 1\le b\le J.
}
\tag{17}
\]

For J=1 there are no binary steps; (17) has only b=1 and remains valid. The last entry of the block has physical grade PA+P. Since a^(P−2) is a unit, its original grading support also forces

\[
\boxed{F_A\in q^{PA+P}M[[q]].}
\tag{18}
\]

**Proof of the gap.** Summing the coefficientwise finite block decomposition, and using J=2^s, gives

\[
\begin{aligned}
\theta
&=\left(\sum_{b=0}^{J-1}a^{2b}\right)\sum_{A\ge0}F_A\\
&=q^{P-2}\sum_{A\ge0}F_A.
\end{aligned}
\tag{19}
\]

The last equality is an exact polynomial identity acting on two-torsion values. Over characteristic two, all binomial coefficients in (u−1)^(J−1) are one, so Σ_(b=0)^(J−1)u^b=(u−1)^(J−1); substitute u=a²=1+q². No power of q is divided.

By the original rectangular trace identity, F_0=E_2=q²θ. Therefore

\[
(1-q^P)\theta
=q^{P-2}\sum_{A\ge1}F_A.
\tag{20}
\]

The first possible term on the right comes from F_1, which lies in q^(2P)M[[q]] by (18). Thus the right side lies in q^(3P−2)M[[q]]. Since 1−q^P is a formal-series unit, θ∈q^(3P−2)M[[q]]=q^(6J−2)M[[q]], proving (16).

The weaker q^(4J) gap follows already from (19) and the unstrengthened support E_(PA+2)∈q^(PA+2); (18) accounts for the further improvement. No classification or example family is used.

Consequently a globally order-two, physically graded genuine character with such an endpoint action satisfies

\[
\boxed{n<6J\quad\Longrightarrow\quad\chi(W_n)=0.}
\tag{21}
\]

For example-free use, the sufficient order is the smallest power of two J with n<6J. The general finite unit-pivot theorem (10), which has no global order-two assumption, remains the principal criterion for the requested construction.

## Remaining construction

The new finite theorem lowers a genuine endpoint requirement; it supplies no physical c_phys:C_2→R, no rational f:C_1→K with fd_2=c_phys, and no computed selected character value. An actual proposal must first annihilate the full residue source, pass the original Γ_a test, and construct the actual endpoint states through (10) using all original state-mode equations. The unit, both creators, full incoming correction, wedge/exchange packet, original Gram, physical grading, and fixed clearing coefficient remain essential.

If such a character is constructed with the required nonzero dyadic selected value and passes the finite endpoint lift, (9)–(10) give the desired contradiction on that residual branch. Neither that construction nor universal integrality of T_2=nD²/12 has been established here. The full Lin–Pei proposition remains unresolved.

The second-order condition is strengthened to a necessary and sufficient original-state residual problem in [endpoint-state.md](endpoint-state.md). A finite original-source witness, retaining q_ω explicitly before any evaluation, is in [source-defect.md](source-defect.md).

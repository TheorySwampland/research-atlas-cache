# A pointwise transport lower bound from two Abel frequencies

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: complete analytic implication from the pinned reference estimates; not independently reviewed. No numerical computation is used.

## Result

Use the exact Hamiltonian, tracial state, thermodynamic-first convention, and correlation of [problem 98](../../../problem.md). Let

\[
j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,
\qquad G(t)=\sum_x\tau(\alpha_t(j_x)j_0),
\qquad \mathcal A(z)=\int_0^\infty e^{-zt}G(t)\,dt.
\]

The reference proves, for all sufficiently small positive \(z\),

\[
c_0 z^{-1/7}[\log(1/z)]^{-1/7}
\leq\mathcal A(z)\leq C_0z^{-5/7}.
\tag{1}
\]

The lower input is [power-current-lower-bound.md, (1a)](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/power-current-lower-bound.md); the upper input is [iterated-current-gauge.md, its strongest upper bound](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/iterated-current-gauge.md). Those inputs are adopted, not re-proved here.

Write \(\mu\) for the positive, even, zero-momentum current spectral measure. Its total mass is \(1/8\). The reference's [exact structure](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/exact-structure.md) and [finite-window spectral formula](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/time-average-transport.md) give

\[
\mathcal A(z)=\int_{\mathbb R}\frac{z}{z^2+\omega^2}\,\mu(d\omega),
\qquad
M_2(t):=4\sum_xx^2 C(x,t)
=8\int_{\mathbb R}\frac{1-\cos(\omega t)}{\omega^2}\,\mu(d\omega).
\tag{2}
\]

The integrand at zero is defined by continuity. All spatial sums in (2) are finite at each fixed time by finite-range locality. Positivity in this note is frequency positivity, not pointwise positivity of \(C(x,t)\).

**Theorem.** There are constants \(c,C,r_0,t_0>0\) such that

\[
\boxed{
c r^{9/7}[\log(1/r)]^{-1/4}
\leq\mu([-r,r])\leq Cr^{2/7}
\qquad (0<r<r_0),
}
\tag{3}
\]

and

\[
\boxed{
M_2(t)\geq c t^{5/7}(\log t)^{-1/4}
\qquad (t\geq t_0).
}
\tag{4}
\]

The quantifier in (4) is every sufficiently large time. The reference's stronger exponent \(8/7\) is a lower bound on an average over \([T,2T]\). Both statements remain in force. Equation (4) excludes arbitrarily late collapses below this smaller scale; it does not prove pointwise superdiffusion, exponent \(4/3\), or the KPZ profile.

## The two-frequency inequality

For any finite positive measure \(\mu\), its Abel transform \(\mathcal A\), and any \(r,z>0\),

\[
\boxed{
\mu([-r,r])\geq z\mathcal A(z)-\frac{2z^2}{r}\mathcal A(r).
}
\tag{5}
\]

Indeed, split the integral for \(z\mathcal A(z)\) at \(|\omega|=r\). The inside part is at most \(\mu([-r,r])\). On the outside,

\[
\frac{z^2}{z^2+\omega^2}
\leq\frac{z^2}{\omega^2}
\leq\frac{2z^2}{r^2+\omega^2}.
\]

Integration proves (5). The complementary elementary upper bound is

\[
\mu([-r,r])\leq 2r\mathcal A(r),
\tag{6}
\]

because \(r^2/(r^2+\omega^2)\geq1/2\) on the interval.

The use of a second, smaller Abel frequency is essential. A lower bound on \(\mathcal A(r)\) alone does not lower-bound \(\mu([-r,r])\): that response can be supplied by spectral weight outside the interval. The second term in (5) explicitly controls that possibility.

## Choice of frequency

Put \(L=\log(1/r)\), and choose

\[
z=\eta r^{3/2}L^{-1/8},
\qquad 0<\eta<1.
\tag{7}
\]

For each fixed \(\eta\), after decreasing \(r_0\), one has

\[
L\leq\log(1/z)\leq2L.
\tag{8}
\]

The lower input in (1) therefore yields

\[
z\mathcal A(z)
\geq c_0 2^{-1/7}\eta^{6/7}
r^{9/7}L^{-1/4}.
\tag{9}
\]

Here the logarithm has power

\[
-\frac18\frac67-\frac17=-\frac14.
\]

The error in (5), using the upper input in (1), is at most

\[
\frac{2z^2}{r}\mathcal A(r)
\leq2C_0\eta^2 r^{9/7}L^{-1/4}.
\tag{10}
\]

Choose \(\eta\) sufficiently small that

\[
2C_0\eta^2\leq\frac12c_0 2^{-1/7}\eta^{6/7}.
\]

This is possible because \(2>6/7\). Equations (5), (9), and (10) prove the lower half of (3). Equation (6) and (1) prove its upper half. Constants and thresholds depend only on the constants and thresholds in the input bounds; no slowly selected subsequence is used.

## From spectral mass to each time

For \(|u|\leq1\), the Taylor estimate

\[
1-\cos u\geq\frac{u^2}{2}-\frac{u^4}{24}
\geq\frac{11}{24}u^2
\tag{11}
\]

gives, on retaining only \(|\omega|\leq t^{-1}\) in (2),

\[
M_2(t)\geq\frac{11}{3}t^2\mu([-t^{-1},t^{-1}]).
\tag{12}
\]

Substitution of (3) proves (4). Equivalently, the integrated total-current vector in the susceptibility Hilbert space has norm at least a constant times \(t^{5/14}(\log t)^{-1/8}\), since \(M_2(t)=4\|\int_0^t\alpha_s(j)\,ds\|_0^2\).

This argument avoids the zeros of \(1-\cos(\omega t)\) at nonzero harmonics by using a quantitatively forced mass below the first oscillation. It does not assert a pointwise domination of the entire Abel kernel by the oscillatory kernel.

## General form

The same proof makes the dependence on future improvements transparent. Suppose, for \(0\leq\alpha\leq\beta<1\) and \(\gamma\geq0\),

\[
c z^{-\alpha}[\log(1/z)]^{-\gamma}
\leq\mathcal A(z)\leq C z^{-\beta}.
\tag{13}
\]

Choose

\[
z=\eta r^{(1+\beta)/(1+\alpha)}
[\log(1/r)]^{-\gamma/(1+\alpha)}.
\]

For all sufficiently small \(r\), the two terms in (5) have the same powers of \(r\) and its logarithm. Choosing \(\eta\) as above gives

\[
\mu([-r,r])\geq
c r^{(1-\alpha)(1+\beta)/(1+\alpha)}
[\log(1/r)]^{-2\gamma/(1+\alpha)},
\tag{14}
\]

\[
M_2(t)\geq
c t^{\,2-(1-\alpha)(1+\beta)/(1+\alpha)}
(\log t)^{-2\gamma/(1+\alpha)}.
\tag{15}
\]

When \(\alpha=\beta\) and \(\gamma=0\), this yields the expected pointwise power \(1+\alpha\). For the current reference inputs, \((\alpha,\beta,\gamma)=(1/7,5/7,1/7)\), it gives exactly (3)–(4). This general lemma is a direct spectral implication; no novelty claim is made beyond its use and explicit consequences here.

## Why the power cannot be improved from these bounds alone

An analytic model of a positive spectral measure shows the limitation precisely. It is not a model for the XXX spectral measure and is not a counterexample to the KPZ conjecture. It tests what can logically be inferred from only (1)–(2).

Take a large integer \(T_1\), and recursively set

\[
T_{n+1}=T_n\lceil T_n^{7/2}\rceil,
\qquad r_n=\frac{2\pi}{T_n},
\qquad w_n=c_* r_n^{2/7}.
\tag{16}
\]

Choose \(c_*>0\) so that \(\sum_nw_n=1/8\), and define the even positive measure

\[
\mu_*:=\frac12\sum_{n\geq1}w_n(\delta_{r_n}+\delta_{-r_n}).
\tag{17}
\]

Its support is bounded, it has all finite frequency moments, and it has no atom at zero. The recurrence implies, with constants independent of \(n\),

\[
r_{n+1}\asymp r_n^{9/2},\qquad
\sum_{m\leq n}r_m^{-12/7}\leq C r_n^{-12/7},\qquad
\sum_{m\geq n+1}r_m^{2/7}\leq C r_{n+1}^{2/7}.
\tag{18}
\]

The sums are dominated by their last and first terms, respectively, because the ratios become small and are uniformly bounded away from one after the choice of \(T_1\).

Let \(\mathcal A_*\) be the Abel transform of \(\mu_*\). If \(r_{n+1}\leq z\leq r_n\), (18) gives

\[
\mathcal A_*(z)
\leq C\left(zr_n^{-12/7}+\frac{r_{n+1}^{2/7}}z\right)
\leq C z^{-5/7}.
\tag{19}
\]

For the opposite inequality retain the two atoms at scales \(r_n,r_{n+1}\). Since \(z\leq r_n\) and \(z\geq r_{n+1}\),

\[
\mathcal A_*(z)\geq
c\left(zr_n^{-12/7}+\frac{r_{n+1}^{2/7}}z\right)
\geq c\left(zr_n^{-12/7}+\frac{r_n^{9/7}}z\right).
\tag{20}
\]

To bound this below by \(c z^{-1/7}\), multiply by \(z^{1/7}\). The two terms become

\[
A z^{8/7}+B z^{-6/7},\qquad
A=r_n^{-12/7},\quad B=r_n^{9/7}.
\]

Their minimum over \(z>0\) is a positive numerical multiple of

\[
A^{3/7}B^{4/7}=1.
\]

Consequently

\[
c z^{-1/7}\leq\mathcal A_*(z)\leq C z^{-5/7}
\tag{21}
\]

for every sufficiently small \(z\). This is a stronger lower input than (1), since it has no logarithmic loss.

At the exceptional times \(t=T_n\), divisibility in (16) gives

\[
r_mT_n=2\pi\frac{T_n}{T_m}\in2\pi\mathbb Z
\qquad(m\leq n).
\]

Every such atom makes zero contribution to \(M_{2,*}(T_n)\). Using \(1-\cos u\leq u^2/2\) on the remaining atoms gives

\[
\begin{aligned}
M_{2,*}(T_n)
&\leq4T_n^2\sum_{m>n}w_m\\
&\leq C T_n^2r_{n+1}^{2/7}
\leq C T_n^{5/7}.
\end{aligned}
\tag{22}
\]

Conversely, the log-free version of (15), applied to (21), yields \(M_{2,*}(t)\geq ct^{5/7}\) for all sufficiently large \(t\). Thus (22) saturates the power along an infinite sequence. No universal improvement to an exponent strictly greater than \(5/7\) follows from the two scalar Abel power bounds, positivity, finite mass, absence of a zero atom, or finite frequency moments alone. The logarithmic factor in (4) is not claimed sharp by this construction.

## Consequence for the research

The pointwise lower bound is now separated from the dyadic average and can be used without selecting favorable observation times. Improving its power through this argument requires improving at least one Abel exponent. Alternatively, a genuinely nonresonant description of the physical spectral measure could beat the abstract limitation. Absolute continuity without quantitative control is not supplied here.

Nothing in this note changes the remaining target: a joint small-momentum, low-frequency limit with the exact stationary KPZ shape. The new pointwise bound neither identifies that shape nor permits second moments to be passed through the requested Schwartz-test limit.

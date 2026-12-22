# Critical current field and the selected spin tangent

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: complete analytic static fluctuation theorem and its generator consequence; no numerical calculation. This is a new result relative to the reference snapshot, subject to review. It does not identify the long-time KPZ profile.

## Goal and input

Consider the selected stationary Ishimori flow from the reference repository at commit `7b7fd2ff9a22eb2d646826bff4c6f459dd502062`. Its spins have the product uniform law on `(S²)^Z` at every time, and its generator satisfies

\[
A n_j=\kappa(g_j-g_{j-1}),\qquad
 g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},\qquad \kappa>0.
\tag{1}
\]

For the unit-label chain used in the conditional XXX reduction, `κ=1`. The exact equation, the product law, and the `L^p`, `1<p<2`, generator identity are established in the reference [sequential Ishimori note](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/sequential-ishimori-flow.md). Its relevance to the original question is the [conditional profile reduction](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/kpz-profile-reduction.md). The following probability calculation uses only the product law; the selected flow is needed only to interpret the current sum as an actual time derivative.

Existing reference estimates control fractional moments of this singular current and prove nearly ballistic freezing. The new statement gives its limiting field, all fractional moments below two, independence from the coarse spin field, and the precise divergence of the coarse-spin generator under the proposed KPZ clock.

## Joint current and spin theorem

For a real compactly supported smooth test function `f`, set

\[
S_N^\alpha(f)=\sqrt{\frac3N}\sum_{j\in\mathbb Z}f(j/N)n_j^\alpha,
\qquad
J_N^\alpha(f)=\sqrt{\frac3{N\log N}}\sum_{j\in\mathbb Z}f(j/N)g_j^\alpha,
\quad N\geq3.
\tag{2}
\]

For every finite family of test functions and components,

\[
\boxed{(S_N,J_N)\Longrightarrow(W_0,W_1),}
\tag{3}
\]

where `W_0` and `W_1` are independent, three-component, standard real white-noise fields. Explicitly,

\[
\mathbb E[W_a^\alpha(f)W_b^\beta(h)]
=\delta_{ab}\delta_{\alpha\beta}\int_{\mathbb R}f(x)h(x)\,dx.
\tag{4}
\]

Equation (3) means finite-dimensional convergence on tests, not temporal independence or convergence to a stochastic time evolution. The assertion extends to compactly supported bounded continuous tests. For every real scalar linear combination of the fields in (3), every absolute moment of order `0<p<2` converges to that of the corresponding Gaussian. A pure spin combination has, separately, moments of all finite orders.

### Exact one-bond law

Put `r_j=|g_j|`. The variable `z_j=n_j·n_{j+1}` is uniform on `[-1,1]`, and

\[
r_j^2=\frac{1-z_j}{1+z_j},\qquad
\mathbb P(r_j>R)=\frac1{1+R^2}.
\tag{5}
\]

The radii of any finite consecutive collection of bonds are independent: conditional on all spins through site `j`, the next spin makes `z_j` uniform independently of that past. Iteration proves the claim. The vector currents themselves are only one-dependent; currents on adjacent bonds must not be treated as independent.

For the radial truncation

\[
X_j^{(B)}=g_j\mathbf1_{r_j\leq B},
\]

isotropy and direct integration give

\[
\mathbb E[X_j^{(B)}(X_j^{(B)})^\mathsf T]
=\frac{m_2(B)}3I_3,
\qquad
m_2(B)=\log(1+B^2)+\frac1{1+B^2}-1.
\tag{6}
\]

Both conditional means vanish:

\[
\mathbb E[X_j^{(B)}\mid n_j]=
\mathbb E[X_j^{(B)}\mid n_{j+1}]=0.
\tag{7}
\]

Indeed, after fixing either endpoint, the other endpoint has a uniform azimuth, while the cutoff depends only on their scalar product. Consequently

\[
\mathbb E[X_j^{(B)}(X_l^{(B)})^\mathsf T]=0\quad(j\ne l),
\qquad
\mathbb E[n_i(X_j^{(B)})^\mathsf T]=0\quad\text{for every }i,j.
\tag{8}
\]

For adjacent currents, condition on their shared spin; the two remaining spins are conditionally independent, and both conditional current means vanish. This is the cancellation that retains the exact coefficient in (4).

### Tail removal in every fixed `L^p`, `p<2`

For `1<p<2`, (5) gives

\[
\mathbb E[r_j^p\mathbf1_{r_j>B}]\leq C_pB^{p-2},\qquad B\geq1.
\tag{9}
\]

The radial tail vector is centered. Within each parity of the bond index its terms are independent. The elementary centered-sum inequality

\[
\mathbb E\left|\sum_iY_i\right|^p\leq C_p\sum_i\mathbb E|Y_i|^p
\tag{10}
\]

holds for independent centered real variables when `1<p≤2`: expand `|x+y|^p` to first order, bound its remainder by `C_p|y|^p`, and condition away the linear term. Components and the two bond parities then give the same estimate for a weighted vector sum, up to a constant.

Take `B_N=√N`. For any bounded weights supported on `O(N)` bonds, (9)–(10) yield

\[
\left\|\frac1{\sqrt{N\log N}}
\sum_jv(j/N)\cdot[g_j-X_j^{(B_N)}]\right\|_p
\leq\frac{C_{p,v}}{\sqrt{\log N}}\longrightarrow0.
\tag{11}
\]

The currents exceeding `√N` do not need to be absent: their aggregate after the logarithmic normalization is small in `L^p`. This point avoids an incorrect union-bound argument at that cutoff.

### Elementary independent-block proof

By the Cramér–Wold criterion it suffices to consider the scalar sum

\[
Y_N=\sqrt{\frac3N}\sum_j u(j/N)\cdot n_j
+\sqrt{\frac3{N\log N}}\sum_jv(j/N)\cdot X_j^{(\sqrt N)},
\tag{12}
\]

where `u,v` are compactly supported bounded vector tests. Each summand uses only the spins `n_j,n_{j+1}`. Equations (6)–(8) show that distinct summands are uncorrelated and that

\[
\operatorname{Var}Y_N
=\frac1N\sum_j|u(j/N)|^2
+\frac{m_2(\sqrt N)}{N\log N}\sum_j|v(j/N)|^2
\longrightarrow\int(|u|^2+|v|^2).
\tag{13}
\]

Partition the finite index interval into blocks of

\[
m_N=\lfloor(\log N)^{1/4}\rfloor
\]

retained summands, omitting one summand between consecutive blocks. Underlying spin sets for different retained blocks are disjoint, so their block sums are independent. By (8), the total variance of all omitted summands is `O(1/m_N)` and tends to zero.

Each retained block sum is deterministically bounded by

\[
C m_N\left(N^{-1/2}+(\log N)^{-1/2}\right)=o(1).
\tag{14}
\]

Their total variance tends to the value in (13). For a fixed real argument `t`, Taylor expansion of each block characteristic function has remainder bounded by a constant times `|t|³` times its maximum absolute size times its second moment. Summing these errors gives `o(1)` by (14), and multiplying the independent block characteristic functions yields

\[
\mathbb Ee^{itY_N}\longrightarrow
\exp\left[-\frac{t^2}2\int(|u|^2+|v|^2)\right].
\tag{15}
\]

Restoring the omitted summands and then the tail in (11) proves (3). Thus no independence assumption for adjacent currents and no unproved mixing theorem enter the result.

To justify moment convergence, the truncated part of (12) has a uniformly bounded second moment by (13). For every fixed `q<2`, (11) supplies a uniform `L^q` bound for the untruncated part. Given `p<2`, choose `p<q<2`; the uniform `q`-moment gives uniform integrability of the `p`th powers. Weak convergence then proves the claimed absolute-moment convergence.

## Exact selected-flow tangent

For the selected flow, (1) and finite summation give in every `L^p`, `1<p<2`,

\[
A S_N^\alpha(f)
=\kappa\sqrt{\frac3N}\sum_j
[f(j/N)-f((j+1)/N)]g_j^\alpha.
\tag{16}
\]

Write `D_N f(j/N)=N[f((j+1)/N)-f(j/N)]`. Then

\[
\frac{N}{\kappa\sqrt{\log N}}A S_N^\alpha(f)
=-J_N^\alpha(D_Nf).
\tag{17}
\]

The uniform convergence `D_Nf→f′`, the truncated variance identity (13), and the tail estimate (11) allow replacement by `f′`. Hence

\[
\boxed{
\left(S_N^\alpha(f),
\frac{N}{\kappa\sqrt{\log N}}A S_N^\beta(h)\right)
\Longrightarrow
\left(W_0^\alpha(f),-W_1^\beta(h')\right).
}
\tag{18}
\]

This holds jointly for every finite family. In particular the limiting instantaneous tangent has covariance

\[
\mathbb E[W_1^\alpha(f')W_1^\beta(h')]
=\delta_{\alpha\beta}\int f'h',
\tag{19}
\]

and is independent of the coarse spin field at that same time. By invariance of the product law, (18) holds at any deterministic sequence of observation times, although it supplies no joint result at distinct times.

The moment assertion gives a precise norm statement. Let `Z` be a standard real Gaussian. For nonconstant `f` and `1≤p<2`,

\[
\boxed{
\frac{N}{\kappa\sqrt{\log N}}
\|A S_N^\alpha(f)\|_p
\longrightarrow
\|Z\|_p\,\|f'\|_2.
}
\tag{20}
\]

At a rescaled time clock `t↦τ_Nt`, the instantaneous tangent norm is therefore asymptotic to

\[
\kappa\frac{\tau_N\sqrt{\log N}}N
\|Z\|_p\|f'\|_2.
\tag{21}
\]

For the conjectured KPZ clock `τ_N=N^{3/2}`, this diverges as `κ√(N log N)`. Any proposal requiring convergence of the microscopic generators on these bare spin packets in such `L^p` spaces is therefore impossible. This does not prevent convergence of the time-integrated spin field or its two-point function; the required temporal cancellation is precisely what (18) does not determine.

## Weak second-moment tail and the limit-order warning

For one fixed bond, isotropy makes its current direction uniform on the sphere independently of its magnitude. Thus for a unit Cartesian component

\[
\mathbb P(|g_j^\alpha|>R)
=\int_0^1\frac{u^2}{R^2+u^2}\,du
=1-R\arctan(R^{-1})
\sim\frac1{3R^2}.
\tag{22}
\]

More generally, if `a_j∈R³` are deterministic and finitely supported, then

\[
\boxed{
\lim_{R\to\infty}R^2
\mathbb P\left(\left|\sum_ja_j\cdot g_j\right|>R\right)
=\frac13\sum_j|a_j|^2.
}
\tag{23}
\]

Here is a direct finite-sum proof. For each nonzero term its tail constant is `|a_j|²/3` by (22) and a rotation. If two distinct terms exceed `εR`, then their two radii exceed constant multiples of `R`; independence of the radii from (5) makes this event `O(R^{-4})`. Outside such double-exceedance events, one term determines whether the sum exceeds `R` up to a multiplicative threshold `1±(m−1)ε`, where `m` is the fixed number of terms. Union bounds above and below, followed first by `R→∞` and then `ε→0`, prove (23).

Thus every nonzero such current sum belongs to weak `L²` but has infinite second moment. In particular, at every fixed `N` for which the sampled test is nonzero,

\[
\lim_{R\to\infty}R^2\mathbb P(|J_N^\alpha(f)|>R)
=\frac1{N\log N}\sum_j f(j/N)^2,
\qquad
\mathbb E|J_N^\alpha(f)|^2=\infty.
\tag{24}
\]

The tail coefficient is asymptotic to `||f||²₂/log N` and tends to zero, while the limiting Gaussian has variance `||f||²₂`. Both statements are consistent: the moderate currents up to `√N` supply the Gaussian bulk; arbitrarily large currents preserve an infinite second moment for every finite `N`. No second-moment convergence of the untruncated tangent follows from (3).

For the packet derivative, (23) also gives the exact fixed-`N` tail coefficient

\[
\lim_{R\to\infty}R^2\mathbb P(|A S_N^\alpha(f)|>R)
=\frac{\kappa^2}{N}\sum_j[f(j/N)-f((j+1)/N)]^2
\sim\frac{\kappa^2}{N^2}\|f'\|_2^2.
\tag{25}
\]

It therefore has infinite second moment whenever the sampled packet is nonconstant. A bare spin packet cannot lie in the `L²` generator domain: its `L^p` time derivative is uniquely (16), and an `L²` generator derivative would agree with it while being square integrable. The selected flow's unitary action and its positive spin spectral measure remain valid; this is a domain statement, not a failure of that construction.

## Consequence for the research direction

The exact current normalization is `√(N log N)`, with no free coefficient after the spin susceptibility normalization in (2). This identifies the short-distance singular contribution that any classical current closure must handle. It also rigorously separates the static independent Gaussian tangent from the much stronger and still missing assertion of dynamical white noise.

A useful next object is a temporally regularized version of the current field, for example

\[
\int_0^\infty e^{-zt}J_N(f)\circ G_t\,dt,
\]

with its frequency scale tied to `N^{-3/2}` before taking the large-`N` limit. Its covariance must retain cancellations between distinct times; (18) and the divergence (21) cannot supply them. The reference [time-integrated current construction](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/regularized-current-resolvent.md) gives a genuine `L²` current after time integration and remains compatible with all results here. Establishing the profile-sensitive low-frequency limit of that regularized source is still open.

No claim about the original XXX long-time scaling, the exponent, or the Prähofer–Spohn shape is proved by this note.

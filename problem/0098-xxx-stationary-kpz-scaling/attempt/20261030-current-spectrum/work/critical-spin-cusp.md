# Exact short-time spin cusp of the critical selected flow

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: complete analytic small-time covariance theorem and spectral consequence, conditional only on the selected-flow existence and product-stationarity properties established in the pinned reference. No temporal mixing assumption or numerical computation is used. This result does not identify the long-time KPZ profile.

## Statement

Let `G_t` be the selected stationary Ishimori flow with

\[
\dot n_j=\kappa(g_j-g_{j-1}),\qquad
 g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},\qquad \kappa>0,
\tag{1}
\]

and iid uniform spins at each fixed time. The selected flow has smooth local trajectories with no antiparallel collision on a compact time interval. These are precisely the inputs from the reference [selected-chain construction](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/sequential-ishimori-flow.md) and [selected periodic-chain limit](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/critical-ring-limit.md).

Take a real finite spin packet

\[
X=\sum_j v_j\cdot n_j,\qquad
v_j\in\mathbb R^3,\qquad
 a_j=v_j-v_{j+1}.
\tag{2}
\]

Extend the finite coefficient sequence by zero. Its mean is zero and its variance is

\[
V_X=\frac13\sum_j|v_j|^2.
\]

For every nonzero such packet,

\[
\boxed{
\lim_{t\to0}
\frac{\|G_tX-X\|_2^2}{t^2\log(1/|t|)}
=\frac{2\kappa^2}3\sum_j|a_j|^2.
}
\tag{3}
\]

Equivalently its real stationary autocovariance has the exact cusp

\[
\boxed{
V_X-\mathbb E[XG_tX]
\sim c_Xt^2\log(1/|t|),
\qquad
c_X=\frac{\kappa^2}3\sum_j|a_j|^2.
}
\tag{4}
\]

For the normalized single-site correlation this reads

\[
\boxed{
1-3\mathbb E[n_0^z(t)n_0^z(0)]
\sim2\kappa^2t^2\log(1/|t|).
}
\tag{5}
\]

The lower bound is the substantive dynamical step. The internal motion of a nearly antiparallel pair cancels from its pair sum, which lets its large current remain approximately constant for times much shorter than the inverse current magnitude. A crude inverse-gap-squared estimate would lose half of the logarithmic coefficient.

## Static current input

The product law gives

\[
\mathbb P(|g_j|>R)=\frac1{1+R^2},\qquad
m_2(B):=\mathbb E[|g_j|^2\mathbf1_{|g_j|\leq B}]
=\log(1+B^2)+\frac1{1+B^2}-1.
\tag{6}
\]

The magnitudes of any finite consecutive collection of bond currents are independent. Their directions need not be independent. The joint law is globally rotation invariant, so an event depending only on those magnitudes satisfies

\[
\mathbb E[(a\cdot g_j)^2\mathbf1_E]
=\frac{|a|^2}3\mathbb E[|g_j|^2\mathbf1_E].
\tag{7}
\]

For any deterministic finitely supported vector coefficients `a_j`, the single-large-term argument gives

\[
\lim_{R\to\infty}R^2
\mathbb P\left(\left|\sum_ja_j\cdot g_j\right|>R\right)
=\frac13\sum_j|a_j|^2.
\tag{8}
\]

To see (8), isotropy and (6) give tail constant `|a_j|²/3` for each term. The event that two distinct terms exceed `εR` has probability `O(R^{-4})`, by independence of the two magnitudes. Outside this event, one term determines the sum's threshold up to `1±(m−1)ε`, where `m` is the fixed number of terms. Taking `R→∞` followed by `ε→0` proves (8). This is also established in the accompanying critical-current-field note.

The actual packet derivative is

\[
Y=AX=\kappa\sum_ja_j\cdot g_j\in L^p,
\qquad1<p<2.
\tag{9}
\]

It follows from (8) that `P(|Y|>R)∼c_X/R²`. In particular,

\[
\mathbb E[Y^2\mathbf1_{|Y|\leq B}]\sim2c_X\log B,
\qquad
\mathbb E[|Y|\mathbf1_{|Y|>B}]\sim\frac{2c_X}B.
\tag{10}
\]

## Sharp upper bound from stationarity

The following argument uses no local equation beyond the existence of the integrable derivative. Let `Δ_tX=G_tX−X` and `q_t=||Δ_tX||₂`. The `L^p` group identity gives `Δ_tX=∫₀ᵗG_sY ds`. Since `X` is bounded, `||Δ_tX||∞≤2||X||∞`. Split `Y` at `|Y|=B`. Multiplication by the bounded increment, stationarity, Cauchy–Schwarz, and Minkowski give

\[
q_t^2
\leq tq_t\|Y\mathbf1_{|Y|\leq B}\|_2
+2t\|X\|_\infty
\mathbb E[|Y|\mathbf1_{|Y|>B}].
\tag{11}
\]

For `B=t^{-1}` and `t↓0`, (10) implies

\[
(q_t/t)^2
\leq(q_t/t)\sqrt{2c_X\log(1/t)(1+o(1))}+O(1).
\]

Solving this quadratic inequality proves

\[
\limsup_{t\downarrow0}\frac{q_t^2}{t^2\log(1/t)}\leq2c_X.
\tag{12}
\]

The exact coefficient is retained because the high-current contribution is paired with the bounded increment rather than squared by itself.

## Local pair cancellation and a stopping estimate

Let `I=[l,r]` be a fixed finite interval of bond indices containing the support of `a` in its interior. Fix `K≥1`, `0<β<1`, and put `B=t^{-β}`. For each `j` with `a_j≠0`, define an initial event

\[
E_j(t)=\{2K<|g_j(0)|\leq B\}
\cap\bigcap_{i\in I\setminus\{j\}}\{|g_i(0)|\leq K\}.
\tag{13}
\]

These events are pairwise disjoint. Put

\[
s_i=n_i+n_{i+1},\qquad
 d_i=n_i-n_{i+1},\qquad
 |g_i|^2=\frac4{|s_i|^2}-1.
\tag{14}
\]

The exact continuity equation cancels the internal current:

\[
\boxed{\dot s_i=\kappa(g_{i+1}-g_{i-1}).}
\tag{15}
\]

Let `d_K=2/√(1+K²)` and choose a fixed `η>0` such that `κη<d_K/8`. Define the boundary-control event

\[
F_t=\left\{
\int_0^t(|g_{l-1}(s)|+|g_{r+1}(s)|)\,ds\leq\eta
\right\}.
\tag{16}
\]

On `E_j(t)∩F_t`, for all sufficiently small `t` depending on the fixed parameters, a standard first-exit argument gives

\[
\inf_{0\leq s\leq t}|s_i(s)|\geq d_K/2
\quad(i\in I\setminus\{j\}),
\qquad
\inf_{0\leq s\leq t}|s_j(s)|\geq |s_j(0)|/2.
\tag{17}
\]

Here are the bounds closing that argument. Until the first exit, all noncentral currents in `I` are bounded by `2√(1+K²)`, and the central current is bounded by `2√(1+|g_j(0)|²)≤2√(1+B²)`. The central pair sum changes by at most `CκKt` by (15), whereas its initial length is at least `2/√(1+B²)`. Each noncentral pair sum changes by at most `Cκ(K+B)t+κη`. Since `tB=t^{1−β}→0`, both bounds are strictly smaller than the relevant half-length for all sufficiently small `t`. They contradict any first exit. The finite interval's endpoints are controlled by (16); no estimate on infinitely many denominators is needed.

For the central current, use `g_j=d_j×s_j/|s_j|²`. From (1),

\[
\dot d_j=2\kappa g_j-\kappa(g_{j-1}+g_{j+1}).
\]

Since `(d_j×s_j)×s_j=−|s_j|²d_j`, differentiation yields the pointwise bound

\[
|\dot g_j|
\leq\frac{C\kappa(1+|g_{j-1}|+|g_{j+1}|)}{|s_j|^2}.
\tag{18}
\]

Thus (17) gives, throughout this good event,

\[
\sup_{0\leq s\leq t}|g_j(s)-g_j(0)|
\leq C_{\kappa,K}\,t[1+|g_j(0)|^2].
\tag{19}
\]

All other currents entering `Y` remain bounded by a constant depending on `K`. Consequently

\[
\left|\frac{\Delta_tX}t-\kappa a_j\cdot g_j(0)\right|
\leq C_{v,\kappa,K}\bigl[1+t(1+|g_j(0)|^2)\bigr]
\quad\text{on }E_j(t)\cap F_t.
\tag{20}
\]

## Boundary exceptional event

For every fixed `p∈(1,2)`, stationarity and Minkowski imply

\[
\left\|\int_0^t(|g_{l-1}(s)|+|g_{r+1}(s)|)\,ds\right\|_p
\leq2t\|g_0\|_p.
\]

Therefore

\[
\mathbb P(F_t^c)\leq C_{p,K,\kappa}t^p.
\tag{21}
\]

Choose `max(1,2β)<p<2`. The possible loss in the central squared current after intersecting with `F_t` is bounded by

\[
\mathbb E[(a_j\cdot g_j(0))^2\mathbf1_{E_j(t)\cap F_t^c}]
\leq |a_j|^2B^2\mathbb P(F_t^c)
=O(t^{p-2\beta})=o(1).
\tag{22}
\]

No independence between the initial central current and the later boundary event is used. The ability to choose `p` arbitrarily close to two is what permits every `β<1`.

## Sharp lower bound

The error on the right side of (20) has uniformly bounded squared expectation on `E_j(t)∩F_t`: from (6),

\[
\mathbb E[|g_j|^4\mathbf1_{|g_j|\leq B}]=O(B^2),
\]

so its squared expectation is bounded by `C[1+t²B²]=O(1)` as `t↓0`.

For any `ε∈(0,1)`, use `|u+e|²≥(1−ε)|u|²−ε^{-1}|e|²`, sum over the disjoint events (13), and apply (20)–(22). This gives

\[
\frac{\|\Delta_tX\|_2^2}{t^2}
\geq(1-\varepsilon)\kappa^2
\sum_j\mathbb E[(a_j\cdot g_j(0))^2\mathbf1_{E_j(t)}]
-O_{v,\kappa,K,\varepsilon}(1)-o(1).
\tag{23}
\]

Let `m=|I|`. Independence of the initial magnitudes and rotational invariance (7) give the exact factorization

\[
\mathbb E[(a_j\cdot g_j(0))^2\mathbf1_{E_j(t)}]
=\frac{|a_j|^2}3
\left(\frac{K^2}{1+K^2}\right)^{m-1}
[m_2(B)-m_2(2K)].
\tag{24}
\]

Since `m₂(t^{-β})∼2β log(1/t)`, divide (23) by `log(1/t)` to obtain

\[
\liminf_{t\downarrow0}
\frac{\|\Delta_tX\|_2^2}{t^2\log(1/t)}
\geq\frac{2\kappa^2}3
(1-\varepsilon)\beta
\left(\frac{K^2}{1+K^2}\right)^{m-1}
\sum_j|a_j|^2.
\tag{25}
\]

First let `ε↓0`, then `K→∞`, then `β↑1`. Together with (12) this proves (3) for positive times. Stationarity makes the increment norm even in time and completes the proof of (3)–(4).

## Spectral consequence

Let `H=−iA` be the self-adjoint time generator on the selected flow's `L²` space, and let `ν_X` be the positive temporal spectral measure of `X`. Its mass is `V_X`, and for real `X` it is symmetric. Thus

\[
\mathbb E[XG_tX]=\int\cos(\omega t)\,\nu_X(d\omega).
\tag{26}
\]

The cusp gives an exact large-frequency Abel cutoff:

\[
\boxed{
\int\frac{z^2\omega^2}{z^2+\omega^2}\,\nu_X(d\omega)
\sim2c_X\log z,
\qquad z\to\infty.
}
\tag{27}
\]

Indeed, the left side equals

\[
z^2\left[V_X-z\int_0^\infty e^{-zt}\mathbb E[XG_tX]dt\right].
\]

Insert (4), put `u=zt`, and use `∫₀∞e^{-u}u²du=2`. Boundedness of the covariance controls the part of the Laplace integral outside any fixed small-time interval.

In fact (27) implies the corresponding sharp hard-cutoff law without an additional Tauberian hypothesis:

\[
\boxed{
\int_{|\omega|\leq R}\omega^2\,\nu_X(d\omega)
\sim2c_X\log R,
\qquad R\to\infty.
}
\tag{28}
\]

To prove it, write the left side of (27) as `S(z)` and the left side of (28) as `U(R)`. For any fixed `ε∈(0,1)`,

\[
U(R)\leq(1+\varepsilon^2)S(R/\varepsilon).
\]

Also `R²ν_X(|ω|>R)≤2S(R)`, hence for fixed `δ∈(0,1)`,

\[
S(\delta R)\leq U(R)+2\delta^2S(R).
\]

Divide by `2c_X log R`, use (27), and then let `ε,δ↓0`. This proves (28).

Consequently every finite spin packet belongs to `D(|H|^s)` for `0<s<1`, but a nonzero packet does not belong to `D(H)`. For the first assertion, (27) bounds the temporal tail by `O(log R/R²)`, which has every moment below order two. For the second, (28) makes the second spectral moment infinite. Neither (27) nor (28) asserts a pointwise frequency density or an exact `R^{-2}` spectral tail; a logarithmic truncated-moment asymptotic does not determine that finer information.

## Local spatial form and limitation

Polarization of (3) determines the leading increment covariance of any two finite spin packets. The translation- and reflection-invariant selected flow therefore has, for every fixed spatial separation `r`,

\[
\boxed{
3\mathbb E[n_r^z(t)n_0^z(0)]
=\delta_{r0}
-\kappa^2(2\delta_{r0}-\delta_{r1}-\delta_{r,-1})
 t^2\log(1/|t|)
+o(t^2\log(1/|t|)).
}
\tag{29}
\]

One may equivalently state the always-valid polarized increment formula before invoking reflection. Equation (29) says that the leading small-time covariance loss at a site goes to its two immediate neighbors. No uniform summation of its remainder over all `r` is asserted.

For the normalized coarse packet `S_N(f)=√(3/N)∑f(j/N)n_j^z`, (4) gives at each fixed `N`

\[
\|S_N(f)\|_2^2-\mathbb E[S_N(f)G_tS_N(f)]
\sim\frac{\kappa^2}N
\sum_j[f(j/N)-f((j+1)/N)]^2\,
 t^2\log(1/|t|).
\tag{30}
\]

Its coefficient is asymptotic to `κ²N^{-2}||f′||₂²` as `N→∞`. The proof does not give a uniform remainder when `N` and time vary together. The result identifies the selected chain's ultraviolet spin spectral behavior; it does not estimate its low-frequency spectral weight at `N^{-3/2}`, and therefore does not settle the stationary KPZ question.

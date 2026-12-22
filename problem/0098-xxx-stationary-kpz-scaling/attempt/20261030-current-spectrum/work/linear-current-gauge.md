# Linear current-gauge optimum and a nonlocal low-frequency bridge

Date: 2026-10-31 (Asia/Shanghai). Status: new analytic optimality theorem for the full deterministic linear spin-gauge class; exact nonlocal current decomposition; the stated improvement of the long-time bound remains conditional on an explicitly isolated spatial covariance estimate. No numerical simulation was performed.

## Goal and source

This note asks whether the selected critical Ishimori current bound

\[
\left\|\int_0^TG_tg_0^z\,dt\right\|_2^2
\leq C_\kappa T\sqrt{\log(e+T)}
\tag{1}
\]

can be improved using a better spatial spin primitive. The reference [time-integrated-current theorem](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/regularized-current-resolvent.md) proves (1), after its current and clock normalization are converted to

\[
A n_j=\kappa(g_j-g_{j-1}),\qquad
 g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{2}
\]

The equilibrium law is product uniform. The current has `P(|g_j|>R)=1/(1+R²)` and belongs to every `L^p`, `1<p<2`, but not `L²`. The accompanying [current fluctuation theorem](critical-current-field.md) identifies the logarithmic current CLT and its exact fractional-moment limit.

The logarithm in (1) is not an artifact of flat spatial averaging within the deterministic linear gauge class. Its source cost is sharp for every finite real linear combination of spins, including signed, nonuniform, and two-sided combinations. A nonlinear or genuinely time-regularized estimate is necessary to go beyond this class.

## Uniform source lower bound for every linear spin gauge

Fix `1<p<2`. Let

\[
b=\sum_jb_jn_j^z,\qquad b_j\in\mathbb R
\]

be finitely supported, and define

\[
R_b=g_0^z-Ab=\sum_jw_jg_j^z,
\qquad
w_j=\delta_{j0}-\kappa(b_j-b_{j+1}),
\qquad
M=\kappa^2\sum_jb_j^2.
\tag{3}
\]

Then `Σ_jw_j=1`, and there is a constant depending only on `p` such that

\[
\boxed{
\|R_b\|_p\geq c_p
\sqrt{\frac{\log(e+M)}{1+M}}.
}
\tag{4}
\]

This estimate is independent of the support size and of the signs of the coefficients. In particular taking a much longer but nonuniformly weighted primitive cannot remove the logarithm at a fixed static gauge cost.

### Locate a short interval with nonzero residual mass

Choose `N=⌈64(1+M)⌉`. The pairs of sites `−L,L+1`, for `0≤L<N`, are disjoint. Therefore

\[
\sum_{L=0}^{N-1}\kappa^2(b_{-L}^2+b_{L+1}^2)\leq M.
\]

For at least one such `L`, both boundary coefficients obey

\[
\kappa|b_{-L}|+\kappa|b_{L+1}|<\frac14.
\]

The residual weight in the interval `I=[−L,L]` consequently satisfies

\[
W_I:=\sum_{j=-L}^Lw_j
=1-\kappa(b_{-L}-b_{L+1})\geq\frac34,
\qquad |I|\leq C(1+M).
\tag{5}
\]

Conditional expectation onto the spins at sites `−L,…,L+1` removes every exterior bond current. For a boundary-crossing current this uses the zero conditional mean after one endpoint spin is averaged; for a disjoint current it uses its zero mean. Conditional expectation is an `L^p` contraction, hence

\[
\|R_b\|_p\geq\left\|\sum_{j\in I}w_jg_j^z\right\|_p.
\tag{6}
\]

### A second projection isolates independent currents

Partition `I` into its three residue classes modulo three. Some class `I_q` has signed weight at least `W_I/3≥1/4`. Retain only the spins in the disjoint pairs `{j,j+1}`, `j∈I_q`, and condition on these spins.

Each current with `j∉I_q` contains an averaged endpoint, so it disappears. The retained currents use disjoint spin pairs and are therefore independent. Another `L^p` contraction gives

\[
\left\|\sum_{j\in I}w_jg_j^z\right\|_p
\geq\left\|\sum_{j\in I_q}w_jg_j^z\right\|_p.
\tag{7}
\]

This projection is why no false independence assumption for adjacent currents enters the proof.

Let `m=|I_q|` and `a=Σ_{j∈I_q}|w_j|≥1/4`. The retained currents are iid and symmetric, so changing the sign of a coefficient does not change the sum's law. Convexity of the `p`th absolute moment, followed by averaging over all permutations of the nonnegative coefficients, gives

\[
\left\|\sum_{j\in I_q}w_jg_j^z\right\|_p
\geq\frac am\left\|\sum_{r=1}^mY_r\right\|_p,
\tag{8}
\]

where the `Y_r` are independent copies of one bond-current component.

The iid version of the proved current CLT gives

\[
\frac{\sum_{r=1}^mY_r}{\sqrt{m\log m}}
\Longrightarrow N(0,1/3),
\]

with convergence of every absolute moment below two. Enlarging a constant to cover finitely many small `m` therefore gives

\[
\left\|\sum_{r=1}^mY_r\right\|_p
\geq c_p\sqrt{m\log(e+m)}\quad(m\geq1).
\tag{9}
\]

Since `m≤C(1+M)` and `log(e+m)/m` is decreasing, (6)–(9) prove (4).

## Matching triangular gauge

For `n≥1`, take

\[
b^{(n)}=-\frac1\kappa\sum_{j=1}^n
\left(1-\frac{j-1}n\right)n_j^z.
\tag{10}
\]

Direct telescoping gives

\[
Ab^{(n)}=g_0^z-\frac1n\sum_{j=1}^ng_j^z,
\qquad
M_n=\sum_{j=1}^n\left(1-\frac{j-1}n\right)^2
=\frac{(n+1)(2n+1)}{6n}\asymp n.
\tag{11}
\]

The reference truncation bound, or the proved current CLT together with its uniform fractional-moment estimate, gives

\[
\left\|\frac1n\sum_{j=1}^ng_j^z\right\|_p
\leq C_p\sqrt{\frac{\log(e+n)}n}.
\tag{12}
\]

Thus (4) is sharp in order. Flat triangular gauges already optimize the current-source scaling over the entire class (3), up to constants.

For fixed `κ`, one can state the resulting limitation of the elementary current estimate quantitatively:

\[
\boxed{
\inf_{b\text{ finite linear}}
\left[2\|b\|_2+T\|g_0^z-Ab\|_p\right]
\asymp_{p,\kappa}
\sqrt T\,[\log(e+T)]^{1/4},
\qquad T\to\infty.
}
\tag{13}
\]

Here `||b||₂²=M/(3κ²)`. For the lower bound, split at `M_*=κT√log(e+κT)`: above this value the gauge term alone has the asserted size; below it, the decreasing lower bound (4) makes the residual term at least that large. The triangular gauge with `n` of order `M_*` supplies the matching upper bound. If the clock dependence is retained explicitly, the size is `√(T/κ)[log(e+κT)]^{1/4}` in the regime `κT→∞`.

Equation (13) concerns a proof certificate that estimates the coboundary by `2||b||₂` and the residual time integral by `T||R_b||_p`. It is not a lower bound on the actual dynamical current variance. Cancellation between different times, or between the two terms of the decomposition, can beat that certificate and is not ruled out.

## A stronger finite-cylinder obstruction

A smooth finite-cylinder correction cannot even leave a square-integrable residual:

\[
\boxed{
B\in C^1((S^2)^{[a,b]})
\quad\Longrightarrow\quad
 g_0^z-AB\notin L^2.
}
\tag{14}
\]

Here `AB` is the classical derivative away from antiparallel pairs. To prove (14), suppose otherwise and inspect the rightmost site on which `B` depends. If that site is `b≥1`, vary the exterior spin `n_{b+1}` toward `−n_b` while fixing the other spins in a generic nonsingular configuration. The only divergent term is

\[
-\kappa\,g_b\cdot\nabla_{n_b}B.
\]

The singular current has arbitrary tangent-plane direction and a logarithmically divergent conditional second moment. Thus square integrability forces the tangential gradient of `B` in `n_b` to vanish. Remove that site and repeat. If the support lies entirely to the left of site zero, varying `n_1` toward `−n_0` leaves an uncancelled `g_0^z` singularity, which is impossible.

The remaining case has rightmost site zero. At its exterior bond, integrability forces

\[
\nabla_{S^2,n_0}B=\kappa^{-1}\nabla_{S^2,n_0}n_0^z.
\]

Hence `B=n_0^z/κ+B_1`, with `B_1` independent of `n_0`. Substituting into the residual changes the problem to `g_{-1}^z-AB_1`. Repeating moves the singular boundary left until the finite support is exhausted, leaving a bare bond current. This contradiction proves (14).

The same exterior-bond argument with no target current proves that every smooth finite-cylinder function in the `L²` generator domain is constant. Smooth finite cylinders therefore cannot serve as a nontrivial `L²` generator core at this critical state, even though each coordinate trajectory is classically smooth. Time-averaged cylinders remain available as genuine domain vectors.

A configuration-dependent random cluster can have unbounded support and is not covered by (14). Such a construction would still need to control the derivatives of its changing boundary. A cutoff based on one bond length is invariant under that bond's own fast motion but changes under the two neighboring bond motions. Exponential static tails of bad-cluster length do not, by themselves, prove that these derivative terms have finite variance.

## An exact nonlocal correction that already has finite variance

A finite-variance correction is nevertheless available once nonlocality from the true time flow is allowed. Write

\[
I_t=\int_0^tG_sg_0^z\,ds.
\]

The reference theorem gives a locally bounded, continuous `L²` version of `I_t`. For any fixed `h>0`, define

\[
\boxed{
B_h=-\frac1h\int_0^h I_s\,ds,
\qquad
R_h=\frac{I_h}h.
}
\tag{15}
\]

Both observables belong to `L²`, and in every `L^p`, `1<p<2`, the group-integral domain identity gives

\[
\boxed{g_0^z=AB_h+R_h.}
\tag{16}
\]

Indeed `AI_s=G_sg_0^z-g_0^z`, so differentiating the averaged integral gives (16). This does not put `B_h` in the `L²` generator domain: its derivative still contains the nonsquare-integrable current.

Thus existence of a finite-variance residual is already settled by time regularization. The unresolved requirement for the long-time improvement is its spatial covariance, not its one-point variance.

## The exact spatial estimate that would remove the logarithm

Let `R_{h,j}` and `B_{h,j}` be spatial translates of (15). Define the nonnegative Fejér constant

\[
K_h:=\sup_{n\geq1}
 n\left\|\frac1n\sum_{j=1}^nR_{h,j}\right\|_2^2.
\tag{17}
\]

The conditional implication is

\[
\boxed{
K_h<\infty\text{ for one fixed }h>0
\quad\Longrightarrow\quad
\|I_T\|_2^2\leq C\left[
\frac{T\sqrt{K_h}}\kappa+\|B_h\|_2^2+\kappa^{-2}
\right]
\quad(T\geq1).
}
\tag{18}
\]

In particular it would improve (1) to `O(T)` for this point current. This is not a proof of a translation-summed Drude statement or of the KPZ profile.

For completeness, put

\[
q_j=n_j^z-\kappa(B_{h,j}-B_{h,j-1}).
\]

Equations (2) and (16) give

\[
Aq_j=\kappa(R_{h,j}-R_{h,j-1}).
\tag{19}
\]

Both sides now have the integrability needed for the `L²` group identity; thus `q_j` is in the `L²` generator domain. Define

\[
C_n=-\frac1\kappa\sum_{j=1}^n
\left(1-\frac{j-1}n\right)q_j.
\]

Then

\[
AC_n=R_{h,0}-\frac1n\sum_{j=1}^nR_{h,j}.
\]

Telescoping the `B_h` part of `q` gives

\[
\|C_n\|_2\leq C\kappa^{-1}\sqrt n+2\|B_h\|_2.
\]

Combining this with (16), integrating in time, and using (17),

\[
\|I_T\|_2
\leq C\kappa^{-1}\sqrt n+C\|B_h\|_2
+T\sqrt{K_h/n}.
\tag{20}
\]

Choose `n` of order `1+κT√K_h` to prove (18). The case `K_h=0` means `R_h=0` by taking `n=1` and is even simpler.

## Relation to the spin structure factor

Let `F(k,h)` be the normalized spin covariance multiplier, so at equal time the one-spin covariance is `1/3` times the identity and `|F|≤1`. The point current `R_h` has no spatial invariant atom: it is a zero-mean, translation-covariant observable of the ergodic iid spin probability space. Its spatial spectral measure is absolutely continuous away from zero, with density

\[
\boxed{
\rho_h(k)=
\frac{2[1-\operatorname{Re}F(k,h)]}
{3\kappa^2h^2|1-e^{ik}|^2},
\qquad k\ne0,
}
\tag{21}
\]

relative to `dk/(2π)`. Equation (21) is the Fourier form of

\[
G_hn_j^z-n_j^z=\kappa h(R_{h,j}-R_{h,j-1}).
\]

The finite point variance proves that `ρ_h` is integrable, but does not prove that it is bounded near zero. The condition (17) is exactly boundedness of its Fejér averages at zero:

\[
K_h=\sup_n\int_{-\pi}^{\pi}
\frac1n\left|\sum_{j=1}^ne^{ikj}\right|^2
\rho_h(k)\,\frac{dk}{2\pi}.
\tag{22}
\]

A bound `1−Re F(k,h)≤C_hk²` near zero is sufficient for (17), and absolute summability of the covariances of `R_h` is also sufficient. Neither stronger condition is claimed to be equivalent to (17).

The exact small-time finite-packet cusp does not establish (17), because its remainder is not uniform over packet widths. The current CLT likewise identifies an instantaneous static source, not the covariance after time integration. At present no proof of (17), no adaptive-cluster correction with the required spatial control, and no improvement of (1) is obtained.

The new result retained from this branch is the sharp obstruction (4), (13), and (14). It removes deterministic linear gauge optimization, and every smooth finite-cylinder correction, from the candidates for eliminating the remaining logarithm. The precise productive replacement is a spatial covariance estimate for the already constructed nonlocal residual (15).

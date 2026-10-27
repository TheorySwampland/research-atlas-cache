# Translated logarithmic energy and vector-zero integrability

Date: 2026-10-28. Tenth continuation. This lemma is the missing analytic step for passing from the narrow logarithmic Fourier tube to a compact part of the larger pole-free product domain. It controls the additional **zeros**, not poles, of the full vector factor. No saddle, numerical extremizer or phase grid is used.

## A uniform translate lemma

Use normalized circle Haar measure. For a probability measure \(\rho\), write
\[
z_m=\int e^{im\theta}\,d\rho(\theta),\qquad
\mathscr H(\rho)=\sum_{m\ge1}\frac{|z_m|^2}{m}<\infty.
\]
Define the nonnegative logarithmic kernel
\[
k(t)=\log\frac{2}{|1-e^{it}|},\qquad
k_s(t)=\log\frac{2}{|1-se^{it}|},\quad 0<s<1.
\]
The value of \(k\) at zero is \(+\infty\). For \(0<r\le1\), let \(\rho_r\) be the Poisson convolution with moments \(r^{|m|}z_m\), with \(\rho_1=\rho\).

**Lemma.** Every translated pair energy is finite, and
\[
\iint k(\theta-\phi-t)\,d\rho(\theta)d\rho(\phi)
=\log2+\sum_{m\ge1}\frac{|z_m|^2\cos(mt)}m.
\tag{1}
\]
The series is uniformly convergent in \(t\). Moreover, the family of random variables \(k(\theta-\phi-t)\), integrated against \(\rho_r\otimes\rho_r\), is uniformly integrable simultaneously in \(0<r\le1\) and \(t\in\mathbb T\):
\[
\lim_{L\to\infty}\sup_{r,t}
\iint k(\theta-\phi-t)\,
\mathbf1_{\{k(\theta-\phi-t)>L\}}\,d\rho_r(\theta)d\rho_r(\phi)=0.
\tag{2}
\]
A bound on \(\mathscr H\) alone for an arbitrary varying family of measures is **not** asserted to imply (2). Here the Fourier-energy tail is dominated by that of the single fixed measure \(\rho\).

### Proof

The elementary identity
\[
|1-se^{it}|^2=s|1-e^{it}|^2+(1-s)^2
\]
gives
\[
D_s(t):=k(t)-k_s(t)-\tfrac12\log s\ge0.
\tag{3}
\]
For \(s<1\), the absolutely convergent logarithmic series gives
\[
\iint k_s(\theta-\phi-t)\,d\rho^2
=\log2+\sum_{m\ge1}s^m|z_m|^2\cos(mt)/m.
\]
Fatou's lemma, using \(k_s\ge0\), first proves integrability of \(k\) and an upper bound by the finite limit of this expression. Inequality (3) then dominates \(k_s\) by the integrable function \(k-\frac12\log s\), for \(s\) bounded away from zero. Dominated convergence proves (1). Absolute summability of \(|z_m|^2/m\) proves uniform convergence in the translate.

Apply (1) to \(\rho_r\) and integrate (3). Since \(|(\rho_r)_m|\le|z_m|\),
\[
0\le\iint D_s(\theta-\phi-t)\,d\rho_r^2
\le\varepsilon_\rho(s):=
\sum_{m\ge1}(1-s^m)\frac{|z_m|^2}{m}-\tfrac12\log s.
\tag{4}
\]
The right side tends to zero as \(s\uparrow1\), uniformly in \(r,t\). At fixed \(s\), \(k_s\) is bounded. If
\[
L>2\max\{0,\sup k_s+\tfrac12\log s\},
\]
then \(k>L\) implies \(k\le2D_s\). Consequently the integral in (2) is at most \(2\varepsilon_\rho(s)\). Choose \(s\) first and then \(L\). This proves (2), with no interchange of an uncontrolled infinite logarithmic tail.

## Application to a complete vector factor

Let \(v\ne0\), let \(d\) be real, and put
\[
z=e^{i\Delta-d},\qquad
\ell_v(\Delta,d)=\tfrac12\log|(1-vz)(1-v/z)|.
\]
For every \(R>0\),
\[
|1-Re^{it}|^2\ge R|1-e^{it}|^2.
\]
Apply this with \(R=|v|e^{-d}\) and \(R=|v|e^d\). The two radial-displacement terms cancel, giving the exact bound
\[
\boxed{
\ell_v(\Delta,d)\ge
\tfrac12\log|v|+\log2
-\tfrac12 k(\Delta+\arg v)-\tfrac12 k(\Delta-\arg v).
}
\tag{5}
\]
Only the periodic translates matter; a branch of \(\arg v\) is unnecessary. If \(|d|\) is uniformly bounded and \(v\) ranges over a compact subset of \(\mathbb C^*\), the same logarithm is bounded above uniformly. Therefore its negative part is controlled by a constant plus two translated logarithmic kernels.

This remains true when a vector zero lies on the deformed contour, when distinct vector zeros coincide, or when a zero first appears tangentially. It neither divides by the factor nor differentiates its logarithm. In particular it does not introduce a spurious residue at a zero of a holomorphic integrand.

Equation (1) shows that \(\ell_v\) is integrable against every finite-Haar-energy probability measure, for **any bounded real displacement function** \(d=d(\theta,\phi)\). This includes the displacement depending on the same measure through its low Fourier moments. Finite logarithmic energy also excludes atoms, so the collision diagonal has zero pair measure.

## Stability under Poisson approximation

Suppose a compact parameter family \(\xi\) has pair kernels
\[
\tfrac12 K_\xi(\rho;\theta,\phi)
=\log|1-e^{i(\theta-\phi)}|
+A_\xi(\rho;\theta,\phi)
+\sum_{j=1}^{J}\ell_{v_j(\xi)}
 \bigl(\theta-\phi,d_\xi(\rho;\theta,\phi)\bigr),
\tag{6}
\]
where \(A_\xi\) and \(d_\xi\) are bounded continuous functions of their arguments, including weakly varying \(\rho\), and each nonzero \(v_j\) stays in a compact subset of \(\mathbb C^*\). Assume also that
\[
\max\{K_\xi,-L\}
\]
is continuous, uniformly on the compact parameter/measure/angle space, for every finite \(L\). This last assertion holds for the logarithm of a bounded continuous product, with its zeros assigned value \(-\infty\).

For every fixed finite-Haar-energy \(\rho\), (2) and (5) give uniform integrability of the negative parts in (6) along \(\rho_r\), including uniformly varying translates. Finite sums preserve uniform integrability. Truncated kernels are uniformly continuous, and \(\rho_r\to\rho\) weakly. It follows that
\[
\boxed{
\sup_\xi\left|
\tfrac12\iint K_\xi(\rho_r)\,d\rho_r^2
-\tfrac12\iint K_\xi(\rho)\,d\rho^2
\right|\longrightarrow0\quad(r\uparrow1).
}
\tag{7}
\]
The same truncation argument proves continuity in \(\xi\) of the energy of each fixed finite-energy measure. Thus a moving zero does not invalidate the approximation. One first fixes a logarithmic cutoff, passes the weak or parameter limit for the continuous kernel, and only then removes that cutoff using (2).

For the collective graph in the companion theorem, the removable Haar ratio is continuous as well. If \(h\) is a periodic continuously differentiable real function, then
\[
\frac{\sinh[(h(\theta)-h(\phi))/2]}
     {\sin[(\theta-\phi)/2]}
\]
has the continuous diagonal extension \(h'(\theta)\). On compact bounded smooth families it is uniformly bounded. Its squared modulus is independent of the sign choice for a representative of the angular difference, which makes the associated logarithmic ratio periodic. This supplies the bounded continuous term \(A_\xi\) in (6).

## Independent-sample version

Let \(\rho=w\,d\theta/(2\pi)\) have a smooth strictly positive density, and let \(\rho_N\) be the empirical measure of independent samples from it. Consider the kernel in (6) evaluated at \((\rho_N;\theta_1,\theta_2)\). The displacement can depend on all samples, including the first two.

For each truncation the expectation converges, uniformly in compact \(\xi\)-sets, to its integral at \(\rho\). Indeed \(\rho_N\to\rho\) weakly almost surely, and compact uniform continuity handles both the empirical dependence and the parameters. The negative-part domination (5) does not depend on the empirical displacement. The pair \((\theta_1,\theta_2)\) always has law \(\rho\otimes\rho\); boundedness of \(w\) makes translated logarithmic tails uniformly integrable. Removing the cutoff therefore yields
\[
\boxed{
\sup_\xi\left|
\mathbb E K_\xi(\rho_N;\theta_1,\theta_2)
-\iint K_\xi(\rho;\theta,\phi)\,d\rho^2
\right|\longrightarrow0.
}
\tag{8}
\]
No conditioning on a trace and no independence between \(\rho_N\) and the two selected samples is assumed. This is precisely the point needed for the total-variation Jensen lower bound.

## Scope

The logarithmic Fourier expansion and Poisson smoothing used here are standard; the complete translate estimate, its uniform-integrability consequence and the displacement-independent factor bound are derived explicitly above. Their application to the physical product is in [pole-free-collective-pressure.md](pole-free-collective-pressure.md). None of these positive-measure statements proves noncancellation of the signed gauge integral or the filtered coefficient norm from the ninth continuation.

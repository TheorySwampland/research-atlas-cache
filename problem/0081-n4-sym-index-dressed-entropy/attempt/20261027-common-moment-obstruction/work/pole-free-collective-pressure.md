# Exact collective pressure across vector zeros in the pole-free product domain

Date: 2026-10-28. Tenth continuation. The complete elliptic product is retained. This note removes the logarithmic Fourier-tube restriction from the **total-variation pressure theorem** and allows finitely many collective harmonics. The matching lower rate is for that total variation only, not for the signed index or the scalar-filtered coefficient norm.

The original product identity and its finite-rank cutoff upper bound already occur in the pinned upstream batch 58. The new steps are the uniform control of moving vector-zero singularities, density of smooth trial measures for the exact singular energy, continuity of its variational value across those zeros, and a matching pressure limit uniform in all physical phases and in a compact family of collective graphs. These steps use [the translated-energy lemma](vector-zero-log-energy.md).

## Compact admissible family

Let \(\mathcal B\) be a compact subset of the original strict logarithmic-radius chamber
\[
K=\{\beta:\beta_i>0\ (i=1,2,3,4),\quad
                 \beta_1+\beta_2+\beta_3-\beta_4>0\}.
\]
Retain all four independent angles \(\omega\in\mathbb T^4\), and put
\[
(x_1,x_2,x_3,p)=e^{-\beta+i\omega},\qquad
q=x_1x_2x_3/p,
\]
\[
f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)},\qquad
\mathcal C=\exp\sum_{m\ge1}f_m/m.
\tag{1}
\]
Fix a finite harmonic degree \(J\) and a compact set \(T\subset\mathbb R^J\). For \(t\in T\), define the real odd function
\[
H_t(\theta)=\sum_{j=1}^J t_j\sin(j\theta),\qquad
h_{t,\rho}(\theta)=\int H_t(\theta-\phi)\,d\rho(\phi).
\tag{2}
\]
Set
\[
b_* =\min_{\beta\in\mathcal B,\ i\le3}\beta_i,\quad
h_0=\max_{t\in T}\|H_t\|_\infty,\quad
h_1=\max_{t\in T}\|H_t'\|_\infty,
\qquad 2h_0<b_*.
\tag{3}
\]
The last condition supplies a strict compact margin from the chiral poles. It does **not** require \(2h_0<\min(\beta_4,\beta_1+\beta_2+\beta_3-\beta_4)\). In particular, small nomes' logarithmic Fourier-tube restrictions are not imposed. The theorem applies on any such compact family; finite local covers also give the corresponding assertion for compact mixed parameter families with a strict pointwise margin.

Write \(\xi=(\beta,\omega,t)\). The first-harmonic graph of the preceding batches is included by taking \(J=1\) and absorbing its step into \(t_1\). The physical source is never replaced by a finite-harmonic source.

## Complete pair product and its domain

Use the standard multiplicative elliptic gamma and theta products. The full unordered-pair factor is
\[
W(z)=-z^{-1}\theta(z;p)\theta(z;q)
 \prod_{j=1}^3\Gamma_e(x_jz;p,q)\Gamma_e(x_j/z;p,q).
\tag{4}
\]
The exact original SU index is
\[
\mathcal I_N=\frac{\mathcal C^{N-1}}{N!}
\int_{\mathbb T^N}\prod_{i<j}W(e^{i(\theta_i-\theta_j)})
\prod_i\frac{d\theta_i}{2\pi}.
\tag{5}
\]
This is the center-invariant U(N) Weyl representation with the original SU subtraction included. It has no extra decoupled U(1) factor.

Let \(X=\max_j|x_j|\). The chiral gamma factors have poles only at \(|z|\le X\) or \(|z|\ge X^{-1}\). They have no zeros in this annulus either: balancing gives \(|pq/x_j|=|x_kx_l|\le X^2<X\), so their zeros lie strictly further inside or outside. The vector factors have zeros but no poles on \(\mathbb C^*\). Therefore (4) is holomorphic throughout
\[
X<|z|<X^{-1}.
\tag{6}
\]
The possible vector zeros there are retained with their multiplicities, including coincident p- and q-translates. They are not contour obstructions of the pole type.

### Finite extraction of every potentially crossed vector zero

Choose nonnegative integers \(L_p,L_q\), once for the compact family, large enough that
\[
\max_{\beta\in\mathcal B}|p|^{L_p+1}e^{2h_0}<1,
\qquad
\max_{\beta\in\mathcal B}|q|^{L_q+1}e^{2h_0}<1.
\]
Define the **exact**, infinite coefficient sequence
\[
g_m=f_m+\sum_{k=1}^{L_p}p^{km}+\sum_{k=1}^{L_q}q^{km}.
\tag{7}
\]
The balanced source identity gives
\[
g_m=
\frac{\sum_{j=1}^3[x_j^m-(pq/x_j)^m]}{(1-p^m)(1-q^m)}
-\frac{p^{(L_p+1)m}}{1-p^m}
-\frac{q^{(L_q+1)m}}{1-q^m}.
\tag{8}
\]
Consequently \(|g_m|\le C r^m\) with uniform \(r e^{2h_0}<1\). There is a slightly wider collar on which the series below converges normally. On that collar the full pair factor is exactly
\[
\begin{split}
W(z)={}&(1-z)(1-z^{-1})
\prod_{k=1}^{L_p}(1-p^kz)(1-p^k/z)
\prod_{k=1}^{L_q}(1-q^kz)(1-q^k/z)\\
&\times\exp\left[\sum_{m\ge1}\frac{g_m}{m}(z^m+z^{-m})\right].
\end{split}
\tag{9}
\]
One can first check (9) in the common logarithmic convergence annulus and then continue holomorphically. This is a factorization, not a source truncation. The finite products carry every zero that could be crossed in the compact graph family, while the remaining exponential is nonvanishing and has its entire summable tail.

## Actual cycle, determinant and normalization

For real eigenangles let \(\rho_N=N^{-1}\sum_i\delta_{\theta_i}\), and set
\[
h_i=h_{t,\rho_N}(\theta_i)=\frac1N\sum_kH_t(\theta_i-\theta_k),
\qquad \zeta_i=\theta_i+i h_i.
\tag{10}
\]
Oddness gives \(\sum_i h_i=0\), so the determinant is preserved. The graph is periodic, permutation equivariant and common-rotation equivariant. Its real parts are the original angles, hence it is embedded. The homotopy \(\theta_i+i s h_i\), \(0\le s\le1\), obeys
\[
|\operatorname{Im}(\zeta_i-\zeta_j)|\le2h_0<b_*.
\]
It stays in (6), and holomorphic contour deformation preserves (5). Crossing a zero in (9) creates no residue. No logarithmic force equation is invoked at that zero.

Since \(H_t'\) is even, the real matrix \(Dh\) is symmetric. Its off-diagonal entries are \(-H_t'(\theta_i-\theta_j)/N\), its row sums vanish, and its operator norm is at most \(2h_1\). Thus
\[
1\le|\det(I+iDh)|\le e^{2h_1^2N}.
\tag{11}
\]
The center eigenvalue of the Jacobian is one. Negative Laurent traces on this graph remain holomorphic Laurent traces; they are not conjugates of the deformed positive traces.

Let \(\mathcal T_N^\xi\) be the full pullback total variation, including \(|\mathcal C|^{N-1}/N!\) and the Jacobian. Exact homology gives
\[
|\mathcal I_N(\beta,\omega)|\le\mathcal T_N^\xi.
\tag{12}
\]

## The singular exact energy

For any probability measure \(\rho\) put
\[
d_\rho(\theta,\phi)=h_{t,\rho}(\theta)-h_{t,\rho}(\phi),\qquad
z_\rho(\theta,\phi)=e^{i(\theta-\phi)-d_\rho(\theta,\phi)},
\]
\[
K_\xi(\rho;\theta,\phi)=\log|W(z_\rho(\theta,\phi))|,
\qquad
\mathscr E_\xi(\rho)=\tfrac12\iint K_\xi(\rho;\theta,\phi)\,d\rho^2,
\qquad V_\xi=\sup_\rho\mathscr E_\xi(\rho).
\tag{13}
\]
The logarithm is \(-\infty\) at a zero. It is uniformly bounded above, so its integral is unambiguously defined in \([-\infty,\infty)\).

For \(\Delta=\theta-\phi\), the half-kernel splits exactly as
\[
\begin{split}
\tfrac12K_\xi={}&\log|1-e^{i\Delta}|
+\tfrac12\log\left(1+\frac{\sinh^2(d_\rho/2)}{\sin^2(\Delta/2)}\right)\\
&+\operatorname{Re}\sum_{m\ge1}\frac{g_m}{m}
  \cos(m(\Delta+i d_\rho))
+\sum_{v\in\{p^k,q^l\}}\ell_v(\Delta,d_\rho).
\end{split}
\tag{14}
\]
The ratio in the first line has its continuous diagonal extension. The middle terms are bounded and continuous on the complete compact parameter/measure/angle space. Each term in the last sum satisfies the displacement-independent translated-logarithm bound in the companion lemma. In particular, for some uniform constant \(C\),
\[
K_\xi\ge-C-2k(\Delta)
-\sum_v\{k(\Delta+\arg v)+k(\Delta-\arg v)\}.
\tag{15}
\]
This estimate keeps the original phase translates and all their intersections. It does not require separated eigenvalues or transverse zero crossings.

The companion lemma proves that every finite-Haar-energy measure has finite energy (13), and that its Poisson approximants satisfy
\[
\sup_\xi|\mathscr E_\xi(\rho_r)-\mathscr E_\xi(\rho)|\to0.
\tag{16}
\]
Conversely, the bounded-above regular and vector terms in (14) give
\[
\mathscr E_\xi(\rho)\le C-\mathscr H(\rho).
\tag{17}
\]
Thus infinite Haar energy implies energy \(-\infty\). Smooth strictly positive densities suffice for the supremum in (13). The normalized Haar measure has \(h=0\), and each nonconstant Fourier/product contribution has mean zero, so its energy is zero. In particular \(0\le V_\xi<\infty\).

## Continuous truncation and pressure continuity

For \(R>0\), set
\[
K_{\xi,R}=\max(K_\xi,-R),\qquad
V_{\xi,R}=\max_\rho\tfrac12\iint K_{\xi,R}(\rho)\,d\rho^2.
\tag{18}
\]
The clipped kernel is continuous even at every collision and vector zero: it equals \(\log\max(|W|,e^{-R})\). The empirical dependence through \(h_{t,\rho}\) is continuous in the weak topology, uniformly over the compact finite-harmonic family. Hence \(V_{\xi,R}\) is continuous in \(\xi\), by compactness of the probability-measure space.

The energies decrease to (13). Compactness of maximizing measures, followed by comparison with each fixed cutoff, proves
\[
V_{\xi,R}\downarrow V_\xi.
\tag{19}
\]
The energy (13) is upper semicontinuous jointly in parameter and measure, as a decreasing limit of continuous energies. Its supremum is attained and is upper semicontinuous in the parameter. A maximizer has finite Haar energy by (17). On the other hand, the energy of each fixed finite-energy trial is continuous in \(\xi\), by translated-logarithm uniform integrability. Taking their supremum proves lower semicontinuity of \(V\). Thus \(V_\xi\) is continuous across all vector-zero walls in this compact domain. Dini's theorem now upgrades (19) to uniform convergence in \(\xi\).

This asserts continuity, not differentiability or analyticity across a zero wall. The analytic-kernel convexification and Herglotz formulas from batch eight are not automatically extended to the present singular kernel.

## Complete finite-rank cutoff upper bound

On the diagonal \(z_\rho(\theta,\theta)=1\), and \(W(1)=0\), so \(K_{\xi,R}(\rho;\theta,\theta)=-R\). The unordered-pair count is therefore
\[
\sum_{i<j}\log|W(z_{ij})|
\le\frac{N^2}{2}\iint K_{\xi,R}(\rho_N)\,d\rho_N^2+\frac{NR}{2}.
\]
Together with (5), (11) and (18), this gives the exact finite-rank statement
\[
\boxed{
|\mathcal I_N|\le\mathcal T_N^\xi
\le\frac{|\mathcal C|^{N-1}}{N!}
\exp\{N^2V_{\xi,R}+N(R/2+2h_1^2)\},\qquad N\ge2.
}
\tag{20}
\]
Neither the SU scalar nor the Weyl factor has been dropped. The scalar logarithm is uniformly bounded on compact strict radii. Choose \(R\) using uniform convergence (19), then take the all-integer-rank limit in (20). This proves the uniform upper half of the pressure theorem below.

Unlike the smooth-kernel result of batch eight, (20) is not a claimed rank-linear estimate with \(V_\xi\) in place of \(V_{\xi,R}\). The residual \(V_R-V\) must be removed in the stated order. No unproved uniform rate of cutoff convergence is used.

## Matching lower pressure, including empirical dependence

Fix a smooth strictly positive density \(w\) with measure \(\rho=w\,d\theta/(2\pi)\). Sample \(\theta_i\) independently from \(\rho\). The logarithm of the entire product is integrable, including its moving vector zeros, by (15). Jensen's inequality after this change of measure, and the lower Jacobian bound in (11), give
\[
\begin{split}
\log\mathcal T_N^\xi\ge{}&(N-1)\log|\mathcal C|-\log N!
-N\int w\log w\,\frac{d\theta}{2\pi}\\
&+\frac{N(N-1)}2\,
\mathbb E K_\xi(\rho_N;\theta_1,\theta_2).
\end{split}
\tag{21}
\]
The two distinguished samples also occur in \(\rho_N\); they have not been made independent of it. The independent-sample statement in the companion lemma proves, uniformly in \(\xi\),
\[
\mathbb E K_\xi(\rho_N;\theta_1,\theta_2)
\longrightarrow\iint K_\xi(\rho;\theta,\phi)\,d\rho^2.
\]
Its proof first uses continuity for a clipped kernel and then removes the clipping using the fixed pair law \(\rho\otimes\rho\). The negative-part bound does not depend on the empirical displacement. This is why collisions and translated vector zeros do not destroy (21).

The first three terms in (21) are subquadratic. Hence
\[
\liminf_N N^{-2}\log\mathcal T_N^\xi\ge\mathscr E_\xi(\rho).
\]
Poisson approximation (16) exhausts all finite-energy trial measures. Finally, continuity of \(V\) and of smooth-trial energies supplies a finite parameter cover by trials arbitrarily close to \(V\). Applying the uniform sample convergence to this finite set proves the uniform lower bound.

**Theorem.** On the entire compact physical-phase and graph family above,
\[
\boxed{
\sup_\xi\left|N^{-2}\log\mathcal T_N^\xi-V_\xi\right|
\longrightarrow0\qquad(N\to\infty\text{ through all integers}).
}
\tag{22}
\]
This includes rank-dependent choices of physical phases or collective coefficients within the same fixed compact family. It does not include approaches to a chiral pole without a uniform margin. It is a lower theorem for **total variation only**.

## Phasewise optimization and original coefficients

At a fixed strict \(\beta\), choose a nonempty compact graph family satisfying (3), and put
\[
\mathcal V(\beta)=
\max_{\omega\in\mathbb T^4}\min_{t\in T}V_{\beta,\omega,t}.
\tag{23}
\]
The extrema are attained by continuity. Uniform convergence (22) justifies optimizing the complete total variation over these graphs at finite rank without an unproved interchange of limits. In particular,
\[
\limsup_N N^{-2}\log\max_\omega|\mathcal I_N(\beta,\omega)|
\le\mathcal V(\beta).
\]
There is no exchange of max and min in (23). The original four-variable Cauchy formula and the polynomial number of lattice points in each fixed intensive-charge window give
\[
\boxed{s_+(\alpha)\le\beta\cdot\alpha+\mathcal V(\beta).}
\tag{24}
\]
The rank limit is taken before shrinking the window. The physical support makes \(\beta\cdot\alpha\ge0\), and \(V\ge0\), so the window's added one is harmless. One can subsequently infimize over admissible fixed choices of \(\beta,T\).

Equation (24) is an unevaluated analytic criterion. Its improvement over the eighth-batch criterion is the permitted product domain and the compact multi-harmonic graph family, not a newly proved gravitational value. Taking a modulus before the scalar Gaussian Fourier filter from batch nine still loses its localization cancellation; (22) supplies no replacement for the missing signed-norm lower bound.

## Scope and review

This proof retains the finite vector factors rather than differentiating or discarding their zeros. It makes no assertion about logarithmic-force stationarity at a contact, no density formula for the singular variational optimizer, and no extension of the earlier finite-dimensional convex-fiber theorem across those zeros. Those are separate questions.

No numerical optimization, pressure cap, phase grid, or finite-rank example was used. The analytical argument has been internally checked for the translated-energy tail, unordered-pair factor, empirical dependence, Jacobian, SU/Weyl normalization and order of the two limits. It has not been formally verified or externally independently reviewed. The original dressed coefficient-window entropy identity remains unresolved.

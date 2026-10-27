# Fixed-first-moment rigidity and signed-variational reduction

Date: 2026-10-28. Fourth continuation. This is a structural theorem for the original *complete* one-nome gauge source. It does not assume a saddle or truncate modes. The new scalar reduction does not, by itself, prove the dressed-entropy coefficient statement.

## Setting

Fix a strict physical fugacity torus with $f_m=A_m+ib_m$, where the full mode sequence decays geometrically and $A_m<1$ for every $m\ge2$. These properties hold uniformly on the one-nome torus by the pinned source's complete higher-mode sector theorem. Write

\[
 d_m=\frac{1-A_m}{m}>0\quad(m\ge2),\qquad
 E(\rho)=(A_1-1)|z_1|^2-\sum_{m\ge2}d_m|z_m|^2,\quad
 z_m=\int e^{im\theta}\,d\rho.
\]

As $A_m\to0$, $d_m\asymp 1/m$. An infinite sum is allowed to be $+\infty$, so its associated $E$ is $-\infty$. All claims below concern genuine circle probability measures, not independent mode variables.

For $|c|<1$ define the constrained penalty

\[
 P(c)=\min_{\rho:\,z_1=c}\sum_{m\ge2}d_m|z_m|^2.
\]

**Theorem 1 (unique fiber equilibrium).** The minimum is finite and attained at a unique measure $\rho_c$. The function $P$ is convex on the open unit disk, invariant under rotations, and continuous; writing $P(r)=P(c)$ for $r=|c|$,

\[
 P(r)=0\ (0\le r\le\tfrac12),\qquad
 P(r)>0\ (\tfrac12<r<1),\qquad
 P(r)\longrightarrow\infty\ (r\uparrow1).
\]

After rotating the first moment to $r\ge0$, $\rho_r$ is invariant under $\theta\mapsto-\theta$, so every one of its Fourier moments is real. Every unconstrained real-energy maximizer is a rotation of some $\rho_r$. In particular,

\[
 V:=\sup_\rho E(\rho)=
 \max_{0\le r<1}\{(A_1-1)r^2-P(r)\}.
\tag{1}
\]

**Theorem 2 (quantitative fiber rigidity).** For any finite-energy measure $\rho$ with $z_1=c$,

\[
 \boxed{\quad
 \sum_{m\ge2}d_m|z_m(\rho)-z_m(\rho_c)|^2
 \le E(\rho_c)-E(\rho)
 \le V-E(\rho).
 \quad}
\tag{2}
\]

No density, symmetry, or stationarity hypothesis is imposed on the trial measure $\rho$.

## Proof of the fiber theorems

A rotated Poisson kernel with parameter $c$ has moments $z_m=c^m$, so the fiber contains a finite-penalty measure whenever $|c|<1$. The penalty is a positive sum of continuous functions of weakly converging measures, hence is lower semicontinuous. Compactness of the fiber proves existence.

For any two finite-penalty measures $\rho,\sigma$ with the same $z_1=c$, and $0\le t\le1$, direct expansion gives

\[
 H((1-t)\rho+t\sigma)
 =(1-t)H(\rho)+tH(\sigma)
 -t(1-t)\sum_{m\ge2}d_m|z_m(\rho)-z_m(\sigma)|^2,
\]
where $H=\sum_{m\ge2}d_m|z_m|^2$.

If both minimize $H$, the final sum must vanish. Their moments agree for every $m\ge0$ and hence the measures are equal. With $\rho=\rho_c$ and arbitrary $\sigma$, minimality, division by $t$, and $t\downarrow0$ give (2).

Mixing two minimizing measures at distinct first moments proves convexity of $P(c)$. Rotation of the circle preserves $H$, so $P$ is radial; convexity makes it continuous on the open disk. For $r\le1/2$ the density $1+2r\cos\theta$ is nonnegative and has zero higher moments. For $r>1/2$, vanishing penalty would force the same (now sign-changing) density by Fourier uniqueness, a contradiction.

As $r\uparrow1$, any weak limit of measures with $z_1=r$ is an atom. Such a measure has $H=\sum_{m\ge2}d_m=\infty$. Lower semicontinuity thus forces $P(r)\to\infty$. Formula (1) follows. Reflection fixes the real first moment and $H$; uniqueness makes $\rho_r$ reflection invariant. Finally, (2) is the penalty version of the preceding mixing identity.

## Control of the complete imaginary force

Retain the exact source imaginary force and its squared norm,

\[
 v_\rho(\theta)=-2\sum_{m\ge1}b_m
       \operatorname{Im}(e^{im\theta}\overline{z_m(\rho)}),
 \qquad L(\rho)=\int v_\rho^2\,d\rho .
\]

Set $\beta_m=|b_m|$ for $m\ge1$, $\beta_0=0$, and $\beta_{-m}=\beta_m$. Define the nonnegative convolution

\[
 \gamma_n=\sum_{k\in\mathbb Z}\beta_k\beta_{n-k},\qquad
 B_0=2\sum_{m\ge1}\beta_m,
\]
\[
 \Gamma^2=\sum_{m\ge2}\frac{\beta_m^2}{d_m},\qquad
 \Lambda^2=\sum_{n\ge2}\frac{\gamma_n^2}{d_n},
 \qquad K=4B_0\Gamma+2\Lambda.
\tag{3}
\]

All these quantities are finite. In fact $\beta_m=O(s^m)$ for some $s<1$, $\gamma_n=O((n+1)s^n)$, and $d_m$ is bounded below by a positive constant times $1/m$ for $m\ge2$. Their definitions preserve every imaginary source mode.

Let $c=z_1(\rho)$ and $D^2=\sum_{m\ge2}d_m|z_m(\rho)-z_m(\rho_c)|^2$. Cauchy--Schwarz gives

\[
 \|v_\rho-v_{\rho_c}\|_\infty\le2\Gamma D.
\]

Each force has uniform norm at most $B_0$, so

\[
 \left|\int(v_\rho^2-v_{\rho_c}^2)\,d\rho\right|
 \le4B_0\Gamma D.
\]

The $n$th Laurent coefficient of $v_{\rho_c}^2$ has modulus at most $\gamma_n$, since every coefficient of $v_{\rho_c}$ is bounded by $\beta_{|m|}$. The zeroth and first moments of $\rho-\rho_c$ vanish; another Cauchy--Schwarz estimate yields

\[
 \left|\int v_{\rho_c}^2\,d(\rho-\rho_c)\right|
 \le2\Lambda D.
\]

Therefore, in conjunction with (2),

\[
 \boxed{\quad
 |L(\rho)-L(\rho_c)|
 \le K\sqrt{E(\rho_c)-E(\rho)}.
 \quad}
\tag{4}
\]

In particular this estimate controls actual near-fiber maximizers; it does **not** impose the unconstrained Herglotz density formula on arbitrary near-maximizers.

## One-dimensional signed-variational approximation

Write $W(r)=(A_1-1)r^2-P(r)$, $\ell(r)=L(\rho_r)$, and

\[
 \mathcal P_\epsilon=\sup_\rho\{E(\rho)-\epsilon L(\rho)\}.
\]

Rotations leave $L$ unchanged. At fixed $c$, if $q_c=E(\rho_c)-E(\rho)\ge0$, equation (4) gives

\[
 E(\rho)-\epsilon L(\rho)
 \le W(|c|)-\epsilon\ell(|c|)-q_c+\epsilon K\sqrt{q_c}
 \le W(|c|)-\epsilon\ell(|c|)+\epsilon^2K^2/4.
\]

The fiber minimizers are themselves valid trial measures, hence

\[
 \boxed{\quad
 0\le \mathcal P_\epsilon-
 \max_{0\le r<1}\{W(r)-\epsilon\ell(r)\}
 \le\frac{\epsilon^2K^2}{4},\qquad\epsilon\ge0.
 \quad}
\tag{5}
\]

The minimizers depend continuously (weakly) on $r<1$: use continuity of $P$, compactness, lower semicontinuity of $H$, and uniqueness. Geometric convergence of the full imaginary source makes $\ell(r)$ continuous. Since $W(r)\to-\infty$ as $r\uparrow1$, the maxima in (1) and (5) are attained away from $r=1$.

Consequently, with $\mathcal M=\operatorname{argmax}_{0\le r<1}W(r)$, the exact one-sided first variation is

\[
 \boxed{\quad
 \lim_{\epsilon\downarrow0}
 \frac{\mathcal P_\epsilon-V}{\epsilon}
 =-\min_{r\in\mathcal M}\ell(r).
 \quad}
\tag{6}
\]

This follows from (5) and the envelope theorem for a maximum over a compact set; it requires no uniqueness of the global optimal first moment and allows phase coexistence.

## Relation to the inherited contour theorem

At a permitted small displacement $\epsilon$, the pinned batch-58 signed-contour inequality becomes

\[
 \limsup_{N\to\infty}N^{-2}\log|\mathcal I_N|
 \le
 \max_{0\le r<1}\{W(r)-\epsilon\ell(r)\}
 +\epsilon^2\{C(\epsilon)+K^2/4\}.
\tag{7}
\]

This is a rigorous reduction of the infinite-dimensional signed variational term to a single scalar first moment plus an explicit quadratic error. It is not asserted to improve the numerical coefficient upper bound. The constants in (3) can be tightened using complete-source interval data. The previous source obstruction to a single global curvature constant still applies to its own flow functional, and cannot be evaded by reinterpreting (7).

## Source and limitation

The strict higher-mode gap and source decay are from the read-only source, at fa83ee2114784bf15feb4deebdc192b9a7d71d37, in one-nome-full-bath-pressure-strip-57.md. The admissible contour and all contact/homology terms are inherited from one-nome-adaptive-signed-cycle-58.md. Equation (5) is a new exact comparison of *variational* quantities, not an assertion that a real equilibrium alone gives the actual signed integral. The original local coefficient-window entropy identity remains open.

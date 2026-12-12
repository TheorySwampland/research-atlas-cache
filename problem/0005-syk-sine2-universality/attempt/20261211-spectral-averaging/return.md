# A return criterion for the mean density

Continue with [the stationary measure construction](field.md), in particular $N^{-1/2+\delta}\le\eta\to0$ in $B=\sqrt N H_N$ units. Write $m_*=\pi\rho_*$, where $\rho_*=\rho(E_0)$ is the limiting Gaussian density at the chosen energy, and $m=\lim\mathbb E\bar\tau\Im G$. All limits use the same extracted subsequence. For an integer $p\ge2$, put

$$
D_p=\lim_N\mathbb E\bar\tau |T^p G|^2,\qquad
I_p=\int_{\mathbb R} f(t)^{2p}\,dt=2\pi\rho_{2p}(0).
$$

## Theorem

Let $\lambda$ be the total intensity per unit of translation of the two trajectories $y(t)=f(t-u)$ and $y(t)=-f(t-u)$ in $\sigma$. Then

$$
\boxed{\quad
\lim_{p\to\infty}\frac{D_p}{I_p}=m+\lambda,\qquad
\frac{(m-m_*)^2}{2m_*}\le\lambda\le m(\kappa^{-1}-1),
\quad}
\tag{1}
$$

where $\kappa=16\pi\rho_4(0)/\sqrt7>0.9719$ is the [calibration constant](calibration.md). In particular a failure of the Gaussian density limit in this range requires a positive contribution from the exact translates of $\pm f$ in a stationary remainder. Merely having a nonzero fourth moment in that remainder does not suffice. In the later [equality proof](equality.md), $w=m\pi d$ in this whole range, so the stronger bound $\lambda I_2\le D_2-m I_2$ below yields $\lambda=0$.

## Translating nonzero paths

Every path used by $\sigma$ lies in $C_0(\mathbb R)$, is Lipschitz with a common constant, and satisfies the inner-product constraint (2) of [the field note](field.md). Every nonzero path attains its maximum absolute value. Let $u(y)$ denote its leftmost maximizer, and $y_0(t)=y(t+u(y))$. These are measurable functions, as the event that the maximum is attained at or before any given time is determined by suprema over countable dense sets, using decay at infinity. We can use $(y_0,u)$ as coordinates.

There is a measure $\beta$ on the paths centered in this way with $d\sigma=d\beta\,du$. To justify the product assertion, fix $b>0$. The set of paths with maximum $\ge b$ and $u$ in a bounded interval has finite measure. Indeed a finite mesh there and the uniform Lipschitz bound force $|y(t)|\ge b/2$ at one of finitely many rational points. The fourth moment at a point is finite. For any measurable set of centered shapes with this lower bound on the maximum, the associated measure in $u$ is locally finite and translation invariant, hence a multiple of Lebesgue measure. Evaluate on $[0,1)$ to define $\beta$, then exhaust the shapes as $b\downarrow0$. In particular

$$
\int d\beta(y)\int_{\mathbb R}|y(t)|^4 dt\le D_2-m I_2
$$

by the degree-four inequality in the field note.

If $|y(t)|\ge1-b$ and $|y(s)|\ge1-b$, then $1-|f(t-s)|\le4b$. In fact each of the two corresponding unit exponential vectors, up to a sign, lies within $\sqrt{2b}$ of the same representing vector of norm at most one. The density of $\mu$ is strictly positive, $f$ vanishes at infinity, and $f(t)=1-8t^2+O(t^4)$ at zero. Thus for all sufficiently small $b>0$ the set $\{|y|\ge1-b\}$ has diameter at most $C\sqrt b$. By the layer-cake formula, its contribution near the upper endpoint to $\int |y|^{2p}$ is bounded by $C/\sqrt p$ uniformly in these shapes. Explicitly, integrate $2p(1-b)^{2p-1}C\sqrt b$ for $b$ between zero and a small fixed $b_0$, and bound the rest by $(1-b_0)^{2p-4}\int |y|^4$. For shapes reaching $1-b_0$, the last fourth integral has a uniform positive lower bound by Lipschitz continuity. For all other shapes only the exponentially decreasing term is needed. Hence

$$
\sqrt p\int |y(t)|^{2p}\,dt \le C'\int |y(t)|^4\,dt .
$$

Laplace's method gives $\sqrt p\,I_p\to\sqrt\pi/4$, by the quadratic expansion of $f$ at zero, its strict gap away from zero, and its integrable fourth power. If the maximum of $|y|$ is strictly less than one, $\int y^{2p}/I_p\to0$ for that path. Otherwise the equality case of (2) in the field note forces the centered shape to be $f$ or $-f$, with ratio exactly one. Consequently dominated convergence gives

$$
\frac{D_p-m I_p}{I_p}=\int d\beta(y)\frac{\int y(t)^{2p}\,dt}{I_p}
\longrightarrow \beta(\{f,-f\})=\lambda .
$$

The degree-four upper bound above gives $\lambda I_2\le D_2-m I_2$. By (2) and (6) of [the calibration note](calibration.md), $D_2=2w\le m\sqrt7/8$. Since $I_2=2\pi\rho_4(0)$ this proves the upper bound in (1).

## The density obstruction

For fixed $p$ test the real and imaginary parts of $T^pG$ separately against real functions of $B-x$ as in [the calibration proof](calibration.md). For a band-limited Schwartz test $h$ the diagonal of $T^p h(B-x)$ is approximated by $(h*\rho_p)(B-x)$, by [conditional transfer](conditional-transfer.md) with grade $p$ and the $O_p(1/N)$ probability of repeated indices. The same bounded-variation and Cauchy arguments apply. The two squared norms have lower limits at least $\pi^2\rho_*\int\rho_p^2$ and $(m^2/\rho_*)\int\rho_p^2$, respectively. Their sum gives

$$
D_p\ge\left(\pi^2\rho_*+\frac{m^2}{\rho_*}\right)\frac{I_p}{2\pi}.
$$

Subtract $m I_p$ and take $p\to\infty$ to obtain the lower bound in (1). There is no assumption of a rate uniform in $p$, since the size limit precedes the power limit. This test concerns a mesoscopic density, and does not supply the canonical boundary value at fixed $N$ or the point-process limit.

# The weighted correlation at an exact collision

Fix $r$ and use $d=r^2$. Consider the [normalized real coefficient pencil and compression weight](compression.md)

$$
L_I x=U_I^*H(x)U_I,\qquad
w_I=\sqrt{\det(L_I L_I^*)},\qquad \Delta(y)=\prod_{i<j}(y_j-y_i).
$$

The following is a small-window limit at fixed $N$. The proof uses the [increasing codimension theorem](transversality.md), which ensures the conclusion for all sufficiently large $N$ for each fixed $r$. For $r=1$ the [collision theorem](collision.md) suffices at every target size. Neither assertion exchanges the small-window limit and $N\to\infty$.

## Theorem

Let $\mathcal R_r$ be the set of real $J$ for which $\dim\ker H(J)=r$ and the compression $L_0$ to the kernel is onto. Write $w_0(J)=\sqrt{\det(L_0 L_0^*)}$ there. It is independent of the chosen orthonormal frame. Put

$$
\begin{aligned}
d\nu_r(J)&=(2\pi)^{-M/2}\exp(-\|J\|^2/2)\,d\mathcal H^{M-d}|_{\mathcal R_r}(J),\\
b_r&=\frac{(2\pi)^{(d-r)/2}}{\prod_{j=1}^{r-1}j!}.
\end{aligned}
$$

The Hausdorff measure uses ordinary Euclidean volume on planes. For some $\epsilon=\epsilon_{N,r}>0$, each $\beta>1-\epsilon$, every bounded continuous $F$ on coefficient space and every continuous compactly supported $\varphi$ on $\mathbb R^r$ satisfy

$$
\begin{aligned}
\lim_{t\downarrow0}t^{-d}
\mathbb E\!\!\sum_{i_1,\ldots,i_r}^{\ne}
F(J) w_I^\beta
\varphi(\lambda_{i_1}/t,\ldots,\lambda_{i_r}/t)
&= b_r\int_{\mathcal R_r} F w_0^{\beta-1}\,d\nu_r
\int_{\mathbb R^r}\varphi(y)\Delta(y)^2\,dy .
\end{aligned}
\tag{1}
$$

The sum counts ordered distinct labels with underlying set $I$. The coefficient integral for $F=1$ is finite and strictly positive. At $\beta=1$ only Gaussian surface volume remains. At $r=1$, $w_I=\|\nabla\lambda_i\|$. The exponent $\beta=0$ for the original, unweighted process is **not covered**.

## A localized bound

The proof of the [matrix Rice estimate](compression.md) yields more than the global inequality. Let $J_0,\ldots,J_d$ be independent standard Gaussian coefficient vectors and $J(u)=\sum_{\ell=0}^d u_\ell J_\ell$ on $S^d$. For a closed set $B$ put $p(B)=\Pr\{\exists u\in S^d:\ J(u)\in B\}$. Then

$$
\mathbb E\sum_{i_1,\ldots,i_r}^{\ne}\mathbf1_B(J) w_I \mathbf1_{\{\lambda_I\in dy\}}
\ \le\ C_r D^d p(B)\,\Delta(y)^2\,dy .
\tag{2}
$$

Indeed in the lower estimate of the conditional mean absolute Jacobian one may insert $\mathbf1_B(J(u))$, which is measurable in the conditioning. On each realization the number of regular preimages with this restriction is bounded by the same Bézout number times the indicator that the sphere hits $B$. No independence between a hit and that number is used.

If $B$ is a closed semialgebraic set of real codimension $h>d$, write $B_\delta$ for its closed $\delta$-neighborhood. For bounded $B$,

$$
p(B_\delta)=O_B(\delta^{\theta})\quad\text{for some }\theta>0 .
\tag{3}
$$

Here is a direct justification of the estimates we use. A compact semialgebraic set of dimension $\le M-h$ has $\delta$-tube volume $O_B(\delta^h)$, by the [Yomdin–Gromov parameterization theorem](https://arxiv.org/abs/2009.02082) with one bounded derivative, subdividing the finitely many parameter cubes. Restrict first to $\sum_\ell\|J_\ell\|\le R$ and cover the sphere by $O_d((R/\delta)^d)$ points at distance $\delta/R$. A hit gives a net point within $2\delta$ of $B$. Each net value is standard Gaussian. The bound is $O_B(R^d\delta^{h-d})+O_{M,d}(\exp(-c_d R^2))$. Taking $R$ a large multiple of $\sqrt{1+|\log\delta|}$ proves (3). If $B$ is a cone, intersect first with the ball of radius $2R$ and rescale the unit-ball tube bound. This costs only an additional power of $R$. Also $p(\{\|J\|\ge R\})\to0$ by the same Gaussian tail.

## The regular surface

Take the closed bad set $\mathcal Z$ consisting of coefficients with a zero eigenspace of dimension $>r$, or of dimension $r$ with deficient compression. Closedness follows by compactness of orthonormal frames and continuity of $w$ on subspaces. Equivalently one can include the deficient points of dimension $>r$ from the start. The set is a semialgebraic cone of codimension $>d$. Indeed for $r\ge2$ apply the [transversality theorem](transversality.md) with $c=d$ to account for all deficient compressions. At a zero of multiplicity $k>r$ with onto compression there are $k^2$ independent real constraints by Schur elimination. For $r=1$ this bad set lies in $S_0$ of [the collision theorem](collision.md), of codimension four. We use $r<\binom n2$ throughout, automatic at the sizes asserted.

Each point of $\mathcal R_r$ has a neighborhood with an isolated cluster of exactly $r$ eigenvalues around zero. In a smooth orthonormal frame let $A(J)$ be the $r$-by-$r$ matrix of this cluster. At $A(J)=0$ its derivative is $L_0$, because all frame derivatives are multiplied by the zero restriction. Shrinking the neighborhood makes $A$ a submersion. For continuous cutoffs supported compactly there the joint integral is a pushforward to Hermitian matrices with continuous density. By the coarea formula its value at the zero matrix is the surface integral of the cutoff times $F w_0^\beta /w_0$ against $\nu_r$. The same step follows directly from a local chart in which $A$ supplies the first $d$ coordinates.

Set $A=tY$ and apply the Hermitian eigenvalue change of variables from [the Rice bound](compression.md). Its ordered-chamber constant is $b_r$. Summing over the permutations of the selected labels turns the chamber integral into the full integral in (1), with no additional factorial. A partition of unity proves (1) for tests with compact coefficient support disjoint from $\mathcal Z$. Points with fewer than $r$ zeros do not contribute for sufficiently small $t$ on any compact set separated from the $r$-fold locus.

For $\beta=1$ the uniform tail and tube estimates (2)–(3) remove the cutoffs on the left. Monotone exhaustion on the right, first for nonnegative tests, proves finiteness of the limiting mass and the same identity without cutoffs. The isolated cluster constructed in [the compression note](compression.md) gives a nonempty open patch of $\mathcal R_r$, hence strict positivity. Boundedness of $w_I$ gives the same result for $\beta>1$.

## A small reduction of the weight

For clarity, work on the compact region $\|J\|\le1$ with an orthonormal $r$-frame $U$. Put $w(U)=\sqrt{\det(L_U L_U^*)}$. The continuous semialgebraic function $\|H(J)U\|_{\rm HS}+w(U)$ can vanish only over $\mathcal Z$. The [compact semialgebraic Łojasiewicz inequality](https://www.sciencedirect.com/science/article/pii/S0021869324004782) therefore gives

$$
\operatorname{dist}(J,\mathcal Z)\le C\big(\|H(J)U\|_{\rm HS}+w(U)\big)^a
\tag{4}
$$

for some $0<a\le1$. For $\|J\|\ge1$ apply (4) to $J/\|J\|$ and use homogeneity of distance to the cone.

Suppose the label tuple satisfies $|\lambda_i|\le Bt$ for every selected label and $w_I\le s\le1$, with $B$ fixed. Choose a constant $A>2d$ and suppose $t^A\le s$. If $\|J\|\le s^{-a/(2A)}$, (4) implies $\operatorname{dist}(J,\mathcal Z)\le C_B s^{a/(2A)}$. For larger $\|J\|$ the Gaussian sphere tail is smaller than any power of $s$ as $s\downarrow0$. Thus (2) and (3) give, for some $\xi>0$,

$$
t^{-d}\mathbb E\sum_{i_1,\ldots,i_r}^{\ne}
w_I\mathbf1_{\{\max_{i\in I}|\lambda_i|\le Bt,\ w_I\le s\}}
\le C_{N,r,B}\,s^\xi,\qquad t^A\le s\le1 .
\tag{5}
$$

For $\beta=1-\delta$ choose $0<\delta<\min(\xi,1/2)$. On the bands $s/2<w_I\le s$ multiply (5) by $(2/s)^\delta$ and sum dyadically. Below $t^A$ use the deterministic bound $D^r t^{A(1-\delta)-d}=o(1)$ for the rescaled contribution. This proves uniform integrability at zero weight in the limiting procedure. Apply the $\beta=1$ result first with a continuous truncation of $w_I^{-\delta}$ in each regular chart. The same exhaustion and (5) prove (1) and finiteness of $\int w_0^{-\delta}\,d\nu_r$.

## Scope

The proof gives a nonzero leading coefficient of weighted correlation on the **fixed-$N$** collision scale. In particular for $\beta=1$, (2) bounds $b_r\nu_r(\mathcal R_r)$ by $C_rD^d$. The exponent in (4) has no useful uniform estimate here. Removing the entire weight at $r=1$ would require controlling the singular part of the unweighted mean and the reciprocal gradient on the regular zero set. Even a successful removal at fixed $N$ would not justify (1) on the diagonal sequence $t=(D c_N)^{-1}$ as $N$ grows.

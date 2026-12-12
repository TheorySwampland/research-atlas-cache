# The response to a Gaussian change of the quartic couplings

This note gives two consequences of [the time-dependent identities](block.md). The second is a cancellation for four resolvents and two independently summed quartic marks. It is a squared norm estimate and hence does not rely on cancellation between different disorder samples.

For $B=\sqrt N H_N$, $x=\sqrt N E$, $G=(B-x-i\eta)^{-1}$, $L=\Im G$ write $[\cdot]=\mathbb E\bar\tau(\cdot)$ as before. Assume $E$ remains in a compact set, $\eta\to0$ and $\eta\ge N^{-1+\delta}$ for a fixed $\delta>0$. Let $c=i\pi\rho_4(0)$, where the density is for [the limiting transfer](transfer.md). Set $V=S_4G$, $Z=T^4G$.

## Mean square under the starting Poisson weight

We have
$$
[L(V-c)^*(V-c)]+[L(Z-c)^*(Z-c)]=o(1).
\tag{1}
$$
Indeed the $C$ residual measure in [the equality proof](equality.md) has mass tending to zero, also in the range of [the smaller-height extension](block.md). In this notation $C=T^3G$ and $b=a_3$ from [the shell note](shell.md). Positivity and the Schwarz inequality for $T$ give
$$
[L\,|T(C-b(B-x))|^2]\le[(TL)|C-b(B-x)|^2]=o(1).
$$
We use $|X|^2=X^*X$. By the integrable time representation and [conditional transfer](conditional-transfer.md), $T b(B-x)$ may be replaced by $a_4(B-x)$ in this squared norm. To see it, truncate to fixed times and apply high-moment Hölder to the transfer error and $L$, then send the truncation to infinity using $[L]=O(1)$. Concentration of the starting Poisson measure at zero and $a_4(0)=c$ give the assertion for $Z$. The difference of $Z$ and $V$ is $O(1/(N\eta))=o(1)$ in operator norm. Here and in (1) the adjoint order can be reversed by transposition in the common real structure. All squared norms are invariant in expectation under the reflection of the energy, so no averaging of two different conclusions is required.

## Four resolvents

For an independent uniform quartet $e$,
$$
\boxed{\quad
\eta\,\mathbb E_e[\,|T^2(GQ_eG)|^2\,]=o(1).
\quad}
\tag{2}
$$
In particular
$$
\eta\,\mathbb E_{e,f}
[\,G^* Q_e G^* Q_f G Q_e G Q_f\,]=o(1)
\tag{3}
$$
for independent uniform quartets $e,f$.

To prove (2), let $\mathcal L=\sum_e(\partial_e^2-J_e\partial_e)$ on the independent Gaussian coefficients. For $v=N/\binom N4$,
$$
\partial_eG=-\sqrt v G Q_e G,\qquad
\mathcal L G=2N\,G V G+B G^2.
$$
Apply stationarity $\mathbb E\mathcal L=0$ to $\bar\tau |T^2G|^2$. The product rule and trace self-adjointness of $T$ give the exact identity
$$
\mathbb E_e[|T^2(GQ_eG)|^2]
=-2\Re[Z^* G V G]-\frac1N\Re[Z^* B G^2].
\tag{4}
$$
All differentiations are at strictly positive regulator. For any $R,S$ of the symmetric type here,
$$
\eta |[R^* G S G]|\le [L R^*R]^{1/2}[L S^*S]^{1/2}.
$$
Thus the first term of (4) multiplied by $\eta$ differs from $-2|c|^2\eta\Re[G^2]$ by $o(1)$, by (1). In the second term use $B G^2=G+(x+i\eta)G^2$. The part with $G^2$ costs $O((|x|+\eta)/N)$ by the same bound. The part with $G$ is $o(1)$ by Cauchy–Schwarz, $[|Z|^2]=O(1)$ and $[|G|^2]=O(1/\eta)$.

The vanishing of $\eta[G^2]$ follows from [the local law](block.md) on the scale $\eta$. For precision, on any bounded interval in the variable $u=(B-x)/\eta$, the expected measure defined by $\eta^{-1}[\mathbf1_{\{u\in\cdot\}}]$ converges vaguely along $E\to E_0$ to $\rho(E_0)\,du$. Use sharp counts at every fixed multiple of the width, with a smaller exponent $\delta$ if needed. The [uniform expected upper count](overlap.md) makes the $(u-i)^{-2}$ tail integrable uniformly by summing dyadic intervals. Thus $\eta[G^2]\to\rho(E_0)\int_{\mathbb R}(u-i)^{-2}du=0$. This proves (2).

Finally $\mathbb E_e[|GQ_eG|^2]=\eta^{-2}[L S_4 L]=O(\eta^{-2})$ and $\|T^4-S_4\|_{2\to2}=O(N^{-1})$ by the repeated-index probability. Hence the error in replacing the channel in (2) by $S_4$ after moving both $T^2$ factors to one side is $O(1/(N\eta))$. This gives (3). The ordering of the adjoints matters. Equation (3) does not imply the analogous assertion for alternating upper and lower half-plane factors.

## Energy-localized version

For a real smooth compactly supported $\varphi$, consider the matrix function $X=\varphi((B-x)/\eta)$. Its derivative in a matrix direction $Q_e$ means the Fréchet derivative with respect to $B$, including the factor from the scaling. Then
$$
\eta^{-1}\mathbb E_e\big[\,|T^2(\mathrm D_B X[Q_e])|^2\,\big]=o(1).
\tag{5}
$$
This follows by integrating (2) with an almost-analytic extension. We give details to control heights below the range of (2).

Take $\widetilde\varphi(u+iv)=\theta(v)\sum_{j=0}^r (iv)^j\varphi^{(j)}(u)/j!$ with smooth cutoff supported in $|v|\le1$, equal to one near zero. Then $|\partial_{\bar z}\widetilde\varphi|\le C_r |v|^r$ and its support is bounded in $u$. By the scalar Cauchy–Green formula applied in functional calculus, $\mathrm D_B X[Q_e]$ is an integral of
$$
-\eta\,G_{u,v} Q_e G_{u,v},\qquad
G_{u,v}=(B-x-\eta(u+iv))^{-1},
$$
against $\pi^{-1}\partial_{\bar z}\widetilde\varphi\,du\,dv$. It also follows by applying the divided difference of the scalar formula to each pair of eigenvalues, with the derivative on the diagonal. For every fixed nonzero $v$ the $L^2$ norm with $[\cdot]$ and the site average, after applying $T^2$ and the factor $1/\sqrt\eta$, tends to zero by (2), also for the lower half-plane by taking adjoints. When $|v|\ge N^{-\delta/2}$ the same proof bounds this norm by $C |v|^{-1/2}$, uniformly, since the height is at least $N^{-1+\delta/2}$. Use dominated convergence there. Below this cutoff the elementary operator bound gives $N^{1/4}\eta^{-3/2}|v|^{-2}$. For fixed $\delta$ choose $r$ large enough that $N^{7/4}N^{-(r-1)\delta/2}\to0$. Minkowski's inequality proves (5). In an eigenbasis this estimate tests the quartic directions with a divided difference. It does not cover arbitrary functions of the two energies.

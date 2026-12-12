# The time integral of the quartet transfer and the degree of a wave

This calculation combines the two independent methods in [the local matrix law](shell.md) and [the momentum estimate](velocity.md). For a deterministic time $t$ tending to infinity through $t\le N^{1-\delta}$, the Hermite degree of the matrix evolution $e^{itB}$ concentrates in relative error. The degree here refers to the random couplings, not the Clifford generators. We also give a matrix-valued time integral converging to a scalar. All times in this note use $B=\sqrt N H$.

## Result

Write $U_t=e^{itB}$, $T$ for single-Majorana conjugation averaged over the sites, $S_4$ for quartet conjugation without replacement, and $\|X\|_2^2=\mathbb E\tau X^*X$ with the normalized full trace. Use $\gamma=\int_0^\infty f(s)^4\,ds=\pi\rho_4(0)$ and $\mathcal N_J$ from [the multiplier theorem](multiplier.md). Fix $0<\delta<1$. For any $t\to+\infty$, $t\le N^{1-\delta}$,
$$
\begin{aligned}
\int_0^t\|T^2 U_s\|_2^2\,ds&\longrightarrow\gamma,\\
\int_0^t \mathbb E\tau U_s^* S_4(U_s)\,ds&\longrightarrow\gamma,\\
\left\|\int_0^t S_4(U_s)U_{-s}\,ds-\gamma I\right\|_2&\longrightarrow0,\\
\left\|\left(\frac{\mathcal N_J}{2Nt}-\gamma\right)U_t\right\|_2&\longrightarrow0 .
\end{aligned}
\tag{1}
$$
There is also the longer-time estimate
$$
\int_0^{N^2}\|T^2 U_s\|_2^2\,ds\le C .
\tag{2}
$$
All the formulas with $S_4$ or $\mathcal N_J$ hold on the positive block with its own normalized trace. The third line controls the matrix integral after cancellation in $s$, and does not assert absolute time integrability in the matrix norm.

## Plancherel and the local matrix law

For $x\in\mathbb R$ let $L_x=\Im(B-x-i\eta)^{-1}$. Hilbert-space Plancherel gives exactly
$$
\int_\mathbb R \|T^2 L_x\|_2^2\,dx
=\pi\int_0^\infty e^{-2\eta s}\|T^2 U_s\|_2^2\,ds .
\tag{3}
$$
Indeed the transform in $x$ with phase $e^{isx}$ of $L_x$ is $\pi e^{-\eta |s|}U_s$. At any $N^{-2}\le\eta\le1$, (1) of [the intersection bound](overlap.md) at weight one gives
$$
\|T^2 L_x\|_2^2\le C\mathbb E\tau L_x .
\tag{4}
$$
The integral of the last trace is $\pi$. Taking $\eta=N^{-2}$ gives (2). The same bound yields tightness on the scale $x=\sqrt N E$ of the integrals on the left in (3). Indeed $\mathbb E\tau B^2=N$ controls the spectral tail at $R\sqrt N/2$ by $4/R^2$, and the Cauchy smoothing tail costs $O(\eta/(R\sqrt N))$ beyond this distance.

If $\eta\to0$, $\eta\ge N^{-1+\delta'}$ for a fixed $\delta'>0$, then [the matrix law](shell.md) gives
$$
\sqrt N\,\|T^2 L_{\sqrt N E}\|_2^2\to\pi^2\rho(E)\rho_4(0)
$$
uniformly on compact sets, where $\rho$ is the standard Gaussian density. This is the imaginary-part limit from [the equality argument](equality.md) and [its extension](block.md). Thus the integral on the right in (3), including the factor $\pi$, tends to $\pi\gamma$ by (4). On each fixed bounded interval $s\ge0$ the integrand without the factor $\pi$ converges to $f(s)^4$ by [the fixed-time matrix transfer law](conditional-transfer.md). The latter integrates to $\gamma$ on the whole half-line. Therefore
$$
\lim_{R\to\infty}\limsup_{N\to\infty}
\int_R^{N^{1-\delta}}\|T^2U_s\|_2^2\,ds=0 ,
\tag{5}
$$
by setting $\delta'=\delta$ and $\eta=N^{-1+\delta}$, using that the exponential weight is at least $e^{-2}$ on this interval. This proves the first line of (1). The second follows from $\|S_4-T^4\|_{2\to2}\le C/N$ and self-adjointness of $T$.

One further consequence of (5) is
$$
\|T^2 U_t\|_2^2\to0
$$
along the same sequences of times. In fact this function of time is a characteristic function averaged over conjugations of grade at most four. Its absolute derivative is bounded by an absolute constant by the uniform second commutator moment for these monomials, by Cauchy–Schwarz. The same reasoning with a unit interval immediately preceding $t$ and (5) proves the claim. For the even-grade evolution the eigenvalue of $T$ at grade $j$ is $1-2j/N$, so its mean fourth power under the squared Clifford coefficients tends to zero.

## The matrix integral as a momentum variable

Put
$$
C_t=\int_0^t S_4(U_s) U_{-s}\,ds .
$$
Use $Y,\Psi_t,g$ from [the momentum estimate](velocity.md) and denote expectation in the unit vector $\Psi_t$ by $\langle\cdot\rangle_t$. The Fourier derivative formula (5) there with $D=I$ gives
$$
Y\Psi_t=\mathcal F_J\left(g\left(C_t+\frac{i}{2\sqrt N}H\right)U_t\right).
\tag{6}
$$
In particular $\langle Y\rangle_t=\mathbb E\tau C_t$. The second line in (1) shows that this tends to $\gamma$. On the other hand, (2) of [the momentum estimate](velocity.md) shows that for each fixed $\epsilon>0$ the spectral mass of $Y$ below $\gamma-\epsilon$ tends to zero along our time sequences. We claim that
$$
\langle (Y-\gamma)^2\rangle_t\to0.
\tag{7}
$$
For this it remains to check uniform integrability, as the variables $(Y-\gamma)_-$ then have expectation tending to zero, and the mean controls the positive parts as well. By (3) in [the escape estimate](escape.md), $\|H(p)/\sqrt N\|_{\rm op}$ is bounded by a constant except on wave mass $O(e^{-cN})$, uniformly up to $N^2$. Its fourth moment under the wave has a polynomial bound. Indeed it is bounded pointwise by $\|p\|/\sqrt N$, and the fourth moment of $\|p\|$ is the sum of the squared Hilbert norms of all second derivatives of $g U_t$ by Plancherel. Each derivative of $U_t$ of order $j\le2$ costs at most $(t\sqrt{N/M})^j$ per list by Duhamel, and the derivatives of $g$ give Gaussian polynomial moments. Thus the exceptional second moment is exponentially small by Cauchy–Schwarz. This proves (7). In (6) the additional matrix term has squared norm $1/(4N)$, which proves the third line of (1). The argument also gives $\sup_{0\le s\le N^2}\|C_s\|_2=O(1)$.

## The Gaussian generator and two different waves

Using $\mathcal N_J=\sum_e(J_e\partial_e-\partial_e^2)$ and the time-ordered Duhamel formula gives the exact formula
$$
(\mathcal N_J U_t)U_{-t}
=itB+2N\int_0^t U_v C_{t-v}U_{-v}\,dv .
\tag{8}
$$
Indeed the second derivative has ordered factors $U_v Q_e U_s Q_e U_{t-v-s}$ over the simplex $s,v\ge0$, $s+v\le t$, with multiplier $-2N/M$. The last conjugation in (8) need not commute with $C_{t-v}$. Divide by $2Nt$. The term $iB/(2N)$ tends to zero in norm. By the third line of (1), the uniform norm bound on $C_s$ and unitarity, the time average in (8) converges in the matrix norm to $\gamma I$. This proves the last line of (1). Adjunction gives the corresponding assertion for negative times after using $|t|$ in the denominator. Restriction to positive parity costs at most a factor two in squared norm.

For a fixed real $a$ and $t$ as in (1), spectral calculus therefore gives, for each fixed $l\ge0$,
$$
\left\|e^{-l\mathcal N_J/(2Nt)}U_{at}-e^{-\gamma l|a|}U_{at}\right\|_2\to0 .
\tag{9}
$$
If $|a|>1$ one uses (1) with a slightly smaller exponent. For fixed real $a,b$, the Gaussian product rule also gives
$$
\left\|\frac1{Nt}\sum_e
(\partial_e U_{at})(\partial_e U_{bt})
-\gamma(|a|+|b|-|a+b|)U_{(a+b)t}\right\|_2\to0.
\tag{10}
$$
Use (1) for the three frequencies and the unitary operator norm. This covers coincident, opposite and zero frequencies. Equivalently the Hermite degrees $k$ of the matrix $U_t$, with probabilities $\|\mathscr P_k U_t\|_2^2$, satisfy $k/(2Nt)\to\gamma$ in mean square. This is compatible with the continuous distribution for a window in [the multiplier calculation](multiplier.md), where the local observable superposes distinct frequencies.

None of (1)–(10) gives a law for the small fraction of the wave visible to an individual gap at exponential time.

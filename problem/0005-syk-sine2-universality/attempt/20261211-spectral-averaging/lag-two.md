# The two-site lag identity

The following Ward identity couples a positive energy measure to a fourth-degree remainder of the [translated conjugation field](field.md). It uses a commutator with two Majoranas and permits independent real time parameters on the other side of the trace. The sign comes from oriented integrals with both parameters tending to **negative** infinity.

## Statement

Use the full Clifford module with normalized trace $\tau$ and abbreviate

$$
\mathcal T Z=\mathbb E\bar\tau Z=\sqrt N\,\mathbb E\tau Z,\qquad
B=\sqrt N H_N,\quad x=\sqrt N E,\quad D=B-xI,\quad
G=(D-\mathrm i\eta)^{-1},\quad U_s=e^{\mathrm i sD}.
$$

Here $D$ denotes a shifted matrix. Let $E$ lie in a fixed compact set and take $\eta\to0$ with $\eta\ge N^{-1/4+\delta}$ for fixed $\delta>0$. Pass to a subsequence with $E\to E_0$ and $m_N=\mathcal T\Im G\to m>0$ as in [the lower bound](lower.md). For $T$ the average of the single-site conjugations, set

$$
A=TG,\qquad C=T^3G,\qquad Q=\Im C=T^3(\Im G)\ge0 .
$$

Write $f$ for the [one-site transfer characteristic function](transfer.md) and $F=f^3$. Define

$$
a=\mathrm i\int_0^\infty f(v)U_{-v}\,dv,\qquad
\alpha=A-a .
$$

The integral is norm convergent by exponential decay. Let $M_N$ be as in [the field note](field.md). Take a common subsequence on which the following local weak limit exists, in the sign convention of [the four-factor calculation](lag-four.md),

$$
M_N(u,u,u,0)
\ \longrightarrow\
2m\int_0^\infty F(u+w)f(w)\,dw+c(-u) .
\tag{1}
$$

Thus $c(h)$ uses the single time minus the triple time. Formally it is $\Lambda[y(0)^3y(h)]$ with the stationary degree-four remainder, **including** any contribution at degree four that is not determined by the positive measure on nonzero paths. For this proof it suffices to take (1) locally weak-* in $L^\infty$ with bounded real $c$. In particular this proof does not replace $\Lambda$ by integration on nonzero paths.

**Theorem.** For every fixed $h\in\mathbb R$,

$$
\boxed{\displaystyle
\lim_N \mathcal T \cos(hD)\,\alpha^*Q\alpha
=-\frac12\int_0^\infty f(v)\big[c(h+v)+c(-h+v)\big]\,dv .}
\tag{2}
$$

The right side is a continuous positive-definite function of $h$. In particular $\int_0^\infty f(v)c(v)\,dv\le0$. No symmetry of $c$ is required. The identity uses no sign or size restriction on $E$ beyond compactness. One can also average the two reflected energies before passage to the limit.

## Finite-time objects

Use $\gamma_i(s)=U_s\gamma_i U_{-s}$ for a time-translated Majorana. Write

$$
\begin{aligned}
A_s^{(N)}&=T(U_s G)U_{-s}=\mathbb E_i\gamma_i G\gamma_i(s),\\
C_s^{(N)}&=T^3(U_s G)U_{-s},\\
K_s&=\mathrm i\int_0^s f(v)U_v\,dv,\qquad
J_s=\mathrm i\int_0^s F(v)U_v\,dv,\\
A_s^\#&=(A+K_s)U_{-s},\qquad C_s^\#=(C+J_s)U_{-s}.
\end{aligned}
$$

The site average $\mathbb E_i$ is uniform and independent of the disorder. Integrals with negative upper limit are oriented. In the common real Majorana basis $D,G,U_s$ are symmetric under transpose. If $\mathcal Z_s(X)=\mathbb E_i\gamma_i X\gamma_i(s)$, then
$\mathcal Z_s(X)=(Y_{-s}(X^\top))^\top$ with $Y$ as in [the field note](field.md). In particular $\mathcal Z_s^j G=T^j(U_s G)U_{-s}$ for $j=1,3$. Transposition preserves the complex Hilbert–Schmidt inner product and $Y_t$ is self-adjoint. Hence, exactly,

$$
\mathcal T (C_v^{(N)})^* A_t^{(N)}
=M_N(-v,-v,-v,-t).
\tag{3}
$$

For bounded real $s,t$ we prove

$$
\begin{aligned}
\frac{m_N}{8}f(s)f(t)
={}&2\Re\mathcal T(A_t^\#)^*Q A_s^\#\\
&-\int_0^s f(s-v)\Re M_N(-v,-v,-v,-t)\,dv\\
&-\int_0^t f(t-v)\Re M_N(-v,-v,-v,-s)\,dv+o(1).
\end{aligned}
\tag{4}
$$

The error tends to zero uniformly on each fixed compact time set. By the commutator estimate of [the field note](field.md), the imaginary parts of the fourth moments in (4) are $o(1)$ there. We will only use the real parts.

## Error estimates

Write $\|R\|_p=(\mathbb E\tau|R|^p)^{1/p}$ and $\|R\|_{p,b}=(\mathcal T |R|^p)^{1/p}$, allowing independent site averages as well. The following inputs hold on fixed bounded time sets, for every sufficiently large fixed $p$ and arbitrarily small $\epsilon>0$.

* By [the matrix transfer bound](conditional-transfer.md) and [the field estimate](field.md), $\|T^j U_s-f(s)^j U_s\|_p=O(N^{-1/2+\epsilon})$ for $j=1,3$. Also $\|\mathbb E_i\gamma_i(s)\gamma_i(t)-f(s-t)I\|_p=O(N^{-1/2+\epsilon})$. The change from $\sqrt{N a_N}H_N$ to $B$ affects $f$ by $O(N^{-1})$ here.
* By [the distinct-site estimate](lag-four.md), $\|\{\gamma_i(s),\gamma_j(t)\}\|_p=O(N^{-1/2+\epsilon})$ for fixed $i\ne j$. Conjugating by $U_{-t}$ reduces this to one time. In particular a translated Majorana can be anticommuted through a fixed product of other distinct translated Majoranas with a sum of errors satisfying this same estimate.

For clarity, a single such error in a trace with $r=2$ or $3$ resolvents and otherwise uniformly bounded factors costs at most

$$
C N^{-1/2+\epsilon+1/(2p)}
\eta^{1-r-1/p}=o(1).
\tag{5}
$$

Indeed $\|G\|_{2,b}^2=m_N/\eta$ and $\|G\|_{\rm op}\le\eta^{-1}$. Apply Hölder with the error in the $p$-norm for $\bar\tau$, two resolvents in the $2p/(p-1)$-norm and the others in operator norm. Take $p$ sufficiently large and $\epsilon$ small relative to $\delta$. Errors with one resolvent cost $o(1)$ by [the upper count](short-window.md), $\mathcal T|G|\le C\log N$, and Hölder, as in [the marked calculation](marked.md). These estimates also apply to conjugated resolvents. In products of a fixed number of otherwise unrestricted uniform labels, excluding or including collisions costs $O(N^{-1}\eta^{1-r})$ for $r=2,3$ by the same bounds without an error factor, and $O(N^{-1}\log N)$ for $r=1$. We use this replacement **after** reducing expressions that require specific labels to be distinct.

## Commutator calculation

Let $i,j$ be a uniformly ordered distinct pair, $P=\gamma_i\gamma_j$ and $V=\gamma_j(t)\gamma_i(s)$. From the resolvent equations,

$$
G^*[B,P]G=PG-G^*P-2\mathrm i\eta G^* P G .
$$

Multiply on the right by $V$, take $\mathcal T$ and average over the pair. In $\mathcal T PG V$, cyclicity gives the product $G\gamma_j(t)\gamma_i(s)\gamma_i\gamma_j$. The two site averages in succession supply $f(s)f(t)$ up to the errors above. In $\mathcal T G^* P V$ average $j$ first, with the same result. The last term is $o(1)$ since the independent pair average of $P G V$ is $\mathcal Z_s\mathcal Z_t G$, of bounded $\|\cdot\|_{2,b}$ by the degree-four bound in [the field note](field.md), and $\eta\|G\|_{2,b}=O(\sqrt\eta)$. Consequently

$$
\mathbb E_{i,j}\mathcal T G^*[B,P]G V
=2\mathrm i\,m_N f(s)f(t)+o(1).
\tag{6}
$$

Write $v_0=N/\binom N4$ and $Q_e$ for a quartic involution. The commutator is

$$
[B,P]=2\sqrt{v_0}\sum_{|e\cap\{i,j\}|=1} J_e Q_e P .
$$

Perform Gaussian integration by parts in (6). Each derivative below is divided by $\sqrt{v_0}$. The common multiplier of the conditional average over odd-intersection quartets is

$$
c_N'=2v_0\cdot 2\binom{N-2}3=\frac{16(N-4)}{N-1}\longrightarrow16 .
$$

The two cases, $e$ containing $i$ or $j$, have equal probabilities. At fixed $N$ all differentiated products are integrable, since the times are real and the regulator is positive.

### Resolvent derivatives

The differentiated traces for a given $e$ sum to

$$
\mathcal T G^* P G^e G V-\mathcal T G^*(G^*)^e P G V ,
\tag{7}
$$

where $G^e=Q_e G Q_e$. Here the plus sign uses $Q_eP=-P Q_e$. First take $e=\{i\}\cup I$, $|I|=3$, $j\notin e$. Then $P G^e=-\gamma_j G^I\gamma_i$ and $(G^*)^e P=\gamma_i(G^*)^I\gamma_j$. In the first trace of (7) interchange $\gamma_j(t)$ and $\gamma_i(s)$ with a minus sign, paying (5). Cyclic permutation and averaging convert (7) to

$$
\mathcal T(A_t^{(N)})^* C A_s^{(N)}
-\mathcal T(A_s^{(N)})^* C^* A_t^{(N)} +o(1).
$$

The averaging over $I$ gives $T^3$ upon dropping the distinctness restrictions. For $e$ containing $j$ instead, interchange $i,j$ and $s,t$ in this expression. Indeed $P$ changes sign and reversing the order of the two translated factors gives another minus sign with negligible error. Thus the mean of both cases contributes, before the common multiplier,

$$
2\mathrm i\Re\mathcal T(A_t^{(N)})^* Q A_s^{(N)}+o(1).
\tag{8}
$$

### Derivatives of the translated factors

Write $Q_e(v)=U_v Q_e U_{-v}$. Duhamel's identity gives the scaled derivative

$$
v_0^{-1/2}\partial_{J_e}\gamma_i(s)
=\mathrm i\int_0^s [Q_e(v),\gamma_i(s)]\,dv .
$$

When $i\notin e$, moving $\gamma_i(s)$ through four distinct factors gives only errors of the type (5). Suppose $e=\{i\}\cup I$ and write $Q_e=\epsilon_e\gamma_i\Gamma$ where $\epsilon_e=\pm1$ and $\Gamma$ is the ordered monomial on $I$, so $\Gamma^*=-\Gamma$. Then $Q_e P=-\epsilon_e\Gamma\gamma_j$. With $\Gamma(v)=U_v\Gamma U_{-v}$ one has

$$
[Q_e(v),\gamma_i(s)]
=-\epsilon_e\{\gamma_i(v),\gamma_i(s)\}\Gamma(v)
+\text{error}.
$$

Here the error comes from moving $\gamma_i(s)$ through the three other sites. The sign $\epsilon_e$ cancels the one in $Q_e P$. The two factors with index $i$ can now be averaged independently of $I,j$, giving $2 f(s-v)I$ up to (5). The derivative of the $i$ factor therefore contributes

$$
2\mathrm i\int_0^s f(s-v)\,\mathbb E_{I,j}
\mathcal T G^*\Gamma\gamma_j G\gamma_j(t)\Gamma(v)\,dv+o(1)
=-2\mathrm i\int_0^s f(s-v)\,\mathcal T(C_v^{(N)})^* A_t^{(N)}\,dv+o(1).
$$

The last minus sign is important. Under cyclic permutation the first four relevant factors become $\Gamma(v)G^*\Gamma$ followed by $\gamma_j$. The triple conjugation average in $(C_v^{(N)})^*$ instead uses $\Gamma(v)G^*\Gamma^*$. One can first make this substitution for distinct sites and then free the indices.

For $e=\{j\}\cup I$ use $Q_e=\epsilon_e\gamma_j\Gamma$, so $Q_e P=+\epsilon_e\Gamma\gamma_i$. Differentiating $\gamma_j(t)$ places $\Gamma(v)$ before $\gamma_i(s)$ after the $j$ average. Moving it past $\gamma_i(s)$ contributes a minus sign, with error (5). This gives exactly the preceding contribution with $s,t$ interchanged. In both cases differentiating the other translated factor contributes $o(1)$. Combining (6) and (8) with the equal-weight average of these two integrals, dividing by $\mathrm i c_N'$ and taking the real part proves (4) with $A^{(N)}$ in place of $A^\#$, by (3).

### Replacing the time-dependent resolvents

Use the positive weighted norm $\|R\|_Q^2=\mathcal T R^* Q R$. At $s=t=0$, the identity just proved gives $\|A\|_Q^2=m_N/16+o(1)$. Also $\mathcal T Q=m_N$. For the replacement it is helpful to keep the regulator in the exact identity

$$
A_s^{(N)}=e^{-\eta s}
\left(A+\mathrm i\int_0^s e^{\eta v}T U_v\,dv\right)U_{-s}.
\tag{9}
$$

Indeed $(U_sG)'=\mathrm i U_s-\eta U_sG$. The rightmost unitaries preserve $\|\cdot\|_Q$. The scalar factors $e^{-\eta s}$ and $e^{\eta v}$ thus cost $O(\eta)$ in this norm on fixed compact sets. For the error $R_v=T U_v-f(v)U_v$,

$$
\mathcal T R_v^* Q R_v\le
\eta^{-1}\sqrt N\,\mathbb E\tau |R_v|^2
=O(\eta^{-1}N^{-1/2+2\epsilon})=o(1).
$$

It follows that $\|A_s^{(N)}-A_s^\#\|_Q=o(1)$ and both norms remain bounded on compact time sets. This proves (4).

For comparison, the exact left side of (3) can also be replaced by $\mathcal T(C_v^\#)^* A_t^\#$ up to $o(1)$ on compact time sets. Here the unweighted Hilbert bounds are $\|C\|_{2,b}=O(1)$ and $\|A\|_{2,b}=O(\eta^{-1/4})$ by contraction, $\|T^2G\|_{2,b}=O(1)$ and $\|A\|_{2,b}^2=\mathcal T G^* T^2G$. In (9) and its version with $T^3$ the integrated transfer errors have $\|\cdot\|_{2,b}=O(N^{-1/4+\epsilon})$. The scalar Fourier integrals $K_s,J_s$ have bounded $\|\cdot\|_{2,b}$ by the expected unit-interval count in $D$ coordinates and the pointwise decay $C/(1+|D|)$ by integration by parts. The integrated corrections due to $e^{\eta v}-1$ satisfy the same estimates with an extra factor $\eta$. Thus the errors in this Hilbert norm are $O(\eta^{3/4}+N^{-1/4+\epsilon})$ for $A_s^{(N)}$ and $O(\eta+N^{-1/4+\epsilon})$ for $C_v^{(N)}$, sufficient for the product. The exact relation (3) avoids the need for this replacement in (4).

## Passing to a fixed lag

The common-translation derivative (4) of [the field note](field.md) with times $(-v,-v,-v,-t)$ gives, uniformly on fixed compact sets,

$$
M_N(-v,-v,-v,-t)
=M_N(t-v,t-v,t-v,0)+2m_N\int_{-t}^0 F(t-v+u) f(u)\,du+o(1).
$$

Thus by (1), for every fixed $t$ the real part has limit as a function of $v$, locally weak-* in $L^\infty$,

$$
\mathcal M(v,t)=2m\int_{-t}^{\infty} F(t-v+u) f(u)\,du+c(v-t).
\tag{10}
$$

The uniform bounds on compact sets permit integration against interval indicators times a bounded continuous function. In taking the size limit in (4) one therefore just replaces $M_N$ by (10) inside both integrals. In particular the real part of the weighted pairing in (4) has a limit at every fixed $s,t$.

Now send $s,t$ to $-\infty$ with $s-t=h$ fixed, **after** the size limit. For $s<0$,

$$
A+K_s=\alpha+\mathrm i\int_{-s}^\infty f(v)U_{-v}\,dv .
$$

The last integral has exponentially small operator norm in $|s|$. Since $\mathcal T Q=m_N$ and $\|\alpha\|_Q$ stays bounded, cyclicity shows that

$$
\Re \mathcal T(A_t^\#)^* Q A_s^\#
=\mathcal T\cos(hD)\,\alpha^* Q\alpha
+O\big(e^{-a_0\min(|s|,|t|)}\big)
$$

with $a_0>0$ independent of $N$. This proves existence of the limit on the left of (2) by approximation by the finite-time limits.

The first term in (10) contributes at most $2m\|f\|_1\int_{-t}^{\infty}|f(u)|\,du$ in the first integral of (4), since $|F|\le1$. This vanishes, as does its counterpart and the source $m f(s)f(t)/8$. For the remaining term, using evenness of $f$,

$$
\int_0^s f(s-v)c(v-t)\,dv
=-\int_0^{-s} f(r)c(h+r)\,dr .
$$

The other integral yields the same expression with $h$ negated and upper limit $-t$. Boundedness of $c$ and integrability of $f$ prove (2), including the minus sign.

For each $N$, the left side of (2) before taking the limit is the cosine transform of the positive finite spectral measure $\mathcal T\big[\mathbf1_{D\in d\xi}\alpha^*Q\alpha\big]$. Positive definiteness passes to the limit. The right side is continuous by continuity of translations in $L^1$ applied to the integrable one-sided kernel. The formula constrains a stationary fourth moment. It does not by itself exclude return mass or identify a point-process limit.

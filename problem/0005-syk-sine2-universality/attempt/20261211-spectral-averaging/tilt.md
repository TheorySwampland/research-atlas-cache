# Uniform control down to the second power in transfer units

We strengthen the probability conclusion of [the polynomial bounds](short-window.md). The new input is a trace estimate on the Gaussian derivative term. It keeps the quartet on the opposite side of two resolvents and uses the small number of odd intersections in the direction of differentiation.

## Result

For each fixed $A_0>0$, with probability at least $1-N^{-A_0}$, simultaneously for all real energies $E$ and regulators $N^{-5/2}\le y\le N^{-1/2}$,
$$
\Im m_N(E+iy)\le C,\qquad
\sqrt N\,\tau(T^2 L)^2+\sqrt N\,\tau L S_4 L\le C .
\tag{1}
$$
Here $m_N$ is the positive-parity normalized Stieltjes transform, and $L$ is in the scaled variables below. On each compact set of energies $\Im m_N(E+iy)\ge c>0$ on the same event. For $y\to0$ with $N^{5/2}y\to\infty$ we have on compact sets
$$
\kappa-o(1)\ \le\ \frac{\Im m_N(E+iy)}{\pi \rho(E)}\ \le\ \kappa^{-1}+o(1)
\tag{2}
$$
with the same probability interpretation, where $\kappa>0.9719$ is the [calibration constant](calibration.md). Uniform little-oh statements apply on each prescribed range satisfying the two limits. There are matching order bounds for interval counts on compact sets for lengths $\ge C' N^{-5/2}$, and the same asymptotic bracket for their density ratios if the lengths vanish and are $\gg N^{-5/2}$ in the sense of ratio tending to infinity.

## Variables and deterministic bounds

Use $B=\sqrt N H_N$, $x=\sqrt N E$, $\eta=\sqrt N y\in[N^{-2},1]$, $G=(B-x-i\eta)^{-1}$, $L=\Im G$, and $\bar\tau=\sqrt N\tau$ on the full module. Site averages are as in [the intersection calculation](overlap.md). Define
$$
U=\bar\tau L,\quad
Y=\bar\tau L S_4 L,\quad
W=\bar\tau(T^2 L)^2,\quad
H=\bar\tau L(S_4 G)(S_4 G)^* .
$$
Here $H$ denotes a nonnegative scalar quantity, not the original Hamiltonian. Thus $H$ is $\sqrt N H_0$ in that calculation. By Cauchy–Schwarz and the comparison following (7) there,
$$
Y^2\le U H,\qquad Y\le C W,\qquad W\le C(Y+U).
\tag{3}
$$
In particular these hold pointwise, including at the smallest height. By (3) of [the short-window note](short-window.md), outside a set of probability at most $C\exp(-cN^\alpha)$ for some $\alpha>0$,
$$
U^2\le C(1+W),\qquad U\le C(1+Y)^{1/2},
\qquad (1+Y)^{3/2}\le C(1+H).
\tag{4}
$$
That event can also require the unit-interval count there in $B$ coordinates, and can be used simultaneously on a fixed polynomial number of energies and heights. All quantities here are polynomially bounded deterministically. Thus the exceptional set costs $o(N^{-A})$ for every fixed $A$ in the estimates below, even with weights bounded by $\exp(C(\log N)^2)$.

For any real vector $b$ of quartic coefficients put $X_b=\sum_e b_e Q_e$ without variance normalization. With $Z=L$ or $Z=|G|$, for every fixed $\epsilon>0$,
$$
\bar\tau Z X_b^2\le C_\epsilon N^\epsilon(1+\bar\tau Z)\|b\|^2 .
\tag{5}
$$
Indeed $\|X_b\|_{2p,\tau}\le C_p\|b\|$ for every integer $p$, uniformly over the coefficient vector. In the even trace moment only words of empty symmetric difference survive, with signs of modulus one. Replacing coefficients by their absolute values bounds the moment by the Boolean sign polynomial moment of degree four, bounded by hypercontractivity. Equivalently the scalar moment bound follows by the usual two-point inequality iterated over sign variables. Apply Hölder with $Z$ in exponent $p/(p-1)$, using its operator bound $N^2$ and the factor $\sqrt N$ in $\bar\tau$. Large fixed $p$ gives (5). This is a pointwise bound even for a direction selected from the sample.

Write $\nabla$ for the Gaussian coefficient gradient. Differentiating the resolvent in a unit direction inserts $\sqrt{N/\binom N4}\,X_b$. We obtain
$$
\|\nabla m_N\|\le C_\epsilon N^{-3/2+\epsilon}\eta^{-1}(1+U),\qquad
\|\nabla Y\|\le C_\epsilon N^{-3/2+\epsilon}\eta^{-1}\sqrt{(1+U)H}.
\tag{6}
$$
The first inequality means the supremum over real unit directions, or the Euclidean norm of the complex gradient with a harmless factor. For the second, by self-adjointness of $S_4$ it suffices to estimate the derivative on one of the two $L$ factors. Bound the resulting trace by
$$
|\bar\tau G X_b G S_4 L|
\le \eta^{-1}(\bar\tau L X_b^2)^{1/2}
(\bar\tau L (S_4 L)^2)^{1/2}.
$$
This uses $G^*G=GG^*=L/\eta$. The last squared norm is bounded by $H$ since the trace of $L$ against the commutator of the real and imaginary parts of $S_4G$ vanishes by transposition. The first estimate is the same argument with the identity in place of $S_4 L$.

## Derivative term in the intersection identities

At a fixed center use a finite list of heights from $\eta$ to $1$ obtained by doubling, ending at $1$. The bounds below apply separately to any height on the list, using the sublist of greater or equal heights. Denote $X=1+Y$ and $X_*=\max_h (1+Y_h)$ on the list. On the event above,
$$
1+\bar\tau |G|\le C\log(2N)\sqrt{X_*},\qquad
\bar\tau |G| S_4 L\le C\log(2N) X_* .
\tag{7}
$$
For the first use $|G|\le C\sum_h L_h$ on $|B-x|\le1$ and the unit-interval count outside, summing to distance $N^4$ with the remaining tail bounded by $\sqrt N/N^4$. For the second use $|G|\le C(I+\sum_h L_h)$ globally, together with
$\bar\tau L_h S_4 L\le C\sqrt{W_h W}$ by positivity with replacement and self-adjointness of $T^2$. Use (3)–(4).

Denote the remainder in (3) of [the intersection identities](overlap.md), multiplied by $\sqrt N$, by $R_{p,F}$, with $p=2,4$ and a nonnegative smooth disorder weight $F$. We claim
$$
|R_{4,F}|+N^{-1}|R_{2,F}|
\le C_\epsilon N^{-2+\epsilon}\eta^{-1/2}
\mathbb E\,X_*^{3/4}\|\nabla F\|+\operatorname{err}.
\tag{8}
$$
The error here and below is smaller than every inverse power for the weights used below, including their first derivatives, by the exceptional-set estimate after (4).

For a uniform $p$-set $P$ let $b(P)$ be the restriction of $\nabla F$ to quartets meeting $P$ oddly, zero elsewhere. The exact integration by parts in [the positive identity](positive-identity.md) bounds the remainder by
$$
\sqrt{N/\binom N4}\,\mathbb E\mathbb E_P
|\bar\tau G^* X_{b(P)} G^P|.
$$
Split $G^*$ into absolute square roots with phase. Hilbert–Schmidt Cauchy bounds the trace by
$$
(\bar\tau |G| X_{b(P)}^2)^{1/2}
(\eta^{-1}\bar\tau |G| L^P)^{1/2}.
$$
The restricted gradient satisfies $\mathbb E_P\|b(P)\|^2\le C N^{-1}\|\nabla F\|^2$. Apply (5) and Cauchy in $P$, then (7) for $p=4$. For $p=2$ use $\bar\tau |G| S_2 L\le U/\eta$ and $N^{-1}/\sqrt\eta\le1$. Absorbing logarithms by changing $\epsilon$ proves (8).

The two exact identities and (6) of [the intersection calculation](overlap.md) now give
$$
\mathbb E F H
\le C\mathbb E F U+
C_\epsilon N^{-2+\epsilon}\eta^{-1/2}\mathbb E X_*^{3/4}\|\nabla F\|
+\operatorname{err}.
\tag{9}
$$
In detail the $K_4$ contribution costs $C\mathbb E F Y/(N^2\eta)$, which is absorbed by (3) and Young's inequality. The $K_3$ term costs $O(N^{-1})$ times the estimate furnished by the pair identity. This proves the displayed estimate for $H$ itself, before reducing to $Y$.

## High moments

For one height on the list take $F=X^j$ with $j=\lceil\log N\rceil$. By (4) and (6) the derivative contribution in (9) is at most
$$
C_\epsilon j N^{-7/2+2\epsilon}\eta^{-3/2}
\mathbb E X^{j-3/4} X_*^{3/4}\sqrt H+\operatorname{err}
\le N^{-1/4}\mathbb E (X^j H+X_*^j)+\operatorname{err}.
\tag{10}
$$
Here $\eta^{-3/2}\le N^3$, $\epsilon$ is sufficiently small and $j\ge2$. The last step splits the power of $X$ as $X^{j/2}X^{j/2-3/4}$ and uses $X^{j-3/2}X_*^{3/2}\le X_*^j$. Absorb the $H$ term. Then (4) gives
$$
\mathbb E X^{j+3/2}
\le C\mathbb E X^{j+1/2}+C N^{-1/4}\mathbb E X_*^j+\operatorname{err}.
$$
Choose the height maximizing $\mathbb E X^{j+3/2}$ in the original list. For the last term use that the list has $O(\log N)$ elements and every $X\ge1$. Absorbing once more and using Hölder gives $\max_h \|X_h\|_{j+3/2}\le C$. The starting height and energy were arbitrary.

Markov's inequality gives (1) with a constant depending on the failure power. Use an inverse-polynomial mesh on $|x|\le 2 N^4$ and the regulator interval, with mesh finer than the reciprocals of the deterministic polynomial derivative bounds. For instance first derivatives of $U,Y,W$ in $x,\eta$ are $O(\sqrt N\eta^{-3})$ for $\eta\le1$ by the resolvent norm. The high-probability bound $\|B\|\le N^4$ covers the omitted energies. This proves (1).

## Testing a small-probability event

The remaining conclusions follow by redoing the scalar calibration under polynomially bounded changes of measure. Let
$$
F=N^{B_0 g(U)},\qquad 0\le g\le1,
$$
where $B_0>0$ is fixed and $g$ smooth with fixed bounded first derivative. Write $\mathbb E_F$ for expectation with this normalized density relative to the Gaussian law. By (1), $U,W,Y$ and their maxima on the chosen list have bounded fixed moments under this law, with constants allowed to depend on $B_0$. Indeed the failure power may be chosen arbitrarily large, $F\le N^{B_0}$ and $\mathbb E F\ge1$. By (6), (8),
$$
\frac{|R_{4,F}|+N^{-1}|R_{2,F}|}{\mathbb E F}
=O_\epsilon\left(N^{-7/2+2\epsilon}\eta^{-3/2}\log N\right)=o(1).
\tag{11}
$$
For (7) of [the lower-bound argument](lower.md), the normalized derivative term is bounded by $C N^{-9/4}\mathbb E_F(\sqrt{R}\|\nabla\log F\|)$, where $R=\bar\tau |T^2 G|^2$. Since $R\le U/\eta$, (6) bounds this by
$O_\epsilon(N^{-15/4+\epsilon}\eta^{-3/2}\log N)=o(1)$.

At all the heights considered, (9) and (11) yield $\mathbb E_F H\le C\mathbb E_F U+o(1)$. By (3) this gives $\mathbb E_F W\le C\mathbb E_F U+o(1)$. The same-half-plane estimate in [the lower-bound proof](lower.md), now with the just computed derivative error, gives
$$
\mathbb E_F R\le C\mathbb E_F U+o(1)
$$
by its with-replacement estimate and absorption. Here $\mathbb E_F\bar\tau |G|=O(\log N)$ by (7) above. The lower test (4)–(6) of that proof also gives $\mathbb E_F R\ge c_K>0$ on compact energies. Its high-probability transfer and Fourier tests remain valid under polynomial tilting and the trace-norm bound needed there now follows from (1), (7). The leading lower constant depends only on the limiting Gaussian density test on the compact set. Thus $\mathbb E_F U\ge c'_K>0$ with a limiting constant independent of $B_0,g$.

If $\eta\to0$ and $N^2\eta\to\infty$, the proof of [calibration](calibration.md) applies to $\mathbb E_F$. For clarity we list the inputs in this regime.

* The same-half-plane bound just used gives $\mathbb E_F \bar\tau G S_4 G=o(1)$ and $\mathbb E_F R=O(1)$. The replacement errors vanish exactly as in (2) there. For the lower tests all conditional-transfer and Fourier estimates are high probability with arbitrarily large failure power. The Poisson tails vanish under $\mathbb E_F$ by (1), summing the upper count in dyadic intervals. Thus the two lower projections are unchanged.
* The normalized $\sqrt N K_3$ expectation is $O(1)+|R_{2,F}|O(1)/\mathbb E F=o(N)$, enough for its $O(1/N)$ coefficient in (6) of [the intersection calculation](overlap.md). The four-site identity gives $\sqrt N\,\mathbb E_F K_1\to m/32$ along a subsequence with $\mathbb E_F U\to m$. Here the $O(N^{-2})$ coefficient on $K_3$, (11) and $\eta\mathbb E_F R=o(1)$ suffice. Hence the scaled $H_1$ budget of [calibration](calibration.md) remains at most $m/32$ in the limit.
* In controlling the marker errors in (5) of [calibration](calibration.md), one needs $\sqrt N\,\mathbb E_F H_3=o(N)$. This follows from the preceding $K_3$ estimate and the diagonal contribution $O(1/(N\eta))=o(N)$. The $H_4$ estimate is still $O(1/\eta)$. The scalar $\tau B^2/N$ and the normalized grade-four error $C_4/N$ in that proof still have the required convergence in the weighted $L$ pairings. Indeed their centered normalized trace moments of any fixed order have the same $N$ powers as their second-moment estimates, by Boolean comparison on the fixed Clifford grade and Gaussian polynomial hypercontractivity on the coefficients. More explicitly, for any fixed large $p$ one has $\mathbb E\tau|C_4/N|^{2p}\le C_p N^{-2p}$. Hölder with $F$, $L$ costs at most $N^{(B_0+1/2+2)/(2p)}$ on top of $N^{-1}$ and a bounded power of $\mathbb E_F U$. This gives $o(1)$ by choosing $p$ sufficiently large. The exact average of $B_P^2$ in that proof consequently still has weighted trace $O(N^{1-|P|})$ for $2\le |P|\le4$.

We conclude (2) for $\mathbb E_F U$ in place of $U$. Heights with $\eta$ bounded below follow directly from [the Fourier law](local-law.md).

Finally suppose a violation by a fixed positive margin of the upper bound of (2) has probability $\ge N^{-A}$ along a sequence of energies and heights. Pass to a subsequence with a limiting energy. Choose $g$ equal to one on the violating range and zero up through a threshold strictly between that range and the limiting bound. With $B_0>A+1$ the tilted probability of staying below the intermediate threshold tends to zero. This contradicts the tilted upper bound. The lower endpoint and the uniform positive lower bound follow by a decreasing cutoff in the same fashion, using (1) to bound the negligible contribution from large $U$ under the tilt. Since the sequence was arbitrary, mesh interpolation with a larger fixed failure power proves the simultaneous assertions. One may decrease the margin arbitrarily slowly to obtain the uniform little-oh.

The upper and lower counts follow by the Poisson comparison and lattice packing of [the lower-bound proof](lower.md), now on the common high-probability event at $y=N^{-5/2}$. To obtain the bracket for lengths $h$ with $hN^{5/2}\to\infty$, choose $N^{-5/2}\ll y\ll h$ and integrate the Poisson estimate over the intervals. The smoothing error is $O(y(1+\log(h/y)))=o(h)$ by the same dyadic argument as in [calibration](calibration.md). This proves the interval assertions.

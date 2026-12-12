# Joint projection at one and three marked sites

This note adds a functional constraint to [the bulk calibration](calibration.md). It applies to the same Gaussian quartic Hamiltonian on the full Clifford module. The spectral trace consequences apply to positive parity by the real structure. In the regime $N\eta\to\infty$ the constraint gives a strict improvement in the variational bound for $w/m$. The argument below is analytic and requires no computation of a spectrum.

## Regime and notation

Let $E=E_N$ stay in a fixed compact set, $B=\sqrt N H_N$, $x=\sqrt N E$, and

$$
z=x+i\eta,\qquad G=(B-z)^{-1},\quad X=\Re G,\quad L=\Im G,\qquad
\bar\tau=\sqrt N\,\tau .
$$

Here $\tau$ is full normalized trace. Initially assume $\eta\to0$ and $N^2\eta\to\infty$. In original energies $y=\eta/\sqrt N$. As in [calibration](calibration.md), pass to a subsequence with

$$
E\to E_0,\qquad
m_N^L=\mathbb E\bar\tau L\to m>0,\qquad
\mathbb E\bar\tau(T^2L)^2\to w .
$$

The conjugation $A\mapsto A^S$ is by the Majorana monomial on $S$, and $T$ averages single-site conjugations. Put $V=(B-x)/4$ and $V_S=V^S$. The factor $4$ makes the one-site limiting difference have variance one. Write $\nu$ for the law of one fourth of a variable with the [transfer law](transfer.md) $\mu$, and $\phi(t)=f(t/4)$ for its real characteristic function.

For a uniform quartet $e$ and a uniform $j$-subset $S\subseteq e$, define

$$
Z_j(S)=16\,\mathbb E_{e\mid S} G^e,\qquad j=1,3 .
$$

All site averages are independent of the disorder. The real Hilbert inner product for fields indexed by $S$ is

$$
\langle A,B'\rangle_j
=\frac{1}{m_N^L}\mathbb E\mathbb E_S\Re\bar\tau L A(S)B'(S)^* .
$$

A field on one site may be evaluated at a specified member of a uniformly ordered triple in the analogous Hilbert space. Below $i$ denotes a site and $\mathrm i$ denotes the imaginary unit.

## The projection identity

For every real odd Schwartz function $h$ whose Fourier transform is smooth and compactly supported,

$$
\langle h(V_i),Z_1\rangle_1+
\langle h(V_S),Z_3\rangle_3
\ \longrightarrow\
4\int v h(v)\,\nu(dv).
\tag{1}
$$

For every bounded real Borel $h$, exactly at finite size,

$$
\langle \mathrm i h(V_i),Z_1\rangle_1
=\langle \mathrm i h(V_S),Z_3\rangle_3 .
\tag{2}
$$

At the smallest heights these identities control the indicated pairings of $Z_3$ via the bound on $\|Z_1\|_1$ from [calibration](calibration.md). The full norm of $Z_3$ needs a separate estimate. If $N\eta\to\infty$, both norms $\|Z_j\|_j$ stay bounded and (1) extends to every bounded continuous odd $h$. For pure sine tests (1) holds on the full range $N^2\eta\to\infty$.

### Smooth transfer estimates

We use the matrix moment proof of [conditional transfer](conditional-transfer.md). Write $U_s=e^{\mathrm i s(B-x)}$. For every fixed $q=1,2,3$ and fixed $s$ in a bounded interval, with $S_q$ the uniform average of $q$-site conjugations, one has

$$
\Big(\mathbb E\tau |S_q U_s-f(s)^q U_s|^{16}\Big)^{1/16}
=O(N^{-1/3}).
\tag{3}
$$

The constants are uniform on the interval. Indeed (2) of that note with $k=8$ and sufficiently small fixed $\epsilon$, followed by its mean estimate, gives this rate. The time there is $s/\sqrt{a_N}$ with $a_N=(1-1/N)(1-2/N)(1-3/N)$, which changes the limit by $O(N^{-1})$. Replacing $T^q$ by $S_q$ costs $O_q(N^{-1})$ in operator norm. The same estimate holds when a bounded number of sites are excluded in the average, by coupling the choices of sites.

A uniformly operator-bounded error $R$ satisfying (3) in place of the difference there can be paired with a single singular resolvent. Indeed for $r=16/15$,

$$
\mathbb E\bar\tau |G|^r\le \eta^{-1/15}\mathbb E\bar\tau |G|
=O(\eta^{-1/15}\log N)
$$

by [the lower bound note, (3)](lower.md). Hölder's inequality then gives

$$
|\mathbb E\bar\tau G R|
\le C N^{1/32-1/3}\eta^{-1/16}(\log N)^{15/16}=o(1).
\tag{4}
$$

One may include an independent site average in the norm or multiply $R$ on either side by uniformly bounded matrices. The same error also satisfies

$$
\mathbb E\bar\tau L RR^*
\le (\mathbb E\bar\tau L^{8/7})^{7/8}
     (\mathbb E\bar\tau |R|^{16})^{1/8}
\le C\eta^{-1/8} N^{1/16-2/3}=o(1).
\tag{5}
$$

These bounds are small even for $\eta=N^{-2}$.

Under the normalized positive weight $(m_N^L)^{-1}\mathbb E\bar\tau L$, the spectral variable $B-x$ tends weakly to zero. Outside every fixed radius $\delta>0$ the weight is $O(\eta/\delta)$ by the [expected upper count](short-window.md). By (3)–(4), the law of $V_S$ under this weight and the $j$-site average tends weakly to $\nu^{*j}$ for $j=1,2,3$, by its characteristic function. Explicitly, its integral against a bounded continuous function $k$ is $(m_N^L)^{-1}\mathbb E\mathbb E_S\bar\tau L k(V_S)$.

### Integration by parts

Let $v_0=N/\binom N4$, $D_i=B^i-B=-2\sqrt{v_0}\sum_{e\ni i}J_e Q_e$. Use an ordered uniform tuple of distinct sites $(i,a,b,c)$ and $e=\{i,a,b,c\}$. For a smooth matrix function $k(B-x)$ with bounded derivatives as needed below, the exact identity is

$$
\begin{aligned}
\mathbb E\bar\tau k(B-x)\big[(B-z)TG-I\big]
={}&8\,\mathbb E\mathbb E_{i,a,b,c}
\bar\tau k(B-x)G^{abc}G^i\\
&+8\,\mathbb E\mathbb E_{i,a,b,c}
\bar\tau Dk_{B-x}[Q_e]\,Q_e G^i .
\end{aligned}
\tag{6}
$$

Indeed $(B-z)G^i-I=-D_iG^i$. Integrate by parts in $J_e$ on the right of this last equality, with test $k(B-x)$ inside the trace. Since $i\in e$, $\partial_{J_e}G^i=\sqrt{v_0} G^i Q_e G^i$ and $Q_e G^i Q_e=G^{abc}$. The coefficient is $2v_0\binom{N-1}3=8$.

Use $k(u)=h(u/4)$ and write $k(u)=\int_0^\infty \chi(s)\sin(su)\,ds$ with smooth compactly supported real $\chi$ on the positive half-line including zero. The imaginary part on the left of (6) has limit

$$
m\int u k(u)\,\mu(du) = -m\int_0^\infty\chi(s)f'(s)\,ds .
\tag{7}
$$

In fact the factor $(B-x)k(B-x)$ is bounded and the one-site convergence above applies after moving $T$ across the trace. The remaining term $\eta\mathbb E\bar\tau k(B-x) T X$ is $O(\sqrt\eta)$ by Cauchy–Schwarz, $\mathbb E\bar\tau |G|^2=m_N^L/\eta$ and $\mathbb E\bar\tau k(B-x)^2=O_k(1)$ by the unit-interval upper bound.

For the derivative term, the directional derivative of $U_s$ in direction $Q_e$, multiplied on the right by $Q_e$, is

$$
\mathrm i\int_0^s U_{s-r} U_r^e\,dr .
$$

Thus for sine the integrand is the half-sum of $U_{s-r}U_r^e$ and $U_{-(s-r)}U_{-r}^e$. In (6) conjugate the trace by $\gamma_i$. The positive-frequency product becomes $U_{s-r}^i U_r^{abc}G$, and similarly for negative frequencies. Replacing the choice of $i$ and the triple by independent choices costs $O_k(N^{-1}\mathbb E\bar\tau|G|)=o(1)$ by the bounded integrands. Then (3)–(4) replace the half-sum by $f(s-r) f(r)^3\cos(s(B-x))$ against $G$. Consequently the imaginary part of the second line of (6), **including** its factor eight, has limit

$$
8m\int_0^\infty\chi(s)\int_0^s f(s-r) f(r)^3\,dr\,ds
=-\frac m2\int_0^\infty\chi(s)f'(s)\,ds
\tag{8}
$$

by the transfer equation. All interchanges here involve fixed bounded time intervals.

For the first line of (6), take the imaginary part of the trace before site averaging. The real and imaginary parts of the resolvents, as well as $k(B-x)$, are real symmetric in the common real Majorana basis. Thus the two contributions are

$$
\bar\tau k(B-x) L^{abc} X^i,\qquad
\bar\tau k(B-x) X^{abc} L^i .
$$

Conjugate respectively by the triple and the single site, using cyclicity and transposition to put $L$ first and $X^e$ last. After averaging this gives $(m_N^L/16)$ times the sum on the left of (1), before the factor eight. Combining (7) and (8) gives (1) with the stated normalization. To prove (2), the relevant trace is $\bar\tau L h(V_S)L^e$. Conjugation by $e$ exchanges $S$ with its complement inside $e$ and interchanges the two $L$ factors. Transposition restores the order, proving equality.

## The two norm budgets

Assume from now on $N\eta\to\infty$. In this regime

$$
\limsup\|Z_1\|_1^2\le8,\qquad
\lim\|Z_3\|_3^2=16 .
\tag{9}
$$

The first is the $H_1$ bound in [calibration](calibration.md). For the second use (3) of [the overlap calculation](overlap.md) at $p=2$, $F=1$. The coefficient $c_{2,1}\to16$, and

$$
\eta\,\mathbb E\bar\tau G^* S_2G=O(\sqrt\eta+N^{-1})
$$

by $S_2=(NT^2-\mathrm{Id})/(N-1)$, $\mathbb E\bar\tau |G|^2=m_N^L/\eta$ and $\mathbb E\bar\tau |T^2G|^2=O(1)$. Therefore $\sqrt N\,\mathbb E K_3\to m/16$. In $H_3=p_{3,3}K_3+p_{3,4}K_4$ the last term contributes $O(1/(N\eta))=o(1)$ after multiplication by $\sqrt N$ and averaging. This proves (9) since $\|Z_3\|_3^2=256\sqrt N\,\mathbb E H_3/m_N^L$. This is the step requiring the additional scale restriction.

For bounded continuous odd $h$, approximate in $L^2(\nu+\nu^{*3})$ by the test class in (1), first using smooth compactly supported odd functions and then applying smooth even frequency cutoffs. For each fixed approximant weak convergence of the two weighted laws passes the squared approximation error to the limit. Use (9) and Cauchy–Schwarz on both sides of (1), with the finite second moment of $\nu$ on the right. This proves the extension.

### Pure frequencies at smaller heights

For $h(v)=\sin(tv)$ with fixed real $t$, split into $\eta>N^{-1/2}$, already treated by (9), and $\eta\le N^{-1/2}$. In the latter case apply (6) directly with $k(v)=\sin(tv/4)$. The derivative computation in (8) holds at a single frequency. In (7) the term multiplied by $\eta$ is bounded by $\eta\mathbb E\bar\tau|G|=o(1)$ by trace-norm contraction of $T$. For the other term, in the normalized two-point law of $V$ and $V_i$ let $u$ be the starting energy, weighted by $L$, and $v$ the final energy, with the squared eigenvector overlaps as transition weights. Then $\mathbb E|u|\le \eta\mathbb E\bar\tau|G|/(4m_N^L)=o(1)$, while $v-u$ has second moment converging to one by (4) of [calibration](calibration.md) applied to $D_i/4$. The final marginal tends to $\nu$, so the integral of $v h(v)$ tends to $\int v h(v)\,\nu(dv)$ by uniform integrability. This justifies (7) at the chosen frequency and proves (1) throughout the claimed regime.

### A variational formulation

We return to $N\eta\to\infty$.

Suppose $Y_1,Y_2,Y_3$ are independent with law $\nu$, and $H=Y_1+Y_2+Y_3$. For any finite collection of bounded continuous real tests one may take a further subsequence so all the corresponding pairings in (1)–(2) have limits. Write $u(h),v(h)$ for the limits of $\langle h(V_i),Z_1\rangle_1$, $\langle\mathrm i h(V_i),Z_1\rangle_1$. For odd $h$ the triple real pairing is $4\mathbb E Y_1 h(Y_1)-u(h)$, and for every real $h$ the triple imaginary pairing is $v(h)$.

In the real Hilbert space of complex-valued tests, these are the pairings of a single vector of norm at most four with the triple tests $h(H),\mathrm i h(H)$ and with the single-coordinate tests $h(Y_j),\mathrm i h(Y_j)$. The projection onto any one coordinate has norm at most $\sqrt8$. Here the statement about projections concerns the chosen test spans, or their closures for a countable family after diagonal extraction.

To justify the formulation, the conditional average of $Z_3(S)$ given any single specified member $i$ of the uniform triple $S$ equals $Z_1(i)$ at fixed disorder. The required Gram matrices of the tests converge to the stated independent-variable Gram matrices. For exponentials, averaging the other two sites of a triple at fixed $i$ gives

$$
\mathbb E_{S\mid i} e^{\mathrm i tV_S}
=\phi(t)^2 e^{\mathrm i t V_i}+o(1)
\tag{10}
$$

in the weighted Hilbert norm, by conjugating the two-site estimate (3) by $\gamma_i$ with $i$ excluded, and then using (5). For distinct single coordinates one can first average without enforcing distinctness at cost $O(1/N)$ for bounded tests. The unconditioned one-site average of $e^{\mathrm i t V_i}$ converges to $\phi(t)I$ in this norm by (3), (5) and concentration of the weighted initial energy at zero. Along with the individual marginal laws this proves every required inner product of exponential tests. The same holds for bounded continuous functions by approximation in $L^2$ of their respective limiting marginals by finite linear combinations of exponentials, using weak convergence as above. The convergence concerns these pairwise inner products. No joint functional calculus of the noncommuting matrices is assumed. The norm claims now follow by testing arbitrary linear combinations in (9) and using the Hilbert space representation of bounded linear functionals.

## A strict improvement by a single frequency

Put $d_i=D_i/4$ and $c=16w/m$. From (4) of [calibration](calibration.md) and (2) here,

$$
\|d_i\|_1^2\to1,\qquad
\langle d_i,Z_1\rangle_1\to1,\qquad
\langle \mathrm i I,Z_1\rangle_1\to c,\qquad
\langle d_i,\mathrm i I\rangle_1=0 .
$$

Thus $0\le c\le\sqrt7$ and

$$
\limsup\|Z_1-d_i-\mathrm i cI\|_1\le \epsilon,\qquad
\epsilon=\sqrt{7-c^2}.
\tag{11}
$$

The coordinate $d_i$ has the Gram limits of the real test $Y_j$ on a single site. Indeed for bounded continuous real $h$ the trace pairing $\langle d_i,h(V_i)\rangle_1$ is the integral of $(v-u)h(v)$ under the two-point probability law with starting energy $u$ in $V$, final energy $v$ in $V_i$, and mass proportional to the initial Poisson weight times the squared eigenvector overlap. The starting law tends to zero in probability and the final law tends weakly to $\nu$. The second moment of $v-u$ equals $\|d_i\|_1^2\to1$, which gives uniform integrability for first powers. Hence this pairing tends to $\mathbb E Y_1 h(Y_1)$. Its pairing with $\mathrm i h(V_i)$ vanishes by reality. For distinct sites the cross pairing of $d_i,d_j$ tends to zero since $\mathbb E_i d_i=-2B/N$ has vanishing weighted norm, by $\mathbb E\bar\tau LB^2\le2x^2 m_N^L+2\eta\sqrt N$. Pairings with a bounded test of the triple follow from (10) for exponentials. Thus we may include the $d_i$ in the preceding projection argument.

Choose $t=5/6$ and set

$$
a=\phi(t),\qquad b=-\phi'(t),\qquad q(v)=\sin(tv)+\mathrm i\cos(tv).
$$

Use the triple test

$$
\Psi=q(V_S)-a^2\sum_{i\in S} q(V_i)+2\mathrm i a^3 I .
$$

In the limit its Gram vector is $q(H)-a^2\sum_j q(Y_j)+2\mathrm i a^3$, orthogonal to each individual coordinate space because $\mathbb E[q(H)\mid Y_j]=a^2 q(Y_j)$. Its limiting squared norm equals

$$
1-a^6-3a^4(1-a^2)=(1-a^2)^2(1+2a^2).
$$

By (11), for $u=u(\sin(t\,\cdot))$ and $v=v(\cos(t\,\cdot))$ one has $|u-b|\le\epsilon$ and $|v-ca|\le\epsilon$. The limiting pairing of $\Psi$ with $Z_3$ is

$$
4b-(1+3a^2)u+(1-3a^2)v+2ca^3.
$$

It differs from $(1-a^2)(3b+ca)$ by at most $4\epsilon$ for $0\le a\le3/4$. The four asymptotically orthonormal directions $\mathrm i I$ and the three $d_i$ already use squared norm $c^2+3$ of the budget in (9), by conditioning on each individual site. Projecting also onto $\Psi$ gives the necessary inequality

$$
3b+ca\le\sqrt{(13-c^2)(1+2a^2)}+\frac{4\epsilon}{1-a^2}.
\tag{12}
$$

For completeness the second, fourth, sixth and eighth moments of $\nu$ are $1,4,37,640$ by the [first-return recursion](transfer.md). The usual global alternating polynomial bounds for cosine and for $y\sin y$ give the rational inequalities
$$

\begin{aligned}
\frac{71}{100}
&<1-\frac{t^2}2+\frac{4t^4}{24}-\frac{37t^6}{720}
\le a\le 1-\frac{t^2}2+\frac{4t^4}{24}<\frac34,\\
\frac{107}{200}
&<t-\frac{4t^3}{6}+\frac{37t^5}{120}-\frac{640t^7}{5040}
\le b.
\end{aligned}

$$
The sine bound follows by integrating a lower cosine polynomial from zero on the positive axis, then using evenness of $y\sin y$. The function $\sqrt7\,a-\sqrt{6+12a^2}$ is increasing on $[71/100,3/4]$ by differentiation. At the lower endpoint, using $\sqrt7>2645/1000$ and $\sqrt{6+12(71/100)^2}<3472/1000$, we obtain
$$

3b+\sqrt7\,a-\sqrt{6+12a^2}>1/100 .

$$
On the other hand (12) bounds the left side by $13\epsilon$, since $\sqrt7-c\le\epsilon$ and $1+2a^2<4$. In particular
$$

\frac{16w}{m}=c\le\sqrt{7-10^{-8}} .
\tag{13}
$$
The numerical slack in (13) is deliberate. Thus on sequences with $y\to0$ and $N^{3/2} y\to\infty$ the bracket of [calibration](calibration.md) holds with $\kappa$ replaced by $16\pi\rho_4(0)/\sqrt{7-10^{-8}}$. For the subsequences with $\eta$ bounded below, the Fourier law gives the exact limit one. The improved lower endpoint is at most one by applying (13) and the two lower tests, for example along $y=N^{-1}$.

The main point of (1)–(2) is that all one-site and three-site projections must satisfy linear constraints for a common vector. The strict improvement in (13) still leaves a gap to the Gaussian density. No limit at fixed $N$ or at the mean spacing is taken here.

## What the projection constraints leave undetermined

There is an obstruction to obtaining the exact Gaussian constant from these tests alone, even using all frequencies. We give an example in the limiting Hilbert space. It makes no assertion about realizability by a Hamiltonian.

Write $r_j$ for the density of $\nu^{*j}$ and $r=r_1$. Use the bounded functions

$$
P(v)=\operatorname{pv}\int\frac{r(u)}{v-u}\,du+\mathrm i\pi r(v),\qquad
Q(v)=\operatorname{pv}\int\frac{r_3(u)}{v-u}\,du+\mathrm i\pi r_3(v).
$$

They are the negatives of the conjugates of the respective upper boundary Stieltjes transforms. Rescaling (4) of [the transfer note](transfer.md) by four yields

$$
P Q=vP-1,\qquad r=|P|^2 r_3,\qquad
r\Re Q+r_3\Re P=vr.
\tag{14}
$$

Also $P*r_2=Q$ by taking the boundary limit in the convolution formula. These limits are uniform by integrability of the characteristic functions. For $H=Y_1+Y_2+Y_3$ as above, consider

$$
\mathcal Z_3=4P(H),\qquad
\mathcal Z_1=\mathbb E[\mathcal Z_3\mid Y_1]=4Q(Y_1).
$$

They satisfy the limiting versions of (1)–(2) by (14) and the equal products $r\Im Q=r_3\Im P$. We have

$$
\int r(v)\,v\Re Q(v)\,dv=\tfrac14,\qquad
\int r_3(v)\,v\Re P(v)\,dv=\tfrac34.
$$

Indeed, regularize $1/u$ as $u/(u^2+\delta^2)$ and let $S_4'$ be the sum of four independent copies of $Y_1$. By symmetry the two integrals before passage to the limit are respectively one quarter and three quarters of $\mathbb E[(S_4')^2/((S_4')^2+\delta^2)]$. The uniform boundary limit and finite first moments justify passage to the limit. In particular the real single-coordinate pairing with $Y_1$ is one. The squared norm of $\mathcal Z_3$ is $16$ by (14), and that of $\mathcal Z_1$ is $8$ since

$$
r |Q|^2 = v r \Re Q - r_3\Re(PQ)
=v r\Re Q - v r_3\Re P +r_3 .
$$

The imaginary constant projection is $c_0=4\pi r_4(0)=16\pi\rho_4(0)$ in the notation of [calibration](calibration.md).

Now put a finite measure $\lambda$ on the hyperplane $\sum_{j=1}^4 x_j=0$ by integrating $\prod_{j=1}^4 r(x_j)$ against $dx_1\,dx_2\,dx_3$ with $x_4=-x_1-x_2-x_3$. It is invariant under permutations and simultaneous sign change. There is a bounded real function $a$ with these symmetries such that

$$
\int a\,d\lambda>0,\qquad
\int a\,r(x_1)\,d\lambda<0,\qquad
\int a\,r_3(x_1)\,d\lambda<0.
$$

For example take two sets, one where all coordinates are near zero, another where all their absolute values exceed a large constant. Both have positive measure because $r$ is strictly positive. Use constants on them giving signed masses $-1$ and $+2$ respectively and zero elsewhere. Both densities are positive and continuous near zero and tend to zero at infinity, giving the desired signs for a sufficiently large cutoff.

Perturb $\mathcal Z_3$ by adding

$$
\mathrm i\epsilon\, r(H)\,a(Y_1,Y_2,Y_3,-H)
$$

and take the new conditional projection as $\mathcal Z_1$. The real constraints are unchanged. For every bounded real $h$, the changes in the imaginary pairings with $h(Y_1)$ and $h(H)$ agree because $\int a h(x_1)\,d\lambda=\int a h(-x_4)\,d\lambda$. The imaginary constant projection increases by $\epsilon\int a\,d\lambda$. Yet the derivatives at $\epsilon=0$ of the two squared norms, in the order three and one, are

$$
8\pi\int a\,r(x_1)\,d\lambda,\qquad
8\pi\int a\,r_3(x_1)\,d\lambda,
$$

both strictly negative. Thus for small positive $\epsilon$ the two norm bounds are satisfied with strict slack. If an ambient vector of norm exactly four is required, add an orthogonal direction invisible to every test. This is allowed when testing the consequences of the projection bounds alone.

Consequently the projected constraints allow $c>c_0$. Even the lower tests (3) of [calibration](calibration.md) are compatible with this value of $c$ and a ratio $m/(\pi\rho(E_0))$ strictly between $1$ and $c/c_0$, by putting $w=cm/16$. Further constraints on the actual matrices are needed for an exact limit.

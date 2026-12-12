# Two times and the conditional transfer rate

We give a rate for the [three-profile transfer theorem](forest.md), proved here by joining its fixed-order tensor bounds to [the moving-mark escape estimate](dynamic.md). The rate is uniform in the sample-selected quartic, including when it is chosen after observation of the interval.

## Result

Use the notation of [the three-profile theorem](forest.md). In original energies let $I$ have center $E$ on a fixed compact set and length $h\le1$. For each $A_*>0$, with probability at least $1-N^{-A_*}$ for large $N$, simultaneously for $h\ge C_* N^{-5/2}$ and all Hermitian quartics with $\tau A^2=1,\ \tau AH=0$,
$$
\sup_{x\in\mathbb R}
\left|\pi_{I,A}((-\infty,x])-\sum_{\sigma=0,+,-}w_\sigma\mu_\sigma((-\infty,x])\right|
\le C\left(\frac1{\log N}+\frac1{hN^{5/2}}\right).
\tag{1}
$$
Here $C_*$ is a sufficiently large constant. The energy difference in the transfer measure is $\sqrt N(\lambda_j-\lambda_i)$, with positive-block eigenvalues. In particular for any fixed $c>0$ and $cN^{-5/2}\le h\le N^{-1/2}$,
$$
\sup_A\tau_+(P_I A P_I A)
\le C_c h\left(\sqrt N h+\frac1{\log N}\right).
\tag{2}
$$
The absence of the second error term of (1) in (2) uses a positive majorant of the starting interval. Constants may depend on the compact set and the failure power.

## A short-time matrix estimate

Use the quartic coefficient space of dimension $M=\binom N4$, with its sorted Clifford products $Q_e$ as basis. A common minus sign in the identification with $\bigwedge^4 V$ does not affect a matrix of pairings. Define the matrix
$$
\mathcal R(s,u)_{ef}=\tau e^{iuH} Q_e e^{isB} Q_f e^{-isB}.
$$
Let $P$ be orthogonal projection in that space perpendicular to the coefficient vector of $H$. This $P$ is distinct from the spectral projection $P_I$. Define the real endomorphism
$$
\mathcal M(s)=f(s)^4 I+
\mathcal B\left((g_+(s)-f(s)^4)\mathcal P_+
             +(g_-(s)-f(s)^4)\mathcal P_-\right)\mathcal B^* ,
\tag{3}
$$
where $\mathcal P_\pm$ are projections to symmetric traceless and antisymmetric two-tensors, and
$$
g_\pm(s)=\frac{-f''(s)f(s)\ \pm f'(s)^2}{16}
$$
are the transforms in (1) of [the forest note](forest.md). The maps $\mathcal B$ and $P$ use the same random input as $\mathcal R$. By (6) of that note $\mathcal M$ is bounded in operator norm on the good event there. Its quadratic form on a unit vector perpendicular to $H$ differs from $\sum w_\sigma\widehat\mu_\sigma(s)$ by $O(N^{-1+\epsilon})$, uniformly in $s$.

There exist fixed $\gamma,\alpha>0$ with $\gamma<\alpha/2$ such that, for every $A_*>0$ and a sufficiently small $c>0$,
$$
\sup_{|s|\le c\log N,\ |u|\le N^\gamma}
\|P(\mathcal R(s,u)-e^{-u^2/2}\mathcal M(s))P\|_{\rm op}
\le N^{-\alpha}
\tag{4}
$$
with probability at least $1-N^{-A_*}$. We prove this using a polynomial in the reciprocal square root of the size. The argument also controls off-diagonal entries in the coefficient space as an operator, without a net of exponentially many quartics.

### Fixed Taylor order

For the proof use temporarily
$$
H'=\sqrt{24}\,N^{-2}\sum_e J_e Q_e,\quad B'=\sqrt N H',\quad
b'=\sqrt{24}\,N^{-2}\sum_e J_e e_e
$$
and $P'=I-b'b'^*$ instead of the orthogonal projection. Use $\mathcal B'$ made from $b'$ in (3). Denote the expression inside the norm in (4) with these changes by $\mathcal D(s,u)$. Its Taylor coefficient at every fixed order in $s,u$ satisfies
$$
\big\|\,\|[s^j u^l]\mathcal D\|_{\rm op}\,\big\|_{L^p}\le
C_{j,l,p,\epsilon} N^{-1/2+\epsilon}.
\tag{5}
$$
We give details of this quantitative assertion since the later polynomial divisibility uses it.

For $u=0$ the finite-order forest computation is an operator statement. The fixed number of local contractions in (4)–(7) of [that note](forest.md) have errors $O(N^{-1/2+\epsilon})$ or smaller. The projections onto quartic degree of $(4\mathcal L)^j A$ for the three kinds of initial tensor converge with that accuracy in norm to the stated return coefficients on $A_0,\mathcal B X_+,\mathcal B X_-$, respectively. This applies equally to their complexifications. Passing from the decomposition to the operator (3) uses (6) there. Inserting any fixed power $H^l$ at the left end of the trace gives the same result times the $l$-th Gaussian moment. Here are details for this last step.

For fixed $l$, the scalar $\tau H^l$ differs from that Gaussian moment by $O_p(N^{-1})$ in each fixed $L^p$. For $r\ge1$ and $4r\le4l$, one has
$$
\Pi_{4r} H^l=
\binom lr m^{\rm G}_{l-r}\Pi_{4r}H^r+O_p(N^{-1})
\tag{6}
$$
in normalized Hilbert–Schmidt norm, where $m^{\rm G}_j$ denotes the $j$-th standard Gaussian moment. To check this use the chaos proof of [the grade note](grade.md) with $H^l$ instead of the exponential. Differentiating the polynomial inserts a fixed number of quartics with intervening powers of $H$. The two-copy Hölder proof there gives the same $N$ power as its (5) for any fixed moments of these derivatives, since each intervening power has bounded normalized Schatten moments of any fixed order by Wick pairing. Use enlarged Hölder exponents on all factors, including $\mathcal S_j$, whose degree-dependent size estimate holds at all such fixed exponents. The chaos remainder after order $r$ is therefore $O_p(N^{-1})$. At order $r$ the mixed derivative inserts $r$ disjoint fixed quartets in $(l)_r$ orders and positions. In the remaining Wick pairing, failure of pairwise disjointness among the fresh quartets and the fixed ones costs $O_l(1/N)$. Otherwise the product trace against the mark is simply its Clifford sign. This gives (6) including the factor $1/r!$ from $\Pi_{4r}H^r$. For $r=0$ the same argument gives the scalar claim.

All positive-grade main terms in (6) pair against $A_1^*(4\mathcal L)^j A_2$ at cost $O(N^{-1/2+\epsilon})$ for any two unit quartics perpendicular to $H$. Indeed the proof of (9) of [the forest note](forest.md) did not require equality of the two quartics. A split $b$ costs $O(N^{-1/2+\epsilon})$, and the whole four-leaf contractions there have errors of this size or smaller. This proves the desired mixed coefficient bound. Replacing $H$ by $H'$ changes fixed-degree normalizations by $1+O(N^{-1})$, and $\|P'-P\|$ is $O_p(N^{-1})$ by the scalar variance bound on the squared radius. Fixed-order maps before applying the projections have bounded operator norm on the same events by (7) of the forest proof and trace Hölder for a fixed number of low grades. All these estimates imply (5). To pass from high probability to any fixed moment, take the failure power sufficiently large, using the crude polynomial moment bounds obtained by taking triangle inequalities on the fixed-degree polynomials in $J$.

### Interpolation in the size

For a fixed large integer $p$ use
$$
T_N(s,u)=\mathbb E\operatorname{Tr}_{M}
\left(\mathcal D(s,u)^*\mathcal D(s,u)\right)^p ,
$$
with the ordinary unnormalized trace. Adjoints at complex arguments mean continuation of their values on real arguments. For each fixed Taylor coefficient, (5) and $M=O(N^4)$ give a bound $O_{j,l,p,\epsilon}(N^{4-p+\epsilon})$ by Hölder. Each coefficient is a Laurent polynomial in $z=N^{-1/2}$, with all exponents bounded in magnitude by $C(p+j+l)$ for coefficient $s^j u^l$. Indeed the coefficient is a finite sum of Wick contractions in the fixed root labels and quartets. All normalizations in the primed convention are powers of $N^{-1/2}$ times constants, including the trace subtraction on $V\otimes V$. Summing equality patterns gives falling factorials, and normalized traces are determined by the ordered Clifford products. If sorted order matters, refine by relative order of the distinct labels, counting each total order by a binomial polynomial. The fixed-order bound thus rules out all powers below $2p-8$. In particular every such coefficient is a polynomial divisible by $z^{2p-8}$. These identities hold on all physical sizes, and one can use all sufficiently large even sizes with full trace in the interpolation.

For fixed $p$, $T_N$ is analytic in a fixed strip about the real $s$ axis and entire in $u$, with the bound
$$
|T_N(s,u)|\le C_p N^{C p}\exp(C_p |\Im u|^2).
\tag{7}
$$
Here $C$ in the power is absolute. For $\mathcal R$ use the imaginary-time commutator bound from [conditional transfer](conditional-transfer.md) on the single evolved monomial, and for $e^{iuH'}$ use normalized trace Hölder and $\mathbb E\tau e^{t H'}\le e^{t^2/2}$ by the elementary Wick bound. For (3) use the exponential moment of $\mu$. The matrix multiplications and traces can be estimated by expanding their entries, using at most a constant times $p$ sums over fixed-size tuples and fixed Gaussian moments after Hölder. This proves (7).

Map the $s$ strip to the disk with the variable $\zeta$ of [the reciprocal-size proof](form-factor.md). Let $L=\lfloor N^\sigma\rfloor$ with a sufficiently small fixed $\sigma>0$. Truncate the disk series through $L$, and in each disk coefficient truncate the $u$ series through $L$ as well. For $|u|\le L^{1/4}$ **real**, each truncated disk coefficient at any physical size $n$ has magnitude at most $C_p n^{C p}$. Indeed the full coefficient is so bounded by (7) and Cauchy on the disk, and the $u$ tail costs $C_p n^{C p}\exp(-c L\log L)$ by Cauchy on the $u$ circle of radius $\sqrt L$ for sufficiently large $L$. The total discarded tail at the chosen size $N$ is negligible compared with every prescribed inverse power for $|s|\le c\log N$, since $1-|\zeta|\ge N^{-\sigma/2}$ there if $c$ is small enough.

Each truncated disk coefficient at fixed real $u$ is still divisible by $z^{2p-8}$, of degree $O(p+L)$. Divide by this power. Its values at $z=n^{-1/2}$ are bounded by $C_p n^{C' p}$. For a polynomial of degree $d$, the Markov argument on $[0,c'/(d+1)]$ needs mesh gap at most $c'/(8(d+1)^3)$. The nodes $n^{-1/2}$ for even $n$ between a constant times $(d+1)^2$ and a constant times $(d+1)^6$ supply such a mesh including the endpoints, for $c'$ small and the upper constant large. The supremum on that interval is thus at most $C_p(d+1)^{C'' p}$, with $C''$ absolute. Restoring the power of $z$ and summing the $L+1$ coefficients gives
$$
T_N(s,u)\le C_p N^{4-p} (1+L)^{C'''p}+O_p(N^{-2p}).
$$
Fix $\sigma$ so small that the exponent is at most $4-3p/4$, and then take $0<\gamma<\sigma/4$. Markov on a polynomial mesh with sufficiently large fixed $p$ gives (4) in the primed convention, for example with $\alpha=1/8$ after taking a little slack. Mesh derivatives are polynomially bounded by the norm bounds on $J$ on the usual good event and the definitions of the maps. Return to the original normalization by a $1+O(1/N)$ rescaling of the time parameters, adjusting the limiting functions by $O((1+|s|+|u|)/N)$. The replacement of $P'$ costs $O(N^{-1+\epsilon})$ with the required failure power since the unprojected real-time operators are bounded. This proves (4).

## Averaging at the initial energy

For $N^\gamma\le|u|\le T=c_0N^{5/2}$ the entrywise bound (1) of [the moving-mark note](dynamic.md) applies with starting mark $Q_e$ and evolved mark $Q_f$. Use a smaller $\delta$ than $\gamma$ in that statement. Take the common $c_0$ no larger than the constants in [moving-mark escape](dynamic.md), [the scalar law](endpoint.md) and [the grade estimate](grade.md). Choose the logarithmic time constant small enough for the necessary high failure power. The two time variables and the two labels cost only polynomial meshes and polynomially many pairs. Hence by the bound of the operator norm by $M$ times the largest entry, for any fixed $B_*>0$ one may ensure with the required probability
$$
\sup_{|s|\le c\log N,\ N^\gamma\le|u|\le T}
\|\mathcal R(s,u)\|\le N^{-B_*}.
\tag{8}
$$

Take a nonnegative Schwartz kernel $\varphi$ with integral one, positive on $[-1,1]$ and Fourier support in $[-1,1]$. Write $\varphi_T(v)=T\varphi(Tv)$ and take a starting weight $q$ equal to $\mathbf1_I*\varphi_T$, or to $\varphi(T(\cdot-E))$ for a point $E$ in a compact set. Write $H_q=\int q$, which is $h$ or $1/T$. In either case $\widehat q$ is supported in $[-T,T]$ and bounded by $H_q$. Integrating (4) and (8) yields for some $\alpha'>0$
$$
\sup_{|s|\le c\log N}
\left|\tau q(H) A e^{isB} A e^{-isB}
-\int q(v)\rho(v)\,dv\cdot
\sum_\sigma w_\sigma\widehat\mu_\sigma(s)\right|
\le C H_q N^{-\alpha'} .
\tag{9}
$$
Indeed the short integral costs at most $C H_q N^{\gamma-\alpha}$, and $B_*$ can be chosen as large as needed. The scalar mass of the starting shell is $\tau q(H)=\int q\rho+O(H_q/N)$ by the first line of [the endpoint law](endpoint.md), its profile and the high-probability variance bound there. It is uniformly comparable with $H_q$. The trace in (9) is for the full module. The two parity blocks have the same weighted transfer measure since the antiunitary preserves the eigenvalues and the absolute values of the matrix entries of $A$. Thus the real-time transforms agree, with no reflection in the energy difference.

Consequently the normalized transfer with starting weight $q$ has characteristic function within $O(N^{-\alpha'})$ of the mixture uniformly for $|s|\le c\log N$. Normalize the weights and the measured transfer to total mass one for the smoothing inequality, changing each by $O(N^{-\alpha'}+N^{-1+\epsilon})$ by (9) at zero and (6) of [the forest note](forest.md). Use the bounded densities of (1) of that note and Esseen's inequality. At $|s|\le N^{-10}$ use a polynomial first derivative bound for the normalized transforms from $\|B\|\le N^4$ on the high-probability event. On the remaining time interval the integrated error against $1/|s|$ is $O(N^{-\alpha'}\log N)$, decreasing $\alpha'$ if necessary. This proves a uniform cumulative error $O(1/\log N)$ for either smoothed starting weight.

For a sharp window, the variation cost in removing smoothing at its two endpoints is $O(1/T)$ before division by the initial mass. This follows from the proof of (1)–(2) of [the grade note](grade.md), since the total unnormalized measure for a subset of starting energies is $\tau\mathbf1_{\rm subset}(H) A^2$, with interval bounds $C/T$ on all intervals of length $1/T$. The same holds for the scalar denominator. For $h\ge C_*N^{-5/2}$ this denominator is bounded below by a constant times $h$ by [the scalar count](tilt.md), with $C_*$ sufficiently large. Comparing the cumulative functions *after* the smoothed Esseen estimate proves (1), without multiplying the endpoint error by a logarithm.

Finally cover $I$ by $O_c(hT)$ translates of the nonnegative weight $\varphi(T(\cdot-E))$, times a fixed factor. For each translate apply the rate just proved to the difference interval $[-\sqrt N h,\sqrt N h]$. Its mixture mass is $O(\sqrt N h)$, and the error is $O(1/\log N)$. Summing the nonnegative bounds proves (2). This controls the empirical transfer from a large shell and the operator norm of the compressed covariance. It does not determine the microscopic transition probabilities.

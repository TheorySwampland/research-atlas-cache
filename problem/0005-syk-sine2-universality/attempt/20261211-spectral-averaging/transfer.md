# Analyticity and damping of the limiting transfer law

This note concerns an ordinary probability law for a scaled energy difference. It supplies a nonlattice estimate used in the [form factor argument](form-factor.md). The proof of exponential damping below uses the particular cubic convolution in this problem.

## Normalization and input

Use full normalized trace $\tau$ on the $2^{N/2}$-dimensional Clifford module. Set

$$
a_N=(1-1/N)(1-2/N)(1-3/N),\qquad
B_N=\sqrt{N a_N}\,H_N=\sqrt{24/N^3}\sum_{|A|=4}J_A Q_A .
$$

For a unitary monomial $V$ of fixed grade $p\ge1$ let

$$
\Phi_{N,p}(s)=\mathbb E\,\tau(e^{is B_N}V e^{-is B_N}V^*).
$$

This is the characteristic function of a symmetric probability measure by spectral expansion, since the monomial is Hermitian up to a scalar. The limit from the [fixed-grade calculation](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/liouvillian-limit.md) and its [first-return recursion](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/liouvillian-recursion.md) is $f(s)^p$, where $f=\widehat\mu$ with Fourier convention $\widehat\mu(s)=\int e^{isx}\mu(dx)$. It solves

$$
f'(s)=-16\int_0^s f(s-u) f(u)^3\,du,\qquad f(0)=1 .
\tag{1}
$$

The factor $\sqrt{a_N}$ tends to one. We include the moment argument to specify the input and the estimates needed when the grade is allowed to vary.

In the $2m$-th moment of $\operatorname{ad}_{B_N}$ in the unit Hilbert–Schmidt vector $V$ (normalized trace), pair the Gaussian coefficients. The commutator with a quartic monomial either vanishes or gives twice its left product, according as the intersection with the current support is even or odd. At the first use of a Wick pair the union of encountered sites has size at most $p+3m$. At most $(p+3m)N^3/6$ quartets hit it. This gives the bound

$$
0\le m_{N,p,2m}\le (2m-1)!!\, [16(p+3m)]^m.
\tag{2}
$$

In particular after dividing by $(2m)!$ the bound is at most $(24e)^m e^{p/3}$ for $m\ge1$. Thus $\sup_{|\Im s|<1/16}|\Phi_{N,p}(s)|\le C e^{p/3}$ by symmetry and exponential moments. This holds even for a repeated-index product reduced to grade at most $p$, including grade zero.

At fixed $p,m$ a first use touching two or more known sites loses a factor $N^{-1}$ by counting labels. Otherwise a fresh edge replaces an active site by three new active sites, and the resulting hypergraph is a forest with one initial root in each component. For a single root, after its first edge opens, the initial root is inactive until the second use of that edge. No new edge can join distinct components. On closing the edge, each of its three descendant components must be empty, since later internal commutators cannot take a nonempty support to empty (the final edge would intersect in four sites). No later internal commutator can start on empty support. Hence each descendant has returned to its own initial site just before closure, and its intervening operations are precisely a one-root return. After closure the original root starts afresh. Different subtrees interleave freely. Crossings are between disjoint edges, hence the Clifford sign is positive. Each fresh triple gives a factor $4\cdot24/3!=16$ including the two commutator factors. For $p$ roots one interleaves the $p$ independent returns, giving the $p$-th power of the one-root exponential generating series.

Writing $C_m$ for the leading one-root moment divided by $16^m$, $C_0=1$, this gives

$$
C_m=\sum_{j+j_1+j_2+j_3=m-1} C_j
\binom{2(j_1+j_2+j_3)}{2j_1,2j_2,2j_3} C_{j_1}C_{j_2}C_{j_3}.
$$

By (2) the limiting moments determine a probability law with an exponential moment, for example by tightness and uniform higher moments. Inserting the series into (1) gives this recursion with the alternating signs of the characteristic function. Analytic continuation in the strip (integrate on the straight segment from $0$ to $s$) proves (1) for all real $s$.

## Result

The measure $\mu$ has a bounded, strictly positive, real analytic density on the whole line. For some $a,C>0$,

$$
|f(t)|\le C e^{-a|t|}.
\tag{3}
$$

In particular for every $s_0>0$ one has $\sup_{|s|\ge s_0}|f(s)|<1$. The convolution powers $\mu^{*p}$ have the same qualitative regularity. Their conclusions are for the limiting laws, with no finite-$N$ absolute continuity assertion for the transfer measures, which can have diagonal atoms.

## From the resolvent equation to an absolutely continuous component

For $z$ in the upper half-plane put $m(z)=\int (x-z)^{-1}\mu(dx)$ and $m_3(z)=\int (x-z)^{-1}\mu^{*3}(dx)$. By the Laplace transform of (1), as in the [earlier regularity note](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/liouvillian-regularity.md),

$$
-\frac1{m(z)}=z+16m_3(z).
\tag{4}
$$

Indeed $m(z)=i\int_0^\infty e^{izt} f(t)\,dt$ and $m_3$ uses $f^3$. For fixed $\eta>0$ write $v(x)=\Im m(x+i\eta)$ and $v_3(x)=\Im m_3(x+i\eta)$. They have mass $\pi$ each, and $vv_3\le1/16$ pointwise from (4). Therefore

$$
\frac{\pi}{2}\int_{\mathbb R} e^{-2\eta|t|} f(t)^4\,dt
=\int_{\mathbb R}v v_3
\le \frac14\int_{\mathbb R}\sqrt{v v_3}\le\frac\pi4,
\tag{5}
$$

by Plancherel for the Poisson kernel. In particular $f\in L^4$ and $\mu^{*2}$ has an $L^2$ density. Also $\mu^{*3}$ has an $L^2$ density $g$. The complex functions $m_3(\cdot+i\eta)$ converge in $L^2$ as $\eta\downarrow0$ by their half-line Fourier formula, with limiting imaginary part $\pi g$. Pass to a sequence giving almost everywhere convergence. On $\{g>0\}$, of positive Lebesgue measure, (4) gives a finite strictly positive limit for $v$. Fatou's lemma against nonnegative compactly supported continuous tests and the weak convergence $v\,dx\to\pi\mu$ give a nonzero absolutely continuous component of $\mu$.

## A local bound uniform over space

By symmetry choose a nonzero bounded compactly supported even density $h\ge0$ dominated as a measure by $\mu$. The convolution $h*h$ is continuous with value $\|h\|_2^2>0$ at zero. Hence $\mu^{*2}\ge b\,\mathbf1_{[-l,l]}\,dx$ for some $b,l>0$. On every interval $I$ of length $l$, for all $x\in I$,

$$
v_3(x)=(\mu^{*2}*v)(x)\ge b \int_I v(y)\,dy .
$$

The product bound implies $\sup_I v\le(16b\int_I v)^{-1}$ and thus $\int_I v^2\le 1/(16b)$. Weak compactness in $L^2(I)$ and weak convergence on its interior show that $\mu$ has a density $\rho$ with a uniform local $L^2$ bound. Use overlapping intervals to cover the endpoints.

From (2) the masses on successive intervals of length $l$ decay exponentially in the distance from zero. Interpolating $L^1$ and $L^2$ on each interval and summing gives $\rho\in L^{3/2}(\mathbb R)$. Hausdorff–Young now gives $f\in L^3$. In particular $f^3\in L^1$ and both $m_3(x+i0)$ and $g(x)$ have continuous bounded versions. In the tails $|m(x+i\eta)|\le 2/|x|$ for $|x|>32\|f^3\|_1$ by (4).

To settle the compact part, put $S=\operatorname{supp}\mu$. At every $x\in S$ the lower bound $g(x)\ge b\int_{x-l}^{x+l}\rho(y)\,dy>0$ holds by continuity. In any neighborhood with $g>0$ equation (4) gives continuous strictly positive boundary density

$$
\rho(x)=\frac{16g(x)}{|x+16m_3(x+i0)|^2}.
$$

This follows also by uniform convergence of $m$ on compact subsets there and testing its imaginary part. Thus $S$ is open as well as nonempty and closed, so $S=\mathbb R$. We obtain a continuous $\rho>0$ and a boundary function $m(\cdot+i0)$ in $L^\infty\cap L^2$, by the tail bound. In particular $\rho$ is bounded, $f\in L^2$, and the boundary Fourier formula for $m$ holds in $L^2$.

## Exponential time decay

Write $m,m_3$ now for their boundary functions. Let $\Delta_h g(x)=g(x+h)-g(x)$. By (4),

$$
\|\Delta_h m\|_2
\le \|m\|_\infty\|m\|_2|h|+16\|m\|_\infty^2\|\Delta_h m_3\|_2 .
$$

For fixed $T$ split the Fourier norm of $\Delta_h m_3$ at time $T$. It is bounded by $C_T|h|+\sup_{t>T}|f(t)|^2\|\Delta_h m\|_2$. Since $f(t)\to0$ by the Riemann–Lebesgue lemma, take $T$ large to absorb the last term. Plancherel and Fatou's lemma give $t f(t)\in L^2$, hence $f\in L^1$ by Cauchy–Schwarz.

Finally use Volterra convolution $*$ on $[0,\infty)$. For $a>0$, $F(t)=e^{at} f(t)$ satisfies exactly

$$
F=f+f*\big(aF-16[(e^{a\,\cdot}-1)f^3]*F\big).
\tag{6}
$$

Indeed $f$ is the fundamental solution of $u'+16 f^3*u=0$ with $f(0)=1$. Differentiate $F$ and use the variation-of-constants formula, or differentiate (6) to check it. If $|F|\le2$ up to a time $R$, then on this interval

$$
\|(e^{a\,\cdot}-1)f^3\|_{L^1[0,R]}
\le (e^{aT}-1)\|f^3\|_1+2\int_T^\infty |f(t)|^2\,dt .
$$

First choose $T$ large and then $a$ small to ensure $\|f\|_1(a+16[(e^{aT}-1)\|f^3\|_1+2\int_T^\infty |f|^2])<1/4$. Equation (6) gives $|F|\le 1+2/4$ up to $R$, precluding a first hit of $2$. This proves (3) by symmetry. Fourier inversion gives the asserted real analyticity.

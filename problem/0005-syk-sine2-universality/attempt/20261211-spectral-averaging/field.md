# Time-translated Majorana conjugations on a narrow resolvent

The [spectral calibration](calibration.md) leaves an error in the limiting density at narrow polynomial widths. Here we isolate a nonnegative stationary remainder and identify the paths on which a density discrepancy requires mass. This note works at smaller negative powers than the sharp counting bound. It makes no assumption about saturation of that bound.

## Setup

Use $B=\sqrt N H_N$, $x=\sqrt N E$ and $G=(B-x-i\eta)^{-1}$. Fix $\delta>0$ and work with sequences $E\to E_0$, $\eta\to0$, $\eta\ge N^{-1/2+\delta}$. Let $\bar\tau=\sqrt N\,\tau$ for the full normalized trace $\tau$, and set

$$
\langle V,W\rangle=\mathbb E\bar\tau V^*W,\quad
m=\lim\mathbb E\bar\tau\Im G,\qquad \rho_*=\rho(E_0).
$$

We pass to subsequences to take limits. By [the two-sided bounds](lower.md), $0<m<\infty$. The density $\rho$ is standard Gaussian and $f$ is the [limiting one-site characteristic function](transfer.md).

Let $U_t=e^{it(B-x)}$, $\gamma_i(t)=U_t\gamma_i U_{-t}$. On the Hilbert space of matrices define self-adjoint contractions

$$
Y_t(V)=\frac1N\sum_i\gamma_i(t)V\gamma_i= U_t T(U_{-t}V) .
$$

In particular $Y_0=T$ is the single Majorana conjugation average. For $k\ge4$ put

$$
M_N(t_1,\ldots,t_k)=\langle G,Y_{t_1}\cdots Y_{t_k}G\rangle.
$$

## Conclusion

After extracting a common subsequence, there is a positive measure $\sigma$ on nonzero continuous real functions $y$ on $\mathbb R$, invariant under translations, such that for rational $t_j$ and $k\ge5$

$$
\lim M_N(t_1,\ldots,t_k)=
2m\int_0^\infty \prod_{j=1}^k f(t_j+u)\,du
+\int\prod_{j=1}^k y(t_j)\,d\sigma(y),\qquad k\ge5.
\tag{1}
$$

At degree four the difference of the left side and the first term defines a positive semidefinite form on homogeneous quadratic polynomials. It dominates the corresponding form from $\sigma$. This suffices for the applications below.

For $\sigma$-almost every path and all finite real lists $(a_i,t_i)$,

$$
\left|\sum_i a_i y(t_i)\right|^2
\le \sum_{i,j} a_i a_j f(t_i-t_j).
\tag{2}
$$

In particular $|y(t)|\le1$ and $\sigma$ is finite on sets $|y(t)|\ge b$ for any $b>0$. Equality $|y(t_*)|=1$ at a single time forces $y(t)=\pm f(t-t_*)$ for all $t$. The following consequences will be proved in [the return criterion](return.md). Any departure of $m$ from $\pi\rho_*$ requires positive stationary weight on such exact translates. The later [equality proof](equality.md) excludes this weight, since the total fourth-degree remainder then vanishes.

## A commutator bound on relevant matrix arguments

All estimates here are uniform over fixed compact time sets and over any fixed number of factors. For full normalized trace write $\|Z\|_p=(\mathbb E\tau |Z|^p)^{1/p}$ in this section. We claim that for fixed $p<\infty$, arbitrarily small $\epsilon>0$,

$$
\left\|\frac1N\sum_i\gamma_i(t)\gamma_i(s)- f(t-s) I\right\|_p
\le C N^{-1/2+\epsilon},
\quad
\left\|D_{t,s}\right\|_p\le C N^{-1+\epsilon},
\tag{3}
$$

where

$$
D_{t,s}=N^{-2}\sum_{i\ne j}
\{\gamma_i(t),\gamma_j(s)\}^*\{\gamma_i(t),\gamma_j(s)\}.
$$

The first estimate is [the centered matrix estimate](conditional-transfer.md) at grade one, up to conjugation or adjoint. Replacing $\sqrt{N a_N}$ by $\sqrt N$ changes the limiting function by $O(1/N)$ on compact sets. For the second estimate it suffices by conjugation to take $s=0$. Use the normalization with $a_N$ first. For an integer $p$ expand $\mathbb E\tau D^p$ at $t=0$ with $2p$ root slots $(i_1,j_1),\ldots,(i_p,j_p)$. In every nonzero term, the sites $i_l,j_l$ must be connected in the hypergraph of Wick edges. Indeed each commutator list starting from $\gamma_{i_l}$ retains odd parity and is supported in its component. Anticommuting it with a Majorana on a site outside that component gives zero. Every component contains a root, by the first-use condition in the commutator expansion. The number of components is thus at most $p$ even if roots from different pairs coincide. With $m'$ Wick pairs, there are at most $p+3m'$ distinct sites, against normalization $N^{-2p-3m'}$. The restriction $i_l\ne j_l$ is a condition on the equality pattern. Consequently the Taylor coefficients of order $2m'$ are polynomials of degree at most $2p+3m'$ in $1/N$, divisible by $(1/N)^p$.

The [imaginary-time bound for a fixed number of commutator lists](conditional-transfer.md) applies to these products, with anticommutators expanded as a finite sum. Map the resulting uniform strip to the disk. On compact real times $C_{p,A}\log N$ Taylor coefficients in the disk variable suffice for a tail $O(N^{-A})$. The [reciprocal-size polynomial estimate](form-factor.md) then gives $\mathbb E\tau D^p\le C_p N^{-p}(\log N)^{4p+1}$, proving (3).

Call a word any fixed product of the $Y_t$, allowing the empty word. For such a word $W$, $WG$ has operator norm at most $1/\eta$ and $\langle WG,WG\rangle\le C/\eta$. The commutator $[Y_t,Y_s]$ on a matrix $Z$ consists of the $i=j$ terms bounded in Hilbert norm by $(2/N)\langle Z,Z\rangle^{1/2}$ and the terms for $i\ne j$ containing the left anticommutator and a right unitary. Cauchy gives the bound $(\mathbb E\bar\tau Z^*D_{t,s} Z)^{1/2}$ on the latter sum. With $Z=WG$, Hölder and (3) give

$$
\mathbb E\bar\tau Z^*D_{t,s} Z
\le \frac C\eta\, N^{-1+\epsilon}
\left(\frac{\sqrt N}{\eta}\right)^{1/p}.
$$

Here we used the operator norm bound to interpolate the squared norm of $Z$. Thus a single adjacent exchange inside a moment costs at most $C N^{-1/2+2\epsilon}/\eta=o(1)$ for sufficiently large fixed $p$ and sufficiently small $\epsilon$. This estimate works for any fixed length, including lengths less than four.

The same argument applies to a matrix coefficient $K$ multiplying a word on the left, if $\|K\|_p\le C_p N^{-1/2+\epsilon}$ for all fixed sufficiently large $p$. In particular for $Y(a)=\sum a_iY_{t_i}$ with fixed real coefficients, row-column Cauchy gives the quadratic-form bound

$$
Y(a)^2\le L_{\mathcal D},\qquad
\mathcal D=\frac1N\sum_j\left(\sum_i a_i\gamma_j(t_i)\right)^2,
$$

where $L_{\mathcal D}$ denotes left multiplication. This follows by bounding the squared norm of the mean of $(\sum_i a_i\gamma_j(t_i)) Z\gamma_j$ by the mean of their squared norms. By (3), $\mathcal D$ differs from $(\sum a_i a_j f(t_i-t_j))I$ by an admissible error. It can therefore be replaced by this scalar in these quadratic-form bounds on finite linear combinations of words applied to $G$.

## Bounded moments and propagation of the source

Uniformly for bounded $t$, $\langle G,Y_t^4 G\rangle=\|T^2(U_{-t}G)\|_{\bar\tau,2}^2$ is bounded. Here the squared norm includes expectation and uses $\bar\tau$. At $t=0$ this is (8) of [the lower bound](lower.md) for $F=1$. The correction $(U_{-t}-I)G$ has bounded squared norm by the unit-width count in the $B$ variable, since the scalar function is bounded near zero and is $O(1/|B-x|)$ in the tails. For two sites in time,

$$
\langle Y_tY_s G,Y_tY_s G\rangle
=\langle Y_s^2 G,Y_t^2 G\rangle+o(1)
$$

by the commutator bound. Cauchy and contraction now bound all moments of degree at least four, by reserving two factors at each end.

Let $W_h=Y_{t_1+h}\cdots Y_{t_k+h}$. Since $W_h=L_{U_h}W_0 L_{U_{-h}}$ and $(B-x)G=I+i\eta G$, differentiation gives

$$
\frac d{dh}\langle G,W_hG\rangle
=i\big(\langle I,W_hG\rangle-\langle G,W_h I\rangle\big)
+2\eta\langle G,W_hG\rangle .
$$

For every fixed $p$, $W_h I$ and $W_h^* I$ differ from $\prod_j f(t_j+h)\,I$ by $O_p(N^{-1/2+\epsilon})$ in $\|\cdot\|_p$ by (3) and contraction on all these norms. Their pairings with $G$ incur $o(1)$ error. Indeed $\mathbb E\bar\tau |G|\le C\log N$ by [the upper count](short-window.md), and Hölder costs at most an additional $(\sqrt N/\eta)^{1/p}$. Thus

$$
\frac d{dh}\langle G,W_hG\rangle
=-2(\mathbb E\bar\tau\Im G)\prod_j f(t_j+h)+o(1)
\tag{4}
$$

uniformly on compact sets.

Extract limits jointly at all rational lists and all $k\ge4$. By integrating (4), the difference from the first term of (1) is translation invariant for rational translations. Denote this difference functional on monomials by $\Lambda$. It is the limit obtained by first taking the selected size subsequence, then translating all arguments by the same rational $h\to+\infty$, since $f$ decays exponentially. Consequently it is positive on squares of polynomials with monomials of degree at least two, and for every such polynomial $P$ it satisfies

$$
\Lambda\left(P^*P\left[\sum a_i a_j f(t_i-t_j)-\left(\sum a_i y(t_i)\right)^2\right]\right)\ge0 .
\tag{5}
$$

Products here are ordinary commutative ones by the preceding exchange estimate.

## Constructing the stationary measure

For rational $s$, the functional $P\mapsto\Lambda(y(s)^4 P)$ on all polynomials is positive, with multiplication by each coordinate a contraction in its associated Hilbert space by (5). Quotient by zero-norm vectors, complete, and apply the spectral theorem to the commuting bounded self-adjoint coordinate operators with the vector $1$. This gives a finite positive measure $\nu_s$ on the countable product $[-1,1]^\mathbb Q$. Equivalently one can first apply the finite-dimensional joint spectral theorem and then use consistency. Uniqueness follows from polynomial density. Equation (5) implies that (2) holds almost surely for rational lists and rational coefficients by testing with all squared polynomials and then using density. Countability extends it to all such tests at once. In particular

$$
|y(t)-y(u)|^2\le 2(1-f(t-u)).
$$

The paths extend continuously with a common Lipschitz bound, by the second moment of $\mu$. Equation (2) then holds in full. It says precisely that $y(t)$ is the inner product of $e^{it\cdot}$ with a vector of norm at most one in the real Hilbert space generated by these exponentials with scalar product $\Re\int \bar g h\,d\mu$. This follows by the bounded-linear-functional criterion and Riesz representation. It gives $y(t)\to0$ at infinity by absolute continuity of $\mu$ and Riemann–Lebesgue. Equality $|y(t_*)|=1$ forces the claimed translate by equality in Cauchy–Schwarz.

The measures satisfy $y(t)^4\nu_s=y(s)^4\nu_t$ by equality of polynomial integrals. On nonzero paths they therefore patch to a unique measure $\sigma$ whose restriction to $\{y(s)\ne0\}$ equals $y(s)^{-4}\nu_s$ there. On $\{y(s)=0\}$ outside the zero path, $\nu_s$ vanishes by the same identity and a countable union. This proves translation invariance for rational shifts. To extend to real shifts, test with bounded continuous functions depending on finitely many times and vanishing when all tested coordinates are near zero. Under small shifts these functions are dominated by a constant times a finite sum of indicators of $|y(s)|\ge b$ at fixed rational times, by the common Lipschitz bound. Such indicators have finite measure. Approximation by rational shifts and then monotone exhaustion away from the zero path prove invariance.

Finally for any finite rational linear combination $v(y)=\sum a_i y(t_i)$ one can use $v^4$ instead of $y(s)^4$ in the construction. Indeed $\Lambda(|v^2 P|^2)$ is positive and (5) gives the same contraction bounds. On nonzero paths its measure is $v^4\sigma$ by the patching identity. It may have an atom at the zero path. Thus $\Lambda(v^k)=\int v^k\,d\sigma$ for $k>4$. Polarization proves (1) in these degrees. For an arbitrary quadratic $Q$ the same construction with $|Q|^2$ gives $\Lambda(|Q|^2)\ge\int |Q|^2\,d\sigma$. No conclusion about a possible degree-four term at zero is needed.

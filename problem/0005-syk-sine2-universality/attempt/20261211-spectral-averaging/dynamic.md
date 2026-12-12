# A moving mark in the escape argument

Here we bound a marked trace whose mark itself contains a segment of the matrix dynamics. The proof uses the [single-copy momentum observable](escape.md) and high derivatives of a *scalar* trace. The extension to earlier times is needed to bring the two-frequency calculation inside a polynomial interpolation range.

## Statement

Write $U_t=e^{itB}$, $B=\sqrt N H$, in the exact normalization of the problem. Fix two Clifford monomials $P,Q$ of bounded grades, with arbitrary site labels, and let
$$
A_s=P U_s Q U_{-s}.
$$
For every $A_0>0$, $0<\delta<1/2$ there are $c>0$ and $c_0>0$ such that
$$
\sup_{|s|\le c\log N,\ N^{-1/2+\delta}\le |t|\le c_0 N^2}
\mathbb E|\tau(A_s U_t)|^2\le N^{-A_0}.
\tag{1}
$$
The upper time constant $c_0$ can be fixed independently of $A_0,\delta$. The constant on the logarithmic time can depend on the required powers. A supremum in the expectation, including all choices of labels of the prescribed grades, is possible with changed constants by a polynomial mesh. For this last statement use the time derivative bounds from $\|B\|\le\sqrt N\|J\|$, the Gaussian tail and $|\tau A_s U_t|\le1$.

## Short initial part of the propagation

Retain $Y,Y_0,Z,\Psi,g$ and the good region from [the single-copy note](escape.md). Here $g$ is the square root of Gaussian density. Use positive $t$ first. For a fixed sufficiently small $t_1>0$, at $t_1\le t\le c_0 N^2$ that proof gives
$$
\|\mathbf1_{\{Y\le b_0\}}\Psi(t)\|_{L^2(dp;\tau)}\le C e^{-c' N^{1/4}}
\tag{2}
$$
for a fixed $b_0>0$. For $N^{-1/2+\delta}\le t\le t_1$ we need
$$
\|\mathbf1_{\{Y\le b_1 t\}}\Psi(t)\|_{L^2(dp;\tau)}=O(N^{-L})
\tag{3}
$$
for every fixed $L$, with $b_1>0$ independent of $t$. We give a cutoff proof so that a large parameter multiplying the conjugation in (11) of [the single-copy note](escape.md) does not cause a loss.

For the early argument put $\beta=N^{1/2-\delta/2}$. On the good region, (4)–(8) of that note, using **fixed orders** in the nested commutator proof, give for $K=P_4(Z)$
$$
\|\operatorname{ad}_Y^m K\|\le C_m N^{-m/2}
\qquad(m\ge1).
\tag{4}
$$
Use the Leibniz rule for the four powers of $Z$. Take a smooth even function $\theta$ of compact support equal to one near zero and set $\mathcal D=\beta\operatorname{ad}_Y$. For any fixed $m\ge2$,
$$
\|(1-\theta(\mathcal D))K\|\le C_m\|\mathcal D^m K\|
\le C_m N^{-m\delta/2}.
$$
Indeed $(1-\theta(v))v^{-m}$ has integrable Fourier transform, by two integrations by parts, and $e^{ia\mathcal D}$ is isometric in operator norm. Similarly
$$
\left\|\left(\theta(\mathcal D)\frac{\sinh\mathcal D}{\mathcal D}-I\right)K\right\|
\le C\|\mathcal D^2 K\|\le C N^{-\delta}.
$$
Apply (11) of [the escape proof](escape.md) to $\theta(\mathcal D)K$ and the global $O(\beta)$ derivative bound there to its complement. For every fixed $L$ this gives
$$
-\mathrm D F_{Y-u}[K]\ \ge\
\chi(Y-u)(K-CN^{-\delta} I)\chi(Y-u)-O_L(N^{-L})I
\tag{5}
$$
on the good region, choosing $m$ large enough. Here $F,\chi$ use the new $\beta$.

Fix the desired terminal time $t\le t_1$ and use the threshold $u(r)=v_0(r-t/2)$ on $0\le r\le t$ for small fixed $v_0>0$. The early grade band argument of [the escape proof](escape.md) still applies since the Fourier cutoff for $\chi$ has error $O(\beta^{3/2} e^{-cN/\beta})$. On $Z\ge1/2$ we have $K\ge1/32$ at sufficiently large size. Therefore (5) makes the time derivative of the cutoff energy bounded above by every inverse power once $v_0$ is sufficiently small. Initially $\|Y_0\|_{2,\tau}\le C/\sqrt N$ on the good region. Boolean comparison with arbitrary fixed moments gives
$\tau\mathbf1_{|Y_0|\ge v_0 t/4}\le C_p(N^{-1/2}/t)^{2p}$. The remaining scalar tail is exponentially small in $\beta t\ge N^{\delta/2}$. This proves (3).

## Derivatives of a conjugated monomial

Let $\partial_I$ denote ordered derivatives in the Gaussian coordinates, now with $I$ an ordered list of quartets, possibly repeated. For fixed $l,p$ and every $\epsilon>0$, after choosing $c$ small enough, one has
$$
\left\|\left(\sum_{|I|=l}\|\partial_I A_s\|_{2,\tau}^2\right)^{1/2}\right\|_{L^p}
\le C N^\epsilon,\qquad |s|\le c\log N .
\tag{6}
$$
This remains true for adjoints. To prove it take $p=2m$ and first use the polynomial time normalization $B_N=\sqrt{24/N^3}\sum J_e Q_e$ of [the transfer calculation](transfer.md). Expand the $m$-fold product of traces on the left in commutator lists from the fixed starting monomial $Q$ (the fixed unitary $P$ drops out). Derivatives select distinct occurrences within a list. Each of the $lm$ free derivative labels is paired with its partner in the conjugate list via the sum over $I$. The remaining Gaussian occurrences are Wick paired. Thus at total order $2k$ there are $k$ pairs including the derivative labels, with size normalization $N^{-3k}$. A first occurrence of each pair must touch the previously reached support of its list, so there are at most $3k$ new labels. Counting by equality patterns gives a polynomial in $1/N$ of degree at most $3k$ and with **no negative powers**. The same division into equality patterns works for a product of traces. The fixed root may be chosen with the same site numbers for every size by permutation invariance.

The resulting function of $s$ continues to a fixed complex strip with a bound polynomial in $N$ and $|\Re s|$. Here adjoints are continued from the real axis. For details, the derivative of order $a$ on a real time segment of length $R$ is bounded per list by $(C R/N^{3/2})^a$ in operator norm by Duhamel. On an imaginary segment of small fixed length the derivative of the commutator series applied to $Q$ has $L^{2m}$ norm in disorder and normalized trace at most $C_{m,l}N^{-3a/2}$ per list. Indeed at order $j\ge a$ mark the $a$ positions in at most $j^a$ ways. Bound each insertion by $C/N^{3/2}$, Wick pair the other occurrences in the $2m$ lists as in [the strip argument](conditional-transfer.md), and also allow the at most $4a$ fixed extra sites at the start of the count. After taking the $2m$-th root this costs at most $N^{-3a/2} j! C_{m,l}^j$ by the same factorial estimate, so the small imaginary-time series converges. Compose real and imaginary evolution and distribute the derivatives. A real evolution derivative acts on any input with the same Duhamel bound in the indicated norm. Products of $m$ traces obey Hölder with $2m$ factors. Summing the labels contributes $M^{lm}$. This gives the bound $C_{m,l}(1+|\Re s|)^{2lm}N^{lm}$ on the strip.

In fact only a polynomial bound on the individual disk coefficients is needed. Use the strip-to-disk coordinate of [the form-factor estimate](form-factor.md). On the circle $|\zeta|=1-1/(L+2)$ the real part of time is $O(\log(L+2))$. Cauchy's estimate gives for each of the first $L+1$ disk coefficients a bound $C N^{lm}(1+\log(L+2))^{2lm}$, and the analogous bound with $L$ replaced by the index for later coefficients. Each coefficient of index at most $L$ is a polynomial of degree $O(L+1)$ in $1/N$. We use the following version of reciprocal interpolation. If a polynomial of degree $d$ is bounded by $C n^b$ at all $1/n$ for $n\ge n_0$, its supremum on $[0,c/(d+1)^2]$ is at most $C' (d+1)^{4b}$ with $c$ sufficiently small. Indeed take a mesh of reciprocal nodes from $n\asymp (d+1)^2/c$ up to $C_1(d+1)^4/c$, so the largest mesh gap including the endpoints is at most the interval length divided by $8(d+1)^2$. Markov's polynomial derivative bound absorbs the gap times the derivative. Enlarge constants for $n_0$. Using only even sizes changes the mesh constants by an absolute factor.

Take $L=\lfloor N^\sigma\rfloor$ for a sufficiently small fixed $\sigma>0$ depending on $l,m,\epsilon$. The sum of the initial disk coefficients is bounded by $C L^{4lm+1}(1+\log(L+2))^{2lm}$. For $|s|\le c\log N$ the disk radius is at most $1-N^{-\sigma/2}$ after reducing $c$, so the tail with the coefficient bound above is negligible. This proves (6), returning to the original clock by the $1+O(1/N)$ time change.

## Pairing the trace against itself

Write $f(J)=\tau(A_s U_t)$ and $b(J)=g(J) f(J)$. For each fixed $k$,
$$
\|\,|p|^k\widehat b(p)\,\|_{L^2(dp)}\le C_k N^{2k}.
\tag{7}
$$
In fact the length of the tensor of order $j$ of scalar derivatives of $\tau(D U_t)$ with a **fixed** matrix $D$ is bounded pointwise by
$$
C_j \|D\|_{\rm op}(|t|\sqrt N/N)^j.
$$
For $j\ge1$ repeat the two-copy Hölder argument of (5) of [the grade note](grade.md), using $D\otimes\overline D$ in operator norm and $j$ factors $\mathcal S_4$ in normalized Schatten $j$-norm. For $j=0$ use the trace bound. Thus even for $|t|\le c_0N^2$ this costs at most $C_j\|D\|_{\rm op} N^{3j/2}$. Each derivative list of order $l$ on $A_s$ costs in operator norm at most $(2|s|\sqrt{N/M})^l$ by Duhamel. Summing their squares and taking a square root gives at most $(2|s|\sqrt N)^l$. Distribute the derivatives in $f$ and apply the fixed-matrix bound after fixing the list on $A_s$. Finally the Hilbert length of $g^{-1}\nabla^j g$ is bounded by $C_j(1+\|J\|+\sqrt M)^j$, by differentiating the Gaussian. The coordinate Gaussian moments give (7) by Plancherel. These bounds also give deterministic polynomial growth in $N$ and $1+\|J\|$ for each coefficient of $g^{-1}\nabla^k b$.

We claim the following stronger estimate incorporating the operator $Y$:
$$
\|\,Y^k\widehat{b A_s^*}\,\|_{L^2(dp;\tau)}
\le C_{k,\epsilon} N^{-k/2+\epsilon}.
\tag{8}
$$
Here $c$ in the permissible range of $s$ can be chosen depending on $k,\epsilon$. Work by the product rule in physical variables. Each of the $k$ factors of $Y$ corresponds to a derivative accompanied by left multiplication by $Q_e/\sqrt{NM}$, up to a scalar phase. Fix which $l$ of the $k$ derivatives land on $A_s^*$, and denote their ordered list by $I$. The corresponding term after inverse Fourier transform is
$$
\sum_I P_I(J)\,\partial_I A_s^*(J),
$$
where $\widehat P_I$ is $\widehat b(p)$ times an ordered product of $l$ fixed factors $Q_e/\sqrt{NM}$ at the indicated positions and $k-l$ factors $Y_0=H(p)/\sqrt N$ at the other positions. Unitarity, Hölder and the fourth-degree Boolean bound in the fixed Schatten exponent $2k$ give
$$
\|\widehat P_I(p)\|_{2,\tau}
\le C_k|\widehat b(p)|(NM)^{-l/2}
\left(\frac{\|p\|}{\sqrt{NM}}\right)^{k-l}.
$$
Sum the squares over $M^l$ lists, apply (7) and Plancherel. With standard Gaussian measure on $J$,
$$
\left\|\left(\sum_I\|P_I/g\|_{2,\tau}^2\right)^{1/2}\right\|_{L^2}
\le C_k N^{-k/2}.
\tag{9}
$$
The same expression in $L^4$ costs at most a fixed power of $N$ by the polynomial bounds following (7) and the product rule, with $k$ fixed. Hence its $L^q$ norm for $q$ sufficiently close to two from above is at most $C_{k,\epsilon}N^{-k/2+\epsilon/3}$.

For the matrix products choose a large fixed $r$ and $r'$ with $1/r+1/r'=1/2$. Each $P_I$ has Clifford degree at most $4k$, hence its normalized Schatten $r$-norm costs at most a fixed constant times its normalized Hilbert norm by Boolean comparison (for non-Hermitian matrices expand the alternating word of factors and adjoints). On the other side
$$
\left(\sum_I\|\partial_I A_s^*\|_{r',\tau}^2\right)^{1/2}
\le \left(\sum_I\|\partial_I A_s^*\|_{2,\tau}^2\right)^{1/r'}
\left(\sum_I\|\partial_I A_s^*\|_{\rm op}^2\right)^{1/2-1/r'} .
$$
Take $r$ large enough that the deterministic second factor costs at most $N^{\epsilon/3}$, since its base is bounded by $(2|s|\sqrt N)^{2l}$. Apply (6) in the finite moment dual to (9) in the $L^2$ product. Hölder for the matrix product, Cauchy over $I$ and Hölder in $J$ now give (8).

Finally
$$
\mathbb E|f|^2=\langle\widehat{b A_s^*},\Psi(t)\rangle_{L^2(dp;\tau)} .
$$
The first vector has norm at most one. Split into the two spectral regions of $Y$ in (2) or (3). The part below threshold costs every inverse power. The complementary part by (8) costs at most
$$
C_{k,\epsilon} N^{-k/2+\epsilon}\big(\min(b_0,b_1 t)\big)^{-k}.
$$
Choose $k$ sufficiently large compared with $A_0/\delta$ and then decrease the constant in the range of $s$. This proves (1). Negative $t$ follows by adjunction and cyclicity, or the same estimates for $A_s^*$. The construction uses the derivative bounds of this particular moving mark. It does not treat arbitrary disorder-dependent unitaries.

# A matching order of magnitude in narrow bulk windows

This note proves the lower counterparts of the [polynomial upper bounds](short-window.md). It uses a deterministic test for the real part after two Majorana conjugations and a weighted same-half-plane identity. The constants need not equal the Gaussian density.

## Theorem

Fix a compact interval $K$ in the original energy variable of [the problem](source.md). For some $c_K,C_K>0$ and all large $N$,

$$
c_K D |I|\ \le\ \mathbb E\#\{j:\lambda_j\in I\}
\ \le\ C_K D |I|\qquad
(I\subseteq K,\ |I|\ge C_K N^{-5/2}).
\tag{1}
$$

For each $A>0$ there are constants $c_{A,K},C_{A,K}>0$ such that with probability at least $1-N^{-A}$, simultaneously

$$
c_{A,K}D|I|\ \le\ \#\{j:\lambda_j\in I\}
\ \le\ C_{A,K}D|I|\qquad
(I\subseteq K,\ |I|\ge C_{A,K}N^{-2}\sqrt{\log N}).
\tag{2}
$$

These are two-sided estimates up to constants. The limiting constant is identified on the wider scale of [the Fourier law](local-law.md).

## Scaled variables and a test for the real part

Use $B=\sqrt N H_N$, $x=\sqrt N E$ for $E\in K$, $G=(B-x-i\eta)^{-1}$, $L=\Im G$, $X=\Re G$ and $\bar\tau=\sqrt N\,\tau$. The notation $T$ for conjugation averaged over a single Majorana is as in [the overlap calculation](overlap.md). Write

$$
U=\bar\tau L,\qquad W=\bar\tau(T^2 L)^2,\qquad
R=\bar\tau |T^2 G|^2 .
$$

All three variables are nonnegative. We need a positive lower bound on $R$ at small $\eta$. We first establish it in expectation, and also on a high-probability event in the smaller range of regulators needed for (2).

Choose a nonnegative nonzero smooth function $\chi$ with compact support in a small positive interval on which $f$ from [the transfer law](transfer.md) is nonzero. Define the real odd Schwartz functions

$$
h(v)=\int_0^\infty\chi(s)\sin(sv)\,ds,\qquad
g(v)=\int_0^\infty\chi(s) f(s)^2\sin(sv)\,ds .
$$

Let $h_x=h(B-x)$ and use $g_x$ similarly. By [conditional transfer](conditional-transfer.md), except on a disorder event of probability at most $N^{-A_0}$, in the eigenbasis of $B$ all but a fraction $N^{-B_0}$ of the diagonal entries of $T^2h_x-g_x$ are $O(N^{-1/3})$, simultaneously for $E\in K$. Here $A_0,B_0$ are arbitrarily large fixed constants. Indeed $T^2$ differs from the distinct-pair average by $O(1/N)$ on bounded operators. The factor $\sqrt{a_N}$ in the transfer time changes $f(s)^2$ by $O(1/N)$ on the fixed support. More explicitly the time in that result is $s/\sqrt{a_N}$. All remaining entries on the diagonal are bounded absolutely by a constant.

The expected upper bound in [the overlap note](overlap.md) gives, uniformly for $N^{-2}\le\eta\le1$,

$$
\mathbb E\,\bar\tau|G|\le C\log N,\qquad
\mathbb E\,\bar\tau h_x^2\le C .
\tag{3}
$$

For the first bound sum the expected counts in dyadic annuli from $\eta$ to $N^4$ in $B$ units, with the remaining tail bounded by $\sqrt N/N^4$. For the second, sum over unit intervals. The very same bounds without expectation hold on the event of the [high-probability upper count](short-window.md) for $\eta\ge N^{-3/2}\sqrt{\log N}$. Since $\bar\tau |G|\le \sqrt N/\eta$, the transfer estimate shows that

$$
\bar\tau X T^2h_x=\bar\tau X g_x+o(1)
\tag{4}
$$

in $L^1$ for the whole range and uniformly on the stated high-probability events for the shorter range. For the exceptional fraction of eigenvectors simply use $C N^{-B_0}\sqrt N/\eta$, and use the deterministic bound on the exceptional disorder event in the expectation argument.

The functions $u_\eta(v)=v g(v)/(v^2+\eta^2)$ have uniformly bounded total variation and a common integrable envelope. Indeed $g(v)/v$ extends to a Schwartz function and the other factor is $v^2/(v^2+\eta^2)$ with variation two. Thus (1) of [the Fourier law](local-law.md), by integration by parts and the change of variable $v=\sqrt N(\lambda-E)$, yields

$$
\bar\tau Xg_x=
\int_{\mathbb R} u_\eta(v)\rho(E+v/\sqrt N)\,dv
+O(1/\log N)
=\rho(E)\int u_\eta(v)\,dv+o(1),
\tag{5}
$$

uniformly on that event and in expectation. Here $\rho$ is the standard Gaussian density. The integral equals $\pi\int_0^\infty\chi(s) f(s)^2 e^{-\eta s}\,ds$ by the Poisson Fourier formula (equivalently by Plancherel for $v/(v^2+\eta^2)$). It is bounded below for $0<\eta\le1$.

Since $T^2$ is self-adjoint, the left side of (4) equals $\bar\tau(T^2 X) h_x$. Cauchy–Schwarz and (3) now give an absolute $r_K>0$ depending on $K$ such that

$$
\mathbb E R\ge r_K\quad(N^{-2}\le\eta\le1),\qquad
R\ge r_K\quad(N^{-3/2}\sqrt{\log N}\le\eta\le1)
\tag{6}
$$

in the second case on an event of probability at least $1-N^{-A_0}$ after adjusting exponents and constants. In (3)–(6) the high-probability count constant can depend on $A_0$. In fact for the bound on $\bar\tau h_x^2$ the unit-width count from the Fourier law has a fixed absolute constant at all sufficiently large $N$.

## The same-half-plane identity

The relation $(B-z)G=I$, $z=x+i\eta$, and Gaussian integration by parts give, for real smooth nonnegative $F$ of at most polynomial growth together with its first derivatives,

$$
\mathbb E F\, \bar\tau G S_4G
= -N^{-1/2}\mathbb E F(1+z\tau G)
+\frac1{\sqrt M}\mathbb E\sum_e (\partial_e F)\tau Q_e G .
\tag{7}
$$

Here and below expressions such as $\tau G S_4G$ mean $\tau[G\,S_4(G)]$. Since $T^2$ acts on quartics by $(1-8/N)^2$, the last term is bounded in modulus by $C N^{-9/4}\mathbb E\|\nabla F\|\sqrt R$ using Bessel. We have $\bar\tau (T^2G)^2=\bar\tau G T^4 G$ and

$$
R=2W+\Re \bar\tau (T^2G)^2 .
$$

The with-replacement decomposition of $T^4$ has its $S_2$ and identity coefficients $O(1/N)$ and $O(1/N^2)$ respectively. Since $\bar\tau |G|^2=U/\eta$,

$$
\frac1N|\bar\tau G S_2G|
\le \frac{C}{N\sqrt\eta}\sqrt{UR}+
\frac C{N^2\eta}U .
$$

By Young's inequality and $N^2\eta\ge1$, the $R$ term can be absorbed. Combine (7) with (1) of [the overlap note](overlap.md) to obtain

$$
\begin{aligned}
\mathbb E F R\le{}&
C\mathbb E F U + C N^{-1/2}\mathbb E F(1+|z|\,|\tau G|)\\
&+C\,b\,\mathbb E(\sqrt U+\sqrt W)\|\nabla F\|
+C N^{-9/4}\mathbb E\sqrt R\,\|\nabla F\|,
\qquad b=N^{-7/4}/\eta .
\end{aligned}
\tag{8}
$$

For $F=1$ the second term is $O_K(N^{-1/2}\log N)$ by (3). Thus (6) proves $\mathbb E U\ge c_K>0$ throughout $N^{-2}\le\eta\le1$. Notice that the lower test used the real part, whereas the conclusion concerns the imaginary part.

## Lower tail

Fix the required power $A$. For a large constant $J_0$ to be chosen, use $F=e^{-J_0(\log N)U}$. The derivative estimate from [the fluctuation argument](fluctuation.md) gives

$$
\|\nabla F\|\le C J_0(\log N) F q\sqrt W,\qquad
q=N^{-5/4}/\eta .
$$

Take $\eta\ge K_0 N^{-3/2}\sqrt{\log N}$ for a sufficiently large constant $K_0=K_0(J_0)$. Then $J_0(\log N)b q\le J_0/K_0^2$ is small. Absorb the gradient term in the weighted bound (1) of [the overlap calculation](overlap.md) to get $\mathbb E F W\le C\mathbb E F U$. In (8) the $N^{-9/4}$ term can be absorbed into a small multiple of $\mathbb E F R$ plus $C\mathbb E F W$. The other derivative term is at most $C\mathbb E F U$.

On the event used for (6), $1+|z||\tau G|\le C_{A_0,K}\log N$ by (3). Outside it use $F\le1$ and the deterministic polynomial bound. Thus (6) and (8) yield, for any desired $A_1$ by choosing $A_0$ sufficiently large,

$$
r_K \mathbb EF\le C\mathbb E F U+o(1)\mathbb E F+O(N^{-A_1}).
$$

The coefficient $C$ can be taken absolute by the preceding absorptions. Take $d>0$ small with $Cd<r_K/4$, split at $U=d$ and note $U e^{-J_0(\log N)U}\le d e^{-J_0(\log N)d}$ for $U\ge d$ and large $N$. It follows that

$$
\Pr(U\le d/2)\le C_K N^{-J_0d/2}+O(N^{-A_1+J_0d/2}).
$$

The lower bound $r_K$ is independent of the exceptional exponent, as explained after (6). Choose $J_0$ first for the desired tail, then $A_1,A_0$ and $K_0$. This proves a lower bound with arbitrarily high probability at the selected height. All choices are uniform in $E\in K$.

## Passing to sharp intervals

In original units $U$ is the imaginary part of the normalized Stieltjes transform. For expected counts set $y=N^{-5/2}$. The contribution to $\mathbb E U$ from $|\lambda-E|>Ry$ is $O(1/R)$ by the expected upper count and dyadic summation. Take a fixed large $R$ so the inside contributes at least $c_K/2$. The kernel is at most $1/y$, so the expected mass inside $[E-Ry,E+Ry]$ is at least $c_K y/2$. Pack disjoint such intervals into longer ones (one may leave gaps of length $y$) to obtain (1).

For the probability statement take $y=K_0 N^{-2}\sqrt{\log N}$. Apply the lower tail at centers in a lattice of mesh $y$ covering $K$, enlarging $K$ by a fixed margin if needed. Choose the failure exponent to pay for the lattice. The same tail estimate outside radius $Ry$ now follows from [the uniform upper count](short-window.md). Choose $R$ depending on its constant. The inside bound and packing using a sublattice of spacing $\lceil 2R+2\rceil y$ prove (2).

The lower bound in particular ensures enough levels for the [conditional transfer theorem](conditional-transfer.md) down to the width in (2). The constants in (1) and (2) are not sharp, and the argument uses positive regulators much larger than one mean spacing.

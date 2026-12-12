# Transversality at zero outside a set of increasing codimension

This note concerns the actual positive-parity quartic space of [Atlas #5](source.md). It uses all its coefficients, including complex values in the algebraic part. The conclusion is about the dimension of an exceptional set. The order of contact with that set is a separate issue.

## Theorem

Write $n=N/2=4k+1$, $M=\binom{2n}4$, $D=2^{n-1}$. Denote by $\mathcal V\subset\mathrm{Mat}_D(\mathbb C)$ the complex span of the quartics on positive parity. For a complex matrix $H$ write $K_H=\ker H$ and $C_H=\mathbb C^D/\operatorname{im} H$. Call $H$ exceptional if the following map fails to be onto.

$$
\mathcal V\longrightarrow\operatorname{Hom}(K_H,C_H),
\qquad A\longmapsto (v\longmapsto [Av]).
\tag{1}
$$

In particular invertible matrices are regular. Use either $X=\mathcal V$ or $X=\mathcal V+\mathbb C I$ as ambient space, always with the original $\mathcal V$ in (1). The quartics and the identity are independent by trace orthogonality.

For each integer $c\ge1$ put $K_*=2^c$ and $L=2c+2K_*^2$. If

$$
n\ \ge\ (2L+1)2^{K_*},
\tag{2}
$$

the exceptional set in $X$ is a closed complex algebraic cone of codimension **greater than $c$**. In particular its codimension goes to infinity with $N$. No optimal rate is claimed.

For Hermitian $H$ this says that compression of the real quartic directions onto the full zero eigenspace gives every Hermitian matrix there, outside the stated set. Indeed the complexification of the real compressed span is the image in (1) under the orthogonal identification of the cokernel with the kernel. Allowing the scalar in the ambient space also treats $H(J)-E I$ without using a scalar as an allowed variation.

## Geometry of the exceptional set

The dual test for failure of (1) is a nonzero $B$ with

$$
HB=BH=0,\qquad \operatorname{Tr}(BA)=0\quad (A\in\mathcal V).
\tag{3}
$$

In fact such $B$ is a map $C_H\to K_H$ and the trace is the perfect pairing. Projecting the closed incidence with $[B]\in\mathbb P(\mathrm{Mat}_D)$ gives a closed set by projectivity. Scaling $H$ shows it is a cone.

Suppose an irreducible component $Z$ has codimension $\le c$. Its intersection with the diagonal space of $\sum_{i<j}x_{ij} Z_i Z_j$ (and the scalar if present) contains a component of codimension $\le c$ there, by the dimension inequality at the origin. Here $Z_i=-i\gamma_{2i-1}\gamma_{2i}$. The diagonal entries are labelled by words $s\in\{\pm1\}^n$ with $\prod_i s_i=1$, and have coefficient rows $(s_i s_j)_{i<j}$, with an additional $1$ in the scalar case. The rows are distinct since $n$ is odd.

Take a generic diagonal point $H_0$ on this intersection component. Its set $\mathcal K$ of zero words has size $1\le K\le 2^c$. Indeed the rows vanishing there vanish identically on that component, so span a space of dimension $\le c$. A space of dimension $a$ contains at most $2^a$ sign vectors by projection to $a$ independent coordinates. Let $P$ be the coordinate projection onto these $K$ words and $Q=1-P$.

In a neighborhood of $H_0$ form the Schur complement

$$
S(H)=PHP-PHQ(QHQ)^{-1}QHP
$$

acting on $P\mathbb C^D$, where the inverse acts on the complementary space. Put $F(H)=DS_H|_{\mathcal V}$. At every exceptional $H$ in this chart, $F(H)$ has rank $<K^2$. Indeed left and right invertible block elimination changes $H$ to $\operatorname{diag}(S(H),QHQ)$. On differentiating, terms coming from the eliminating factors vanish between kernel and cokernel. If $F(H)$ were onto, its induced map between the kernel and cokernel of $S(H)$ would be onto as well.

There is consequently a nonzero functional $\mu\in(\mathrm{Mat}_K)^*$ at each point of $Z$ in the chart such that the bilinear form on $\mathcal V$

$$
(A,B)\longmapsto \mu(D^2S_H[A,B])
\tag{4}
$$

has rank at most $R=c+K^2-1$. To see this, work first at smooth points of $Z$ where $F$ has its generic rank $e<K^2$. Choose a local nonzero holomorphic section $\mu$ of the left kernel along $Z$. Differentiate $\mu F=0$ in $A\in T_HZ\cap\mathcal V$. Then the resulting row of (4) lies in the row span of $F$, of dimension $e$. The remaining directions cost at most $c$. The low-rank condition persists at every point by taking limits in the projective space of $\mu$.

## Independent two-site markers

By (2) there are $2L+1$ sites on which the column $(s_i)_{s\in\mathcal K}$ is identical. Reserve disjoint pairs $(p_a,q_a)$ of these sites for $1\le a\le L$, leaving at least one extra site in the class. Each zero word has equal spins on each reserved pair. These pairs will distinguish the summands of a Hessian.

Use the following affine slice through $H_0$ with independent parameter spaces for the $T_a$.

$$
H(T)=H_0+\sum_{a=1}^L (Z_{p_a}-Z_{q_a})\,T_a .
\tag{5}
$$

Each $T_a$ is an arbitrary complex linear combination of

* $Z_j$ for $j\notin\{p_a,q_a\}$,
* quadratic Majorana products with one Majorana at each of two unreserved sites,
* quadratic Majorana products with one Majorana at each site of any other reserved pair.

All products in (5) are allowed quartics. No injectivity of the parameterization is required. The operators preserve the joint eigenspaces of all $Z_{p_b} Z_{q_b}$. On the sector with all pairs equal, $H(T)=H_0$. In particular $H(T)P=PH(T)=0$. In a sector where only pair $a$ is unequal, only the $a$th summand in (5) acts, and the two individual spins of this pair are preserved.

For each $a$ let $\mathcal B_a\subset\mathcal V$ be spanned by quartics that flip exactly one of $p_a,q_a$ and one unreserved site $f$, with the remaining two Majoranas forming a $Z$ factor at a distinct site. They take the all-equal sector into the one with just pair $a$ unequal. Thus the form (4) on these directions is block diagonal across $a$. In fact, writing $G=Q(QH(T)Q)^{-1}Q$,

$$
D^2 S_{H(T)}[A,B]=-P(AGB+BGA)P .
\tag{6}
$$

For $A,B\in\mathcal B_a$ the right hand side depends only on $T_a$. The calculation takes place on the open set where $QH(T)Q$ is invertible, which contains $T=0$.

## Separation of the matrix entries

We prove that for **every** $a$ and nonzero $\mu$ the restriction of (4) to $\mathcal B_a\times\mathcal B_a$ is not identically zero as a rational function of $T_a$. Write $(p,q)=(p_a,q_a)$. Choose two zero words $s,t$ (possibly equal) whose matrix unit from $t$ to $s$ has nonzero pairing with $\mu$. Write $t_p=t_q=\sigma$.

There exists an unreserved $f$ with $s_f=t_f=\tau$. If $s_p=t_p$, take the spare site in the same column class. Otherwise the two words differ at every reserved site. Their Hamming distance is even and $n$ is odd, so some common site remains, necessarily unreserved.

An oriented flip at a site means the complex linear combination of its two Majoranas that acts only on a prescribed incoming sign and changes that sign. In Jordan–Wigner coordinates these are the creation and annihilation operators, with nonzero amplitudes up to signs on admissible words. Products of two such flips at distinct sites are allowed complex quadratics. Products on disjoint pairs commute because moving two odd factors past two others costs sign $+1$.

Choose $A,B\in\mathcal B_a$ as follows, multiplying each indicated two-flip product by any $Z_j$ away from the flipped sites to make it quartic.

* $A$ changes $(p,f)$ from $(\sigma,\tau)$ to $(-\sigma,-\tau)$.
* $B$ changes $f$ from $-\tau$ to $\tau$. If $s_p=t_p$, it restores $p$ from $-\sigma$ to $\sigma$. Otherwise it changes $q$ from $\sigma$ to $-\sigma$.

In the order $A$ first and $B$ last, the intermediate values at $(p,q,f)$ are $(-\sigma,\sigma,-\tau)$. The remaining sites to be flipped between $t$ and $s$ are even in number. Each other reserved pair in that difference is taken together. Pair up the remaining unreserved sites arbitrarily. For every resulting pair $e$ let $U_e$ be the oriented quadratic changing its two incoming signs in $t$ to those in $s$. In the reverse order $B$ first and $A$ last the intermediate values at $(p,q,f)$, if admissible from a zero word, are $(\sigma,-\sigma,\tau)$.

Specialize

$$
T_a=\sum_{j\ne p,q} z_j Z_j+\sum_e x_e U_e .
$$

For an intermediate word $v$, its diagonal denominator at $x=0$ is

$$
d_v=(H_0)_{vv}+(v_p-v_q)\sum_{j\ne p,q}z_j v_j .
$$

Consider the coefficient of $\prod_e x_e$ in (6), expanded over the field of rational functions of $z$. The Neumann expansion inserts the $U_e$ once each in every order, with diagonal inverse factors before, between and after them. With no such pairs the coefficient is simply the constant term. Let $u$ be the word reached from $t$ by $A$. We claim that the hyperplane $d_u=0$ gives a nonzero pole in the selected entry, and no pole in any other entry.

First, in the sector where $A$ acts first, the signs of $p,q,f$ are fixed. The coefficient of $z_f$ in each $d_v$ is the same nonzero number. Thus proportional linear parts force equality of all other signs. In the reverse sector all three signs are reversed, so the coefficient of $z_f$ is again unchanged. Equality of the linear parts would then require $v=-u$, which is excluded by parity. Hence among all admissible intermediate words only $u$ can give this pole.

Next, each oriented $U_e$ changes its two signs just once. A path using every $e$ can visit $u$ only at the start, since $u$ has all the required incoming signs on those sites. The initial word must be $t$ and the final word must be $s$. The selected paths all have the same nonzero numerator, up to a common sign, since the $U_e$ commute, $v_p-v_q$ is fixed, and the two exterior amplitudes are fixed. The word $u$ occurs just once per path.

Finally these residues do not cancel. On $d_u=0$ choose the $z_j$ for $j\ne p,q,f$ so that $(u_p-u_q)z_j=-T u_j$ with $T>0$ large, and then solve for $z_f$. For any other word on a selected path the real part of $d_v-d_u$ grows like $2T$ times its positive Hamming distance from $u$, with a fixed complex additive term. Thus each remaining reciprocal product has positive real leading coefficient in $1/T$, of the same degree for all orders. This proves a nonzero residue, including the empty-product case. The same pole survives pairing with $\mu$, proving separation.

## Dimension count

The inverse image of $Z$ under (5) contains a component through $T=0$ of codimension at most $c$ in the product of the $L$ parameter spaces. This is the dimension inequality applied to the graph of (5) and the product with $Z$. We may work in the preceding invertible chart.

For fixed $[\mu]$, rank at most $R$ in (4) forces all but at most $R$ of the $L$ diagonal blocks to vanish. Indeed one nonzero evaluation per nonzero block gives a diagonal minor. The vanishing of each such block costs at least one dimension in its own parameter space by separation. Since these spaces are independent, this costs at least $L-R$ dimensions, after a finite union over choices of blocks. Allowing $[\mu]$ to vary costs at most $K^2-1$ dimensions by the fiber dimension bound. Hence the codimension is at least

$$
L-R-(K^2-1)\ \ge\ c+2 .
$$

This contradicts the preceding intersection. The theorem follows.

## What this controls

In a fixed codimension range, for large enough $n$ the local geometry at nonexceptional zeros is the ordinary rank stratification of a Hermitian matrix, by the implicit function theorem applied to $S$. More precisely, at a real zero of multiplicity $k'$ with full compression the isolated cluster can be represented in an analytic orthonormal frame by a Hermitian $k'$-by-$k'$ matrix whose derivative is that compression. The exact multiplicity stratum is smooth of real codimension $(k')^2$ there. Smooth compactly supported coefficient densities localized in such charts give bounded continuous one-point densities near zero and the usual squared Vandermonde factor for the joint eigenvalue density of the cluster.

An exceptional set of high codimension alone does not bound the integral uniformly near it. A real function $\|x\|^{2m}$ at $x=0$ in $b<2m$ variables has an isolated critical point and divergent central Poisson response. The theorem does not yet compare contact orders and codimensions for exceptional SYK zeros.

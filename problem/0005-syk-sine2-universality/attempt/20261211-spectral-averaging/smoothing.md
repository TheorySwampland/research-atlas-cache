# A simultaneous bound for all matrices supported on a spectral shell

The momentum method gives a bound on a random operator on the **entire** matrix Hilbert space. One can choose the test after seeing the Hamiltonian, including after seeing every eigenvector. The proof uses only the linear momentum observable and finite propagation. In particular it does not require the [two-resolvent identities](overlap.md) or the [exact local law](endpoint.md).

## Statement

Put $B=\sqrt N H$, let $\tau$ be the full normalized trace, and on the matrix Hilbert space $\mathfrak H$ use $\|X\|_2^2=\tau X^*X$. Define $T X=N^{-1}\sum_i\gamma_i X\gamma_i$ and let $R_A$ denote right multiplication by $A$. For a real interval $I$ use $P_I=\mathbf1_I(B)$, with length $h=|I|$ in **$B$ units**.

There are absolute $c,C>0$ such that with probability at least $1-Ce^{-cN}$, for all intervals and all matrices $X$ at once,
$$
\boxed{\qquad
\|(T^2 X)P_I\|_2^2\le C(h+1/N)\|X\|_2^2 .
\qquad}
\tag{1}
$$
Equivalently by taking adjoints of linear maps on $\mathfrak H$,
$$
\|T^2(X P_I)\|_2^2\le C(h+1/N)\|X\|_2^2.
\tag{2}
$$
Both estimates also hold with $P_I$ acting on the left, by matrix adjunction. They hold on the positive sector with its own trace and the indicated even composition $T^2$, by extension by zero. For instance, the squared Clifford coefficients of **any** nonzero $X=X P_I$, normalized by their sum, satisfy
$$
\mathbb E_{\rm grade}(1-2j/N)^4\le C(h+1/N)
\tag{3}
$$
where $j$ is the grade. Indeed $T$ acts on a monomial of grade $j$ by $(-1)^j(1-2j/N)$. In particular (3) does not require $X$ to be a function of the Hamiltonian.

There is a further dependence on the dimension for (1). For any deterministic subspace $\mathcal V\subset\mathfrak H$ of dimension $d\ge1$ and any fixed $A>0$, with probability at least $1-N^{-A}$ simultaneously over $I$ and $X\in\mathcal V$,
$$
\|(T^2 X)P_I\|_2^2\le
C_A\left(h+\frac{\log d+\log N}{N^2}\right)\|X\|_2^2 .
\tag{4}
$$
Thus, for example, for $0<\alpha<1/2$ and matrices of Clifford grades $\le l\le\alpha N$, (4) implies
$$
\tau P_I X^*X\le C_{A,\alpha}
\left(h+\frac{l\log(eN/\max(l,1))+\log N}{N^2}\right)\tau X^* X.
\tag{5}
$$
Invert $T^2$ on these grades, at cost at most $(1-2\alpha)^{-2}$ in norm, and use the binomial bound on their dimension. One may take all such integral $l$ by a union bound. The spinor trace of a typical shell in these units is of order $h/\sqrt N$ in the bulk, so (5) does not identify a density constant. Restricting the initial space in (1) restricts the **output** by orthogonal projection in (2).

## Momentum and time integration

Use the Hilbert space $\mathcal H=L^2(dJ;\mathfrak H)$ with Lebesgue measure in the coefficients. Denote the unitary Fourier transform in $J$ by $\mathcal F$. In the Fourier variable $p$ write
$$
Y(p)=L_{H(p)/\sqrt N},\qquad
\Omega_b=\{p:\ \|H(p)/\sqrt N\|_{\rm op}\le b\},\qquad
\Pi_b=\mathcal F^{-1}\mathbf1_{\Omega_b}\mathcal F .
$$
Let $U_s=e^{isB}$ and define $\mathcal U_s X=X U_s$ on $\mathcal H$. Two properties follow from the elementary calculations in [the escape note](escape.md).

* For $\Pi_b X=X$ one has $\Pi_{b+C|s|/N^2}\mathcal U_s X=\mathcal U_s X$. Indeed the maximum Euclidean propagation speed in $p$ is $O(N^{-1/2})$ by [the rank-one estimate](rank.md), and the Lipschitz constant of the defining function of $\Omega_b$ is $O(N^{-3/2})$. The energy estimate there applies to any starting function of compact Fourier support in $\Omega_b$. Approximation with support in $\Omega_{b+\epsilon}$ and then $\epsilon\downarrow0$ gives the stated assertion.
* For a smooth such input, $\Psi_s=\mathcal F\mathcal U_s X$ obeys
$$
\frac{d}{ds}\langle\Psi_s,Y\Psi_s\rangle
=\langle\mathcal U_s X,S_4\mathcal U_s X\rangle_{\mathcal H}.
\tag{6}
$$
This is the integration by parts of (10) in [the same note](escape.md) with the linear observable. The derivative of $Y$ contributes $Q_e/\sqrt{NM}$ on the left, and the velocity contributes $\sqrt{N/M}\,Q_e$ on the right. Compact support permits the unbounded linear test. The integrated identity extends by the preceding support control.

By the exact quartic polynomial $S_4=P_4(T)$ we have $S_4\ge \frac12 T^4-CN^{-2}I$ in matrix Hilbert space, by completing a square. Integrate (6) from $-L$ to $L$ and bound the two endpoint terms by the support control. For every $L>0$ and $\Pi_b X=X$ this gives
$$
\int_{-L}^L\|T^2\mathcal U_s X\|_{\mathcal H}^2\,ds
\le C(b+L/N^2)\|X\|_{\mathcal H}^2 .
\tag{7}
$$
In particular the term $L/N^2$ comes from both the growth of the momentum support and the negative part of the quartic polynomial.

## Duality on a frequency band

Choose a real Schwartz function $\varphi$ with Fourier support in $[-1,1]$ and $|\varphi|\ge1$ on $[-1,1]$. For a center $x$ and a width $h>0$ set $F=\varphi((B-x)/h)$ and
$$
K=T^2 R_{F^2} T^2 .
$$
This is a pointwise nonnegative self-adjoint operator on $\mathfrak H$. If $\Pi_b W=W$, then
$$
\langle W,K W\rangle_{\mathcal H}
=\|R_F T^2 W\|_{\mathcal H}^2
\le C(h b+N^{-2})\|W\|_{\mathcal H}^2 .
\tag{8}
$$
In fact $R_F=\int_{-1/h}^{1/h} a_s\mathcal U_s\,ds$ with $\int |a_s|^2 ds=C_\varphi h$. Hence $R_F T^2 W$ has Fourier support in $\Omega_{b'}$ with $b'=b+C/(hN^2)$, since $T^2$ is deterministic. Test it against arbitrary unit vectors $X$ in that band. The resulting estimate is Cauchy–Schwarz in $s$ using (7) for $T^2\mathcal U_{-s}X$ and $L=1/h$. This proves (8).

In particular $\|\Pi_b K\Pi_b\|_{\mathcal H\to\mathcal H}\le C(hb+N^{-2})$ by positivity. Each application of $K$ increases the support parameter by at most $C/(hN^2)$, since $F^2$ has twice the Fourier width. This reasoning and (8) also apply with $K$ replaced by $K_{\mathcal V}=P_{\mathcal V} K P_{\mathcal V}$ for any deterministic orthogonal projection $P_{\mathcal V}$ on $\mathfrak H$.

## From a band to the operator norm at a sample

Let $g^2$ be the standard Gaussian density of $J$, and put $g_0=\Pi_{b_0}g$ for a large **fixed** $b_0$ using the scalar Fourier projection. By the initial Gaussian moment estimate for $Y$ in [the propagation argument](escape.md),
$$
\|g-g_0\|_{L^2(dJ)}\le C e^{-cN}.
$$
The exponent $c$ can be made any fixed positive constant by raising $b_0$. In particular the finite measure $|g_0|^2dJ$ differs from the disorder law in total variation by at most $C e^{-cN}$.

Fix any integer $m\ge1$. All $m$ iterates of $K_{\mathcal V}$ on $g_0 w$ for fixed $w\in\mathcal V$ are in the band with parameter $b_*=b_0+C m/(hN^2)$. Hence these iterates are unchanged if each factor is compressed on both sides by $\Pi_{b_*}$. By (8),
$$
\|(K_{\mathcal V})^m g_0 w\|_{\mathcal H}
\le [C(h+m/N^2)]^m \|w\|_2 .
$$
Summing the squares over an orthonormal basis of $\mathcal V$ and using pointwise self-adjointness yields
$$
\int |g_0|^2\operatorname{Tr}_{\mathcal V}(K_{\mathcal V})^{2m}\,dJ
\le d\,[C(h+m/N^2)]^{2m}.
\tag{9}
$$
Thus with failure probability at most $d e^{-2m}+C e^{-cN}$ under the actual Gaussian law,
$$
\|K_{\mathcal V}(J)\|\le eC(h+m/N^2).
\tag{10}
$$
Here the variation estimate is used **on the exceptional event after Markov's inequality**. Replacing the input measure inside the growing moment would not give this bound.

The dimension of the full matrix space is $2^N$. Choose $m=N$ to obtain (1) for one interval, since $P_I\le F^2$ for its center and width. For (4) take $m=\lceil\log d+(A+20)\log N\rceil$. For simultaneity, work first on $\|B\|_{\rm op}\le N^3$, an event whose complement has exponentially small probability by the Gaussian norm estimate. Use dyadic lengths from $N^{-2}$ through a bounded scale and centers on the corresponding mesh in $[-2N^3,2N^3]$. There are at most $C N^6$ such intervals, and any interval meeting the spectrum with length at most one is covered by a mesh interval of length at most $C(h+N^{-2})$, allowing a fixed enlargement of the testing scale. Positivity gives the required estimates by a union bound. Larger intervals follow by contraction. This proves (1)–(5).

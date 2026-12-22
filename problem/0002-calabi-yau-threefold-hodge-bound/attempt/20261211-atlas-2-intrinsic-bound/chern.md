# A short second Chern estimate

**Status.** Direct proof, based on the multipoint idea in the [earlier jet construction](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/selector-volume-deficit.md). It avoids the adjoint surface, the canonical map and any nonvanishing or numerical abundance conjecture. The original small-ratio conclusion for a minimum polarization was recorded in that unit.

Suppose $X$ is as in [positivity.md](positivity.md), so there is no fibred smooth projective flop model. Let $L$ be **any** big nef Cartier divisor, $V=L^3$, $q=V^{1/3}$. Then

$$
0\le c_2(X)L=O(V^{3/4})\qquad(V\to\infty),
$$

with an absolute implied constant. The lower bound is Miyaoka's inequality, or the smooth Ricci-flat Chern–Weil inequality by nef approximation.

Take $N=\lfloor V^{1/4}\rfloor\ge216$. On the blowup $\pi$ of $N$ very general points with exceptional sum $E$, [Küchle, Theorem 1.1, printed p. 65](https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf#page=4), together with $\epsilon(L;1)\ge q/6$ from [positivity.md](positivity.md), shows that

$$
P=\pi^*L-tE\ \text{is nef},\qquad
t=q\,(N-1)^{2/3}/N.
$$

Indeed $t\le q N^{-1/3}\le q/6$. The theorem applies to big nef line bundles and its third entry is $\sqrt[3]{V(N-1)^2}/N$. The bound is weak, so the value $t$ itself is permitted by closedness.

Set $m=\lfloor V/(Nt^2)\rfloor+1$. Then

$$
P^2(\pi^*L-mE)=V-Nmt^2<0 .
$$

A nef square is nonnegative on effective divisors, so no nonzero section of $L$ can vanish to order at least $m$ at all the chosen points. Evaluation on these jets is injective. By Kawamata–Viehweg vanishing and Riemann–Roch,

$$
\frac V6+\frac{c_2(X)L}{12}=h^0(X,L)
\le N\binom{m+2}{3}.
$$

With $z=(V/N)^{1/3}$ we have $m\le z(1-1/N)^{-4/3}+1$, $N\asymp z\asymp V^{1/4}$. Consequently $N(m+2)^3\le V(1+O(V^{-1/4}))$. Subtraction proves the estimate. All limiting statements are uniform, since the finite-$N$ inequality and the explicit choice of $m$ are independent of $X$.

In particular every positive lower bound on $c_2(X)L/V$ gives an upper bound for $V$. This alone does not bound $V$ when the ratio tends to zero.

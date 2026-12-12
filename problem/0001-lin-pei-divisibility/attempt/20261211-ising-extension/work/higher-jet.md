# Sharpness of the cyclic moment congruence

Use the [problem](../../../problem.md) and [the cyclic moment formula](torsion-jet.md). Write $D=\dim V_n$, $C=\operatorname{CT}(E_2Z_V)$, and let $g$ have order $N$ and type $t$ modulo $N$. Write $m_j$ for the multiplicity of $\exp(2\pi i j/N)$ on $V_n$. The formula is
\[
 t C\equiv 6\sum_{j=0}^{N-1} j^2m_j\pmod N . \tag{1}
\]

**Result.** For $N=16$ the modulus in (1) cannot be replaced unconditionally by $32$. There are two actions of type zero on the same eligible VOA whose right sides differ by $16$ modulo $32$. Also a separate proposed relation determining the parity of the number of inverse pairs of charge $2\bmod4$ from $t/4$ and $D$ fails on an actual lattice VOA at $c=24$. Both examples concern refinements of (1). Neither violates Lin–Pei divisibility.

## Counting inverse pairs

For $16\mid N$, define
\[
 P=\sum_{\substack{0<j<N/2\\j\ \mathrm{odd}}}m_j,\qquad
 Q=\sum_{\substack{0<j<N/2\\j\equiv2\bmod4}}m_j.
\]
Inverse eigenvalues have the same multiplicity by the invariant bilinear form. Thus if $32\mid N$ and $4\mid t$, (1) gives the valid relation
\[
 3(P+4Q)\equiv (t/4)D\pmod8 . \tag{2}
\]
Indeed the self-opposite labels contribute zero modulo $32$ to the right side of (1), each remaining pair contributes $12j^2$, and $C\equiv D\bmod8$. Odd squares are one modulo eight, and for even $j$ only $j\equiv2\bmod4$ contributes. When $N=16$ the same argument gives only a congruence modulo four after division, losing the $Q$ term.

Both examples below use inner automorphisms. If $h$ is a semisimple current acting with integral charges, set $g=\exp(2\pi i h_0/N)$. In our examples $g$ has exact order $N$. The twisted conformal operator is $L_0\pm h_0/N+(h,h)/(2N^2)$ on the original space by [Li's shift, as described by Lam–Shimakura, §3.1](https://arxiv.org/pdf/1501.05094#page=7). The sign convention for the twist is immaterial here. Thus $t\equiv(h,h)/2\bmod N$, with $(h,h)\mathbf1=h_1h$. For a cocharacter, shifting by the whole cocharacter gives an ordinary irreducible module and hence one isomorphic to the original by holomorphicity. See also [the cocharacter argument](torus.md#范数四的余特征).

## A lattice test for the higher coefficient

The candidate implication
\[
 Q\equiv\binom{t/4}{2}D\pmod2\qquad(16\mid N,\ 4\mid t) \tag{3}
\]
is false. The right side is well defined modulo two under $t\mapsto t+N$. To see the failure, let $L$ be the Niemeier lattice with root system $A_1^{24}$ and root basis $\alpha_i$ of the root sublattice, with $(\alpha_i,\alpha_j)=2\delta_{ij}$. The glue is the extended binary Golay code. In particular a codeword $S$ gives $\frac12\sum_{i\in S}\alpha_i\in L$, and the only roots are $\pm\alpha_i$. See [Taormina–Wendland, Proposition 2.3.1, equation (2.9) and Appendix A](https://arxiv.org/pdf/1107.3834#page=11). The positive even unimodular lattice gives a strongly rational holomorphic lattice VOA $V_L$ of charge $24$. Its critical space has dimension $24+48=72$, from the Cartan space and the roots.

Choose a weight-twelve codeword $S$ and $a\notin S$. Put
\[
 h=\tfrac12\sum_{i\in S}\alpha_i+\alpha_a,\qquad N=16 .
\]
The lattice charges are integral, $(h,h)=6+2=8$, and some roots have charge one. Thus the order is sixteen and the type is four. On the critical space there are twelve pairs of charges $\pm1$, one pair of charges $\pm2$, and no other nonzero charges. This gives $P=12$, $Q=1$ and the right side of (3) is zero.

There is even a second choice with the same $N,t,D$ and with $P$ unchanged modulo four. Take a weight-eight codeword $S'$ and $a'\in S'$ and put $h'=\tfrac12\sum_{i\in S'}\alpha_i+\alpha_{a'}$. Now $(h',h')=(7+9)/2=8$. There are seven pairs of charges $\pm1$ and one of charges $\pm3$, giving $P=8$ and $Q=0$. The count of pairs with $j\equiv\pm3\bmod8$ also changes. These two actions realize the two parities of $Q$ left open by (1) at order sixteen.

One issue in trying to obtain (3) from a higher derivative at the supersingular curve is visible in the coordinate $\xi=1/x$ on a Weierstrass equation. A change $x'=u^2x+r$ sends $\xi$ to $\xi/(u^2+r\xi)$. For a local series $\sum B_i(s)\xi^i$ on the family $y^2+sxy+y=x^3$, a lifted automorphism can send $s$ to $us$ with $u=1+as+\cdots$. Comparing the coefficient of $\xi^4$ then involves $u^{-8}B_4(us)-B_4(s)$. In characteristic two its $s^4$ term can receive $a^2[s^2]B_4$ even if the first three coefficients vanish to positive order. A comparison using only the special-fiber translations omits this term.

## Two actions on the same odd-dimensional example

Take the actual charge-$24$ VOA $A$ with current algebra $A_{1,4}^{12}$ and the two successive transposition orbifolds
\[
 U=B_2(B_2(A)).
\]
The [construction and source for $A$](reduction.md#把失败传到每个充分大的目标参数) give a strongly rational holomorphic $U$ of charge $96$. In brief, $D(A)=36$ and the transposition formula $D(B_2(T))\equiv(D(T)^2+3D(T))/2\bmod12$ first gives $6\bmod12$, then an odd integer. In particular $C(U)$ is odd.

In one simple factor of $A_1$ let $H$ be the coroot, with $(H,H)=2\cdot4=8$. Its charges on $A$ are integral by finite-dimensional $\mathfrak{sl}_2$ representation theory in each grade. Some charge is odd. Otherwise $H/2$ would be a cocharacter of norm two. Shifting by $H/2$ puts the original vacuum at weight one with $H$-charge $\pm(H,H/2)=\pm4$ in a module isomorphic to $A$. That is impossible since the adjoint action of $H$ on the given current algebra has charges only $0,\pm2$.

The twelve diagonal coroot currents $h_i$ in $U$ have pairwise zero inner products for distinct indices and $(h_i,h_i)=32$. Indeed each transposition doubles the current form on the diagonal and the orbifold contains the invariant tensor subalgebra. All $h_i$ act semisimply with integer spectrum by the diagonal $\mathfrak{sl}_2$ actions in each grade. Odd charges survive each step, since for a vector $v$ of odd charge the invariant $v\otimes\mathbf1+\mathbf1\otimes v$ is nonzero and has the same charge.

There is also an integral-charge current $k$ of norm $64$ with an odd charge on $U$. If any $h_i+h_j$ for $i\ne j$ has an odd charge, take that sum. Otherwise all twelve charges have the same parity on every simultaneous weight space. Then
\[
 k=\tfrac12(h_1+\cdots+h_8)
\]
has integral charges, squared norm $8\cdot32/4=64$, and charge one on a positive root current of the first diagonal factor.

For $h=h_1$ and $h=k$ the automorphisms $\exp(2\pi i h_0/16)$ both have exact order sixteen and type zero, since the half-norms are $16$ and $32$. For either one, $j^2$ for a charge modulo sixteen agrees with the square of the actual integral charge modulo $32$. Therefore the [current trace identity](index.md#从物理迹到多项式常数项) gives
\[
 6\sum_j j^2m_j\equiv 6\operatorname{Tr}_{U_4}h_0^2
 =\frac{(h,h)}2 C(U)
 \equiv
 \begin{cases}
 16\bmod32 & h=h_1,\\
 0\bmod32 & h=k .
 \end{cases}
\]
Here the current trace identity applies to the bilinear form by polarization on the commuting currents. Thus no lift of $t$ depending only on the type, even with the underlying VOA fixed, gives an unconditional modulus $2N$ in (1). This leaves room for a lift using additional data of the action or for a stronger modulus under extra hypotheses.

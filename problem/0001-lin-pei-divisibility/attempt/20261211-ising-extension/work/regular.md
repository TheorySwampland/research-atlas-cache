# A reduction from one Ising vector to the Hamming code

Let $V$ satisfy the [problem](../../../problem.md) and write $Z_V=P(j)$. For each eligible $T$, $Z_T$ denotes its normalized character.

**Proposition.** Given $V$ as in the problem containing an Ising vector $e$ with nontrivial Miyamoto involution, there are strongly rational holomorphic VOAs $Z_m$ of charge $24mn$ for $m=4,8$ such that
\[
 \dim (Z_4)_{4n}\equiv\dim V_n\pmod2,\qquad
 \dim (Z_8)_{8n}\equiv 2\dim V_n\pmod4. \tag{7}
\]
The VOA $Z_4$ contains the code VOA of the length-four repetition code. The VOA $Z_8$ contains the extended Hamming code VOA $M_{H_8}$. This is a reduction. The desired evenness in the first auxiliary family or factor four in the second remains to be proved. The original problem at parameter $mn$ would itself require no factor two.

## Extension convention

We use the standard simple-current extension theorem for strongly rational VOAs of positive nonvacuum module weights and pointed module category. For the finite quadratic module of lowest weights modulo one, an isotropic subgroup gives a strongly rational extension, unique up to isomorphism over the base. Its module group is the orthogonal quotient, with underlying modules the orbit sums, so a self-perpendicular subgroup gives a holomorphic extension. See [Höhn–Möller, §6](https://arxiv.org/pdf/2303.17190#page=34) and [van Ekeren–Möller–Scheithauer, §4](https://arxiv.org/pdf/1507.08142). In the order-two extension by one nontrivial simple current $J$, an automorphism preserving the isomorphism class of $J$ lifts, uniquely up to the sign on $J$. Indeed, transport the module structure and rescale the intertwining isomorphism on $J$ to match the nonzero product $J\times J\to\mathbf1$. The fusion space is a line.

## The first extension

Write the Ising branching characters of $V$ as $A,B,R$ in the $0,\psi,\sigma$ order, using the notation of [the commutant argument](ising.md). In this section these letters denote normalized characters when used in products of functions. Let $\chi_0,\chi_\psi,\chi_\sigma$ be the Ising characters. Set
\[
 (f,g,h)=(\chi_0+\chi_\psi,\chi_0-\chi_\psi,\sqrt2\chi_\sigma),\quad
 (w,u,v)=(A+B,A-B,\sqrt2 R),\quad C=\chi_\sigma R.
\]
The $S$-matrix for $A,B,R$ is $S_I$ by branching. In particular $B\ne0$ since otherwise $A=\sqrt2 R$ by the second row, contradicting distinct leading exponents. The $S$ transform interchanges the second and third entries of each triple and fixes the first. The three products $fw,gu,hv$ are permuted by $S,T$ with no phases, $T$ swapping the first two. Their half-sum is $Z_V$.

Let $D_0=V^{\tau_e}$. Its four simple modules have the following characters.

| Label | Character | Weight modulo one |
| --- | --- | --- |
| $0$ | $\chi_0 A+\chi_\psi B$ | $0$ |
| $J$ | $\chi_\psi A+\chi_0 B$ | $1/2$ |
| $P$ | $C$ | $0$ |
| $P+J$ | $C$ | $0$ |

Here $P$ is the negative space of $\tau_e$ in $V$. Indeed, the $S$ transform of the twining character is $\chi_\psi A+\chi_0 B+C$, with lowest weight $1/2$. This identifies the twisted spectrum and gives type zero, using twisted modularity up to a nonzero scalar first and then [cyclic orbifold theory, Theorems 5.11–5.16](https://arxiv.org/pdf/1507.08142#page=18) with positivity to fix the normalization. The fusion group is a hyperbolic plane over $\mathbb F_2$ with the indicated quadratic form. The superalgebra $F\otimes W$, with $F$ the free fermion and $W=A\oplus B$ in space notation, has even part $D_0$ by [Yamauchi, Theorem 3.6](https://arxiv.org/pdf/math/0312164#page=13). Its odd part has precisely the character of $J$, so is that simple module by the table.

Both $P$ and $P+J$ are purely of Ising label $\sigma$. For $P+J$ use the nonzero $P\times J$ intertwiner and Ising fusion. One way to justify restriction is to use the conformal tensor subalgebra $I_0\otimes A$ of $D_0$. It is the fixed algebra of the second Miyamoto involution on $D_0$, so is strongly rational by [cyclic regularity](https://arxiv.org/abs/1603.05645). Each factor is then regular, as can be seen by tensoring a weak module with the vacuum of the other factor. The tensor-product fusion rule applies, and only $\sigma$ can occur in the image. The coefficients of the intertwiner span its irreducible target.

In the $m$-fold tensor power of this quadratic plane take the isotropic subspace
\[
 L=\{(x_iJ)_i:\ x_i\in\mathbb F_2,\ \sum_i x_i=0\}.
\]
The corresponding extension of $D_0^{\otimes m}$ is the even part $Y$ of
\[
 F^{\otimes m}\otimes W^{\otimes m}
\]
by the tensor superalgebra construction. Adjoining the class of $(P,\ldots,P)$ gives a self-perpendicular subspace, hence a holomorphic extension $X$ of $Y$. The extra $Y$-module $X/Y$ is purely spin in all $m$ Ising factors. There are $2^{m-1}$ summands in it with character $C^m$. Thus
\[
 Z_X=\frac{(fw)^m+(gu)^m+(hv)^m}{2}. \tag{8}
\]

## The group action

Let $H$ be the elementary abelian group of order $m$. Index the $F$ factors by $H^\vee$, and the $W$ factors by $H$. An element $b\in H$ changes fermion signs by $(-1)^{i(b)}$ on $F_i$, and translates the $W$ indices by $b$, using the signed tensor permutation. These actions preserve $Y$ and are faithful there already on the fermion bilinears. The natural $\mathrm{GL}(H)$ action on both index sets normalizes $H$.

The module group $L^\perp/L$ of $Y$ is a hyperbolic plane. Any automorphism can at most interchange the two nonzero isotropic labels. The resulting homomorphism $H\to C_2$ is invariant under $\mathrm{GL}(H)$, so is zero by transitivity on the nonzero elements and $\dim H\ge2$. Therefore every $b\in H$ lifts to $X$. The preimage is a central extension by the sign of $X/Y$, so lifts have order at most four. We show below that the extension splits.

The fixed subalgebra of the even $m$-fermion algebra under these signs has words satisfying $\sum_i c_i=0$ and $\sum_i c_i i=0$ in $H^\vee$. This is the repetition code for $m=4$ and the extended Hamming code $H_8$ for $m=8$.

## Twisted trace

For $b\ne0$ the trace on $Y$ is
\[
 L_b(\tau)=(fg)^{m/2} u(2\tau)^{m/2}=(g(2\tau)u(2\tau))^{m/2}. \tag{9}
\]
Each pair of $W$ factors transposed by $b$ contributes the supertrace $u(2\tau)$, also when total parity is inserted. The equal numbers of positive and negative fermion signs give the same product with either parity insertion. This accounts for the even projection. The identity $fg=g(2\tau)$ follows from the products. The trace of either lift on $X/Y$ is zero, as shown below. Thus (9) is the whole twining trace. Its $S$ transform is
\[
 M_b(\tau)=(2C(\tau/2))^{m/2}.
\]
In particular [twisted modularity](https://arxiv.org/pdf/q-alg/9703016#page=50) gives half-integral twisted weights with lowest weight at least $mn+(m/4)(1-n)>0$. An order-four lift would have a primitive fourth root as eigenvalue on a nonzero subspace of $X$. The twisted fields of those states would shift weights by an odd quarter modulo one, so would vanish identically. This contradicts faithfulness of any nonzero twisted module over a simple VOA, since the kernel is an ideal by twisted associativity. Thus all lifts square to one. The preimage is elementary abelian and we may choose any splitting. As in the calculation for $D_0$, cyclic orbifold modularity now gives the ordinary character of $X(b)$ with the stated normalization.

We verify the two trace vanishings required here. The $m$ Ising VOAs are fixed pointwise by all lifts. In an $X(b)$ summand write $\beta_i=1$ for a spin label in position $i$ and zero for the other two labels. Then
\[
 \beta_i+\beta_j=i(b)+j(b)\quad(i\ne j) \quad\text{in }\mathbb F_2. \tag{10}
\]
In fact the weight-one fermion bilinear $p_{ij}=\psi_i\psi_j$ has twisted mode indices shifted by $(i(b)+j(b))/2$. The difference of the Ising energies of output and input is $(\beta_i+\beta_j)/2$ modulo one since $\psi$ interchanges $0,\psi$ and fixes $\sigma$. The complementary energy is unchanged. To see the fusion assertion directly, project the twisted vertex operator of the Ising tensor module generated by $p_{ij}$ between fixed multiplicity vectors and covectors. Its Jacobi identity against the Ising algebra is untwisted and its derivative identity is the Ising one since the complementary translation kills $p_{ij}$. Thus these are ordinary tensor-product intertwiners with the stated fusion. Moreover the field cannot kill any nonzero input identically, by its scalar nonzero leading self-OPE and twisted associativity. This proves (10).

For independent $b,c\in H$ the spin set in (10) is one of the two affine hyperplanes $i(b)=\text{constant}$. In that set choose $i,j$ with $i(c)\ne j(c)$. The operator of $c$ on the twisted module, with any projective scalar, has trace zero on this summand in each ambient degree. Indeed the component of $o(p_{ij})$ preserving each separate Ising energy anticommutes with $c$ and is invertible. For the latter claim the field on this summand is the product of the two free fermion Ramond intertwiners and a constant operator on multiplicities by fusion multiplicity one. This last operator has nonzero scalar square by comparing the highest self-OPE pole. The component in question uses the two fermion zero modes, each of nonzero scalar square. This is the same compression as in [the common spin calculation](affine.md#推广与第二个检验). Taking instead the all-spin summand $X/Y$ and any nonzero sign pattern $c$ proves the untwisted vanishing used in (9).

## The second extension

Here is a way to obtain the orbifold extension without assuming coherence of a chosen set of phases. The fixed VOA $X^H$ is strongly rational by successive cyclic regularity. By [Dong–Ren–Xu, Theorems 3.1–3.3, 4.4 and 5.3](https://arxiv.org/pdf/1507.03306), all simple modules come from the $X(b)$, and the multiplicity spaces of their projective $H$ representations give the distinct simple modules. The twisted quantum dimensions over $X$ are one because $X$ is holomorphic. Consequently the quantum dimension over $X^H$ of a constituent equals the dimension of the associated projective representation. The positivity hypothesis holds by (9) and the unique untwisted vacuum.

All twists now square to one. By the [Ng–Schauenburg indicator formula, Theorem 7.5](https://arxiv.org/pdf/math/0601012#page=19) every simple object $k$ has
\[
 \nu_2(k)=
 \frac{\sum_{i,j}N_{ij}^k d_i d_j}{\sum_i d_i^2}=d_k,
\]
where $d_i$ is quantum dimension, and the last equality is fusion reciprocity. The indicator is zero for a non-self-dual simple and otherwise $\pm1$. Hence all simples have dimension one and are self-dual. In particular each twisted projective action can be made linear by dividing by one of its one-dimensional projective characters.

The resulting simple-current space is a nonsingular quadratic space over $\mathbb F_2$ of order $m^2$, with the $m$ untwisted constituents $H^\vee$ a maximal totally singular subspace. Each $X(b)$ contributes a coset of this subspace. Indeed acting by a character constituent of $X$ translates a twisted character by that character, and the resulting intertwiner is nonzero by simplicity and associativity. A complementary totally singular subspace exists by hyperbolic linear algebra. Extend $X^H$ along any such complement to obtain $Z_m$. This selects one integral weight constituent of $X(b)$ for each $b$, and selects the vacuum module from $X$.

For $b\ne0$, projection onto the selected constituent gives character $(M_b(\tau)+M_b(\tau+1))/m$. The $m-2$ traces from elements independent of $b$ vanish. The operator of $b$ itself is proportional to $\exp(2\pi i L_0)$ by the twisted mode rule and simplicity, and the scalar cancels in projection onto an integral-weight constituent. The untwisted projection gives $(Z_X+\sum_{b\ne0}L_b)/m$. Therefore
\[
 Z_{Z_m}=\frac1m\left(Z_X+\sum_{b\ne0}
    (L_b+M_b+M_b(\tau+1))\right). \tag{11}
\]

## The elliptic point

Take $\rho=\exp(2\pi i/3)$. The products $fw,gu,hv$ coincide there, with value $a=2P(0)/3$ since $ST$ fixes $\rho$ and cycles the products. The functions $L_b,M_b,M_b(\tau+1)$ also agree there. Indeed $L_b$ is $T$-invariant and $M_b=L_b|S$, and $-1/\rho=\rho+1$.

To compute (9) let $x=f^{24}$. We have $j=(x-16)^3/x$, from the Jacobi theta identities. The substitutions under the modular group permute the three functions $f^{24},-g^{24},-h^{24}$ in the same way as $fw,gu,hv$. The stabilizer of $x$ has index three, and the degree-three relation with $j$ makes $x$ a parameter on its modular curve. Since $fw$ has poles only at cusps, it is a Laurent polynomial $U(x)$. Its coefficients are integers by successively comparing leading powers at $x=\infty$ using $x=q^{-1/2}(1+\cdots)$ with integral coefficients. Now
\[
 U(-h^{24})=2C,\qquad -h^{24}=-2^{12}q\prod_{j\ge1}(1+q^j)^{24}.
\]
Successive comparison at this cusp gives $2^{12j+1}\mid [x^{-j}]U$ for $j\ge1$. At $\rho$ we have $f^{24}=16$, $g^{24}=-16$, so $-g(2\rho)^{24}=256$ by $g(2\tau)=fg$. Thus
\[
 a=U(16),\qquad y=g(2\rho)u(2\rho)=U(256)\equiv a\pmod{16}.
\]
Both are even integers. The negative Laurent terms at $256$ have valuations at least $4j+1$. Equations (8)–(11) give
\[
 Z_{Z_4}(\rho)=\frac{3a^4}{8}+\frac{9y^2}{4}\equiv P(0)\pmod2,
 \qquad
 Z_{Z_8}(\rho)=\frac{3a^8}{16}+\frac{21y^4}{8}
 \equiv 2P(0)\pmod4.
\]
This is (7) by the full-level constant-term identity.

## An obstruction from cyclic type

The following result applies to any $V$ of the problem, independently of the preceding construction. Write $D=\dim V_n$. For an automorphism $g$ of order $N$ its type is $t=N^2\rho_g\bmod N$, where $\rho_g$ is the lowest conformal weight of the unique $g$-twisted module. For an involution $b$ write $s(b)$ for the multiplicity of $-1$ on $V_n$.

**Theorem.** The following statements hold.

* If $N=2$ or $4$ and $t\ne0$, then $2\mid D$.
* In fact $8\mid\operatorname{Tr}_{V_n}g$ for $(N,t)=(2,1)$ and $4\mid\operatorname{Tr}_{V_n}g$ for $(N,t)=(4,2)$.
* If $N=8$ and $4\nmid t$, then $2\mid D$.
* If $N=8$ and $t=4$, then
\[
 D\equiv s(g^4)/2\pmod2. \tag{12}
\]
In particular $D$ is even in the last case if the trace of $g$ on $V_n$ is rational, for example if $g$ and $g^3$ are conjugate.

More generally, if an element has order divisible by four, odd $D$ forces its type to be divisible by four, by restricting to the subgroup of order four. The type on an order-$M$ subgroup generated by $g^{N/M}$ is the reduction modulo $M$ by [van Ekeren–Möller–Scheithauer, Proposition 5.12](https://arxiv.org/pdf/1507.08142#page=17).

### Twining law

It suffices to consider $N=2,4,8$ with $t=N/2$, since restriction to a subgroup deals with the other asserted cases. Let $\chi_{i,j}$ denote the characters of the cyclic fixed-algebra modules in [Theorem 5.13 of the same paper](https://arxiv.org/pdf/1507.08142#page=18). Here the carry term $2t\bmod N$ is zero. Put $F(i,k)=\sum_j \mathrm e(jk/N)\chi_{i,j}$ with $\mathrm e(x)=\exp(2\pi i x)$. Its $T$ transformation carries the index to $(i,k+i)$ with factor $\mathrm e(i^2/(2N))$. Its $S$ transformation carries it to $(k,-i)$ with factor $\mathrm e(-ik/N)$. These factors telescope on integer lifts since they are $\mathrm e((i'k'-ik)/(2N))$. Thus for the twining trace $Q_a=F(0,a)$ and a modular matrix $\gamma$ with bottom row $(c,d)$ we have
\[
 Q_a|_0\gamma=\mathrm e(a^2cd/(2N))\,F(ac,ad). \tag{13}
\]
All cusp expansions on the right are integral over two. Also $F(-i,-k)=F(i,k)$ by contragredience. In particular on $\Gamma_0(N)$ with $a$ odd the scalar in (13) is $(-1)^{c/N}$. The cyclic transformation law here only uses Theorem 5.13, which has no positive twisted-weight assumption.

### Parameter and cusp

Use the following successive parameters, each with leading term $q^{-1}$ at infinity.
\[
 x_2=\left(\eta(\tau)/\eta(2\tau)\right)^{24},\quad
 j=(x_2+256)^3/x_2^2,\quad
 x_2=\frac{x_4^2}{x_4+16},\qquad
 x_4=\frac{x_8^2}{x_8+4}. \tag{14}
\]
For clarity, the first parameter is $h^{-24}$ times $2^{12}$, giving the relation with $j$ by the same Jacobi identity used above. Its stabilizer is $\Gamma_0(2)$ and the degree-three relation makes it a parameter. The kernels of the successive characters $(-1)^{c/N}$ are $\Gamma_0(2N)$. For $N=2$ the double cover is branched at cusp zero and the elliptic point $x_2=-64$, since the infinity cusp is unramified and
\[
 j-1728=(x_2-512)^2(x_2+64)/x_2^2 .
\]
For $N=4$ it is branched at cusps zero and $1/2$, with values $x_4=0,-16$. Indeed the width at a cusp of denominator $c$ is $N/\gcd(c^2,N)$, and $\Gamma_0(4)$ has no elliptic point. These double covers of the line give the last two formulas of (14), by choosing the root with a pole at infinity. Their expansions at infinity are integral since
\[
 x_4=\tfrac12 x_2(1+\sqrt{1+64/x_2}),\qquad
 x_8=\tfrac12 x_4(1+\sqrt{1+16/x_4}).
\]
All parameters reduce to $j$ in the expansion at infinity modulo two.

For a finite cusp denote its parameter value by $p$. The following table records $k$ such that in the ordinary cusp Fourier coordinate the function $(x_N-p)/2^k$ has integral expansion with unit linear term. We may adjoin roots of unity. The valuation is normalized by $\nu(2)=1$.

| $N$ | Cusp | $p$ | $k$ |
| --- | --- | ---: | ---: |
| 2 | $0$ | $0$ | 12 |
| 4 | $0$ | $0$ | 8 |
| 4 | $1/2$ | $-16$ | 8 |
| 8 | $0$ | $0$ | 5 |
| 8 | $1/2$ | $-8$ | 5 |
| 8 | $1/4$ | $-4$ | 4 |

At $S$ we have $x_2|S=2^{12}r$ with $r=q^{1/2}\prod_{j\ge1}(1+q^{j/2})^{24}$. The next two normalized parameters have expansions
\[
 w=x_4|S/256=8r\pm\sqrt{r(1+64r)},\qquad
 x_8|S/32=4w\pm\sqrt{w(1+16w)}.
\]
Even a square root of $w$ is integral in the finer cusp coordinate since $w$ is $\pm\sqrt r$ times a series in $1+8\mathcal O[[q^{1/4}]]$. For $1/2$ use $\gamma\tau=1/2-1/(4\tau+2)$ with bottom row $(2,1)$. Translation by $1/2$ normalizes $\Gamma_0(4)$ and sends $x_4$ to $-x_4-16$ by its expansion. Thus $(x_4| \gamma+16)/256$ has the same square-root integrality up to a sign and a change of Fourier coordinate. The equation
\[
 (x_8+8)^2=(x_4+16)(x_8+4)
\]
then gives the indicated normalization at $1/2$, by solving the quadratic there. At $1/4$ the matrix with rows $(1,0),(4,1)$ acts by the deck involution $x_8\mapsto-4x_8/(x_8+4)$, proving the last row. These are all the finite cusps by the two double covers.

### The cases of order two and four

For $N=2,4$ set $x=x_N$ and $a=64,16$ respectively. By (13), $Q_1$ is multiplied by $(-1)^{c/N}$ on $\Gamma_0(N)$ since $d\equiv\pm1\bmod N$. The function $\sqrt{1+a/x}$ has that same character by (14), taking the root $1$ at infinity. Hence
\[
 Q_1=\sqrt{1+a/x}\,R(x)
\]
with $R$ rational and poles only at the cusps. At the elliptic branch point for $N=2$ the anti-invariance forces a zero in the numerator, so there is no extra pole.

Write $R=A(x)+\sum_p\sum_{j\ge1}b_{p,j}(x-p)^{-j}$, where $p$ ranges over finite cusp values and $A$ is a polynomial. At $p=0$ the root has valuation $-3$ for $N=2$ and $-2$ for $N=4$ after removing its cusp power and an invertible integral series. At $p=-16$ for $N=4$ the valuation is $2$. These statements follow by taking the local parameter $z=(x-p)/2^k$ in the table. Changes between $z$ and the Fourier coordinate are integral in both directions, and the remaining binomial factors are square roots of $1+4z$ or of series of the same form with higher powers of two. For the half powers of the local coordinate, the table proof also gives integrality of the square root of its unit factor. In the order-eight rows, $z$ at $0,1/2$ is a constant unit times $r^{1/4}$ times a series congruent to $1$ modulo $4$, with $r$ evaluated in the corresponding coordinate. The square root of $r^{1/4}$ exists integrally after extracting its leading cusp power since $8\mid24$.

By integrality of (13) the principal coefficients satisfy
\[
 \nu(b_{0,j})\ge
 \begin{cases}
 12j+3&N=2,\\
 8j+2&N=4,
 \end{cases}
 \qquad
 \nu(b_{-16,j})\ge 8j-2\quad(N=4).
\]
The constant in the Laurent expansion of $R$ at zero has valuation at least $3$ or $2$ respectively. The pole terms from $-16$ contribute to this constant with valuation at least $4j-2\ge2$. Thus $A(0)$ vanishes modulo $8$ for $N=2$ and modulo $4$ for $N=4$. The polynomial has integral coefficients by comparison at infinity. For the indicated moduli the root reduces to one there, every principal fraction reduces to zero, and $x\equiv j$ by (14). Thus $Q_1\equiv A(j)$, so $\operatorname{Tr}_{V_n}g$ vanishes to the asserted modulus by the constant-term identity. This integer trace is congruent to $D$ modulo two by pairing inverse eigenvalues.

### The case of order eight

Set $x=x_8$ and
\[
 B=\frac{Q_1+Q_3}{2},\qquad C=\frac{Q_1-Q_3}{2\sqrt2}.
\]
These have rational integral coefficients at infinity by pairing inverse eigenvalues. The first character of transformation on $\Gamma_0(8)$ is $(-1)^{c/8}$, and the second has the extra sign $(2/d)$, positive on $d\equiv\pm1\bmod8$ and negative on $d\equiv\pm3\bmod8$. For the cusp generators $\gamma T^w\gamma^{-1}$ with $w$ the width the bottom row is $(-c^2w,1+acw)$ if the first column of $\gamma$ is $(a,c)^t$. At $0,1/2,1/4,\infty$ these rows are $(-8,1),(-8,5),(-16,5),(0,1)$. Thus the first character branches at $0,1/2$, the second at $0,1/4$. The curve is a line with no elliptic points, so the branch values determine the characters. It follows that
\[
 B=\sqrt{(x+8)/x}\,R(x),\qquad
 C=\sqrt{(x+4)/x}\,S(x),
\]
with rational functions having poles only at the cusps and both roots normalized at infinity.

At the cusps with bottom rows $(2,1)$ and $(4,1)$, $B$ and $\sqrt2 C$ have integral coefficients. Indeed the phases for $a=1,3$ in (13) have ratio $\mathrm e(8c/16)=1$, and $F(3c,3)=F(c,5)$ by contragredience since $-3c\equiv c\bmod8$. The half-sum and half-difference just retain even and odd labels $j$ in $F(c,1)$. At cusp zero the valuations of $B,C$ are bounded below by $-1,-3/2$ from the definitions.

Using the table, the valuations of the two root factors at $p=0,-8,-4$ after removing cusp powers are respectively
\[
 (-1,1,0),\qquad(-3/2,-1/2,1).
\]
The unit series and their inverses are integral as above. Thus for the two partial-fraction expansions the valuations of the coefficients of $(x-p)^{-j}$ are bounded below as follows.

| $p$ | $R$ | $S$ |
| ---: | ---: | ---: |
| $0$ | $5j$ | $5j$ |
| $-8$ | $5j-1$ | $5j$ |
| $-4$ | $4j$ | $4j-3/2$ |

In particular all poles away from zero contribute terms of positive valuation to the constant at zero. At cusp zero both $R$ and $S$ have integral Laurent expansions in $z=x/32$. Now $Q_1=B+\sqrt2 C$ is integral after the $S$ transformation. Multiplying the formula by $2\sqrt{z}$ gives, up to root signs,
\[
 \sqrt{1+4z}\,R(32z)\ \pm\ \sqrt{1+8z}\,S(32z)\equiv0
\]
in the residue field. Both binomial factors reduce to one. The constants of the two polynomial parts therefore agree modulo two.

At infinity those polynomial parts reduce to $B$ and $C$ with $x$ reduced to $j$. The constant of the first polynomial is congruent to $P(0)$, since $B\equiv Z_V\bmod2$ by the same eigenvalue pairing. The constant of the second is congruent to the constant Fourier coefficient of $C$ by the constant-term identity. Each pair of primitive eighth roots contributes $1$ or $-1$ to that coefficient, and all other eigenvalues contribute zero. This gives precisely (12). The inverse pairing used throughout follows from the nondegenerate invariant form on each homogeneous part of $V$.

### A parallel result at three

If $g$ has order three and type $t=1$ or $2$, then
\[
 3^{3-t}\mid\operatorname{CT}(E_2 Q),\qquad 3\mid\operatorname{Tr}_{V_n}g,\qquad 3\mid D.
\]
Indeed $Q=\operatorname{Tr}_V gq^{L_0-n}$ is scalar with a character on $\Gamma_0(3)$ by twisted modularity and inverse pairing. Its $S$ transform is the ordinary twisted character by the cyclic $S$-matrix. Thus $Q|ST^3S^{-1}=\mathrm e(3\rho_g)Q=\mathrm e(t/3)Q$, with cusp zero of width three. At infinity the monodromy is trivial.

Put $x=(\eta(\tau)/\eta(3\tau))^{12}$. This is the parameter on $X_0(3)$ with
\[
 j=(x+27)(x+243)^3/x^3,
\]
as in [Jones–McMurdy, the parameter for $X_0(3)$](https://nyjm.albany.edu/j/2022/28-9p.pdf#page=33). The only elliptic point has order three and $x=-27$, by the ramification of this map. Set $r=3-t$. The function $(1+27/x)^{r/3}$, normalized at infinity, has trivial monodromy there. After applying $S$ its leading power is $q^{-r/9}$, so translation by three gives $\mathrm e(-r/3)=\mathrm e(t/3)$. The characters agree on the two cusp loops and therefore also on the remaining elliptic loop. It follows that
\[
 Q=(1+27/x)^{r/3}R(x)
\]
with $R$ a Laurent polynomial. At the elliptic point the root already has the least nonnegative local order compatible with its character, so no extra pole is possible. At zero we have $x|S=3^6 z$, where $z=q^{1/3}\prod_{j\ge1}(1+q^{j/3}+q^{2j/3})^{12}$. In this coordinate the root factor is $3^{-r}z^{-r/3}(1+27z)^{r/3}$ up to a root of unity. The binomial unit and inverse are integral over three, as is the cube root of the unit in $z$. Hence the constant of $R$ is divisible by $3^r$ and its coefficient of $x^{-j}$ by $3^{6j+r}$ for $j>0$. At infinity the root is $1\bmod9$ and $x\equiv j\bmod9$. Comparing the expansion there gives integral polynomial coefficients. Thus $Q$ is congruent modulo $3^r$ to a polynomial in $j$ with zero constant. By the [weighted constant-term calculation](index.md#从物理迹到多项式常数项), $\operatorname{CT}(E_2j^k)\equiv0\bmod720$ for $k>0$, giving the stated divisibility of $\operatorname{CT}(E_2 Q)$. This step needs the weight $E_2$ for modulus nine, since $\operatorname{CT}j=744$ is divisible by three only once. Finally $E_2\equiv1\bmod3$ and $Q\equiv Z_V\bmod3$ since inverse pairs of primitive cube roots have sum $-1$.

### The case of order nine

Suppose $g$ has order nine. When $3\nmid t$, its cube already gives $3\mid D$. For $t=3u$ with $u=1,2$, let $m$ be the number of inverse pairs of primitive ninth-root eigenvalues of $g$ on $V_n$, counted with multiplicity. Then
\[
 \boxed{D\equiv u m\bmod3.} \tag{15}
\]
In particular rational trace at $g$ implies $3\mid D$ in these two types as well. Indeed the three distinct sums of inverse pairs of primitive ninth roots have sum zero and span a two-dimensional space over $\mathbb Q$ of field trace zero. The first two are independent since the first has degree three and the second is its square minus two. Rationality of the trace therefore forces equal multiplicities.

Use the same cyclic module labels, now with $N=9$, and extend them to integer indices by $\chi_{i+N,j}=\chi_{i,j+2t}$ and $\chi_{i,j+N}=\chi_{i,j}$. Define
\[
 L(i,k)=\mathrm e(tik/N^2)\sum_{j\bmod N}\mathrm e(jk/N)\chi_{i,j}.
\]
The cyclic modular matrices give $L(i,k)|T=L(i,k+i)$ and $L(i,k)|S=L(k,-i)$. For the first index the change $i\mapsto i+N$ gives the factor $\mathrm e(-tk/N)$, while $k\mapsto k+N$ gives $\mathrm e(ti/N)$. Thus $Q_a=L(0,a)$ satisfies $Q_a|\gamma=L(ac,ad)$ on integer lifts. For $9\mid c$ and $a$ prime to three this is
\[
 Q_a|\gamma=\mathrm e(-ucd/27)\,Q_{ad}.
\]
In fact the factor before simplifying is $\mathrm e(-t a^2cd/81)$ and $a^2\equiv1\bmod3$.

Put $\xi=\mathrm e(1/3)$ and take the three projections
\[
 B_\ell=\tfrac13\sum_{r=0}^2\xi^{-\ell r}Q_{1+3r}
       =\sum_{j\equiv\ell\bmod3}\mathrm e(j/9)\chi_{0,j}
       \quad (\ell=0,1,2).
\]
These have integral expansions at infinity over three. For $d\equiv\pm(1+3s)\bmod9$ their characters on $\Gamma_0(9)$ are $\mathrm e(-ucd/27)\xi^{\ell s}$. At the finite cusps $0,1/3,2/3$ the parabolic bottom rows are $(-9,1),(-9,4),(-9,7)$, giving $\xi^u,\xi^{u+\ell},\xi^{u-\ell}$. The expansions at the last two cusps are integral too. Choose cusp matrices with bottom rows $(3,d)$ where $d=1,2$ respectively. In $L(3+9r,d+3dr)$ reducing the first index contributes $\mathrm e(-urd/3)$, which cancels the change $\mathrm e(urd/3)$ of the prefactor in $L(3,d+3dr)$. Thus the average selects $dj\equiv\ell\bmod3$. At cusp zero we use only the bound $-1$ on the valuations of $B_\ell|S$.

Use the parameter
\[
 x=(\eta(\tau)/\eta(9\tau))^3,\qquad
 x_3=(\eta(\tau)/\eta(3\tau))^{12}
     =\frac{x^3}{x^2+9x+27}.
\]
These are [Maier's formulas, Appendix, $N=3$](https://arxiv.org/pdf/math/0501425#page=23) after replacing his parameters by $27/x$ and $729/x_3$. Write $p_1,p_2$ for the values at $1/3,2/3$, the two roots of $x^2+9x+27$. Both roots and their difference have valuation $3/2$. This curve is a line, with no elliptic points since the elliptic point of $X_0(3)$ has a triple preimage by $x_3+27=(x+9)^3/(x^2+9x+27)$. Taking $a=[u+\ell]_3$, $b=[u-\ell]_3$ in $\{0,1,2\}$ gives
\[
 B_\ell=(1-p_1/x)^{a/3}(1-p_2/x)^{b/3}R_\ell(x).
\]
The roots are normalized at infinity. The cusp characters agree, so $R_\ell$ is rational with poles only at $0,p_1,p_2,\infty$.

Here are details of the valuation comparison. A series $(1+\lambda z)^{\pm1/3}$ and its inverse have integral coefficients and reduce to $1$ in the residue field if $\nu_3(\lambda)\ge3/2$. This follows from $\nu_3(j!)<j/2$ for $j>0$. At cusp zero $x|S=27z$ where $z=q^{1/9}$ times an integral unit which is a cube, by the eta products. At a nonzero finite cusp take $z=(x-p_i)/27$. This again is an integral parameter with unit linear coefficient and integral cube root after extracting the leading power. Indeed
\[
 x_3^{-1}=\frac{27z(p_i-p_{3-i}+27z)}{(p_i+27z)^3}
\]
has unit linear coefficient in $z$ and its expansion at that cusp is the expansion of $x_3^{-1}$ at infinity, a cube after removing $q$. The remaining binomial units have the preceding valuation bound. All these coordinate changes are invertible over a valuation ring after adjoining the necessary constants.

The root product has valuation $-(a+b)/2$ at $0$, $a/2$ at $p_1$ and $b/2$ at $p_2$, after extracting the local powers. For a principal coefficient of order $j>0$ of $R_\ell$ the respective lower bounds are therefore
\[
 3j-1+(a+b)/2,\qquad 3j-a/2,\qquad 3j-b/2 .
\]
All are positive, and the poles at $p_i$ contribute to the constant at zero with positive valuation as well. At infinity the polynomial part reduces to $\bar B_\ell$ with $x$ replaced by $j(\tau)$ by the parameter formulas. Its constant is the reduction of $\operatorname{CT} B_\ell$ by the full-level constant-term identity. For $\ell=0$ this is $D-2m$ modulo three. For $\ell=1,2$ it is $m$ since each primitive pair contributes one exponent of each nonzero residue.

For $u=2$ and $\ell=0$ we have $a+b=4$, so $R_0(27z)$ has valuation at least one. Its constant vanishes in the residue field, giving $D-2m\equiv0$. For $u=1$ each $a+b=2$, so $R_\ell(27z)$ is integral. The reductions of $3B_\ell|S$ coincide for all $\ell$ since $\xi$ reduces to one and every $Q_a|S$ is integral. After extracting $z^{-2/3}$ the root products multiplied by three reduce to the cube roots of $p_1^a p_2^b/27$. For $\ell=0$ this is $1$, and for the other two indices it is $-1$ since $p_i^2/27=-1-p_i/3$. Consequently $\overline{R_0(27z)}=-\overline{R_1(27z)}$. Comparing constants gives $D-2m\equiv-m$, completing (15).

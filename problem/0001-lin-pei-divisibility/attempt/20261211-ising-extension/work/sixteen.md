# A single $V_{\sqrt2 D_{16}^+}^{+}$ subalgebra

**Theorem.** Let $V$ satisfy the [problem](../../../problem.md), put $D=\dim V_n$, and suppose $V$ contains
\[
 U=V_M^+,\qquad M=\sqrt2 D_{16}^+,
\]
by a vacuum-preserving vertex-algebra embedding with $\omega_U\in V_2$. Then
\[
 \boxed{12\mid D.}
\]
No hypothesis on the commutant or on extension of automorphisms of $U$ is needed.

As in [the eight-dimensional argument](eight.md), a quadratic form on the whole fusion group will be important. The norm-four vectors of $M$ yield only 480 Ising vectors of the standard lattice type. We obtain information on **all** nonsingular labels from the principal parts of the complementary characters at level two. A cubic over $\mathbb F_2$ then controls the two missing directions.

## Label space

By [Lam–Shimakura, Proposition 3.1, Lemmas 3.2 and 3.6, Table 3](https://arxiv.org/pdf/1010.5303#page=15), $U$ is strongly rational, with simple modules indexed by an 18-dimensional nonsingular quadratic space $(B,q_B)$ of plus type over $\mathbb F_2$. Fusion is addition and $q_B(x)$ is twice the module weight modulo two. Write $b$ for the polarization. The matrices on the characters, after removal of the vacuum phase in $T$, are
\[
 S_{x,y}=2^{-9}(-1)^{b(x,y)},\qquad T_{x,x}=(-1)^{q_B(x)} .
\]
Indeed the pointed modular data are the Fourier data of the finite quadratic module, with positive dimensions since every nonvacuum label has positive lowest weight. Equivalently use the modular matrices and balancing for simple currents as in [van Ekeren–Möller–Scheithauer, §3](https://arxiv.org/pdf/1507.08142#page=8). These matrices are real orthogonal, $S^2=T^2=1$ and $STS=TST$.

Use $+$ and $-$ for the two index sets $q_B=0,1$ respectively, and let $\mathcal A\subset B_-$ denote the labels of lowest weight $1/2$. Table 3 gives $\#\mathcal A=480$, each with one-dimensional top. Write $a=\mathbf1_{\mathcal A}$ for their indicator and $e$ for the basis vector of the vacuum label. For any column $w$ put $\widehat w=512S w$.

There is a totally singular plane $P\subset B$ for which
\[
 \widehat a(x)\in32\mathbb Z\quad(x\in B),\qquad
 \frac{\widehat a(x)}{32}\equiv-\mathbf1_{P^\perp}(x)\pmod4
 \quad(x\in B_+). \tag{1}
\]
Here is a derivation. Choose orthogonal $\alpha_i$ of norm two so that $M$ consists of the even-sum integer combinations and their translate by $\frac12\sum_i\alpha_i$. Let $s=[V_M^-]$. The untwisted labels are $s^\perp$, with $s^\perp/\langle s\rangle=M^*/M$ carrying the norm modulo two and pairing $2(\mu,\nu)\bmod2$. Indeed the two signs over an untwisted coset differ by $s$ and have the same weight modulo one, so the assertion also follows by counting and the untwisted fusion rule. Take $P$ spanned by $s$ and either lift of $\alpha_1+M$. The latter class is the same for any $\alpha_i$ and has even norm. On $P^\perp/P$ the labels are even words $c$ of length 16 modulo the all-ones word, represented by $\frac12\sum c_i\alpha_i$. This follows from the dual lattice in [equation (3.1) of Lam–Shimakura](https://arxiv.org/pdf/1010.5303#page=16), since orthogonality to $\alpha_1+M$ excludes the quarter-coordinate cosets. The quadratic form is $\operatorname{wt}(c)/2\bmod2$, with the ordinary binary dot product as polarization.

By the weight-$1/2$ row of Table 3, $\mathcal A$ consists of all four lifts of every weight-two word in this quotient. Consequently $\widehat a$ vanishes outside $P^\perp$. For $x$ represented inside by a word of weight $k$ we have
\[
 \widehat a(x)=4\sum_{i<j}(-1)^{c_i+c_j}
 =2((16-2k)^2-16),\qquad
 \widehat a(x)/32=(4-k/2)^2-1 .
\]
Here $k$ is even, and is a multiple of four in the singular case. This proves (1).

## The level-two parameter

Let $f$ be the character column of $U$ and $g$ the complementary branching column, with both vacuum shifts included, so $f^t g=Z_V$. The [branching argument](parafermion.md#branching-law) applies since $U_1=0$. It proves compatibility of the gradings from $\omega_U\in V_2$ and the translation axiom, and the full contragredient transformation law for $g$ even if ordinary characters are dependent. Both columns have integral Fourier coefficients.

Use the theta constants $\theta_2=\sum_{r\in\mathbb Z}q^{(r+1/2)^2/2}$ and $\theta_4=\sum_{r\in\mathbb Z}(-1)^r q^{r^2/2}$, and set
\[
 t=\theta_2^4/\theta_4^4,\qquad
 F=\frac{\eta^{16}}{\theta_4^{16}}f,\qquad
 K=\frac{\theta_4^{16}}{\eta^{16}}g .
\]
The standard [theta transformation](https://dlmf.nist.gov/20.7) and $\theta_3^4=\theta_2^4+\theta_4^4$ give
\[
\begin{aligned}
 F(1/t)&=t^{-4} S F(t),&
 F(-t/(1+t))&=(1+t)^{-4} T F(t),\\
 K(1/t)&=t^4 S K(t),&
 K(-t/(1+t))&=(1+t)^4 T K(t).
\end{aligned} \tag{2}
\]
The powers of $\eta$ cancel the vacuum phases because $c_U=16$ and $c_V=24n$. All entries are rational functions of $t$ with possible poles only at $0,-1,\infty$. Indeed the two transformations on $t$ give the six permutations of the cusps and the matrices after removing the scalar factors obey the same group relations. The identity
\[
 j=256\,\frac{(1+t+t^2)^3}{t^2(1+t)^2}
\]
from the [modular lambda formula](https://dlmf.nist.gov/23.15) identifies $t=\lambda/(1-\lambda)$ as a parameter on this degree-six cover. The theta constants in the denominators have no zeros in the upper half-plane. At $t=0$, $F$ is regular and $K$ has finite principal part. This proves the claims at all three cusps by (2). In particular $F$ is polynomial of degree at most four, using $F(1/t)$ and $F(-1/(1+t))=(1+t)^{-4}TSF(t)$ near zero.

Write
\[
 F=\sum_{i=0}^4 A_i t^i,\qquad
 K=\sum_{i\ge1} v_i t^{-i}+K_0+O(t).
\]
The second sum has finitely many nonzero $v_i$. Since $t/16=q^{1/2}(1+\cdots)$ is an integral series with unit leading coefficient, its compositional inverse is integral too. The Laurent expansion of $K$ in $q^{1/2}$ is integral by the shifts in its definition. Therefore
\[
 v_i\in16^i\mathbb Z^B . \tag{3}
\]
Finally, writing $Z_V=P_V(j)$, the constant of $Z_V$ as a Laurent series in $t$ is congruent to $P_V(0)$ modulo $256$. The [full-level constant-term identity](reduction.md#两个常数项恒等式) gives
\[
 D\equiv \operatorname{CT}_t(F^tK)\pmod4 . \tag{4}
\]

## The low Laurent coefficient

For a column $v$, let $v^\pm$ denote projection to $B_\pm$, extended by zero. From the first line of (2), along with the vacuum and weight-$1/2$ multiplicities, we get
\[
\begin{aligned}
 A_0&=e,& A_1&=2e+a/16,& A_3&=SA_1,& A_4&=Se,\\
 A_2^+&=e+(SA_1)^+,& A_2^-&=3a/32 .
\end{aligned} \tag{5}
\]
For example the coefficients of degrees one, two, three in $(1+t)^4F(-t/(1+t))=TF(t)$ determine $A_1^+$, $A_2^-$, $A_2^+$ in turn. The $S$ identity reverses the coefficient order.

Put $z=v_2^+$, $w=v_3$. The second transformation for $K$ gives
\[
 w=w^-,\qquad v_2^-= -w/2,\qquad v_1^+=-z. \tag{6}
\]
In fact $v_j$ contributes $(-1)^jt^{-j}(1+t)^{j-4}v_j$ to $TK$. For $j\ge4$ this has no power above $t^{-4}$, so the three comparisons use no other principal coefficients.

There is also a useful exact relation at the other cusps. At $-1$, using $u=t+1$ and $K(-1/(1+t))=(1+t)^4TSK(t)$, the principal part is the sum of the negative powers of
\[
 \sum_{j\ge1}u^{-j}(1-u)^{j-4} TSv_j .
\]
The coefficients of $u^{-1},u^{-2},u^{-3}$ are respectively $TS(v_1+2v_2+v_3),TS(v_2+v_3),TSv_3$. At infinity the entire polynomial part is $\sum_{j\ge4} t^{j-4} S v_j$. Rational partial fractions now determine $K$ exactly. Comparing $t^{-3},t^{-2}$ at infinity and using (2) gives
\[
 Sv_1=v_3+TSv_1,\qquad Sv_2=v_2-TS(v_1+v_2).
\]
Indeed these powers come only from the three displayed principal coefficients at $-1$ and the principal part at zero. The constant at zero is
\[
 K_0=TS(v_1+3v_2+3v_3+v_4)+Sv_4 . \tag{7}
\]
For $j>4$ the entire rational term $u^{-j}(1-u)^{j-4}$ vanishes at $u=1$.

In block notation write $S=\left(\begin{smallmatrix}L&B_0\\ B_0^t&M_0\end{smallmatrix}\right)$ in $+,-$ order. The first comparison gives $(Sv_1)^-=w/2$. Since $S^2=1$ and $STS=TST$, the lower right blocks give $2M_0^2+M_0=1$, and the off-diagonal blocks give $M_0 B_0^t=B_0^t/2$. Hence $M_0^{-1}=2M_0+1$. With
\[
 y=z/256\in\mathbb Z^B,\qquad y=y^+,
\]
we obtain
\[
 v_1^-=(2M_0+1)(w/2+B_0^t z)
       =(M_0+1/2)w+\widehat y^- . \tag{8}
\]
Here $\widehat y^-$ means $(\widehat y)^-$. By (3) write $w=4096c$. The entries of $M_0 w$ are eight times sums of the $c_x$ with signs. Consequently
\[
 \widehat y(v)\equiv 8\sum_x c_x\pmod {16}\qquad(v\in B_-). \tag{9}
\]
In particular all these values are multiples of eight and are constant modulo sixteen.

## Computing the constant

The second comparison at infinity yields $(Sv_1)^+=z-2Lz+B_0w$. Thus (7) gives $K_0^+=z+Lz+(5/2)B_0w+2(Sv_4)^+$, congruent to $Lz$ modulo four by (3). Put $A=\sum_x y_x$. Using (5)–(8), the five contributions to (4) are
\[
\begin{aligned}
 e^t K_0&\equiv A/2,\\
 A_1^t v_1&\equiv \widehat a^t y/16,\\
 A_2^t v_2&\equiv A+\widehat a^t y/32,\\
 A_3^t v_3&\equiv A_4^t v_4\equiv 0
 \qquad\pmod4 .
\end{aligned}
\]
For the second line the $M_0w/16$ term after pairing with $a$ is $\widehat a^t w/(16\cdot512)$, divisible by four by (1) and (3). The same estimate handles the third-degree term, and $A_2^-\cdot v_2^-$ vanishes modulo four by (6). The integer $A$ is even since (9) implies $\widehat y(v)\equiv A\equiv0\bmod2$. We have proved
\[
 D\equiv3\left(\frac A2+\frac{\widehat a^t y}{32}\right)
 \equiv3\left(\frac A2-\sum_{x\in P^\perp}y_x\right)\pmod4 . \tag{10}
\]

## The cubic on a singular plane

For $v\in B$ define $s(v)=\sum_{b(v,x)=1}y_x$, allowing signed multiplicities. Then $A-2s(v)=\widehat y(v)$. By (9), $s(v)$ is constant modulo eight on $B_-$. The [quadratic argument in rank eight](eight.md#二次型被完全确定) applies to this signed sum. We give the details.

First $s\bmod2$ is linear. A linear function constant on $B_-$ is zero, since adding a hyperbolic basis element to the sum of the two elements of a different hyperbolic pair keeps the sum nonsingular. Thus $s$ is even everywhere. The function $R=s/2\bmod2$ is quadratic with polarization
\[
 B_R(v,w)=\sum_x y_x b(v,x)b(w,x)\pmod2 .
\]
If $R$ is the constant $r$ on $B_-$, then $R=rq_B$. Indeed a quadratic form zero on $B_-$ vanishes on every basis vector and has zero polarization between different hyperbolic pairs, by taking differences on a translate by the sum of a third pair. Evaluating on the sum of each pair then gives zero polarization inside that pair. For a hyperbolic basis $(a_i,c_i)_{i=1}^9$ it follows that
\[
 r=9r=\sum_i B_R(a_i,c_i)=\sum_x q_B(x)y_x=0\quad\text{in }\mathbb F_2,
\]
since $y$ is supported on $B_+$. Thus $4\mid s(v)$ for all $v$, and (9) implies $8\mid A$.

Now $p(v)=s(v)/4\bmod2$ has degree at most three. In binary coordinates the integer lift of a linear form is the sum over all nonempty subsets of its support of the squarefree monomials with coefficient $(-2)^{k-1}$ in degree $k$, by expanding the product of the signs. Since the integer function $s$ is divisible by four everywhere, its squarefree coefficients are divisible by four by inclusion-exclusion. The coefficients in degrees at least four are already divisible by eight. This proves the degree assertion.

For a basis $l,m$ of $P$, the function
\[
 p(v)+p(v+l)+p(v+m)+p(v+l+m)
\]
is affine linear. It vanishes at every nonsingular $v\in P^\perp$ since $p$ is constant on $B_-$ and all four arguments are nonsingular there. It therefore vanishes at zero as well. Indeed take a nonsingular triple $v,w,v+w$ in $P^\perp$, possible since $P^\perp/P$ has seven hyperbolic pairs. In two such pairs one may take $v=a_1+c_1$ and $w=a_1+a_2+c_2$. Adding the three affine values gives the value at zero. Hence $s(l)+s(m)+s(l+m)$ is divisible by eight, because $p(0)=0$. Finally
\[
 \sum_{x\in P^\perp} y_x
 = A-\tfrac12(s(l)+s(m)+s(l+m))\equiv0\pmod4.
\]
Equation (10) gives $4\mid D$. A norm-four vector in $M$ supplies an Ising vector in $V_2$, so the [Ising trace](ising.md#reduction-to-the-spin-sector) also gives $3\mid D$. This proves the theorem.

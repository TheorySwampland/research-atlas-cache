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

The [level-four argument](#a-smaller-root-lattice-block) proves the stronger statement assuming only $V_{\sqrt2D_8}^+$. This also gives another proof for both $U$ and $V_{\sqrt2 E_8}^{+}$. The first proof uses only the simpler pointed fusion group and the level-two modular curve.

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

## A smaller root lattice block

**Theorem.** It suffices to assume a vacuum-preserving vertex-algebra embedding of $U'=V_{\sqrt2D_8}^+$ with its stress tensor in $V_2$. Then $12\mid D$.

Here $D_8=\{m\in\mathbb Z^8:\sum_i m_i\in2\mathbb Z\}$ in orthonormal coordinates. The obvious first eight coordinates in $D_{16}^+$ and the standard $D_8\subset E_8$ give the claimed specializations. Their minus involutions may be chosen compatibly. The ambient weight condition follows by [the translation argument](parafermion.md#branching-law) for the larger subalgebra. Inside $V_{\sqrt2E_8}^+$ this smaller block is also the fixed algebra of the sign that is $+1$ on $\sqrt2D_8$ momenta and $-1$ on the other coset.

### Quarter-weight label

Write $L=\sqrt2D_8$. The VOA $U'$ is strongly rational by [cyclic regularity](https://arxiv.org/abs/1603.05645) applied to the lattice VOA, and $U'_1=0$. We use [Abe–Dong, §3 and Theorem 7.7](https://arxiv.org/pdf/math/0210274#page=27) for its simple modules. Write $S$ for the symmetric modular matrix on their full one-point traces, and $T$ for the diagonal matrix of unshifted conformal phases. In this proof $\Pi_r$ projects to labels with $T=i^r$, for $r$ modulo four.

Untwisted labels come from momenta $m/\sqrt2$ for $m\in D_8^*$ modulo $2D_8$. Here the coordinates of $m$ are either all integral or all in $1/2+\mathbb Z$. A coset fixed by negation gives two split labels, and two opposite distinct cosets give one label. For integral $m$, let $I$ be its binary parity word and $k=\operatorname{wt}(I)$.

* Odd $k$ gives one label per word. The two cosets with that parity word are exchanged by negation. They have lowest weight $k/4$ and top dimension $2^{k-1}$. The minimal signs on the $k$ odd coordinates have one prescribed parity of the number of negative signs.
* Even $k$ gives four labels per word. The two cosets are each fixed by negation and each splits. For $k>0$ the split labels have lowest weight $k/4$ and top dimension $2^{k-2}$, since opposite momenta pair. At $k=0$ there is the vacuum and the other three labels have lowest weight one with top dimension eight. Indeed the nonzero coset has sixteen shortest momenta, while the odd part over zero contains the eight Heisenberg currents.
* Half-integral $m$ gives lowest weight $1/2$ or $1$ with top dimension one or eight, respectively. To minimize in a coset, first take all coordinates of absolute value $1/2$ with the prescribed residues modulo $2\mathbb Z$. If this misses the parity condition defining the coset, change one of the eight to absolute value $3/2$ by adding or subtracting two. These cosets are not fixed by negation. The twisted modules also have weights $1/2$ or $1$ modulo integers, with lowest spaces of dimension one or eight respectively. Indeed the lattice inner products are even so the finite group acting on the twisted ground space is abelian. The half-integer oscillator space starts at $8/16$ and its other parity starts one half-step higher with eight modes.

For the dimension and the number of twisted ground modules, see also [Shimakura, Propositions 2.1 and 2.5](https://arxiv.org/pdf/math/0311141#page=9). There are $2^8$ twisted ground characters before choosing the oscillator parity.

Thus the odd rows, meaning $\Pi_1+\Pi_3$, are precisely the odd words. Write $I\cdot J$ for the binary dot product. For an odd word $I$ the entries are
\[
 S_{I,x}=
 \begin{cases}
 (-1)^{I\cdot J}/16 & x\text{ the odd word }J,\\
 (-1)^{I\cdot J}/32 & x\text{ any split label over the even word }J,\\
 0&\text{otherwise}.
 \end{cases} \tag{11}
\]
Indeed the odd-word module is the restriction of either nonsplit lattice module. For insertions in $U'$ its trace is exactly the corresponding lattice trace. The lattice $S$ matrix is the finite Fourier matrix with denominator $\sqrt{|L^*/L|}=32$, by the pointed modular data or Poisson summation with Heisenberg variables. Restrict its transformation to $U'$ and decompose the targets. Two opposite nonsplit labels add the same sign for an integral-coordinate target. For a half-integral target the two phases are opposite imaginary units and cancel. There are no twisted labels in the restriction. Split modules each occur once in their lattice module. This gives (11) by independence of the full one-point trace functions. For this last fact one can isolate a simple top using the semisimple Zhu algebra, as in [the branching argument](parafermion.md#branching-law).

Both ordinary character columns and complementary columns are fixed by charge conjugation $S^2$. We work on that invariant subspace throughout, so $S^{-t}=S$. Let
\[
 R=ST^2 S .
\]
From (11), $R$ is complementation on odd words. Indeed $R=1-2S(\Pi_1+\Pi_3)S$, and
\[
 \sum_{I\text{ odd}}(-1)^{I\cdot(J+J')}
 =128(\mathbf1_{J=J'}-\mathbf1_{J=\overline{J'}}).
\]
Mixed odd and even blocks vanish. On the split labels the same calculation gives entries of $R$ in $\frac14\mathbb Z$. On the half-integral and twisted labels $R$ is the identity. In particular $R^2=1$ and $R\Pi_j=\Pi_{-j}R$.

### The split group and the other half-weight rows

Let $E$ be the even binary words of length eight. The split labels form an abelian group $\mathcal J$ of simple currents by [Shimakura, Proposition 2.4](https://arxiv.org/pdf/math/0311141#page=10), and the map to $E$ is a homomorphism with kernel $P$ of order four. For $v\in\mathcal J$ set
\[
 \varepsilon_v(x)=S_{v,x}/S_{0,x}.
\]
For each $x$ this is a character of $\mathcal J$ by Verlinde. We have $S_{0,0}=1/64$. Indeed the split vacuum character is half the sum of the lattice vacuum character and the inversion trace. Under $S$ the former has leading coefficient $1/32$ and the latter transforms to a multiple of a twisted oscillator character of strictly positive lowest weight. The quantum dimensions $S_{0,x}/S_{0,0}$ are positive. They are limits of ratios of positive characters on the positive imaginary axis since only the vacuum has lowest weight zero, and the denominator entries in Verlinde's formula are nonzero. Thus the simple currents have dimension one. For split labels $v,x$ over words $w,I$ the value of $\varepsilon_v(x)$ is $(-1)^{w\cdot I}$, by balancing with weights $k/4\bmod1$ and the fusion rule. The untwisted nonsplit rows have quantum dimension two by the lattice Fourier formula. We will see below directly that all twisted rows have the same dimension.

To describe the other rows consider
\[
 W=V_{\sqrt2\mathbb Z^8}=L_{\mathfrak{sl}_2}(1,0)^{\otimes8}.
\]
The simultaneous sign on momenta given by the parity of the integer coordinate sum fixes $V_L$. Together with the lattice inversion it generates a Klein four group $K$ fixing exactly $U'$. Its three nonidentity elements are simultaneous half-turns around the three axes of the adjoint representation of $\mathfrak{sl}_2$. Indeed in each factor the sign fixes the Cartan vector and negates both root vectors, while inversion negates the Cartan vector and exchanges the root vectors up to a common choice of signs. The factors can be put in the same convention by rescaling the root vectors. The diagonal inner group $\mathrm{SO}_3(\mathbb C)$ therefore has a normalizer of $K$ permuting its three nonidentity elements as the full symmetric group. These inner automorphisms are realized by current zero modes on $W$ and every ordinary $W$-module, so they preserve each $W$-module class. They act on $U'$ and on its labels without requiring an action on the ambient $V$.

The four $K$ eigenspaces of $W$ are precisely the four split labels over the zero word. Consequently $P$ is elementary abelian and this normalizer permutes its nonzero elements transitively. Moreover it acts trivially on $E$ since the four split labels over $w\in E$ are exactly the restriction of the $W$-module of that word (momenta $w/\sqrt2+\sqrt2\mathbb Z^8$).

For the half-integral nonsplit labels, $\varepsilon_v$ is a sign by the same lattice Fourier formula. Restricted to $P$ these labels have one common nontrivial character, because the phase for either split label over the coset of $\sqrt2 e_1$ is negative, while it is positive over the zero coset. Here $e_i$ denotes a standard coordinate vector. There are $256$ half-integral nonsplit labels, $128$ each of lowest weight $1/2$ and $1$. Their images under the normalizer give two more disjoint families since the characters on $P$ are different. The odd and split labels have trivial $P$-character. By counting this exhausts the $512$ twisted labels. Thus all the nonsplit and twisted modules have dimension two in the fusion category, and all values $\varepsilon_v(x)$ are signs. In particular $\mathcal J$ is elementary abelian, since the characters supplied by all $S$ columns separate its elements. Fix a linear splitting and write $v=(w,\alpha)\in E\oplus P$.

Label the non-split families of lowest weight $1/2$ by $(\beta,t)$ with $0\ne\beta\in P^\vee$ and $t\in E^\vee=\mathbb F_2^8/\langle\mathbf1\rangle$, using
\[
 \varepsilon_{w,\alpha}(\beta,t)=(-1)^{t\cdot w+\beta(\alpha)} .
\]
This gives a bijection. In the first family a shortest half-integral representative has entries $m_i=(-1)^{t_i'}/2$. Changing all signs gives the same label, and differences of its characters on $E$ are the dot products with the differences of the words $t'$. Thus $t$ differs from $t'$ by one fixed translation. The other families are transported by the normalizer, also up to translations of $E^\vee$ since the action on $E$ is trivial.

Between these half-weight labels the $S$ matrix has entry zero for different $\beta$. This follows for a half-integral lattice label against a twisted one by restriction from $V_L$, and the permutation action just described handles any two different families. Within a family it has entry
\[
 S_{(\beta,t),(\beta,t')}=
 \begin{cases}
 \frac1{16}(-1)^{q_0(t+t')}&\operatorname{wt}(t)\equiv\operatorname{wt}(t')\bmod2,\\
 0 &\text{otherwise},
 \end{cases}
 \qquad q_0(c)=\operatorname{wt}(c)/2\bmod2\quad(c\in E/\langle\mathbf1\rangle).
\]
Indeed the two opposite lattice phases sum to $2\cos(\pi(2-k/2))$ when the shortest sign words differ in $k$ places. Translating both words does not change their difference. Finally, the entries from these labels to split ones are the stated characters divided by $32$.

For each weight-two word $w$ there is an Ising sign $\varepsilon_{w,\alpha}$ for some $\alpha$. To justify this, take a norm-four vector $\gamma=\sqrt2(e_i\pm e_j)$ on that pair. The [two Ising energies and full frame argument](eight.md#每个非奇异标号给出的符号) applies verbatim to $L$ using an orthogonal frame of roots of $D_8$. Thus the sign is scalar on each module, is $(-1)^{I\cdot w}$ on every integral-coordinate label with word $I$, and multiplies whenever a fusion coefficient is nonzero. Multiplying the sign by quantum dimension gives a character of the fusion algebra. By Verlinde this is a normalized $S$ column, whose label must have quantum dimension one. In detail, if $v$ is this label, its column is the vacuum column times the sign and $S_{0,v}/S_{0,0}$. Since $S$ is symmetric and $S^2$ is charge conjugation, squaring and summing entries shows that $v$ is self-dual and its positive quantum dimension is one. It is therefore split. Testing on the odd singletons in (11) determines its word to be $w$.

### The level-four parameter

Use $f,g$ for the two character columns of $U'$ and its branching as above. Write
\[
 \lambda=\frac{\theta_3^2+\theta_4^2}2,\qquad
 z=\frac{\theta_2^2}{2\lambda},\qquad
 F=\frac{\eta^8}{\lambda^4}f,\qquad
 K=\frac{\lambda^4}{\eta^8}g .
\]
Here $\theta_3=\sum_{r\in\mathbb Z}q^{r^2/2}$. The theta identities give $\theta_3^2=\lambda(1+z^2)$ and $\theta_4^2=\lambda(1-z^2)$. Hence $\lambda$ is nonzero on the upper half-plane. The modular transformations act by $z\mapsto iz$ and $z\mapsto s(z)=(1-z)/(1+z)$. We have
\[
\begin{aligned}
 F(iz)&=TF(z),&
 F(s(z))&=\frac{16}{(1+z)^8}SF(z),&
 F(1/z)&=z^{-8}RF(z),\\
 K(iz)&=T^{-1}K(z),&
 K(s(z))&=\frac{(1+z)^8}{16}SK(z),&
 K(1/z)&=z^8 RK(z).
\end{aligned} \tag{12}
\]
For instance $\lambda(-1/\tau)=(-i\tau)\lambda(1+z)^2/2$. Inversion in $z$ comes from $ST^2S$. The vacuum phases cancel since $c_{U'}=8$.

All entries are rational in $z$, with possible poles at $0,\infty,1,i,-1,-i$. Indeed the transformations on $z$ give a group of order 24. Their orbit on zero has the six listed points, its stabilizer contains the four rotations, and the formula
\[
 j=16\frac{(1+14 z^4+z^8)^3}{z^4(1-z^4)^4}
\]
gives degree 24 by substitution in the earlier $t$ formula. The matrix transformation on $F,K$ with the scalar factors taken into account factors through this same group. Check directly that $s^2=(s\circ i)^3=i^4=1$ for the scalar factors in (12), where $i$ denotes rotation. The constant matrices satisfy the corresponding triangle relations on the charge-invariant subspace, since replacing the normalized $T$ by its unshifted version multiplies it by a cube root of one. The triangle group $(2,3,4)$ has order 24, as follows also by the spherical triangle area. This proves the factorization. Applying (12) at all cusps shows that $F$ is polynomial of degree at most eight.

Set $Z=z/2$. Then $Z\in q^{1/4}(1+q\mathbb Z[[q]])$ by the theta products. Both columns are integral Laurent series in $Z$, by integral inversion of the series at infinity. Put
\[
 F=\sum_{j=0}^8 A_j z^j,\qquad
 K=\sum_{j\ge1}v_j z^{-j}+K_0+O(z).
\]
Then $v_j$ is divisible by $2^j$ and lies in $\Pi_j$. For every label $x$ the product $F_x K_x$ has only powers of $Z^4$ and
\[
 m_x:=\operatorname{CT}_q(f_xg_x)
 \equiv\operatorname{CT}_z(F_x K_x)\pmod4. \tag{13}
\]
In fact $4q\,d\log Z/dq\equiv1\bmod4$, and its product with $Z^{4k}$ has zero constant for $k\ne0$ by logarithmic differentiation in characteristic zero. Thus every negative power of $Z^4$ has Fourier constant divisible by four. Integrality in $Z$ justifies applying this to each product separately.

### The low principal part

We need two constraints on the first seven columns $v_j$. Put
\[
 p_j(X)=(1-X)^{7-j}(1+X)^{j-1}.
\]
Then
\[
 Rv_j-v_{8-j}=-\tfrac12\Pi_{-j} S
       \sum_{\ell=1}^7 [X^{\ell-1}]p_j(X)\,v_\ell,
       \qquad 1\le j\le7. \tag{14}
\]
Here are the partial fractions. At $z=1$ let $w=1-z$. Since $z=s(w/(2-w))$, the term indexed by $\ell$ contributes $16w^{-\ell}(2-w)^{\ell-8} S v_\ell$ to the principal expansion. For $1\le k\le7$ the coefficient of $w^{-k}$ is therefore
\[
 2^{k-4}S\sum_{\ell=k}^7\binom{7-k}{\ell-k}v_\ell .
\]
The terms $\ell\ge8$ have no such coefficients. At the four rotated cusps the principal fractions have $w=1-i^{-a}z$ and an extra matrix $T^{-a}$, $0\le a\le3$. Expand at infinity and compare $z^{j-8}$. For each $k\le8-j$, summing over rotations gives the factor $4\Pi_{-j}(-1)^k\binom{7-j}{k-1}$. The cusp zero also contributes its own term $v_{8-j}$. The polynomial part at infinity has no negative powers. Combining the binomial factors by
\[
 \sum_{k=1}^{8-j}\binom{7-j}{k-1}
       (-2X)^{k-1}(1+X)^{7-k}
       =(1-X)^{7-j}(1+X)^{j-1}
\]
gives (14).

### Two Fourier identities

Write $d=v_1/2$ and $y=(v_2-v_6)/4$. Both are integral, with support in $\Pi_1$ and $\Pi_2$ respectively. For each weight-two word $w$, use the notation
\[
 Y_w=\sum_{\alpha\in P}y_{w,\alpha},\qquad
 Y'_w=\sum_{\alpha\in P}y_{\bar w,\alpha},\qquad B_w=Y_w+Y'_w .
\]
Thus primed values refer to words of weight six. For any binary word $I$, put
\[
 H(I)=\sum_{\operatorname{wt}(w)=2}
 \left((-1)^{I\cdot w}Y_w+(-1)^{I\cdot\bar w}Y'_w\right).
\]
We will use $Y_{\rm tot},Y'_{\rm tot}$ for sums over all 28 pairs, and $\deg_iY,\deg_iY',\deg_iB$ for sums over pairs containing position $i$.

Subtract the equations (14) for $j=1,5$. The difference $p_5-p_1=8X(1-X)^2(1+X^2)$ gives
\[
 R(v_1-v_5)+(v_3-v_7)=4\Pi_3 S(v_2-2v_3+2v_4-2v_5+v_6).
\]
At an odd word $I$ of weight seven, multiply by eight and reduce modulo 32. On the right the odd columns contribute signed sums of $4v_3$ and $4v_5$ by (11), zero modulo 32. In the split columns $v_2+2v_4+v_6$ can be replaced by $4y$ using divisibility of $v_4,v_6$. On the left only $8Rv_1$ remains. Since $H(\bar I)=H(I)$ we have
\[
 4d_{e_i}\equiv H(e_i)\pmod8\qquad(1\le i\le8). \tag{15}
\]
Here and below $e_i$ is also the singleton word.

For the second identity subtract the $j=6$ equation from $j=2$, using $p_2-p_6=-8X+8X^5$. This gives
\[
 (R+1)y=4\Pi_2 S y . \tag{16}
\]
Sum over the four split output labels of word $w$. On the left the operation $R$ sends the sum to the sum at $\bar w$ by (11) and $R=1-2S(\Pi_1+\Pi_3)S$. On the right the terms from all three nonzero $\beta$ cancel and the split-to-split entries are $(-1)^{w\cdot I}/64$. Thus
\[
 4B_w=H(w)=\sum_u B_u-2(\deg_iB+\deg_jB)+4B_w
 \qquad(w=e_i+e_j).
\]
It follows that all $\deg_i B$ coincide, say with $L_0$, and $\sum B_w=4L_0$. In particular
\[
 \sum_i d_{e_i}\equiv\frac14\sum_i H(e_i)
 =Y_{\rm tot}-Y'_{\rm tot}\equiv0\pmod2 . \tag{17}
\]

It remains to read (16) on the half-weight labels $(\beta,t)$. For $\epsilon=0,1$ write
\[
\begin{aligned}
 Y_w^\beta&=\sum_{\alpha\in P}(-1)^{\beta(\alpha)}y_{w,\alpha},&
 (Y'_w)^\beta&=\sum_{\alpha\in P}(-1)^{\beta(\alpha)}y_{\bar w,\alpha},\\
 H_{\beta,\epsilon}(u)&=\sum_{\operatorname{wt}(t)\equiv\epsilon\bmod2}
    (-1)^{t\cdot u} y_{\beta,t},&
 M_{\beta,\epsilon}&=H_{\beta,\epsilon}(0).
\end{aligned}
\]
The two parity classes of $t$ are torsors for $Q=E/\langle\mathbf1\rangle$. Its quadratic form $q_0$ has polarization the binary dot product and has plus type in dimension six, since precisely the 28 pair classes are nonsingular. For a fixed $\beta$ and $t$ of parity $\epsilon$, (16) and the $S$ entries give
\[
 16y_{\beta,t}
 =\sum_w(-1)^{t\cdot w}
       \left(Y_w^\beta+(-1)^\epsilon(Y'_w)^\beta\right)
   +2\sum_{t'\text{ of parity }\epsilon}(-1)^{q_0(t+t')}y_{\beta,t'}.
\]
Fourier transformation on this torsor at a pair $w$ multiplies the last convolution by $-8$ before the factor two. Indeed the Fourier transform of $(-1)^{q_0}$ on $Q$ is $8(-1)^{q_0}$ by translation in the sum. The pair frequencies are distinct and the torsor has size 64. Consequently
\[
 H_{\beta,\epsilon}(w)
    =2\left(Y_w^\beta+(-1)^\epsilon(Y'_w)^\beta\right). \tag{18}
\]
In particular $M_{\beta,\epsilon}$ is even.

### Contribution of each module

By (13), the only possible nonzero multiplicities modulo four away from the vacuum label satisfy
\[
 m_{e_i}\equiv d_{e_i},\qquad
 m_{w,\alpha}\equiv y_{w,\alpha}\quad(\operatorname{wt}(w)=2),\qquad
 m_{\beta,t}\equiv y_{\beta,t}\pmod4 . \tag{19}
\]
Here are the coefficient checks. By the first degrees, $A_0$ is the vacuum basis vector, $A_1$ is $1/2$ on singletons and zero elsewhere, $A_2$ is $1/4$ on the weight-$1/2$ tops and zero elsewhere, and $A_3$ is $1/2$ on words of weight three and zero elsewhere, since those top dimensions are four. On nonvacuum labels $A_4$ is the weight-one dimension divided by $16$, a multiple of $1/4$. The fifth through eighth coefficients satisfy $A_{8-j}=RA_j$. Hence their denominators divide $2,16,2,4$ respectively by the description of $R$. Now use the divisibility $2^j\mid v_j$ and $v_2/4\equiv y\bmod4$.

For $v\in\mathcal J$ let $s(v)$ be the total negative multiplicity on $V_n$ for the sign $\varepsilon_v$. For a pair $w$, the value $s(w,\alpha)\bmod4$ is independent of $\alpha$. Indeed the split and odd-word labels never see $\alpha$. Within a nonzero $\beta$ family (19) gives the contribution
\[
 \frac{M_{\beta,0}+M_{\beta,1}}2
   -\frac{(-1)^{\beta(\alpha)}}{2}
       \big(H_{\beta,0}(w)+H_{\beta,1}(w)\big)
 =\frac{M_{\beta,0}+M_{\beta,1}}2-2(-1)^{\beta(\alpha)}Y_w^\beta
 \pmod4 .
\]
Since at least one lift of each pair gives an Ising sign, the [partial energy identity](ising.md#reduction-to-the-spin-sector) proves $3\mid D$ and
\[
 s(w,0)\equiv D/3\pmod4\qquad(\operatorname{wt}(w)=2). \tag{20}
\]

### The six-dimensional contraction

Use representatives of $Q$ in $E$ omitting position eight. These form a linear section. Restrict the signs to this section and take the lift $(u,0)$. The sign on a label is $(-1)^{t\cdot u}$ for some $t\in E^\vee$, with $t$ the word itself on the odd and split labels. The corresponding vector in $Q$ is
\[
 t^\circ=t+\epsilon e_8\bmod\langle\mathbf1\rangle,\qquad
 \epsilon=\operatorname{wt}(t)\bmod2 .
\]
Indeed $u_8=0$. In particular the total negative multiplicity $s(u,0)\bmod2$ is a linear function on $Q$. By (20) it is constant on the six basis vectors $e_i+e_7$ for $1\le i\le6$ and on their distinct pairwise sums. Hence $D/3$ is even and this linear function is zero. As in the first proof, $s(u,0)/2\bmod2$ is now quadratic. By (20) it agrees with $r q_0$ on those same vectors and their sums, where $r=D/6\bmod2$. These values determine a quadratic form, so the two forms agree everywhere. Contract their polarizations against three hyperbolic pairs. Since three is odd, this gives
\[
 r=\sum_x q_0(t_x^\circ)m_x\pmod2 . \tag{21}
\]

The singleton and split contributions in (19) to (21) are $\sum_{i\ne8} d_{e_i}+Y_{\rm tot}$. For a nonzero $\beta$ and a fixed parity $\epsilon$, Fourier inversion gives, with $u$ running over representatives omitting eight,
\[
 \sum_{t\text{ of parity }\epsilon}q_0(t^\circ)y_{\beta,t}
 =\frac{M_{\beta,\epsilon}}2-4 y_{\beta,\epsilon e_8}
    +\frac18\sum_{q_0(u)=1}H_{\beta,\epsilon}(u).
\]
This follows by writing $q_0$ as $(1-(-1)^{q_0})/2$ and using the same transform of $(-1)^{q_0}$ as in (18).

For the first term we need the parity of $(M_{\beta,0}+M_{\beta,1})/2$. It is even. To see this, add (18) in the two parities. For every weight-two word $w$ the sum of the two Fourier values is divisible by four. The number of negative signs for this $w$, with multiplicities $y_{\beta,t}$, is therefore congruent to $(M_{\beta,0}+M_{\beta,1})/2$ modulo two. It is a linear function modulo two on $E$, so its value cannot be one on all three pairs of a triangle.

In the last term, each nonsingular representative $u$ is either a pair $w$ omitting eight or the complement of a pair containing eight. Since $H_{\beta,\epsilon}(\bar w)=(-1)^\epsilon H_{\beta,\epsilon}(w)$, the sum of those last terms over the two parities is
\[
 \frac12\left(\sum_{8\notin w}Y_w^\beta
                +\sum_{8\in w}(Y'_w)^\beta\right).
\]
Summing over the three nonzero $\beta$ replaces $Y_w^\beta$ by $4y_{w,0}-Y_w$ and likewise for the primed sums. Therefore (21) reduces to
\[
 r\equiv\sum_{i\ne8} d_{e_i}
       +\frac{Y_{\rm tot}+\deg_8Y-\deg_8Y'}2\pmod2 .
\]
The fraction differs from $H(e_8)/4$ by $2\deg_8Y$, by $\sum B_w=4L_0$ and $\deg_8 B=L_0$. In particular it is integral by (15). Using (15) and (17) gives $r\equiv\sum_i d_{e_i}\equiv0\bmod2$. This proves $12\mid D$ for the smaller block.

## A singular shift

Write $U_8=V_{\sqrt2E_8}^+$ and let $g\in\operatorname{Aut}(U_8)$. Suppose the image of $g-1$ on the ten-dimensional fusion space is a totally singular plane. Then
\[
 U_8^{\langle g\rangle}\simeq V_{\sqrt2D_8}^+ .
\]
In particular an embedding of this fixed algebra with stress tensor in $V_2$ suffices for $12\mid D$. The assertion includes every nontrivial singular lattice shift.

Indeed, by [Lam–Shimakura, §3.1, Lemma 3.3](https://arxiv.org/pdf/1010.5303#page=15) the action on the fusion space identifies the automorphism group with its full orthogonal group. Write $b$ for the polarization and $s$ for the odd lattice module $[V_{\sqrt2 E_8}^-]$. As in [the rank-eight calculation](eight.md#每个非奇异标号给出的符号), $s^\perp/\langle s\rangle$ identifies with $E_8/2E_8$ via the coset of $\lambda/\sqrt2$ for $\lambda\in E_8$. The quadratic form there is $(\lambda,\lambda)/2\bmod2$.

Take a nonzero singular class $u\in E_8/2E_8$. Its shift acts on momenta $\sqrt2\lambda$ by the sign $(-1)^{(u,\lambda)}$ and fixes the oscillators. On $s^\perp$ the action is
\[
 x\longmapsto x+b(a,x)s,
\]
where $a$ is either lift of $u$. In fact, using a lattice representative of $u$, the shift is implemented on the whole coset module by the phase $\exp(\pi i(u,z)/\sqrt2)$ at momentum $z$. The phase ratio at opposite momenta is $(-1)^{(u,\lambda)}$ on the coset of $\lambda/\sqrt2$. Thus the two inversion eigenspaces are exchanged exactly for this negative sign. The orthogonal extension to the whole space is
\[
 x\longmapsto x+b(a,x)s+b(s,x)a .
\]
This formula preserves the form by total singularity of $\langle s,a\rangle$. It is the unique extension, since an isometry fixing $s^\perp$ pointwise can only add a multiple of $s$ to a vector outside $s^\perp$, and adding $s$ there changes the quadratic value.

All elements with the stated image condition are conjugate. If $P=\operatorname{im}(g-1)$, then $\ker(g-1)=P^\perp$ by orthogonality. The form $b((g-1)x,y)$ descends to the two-dimensional quotient by $P^\perp$, and is alternating because $q((g-1)x)=0$ implies $b(gx,x)=0$. It is nondegenerate there, so it is the unique nonzero alternating form on that quotient. Thus $P$ determines $g$. All such planes are isometric under the full orthogonal group by completing each plane basis to a hyperbolic basis. Finally in the standard coordinates $E_8=D_8\cup(\tfrac12\mathbf1+D_8)$ one may take $u=2e_1$. Its shift has kernel $D_8$ on the momentum indices, giving the claimed fixed algebra.

## A criterion using four parallel planes

Suppose $V$ contains sixteen distinct mutually commuting Ising subalgebras with vectors $e_{ijk}\in V_2$, indexed by $1\le i\le4$ and $j,k\in\mathbb F_2$. Suppose their Miyamoto involutions in an elementary abelian group satisfy
\[
 \tau_{e_{ijk}}=a_i+j b+k c
\]
in additive notation. Then $12\mid D$. The involutions themselves need not be distinct. In particular, four parallel affine planes among the labels of a mutually commuting family suffice. This includes a full affine four-space.

To prove this, order the coordinates in two halves according to $k$, with eight positions $(i,j)$ per half. For a four-bit word $y$, let $\operatorname{doub}(y)_{ij}=y_i$. Use the binary code
\[
 \mathcal C=
 \{(x,x+\operatorname{doub}(y)): x\in\mathbb F_2^8,\ y\in\mathbb F_2^4,\quad
                \operatorname{wt}(x),\operatorname{wt}(y)\text{ even}\}.
\]
Every word gives a product of involutions equal to one. Indeed a pair differing in $k$ contributes $c$, and a pair differing in $j$ contributes $b$.

Let $\mathcal I$ be the sixteenfold Ising tensor product. For $\nu\in\mathcal C$ write $I_\nu$ for its simple module with labels zero or $\psi$ according to the bits. The multiplicity space for $I_\nu$ in $V$ has the same character for the complementary stress tensor $w=\omega-\sum e_{ijk}$ as the multiplicity space for $I_0$. This follows from the [joint Ising branching calculation](affine.md#对合乘积关系产生低权态). Indeed on every occurring label the number of spin entries on the support of $\nu$ is even, so the $0$ and $\nu$ rows of the tensor $S$ matrix agree there. In particular the lowest complementary weight is zero and the multiplicity there is one. The argument with the complementary weight-one currents in the [arbitrary-length version](affine.md#推广与第二个检验) gives $L^w_{-1}=0$ on the unique such copy of $I_\nu$. Equivalently, the currents span the weight-one multiplicity space by their negative first modes on its top line, the first positive Virasoro mode annihilates these products, and adjointness against the nondegenerate joint eigenspace gives the claim.

These copies form a simple-current extension $\bigoplus_{\nu\in\mathcal C} I_\nu$ inside $V$. Indeed the complementary translation vanishes on them, so restricting the vertex products gives ordinary $\mathcal I$ intertwiners. They preserve complementary weight and land in the unique zero-weight copy for $\nu+\nu'$ by Ising fusion. All products are nonzero by associativity against the nonzero vacuum coefficient for a top vector paired with itself. This coefficient is nonzero because the top line is a nondegenerate joint eigenspace and is quasiprimary. Simplicity follows since any nonzero ideal, as an $\mathcal I$-module, contains a summand, whose self-product reaches the vacuum.

This same extension occurs in $V_{\sqrt2D_8}^+$. To see it, write $\alpha_1,\ldots,\alpha_8$ for the orthogonal coordinate vectors of norm two, and take the eight orthogonal norm-four vectors
\[
 \gamma_{i0}=\alpha_{2i-1}+\alpha_{2i},\qquad
 \gamma_{i1}=\alpha_{2i-1}-\alpha_{2i}.
\]
Their integer span $L_0$ is a sublattice of $\sqrt2D_8$. Its cosets there are the half-shifts in the $\gamma$ coordinates specified by $\operatorname{doub}(y)$ for even $y$. Indeed a pair of original coordinates of opposite parity requires both half-shifts, and the number of such pairs must be even.

For a single $\gamma$, the two Ising vectors give labels $00,11$ on the positive and negative inversion spaces of $V_{\mathbb Z\gamma}$ respectively, and $01,10$ on the two inversion spaces of its half-shift module, ordering the two axes as needed. These assertions also follow directly from the allowed sums of the two Ising weights. On the unshifted space the vacuum and one-dimensional weight-one current account for all highest lines. On the shifted space the two exponentials of momenta $\pm\gamma/2$ are exchanged by inversion. The first Ising energy has diagonal entries $1/4$ there and commutes with inversion, so the two allowed eigenvalues $0,1/2$ occur once each. The product cocycle may be taken trivial on $\sqrt2D_8$ since all pairings are even and all norms divisible by four. Thus inversion is simultaneous negation with the tensor signs just used. Its positive part consists exactly of the words of $\mathcal C$, as the first bit of each pair records the inversion sign. The [uniqueness of a simple-current extension](https://arxiv.org/pdf/1009.4752#page=7) identifies the two algebras over $\mathcal I$. Their stress tensor has ambient weight two, so the smaller-block theorem applies.

For an immediate bound, let $S$ consist of $s$ distinct labels from mutually commuting Ising subalgebras inside an affine binary space of cardinality $m\ge4$. If $12\nmid D$, then with $P=s(s-1)/2$ one has
\[
 \frac{P^2}{m-1}-P\ \le\ 3(m-1)(m-2).
\]
In fact, for each nonzero difference $u$ let $p_u$ count the unordered pairs in $S$ of difference $u$. Then $\sum p_u=P$. There are $\frac13\sum_u\binom{p_u}2$ affine planes in $S$ because each has three directions of parallel edges. Each of the $(m-1)(m-2)/6$ two-dimensional linear directions can have at most three such translates. Cauchy–Schwarz gives the inequality.

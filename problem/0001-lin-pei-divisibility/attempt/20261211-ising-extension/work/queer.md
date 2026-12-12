# Parity from a Virasoro spin sector

Let $V$ satisfy the [problem](../../../problem.md), with $c=24n$ and $D=\dim V_n$. Write $M(4,d)$ for the simple Virasoro minimal VOA of charge
\[
 c_t=1-\frac{6(d-4)^2}{4d}.
\]

**Theorem.** Suppose $d\ge 5$, $d\equiv 5\bmod 8$, and $V$ contains $M(4,d)$ with its Virasoro vector $t\in V_2$. Then $2\mid D$. If also $3\nmid d$, then $6\mid D$. In particular **a tricritical Ising subalgebra $L(7/10,0)$ alone gives $6\mid D$**. The embedding need only preserve the vacuum and vertex products. There is no hypothesis of a supercurrent, a compatible simple-current extension, unitarity, or a rational commutant.

If $V$ also contains an Ising vector, then $6\mid D$ for all $d$ in the theorem by [the Ising trace](ising.md#reduction-to-the-spin-sector). No mutual position of these subalgebras is prescribed. This resolves the target for such $V$ when $n$ is even. The argument leaves the single Ising case $d=3$ open.

The idea is to isolate an analogue of the Ramond contribution. A vector of three auxiliary functions extracts the desired term modulo two from a branching matrix. It leaves a modular form of odd weight at odd level. Its first derivative at the supersingular elliptic curve is constrained by the action on the invariant differential. This needs more than the fixed-space pairing used in [the stabilizer test](stabilizer.md).

## The partial energy

Take Kac labels $r=1,3,2$ in this order and $s$ odd with $1\le s<d$. These are representatives modulo $(r,s)\sim(4-r,d-s)$. Set $q=\exp(2\pi i\tau)$, $\mathrm e(x)=\exp(2\pi i x)$. The lowest weight and normalized character are
\[
 h_{r,s}=\frac{(dr-4s)^2-(d-4)^2}{16d},\qquad
 \chi_{r,s}=\frac1{\eta}\sum_{j\in\mathbb Z}
 \left(q^{(8dj+dr-4s)^2/(16d)}
       -q^{(8dj+dr+4s)^2/(16d)}\right).
\]
See [Auger–Creutzig–Ridout, §2 and the $S$-matrix after (4.25)](https://arxiv.org/pdf/1704.05168#page=9).

Write $Z=Z_V=P(j)$ and let $B_{r,s}$ be the normalized complementary characters, so
\[
 Z=\sum_{r,s}\chi_{r,s}B_{r,s},\qquad C=\sum_s\chi_{2,s}B_{2,s}.
\]
The branching functions transform by the contragredient of the character representation and have integral coefficients. Indeed [regularity of Virasoro minimal VOAs](https://arxiv.org/pdf/q-alg/9508018#page=11) gives the required direct sum decomposition, and the [branching argument](parafermion.md#branching-law) applies with $U=M(4,d)$ since $U_1=0$. In particular $L_V(1)t=0$ and the complementary conformal vector commutes with $U$. Here even the ordinary characters are independent since the lowest weights for the chosen labels are distinct. The branching argument allows the nonunitary minimal models.

The scalar form
\[
 R=16d\,\operatorname{Tr}_V(t_1-c_t/24)q^{L_0-n}
\]
has weight two and is weakly holomorphic on the full modular group. Indeed $t-(c_t/(24n))\omega$ is primary of weight two, and the remaining trace is a multiple of $q\,dZ/dq$. Its constant term vanishes. Since $16d h_{r,s}$ is odd exactly for $r=2$ and $2dc_t=26d-3d^2-48$ is odd, the coefficients are $2$-integral and
\[
 R\equiv C+Z\pmod2. \tag{1}
\]
Also $48d\,\operatorname{Tr}_{V_n}t_1=2dc_tD$ gives $3\mid D$ when $3\nmid d$, by reducing modulo three.

## Removing the even part of the level

For $b$ prime to $d$ let $W_b$ denote the odd subrepresentation of the Weil representation for $x\mapsto bx^2/d$ on $\mathbb Z/d$. Use the basis $e_s-e_{-s}$ for the above odd representatives $s$. Its $T$ is diagonal with entry $\mathrm e(bs^2/d)$. Its $S$ has entries
\[
 \frac{\mathrm e(-2bss'/d)-\mathrm e(2bss'/d)}
 {\sum_{x\bmod d}\mathrm e(bx^2/d)}.
\]
The representation factors through $\mathrm{SL}_2(\mathbb Z/d)$, and its matrices and inverses are integral over two. See [the odd-level convention](parafermion.md#odd-level). The denominator has norm against complex conjugation equal to $d$.

Put
\[
 f_\pm=q^{-1/48}\prod_{j\ge1}(1\pm q^{j-1/2}),\qquad
 h=q^{1/24}\prod_{j\ge1}(1+q^j),\qquad
 F_a=\begin{pmatrix}
 (f_+^a+f_-^a)/2\\
 (f_+^a-f_-^a)/2\\
 2^{(a-1)/2}h^a
 \end{pmatrix}
\]
for any odd integer $a$. The $S$ matrix of $F_a$ is the Ising matrix
\[
 S_I=\tfrac12\begin{pmatrix}1&1&\sqrt2\\1&1&-\sqrt2\\
 \sqrt2&-\sqrt2&0\end{pmatrix}
\]
because $S$ fixes $f_+$ and interchanges $f_-$ with $\sqrt2 h$ by the Jacobi theta transformation. Its $T$ matrix is $\mathrm e(-a/48)\operatorname{diag}(1,-1,\mathrm e(a/16))$.

Choose $a\equiv3d-8\bmod16$ and put $b_a=6d-1-a$, an even integer. Write $\rho$ for the three-dimensional representation of $\eta^{b_a}F_a$, with the weight $b_a/2$ removed. Then the minimal-model character representation equals
\[
 \rho\otimes W_1. \tag{2}
\]
To check $T$, its spin exponent is $d/4-1/24+s^2/d$ modulo one. Relative to the $r=1$ row the $r=3$ and $r=2$ exponents differ by $1/2$ and $(3d-8)/16$ modulo one. For $S$ the minimal-model entries are
\[
 \sqrt{2/d}\,(-1)^{1+rs'+r's}
 \sin(\pi drr'/4)\sin(4\pi ss'/d).
\]
With $s,s'$ odd and $d\equiv5\bmod8$, the $r,r'$ factor is proportional to $S_I$. This verifies $S$ up to a global nonzero scalar, which is one by $S^2=(ST)^3$ since $T$ agrees. This check also shows that $\rho$ is independent of the representative $a$.

Take a weight $3d$ column transforming by $\rho$ as follows.
\[
 v=\begin{cases}
 2\eta^{6d}F_{-1} & d\equiv13\bmod16,\\[2mm]
 \displaystyle\frac{\eta^{6d-8}}8
       (E_4F_7-\eta^8 F_{23}) & d\equiv5\bmod16 .
 \end{cases} \tag{3}
\]
In the second line the two terms transform alike because replacing $7$ by $23$ changes $b_a$ by $-16$ and $\eta^{24}=\Delta$ has trivial multiplier.

The first two entries of $v$ have even integral coefficients, while the last is integral and congruent to $\eta^{6d-1}$ modulo two. For the second line, the Jacobi product gives $\eta^8 f_\pm^{16}=\theta_{3,4}^8$ respectively, where $\theta_3=\sum_j q^{j^2/2}$ and $\theta_4=\sum_j(-1)^j q^{j^2/2}$. Both eighth powers and $E_4$ are $1\bmod16$. Thus each of $f_\pm^7(E_4-\eta^8f_\pm^{16})$ has coefficients divisible by 16. The half-sum and half-difference just select the two parities of the powers of $q^{1/2}$ after removing the common shift. In the spin entry the factors are $2^3/8=1$ and $2^{11}/8=256$, and $h\equiv\eta\bmod2$.

Consequently
\[
 G_s=\sum_r v_r B_{r,s}
\]
gives an integral weakly holomorphic column at full level $d$, of weight $3d$ and type $W_1^\vee$. At infinity,
\[
 G_s\equiv \eta^{6d-1} B_{2,s}\pmod2. \tag{4}
\]

## A theta square

Let $b=2^{-1}\bmod d$. Define
\[
 \Theta_s=\sum_{j\in\mathbb Z}(-1)^j
 q^{(d-2s+2dj)^2/(8d)},\qquad
 \Phi_s=(-1)^s\eta^{-3d}\Theta_s.
\]
Then $\Phi$ has weight $(1-3d)/2$ and type $W_b$. The $T$ exponent after twisting is $s^2/(2d)-s/2\equiv b s^2/d$. For $S$, Poisson summation on $j+1/2-s/d$ gives
\[
 \Theta_s(-1/\tau)=
 \sqrt{-i\tau/d}\,\mathrm e(d/4)(-1)^s
 \sum_{s'=0}^{d-1}(-1)^{s'}\mathrm e(ss'/d)\Theta_{s'}(\tau).
\]
Indeed the dual summation index is a half-integer, which can be written $d/2-s'+dj$. The term $\Theta_0$ vanishes and $\Theta_{d-s'}=\Theta_{s'}$, so restriction to odd representatives gives the claimed $S$ matrix up to a global scalar. Again the group relation fixes that scalar.

The two series in $\eta\chi_{2,s}$ interlace to give
\[
 \eta\chi_{2,s}=\sum_{j\in\mathbb Z}(-1)^j
 q^{(d-2s+2dj)^2/(4d)}
 \equiv\Theta_s^2\pmod2.
\]
In characteristic two, coordinatewise squaring sends $W_b$ to $W_1$ by the displayed matrices. Thus
\[
 H=\sum_s \bar\Phi_s^2\,\bar G_s
\]
is a scalar modular form of weight one in characteristic two, with expansion $C\bmod2$ by (4). Bars denote reduction at a prime over two. Integrality on the smooth curve and compatibility with the modular action follow from [the full-level integrality argument](stabilizer.md#整性与取值) applied to $\Phi$ and $G$ separately. It works in odd weight as well, since $-I$ acts by the weight sign. We work on the connected component with fixed Weil pairing over $K=\overline{\mathbb F}_2$.

## The first derivative at the supersingular curve

Consider over $K[z]/(z^2)$ the family
\[
 E_z:\quad y^2+zxy+y=x^3,\qquad \omega_z=\frac{dx}{1+zx}.
\]
Fix a symplectic level $d$ basis at $z=0$ and use its unique lift, since $d$ is odd. For $a\in\mathbb F_4$ and $b^2+b=a^3$, the automorphism at zero
\[
 (x,y)\longmapsto(x+a,y+a^2x+b)
\]
lifts over this ring to
\[
 x'=x+a+a^2z,\qquad
 y'=(1+az)y+(a^2+b^2z)x+b+(ab+a)z .
\]
Substitution verifies the equation, and the differential pulls back to $(1+az)\omega_z$. The special-fiber automorphisms form $Q_8$ with quotient $\mathbb F_4$ by the center. The center acts trivially after reduction on the odd Weil columns.

Write $\bar G(E_z,\omega_z)=g_0+zg_1$, suppressing the level basis. In the geometric action of $Q_8$ on the dual column we have
\[
 (a-1)g_0=0,\qquad (a-1)g_1=a\,g_0. \tag{5}
\]
On the left $a-1$ denotes the operator of the group element labelled by $a$ minus the identity. On the right $a$ is a scalar. This follows from covariance and odd weight $3d$, since $(1+az)^{\pm3d}=1+az$. The inverse action convention gives the same relation. Meanwhile $\bar\Phi^2$ on this family is constant modulo $z^2$, and is a fixed functional on the space of the $g_i$.

By the [geometric Weil comparison and translation calculation](theta.md#椭圆曲线模型), the restriction of $\bar W_1^\vee$ to $\mathbb F_4$ is a sum of regular modules and one $D_2$. Indeed $d=8l+5$ gives $P_{4l+1}$ for the image of one plus the central involution in the untwisted theta model. The Weil form $x^2/d$ introduces a coefficient Frobenius, so its residual two-dimensional module has basis $u,v$ with $u$ fixed and
\[
 (a-1)v=a^2u.
\]
The same description holds for the dual. The Frobenius here matters because (5) uses $a$ itself for the same geometric automorphism.

On $D_2$, (5) forces $g_0=0$ and $g_1$ fixed, since $a$ and $a^2$ are independent functions on $\mathbb F_4$. A fixed functional kills the fixed line. On a regular module viewed as functions of $x\in\mathbb F_4$, $g_0$ is constant and $g_1(x)=g_1(0)+xg_0(0)$ by (5). Both are killed by summation, which spans the fixed functionals. Thus
\[
 H(E_z,\omega_z)=0\bmod z^2. \tag{6}
\]

## Returning to the character

Write $A$ for the weight-one Hasse invariant in characteristic two. Its expansion is $1$ and $A(E_z,\omega_z)=z$. Equivalently, in a Weierstrass equation with standard differential it is $a_1$, as is also seen from $c_4=a_1^4$ in characteristic two. Hence $\bar E_4=A^4$ and $\bar E_6=A^6$. By (1) and equality of expansions in weight two,
\[
 A H=A^2 \bar Z+\bar R.
\]
In fact before restricting to the first-order family we can divide by $A$ near the supersingular point. A full-level weakly holomorphic weight-two form with $2$-integral expansion has the shape $E_4^2E_6\Delta^{-1}Q(j)$ with $Q\in\mathbb Z_{(2)}[j]$. To see this, successively cancel every negative term using the indicated basis and then use $M_2=0$. Thus $\bar R/A$ is regular on the smooth curve and divisible by $A^{13}$. Pulling back $H=A\bar Z+\bar R/A$ and using (6) gives $0=z\bar P(0)$, since $E_0$ has $j=0$. Therefore $P(0)$ is even. The [constant-term identity](reduction.md#两个常数项恒等式) finishes the proof.

## Scope of the odd trace approach

The odd trace on a queer block of a Ramond Zhu algebra can select the scalar matrix in its odd part, see [van Ekeren, §1](https://arxiv.org/pdf/1111.0682#page=4). Lifting such a matrix to a state does not prescribe its conformal weight. In the [Ising decomposition](ising.md) a primary odd insertion of weight $7/2$ already yields a scalar trace of weight four after multiplication by the free fermion factor. A nonzero constant is then compatible with modularity, as $E_4$ illustrates. The argument above bypasses this issue for the indicated minimal-model series. For $d=3$ the odd Weil space is just a line. The two-dimensional action used in (5) is absent.

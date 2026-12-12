# Averaging over intersections of quartets

We sharpen the positive identity by keeping the actual quartic labels visible. This removes the loss from excluding repeated indices down to a smaller regulator.

## Result

Work on the full Clifford representation of the [Atlas model](source.md) with normalized full trace $\tau$. The stated spectral consequences are for positive parity. In the notation of [the first positive identity](positive-identity.md), $B=\sqrt N H_N$, $z=x+i\eta$, $G=(B-z)^{-1}$, $L=\Im G$, $l=\tau L$. Let $T$ be conjugation averaged over single Majoranas and $S_j$ the corresponding average over $j$ distinct sites. Put

$$
U=\sqrt N\,l,\quad W=\sqrt N\,\tau(T^2L)^2,\quad
Y=\sqrt N\,\tau L S_4 L,\qquad b=N^{-7/4}\eta^{-1}.
$$

The following bounds hold uniformly in $x\in\mathbb R$ and $N^{-2}\le\eta\le1$.

1. $\mathbb E(U+W+Y)\le C$.
2. For smooth nonnegative weights $F$ of at most polynomial growth together with their first derivatives,
    $$
    \mathbb E F W\le C\mathbb E F U+
    C b\,\mathbb E\big[(\sqrt U+\sqrt W)\|\nabla_J F\|\big].
    \tag{1}
    $$

The first conclusion bounds the original normalized mean spectral measure by $C|I|$ on intervals of length at least $N^{-5/2}$. Moreover with $P=\mathbf1_{\{|B-x|\le\eta\}}$,

$$
\mathbb E\tau P S_4 P\le C\eta^2/\sqrt N.
\tag{2}
$$

Indeed $P\le 2\eta L$ and the map is positive. This controls the quartic transition mass in a narrow energy window with no subtraction of diagonal terms. Both $\tau P$ and $\tau P S_4 P$ agree with their positive-block versions by the parity-exchanging real structure.

## Two exact integration identities

For each $j\in\{0,\ldots,4\}$ introduce

$$
K_j=\mathbb E_{e,f:\,|e\cap f|=j}
\Re\tau L G^e (G^f)^* ,
$$

where $e,f$ are uniform ordered quartets of sites (each quartet is a set), conditional on the indicated intersection. These are functions of $J$. In particular $K_4=\tau L S_4 L/\eta$. The symmetry in $e,f$ makes the real part redundant after averaging.

Repeat the resolvent computation (2) in [the positive identity](positive-identity.md) with a $p$-set $P$, $p=2,4$. Put $A=e\setminus P,\ C=P\setminus e,\ B'=e\cap P$, and $h=|B'|$. An odd intersection contributes the imaginary part of $\tau (G^C)^*G^A G^{B'}$ by conjugating the first trace by the monomial on $C$ and the second by the monomial on $B'$. Its coefficient after averaging is

$$
c_{p,h}=\frac{2N}{M}\binom ph\binom{N-p}{4-h}.
$$

When $|B'|=|C|$, exchange $B'$ and $C$ in the average of the conjugate trace. Subtracting it leaves $\tau (G^C)^* L^A G^{B'}$. Conjugate by the monomial on $A$ to obtain $K_{|A|}$, because $A\cup C$ and $A\cup B'$ are quartets. When $|A|=|C|$, exchange $A$ and $C$ instead. Cyclicity gives $\tau (G^C)^* G^A L^{B'}$, which yields $K_{|B'|}$ after conjugation by the monomial on $B'$. In the latter case the conjugated factors initially occur in reversed order. All three matrices are symmetric under transpose in the common real Majorana basis, so transposing the product and cyclically permuting the trace gives the stated order. This proves

$$
\begin{aligned}
\mathbb E F l
&=\eta\mathbb E F\,\tau G^* S_2 G+c_{2,1}\mathbb E F K_3+\mathcal R_{2,F},\\
\mathbb E F l
&=\eta\mathbb E F\,\tau G^* S_4 G+c_{4,1}\mathbb E F K_1+
c_{4,3}\mathbb E F K_3+\mathcal R_{4,F}.
\end{aligned}
\tag{3}
$$

Here $c_{2,1},c_{4,1}$ are bounded above and below by positive constants, $c_{4,3}=O(N^{-2})$, and $|\eta\tau G^* S_p G|\le l$ by Hilbert–Schmidt contraction. The remainder from differentiating $F$ satisfies

$$
|\mathcal R_{p,F}|\le C N^{-2}\eta^{-1}
\mathbb E\Big[\|\nabla F\|\sqrt{\tau L S_p L}\Big],\qquad p=2,4 .
\tag{4}
$$

This is the same Bessel estimate as before, since a fixed quartet has odd intersection with a uniform $p$-set with probability $O(1/N)$. In particular, writing $\mathcal E=\mathbb E F l$,

$$
|\mathbb E F K_3|\le C(\mathcal E+|\mathcal R_{2,F}|),\qquad
|\mathbb E F K_1|\le C(\mathcal E+|\mathcal R_{4,F}|+N^{-2}|\mathcal R_{2,F}|).
\tag{5}
$$

## Recovering the common component

For fixed disorder, consider the vectors $v_e=L^{1/2}G^e$ in the real Hilbert space of complex matrices for the scalar product $\Re\tau X Y^*$. For $a=0,\dots,4$ let $H_a$ denote the mean squared norm of the average vector over quartets containing a uniform $a$-set. Revealing the first $a$ indices of a randomly ordered quartet gives these conditional means. Jensen yields

$$
0\le H_0\le H_1\le H_2\le H_3\le H_4=K_4 .
$$

For $H_a$, the two independent completions of the given $a$-set meet in $j$ sites with probability

$$
p_{a,j}=\frac{\binom{4-a}{j-a}\binom{N-4}{4-j}}{\binom{N-a}{4-a}},\qquad
H_a=\sum_{j=a}^4p_{a,j}K_j.
$$

Here $p_{a,a}$ is bounded below by an absolute positive constant at large $N$ and $p_{a,j}=O(N^{a-j})$. The following deterministic bound is useful because it retains the signs of the two controlled terms. First $H_3=p_{3,3}K_3+p_{3,4}K_4$, so

$$
K_2\le p_{2,2}^{-1}
\left[(p_{3,3}-p_{2,3})K_3+(p_{3,4}-p_{2,4})K_4\right]
$$

by $H_2\le H_3$. Substitution in $H_1$ gives

$$
H_0\le p_{1,1}K_1+a'_N K_3+b'_N K_4,
\qquad |a'_N|\le C/N,\quad |b'_N|\le C/N^2 .
\tag{6}
$$

No estimate of $\mathbb E F |K_j|$ from its signed counterpart is used.

By weighted Cauchy–Schwarz, $(\tau L S_4 L)^2\le l H_0$ since $H_0=\tau L (S_4 G)(S_4G)^*$. Write $y_*=\tau L S_4 L$ and $w_*=\tau (T^2L)^2$. Multiply (6) by $F$, take expectations and use (5) to get

$$
\mathbb E F \frac{y_*^2}l
\le C\left(\mathcal E+|\mathcal R_{4,F}|+N^{-1}|\mathcal R_{2,F}|
+\frac1{N^2\eta}\mathbb E F y_*\right).
\tag{7}
$$

For $\eta\ge N^{-2}$ the final term is absorbed by the left side plus a constant times $\mathcal E$, using Young's inequality. This bounds $\mathbb E F y_*$ by $C(\mathcal E+|\mathcal R_{4,F}|+N^{-1}|\mathcal R_{2,F}|)$.

To pass to $w_*$, a four-step word with replacement reduces to grade $4,2,0$ with respective probabilities $1-O(N^{-1}),O(N^{-1}),O(N^{-2})$. Therefore

$$
w_*=\tau L T^4 L\le y_*+C N^{-1}\tau L S_2 L+C N^{-2} l/\eta.
$$

Using $S_2=(N T^2-\mathrm{Id})/(N-1)$ gives $\tau L S_2 L\le C\sqrt{w_*l/\eta}$. Thus $w_*\le C(y_*+l)$ in this range, and conversely $y_*\le C w_*$ by positivity. In (4) apply this last inequality for $p=4$ and $\tau L S_2 L\le l/\eta$ for $p=2$. Since $(N\sqrt\eta)^{-1}\le1$, multiplying by $\sqrt N$ proves (1).

## Localization at the smaller height

The row variance operator $\mathcal V$ in [the localization argument](positive-identity.md) satisfies

$$
\mathbb E\tau|\mathcal V-32I|^4=O(N^{-4}).
\tag{8}
$$

For completeness, its scalar term is $2(1-d_4^2)b_0$ with $b_0=N\|J\|^2/M$, $d_k=1-2k/N$. The centered scalar has fourth moment $O(N^{-8})$ and its mean differs from $32$ by $O(1/N)$. The other terms are $(1-d_4^2)C_4$ and $(128/N^2)C_8$ from $B^2=b_0 I+C_4+C_8$. For a fixed homogeneous Clifford grade $k=4,8$ and coefficients $v_A$, the fourth trace moment of $\sum v_A\gamma_A$ is bounded in absolute value by the fourth moment of $\sum |v_A|\prod_{i\in A}\varepsilon_i$ with independent uniform signs. Indeed full trace vanishes unless each site occurs evenly, and the surviving signed factors have modulus one. The fourth moment of this scalar polynomial is $\le C_k(\sum|v_A|^2)^2$ by the elementary Boolean hypercontractive inequality. One direct proof for degree at most $k$ splits $f=g+\varepsilon h$ in the last variable. Averaging the fourth power and applying Cauchy gives $\|f\|_4^2\le\|g\|_4^2+3\|h\|_4^2$, which inductively yields $\|f\|_4^2\le3^k\|f\|_2^2$.

Each coefficient in $C_k$ is a centered quadratic Gaussian form, with fourth moment at most $15$ times its second moment squared, by diagonalizing the form and using the centered chi-square fourth moment. Thus Cauchy over pairs of coefficients yields $\mathbb E\tau C_k^4\le C_k'(\mathbb E\tau C_k^2)^2$. The second moments already calculated are $O(1)$ and $O(N^2)$, respectively. This proves (8) by the Schatten triangle inequality.

Repeat the localization using $L_0=L\mathbf1_{\{|B-x|\le1\}}$ and $P_R=\mathbf1_{\{|B-x|\le R\}}$. By (8) and Hölder,

$$
\mathbb E\tau L_0\,|\mathcal V-32I|
\le C N^{-1}(\mathbb E l)^{3/4}\eta^{-1/4}
\le \varepsilon\,\mathbb E l+C_\varepsilon N^{-4}\eta^{-1}.
$$

This last error is $O(N^{-2})$. The exterior term is at most $(4/R^2)\mathbb E\tau L_0\mathcal V$. The interior term is bounded by

$$
\mathbb E\tau P_R T^2 L_0\le(\mathbb E\tau P_R)^{1/2}(\mathbb E w_*)^{1/2}
\le C_R N^{-1/4}(\mathbb E l)^{1/2}
$$

by (1) with $F=1$. As before, the contribution of $L-L_0$ is $O(\eta/\sqrt N)$ by the [unit-width upper bound for $B$](local-law.md). Taking $R$ large proves $\mathbb E l=O(N^{-1/2})$, and hence the first result. The probability and concentration improvements are given in [the weighted moment argument](short-window.md).

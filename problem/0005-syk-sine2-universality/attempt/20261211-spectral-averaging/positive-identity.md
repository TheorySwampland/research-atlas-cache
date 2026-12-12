# A positive two-resolvent identity

All bounds in this note refer to the original Gaussian quartic SYK Hamiltonian. We use $B=\sqrt N H_N$ and $\tau$ the full normalized trace. The positive-parity one-point trace equals the full one for every sample, by the antiunitary from [the two-copy calculation](local-law.md). The imaginary part of a matrix is $(A-A^*)/(2i)$.

## Result

Let $z=x+i\eta$, $\eta>0$, $G=(B-z)^{-1}$, $L=\Im G$, $l=\tau L$, and use the channel

$$
T X=N^{-1}\sum_i \gamma_i X\gamma_i .
$$

Put $Z=T^2 L$, $W=\sqrt N\,\tau Z^2$, $V=\sqrt N\,\tau Z^3$, $U=\sqrt N\,l$. For every real nonnegative smooth weight $F$ of at most polynomial growth with derivatives of at most polynomial growth, and $N^{-1}\le\eta\le1$,

$$
\mathbb E F V\le C\mathbb E F U+
\frac{C}{N^{7/4}\eta^{3/2}}\mathbb E\sqrt U\,\|\nabla_J F\| .
\tag{1}
$$

In particular, $\sup_{x,\eta}\mathbb E U\le C$ and $\sup_{x,\eta}\mathbb E(V+W)\le C$ in this range. In original $H_N$ coordinates this implies an averaged interval bound proportional to length for all lengths at least $N^{-3/2}$. The accompanying [fluctuation proof](fluctuation.md) transfers the upper bound to high probability uniformly over intervals. There is no assertion here of a matching lower bound at that width.

## Exact identity

For an index set $A$ let $X^A=\gamma_A X\gamma_A^*$ be conjugation, where the phase of the monomial is immaterial. The conjugations commute and multiply by symmetric difference. Let $S_k$ denote the average over $k$-subsets. In particular $S_1=T$ and $S_2=(NT^2-\mathrm{Id})/(N-1)$. These maps are self-adjoint in Hilbert–Schmidt inner product, unital, completely positive and trace preserving.

Write $Q_e=-\gamma_e$ for a quartic and $v=N/M$, so $B=\sqrt v\sum_e J_eQ_e$. For $P=\{i,j\}$ let $X=G^P$. Denote by $e\sim P$ the condition $|e\cap P|=1$. Then

$$
G^*-X=G^*(B^P-B-2i\eta)X,\qquad B^P-B=-2\sqrt v\sum_{e\sim P}J_e Q_e .
$$

Take normalized trace, multiply by $F$, and average. For $e\sim P$ we have $\partial_e X=\sqrt v XQ_eX$ and $\partial_e G^*=-\sqrt v G^* Q_e G^*$. Gaussian integration by parts therefore gives

$$
\mathbb E F l=\eta\mathbb E F\,\tau G^* S_2 G
+c_*\,\mathbb E F\,\mathcal I+\mathcal R_F,
\qquad c_* = 2v\cdot 2\binom{N-2}3=\frac{16(N-4)}{N-1},
\tag{2}
$$

where $\mathbb E_P$ denotes uniform averaging over pairs, all site averages are independent of the disorder, and

$$
\begin{aligned}
\mathcal I&=\Im \mathbb E_{a,b,c,i,j\ \mathrm{distinct}}
\tau (G^j)^* G^{abc} G^i ,\\
\mathcal R_F&=\Re\left[-i\sqrt v\, \mathbb E\mathbb E_P
\sum_{e\sim P}(\partial_e F)\tau G^* Q_e G^P\right].
\end{aligned}
$$

To check (2), after dividing the traced equation by $-2i$, the coefficient in front of each undifferentiated Gaussian is $-i\sqrt v$. For $e=\{i,a,b,c\}$ the two derivatives give the difference of $\tau G^* X^e X$ and $\tau G^* (G^*)^e X$. Conjugate the first by $\gamma_j$ and the second by $\gamma_i$. The two traces become $\tau (G^j)^*G^{abc}G^i$ and its complex conjugate, respectively. This supplies the factor two in $c_*$. All derivations are at strictly positive regulator, with bounded resolvents.

For the remainder, by Cauchy–Schwarz, each fixed quartet being odd for a fraction $O(1/N)$ of pairs, and Bessel for the orthonormal $Q_e$,

$$
\begin{aligned}
|\mathcal R_F|
&\le C N^{-2}\eta^{-1}\mathbb E\left[
\|\nabla F\|\sqrt{\tau L S_2 L}\right]\\
&\le C N^{-2}\eta^{-3/2}\mathbb E\left[\|\nabla F\|\sqrt l\right].
\end{aligned}
\tag{3}
$$

Indeed $\sum_e|\tau Q_e G^P G^*|^2\le\tau (G^P G^*)^* G^P G^*=\eta^{-2}\tau L^P L$. The first term of (2) is bounded below by $-\mathbb E F l/(N-1)$, by positivity of the Hilbert–Schmidt operator $T^2$ and $\eta\tau G^*G=l$.

## Averaging without replacement

Keeping the five sites distinct is important when $\eta<N^{-1/2}$. For a triple $C$ let $A_C=(N-3)^{-1}\sum_{i\notin C} G^i$, $Y_C=\Im A_C$, $Y=T L$. The exact exclusion of the diagonal $i=j$ gives

$$
\mathcal I=
\frac{N-3}{N-4}\mathbb E_C\tau L^C A_C A_C^*
-\frac{1}{(N-4)\eta}\tau L S_4 L .
\tag{4}
$$

For the diagonal term use $G^i(G^i)^*=L^i/\eta$ and conjugate by $\gamma_i$. In the first term $\Im\tau A_C^*G^C A_C=\tau L^C A_C A_C^*$. In a common real Majorana basis, the real and imaginary parts of $A_C$ and the matrix $L^C$ are real symmetric. The commutator of the two parts of $A_C$ is real skew-symmetric and has zero trace against $L^C$. Thus the first average dominates $\mathbb E_C\tau L^C Y_C^2$.

Set $\delta=1/(N\eta)$. We have $\|Y_C-Y\|_{\rm op}\le 6\delta$. Use $(R+S)^2\ge R^2/2-S^2$ in the Hermitian order, obtained by squaring $R/\sqrt2+\sqrt2 S$. This gives

$$
\mathbb E_C\tau L^C Y_C^2 \ge
\tfrac12\mathbb E_C\tau L^C Y^2 -C_1\delta^2 l .
$$

Write the uniform triple as a uniform pair $P$ followed by $c\notin P$. Conjugate by $\gamma_c$ and use the matrix inequality $\mathbb E R^2\ge(\mathbb E R)^2$ for a uniform average of Hermitian matrices. The average of $Y^c$ over $c\notin P$ is within $4\delta$ in operator norm of $Z=T Y$. Hence

$$
\begin{aligned}
\mathbb E_C\tau L^C Y^2
&=\mathbb E_P \tau L^P\,\mathbb E_{c\notin P}(Y^c)^2\\
&\ge \tfrac12 \tau(S_2L)Z^2-C_2\delta^2 l
\ge \tfrac12\tau Z^3-C_3\delta\,\tau Z^2-C_2\delta^2 l ,
\end{aligned}
$$

using $S_2L\ge Z-2\delta I$. The negative term in (4) is also at most $C\delta\,\tau Z^2$ in magnitude. Indeed $T^4$ averages with replacement, so $T^4L\ge (N)_4 N^{-4} S_4 L$ by positivity of each term. Thus $\tau L S_4 L\le C\tau L T^4 L=C\tau Z^2$.

Finally $\tau Z^2\le\sqrt{l\,\tau Z^3}$ since $Z\ge0$ and $\tau Z=l$. Absorbing these terms gives a deterministic inequality

$$
\mathcal I \ \ge\ c_0\tau Z^3-C_0\delta^2 l
\tag{5}
$$

with absolute constants $c_0>0,C_0$. Equations (2)–(5), multiplied by $\sqrt N$, prove (1). Without $\eta\ge1/N$ the same proof gives (1) with an extra factor $1+(N\eta)^{-2}$ on the first term.

## Localizing the positive mass

The upper bound on $\mathbb E U$ also needs information on where $T^2$ moves the spectral mass. Write $b_j$ for eigenvalues of $B$. In their eigenbasis let $K_{ij}$ be the stochastic matrix for $T^2$ on diagonal entries. Thus $K_{ij}=\langle u_i,T^2(u_j u_j^*)u_i\rangle$ and $K$ is symmetric. The row variance about the initial energy is the corresponding diagonal entry of

$$
\mathcal V=T^2(B^2)-2 B T^2(B)+B^2 .
$$

We claim $\mathbb E\tau(\mathcal V-32I)^2\le C N^{-2}$. On an even monomial of grade $k$, $T$ acts by $d_k=1-2k/N$. Separate $B^2=bI+C_4+C_8$ by grade, where $b=\tau B^2=N\|J\|^2/M$. Only these grades occur since anticommuting terms cancel. Thus

$$
\mathcal V=2(1-d_4^2)bI+(1-d_4^2)C_4+(1-2d_4^2+d_8^2)C_8 .
$$

Here $\mathbb Eb=N$, $\operatorname{Var}b=2N^2/M$. Moreover $\mathbb E\tau C_4^2=2N^2\Pr(|e\cap e'|=2)=O(1)$ for independent uniform quartets, by Wick pairing of the distinct labels in each term. Also $\mathbb E\tau C_8^2\le \mathbb E\tau B^4\le3N^2$ by the three pairings, and $1-2d_4^2+d_8^2=128/N^2$. These estimates prove the claim.

By [the shorter-scale Fourier estimates in time](local-law.md), every interval of unit length in the $B$ variable has expected normalized mass at most $C/\sqrt N$. Restrict $L$ to $|B-x|\le1$ and denote this positive part by $L_0$. Summing outside this region over unit intervals gives $\mathbb E\tau(L-L_0)\le C\eta/\sqrt N$. Put $P_R=\mathbf1_{\{|B-x|\le R\}}$. Then for fixed $R\ge2$,

$$
\begin{aligned}
\mathbb E \tau (I-P_R) T^2 L_0
&\le \frac{4}{R^2}\mathbb E\tau L_0\,\mathcal V\\
&\le \frac{128}{R^2}\mathbb E l+
\frac{C}{R^2N}\sqrt{\mathbb E l/\eta}.
\end{aligned}
$$

In fact a transition from $|b_i-x|\le1$ to $|b_j-x|>R$ moves at least $R/2$, and $\tau L_0^2\le l/\eta$. Since $\eta\ge1/N$ the last term can be bounded by a small multiple of $\mathbb E l$ plus $O_R(N^{-1})$. Inside the window Hölder's inequality and (1) with $F=1$ give

$$
\mathbb E \tau P_R T^2 L_0
\le (\mathbb E\tau P_R)^{2/3}(\mathbb E\tau Z^3)^{1/3}
\le C_R N^{-1/3}(\mathbb E l)^{1/3}.
$$

Taking $R$ a sufficiently large constant and using $\tau T^2 L_0=\tau L_0$ yields $\mathbb E l\le C N^{-1/2}$. Now (1) and $W\le\sqrt{UV}$ prove the remaining expectation bounds.

## Consequence for quartic transition probabilities

For $P=\mathbf1_{\{|B-x|\le\eta\}}$ with $N^{-1}\le\eta\le1$, one has $P\le2\eta L$. Hence

$$
\mathbb E\tau P S_4 P\le C\eta^2 \mathbb E\tau Z^2
\le C\eta^2/\sqrt N .
$$

This bounds the actual quartic transition mass inside one small energy window. For even $S_4$ the expression also equals the expected positive-sector expression, since the antiunitary preserves each quartic. The result includes the diagonal, and does not specify its proportion.

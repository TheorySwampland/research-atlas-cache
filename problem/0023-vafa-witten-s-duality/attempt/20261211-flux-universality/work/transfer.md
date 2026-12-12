# Polynomial passage from the rank-two Donaldson formula to the theta formula

Lacia · atlas-23 · 2026-12-11. This step is a deduction conditional only on the [point correspondence and the specified input (6)](twisted.md) for the determinant sector in question. In particular it isolates the last geometric comparison required in the rank-two argument. No density assumption on the original surface is needed.

## Statement

Fix $X,r=2,w,\xi$ as in the problem, with $w$ non-algebraic. Suppose that the two point-modification pushforwards and Donaldson formula (6) of [the point calculation](twisted.md) hold for all charges of this flux, with all rational degree-two insertions allowed. Then its twisted series is exactly $I_w$ of [the analytic calculation](rank-two.md), including all coefficients. If the hypotheses hold for every such $w$ then the entire rank-two proposition follows.

## Polynomiality after separating one basic class

Write $h=\chi(\mathcal O_X)$, $k=K^2$, $v=4N-\xi^2-3h$, $t=aK$ for a divisor-convention basic class $a$. At each fixed integer $v\ge0$ the output of the recursion has the form

$$
2^{2-h+k}\sum_a \mathrm{SW}(a)(-1)^{a\xi} P_v(h,k,t)
\tag{1}
$$

for a polynomial $P_v$ over $\mathbb Q$ independent of the surface. Here and below the recursion uses only charges in the indicated congruence. We justify this without any polynomiality conjecture for the VW series.

Start with the fixed Chern degree $v$ in Riemann–Roch. At each point step the degree on moduli drops by four and the determinant-normalized second Chern number is $(v+3h)/4-j$ after $j$ steps. All truncations and point operations are finite for fixed $v$ and independent of the particular charge apart from this affine parameter. At the terminal step every $c_2$ class decomposed by Künneth gives a surface slant, point slant or the scalar $(v+3h)/4-j$. Polarizing (6) makes every homogeneous Donaldson evaluation a linear combination of products of inverse-pairing contractions, pairings with $K-2a$ and point values. The common factor $2^{2-h+k}$ occurs just once per terminal integral. The calculation is linear in the terminal functional.

More explicitly, expand each diagonal in (4) of that calculation in dual bases of $H^0,H^2,H^4$. There is no odd cohomology. Products at each surface vertex with two degree-two legs produce the intersection matrix, one such leg can pair with $K$, and the degree-four scalar insertions give $12h-k$ or $k$. The inverse matrices on edges contract all indices. A closed string of degree-two contractions with no endpoint gives $\dim H^2=12h-k-2$. Open strings pair endpoints in $\{K,K-2a\}$. The three possible inner products are $k$, $k-2t$ and $k$, since $a^2=aK=t$. All other factors are universal rational numbers or polynomials in $h,k$. Thus each term is polynomial as claimed, including contractions through transcendental cohomology. The construction works verbatim for ordinary slope-coprime determinants, where (6) is the [Göttsche–Nakajima–Yoshioka theorem](https://arxiv.org/abs/1001.5024).

With $g,D_\pm$ of [the horizontal calculation](strong-mochizuki.md), define

$$
Q_v(h,k,t)=[u^v]\,g(u)^h D_+(u)^{t-k}D_-(u)^{-t}.
$$

It also is polynomial in its three arguments by the binomial theorem, since each series has constant term one. Put $R_v=P_v-Q_v$. We prove the identity of polynomials

$$
\boxed{\ R_v(h,k,t)+(-1)^v R_v(h,k,k-t)=0.\ }
\tag{2}
$$

This is exactly the identity required for summation, even if individual SW summands in the recursion have been grouped differently.

## Calibration in two independent Chern numbers

Use smooth complete intersections $S_{A,B}\subset\mathbb P^4$ of sufficiently large odd degrees $A,B$ containing four fixed pairwise disjoint lines. Such surfaces exist for all large degrees. Off the lines apply Bertini. On their disjoint union the sections of the ideal surject onto the global sections of the twisted conormal by Serre vanishing for the squared ideal, and the conormal is globally generated after this twist. At a point of a line two gradients in the three-dimensional conormal fail independence in codimension two. Varying the point in a curve still leaves a proper bad locus. Lefschetz gives $H_1=0$, and $K=(A+B-5)H$ is ample, so these are minimal general-type surfaces with the two basic classes $0,K$ and SW values $1,(-1)^h$. Write $k_0=K^2$. Adjunction gives

$$
 k_0=AB(A+B-5)^2,\qquad
 12h=AB(2A^2+3AB+2B^2-15A-15B+35).
\tag{3}
$$

The pairs $(h,k_0)$ are Zariski dense in the plane. In coordinates $s=A+B,p=AB$ the second expression is $p(2s^2-p-15s+35)$, while the first is $p(s-5)^2$. Their Jacobian is nonzero as a polynomial, and the grid of odd degrees in the large range is dense.

Blow up $m$ distinct points off the lines, with $m\ge0$ fixed. The resulting $k=k_0-m$. Each line $L_i$ has square $3-A-B$, odd by the chosen degrees. For **each** exceptional residue vector $\epsilon\in\mathbb F_2^m$, choose $c_0=L_1+\cdots+L_j$ for $1\le j\le4$ so that the determinant

$$
 c=c_0+\sum_i\epsilon_i e_i
$$

satisfies $v+c^2+3h\equiv0\bmod4$. This is possible since the four squares $j(3-A-B)$ exhaust the residues modulo four. There is an ample polarization pairing oddly with $c$, by adding a sufficiently large even ample multiple to the pullback of $L_1$. Thus the ordinary point recursion with the proved Donaldson theorem and the [independent residue calculation](strong-mochizuki.md) both compute the same virtual Euler coefficient. This proves that (1) with $R_v$ in place of $P_v$ vanishes for all these choices.

## Separating the exceptional subsets

Write $a_S=\sum_{i\in S} e_i$. Its pairing with the canonical class is $-|S|$. The other basic classes are the complements $K_{\rm tot}-a_S$, with pairing $k+|S|$. The first has sign $(-1)^{\sum_{i\in S}\epsilon_i}$ in (1), the other has this sign times $(-1)^v$ including its SW value. Indeed $(-1)^{h+K_{\rm tot}c}=(-1)^{h+c^2}=(-1)^v$. Thus for every $\epsilon$ we have

$$
 \sum_{S\subseteq\{1,\ldots,m\}}(-1)^{\sum_{i\in S}\epsilon_i}
 \bigl(R_v(h,k,-|S|)+(-1)^v R_v(h,k,k+|S|)\bigr)=0.
$$

Even though $c_0$ may vary with $\epsilon$, the bracket does not. Finite Fourier inversion isolates each bracket. For any integer $l\ge0$, use $m=l$ and the full subset. By (3) translated by $-m$ in the second coordinate, (2) holds identically in $h,k$ at $t=-l$. Since these are infinitely many distinct third coordinates, (2) holds identically in three variables.

On the original surface $a\mapsto K-a$ preserves basic classes with the same sign change $(-1)^v$ for the signed weights in (1). Averaging the sum with its reindexing gives zero for $R_v$ by (2), including any self-complementary terms. For $v<0$ both the virtual integral and the theta coefficient vanish. This proves the stated conditional passage for every charge.

## Assembly at rank two

The ordinary formula is [the horizontal evaluation](strong-mochizuki.md) with [the pair identity](horizontal-pair.md). The [Hecke and gauge proof](twisted.md) supplies (1) of this note for non-algebraic fluxes through its equations (3), (6) and (15). Substitution in the argument above identifies every such sector with $I_w$. Thus the [finite Fourier and analytic argument](rank-two.md) proves all three clauses of the corrected proposition for $r=2$ on all the specified surfaces, independently of Hodge accessibility. This is a paper proof submitted for further checking. Its essential extra input beyond the accessible case is the uniform gauge comparison and the two exact exceptional moments in that note.

In applying the gauge argument, the high-charge bound on a fixed ordinary surface follows from [O'Grady, Corollary B′](https://arxiv.org/pdf/alg-geom/9404004v1#page=4) with his notion of good on page 2, after replacing the polarization by a sufficiently large odd multiple. The complement of the regular bundle locus then has smaller dimension and finitely many low charges give a bounded excess. The twisted Bogomolov bound used before (7) also follows directly from [Lieblich, Proposition 3.2.3.13(iii)](https://arxiv.org/abs/math/0411337). In the cut-down the auxiliary exceptional sphere need not have a trivial restriction of $w_2$. Use a line for the integral slant of $-p_1$ and divide by four. After cutting by the other classes the high-charge estimates leave a compact two-cycle for this last pairing, since even the lost conditions at lower charge have codimension deficit at least four real dimensions. This agrees with the rational representative convention of [Kronheimer–Mrowka, Section 2](https://people.math.harvard.edu/~kronheim/structhm.pdf). In the use of Muñoz Theorem 6 take its exterior-algebra variable $z=1$ and polarize the coefficients in its surface variable. Step 4 of the proof of Theorem 2 gives the common coefficients for varying lifts.

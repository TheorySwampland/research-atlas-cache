# Generic injection of the symplectic-line base block

Date: 2026-10-27. Source snapshot: 6a5d7c246b392972ddbc4c51fea1fe70cc464d35.

Status: a uniform generic injection theorem for every integer $s\ge2$, with a complete actual-tensor argument below. It removes the constant $\mathcal O(1)$-block in the [symplectic-line reduction](symplectic-line-pencil.md) of the four-coefficient socle problem. The remaining actual linear pencil still has to be shown to have no kernel of polynomial degree at most one. This theorem does not prove four-coefficient levelness or RC. No finite exterior instance, enumeration, or numerical rank certificate was used.

## Statement

Let $V$ be symplectic of dimension
$$
N=6s+2,\qquad n=N/2=3s+1,\qquad s\ge2,
$$
with Lefschetz form $L$. Set
$$
D=L^s,\qquad F=\Lambda V/(D).
$$
Its top degree is $4s$, with
$$
F_{4s}=L^{s-1}P^{2s+2}_L.
$$
Let the four actual coefficients range independently over
$$
\alpha\in\Lambda^{2s+1}V,\qquad
\beta_1,\beta_2\in\Lambda^{2s+2}V,\qquad
\gamma\in\Lambda^{2s+3}V.
$$

**Theorem.** On a nonempty Zariski-open subset of this full coefficient space, the map
$$
\boxed{
\begin{aligned}
\mathcal C_{\alpha,\beta_1,\beta_2,\gamma}:\quad&
\Lambda^{2s-1}V\oplus
(\Lambda^{2s-2}V)^{\oplus2}\oplus
\Lambda^{2s-3}V
\longrightarrow F_{4s},\\
&(x,y_1,y_2,z)\longmapsto
\alpha x+\beta_1y_1+\beta_2y_2+\gamma z
\end{aligned}}
\tag{1}
$$
is injective.

The proof adapts the invariant tensor method of the source's [joint strong-symbol theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-joint-strong-symbol-socle.md). The dimension, target primitive parity, source degrees, and last-channel transport shape differ; all are checked here.

## Effective coefficient space

Multiples of $D$ vanish in (1). Thus the exact coefficient spaces are
$$
\mathcal A=\Lambda^{2s+1}V/(DV),\quad
\mathcal B=\Lambda^{2s+2}V/(D\Lambda^2V),\quad
\mathcal G=\Lambda^{2s+3}V/(D\Lambda^3V).
\tag{2}
$$
The two $\mathcal B$ slots are independent copies. Multiplication by $D$ is injective in degrees one, two, and three, because $r+s\le3s+1$ in this range.

Write $P^r=P_L^r(V)$, and remove $L^{s-1}$ from the top target to obtain the irreducible symplectic representation
$$
T=P^{2s+2}.
$$
The complete primitive decompositions in (2) are
$$
\begin{aligned}
\mathcal A&=\bigoplus_{i=1}^{s}L^{s-i}P^{2i+1},\\
\mathcal B&=\bigoplus_{i=2}^{s+1}L^{s+1-i}P^{2i},\\
\mathcal G&=\bigoplus_{i=2}^{s+1}L^{s+1-i}P^{2i+1}.
\end{aligned}
\tag{3}
$$
The source decompositions are
$$
\begin{aligned}
X&=\Lambda^{2s-1}V=\bigoplus_{j=0}^{s-1}L^{s-1-j}P^{2j+1},\\
Y&=\Lambda^{2s-2}V=\bigoplus_{j=0}^{s-1}L^{s-1-j}P^{2j},\\
Z&=\Lambda^{2s-3}V=\bigoplus_{j=0}^{s-2}L^{s-2-j}P^{2j+1}.
\end{aligned}
\tag{4}
$$

Every coefficient summand in (3) is effective. No lowest primitive slot is silently retained after it becomes inactive.

## Exact primitive support

The nonzero coupling conditions into $T$ are
$$
\begin{array}{c|c|c|c}
\text{channel}&\text{coefficient index}&\text{source index}&\text{support}\\
\hline
\mathcal A\otimes X&1\le i\le s&0\le j\le s-1&i+j\ge s\\
\mathcal B\otimes Y&2\le i\le s+1&0\le j\le s-1&i+j\ge s+1\\
\mathcal G\otimes Z&2\le i\le s+1&0\le j\le s-2&i+j\ge s
\end{array}
\tag{5}
$$

Necessity follows from primitive degree: a product cannot have primitive degree exceeding the sum of the two primitive input degrees.

For sufficiency, let the two primitive degrees be $c_0,d_0$, and put
$$
h=\frac{c_0+d_0-(2s+2)}2.
$$
In the three channels this is respectively $i+j-s$, $i+j-s-1$, and $i+j-s$. Every index pair in (5) satisfies
$$
0\le h\le \min(c_0,d_0),\qquad
r=s-1-h\ge0.
\tag{6}
$$
The total Lefschetz exponent of the two input summands is exactly $r$.

Choose a primitive source monomial on $d_0$ different Darboux pair indices. Choose the coefficient monomial with the opposite Darboux vector on exactly $h$ of those indices and all its other generators on fresh indices. Both monomials are primitive. Their product consists of $h$ full pairs and a primitive singleton monomial $\eta$ of degree $2s+2$.

The union uses $2s+2+h$ pair indices, leaving exactly
$$
(3s+1)-(2s+2+h)=s-1-h=r
$$
unused pair indices. Multiplying by the prescribed $L^r$ completes those unused pairs. The resulting product is a nonzero multiple of $L^{s-1}\eta$, so its top primitive projection is nonzero. This proves all the sufficiency claims in (5), including the highest odd coefficient primitive summand.

For the first channel use coefficient index $k=s+1-i$ and source index $j'=j+1$. For the second use $k=s+2-i$ and $j'=j+1$. Both become the square triangle
$$
1\le k\le j'\le s.
\tag{7}
$$
For the last channel, $k=s+1-i$ and $j'=j+1$ give the rectangular staircase
$$
0\le k\le s-1,\qquad 1\le j'\le s-1,\qquad k\le j'.
\tag{8}
$$
In particular, the first source summand in (8) has two available coefficient summands.

## Dimension order and positive balancing

For $d\le n$, the primitive dimension ratio is
$$
\frac{\dim P^d}{\dim P^{d-2}}
=
\frac{N-2d+2}{N-2d+6}
\frac{(N-d+4)(N-d+3)}{d(d-1)}.
\tag{9}
$$
The right side decreases with $d$ where it is positive. At $d=2s+2$, it equals
$$
\frac{2s(4s+3)}{(s+2)(2s+1)}>1.
\tag{10}
$$
Thus source dimensions strictly increase in the order $j'$, and coefficient dimensions strictly decrease in the reversed order $k$, for both square channels.

For the highest odd coefficient in the last channel, the endpoint ratio is
$$
\frac{\dim P^{2s+3}}{\dim P^{2s+1}}
=
\frac{(s-1)(4s+3)(2s+1)}
{(s+1)^2(2s+3)}.
\tag{11}
$$
It exceeds one for $s\ge3$, because the numerator minus the denominator is
$$
6s^3-5s^2-15s-6
=6(s-3)^3+49(s-3)^2+117(s-3)+66>0.
$$
At $s=2$, the last channel has one source summand and two active coefficient summands, so every pair of positive coefficient masses is transportable to that single source. No monotonicity is needed at this endpoint.

For each channel prescribe source mass equal to its irreducible dimension, and coefficient mass equal to
$$
\frac{\dim(\text{whole source})}{\dim(\text{whole coefficient})}
\times\dim(\text{coefficient irreducible}).
\tag{12}
$$
The total masses agree.

For a square support (7), every proper source prefix has a fraction of the source mass strictly less than $r/s$; the corresponding coefficient prefix has a fraction strictly greater than $r/s$. These are the strict transport inequalities.

For the rectangular support (8), a source prefix of length $r$, $1\le r\le s-2$, can use the coefficient prefix of length $r+1$. The source mass fraction is less than $r/(s-1)$, while the coefficient fraction exceeds $(r+1)/s$. Since
$$
\frac r{s-1}<\frac{r+1}s\qquad(r<s-1),
\tag{13}
$$
the required strict inequalities hold here as well. Nested supports reduce all subset transport conditions to these prefix conditions. They guarantee a feasible transport with positive mass on every supported block.

Take invariant Hermitian metrics on all irreducible summands. Each nonzero tensor block has a positive squared norm. Minimize relative entropy over the transport polytope with marginals (12). Strict feasibility makes the minimizer positive; its Lagrange-multiplier form rescales each block by a coefficient factor times a source factor. Therefore it is realized by invertible metric rescalings on the actual coefficient and source summands.

After this rescaling, each channel has source Gram operator equal to the identity and coefficient Gram operator equal to the source/coefficient dimension ratio times the identity. The common target Gram is scalar by irreducibility of $T$. These rescalings preserve the actual coefficient family up to invertible linear coordinate changes; they do not replace each block by an independently selectable matrix.

## Uniform Gram bound

Set
$$
\begin{aligned}
u&=\binom N{2s-1},&
v&=\binom N{2s-2},&
w&=\binom N{2s-3},\\
a_0&=\binom N{2s+1}-N,&
b_0&=\binom N{2s+2}-\binom N2,&
g_0&=\binom N{2s+3}-\binom N3,\\
\tau&=\binom N{2s+2}-\binom N{2s}.&&&
\end{aligned}
\tag{14}
$$
The four-channel balanced tensor has
$$
G_{\rm source}=I,\qquad
G_{\rm coefficient}=
\operatorname{diag}\!\left(\frac u{a_0},\frac v{b_0},
\frac v{b_0},\frac w{g_0}\right),
\qquad
G_{\rm target}=\frac{u+2v+w}{\tau}I.
\tag{15}
$$
There are no cross Gram terms between the two equal-degree coefficient slots, because they and their corresponding source slots are independent orthogonal summands.

All three coefficient ratios are strictly below $1/4$.

First,
$$
\frac{a_0}{u}=4+\frac3s-\frac Nu>4,
$$
because $u\ge\binom N2$ and $2/(N-1)<3/s$.

Second, $v\ge\binom N2$, and the four successive binomial ratios from degree $2s-2$ to $2s+2$ are all at least $3/2$. Hence
$$
\frac{b_0}{v}
\ge\left(\frac32\right)^4-1
=\frac{65}{16}>4.
$$

Third, $N\ge14$ and $5\le2s+1\le2s+3\le N/2$ give
$$
\frac{\binom N3}{\binom N{2s+3}}
\le
\frac{\binom N3}{\binom N5}
=
\frac{20}{(N-3)(N-4)}
\le\frac2{11}.
$$
The four binomial ratios from degree $2s-3$ to $2s+1$ are at least two. Thus
$$
\frac{g_0}{w}
\ge\frac9{11}
\frac{\binom N{2s+3}}{\binom N{2s-3}}
\ge\frac9{11}\,16>4.
$$

The target ratio simplifies exactly to
$$
\frac{u+2v+w}{\tau}
=
\frac{(3s+2)(2s+1)}
{(4s+5)(4s+3)}
=
\frac38-
\frac{40s+29}{8(4s+5)(4s+3)}
<\frac38.
\tag{16}
$$
Consequently,
$$
\boxed{
\theta_s=
\max\!\left(\frac u{a_0},\frac v{b_0},\frac w{g_0}\right)
+\frac{u+2v+w}{\tau}
<\frac58<1
\qquad(s\ge2).}
\tag{17}
$$

## Actual coefficient incidence

For completeness, the three-slot criterion used with (17) has a short proof.

Let a bilinear tensor $m:A\otimes B\to T$ have source Gram $G_B=I$, coefficient Gram $G_A\le\alpha I$, and target Gram $G_T\le\beta I$, with $\alpha+\beta<1$. For a source $b$, denote the rank of $m(-,b):A\to T$ by $r$.

On a smooth conic rank stratum $Z\subset B\setminus\{0\}$, let $K_b\subset A$ be this map's kernel and $L_b\subset T$ its image. Differentiating a local section of $K_b$ in a source tangent direction gives
$$
m(K_b,T_bZ)\subseteq L_b.
$$
The tensor component supported on
$K_b\otimes T_bZ\otimes L_b^\perp$ therefore vanishes. Orthogonal slot projections commute. Bounding the remaining component by the sum of the coefficient-complement and target-image components gives
$$
\dim Z
=\|P_{T_bZ}m\|^2
\le \alpha\,\operatorname{codim}K_b+\beta\,\dim L_b
=(\alpha+\beta)r.
\tag{18}
$$
For fixed projective $b$, the equation $m(a,b)=0$ imposes $r$ independent linear conditions on $a$. Projectivizing $Z$ subtracts one dimension, so its bad incidence has dimension at most
$$
\dim A-r+\dim Z-1<\dim A.
$$
Finite smooth rank stratification proves that a generic coefficient $a$ has no nonzero source kernel. Properness of projection over $\mathbb P(B)$ makes the good condition Zariski open.

Apply this lemma to the actual balanced tensor of (1). Equation (17) proves generic injectivity on the exact coefficient quotient space (2). Pulling this open back along the surjection from the full exterior coefficient space proves the theorem as stated.

## Consequence for the four-coefficient line reduction

Return to the four-coefficient quotient on a symplectic space $U$ of dimension $6s+4$, and fix a nondegenerate symplectic two-plane $A\subset U$. Its projective line is $\ell=\mathbb P(A)$; write $U=V\oplus A$.

On $\ell$, the bundle presentation of the penultimate socle has
$$
\mathcal X|_\ell\simeq
\mathcal O(1)^C\oplus\mathcal O^{A_0-C},
\qquad
\mathcal T|_\ell\simeq\mathcal O(1)^B,
$$
where
$$
A_0=\binom{6s+5}{2s}-1,\quad
B=\binom{6s+2}{2s+2}-\binom{6s+2}{2s},\quad
C=\binom{6s+4}{2s-1}.
$$
The constant $\mathcal O(1)^C$-block is exactly (1), using the restrictions of the four coefficients to $V$. These restrictions are independent and surjective maps from the full four-coefficient parameter space. The theorem therefore makes this block injective on a nonempty coefficient open.

This open intersects the inherited original top-injection open, since both are nonempty opens in the same irreducible full coefficient space. A maximal base-block minor nonzero at one fixed symplectic two-plane remains nonzero on a nonempty open of symplectic two-planes for each coefficient tuple in a suitable open. Thus the reduction is available on general symplectic lines, not only at an isolated specially chosen line.

After eliminating the constant block, the actual remaining morphism is a linear pencil
$$
\mathcal O_\ell^{A_0-C}\longrightarrow
\mathcal O_\ell(1)^{B-C}.
\tag{19}
$$
Its entries depend on the first coefficient layers and on the quotient by the same actual base image. No independent generic-pencil model is substituted.

The absence of degree-at-most-one polynomial kernel vectors of (19) would remove the corresponding $H^0(\mathcal K|_\ell(1))$, and a general-line argument would then remove the global penultimate socle. That pencil statement is still open. The present theorem removes only the formerly unproved constant-block injection from this route.


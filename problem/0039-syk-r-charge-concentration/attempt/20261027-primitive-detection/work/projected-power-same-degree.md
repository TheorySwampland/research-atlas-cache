# Same-degree highest-weight multiplicities for the actual rectangle operator

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This note establishes a family of linearly independent actual images in one highest-weight degree. Its dimension grows linearly with the source parameter. All arguments are symbolic in the parameters; no finite-parameter enumeration or numerical rank certificate is used.

## 1. Operator, inputs and statement

Put $n=p-1\ge1$ and $D=n(n+1)$. The source consists of symmetric polynomials in $p=n+1$ variables $X$, with degree at most $n$ in each individual variable. Retain the [actual fixed operator](projected-power-rectangle-operator.md)

$$
\Psi_pP(Y)=\sum_{r=0}^{n}\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}[x^r]P(Y,x),
\qquad |Y|=n.
\tag{1}
$$

For a univariate polynomial $f$ of degree at most $n$, abbreviate the moment functional in (1) by

$$
\mathcal L_Y[f]=\sum_{r=0}^n\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}[x^r]f(x).
\tag{2}
$$

For any finite alphabet $Z$, define

$$
\mathfrak D_s(Z)=\sum_{\substack{I\subseteq Z\\|I|=s}}\Delta(Z_I)^2,
$$

where subsets are taken among positions, so multiplicities are retained. On the $p$-variable source let

$$
H(X)=\mathfrak D_2(X)
=p\sum_iX_i^2-\left(\sum_iX_i\right)^2
=C_2(X).
\tag{3}
$$

Both $\mathfrak D_s$ and $H$ are symmetric and translation-invariant.

Fix an **even** nonnegative integer $d$. Define the finite index set

$$
\mathcal I_{n,d}=
\left\{(k,a):
k\ge2,\quad a\ge1,\quad
ak(k+1)\le d,\quad
d-ak(k-1)\le n
\right\}.
\tag{4}
$$

For $(k,a)\in\mathcal I_{n,d}$ put

$$
\ell_{k,a}=\frac{d-ak(k+1)}2\in\mathbb Z_{\ge0},
\qquad
P_{k,a;d}(X)=\mathfrak D_{k+1}(X)^aH(X)^{\ell_{k,a}}.
\tag{5}
$$

The total degree of (5) is $d$, while its separate degree is at most

$$
2ak+2\ell_{k,a}=d-ak(k-1)\le n.
\tag{6}
$$

Thus every polynomial in (5) lies in the actual source and is a highest-weight vector in degree $d$.

**Theorem.** The family

$$
\boxed{
\{\Psi_pP_{k,a;d}:(k,a)\in\mathcal I_{n,d}\}
\text{ is linearly independent.}
}
\tag{7}
$$

Consequently $\Psi_p$ is injective on the specified highest-weight subspace

$$
\mathcal H_{n,d}
=\operatorname{span}\{P_{k,a;d}:(k,a)\in\mathcal I_{n,d}\},
\qquad
\dim\mathcal H_{n,d}=R_{n,d}:=|\mathcal I_{n,d}|.
\tag{8}
$$

The proof has two triangular steps. The number of distinct output values separates different $k$. For a fixed $k\ge3$, a collision of output values separates different $a$ by their exact orders of vanishing. For $k=2$, output multiplicities supply a different triangular evaluation.

## 2. Exact evaluation at a prescribed number of distinct values

Suppose the output alphabet $Y$ has exactly $k$ distinct values $u_1,\ldots,u_k$, with positive integer multiplicities $m_1,\ldots,m_k$ summing to $n$. Let

$$
Q_u(x)=\prod_{i=1}^k(x-u_i).
$$

Every nonzero $(k+1)$-subset of $(Y,x)$ must contain the appended position $x$ and one position of each distinct value. Therefore

$$
\boxed{
\mathfrak D_{k+1}(Y,x)
=\left(\prod_{i=1}^km_i\right)\Delta(u)^2Q_u(x)^2.
}
\tag{9}
$$

It follows that

$$
\boxed{
\Psi_pP_{k,a;d}(Y)
=\left(\prod_{i=1}^km_i\right)^a\Delta(u)^{2a}
\mathcal L_Y\!\left[Q_u(x)^{2a}H(Y,x)^{\ell_{k,a}}\right].
}
\tag{10}
$$

The polynomial inside the functional has degree $2ak+2\ell_{k,a}\le n$, exactly as required by (2).

If $Y$ instead has at most $k-1$ distinct values, then $(Y,x)$ has at most $k$ distinct values. In that case

$$
\mathfrak D_{k+1}(Y,x)=0,
\qquad
\Psi_pP_{k,a;d}(Y)=0.
\tag{11}
$$

These are identities for the actual polynomial (1), including at repeated output coordinates. They do not assert that repeated physical weight configurations are admissible. A symbolic identity on an output stratum is used only to prove polynomial image independence; the established distinct-weight evaluation theorem subsequently transfers that result to the original rectangle restriction.

## 3. The exact two-value moment identity

Let $Y=0^{M_0}\sqcup1^{M_1}$, where $M_0+M_1=n$. Define the falling factorial by

$$
(v)_{\downarrow r}=v(v-1)\cdots(v-r+1),
\qquad (v)_{\downarrow0}=1.
$$

For nonnegative integers $r,s$ with $r+s\le n$,

$$
\boxed{
\mathcal L_Y[x^r(1-x)^s]
=\frac{(2M_1)_{\downarrow r}(2M_0)_{\downarrow s}}
{(2n)_{\downarrow(r+s)}}.
}
\tag{12}
$$

One direct derivation uses the symmetric multiaffine polarization of a polynomial in $2n$ positions. The polarization of $x^j$ evaluates at the duplicated binary alphabet to

$$
\frac{\binom{2M_1}{j}}{\binom{2n}{j}}
=\frac{(2M_1)_{\downarrow j}}{(2n)_{\downarrow j}},
$$

which is the moment in (2). The polarization of $x^r(1-x)^s$ is the average, over ordered distinct positions, of the product of $r$ selected binary entries and $s$ selected complements. Its nonzero summands choose the first positions from the $2M_1$ ones and the latter positions from the $2M_0$ zeros, yielding (12). Equivalently, expanding $(1-x)^s$ gives the same finite falling-factorial identity.

In particular, (12) is nonnegative. It is strictly positive precisely when

$$
r\le2M_1,\qquad s\le2M_0.
\tag{13}
$$

This is a statement for the displayed Bernstein products and the exact binary moment functional. No positivity of the general univariate moment sequence is assumed.

For this same binary alphabet, formula (3) gives

$$
\begin{aligned}
H(Y,x)
&=nx^2-2M_1x+M_1(M_0+1)\\
&=M_0(M_1+1)x^2
+2M_0M_1x(1-x)
+M_1(M_0+1)(1-x)^2.
\end{aligned}
\tag{14}
$$

When $M_0,M_1>0$, all three Bernstein coefficients in (14) are strictly positive. Thus, for every $\ell\ge0$,

$$
H(Y,x)^\ell
=\sum_{j=0}^{2\ell}b_jx^j(1-x)^{2\ell-j},
\tag{15}
$$

where every $b_j>0$; for $\ell=0$ this means only $b_0=1$.

## 4. Fixed $k\ge3$: distinct exact collision orders

Fix $k\ge3$ for which (4) admits some $a$. In particular (6) implies $2k\le n$. Set

$$
M_0=\lfloor n/2\rfloor,\qquad
M_1=\lceil n/2\rceil,
$$

and choose multiplicities, independently of $a$, by

$$
m_1=M_0,\qquad
m_2=M_1-k+2,\qquad
m_i=1\quad(3\le i\le k).
\tag{16}
$$

They are positive and sum to $n$. Introduce a formal parameter $\varepsilon$ and distinct values over $\mathbb C(\varepsilon)$ by

$$
u_1(\varepsilon)=0,\qquad
u_i(\varepsilon)=1+(i-2)\varepsilon\quad(2\le i\le k).
\tag{17}
$$

Let $Y_\varepsilon$ have these values and the multiplicities (16). At $\varepsilon=0$ it becomes the binary alphabet with multiplicities $M_0,M_1$, while

$$
Q_{u(0)}(x)=x(x-1)^{k-1}.
$$

For every allowed $a$, write $\ell=\ell_{k,a}$. The residual moment factor in (10), after specializing $\varepsilon=0$, is

$$
\mathcal L_{Y_0}
\left[x^{2a}(1-x)^{2a(k-1)}H(Y_0,x)^\ell\right].
\tag{18}
$$

Use (15). Its $j$th term has positive coefficient and exponents

$$
r=2a+j,\qquad
s=2a(k-1)+2\ell-j.
$$

Their sum is $2ak+2\ell\le n$, and both exponents are at least two. Hence

$$
r,s\le n-2,
\qquad
2M_0\ge n-1,\quad 2M_1\ge n.
$$

All inequalities in (13) hold strictly within the available capacities. Every term of (18) is therefore strictly positive, so the residual moment factor has a nonzero constant term as a polynomial in $\varepsilon$.

On the other hand, the Vandermonde factor in (10) satisfies

$$
\Delta(u(\varepsilon))^2
=\varepsilon^{(k-1)(k-2)}
\Delta(0,1,\ldots,k-2)^2
\prod_{i=2}^k(1+(i-2)\varepsilon)^2.
\tag{19}
$$

Consequently the restriction of the actual image has **exact** order

$$
\boxed{
\operatorname{ord}_{\varepsilon=0}
\Psi_pP_{k,a;d}(Y_\varepsilon)
=a(k-1)(k-2).
}
\tag{20}
$$

For fixed $k\ge3$, these orders are distinct as $a$ varies. A nonzero linear combination has the nonzero leading term belonging to its smallest occurring $a$. Thus the images for this fixed $k$ are linearly independent already after restriction to the stratum with exactly $k$ distinct values.

## 5. Fixed $k=2$: multiplicities give the triangular evaluation

For $k=2$, formula (20) has zero slope, so a separate argument is needed. Write $\ell_a=(d-6a)/2$ and use the binary alphabet

$$
Y_m=0^{n-m}\sqcup1^m,
\qquad 1\le m<n.
$$

Formula (9) becomes

$$
\mathfrak D_3(Y_m,x)=m(n-m)x^2(1-x)^2.
$$

It follows that

$$
\Psi_pP_{2,a;d}(Y_m)
=[m(n-m)]^a
\mathcal L_{Y_m}
\left[x^{2a}(1-x)^{2a}H(Y_m,x)^{\ell_a}\right].
\tag{21}
$$

Every Bernstein term inside (21) has $x$ exponent at least $2a$. If $m<a$, its capacity in (12) is only $2m$, so

$$
\boxed{\Psi_pP_{2,a;d}(Y_m)=0\quad\text{if }m<a.}
\tag{22}
$$

For the diagonal specialization $m=a$, only the term of $x$ exponent exactly $2a$ survives. Its exact value is

$$
\boxed{
\begin{aligned}
\Psi_pP_{2,a;d}(Y_a)
={}&[a(n-a)]^a[a(n-a+1)]^{\ell_a}\\
&{}\times
\frac{(2a)_{\downarrow2a}
(2n-2a)_{\downarrow(2a+2\ell_a)}}
{(2n)_{\downarrow(4a+2\ell_a)}}
>0.
\end{aligned}
}
\tag{23}
$$

All factors are defined and positive: the source condition gives $4a+2\ell_a\le n$, so $a\le n/4<n$, and

$$
2a+2\ell_a\le n-2a\le2n-2a.
$$

Take the allowed $a$ values in increasing order and use rows $m=a$ in the same order. Equations (22)-(23) give a triangular matrix with nonzero diagonal. Hence the $k=2$ images are linearly independent on the two-distinct-value stratum. This is a closed-form triangular identity for every admissible $n,d$, not a parameter search or a finite-instance rank computation.

## 6. Combining the strata proves the theorem

Suppose a linear relation among the images in (7) exists. Let $k_0$ be the least $k$ with a nonzero coefficient in the relation. Restrict to an output alphabet with exactly $k_0$ distinct values. By (11), every term with $k>k_0$ vanishes identically. There are no nonzero terms with $k<k_0$ by the choice of $k_0$.

The remaining relation is among the fixed-$k_0$ images. Section 4 rules it out for $k_0\ge3$, and Section 5 rules it out for $k_0=2$. This proves (7).

## 7. Exact multiplicity count and a linearly growing degree

For fixed $k\ge2$, define

$$
A_+(k,d)=\left\lfloor\frac{d}{k(k+1)}\right\rfloor,
\qquad
A_-(k,n,d)=
\max\left\{1,\left\lceil\frac{d-n}{k(k-1)}\right\rceil\right\}.
$$

Let

$$
K(d)=\left\lfloor\frac{\sqrt{4d+1}-1}{2}\right\rfloor.
$$

The exact dimension proved in (8) is

$$
\boxed{
R_{n,d}
=\sum_{k=2}^{K(d)}
\max\{0,A_+(k,d)-A_-(k,n,d)+1\}.
}
\tag{24}
$$

Empty sums are zero. The source conditions automatically exclude $k>n/2$, because they imply $2ak\le n$.

Now choose the even degree

$$
d_n=2\lfloor n/2\rfloor.
\tag{25}
$$

Since $d_n\le n$, every lower bound $A_-$ equals one, and

$$
\boxed{
R_{n,d_n}
=\sum_{k\ge2}
\left\lfloor\frac{d_n}{k(k+1)}\right\rfloor.
}
\tag{26}
$$

Only finitely many terms are nonzero. For $d=d_n>0$, put $M=\lfloor\sqrt d\rfloor$. Terms with $k>M$ vanish. Applying $\lfloor t\rfloor\ge t-1$ and telescoping $1/[k(k+1)]=1/k-1/(k+1)$ gives

$$
\begin{aligned}
R_{n,d}
&\ge\frac d2-\frac{d}{M+1}-M+1\\
&>\frac d2-2\sqrt d+1.
\end{aligned}
\tag{27}
$$

Also $R_{n,d}\le d/2$. In particular,

$$
\boxed{
R_{n,d_n}=\frac n2+O(\sqrt n),
\qquad
R_{n,d_n}\ge\frac{n-1}{2}-2\sqrt n.
}
\tag{28}
$$

The signed asymptotic estimate means that the difference from $n/2$ is bounded in absolute value by a constant times $\sqrt n$; (27) is the explicit lower bound. For $n\ge4$, the degree $d_n$ lies above the previously proved full low-degree band $b=\lceil(n+1)/2\rceil$. Thus (26) supplies a growing actual highest-weight multiplicity in a degree outside that band, whenever the index set is nonempty.

## 8. Rank consequence and overlap with the previous detected submodule

The [established propagation lemma](projected-power-string-injection.md) uses the exact identity $e_Y\Psi_p=\Psi_pe_X$. Applied to the highest-weight subspace (8), it makes $\Psi_p$ injective on the whole source submodule generated by $\mathcal H_{n,d}$, whose dimension is

$$
\boxed{(D-2d+1)R_{n,d}.}
\tag{29}
$$

Different highest degrees can be combined using that same lemma. For $d\le b$, the previously proved complete highest-weight space already contains these inputs, so (29) should not be added to that existing full contribution. Above $b$, the previous construction selected at most one non-kernel highest line at each degree in its explicit detected-degree set $\mathcal E_n^{\mathrm{old}}$.

Thus a safe updated degreewise multiplicity is

$$
\max\left\{
\mathbf 1_{d\in\mathcal E_n^{\mathrm{old}}},\ R_{n,d}
\right\}
\quad(d>b,\ d\text{ even}),
\tag{30}
$$

and the old multiplicity for odd $d$. This is obtained by choosing the larger of the known detected subspaces in each degree. No independence between an old line and the new subspace is presumed, and a literal inclusion of the old chosen submodule is not needed.

In particular, $d_n\le n$ was already among the previously detected single-line degrees. Replacing that one line by the space (8) increases the certified rank lower bound by at least

$$
\boxed{
(D-2d_n+1)\max\{R_{n,d_n}-1,0\}.
}
\tag{31}
$$

The [actual rectangle action and its injective evaluation map](projected-power-rectangle-operator.md) hold for every pairwise-distinct weight configuration. Hence (29)-(31) transfer to uniform rank lower bounds for that rectangle restriction at every such configuration. Full rectangle injectivity, the remaining highest-weight multiplicity spaces, and determinant nonvanishing remain unresolved.


## Extension within the sixth batch

The [subdiscriminant-algebra theorem](projected-power-subdiscriminant-algebra.md) extends the family above to all allowed products of subdiscriminants and $H$ containing at least one subdiscriminant of index at least three. Its proof uses the same exact binary capacity identity together with weighted-subdiscriminant leading monomials. It contains the family proved here, so the larger multiplicity count replaces this count rather than being added to it.

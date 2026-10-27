# Independent images of subdiscriminant monomials

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This extends the [same-degree multiplicity theorem](projected-power-same-degree.md) from a single powered subdiscriminant times $C_2$ to arbitrary products of subdiscriminants, subject to the actual source bound. It yields an explicit stretched-exponential lower bound for the detected highest-weight multiplicity in a degree above the established low-degree band. The pure $C_2$ power is not included in the new independence statement.

## 1. Exact operator and the monomial family

Put $n=p-1\ge1$ and $D=n(n+1)$. The source consists of symmetric polynomials in $p=n+1$ variables $X$, separately of degree at most $n$. The [actual operator](projected-power-rectangle-operator.md) is

$$
\Psi_pP(Y)=\mathcal L_Y[P(Y,x)],\qquad |Y|=n,
$$

$$
\mathcal L_Y[f]
=\sum_{r=0}^n\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}[x^r]f(x).
\tag{1}
$$

For any finite alphabet $Z$, with subsets counted among its positions, put

$$
\mathfrak D_j(Z)=\sum_{\substack{I\subseteq Z\\|I|=j}}\Delta(Z_I)^2.
$$

On the source let

$$
H(X)=\mathfrak D_2(X)
=p\sum_iX_i^2-\left(\sum_iX_i\right)^2=C_2(X).
\tag{2}
$$

Fix an even nonnegative integer $d$. Consider every monomial

$$
P_{\ell,\mathbf a}(X)
=H(X)^\ell\prod_{r\ge1}\mathfrak D_{r+2}(X)^{a_r}
\tag{3}
$$

with $\ell,a_r\in\mathbb Z_{\ge0}$, at least one $a_r>0$, and

$$
2\ell+\sum_{r\ge1}(r+2)(r+1)a_r=d,
\tag{4}
$$

$$
2\ell+2\sum_{r\ge1}(r+1)a_r\le n.
\tag{5}
$$

The left side of (5) bounds the degree in each individual source variable. Every polynomial (3) is therefore an actual source vector. It is symmetric, translation-invariant, and homogeneous of degree $d$, hence a highest-weight vector in that degree.

**Theorem.** The actual images

$$
\boxed{
\{\Psi_pP_{\ell,\mathbf a}:(\ell,\mathbf a)\text{ satisfy (4)-(5), }
\mathbf a\ne0\}
\text{ are linearly independent.}
}
\tag{6}
$$

The source monomials are consequently independent as well. This is a theorem about the specified operator (1), rather than an abstract comparison of representation multiplicities.

## 2. Weighted subdiscriminants form a polynomially independent family

Let $C$ have $q$ distinct indeterminates $c_1,\ldots,c_q$ with positive integer multiplicities $w_1,\ldots,w_q$. Then

$$
\mathfrak D_j(C)
=\sum_{\substack{I\subseteq[q]\\|I|=j}}
\left(\prod_{i\in I}w_i\right)\Delta(c_I)^2.
\tag{7}
$$

Take lexicographic order $c_q>c_{q-1}>\cdots>c_1$. For $2\le j\le q$, the leading monomial of (7) is

$$
\boxed{
c_q^{2(j-1)}c_{q-1}^{2(j-2)}\cdots c_{q-j+2}^{2},
}
\tag{8}
$$

with positive coefficient

$$
\left(\prod_{i=q-j+2}^{q}w_i\right)
\left(\sum_{i=1}^{q-j+1}w_i\right).
\tag{9}
$$

Indeed, the largest exponent of $c_q$ comes from a subset containing $c_q$, with all differences involving that value contributing their $c_q$ terms. Repeating this argument chooses the largest $j-1$ values. The final value can be any of the remaining $q-j+1$ values; summing its weight gives (9).

The exponent vectors in (8), for $j=2,\ldots,q$, are linearly independent. One can recover the exponent of $\mathfrak D_q$ in a product from its $c_2$ exponent, then that of $\mathfrak D_{q-1}$ from its $c_3$ exponent, and continue. Thus distinct monomials in

$$
\mathfrak D_2(C),\ldots,\mathfrak D_q(C)
\tag{10}
$$

have distinct leading monomials. In particular, they are linearly independent, and the polynomials in (10) are algebraically independent. For $q=1$ the list is empty; its only monomial is the constant one. Also

$$
\mathfrak D_1(C)=\sum_iw_i.
\tag{11}
$$

All of these statements hold for every choice of positive integer multiplicities. That uniformity will allow the multiplicities to vary in the last triangular step.

## 3. A collision expansion for the actual source polynomials

Fix a positive integer $q$. For any integer $m$ in the common range

$$
1\le m\le n-q,
\tag{12}
$$

put $N=n-m$ and choose positive integer weights $w_1,\ldots,w_q$ summing to $N$. For example, take

$$
w_1=N-q+1,\qquad w_2=\cdots=w_q=1.
\tag{13}
$$

Let $C$ be the weighted alphabet with these weights and indeterminates $c_i$. Introduce a formal variable $\varepsilon$ and the output alphabet

$$
Y_\varepsilon
=0^m\sqcup\bigsqcup_{i=1}^q(1+\varepsilon c_i)^{w_i}.
\tag{14}
$$

It has $q+1$ distinct values over the rational function field in $\varepsilon,c_1,\ldots,c_q$. At $\varepsilon=0$ it becomes $0^m\sqcup1^N$.

For $1\le r\le q$, the exact lowest-order expansion is

$$
\boxed{
\mathfrak D_{r+2}(Y_\varepsilon,x)
=\varepsilon^{r(r-1)}m\mathfrak D_r(C)
x^2(1-x)^{2r}
+O\!\left(\varepsilon^{r(r-1)+1}\right).
}
\tag{15}
$$

To verify it, classify the subsets in the defining sum. A subset containing both the appended $x$ position and one zero position, together with $r$ near-one positions of distinct values, has lowest order $r(r-1)$. The differences among its near-one positions give $\varepsilon^{r(r-1)}\Delta(c_I)^2$; its remaining factors have constant term $x^2(1-x)^{2r}$. There are $m$ choices of the zero position, and the weighted sum of the other choices is $\mathfrak D_r(C)$.

A nonzero subset omitting either the zero position or the appended $x$ needs at least $r+1$ near-one values. Its order is at least $r(r+1)$, which is higher by $2r\ge2$. A subset containing two zero positions vanishes. These cases prove (15).

For a monomial (3) with $a_r=0$ for $r>q$, define

$$
A=\sum_{r=1}^qa_r,\qquad
B=\sum_{r=1}^qra_r,\qquad
v=\sum_{r=1}^qr(r-1)a_r.
\tag{16}
$$

The bound (5) is

$$
T:=2(A+B+\ell)\le n.
\tag{17}
$$

The coefficient of $\varepsilon^v$ in the actual image is therefore

$$
\boxed{
[\varepsilon^v]\Psi_pP_{\ell,\mathbf a}(Y_\varepsilon)
=m^AN^{a_1}
\left(\prod_{r=2}^q\mathfrak D_r(C)^{a_r}\right)
\Gamma_{A,B,\ell}(m),
}
\tag{18}
$$

where

$$
\Gamma_{A,B,\ell}(m)
=\mathcal L_{0^m\sqcup1^N}
\left[x^{2A}(1-x)^{2B}H(0^m\sqcup1^N,x)^\ell\right].
\tag{19}
$$

The moment coefficients in (1) are polynomial in $\varepsilon$, so only their constant terms enter (18). Formula (18) identifies a coefficient; it does not assume that this coefficient is nonzero for every $m$. The required nonzero diagonal will be established below.

## 4. Exact Bernstein capacity and the nonzero diagonal

For $Y=0^m\sqcup1^N$, where $m+N=n$, the finite-population identity is

$$
\boxed{
\mathcal L_Y[x^u(1-x)^w]
=\frac{(2N)_{\downarrow u}(2m)_{\downarrow w}}
{(2n)_{\downarrow(u+w)}}
\qquad(u+w\le n).
}
\tag{20}
$$

Here $(a)_{\downarrow j}=a(a-1)\cdots(a-j+1)$. One proof polarizes $x^u(1-x)^w$ in $2n$ positions and evaluates at the duplicated binary alphabet: nonzero terms choose $u$ distinct one positions and $w$ distinct zero positions. This gives (20), including its zeros when either capacity is exceeded. Equivalently, expansion in powers of $x$ gives the same falling-factorial identity directly from (1).

Also

$$
H(Y,x)
=m(N+1)x^2+2mNx(1-x)+N(m+1)(1-x)^2.
\tag{21}
$$

When $m,N>0$, all Bernstein coefficients in (21) and all coefficients in its $\ell$th power are positive. Each term in (19) has complement exponent at least $2B$. Consequently

$$
\boxed{\Gamma_{A,B,\ell}(m)=0\quad\text{if }m<B.}
\tag{22}
$$

At $m=B$, only the term $[m(N+1)]^\ell x^{2\ell}$ from the $\ell$th power in (21) fits the zero-position capacity. Therefore

$$
\boxed{
\Gamma_{A,B,\ell}(B)
=[B(n-B+1)]^\ell
\frac{(2n-2B)_{\downarrow(2A+2\ell)}
(2B)_{\downarrow2B}}
{(2n)_{\downarrow T}}
>0.
}
\tag{23}
$$

All capacities in (23) are valid. In fact, $A\ge1$ and the source bound (17) imply

$$
2A+2\ell=T-2B\le n-2B\le2n-2B.
$$

For a monomial whose largest nonzero index is $q$, one also has $B\ge q$. Thus the diagonal value $m=B$ is in the common available range (12):

$$
B\ge q\ge1,
\qquad
n-B\ge2A+B+2\ell\ge B+2\ge q+2.
\tag{24}
$$

In particular, $n-B\ge q$, so positive integer multiplicities in (13) exist at every diagonal row used below. Equations (20)-(23) use only exact Bernstein capacities; they make no assertion that the general moment functional is positive on all nonnegative polynomials.

## 5. Three triangular steps prove independence

Suppose there is a nonzero linear relation among the images in (6).

### Step 1: the largest subdiscriminant index

For a monomial (3), let $q$ be its largest index with $a_q>0$, so its largest subdiscriminant is $\mathfrak D_{q+2}$. Select the least such $q$ among terms with nonzero relation coefficient, and evaluate on (14).

The output has only $q+1$ distinct values. After appending $x$, there are at most $q+2$ distinct values. Every relation term involving a larger subdiscriminant $\mathfrak D_{r+2}$, $r>q$, therefore vanishes identically. By the choice of $q$, the surviving nonzero coefficients all have largest index exactly $q$.

### Step 2: collision order and the exponents with $r\ge2$

Among those terms, choose the least value of $v$ in (16) with a nonzero relation coefficient. Take the coefficient of $\varepsilon^v$. Terms of higher collision order do not contribute, and (18) applies to all terms of this order.

For any fixed $m$ in (12), the polynomials $\mathfrak D_2(C),\ldots,\mathfrak D_q(C)$ are algebraically independent by Section 2. Consequently distinct exponent tuples

$$
\alpha=(a_2,\ldots,a_q)
$$

cannot cancel in (18). Fix such a tuple. Only $b:=a_1$ remains to be separated. Notice that $v$ is independent of $b$, since the $r=1$ contribution to $v$ is zero.

Let

$$
A_0=\sum_{r=2}^qa_r,\qquad
B_0=\sum_{r=2}^qra_r,
$$

$$
\ell_0=\frac d2-
\sum_{r=2}^q\frac{(r+2)(r+1)}2a_r.
$$

For this fixed tuple, the remaining inputs have

$$
A=A_0+b,\qquad B=B_0+b,\qquad\ell=\ell_0-3b.
\tag{25}
$$

The coefficient relation in this independent $C$-monomial is, for every available $m$,

$$
\sum_b c_b\,m^{A_0+b}(n-m)^b
\Gamma_{A_0+b,B_0+b,\ell_0-3b}(m)=0.
\tag{26}
$$

Here $b$ ranges only over the allowed inputs with this tuple. The weights in $C$ may vary with $m$ as in (13). This does not affect (26): at each $m$ the corresponding subdiscriminant monomials are independently a basis of their span, with the same exponent-tuple indexing.

### Step 3: the $\mathfrak D_3$ exponent

Order the allowed $b$ values increasingly, and use row $m=B_0+b_i$ for the row indexed by $b_i$. Every row is available by (24).

For a column $b>b_i$, its $B=B_0+b$ exceeds $m$, so (22) makes its entry zero. At $b=b_i$, equation (23), together with the positive factors $m^{A_0+b}(n-m)^b$, makes the diagonal entry strictly positive. Thus (26) is a triangular system with nonzero diagonal, forcing every $c_b=0$.

This contradicts the choice of a nonzero relation term at the least collision order. The argument also covers $q=1$: then $\alpha$ is empty, the second step has no nonconstant $C$-polynomials, and the third step is the same multiplicity triangle. This proves (6).

## 6. Exact count and a stretched-exponential multiplicity

Let $S_{n,d}$ be the number of monomials in (3)-(5), so (6) proves injectivity on a specified highest-weight space of dimension $S_{n,d}$. Put

$$
t=d/2,\qquad N_*=\lfloor n/2\rfloor,
\qquad T_k=\frac{k(k+1)}2\quad(k\ge2).
$$

In the indexing $k=r+1$, a monomial is determined by a nonzero finite sequence $(a_k)_{k\ge2}$ with

$$
\sum_{k\ge2}T_ka_k\le t,
\qquad
t-\sum_{k\ge2}(T_k-k)a_k\le N_*.
\tag{27}
$$

The exponent of $H$ is $\ell=t-\sum T_ka_k$. Thus (27) is an exact count, not just a lower-bound construction. An equivalent bivariate generating function is

$$
\boxed{
S_{n,d}
=\sum_{s=0}^{N_*}[z^tu^s]
\frac1{1-zu}
\prod_{k\ge2}\frac1{1-z^{T_k}u^k}
-\mathbf1_{t\le N_*}.
}
\tag{28}
$$

The subtracted term is the excluded pure $H^t$ monomial when it satisfies the source bound. Every coefficient uses only finitely many factors.

For the particular degree

$$
d_n=2\lfloor n/2\rfloor,\qquad t=\lfloor n/2\rfloor,
\tag{29}
$$

the separate-degree condition is automatic once the total degree is $d_n$. Therefore

$$
\boxed{
S_{n,d_n}
=[z^t]\frac1{1-z}
\prod_{k\ge2}\frac1{1-z^{T_k}}-1.
}
\tag{30}
$$

There is a direct explicit growth bound that needs no partition asymptotics. Let $K=K(t)\ge1$ be the largest integer satisfying

$$
\frac{K(K+1)(K+2)}6-1\le t.
\tag{31}
$$

Since

$$
\sum_{k=2}^KT_k=\frac{K(K+1)(K+2)}6-1,
$$

every subset of $\{2,\ldots,K\}$ gives an allowable exponent sequence $a_k\in\{0,1\}$, with the remaining half-degree filled by $H$. The nonempty subsets give

$$
\boxed{S_{n,d_n}\ge2^{K(t)-1}-1.}
\tag{32}
$$

Writing $R=(6(t+1))^{1/3}$ gives $K(t)\ge R-3$: one may use the integer $\lfloor R\rfloor-2$ when positive, and $K\ge1$ covers the remaining small range. Since $6(t+1)\ge3n$, a convenient uniform consequence is

$$
\boxed{
S_{n,d_n}+1\ge2^{(3n)^{1/3}-4}.
}
\tag{33}
$$

Thus the detected highest-weight multiplicity grows at least as an explicit exponential in $n^{1/3}$. This is an analytic all-parameter bound. The monomials with only one nonzero $a_k$ recover the entire previously proved same-degree family, so $S_{n,d}$ contains that family; their dimensions are not to be added.

## 7. Rank propagation and remaining scope

The [established exact covariance and propagation lemma](projected-power-string-injection.md) $e_Y\Psi_p=\Psi_pe_X$ propagates injectivity on the highest-weight space in (6) to its whole generated source submodule. Its dimension is

$$
\boxed{(D-2d+1)S_{n,d}.}
\tag{34}
$$

Above the complete low highest-weight band $b=\lceil(n+1)/2\rceil$, a previous construction selected at most one non-kernel line at each degree in its explicit detected-degree set. The safe updated multiplicity at each even degree is the maximum of that old multiplicity and $S_{n,d}$. No independence between an old chosen line and the new span is assumed. Degrees in the already proved complete low band are not added again.

For $n\ge4$, the degree $d_n$ in (29) lies above $b$ and was previously a detected single-line degree. Replacing that line by the span in (6) improves the certified rank lower bound by at least

$$
\boxed{
(D-2d_n+1)\max\{S_{n,d_n}-1,0\}.
}
\tag{35}
$$

The [actual rectangle evaluation theorem](projected-power-rectangle-operator.md) transfers these injective source submodules to uniform distinct-weight rank contributions in the original projected-power family. The repeated output alphabets in this proof are formal polynomial witnesses, not admissible-weight assumptions or finite physical instances.

The pure $H$ power remains excluded from the new joint independence statement. Full highest-weight multiplicity spaces, full rectangle injectivity, and determinant nonvanishing are still unresolved.

## 8. A higher common degree with exponentially many choices in $\sqrt n$

There is also an explicit common-degree construction that uses the full separate-degree budget more efficiently than the degree-$d_n$ subset construction. It is a combinatorial consequence of the already proved theorem (6).

For each integer $k\ge3$, define two subdiscriminant monomials

$$
A_k=\mathfrak D_k\mathfrak D_{k+2},
\qquad
B_k=H\mathfrak D_{k+1}^{\,2}.
\tag{36}
$$

Both have total degree

$$
2\bigl(k(k+1)+1\bigr).
$$

Their separate-degree bounds are respectively $4k$ and $4k+2$. For a fixed integer $K\ge3$, choose independently one of $A_k,B_k$ at every $k=3,\ldots,K$, and multiply the chosen factors. All $2^{K-2}$ products have the same total degree

$$
\boxed{
d_K=2\left[\frac{K(K+1)(K+2)}3+K-10\right].
}
\tag{37}
$$

Every product has separate degree at most

$$
\sum_{k=3}^K(4k+2)
=2(K^2+2K-8).
\tag{38}
$$

The products are distinct monomials in the subdiscriminants. Indeed, replacing $B_k$ by $A_k$ changes the exponent vector by

$$
e_k-2e_{k+1}+e_{k+2}-e_H,
$$

where $e_j$ denotes the exponent coordinate of $\mathfrak D_j$. Among such difference vectors with $3\le k\le K$, the largest coordinate $e_{K+2}$ determines the coefficient for $k=K$; descending through the coordinates then determines every coefficient. The difference vectors are independent, so two distinct choices cannot give the same exponent vector.

Consequently, whenever

$$
K^2+2K-8\le\lfloor n/2\rfloor,
\tag{39}
$$

all these products satisfy (4)-(5), and theorem (6) proves

$$
\boxed{S_{n,d_K}\ge2^{K-2}.}
\tag{40}
$$

For $n\ge14$, one may take the explicit choice

$$
\boxed{
K=\left\lfloor\sqrt{\lfloor n/2\rfloor+9}\right\rfloor-1\ge3.
}
\tag{41}
$$

It satisfies (39) because $K^2+2K-8=(K+1)^2-9$. Thus the detected highest-weight multiplicity at the single explicit degree (37) is at least

$$
2^{\left\lfloor\sqrt{\lfloor n/2\rfloor+9}\right\rfloor-3}.
\tag{42}
$$

This is an exponential in $\sqrt n$, with no partition-asymptotic input. The common degree grows as $n^{3/2}/(3\sqrt2)$, whereas every source variable still has degree at most $n$. The same propagation lemma makes the generated source submodule injective, with dimension at least $(D-2d_K+1)2^{K-2}$. As before, overlaps with an already selected line at the same degree are handled by taking the larger certified multiplicity rather than adding them without an independence proof.

## Follow-up

The [seventh-batch multiplier theorem](projected-power-multiplier-sector.md) removes this note's pure-$H$ exclusion and proves joint image independence after any one fixed product of centered power sums. It also supplies an odd-degree family of the same exponential-in-$\sqrt n$ size. The proof justifies the formal binary-multiplicity expansion using its degree bound and interpolation at actual integer multiplicities. Different fixed multiplier sectors are not claimed jointly independent.

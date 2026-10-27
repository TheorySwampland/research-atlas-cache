# Fixed multiplier sector

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This note removes the pure-$C_2$ exclusion from the previously detected subdiscriminant monomial sector, proves a fixed-multiplier extension for the actual operator, and supplies the corresponding odd-degree sector using one centered cubic factor. Polynomial continuation in a binary multiplicity is justified by an explicit degree bound and interpolation at actual integer multiplicities.

## 1. Setup

Put $n=p-1\ge1$, and let the actual source consist of symmetric polynomials in $p=n+1$ variables, separately of degree at most $n$. The [actual rectangle-operator calculation](projected-power-rectangle-operator.md) gives the fixed operator

$$
\Psi_pP(Y)=\mathcal L_Y[P(Y,x)],\qquad
\mathcal L_Y[f]
=\sum_{r=0}^n\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}[x^r]f(x),
\qquad |Y|=n.
\tag{1}
$$

Write

$$
\mathfrak D_j(Z)=\sum_{\substack{I\subseteq Z\\|I|=j}}\Delta(Z_I)^2,
$$

where subsets are counted among positions. On the source set

$$
H=C_2=\mathfrak D_2
=p\sum_iX_i^2-\left(\sum_iX_i\right)^2,
$$

$$
J=C_3
=p^2\sum_iX_i^3
-3p\left(\sum_iX_i\right)\left(\sum_iX_i^2\right)
+2\left(\sum_iX_i\right)^3.
\tag{2}
$$

These are symmetric, translation-invariant, and have total and separate degree bounds two and three respectively. The [subdiscriminant monomial theorem](projected-power-subdiscriminant-algebra.md) proves that the actual images of

$$
H^\ell\prod_{r\ge1}\mathfrak D_{r+2}^{a_r},
\qquad\mathbf a\ne0,
\tag{3}
$$

are jointly independent in each fixed total degree whenever their separate-degree cost is at most $n$. Its proof used the number of distinct output values, a collision expansion, algebraic independence of weighted subdiscriminants, and a binary-capacity triangle. The next section proves exactly how that mechanism changes under a fixed multiplier.

## 2. Fixed-multiplier theorem

Let $Q(X)$ be a fixed symmetric, translation-invariant homogeneous polynomial in $p$ variables. Denote its total degree by $q_0$ and suppose its separate degree is at most $c$. Assume

$$
\eta_Q(m):=Q(0^m,1^{n-m+1})\ne0
\qquad
1\le m\le\left\lfloor\frac{n-c-2}{2}\right\rfloor.
\tag{4}
$$

An empty range in (4) is allowed. Consider all inputs

$$
Q\,H^\ell\prod_{r\ge1}\mathfrak D_{r+2}^{a_r},
\qquad\mathbf a\ne0,
\tag{5}
$$

with one fixed total degree

$$
q_0+2\ell+\sum_{r\ge1}(r+2)(r+1)a_r=d
\tag{6}
$$

and the actual separate-degree bound

$$
c+2\ell+2\sum_{r\ge1}(r+1)a_r\le n.
\tag{7}
$$

**Theorem.** The actual images of the family (5)-(7) are linearly independent.

### The changed diagonal calculation

Let $q$ be the largest index with $a_q>0$, and use an output alphabet

$$
Y_\varepsilon=0^m\sqcup\bigsqcup_{i=1}^q(1+\varepsilon c_i)^{w_i},
\qquad w_i>0,\quad\sum_iw_i=n-m.
\tag{8}
$$

Write $C$ for the weighted alphabet $(c_i,w_i)$. The established, exact leading expansion is

$$
\mathfrak D_{r+2}(Y_\varepsilon,x)
=\varepsilon^{r(r-1)}m\mathfrak D_r(C)
x^2(1-x)^{2r}
+O(\varepsilon^{r(r-1)+1}).
\tag{9}
$$

Put

$$
A=\sum_ra_r,\quad B=\sum_rra_r,\quad
v=\sum_rr(r-1)a_r,
$$

$$
T=2(A+B+\ell)+c\le n.
\tag{10}
$$

At order $\varepsilon^v$, the only change from the previous proof is that the binary residual moment is now

$$
\Gamma_Q(m)=\mathcal L_{0^m\sqcup1^{n-m}}
\left[x^{2A}(1-x)^{2B}H(Y_0,x)^\ell Q(Y_0,x)\right].
\tag{11}
$$

The univariate polynomial $Q(Y_0,x)$ has degree at most $c$, so it has a Bernstein expansion of degree $c$. Its coefficient at $x^c$ in that expansion is the endpoint $Q(Y_0,1)=\eta_Q(m)$. The other Bernstein coefficients may have either sign.

For the binary alphabet the exact moment identity is

$$
\mathcal L_{0^m\sqcup1^{n-m}}[x^u(1-x)^w]
=\frac{(2n-2m)_{\downarrow u}(2m)_{\downarrow w}}
{(2n)_{\downarrow(u+w)}}.
\tag{12}
$$

Here $(z)_{\downarrow r}$ is the falling factorial. Every term in (11) has complement exponent at least $2B$, so

$$
\Gamma_Q(m)=0\quad(m<B).
\tag{13}
$$

At $m=B$, only the terms having no additional complement factor survive. Since

$$
H(0^B\sqcup1^{n-B},1)=B(n-B+1),
$$

the diagonal value is exactly

$$
\boxed{
\Gamma_Q(B)
=\eta_Q(B)[B(n-B+1)]^\ell
\frac{(2n-2B)_{\downarrow(2A+2\ell+c)}
(2B)_{\downarrow2B}}
{(2n)_{\downarrow T}}
\ne0.
}
\tag{14}
$$

Indeed, $A\ge1$, so (10) gives

$$
1\le B\le\left\lfloor\frac{n-c-2}{2}\right\rfloor.
$$

Thus (4) applies. The other factors in (14) are nonzero because

$$
2A+2\ell+c=T-2B\le n-2B\le2n-2B.
$$

The chosen multiplicity row is available for the collision alphabet: $B\ge q$, and

$$
n-B\ge B+2A+2\ell+c\ge q+2.
$$

Thus positive integer weights $w_i$ summing to $n-B$ exist.

### Completion of the triangular proof

As in the preceding theorem, the least largest subdiscriminant index in a hypothetical relation is isolated by the number of distinct output values. At the least collision order $v$, algebraic independence of the weighted polynomials $\mathfrak D_2(C),\ldots,\mathfrak D_q(C)$ separates the exponents $a_r$ with $r\ge2$.

For each such fixed tuple, only $b=a_1$ varies; $B=B_0+b$, and the fixed degree (6) makes $\ell=\ell_0-3b$. Use rows $m=B_0+b_i$ in increasing $b_i$ order. Equation (13) kills columns $b>b_i$, and (14) gives a nonzero diagonal. The factors $m^A(n-m)^{a_1}$ from (9) remain nonzero. Hence the same triangular argument proves the theorem. No positivity of all coefficients of $Q$ is required.

## 3. Centered power sums are eligible fixed multipliers

For each integer $s\ge2$, define

$$
C_s(X)=p^{s-1}\sum_i(X_i-\bar X)^s,
\qquad\bar X=p^{-1}\sum_iX_i.
$$

It has total and separate degree at most $s$. Its exact binary endpoint is

$$
\boxed{
C_s(0^m,1^{p-m})
=\frac{m(p-m)}p
\left[m^{s-1}+(-1)^s(p-m)^{s-1}\right].
}
\tag{15}
$$

For $0<m<p/2$, this is positive when $s$ is even and negative when $s$ is odd. It is never zero. Consequently every fixed product of centered power sums satisfies the endpoint condition in the fixed-multiplier theorem, provided the summed separate-degree cost is used in (7).

This gives independent images for each specified multiplier family. It does not assert joint independence between arbitrary different multiplier families that overlap in total degree.

In particular, for $J=C_3$,

$$
\boxed{
\eta_J(m)=m(n-m+1)(2m-n-1).
}
\tag{16}
$$

This is nonzero on every row needed by (14). Thus the non-pure odd family

$$
JH^\ell\prod_{r\ge1}\mathfrak D_{r+2}^{a_r},
\qquad\mathbf a\ne0,
\tag{17}
$$

has independent actual images whenever its separate-degree cost is at most $n$.

## 4. A justified polynomial continuation in the binary multiplicity

The remaining pure inputs are $H^\ell$ and $JH^\ell$. They have total degree equal to the displayed separate-degree cost. Therefore any such input in the source has total degree at most $n$.

Use the actual integer alphabets

$$
Y_m=0^{n-m}\sqcup1^m,
\qquad m=0,1,\ldots,n.
\tag{18}
$$

For these alphabets the moment is

$$
\mu_r(m)=\frac{(2m)_{\downarrow r}}{(2n)_{\downarrow r}}.
\tag{19}
$$

The exact appended-variable polynomials are

$$
H_m(x)=nx^2-2mx+m(p-m),
\tag{20}
$$

$$
\begin{aligned}
J_m(x)={}&n(n-1)x^3-3(n-1)mx^2\\
&{}+3m(2m-p)x+m(p-m)(p-2m).
\end{aligned}
\tag{21}
$$

In both formulas, the coefficient of $x^r$ has degree in $m$ at most the total degree of the polynomial minus $r$.

Fix $\epsilon\in\{0,1\}$, $a,\ell\ge0$, and define the following **formal polynomial in $m$** whenever the univariate cost is at most $n$:

$$
\begin{aligned}
F_{\epsilon,a,\ell}(m)
={}&[m(n-m)]^a\\
&{}\times\sum_{r=0}^n\mu_r(m)[x^r]
\left[x^{2a}(1-x)^{2a}H_m(x)^\ell J_m(x)^\epsilon\right].
\end{aligned}
\tag{22}
$$

At every actual integer multiplicity (18), this is exactly

$$
F_{\epsilon,a,\ell}(m)
=\Psi_p\left[\mathfrak D_3^aH^\ell J^\epsilon\right](Y_m),
\tag{23}
$$

because $\mathfrak D_3(Y_m,x)=m(n-m)x^2(1-x)^2$.

The important degree bound is

$$
\boxed{\deg_mF_{\epsilon,a,\ell}\le6a+2\ell+3\epsilon.}
\tag{24}
$$

To see it directly, choose an $x^j$ term from $x^{2a}(1-x)^{2a}$, where $2a\le j\le4a$, and an $x^{r'}$ term from $H_m^\ell J_m^\epsilon$. The latter coefficient has $m$ degree at most $2\ell+3\epsilon-r'$. The prefactor in (22) has degree $2a$, and the moment of index $j+r'$ has degree $j+r'$. Their product has degree at most

$$
2a+(2\ell+3\epsilon-r')+(j+r')
\le6a+2\ell+3\epsilon.
$$

Suppose a relation of fixed total degree $d\le n$ vanishes as an actual output polynomial. Its binary restrictions give a relation among the polynomials (22) that vanishes at $m=0,\ldots,n$. By (24), it has degree at most $d\le n$, so it vanishes identically as a polynomial in $m$.

Only after this interpolation argument may its formal expansion at $m=0$ be used. No alphabet with a noninteger number of positions is being introduced.

## 5. Exact zero orders distinguish the pure inputs

For $u\ge1$, $w\ge0$, and $u+w\le n$, the binary moment identity gives the formal derivative

$$
\boxed{
\left.\frac{d}{dm}\mathcal L_{Y_m}[x^u(1-x)^w]\right|_{m=0}
=\frac{2(-1)^{u-1}(u-1)!(2n)_{\downarrow w}}
{(2n)_{\downarrow(u+w)}}.
}
\tag{25}
$$

This follows from

$$
(2m)_{\downarrow u}
=2(-1)^{u-1}(u-1)!m+O(m^2)
$$

and the falling-factorial expression in (12), with the roles of zero and one multiplicities exchanged.

### At least one $\mathfrak D_3$ factor

Let $a\ge1$. At $m=0$,

$$
H_0(x)=nx^2,
\qquad J_0(x)=n(n-1)x^3.
$$

The factor $x^{2a}$ makes the constant coefficient in $x$ zero for every $m$, so variations of $H_m,J_m$ do not contribute through the zeroth moment to the first derivative. Using (25) in (22) gives

$$
\boxed{
F_{\epsilon,a,\ell}(m)
=\lambda_{\epsilon,a,\ell}\,m^{a+1}
+O(m^{a+2}),
}
\tag{26}
$$

where

$$
\boxed{
\lambda_{\epsilon,a,\ell}
=\frac{
2(-1)^{\epsilon+1}
n^{a+\ell+\epsilon}(n-1)^\epsilon
(2a+2\ell+3\epsilon-1)!
(2n)_{\downarrow2a}}
{(2n)_{\downarrow(4a+2\ell+3\epsilon)}}
\ne0.
}
\tag{27}
$$

All falling factorials are within the source range $4a+2\ell+3\epsilon\le n$. Thus every term with $a\ge1$ has formal zero order at least two, and different $a$ have different orders.

### Pure $H$ or $JH^\ell$

For $a=0$, put $d=2\ell+3\epsilon$. If $\ell+\epsilon\ge2$, the constant coefficient

$$
H_m(0)^\ell J_m(0)^\epsilon
=m^{\ell+\epsilon}(p-m)^{\ell+\epsilon}(p-2m)^\epsilon
$$

has zero first derivative at $m=0$. Hence

$$
\boxed{
F_{\epsilon,0,\ell}(m)
=\frac{2(-1)^{\epsilon+1}n^{\ell+\epsilon}(n-1)^\epsilon(d-1)!}
{(2n)_{\downarrow d}}\,m+O(m^2),
}
\tag{28}
$$

whose coefficient is nonzero. The remaining small-degree formulas are also exact:

$$
F_{0,0,0}=1,
$$

$$
F_{0,0,1}(m)
=\left(p-\frac1{2n-1}\right)m+O(m^2),
\tag{29}
$$

$$
F_{1,0,0}(m)
=\left(p^2+\frac1{2n-1}\right)m+O(m^2).
\tag{30}
$$

The corresponding source conditions require $n\ge2$ and $n\ge3$ in (29) and (30), so both displayed coefficients are nonzero.

## 6. Completed even and odd monomial sectors

Fix $\epsilon\in\{0,1\}$ and a total degree $d$. Consider every monomial

$$
\boxed{
J^\epsilon H^\ell\prod_{r\ge1}\mathfrak D_{r+2}^{a_r}
}
\tag{31}
$$

with $\ell,a_r\ge0$, now **allowing $\mathbf a=0$**, subject to

$$
3\epsilon+2\ell+\sum_{r\ge1}(r+2)(r+1)a_r=d,
$$

$$
3\epsilon+2\ell+2\sum_{r\ge1}(r+1)a_r\le n.
\tag{32}
$$

**Completed-sector theorem.** The actual images of the monomials (31)-(32) are linearly independent.

For $\mathbf a\ne0$, this is the fixed-multiplier theorem with $Q=1$ or $Q=J$. If a pure term is present, its separate-degree cost equals $d$, so $d\le n$ and the interpolation argument of Section 4 applies.

Restrict a hypothetical image relation to the binary alphabets (18). Every term containing $\mathfrak D_j$ for $j\ge4$ vanishes, because $(Y_m,x)$ has at most three distinct values. The remaining terms are exactly those in (22). Interpolation makes their relation a formal polynomial identity in $m$. Equations (26)-(30) show that the pure term has a nonzero term of order zero or one, while every non-pure survivor has order at least two. Thus the coefficient of the pure term is zero. The remaining relation is excluded by the already proved fixed-multiplier theorem.

The even and odd sectors are jointly independent across their degrees because $\Psi_p$ preserves total degree. The result includes one factor of $J$ in the odd sector. It does not claim joint independence of different higher powers of $J$ in the same degree.

The earlier exclusion of pure $H$ powers is therefore removed completely wherever those powers satisfy the original source bound. The statement concerns the explicitly bounded-cost monomial spans in (31)-(32); it does not identify them with the entire highest-weight space or with every possible bounded-degree linear combination in the ambient invariant ring.

## 7. Counts, propagation, and an explicit higher odd degree

Let $\epsilon\in\{0,1\}$, and suppose $d\ge3\epsilon$ has parity $\epsilon$. Put

$$
t=\frac{d-3\epsilon}{2},\qquad
N_\epsilon=\left\lfloor\frac{n-3\epsilon}{2}\right\rfloor,
\qquad T_k=\frac{k(k+1)}2.
$$

The completed-sector theorem gives the exact detected multiplicity

$$
\boxed{
M_{n,d}^{(\epsilon)}
=\sum_{s=0}^{N_\epsilon}[z^tu^s]
\frac1{1-zu}\prod_{k\ge2}\frac1{1-z^{T_k}u^k}.
}
\tag{33}
$$

An empty source range gives zero. The pure term is now included, so no subtraction is needed. The [source-string propagation lemma](projected-power-string-injection.md) makes the whole generated source submodule injective, of dimension

$$
\bigl(n(n+1)-2d+1\bigr)M_{n,d}^{(\epsilon)}.
\tag{34}
$$

In particular, the [equal-degree exchange construction](projected-power-subdiscriminant-algebra.md) transfers to an explicit odd degree. For $n\ge17$, let

$$
K=\left\lfloor\sqrt{\lfloor(n-3)/2\rfloor+9}\right\rfloor-1\ge3.
\tag{35}
$$

At each $k=3,\ldots,K$, choose either $\mathfrak D_k\mathfrak D_{k+2}$ or $H\mathfrak D_{k+1}^2$, multiply the choices, and then multiply by $J$. All $2^{K-2}$ products have the same odd highest-weight degree

$$
\boxed{
3+2\left[\frac{K(K+1)(K+2)}3+K-10\right],
}
\tag{36}
$$

and separate-degree cost at most $3+2(K^2+2K-8)\le n$. Their actual images are independent by (31)-(32). Thus the same exponential-in-$\sqrt n$ detected multiplicity is available in an explicitly specified odd degree.

As in previous rank statements, at each degree one uses the larger certified highest-weight subspace when an older chosen line or family has not been proved independent of the new span. The new even sector contains the entire previously detected subdiscriminant monomial sector, so their dimensions are not added. The [distinct-weight evaluation theorem](projected-power-rectangle-operator.md) then transfers these source submodules to uniform rectangle rank bounds.

Full highest-weight-space injectivity and determinant nonvanishing remain unresolved. No finite-parameter enumeration, numerical rank certificate, or noninteger physical alphabet is used in this proof.

## 8. Completion for any fixed product of centered power sums

The pure-term argument has a useful general form. Fix

$$
Q=\prod_{s\ge2}C_s^{b_s},\qquad
q_0=\sum_{s\ge2}sb_s,
\tag{37}
$$

where only finitely many $b_s$ are nonzero. The empty product $Q=1$ is allowed. Use the separate-degree cost $c=q_0$.

**General completion corollary.** For this one fixed $Q$, the actual images of

$$
QH^\ell\prod_{r\ge1}\mathfrak D_{r+2}^{a_r}
\tag{38}
$$

are jointly independent in every fixed total degree, including $\mathbf a=0$, whenever

$$
q_0+2\ell+2\sum_{r\ge1}(r+1)a_r\le n.
\tag{39}
$$

The non-pure statement follows from Sections 2-3. A pure term has total degree $d=q_0+2\ell\le n$. Therefore the same interpolation proof is available, once its nonzero first-order coefficient is verified.

Here are the needed details. The centered sum has a homogeneous weighted-power-sum expression

$$
C_s=p^{s-1}\sum_{j=0}^s\binom sj
\left(-\frac{p_1}{p}\right)^{s-j}p_j,
\qquad p_0=p.
\tag{40}
$$

On $(Y_m,x)$, the substitutions are $p_j=m+x^j$ for $j\ge1$, with $p_0=p$. Every term in (40) has ordinary total degree in $(m,x)$ at most $s$. Hence the coefficient of $x^r$ in $Q(Y_m,x)H_m(x)^\ell$ has $m$ degree at most $q_0+2\ell-r$. The proof of (24) consequently extends unchanged to every binary restriction of (38).

At $m=0$,

$$
C_s(0^n,x)=B_sx^s,
\qquad
B_s=\frac{n^s+(-1)^sn}{p}.
\tag{41}
$$

Whenever a pure term is admissible, $n\ge q_0\ge s$ for each factor present in $Q$, so every $B_s>0$. Put

$$
\beta=\prod_sB_s^{b_s}>0.
$$

If the total number $\ell+\sum_sb_s$ of centered factors in $QH^\ell$ is at least two, its constant coefficient in $x$ has a zero of order at least two at $m=0$. Using (25), its actual formal binary image therefore has first-order coefficient

$$
\boxed{
\frac{2(-1)^{d-1}\beta n^\ell(d-1)!}
{(2n)_{\downarrow d}}\ne0.
}
\tag{42}
$$

For a single centered factor $C_s$, its constant coefficient at $x=0$ has derivative $p^{s-1}$ at $m=0$. Its image has first-order coefficient

$$
\boxed{
p^{s-1}+
\frac{2(-1)^{s-1}B_s(s-1)!}{(2n)_{\downarrow s}}
\ne0.
}
\tag{43}
$$

For odd $s$ both terms are positive. For even $s$, the subtracted term has magnitude strictly smaller than the first one: $B_s<p^{s-1}$ follows from $n^s+n<(n+1)^s$, and

$$
\frac{2(s-1)!}{(2n)_{\downarrow s}}
=\frac{2}{s\binom{2n}{s}}<1
\qquad(2\le s\le n).
$$

The zero-factor case is the constant polynomial, whose image is one.

Finally, a surviving non-pure binary term has the form $\mathfrak D_3^aQH^\ell$, $a\ge1$. Its factor $[m(n-m)]^a$, together with (25) and (41), gives exact zero order $a+1\ge2$, with nonzero coefficient

$$
\frac{2(-1)^{q_0-1}\beta n^{a+\ell}
(2a+q_0+2\ell-1)!
(2n)_{\downarrow2a}}
{(2n)_{\downarrow(4a+q_0+2\ell)}}.
\tag{44}
$$

The exponent $q_0-1$ in the sign is an integer; for $Q=1$ it simply gives the negative sign. Inputs involving a larger subdiscriminant vanish on binary outputs. Thus interpolation again isolates the pure coefficient by its order zero or one, and the fixed-multiplier theorem finishes the proof.

This corollary completes each specified centered-multiplier sector. It continues to make no joint-independence assertion for arbitrary different choices of $Q$ in the same degree.

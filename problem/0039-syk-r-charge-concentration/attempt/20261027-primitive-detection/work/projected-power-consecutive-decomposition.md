# A common-weight decomposition by all consecutive projected powers

Date: 2026-10-28 (Asia/Shanghai). Status: proved. For every $N\ge3q$, all lower projected-power primitive images jointly decompose one balanced target. Every multiplier uses the same weights, and a single actual two-cluster witness proves the entire square determinant nonzero.

This strengthens the single consecutive intersection used in [the earlier collision reduction](projected-power-collision-reduction.md). The new proof factors a complete coefficient determinant into positive factors and a Vandermonde determinant. It also supplies coordinates for the whole quotient by the top primitive image, and a fixed residual target along the common-translation collision family.

No finite physical instances, numerical rank certificates, or new external theorems are used. The critical case $N=3q-1$, the remaining collision square, and full RC remain unresolved.

## 1. The balanced joint decomposition

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad P_j=\ker f|_{(T_N)_j},
$$

where $f$ is linear deletion and $\pi_j$ is the primitive projector. Suppose $q\ge1$, $N\ge3q$, and put

$$
c=N-3q,\qquad W=\sum_iw_i z_i,\qquad
J_r=\pi_{q-r}(W^{q-r})\quad(0\le r\le q),\qquad G=J_0.
\tag{1}
$$

In particular $J_q=1$. Define

$$
U_r=L^{c+2r}J_r\quad(0\le r\le q).
\tag{2}
$$

Every product $U_rP_{q-r}$ has total degree $N-q$.

**Theorem 1.** On a nonempty Zariski-open set of the common weight space,

$$
\boxed{
(T_N)_{N-q}
=\bigoplus_{r=0}^{q}L^{N-3q+2r}\pi_{q-r}(W^{q-r})P_{q-r}.}
\tag{3}
$$

Equivalently, the actual map

$$
\Theta_w:\bigoplus_{r=0}^qP_{q-r}\longrightarrow(T_N)_{N-q},
\qquad (u_r)_{r=0}^q\longmapsto\sum_{r=0}^qU_ru_r
\tag{4}
$$

is an isomorphism. This is joint independence of all columns, not merely separation of each lower image from the top one. Source and target dimensions agree by

$$
\sum_{r=0}^q\left[\binom N{q-r}-\binom N{q-r-1}\right]
=\binom Nq=\dim(T_N)_{N-q}.
\tag{5}
$$

The [forced-kernel theorem](projected-power-forced-kernel.md), with $a=q$ and $\alpha=N-2q+1-c=q+1$, already gives at the witness below

$$
U_0:(T_N)_q\overset\sim\longrightarrow(T_N)_{N-q}.
\tag{6}
$$

The [balanced primitive form](projected-power-balanced-frobenius.md) gives, at the same witness and generically,

$$
(T_N)_{N-q}=U_0P_q\oplus f(T_N)_{N-q+1}.
\tag{7}
$$

Write its rational projections as

$$
x=U_0P_{U_0}x+fR_{U_0}x.
\tag{8}
$$

The map $f$ is injective in degree $N-q+1$, so these coefficients are unique. A consequence of (3) is the entire quotient isomorphism

$$
\boxed{
\bigoplus_{r=1}^qP_{q-r}\overset\sim\longrightarrow(T_N)_{N-q+1},
\qquad(u_r)\longmapsto\sum_{r=1}^q R_{U_0}U_ru_r.}
\tag{9}
$$

Indeed, its kernel would be a relation between the lower summands and $U_0P_q$ in (3); and both sides have dimension $\binom N{q-1}$. This identifies every complementary quotient block using the same actual weights.

## 2. An exact common-weight identity at one witness

Split the sites into $C,D$ with $|C|=q$, $|D|=N-q$, and choose the actual weights

$$
W=X=L_C,\qquad Y=L_D,\qquad L=X+Y,
\qquad M=N-2q+1.
\tag{10}
$$

For $0\le b\le q$, the coefficient of $Y^b$ in $\pi_b(X^b)$ is

$$
\lambda_b=\frac{(-1)^b q^{\underline b}}{(N-2b+2)_b}\ne0.
\tag{11}
$$

Here $(a)_k$ denotes a rising factorial and $a^{\underline k}$ a falling factorial, with empty products equal to one. Indeed, only the last primitive-projector term contributes to $Y^b$; it uses
$f_C^bX^b=b!q^{\underline b}$. This also verifies the actual normalization rather than replacing the multipliers by unrelated primitive elements.

Normalize

$$
G=\lambda_q g,\qquad J_r=\lambda_{q-r}j_r.
$$

The primitive recurrence on the two strings gives

$$
g=\sum_{u=0}^q(-1)^u\frac{(M)_u}{u!}X^uY^{q-u},
\tag{12}
$$

$$
j_r=\sum_{u=0}^{q-r}(-1)^u
\frac{(q-r)^{\underline u}}{q^{\underline u}}
\frac{(M+r)_u}{u!}X^uY^{q-r-u}.
\tag{13}
$$

These formulas include the extreme case $r=q$, when $j_q=1$; at $r=0$ use $j_0=g$, $J_0=G$ and $S_0=1$.

Define the positive-coefficient homogeneous polynomial

$$
\boxed{
S_r(X,Y)=\sum_{\ell=0}^r\binom r\ell
\frac{(N-q+r+1)^{\underline\ell}}{q^{\underline\ell}}
X^\ell Y^{r-\ell}.}
\tag{14}
$$

**Lemma 2.** At the actual witness (10), the following is an identity in $T_N$:

$$
\boxed{L^{2r}J_r=\frac{\lambda_{q-r}}{\lambda_q}\,G S_r(X,Y).}
\tag{15}
$$

### A self-contained proof of the coefficient identity

Dehomogenize by writing $x=X/Y$ and retain coefficients only through degree $q$. Let $j_r(x)$ be the polynomial from (13), and put

$$
s_r(x)=\sum_{\ell=0}^r\binom r\ell
\frac{(q+M+r)^{\underline\ell}}{q^{\underline\ell}}x^\ell.
\tag{16}
$$

The coefficient recurrence in (13) says that $j_r$ solves

$$
x(1+x)y''+
[-q+(M-q+2r+1)x]y'
(-q+r)(M+r)y=0.
\tag{17}
$$

Likewise, its displayed coefficient ratios show directly that $s_r$ solves

$$
x(1+x)s''+
[-q+(1-q-M-2r)x]s'
r(q+M+r)s=0.
\tag{18}
$$

The termination at degrees $q-r$ and $r$, respectively, is part of these recurrences. A product-rule substitution in (17) shows that

$$
y=(1+x)^{-M-2r}s_r(x)
\tag{19}
$$

solves (17) as a formal power series. Both (19) and $j_r$ have constant term one. In (17), the coefficient recurrence determining the coefficient of $x^u$ from that of $x^{u-1}$ has denominator $u(u-1-q)$, nonzero for every $1\le u\le q$. Hence they agree through degree $q$:

$$
(1+x)^{2r}j_r(x)
\equiv(1+x)^{-M}s_r(x)\pmod{x^{q+1}}.
\tag{20}
$$

This proof is valid also at $r=q$. It does not assume a hypergeometric identity at a singular denominator; only the nonzero recurrence denominators through the required finite prefix are used.

Formula (12) is the same finite prefix of $(1+x)^{-M}$. Homogenize (20) to degree $q+r$. Every term outside the checked prefix has an $X^{q+1}$ factor and vanishes because $|C|=q$. This proves (15). Possible additional truncation by $Y^{N-q+1}=0$ preserves the identity. $\square$

## 3. The complete joint coefficient determinant

Let $N\ge3q$, $q\ge1$. Split the Boolean algebra into a cluster of size $q$ and its complement of size $N-q$, with cluster sums $X,Y$. Put

$$
c=N-3q,\qquad M=N-2q+1.
$$

For a separate primitive pair of degrees $i,j$, write

$$
A=q-2i,\qquad B=N-q-2j,\qquad T=q-i-j,
\qquad m=\min(A,T).
\tag{21}
$$

Only $T\ge0$ contributes to total degree $q$. In every contributing type, $A\ge0$, $B\ge T$, $m\le q$, and

$$
\boxed{A+B+1=M+2T.}
\tag{22}
$$

The multiplicity algebra in that type is $\mathbb C[X,Y]/(X^{A+1},Y^{B+1})$. Its degree-$T$ part has the basis $X^kY^{T-k}$, $0\le k\le m$, because $B\ge T$.

Use falling factorials $a_{\downarrow k}$ and rising factorials $(a)_k$, both equal to one when $k=0$. The actual multiplier polynomials and primitive vectors are

$$
S_r(X,Y)=\sum_{\ell=0}^{r}
\binom r\ell\frac{(N-q+r+1)_{\downarrow\ell}}
{q_{\downarrow\ell}}X^\ell Y^{r-\ell},
\tag{23}
$$

$$
K_t(X,Y)=\sum_{v=0}^{t}
(-1)^v\binom tv
\frac{(B-t+1)_v}{A_{\downarrow v}}X^vY^{t-v}.
\tag{24}
$$

For $t=0,\ldots,m$, set $r=T-t$. The columns whose joint independence is needed are

$$
S_{T-t}K_t\in
\left(\mathbb C[X,Y]/(X^{A+1},Y^{B+1})\right)_T.
\tag{25}
$$

All denominators in (23)–(24) are nonzero in the displayed ranges. The case $m=0$ has a single normalized column and determinant one.

### Exact determinant

Let

$$
C_{k,t}=[X^kY^{T-k}]\bigl(S_{T-t}(X,Y)K_t(X,Y)\bigr),
\qquad 0\le k,t\le m.
$$

**Theorem.** The full coefficient determinant equals

$$
\boxed{
\det C
=(-1)^{m(m+1)/2}
\prod_{k=1}^{m}
\frac{
(q+A-k+1)_{\downarrow k}\,
(A+B+1-k)_{\downarrow k}
}{
q_{\downarrow k}\,A_{\downarrow k}
}.}
\tag{26}
$$

Every factor after the displayed sign is strictly positive. In particular the columns (25) are jointly independent, not merely pairwise transverse.

### A finite polynomial transformation

Set $x=X/Y$. We use the terminating identity

$$
{}_2F_1(-d,b;a;-x)
=(1+x)^d\,{}_2F_1
\left(-d,a-b;a;\frac{x}{1+x}\right),
\tag{27}
$$

where $d$ is a nonnegative integer and $(a)_j\ne0$ for $0\le j\le d$. Here ${}_2F_1$ is only notation for its finite sum through $d$.

For completeness, the coefficient of $x^k$ on the right is

$$
\binom dk\sum_{j=0}^k(-1)^j\binom kj
\frac{(a-b)_j}{(a)_j}
=\binom dk\frac{(b)_k}{(a)_k},
$$

which is the coefficient on the left. The finite sum equality follows by expanding $(1-t)^k$ in the beta integral with parameters $a-b,b$, and then by rational continuation in $a,b$. Thus (27) is a finite polynomial identity, including the negative-integer lower parameters used below, because their denominators do not vanish within the terminating sums.

Equation (23), followed by (27), gives

$$
S_r(x,1)
={}_2F_1(-r,-N+q-r-1;-q;-x)
=(1+x)^rP_r(u),
$$

$$
P_r(u)={}_2F_1(-r,M+r;-q;u),
\qquad u=\frac{x}{1+x}.
\tag{28}
$$

Likewise

$$
K_t(x,1)
={}_2F_1(-t,B-t+1;-A;-x)
=(1+x)^tQ_t(u),
$$

$$
Q_t(u)={}_2F_1(-t,t-A-B-1;-A;u).
\tag{29}
$$

Hence every column has the same overall factor:

$$
S_{T-t}(x,1)K_t(x,1)
=(1+x)^T P_{T-t}(u)Q_t(u).
\tag{30}
$$

The transformation from the first $m+1$ coefficients in $u$ to those in $x$ has entries

$$
[x^k](1+x)^T\left(\frac{x}{1+x}\right)^h
=\binom{T-h}{k-h}
\quad(0\le h\le k\le m).
$$

It is lower triangular with diagonal entries one. Thus this common transformation leaves the determinant unchanged.

### A common quadratic spectral variable

Put

$$
C_0=A+B+1=M+2T,\qquad
\lambda_r=r(r+M),\qquad r=T-t.
\tag{31}
$$

The decisive relation is

$$
\boxed{t(t-C_0)=\lambda_r-T(T+M).}
\tag{32}
$$

From (28), the coefficient of $u^\ell$ in $P_r$ is

$$
\frac{
\prod_{a=0}^{\ell-1}\bigl(\lambda_r-a(M+a)\bigr)
}{q_{\downarrow\ell}\,\ell!}.
\tag{33}
$$

From (29) and (32), the coefficient of $u^v$ in $Q_t$ is

$$
\frac{
\prod_{a=0}^{v-1}
\bigl(\lambda_r-T(T+M)+a(C_0-a)\bigr)
}{A_{\downarrow v}\,v!}.
\tag{34}
$$

These expressions remain correct beyond the respective terminating degrees: a numerator factor then vanishes. For all coefficient rows $k\le m$, every denominator needed in (33)–(34) is nonzero.

It follows that

$$
[u^k]P_r(u)Q_t(u)=F_k(\lambda_r),
\tag{35}
$$

where $F_k$ is a degree-$k$ polynomial independent of the chosen column $t$. Its leading coefficient is

$$
\beta_k=
\sum_{v=0}^k
\frac1{
q_{\downarrow(k-v)}(k-v)!\,
A_{\downarrow v}v!
}>0.
\tag{36}
$$

The ordinary rising-factorial Vandermonde identity simplifies this to

$$
\boxed{
\beta_k=
\frac{(q+A-k+1)_{\downarrow k}}
{k!\,q_{\downarrow k}\,A_{\downarrow k}}.}
\tag{37}
$$

Indeed, multiply (36) by $k!q_{\downarrow k}A_{\downarrow k}$. The resulting sum is

$$
\sum_{v=0}^k\binom kv
(q-k+1)_v(A-k+1)_{k-v}
=(q+A-2k+2)_k
=(q+A-k+1)_{\downarrow k}.
$$

### Vandermonde factorization

The determinant of the evaluations of the consecutive-degree polynomials $F_0,\ldots,F_m$ is

$$
\det C=
\left(\prod_{k=0}^m\beta_k\right)
\prod_{0\le u<v\le m}
\bigl(\lambda_{T-v}-\lambda_{T-u}\bigr).
\tag{38}
$$

Here $\beta_0=1$, and

$$
\lambda_{T-v}-\lambda_{T-u}
=-(v-u)(C_0-u-v).
\tag{39}
$$

Now

$$
\prod_{0\le u<v\le m}(v-u)=\prod_{k=1}^m k!,
\qquad
\prod_{0\le u<v\le m}(C_0-u-v)
=\prod_{k=1}^m(C_0-k)_{\downarrow k}.
$$

Insert these formulas and (37) into (38); the factorials cancel and give exactly (26).

The positivity assertions are uniform: $k\le m\le\min(q,A,T)$, so the factors in $q_{\downarrow k}$ and $A_{\downarrow k}$ are positive, as are those in $(q+A-k+1)_{\downarrow k}$. The smallest factor in $(A+B+1-k)_{\downarrow k}$ is

$$
A+B+2-2k=M+2T+1-2k\ge M+1>0.
$$

This completes the proof.

## 4. From the joint determinant to the actual common-weight theorem

For each separate primitive pair $\alpha\in P_i(T_C)$, $\beta\in P_j(T_D)$, the global primitive summand $P_{q-r}(T_N)$ contributes precisely the normalized raising vector $K_t\alpha\beta$, where

$$
t=q-r-i-j=T-r,\qquad 0\le t\le\min(A,B).
$$

Because $B\ge T$, the contributing source columns are exactly $t=0,\ldots,m$, and the target degree-$q$ rows are exactly $X^kY^{T-k}\alpha\beta$, $k=0,\ldots,m$. No source columns or target rows have been discarded. Each $S_r(X,Y)$ preserves this separate primitive type and acts as the identity on its internal multiplicity factor.

The determinant in Section 3 therefore proves the full witness decomposition

$$
(T_N)_q=\bigoplus_{r=0}^qS_rP_{q-r}.
\tag{40}
$$

The same-witness isomorphism (6) and the actual identity (15) send its summands, up to the nonzero scalars $\lambda_{q-r}/\lambda_q$, to $U_rP_{q-r}$. This proves (3) at that one actual weight vector.

The matrix of (4), in fixed source and target bases, depends polynomially on the common weights. Its square determinant is nonzero at the witness just proved. Hence its nonvanishing locus is a nonempty Zariski-open set, and (3) holds there. It may be intersected with the balanced-form open for (7), since the same witness belongs to both. This completes the proof of Theorem 1 and the quotient statement (9).

## 5. A fixed residual target for the actual collision family

Specialize to $N=3q$, and retain the earlier collision notation

$$
U=P_{q-1},\qquad V=P_q,\qquad Q=T_{2q+1},\qquad A_0=T_{2q+2}.
$$

On the new joint open, define

$$
B_r=R_G\mu_{L^{2r}J_r}|_{P_{q-r}}\quad(1\le r\le q).
\tag{41}
$$

Equation (9) is the canonical-coordinate direct sum

$$
\boxed{Q=B_1U\oplus K_0,\qquad
K_0=\bigoplus_{r=2}^qB_rP_{q-r}.}
\tag{42}
$$

Here $B_1=R_G\mu_{L^2J_1}$ is exactly the previously certified lowest-block map, and

$$
\dim K_0=\sum_{r=2}^q\dim P_{q-r}
=\binom{3q}{q-2}=\dim A_0.
\tag{43}
$$

For $q=1$, the sum is empty and both sides have dimension zero. Let

$$
\ell_0:Q\longrightarrow U,\qquad
\ell_0B_1=\operatorname{id}_U,\qquad\ker\ell_0=K_0
\tag{44}
$$

be the first coordinate projection of (42). It is rational in the common weights because it is obtained from the inverse of the actual square matrix (9).

The actual filtered coefficient $H$ and its collision rows are those of [the collision reduction](projected-power-collision-reduction.md). Its lowest even block is

$$
\mathcal B_Hu=R_Ga_2(L^2u),\qquad u\in U.
\tag{45}
$$

Under common weight translation, every $J_r$ is unchanged: the extra terms in $(W+tL)^{q-r}$ are multiples of $L$, hence killed by $\pi_{q-r}$. Thus $G$, $R_G$, all $B_r$, $K_0$ and $\ell_0$ are fixed along that family. The established exact leading term is

$$
\mathcal B_{H(w+t)}
=\kappa_q(q+1)(2q+3)t^2B_1+O(t),
\qquad \kappa_q=\frac{q(q+1)}{(q+2)(q+3)}.
\tag{46}
$$

Consequently

$$
\ell_0\mathcal B_{H(w+t)}
=\kappa_q(q+1)(2q+3)t^2\operatorname{id}_U+O(t).
\tag{47}
$$

Its determinant is a nonzero polynomial in $t$. The joint open intersects the nonempty open on which $\ell_0\mathcal B_H$ is invertible. On that open choose

$$
\boxed{
\ell_H=(\ell_0\mathcal B_H)^{-1}\ell_0,
\qquad
\Pi_H=\operatorname{id}_Q-\mathcal B_H\ell_H.}
\tag{48}
$$

Then

$$
\ell_H\mathcal B_H=\operatorname{id}_U,
\qquad\ker\ell_H=K_0,
\qquad\operatorname{im}\Pi_H=K_0.
\tag{49}
$$

The old source correction and retained rows remain exactly

$$
\iota_H(u)=u-L^2\ell_HR_Ga_2(u),\qquad
u\in P_{q+1}\oplus LP_q,
$$

$$
\boxed{
\mathcal S_H(u)=
\bigl(a_0\iota_H(u),\ a_1\iota_H(u),\qquad
\Pi_HR_Ga_2(u),\ HP_Ga_2\iota_H(u)\bigr)
\in A_0\oplus Q\oplus K_0\oplus Q.}
\tag{50}
$$

Thus the reduced target can be chosen **fixed along common translation**, with an explicit direct-sum basis for its $K_0$ block. This is a legitimate coordinate choice for the same reduced operator; every source correction is retained. It does not establish that $\mathcal S_H$ is invertible. It is also not a claim that this particular coordinate chart is regular at every special collision configuration.

## 6. Scope and next use

The new theorem supplies a full same-weight decomposition and a quotient isomorphism, improving the preceding individual intersection result. In a higher-cluster calculation, it can be used to eliminate a jointly identified collection of lower primitive blocks, provided the actual block formulas agree with the displayed multipliers. Unrelated filtered coefficients cannot be replaced by these $J_r$ without such an identification.

The coefficient identity (15), the $S_r$ decomposition, and the explicit determinant are witness calculations. The rank, direct-sum, and rational-coordinate conclusions extend to generic common weights by the actual nonzero square determinant. The $J_r$ are never varied independently.

At the critical ambient size $N=3q-1$, the cancellation isomorphism (6) is unavailable. The proof cannot be continued there with a negative power of $L$, nor can ambient surjectivity replace that isomorphism. The critical primitive determinant and the complete collision square therefore remain open. No new complete RC parameter range is asserted.

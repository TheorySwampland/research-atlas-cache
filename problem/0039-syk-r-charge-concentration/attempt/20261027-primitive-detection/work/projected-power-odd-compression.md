# Odd-algebra compression and Hall positivity

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This note gives a positive Hermitian identity for a compression of the actual rectangle operator. A Hall-orthogonality argument then makes that identity useful beyond the stable total-degree range. The resulting explicit source spaces have dimension exponential in $n=p-1$. Their vectors are generally not highest-weight vectors; propagation below uses a legitimate inverse-Lefschetz construction rather than an unsupported claim of SL2-submodule injectivity.

No finite-parameter enumeration or numerical rank calculation is used. The operator identities and positivity argument are derived here. The two standard Schur-$Q$ facts used to name and count an explicit basis are identified with primary sources in Section 5.

## 1. The actual operator in symmetric-function coordinates

Let $\Lambda=\mathbb C[p_1,p_2,\ldots]$ be the graded algebra of symmetric functions, with $\deg p_k=k$. Write $\operatorname{ev}_N$ for evaluation in $N$ ordinary variables. The source has $p=n+1$ variables, separate degree at most $n$, and total degree at most

$$
D=n(n+1).
$$

For a stable symmetric function $F$, define

$$
D_rF=[x^r]F[X+x].
$$

Since $p_k[X+x]=p_k[X]+x^k$, these operators have the exact generating series

$$
\boxed{
\sum_{r\ge0}D_rt^r
=\exp\left(\sum_{k\ge1}t^k\frac{\partial}{\partial p_k}\right).
}
\tag{1}
$$

They are the usual Hall adjoints $h_r^\perp$, but (1) is sufficient for everything below. Let

$$
E_r=e_r[X\sqcup X],\qquad
\sum_{r\ge0}E_rz^r
=\exp\left(2\sum_{k\ge1}\frac{(-1)^{k-1}}k p_kz^k\right).
$$

Define the stable lift of the actual operator by

$$
\boxed{
\mathcal T_nF
=\sum_{r=0}^n\frac{E_rD_rF}{\binom{2n}{r}}.
}
\tag{2}
$$

If $F$ has separate degree at most $n$ as a stable symmetric function, then $D_rF=0$ for $r>n$. In that case the actual finite-variable identity is

$$
\boxed{
\Psi_p(\operatorname{ev}_{n+1}F)
=\operatorname{ev}_n(\mathcal T_nF).
}
\tag{3}
$$

Indeed, the coefficient of the appended variable is exactly $\operatorname{ev}_n(D_rF)$, and the moment in the [actual rectangle formula](projected-power-rectangle-operator.md) is $\operatorname{ev}_n(E_r)/\binom{2n}{r}$. Thus (2) is the actual moment contraction, with its original normalization.

For homogeneous degree $d\le n$, every symmetric function satisfies the separate-degree requirement, and both evaluations in (3) are injective in that degree. One way to see the latter is to use the monomial symmetric basis: every degree-$d$ partition has length at most $d\le n$. The later high-degree argument does not assume this stable-range faithfulness.

## 2. A positive compression on the odd power-sum algebra

Put

$$
\Gamma=\mathbb C[p_1,p_3,p_5,\ldots],
$$

and let $\rho:\Lambda\to\Gamma$ set every even-indexed power sum to zero. The generator $p_1$ is included. Give $\Gamma$ the positive Hermitian inner product

$$
\boxed{
\langle p_\lambda,p_\mu\rangle_\Gamma
=\delta_{\lambda\mu}\,2^{-\ell(\lambda)}z_\lambda,
\qquad
z_\lambda=\prod_{j\ge1}j^{m_j(\lambda)}m_j(\lambda)!,
}
\tag{4}
$$

where $\lambda,\mu$ have only odd parts. Inner products are conjugate-linear in the first argument.

On this algebra, multiplication by $p_k$, for odd $k$, has adjoint $(k/2)\partial_{p_k}$. Let $q_r\in\Gamma$ be defined by

$$
\sum_{r\ge0}q_rz^r
=\exp\left(2\sum_{k\text{ odd}}\frac{p_kz^k}{k}\right).
\tag{5}
$$

The even-mode projection of $E_r$ is precisely $q_r$. Moreover, (1) restricts to odd derivatives on $\Gamma$, so

$$
\boxed{D_r|_\Gamma=M_{q_r}^{\,*},}
\tag{6}
$$

where $M_{q_r}$ denotes multiplication by $q_r$ and the adjoint is taken using (4). This follows term by term from the generating series: the adjoint of multiplication by the right side of (5) is $\exp(\sum_{k\text{ odd}}z^k\partial_{p_k})$.

Therefore, for every $F\in\Gamma$,

$$
\rho\mathcal T_nF
=\sum_{r=0}^n\frac{M_{q_r}M_{q_r}^{\,*}F}{\binom{2n}{r}},
$$

and hence

$$
\boxed{
\langle F,\rho\mathcal T_nF\rangle_\Gamma
=\sum_{r=0}^n\frac{\|D_rF\|_\Gamma^2}{\binom{2n}{r}}
\ge\|F\|_\Gamma^2.
}
\tag{7}
$$

The term $r=0$ is the identity. Every denominator is positive. This is a positive identity on a compressed operator, not a claim that the full operator is positive on all symmetric functions.

In particular, (3) and stable-range faithfulness already prove

$$
\boxed{
\Psi_p\text{ is injective on }
\operatorname{ev}_{n+1}(\Gamma_d)
\quad(0\le d\le n).
}
\tag{8}
$$

This is a whole mixed-power-sum space, rather than a fixed-multiplier family.

## 3. Hall orthogonality removes the total-degree restriction

Let $\langle\ ,\ \rangle_{\mathrm H}$ be the Hall Hermitian inner product on $\Lambda$:

$$
\langle p_\lambda,p_\mu\rangle_{\mathrm H}
=\delta_{\lambda\mu}z_\lambda.
$$

The ordinary Schur functions are orthonormal. Consequently, if

$$
I_n=\ker\operatorname{ev}_n,
$$

then

$$
I_n=\operatorname{span}\{s_\lambda:\ell(\lambda)>n\},
\qquad
I_n^\perp=\operatorname{span}\{s_\lambda:\ell(\lambda)\le n\}.
\tag{9}
$$

Here evaluation kills precisely the Schur functions with too many rows, while the remaining finite-variable Schur polynomials are independent.

For a scalar $a$, write $\sigma_a(p_k)=ap_k$. In particular, $\sigma_2F=F[X\sqcup X]$. This duplicates the alphabet; it is not the substitution $x_i\mapsto2x_i$. The norms in (4) give, for $F\in\Gamma$ and $Z\in\Lambda$,

$$
\boxed{
\langle\sigma_{1/2}F,Z\rangle_{\mathrm H}
=\langle F,\rho Z\rangle_\Gamma.
}
\tag{10}
$$

Combining (7) and (10) proves the following criterion.

**Hall-test criterion.** Let $\mathcal G\subset\Gamma$ be a linear space such that every $G\in\mathcal G$ satisfies

$$
G\in I_n^\perp,
\qquad
F:=\sigma_2G\text{ has stable separate degree at most }n.
\tag{11}
$$

Then the actual map $G\mapsto\Psi_p(\operatorname{ev}_{n+1}\sigma_2G)$ is injective on $\mathcal G$.

To prove it, suppose its value on $G$ is zero. Equation (3) gives $\mathcal T_nF\in I_n$. By the first condition in (11),

$$
0=\langle G,\mathcal T_nF\rangle_{\mathrm H}
=\langle F,\rho\mathcal T_nF\rangle_\Gamma
\ge\|F\|_\Gamma^2.
$$

Hence $F=G=0$. Notice that the finite-variable output need not be faithful in its total degree: the test vector $G$ annihilates its evaluation kernel. This is the point that makes the criterion stronger than (8).

## 4. A whole bounded odd-algebra sector

For $M\ge0$, define

$$
\Gamma^{\le M}
=\{G\in\Gamma:\text{every monomial has exponent at most }M
\text{ in each ordinary variable}\}.
\tag{12}
$$

The usual involution satisfies $\omega(p_k)=(-1)^{k-1}p_k$ and $\omega(s_\lambda)=s_{\lambda'}$. Thus every $G\in\Gamma$ is fixed by $\omega$.

A symmetric function of separate degree at most $M$ has Schur support only at partitions with $\lambda_1\le M$. This follows from the dominance-triangular change of basis between monomial and Schur functions. If it is also fixed by $\omega$, its Schur support has $\ell(\lambda)\le M$ as well. Therefore

$$
\Gamma^{\le M}\subset I_n^\perp\qquad(M\le n).
\tag{13}
$$

Duplicating the alphabet combines the exponents of two ordinary variables, so $\sigma_2G$ has separate degree at most $2M$ whenever $G\in\Gamma^{\le M}$. The Hall-test criterion yields

$$
\boxed{
\Psi_p\text{ is injective on }
\operatorname{ev}_{n+1}\sigma_2(\Gamma^{\le M})
\quad\text{whenever }2M\le n.
}
\tag{14}
$$

There is no total-degree restriction in (14). The source realization is faithful: $\sigma_2G\in\Gamma$ is $\omega$-invariant and has separate degree at most $n$, hence has Schur support in the $n\times n$ square. Evaluating it in $n+1$ variables cannot kill a nonzero element. Faithfulness also follows directly from the injective conclusion of the Hall-test criterion.

## 5. Explicit Schur-$Q$ basis and primary-source input

Only the following standard Schur-function facts beyond the elementary Hall identities are imported here. For strict partitions $\lambda$:

1. The Schur $P_\lambda$ form a basis of $\Gamma$, and $Q_\lambda=2^{\ell(\lambda)}P_\lambda$.
2. Their Schur expansions are dominance triangular:
   $P_\lambda=s_\lambda+\sum_{\nu<\lambda}c_{\lambda\nu}s_\nu$.

Both statements are explicitly recorded in the primary research paper of Hamaker, Marberg and Pawlowski [HMP]: Section 2.4 gives the odd-power-sum basis, the introduction gives the $P/Q$ normalization, and the proof of Corollary 4.42 states the displayed dominance expansion. No positivity theorem about our operator is taken from that paper. The functions $q_r$ in (5) are the one-row $Q$-functions; their generating formula and the general Pfaffian construction are given in [Okada, Theorem 4.1].

These facts make (14) fully explicit:

$$
\boxed{
\Gamma^{\le M}
=\operatorname{span}\{Q_\lambda:\lambda\text{ strict},\ \lambda_1\le M\}.
}
\tag{15}
$$

For the forward inclusion, expand a bounded $G\in\Gamma$ in the $Q$-basis. If a partition with $\lambda_1>M$ occurred, select one maximal in dominance among those occurring. Any partition dominating it also has first part greater than $M$. The coefficient of its leading Schur function therefore cannot cancel, contradicting the separate-degree bound. The reverse inclusion follows directly from the dominance expansion.

Strict partitions with largest part at most $M$ are exactly subsets of $\{1,\ldots,M\}$. Thus

$$
\boxed{
\dim\operatorname{ev}_{n+1}\sigma_2(\Gamma^{\le M})=2^M,
\qquad
\sum_d\dim(\Gamma^{\le M}_d)t^d
=\prod_{j=1}^M(1+t^j).
}
\tag{16}
$$

Its largest total degree is $M(M+1)/2$. Therefore (14) already supplies an exponentially large actual injective source space and, by averaging over these degrees, a homogeneous component of dimension at least $2^M/[1+M(M+1)/2]$.

### A larger explicit admissible set

Dominance yields a sharper separate-degree estimate after alphabet duplication. Every monomial appearing in $Q_\lambda$ has the sum of its two largest exponents at most $\lambda_1+\lambda_2$, with $\lambda_2=0$ for a one-part partition. Hence

$$
\deg_{x_i}\sigma_2Q_\lambda\le\lambda_1+\lambda_2.
\tag{17}
$$

Also $Q_\lambda\in\Gamma$, so its Schur support has length at most $\lambda_1$. The Hall-test criterion applies simultaneously to the whole space

$$
\boxed{
\mathcal A_n
=\operatorname{span}
\{\operatorname{ev}_{n+1}\sigma_2Q_\lambda:
\lambda\text{ strict},\ \lambda_1+\lambda_2\le n\},
\qquad
\Psi_p|_{\mathcal A_n}\text{ injective}.
}
\tag{18}
$$

The empty partition is included. This is a joint statement for arbitrary linear combinations of the displayed source polynomials.

Let $s_L=\min\{L-1,n-L\}$. Choosing the largest part $L$ leaves an arbitrary subset of $\{1,\ldots,s_L\}$. Thus the exact degree enumerator and total dimension are

$$
\boxed{
B_n(t):=\sum_dc_{n,d}t^d
=1+\sum_{L=1}^nt^L\prod_{i=1}^{s_L}(1+t^i),
\qquad c_{n,d}=\dim(\mathcal A_n\cap V_d),
}
\tag{19}
$$

$$
\boxed{
\dim\mathcal A_n=
\begin{cases}
2^{M+1}-1,&n=2M,\\
3\cdot2^M-1,&n=2M+1.
\end{cases}
}
\tag{20}
$$

The largest degree in (19) is

$$
L_n=
\begin{cases}
M(M+1)/2+1,&n=2M,\\
(M+1)(M+2)/2,&n=2M+1.
\end{cases}
\tag{21}
$$

These formulas follow by summing or maximizing $L+s_L(s_L+1)/2$; they are all-parameter identities, not enumerated rank computations. At some single degree,

$$
\boxed{
c_{n,d}\ge\frac{\dim\mathcal A_n}{L_n+1}.
}
\tag{22}
$$

Thus a same-degree actual source-image multiplicity grows exponentially in $n$, up to a quadratic divisor.

### An explicit common degree

One can avoid the existential choice of degree in (22). Put

$$
h=\lfloor n/4\rfloor,\qquad r=\lfloor h/2\rfloor.
$$

Among the $h$ disjoint pairs $\{i,2h+1-i\}$, $1\le i\le h$, choose exactly $r$ pairs. Their union is a strict partition with largest part at most $2h\le\lfloor n/2\rfloor$. For a nonempty choice its two largest parts have sum at most $4h-1\le n$, so it also lies in the sharper admissible set (18). Every choice has degree

$$
d=r(2h+1).
$$

The corresponding source images $\Psi_p(\sigma_2Q_\lambda)$ are jointly independent by (14), giving

$$
\boxed{
\dim\text{ a specified injective subspace of }V_{r(2h+1)}
\ge\binom hr\ge\frac{2^h}{h+1}.
}
\tag{23}
$$

The final inequality follows because the central binomial coefficient is largest among the $h+1$ coefficients whose sum is $2^h$. The family is nonconstant for $n\ge8$; for $n\ge16$ this common degree lies above the prior complete low-degree band. These are independent source vectors in one degree, not asserted highest-weight vectors.

## 6. Legitimate degree lifting without a highest-weight assumption

The odd-algebra spaces generally are not killed by $e_X=\sum_i\partial_{X_i}$. In particular, the stable odd algebra includes $p_1$, and differentiating another odd power sum produces an even power sum. Directly applying the highest-vector string propagation theorem would be unjustified.

There is a valid replacement. Let $V$ be the original finite-dimensional source SL2 module, with degree operators

$$
e=\sum_i\partial_{X_i},\qquad
f=\sum_i(X_i^2\partial_{X_i}-nX_i),
$$

and let $U\subseteq V_d$ be any subspace on which the actual $\Psi_p$ is injective, with $d\le D/2$. For

$$
d\le j\le D-d,\qquad k=j-d,
$$

the operator $e^kf^k:V_d\to V_d$ is invertible. To verify this, take a source string beginning at highest degree $a\le d$. On its degree-$d$ line the eigenvalue is

$$
(-1)^k(d-a+1)_{\uparrow k}(D-j-a+1)_{\uparrow k},
\tag{24}
$$

which is nonzero throughout the displayed range. Here $(z)_{\uparrow k}$ is the rising factorial.

Define the canonical right inverse

$$
\boxed{
\mathcal L_{j,d}
=f^k(e^kf^k|_{V_d})^{-1}:V_d\longrightarrow V_j.
}
\tag{25}
$$

It satisfies $e^k\mathcal L_{j,d}=\mathrm{id}_{V_d}$. The [established covariance](projected-power-rectangle-operator.md) $e_Y\Psi_p=\Psi_pe$ therefore proves

$$
\boxed{
\Psi_p\text{ is injective on }\mathcal L_{j,d}U.
}
\tag{26}
$$

Indeed, a zero image would lower to a zero image in $U$, and then the right-inverse identity forces the source vector to vanish. Different $j$ can be combined by graded direct sum, giving an injective space of dimension $(D-2d+1)\dim U$. It need not be an SL2 submodule.

For the graded space (18), this gives the safe degreewise lower bound

$$
\boxed{
r_n(j)=\max_{0\le d\le\min\{j,D-j,L_n\}}c_{n,d}.
}
\tag{27}
$$

One chooses a single maximizing detected component before lifting to each degree. The quantities $(D-2d+1)c_{n,d}$ must not simply be summed over $d$: lifted spaces starting at different degrees have not been proved jointly independent in their overlaps. With any older certified injective degree profile $u(j)$, one may safely use $\max\{u(j),r_n(j)\}$ at each degree, since different degrees cannot cancel under $\Psi_p$.

## 7. The stable odd-power space and a strict comparison with the old low band

For completeness, (8) has a different and useful profile. Let $o(d)$ count partitions of $d$ into odd parts, including $o(0)=1$. Then

$$
\dim\Gamma_d=o(d),\qquad
\sum_{d\ge0}o(d)t^d
=\prod_{k\ge0}\frac1{1-t^{2k+1}}
=\prod_{k\ge1}(1+t^k).
\tag{28}
$$

Since adjoining a part one is injective, $o(d)$ is nondecreasing. Applying (25) with $d=\min\{n,j,D-j\}$ gives an injective degreewise space of dimension

$$
o(\min\{n,j,D-j\}).
\tag{29}
$$

Its whole graded direct sum has dimension

$$
(D-2n+1)o(n)+2\sum_{d=0}^{n-1}o(d).
\tag{30}
$$

The initial degrees $d\le b:=\lceil(n+1)/2\rceil$ were already covered by the [complete low-degree theorem](projected-power-degree-band.md). The genuinely new input-degree range for (8) is $b<d\le n$. No claim is made that these odd-power spaces are highest-weight spaces.

There is an exact elementary comparison with the [old canonical submodule](projected-power-string-injection.md) generated by all highest spaces through $b$. That submodule has dimension $\operatorname{part}(b)$ in every degree $j\in[n,D-n]$.

If $n=2s+1$, a partition $\lambda$ of $s+1$ maps injectively to an odd partition of $n$ by replacing each part $a$ by $2a-1$ and adding $\ell(\lambda)-1$ extra ones. If the target has $u$ ones and $v$ non-one parts, then $u\ge v-1$ and the original number of parts equal to one is $(u-v+1)/2$, so the map is injective. Odd partitions having exactly three non-one parts and no ones are disjoint from this image; they are counted by $\operatorname{part}_{\le3}(s-4)$. Hence

$$
\boxed{
o(2s+1)\ge\operatorname{part}(s+1)
+\operatorname{part}_{\le3}(s-4)\qquad(s\ge4).
}
\tag{31}
$$

If $n=2s$, use the same map with $\ell(\lambda)-2$ extra ones, on partitions of $s+1$ having at least two parts. The original number of ones is now $(u-v+2)/2$. Odd partitions with exactly four non-one parts and no ones are disjoint from its image, giving

$$
\boxed{
o(2s)\ge\operatorname{part}(s+1)-1
+\operatorname{part}_{\le4}(s-6)\qquad(s\ge6).
}
\tag{32}
$$

Here $\operatorname{part}_{\le a}(t)$ counts partitions into at most $a$ parts. The extra counts follow by writing the three or four odd parts as $2\nu_i+3$, allowing zeros among the $\nu_i$.

Thus $o(n)>\operatorname{part}(b)$ for every odd $n\ge9$ and every even $n\ge16$. In the even case, $s-6\ge2$ gives at least two partitions with at most four parts. Replacing the old degreewise space by (29) on the central interval consequently improves the low-band-submodule rank certificate by at least

$$
\boxed{
(D-2n+1)\max\{o(n)-\operatorname{part}(b),0\}.
}
\tag{33}
$$

This compares against that specific previously proved full-low-band certificate. Comparison with all later detected families uses the degreewise maximum rule after (27), not unsupported addition of dimensions.

## 8. Scope and remaining obstacles

The new positive identity proves joint injectivity for whole spaces of mixed odd-power expressions, and the Hall-test criterion produces large explicit spaces without a stable total-degree restriction. The exponential-in-$n$ dimensions in (20), (22), and (23) refer to actual source images; they are not statements of highest-weight multiplicity.

Centering is not used in these proofs and does not commute with the odd-mode projection. In the stable range, the only translation-invariant elements of $\Gamma$ are constants: in

$$
e_XF=(n+1)\partial_{p_1}F+
\sum_{k\ge3,\ k\text{ odd}}k p_{k-1}\partial_{p_k}F,
$$

the independent even power sums force all displayed derivatives to vanish. Thus the passage to highest-weight spaces requires additional work. The inverse-Lefschetz construction (25) is the propagation actually proved here.

The positive compression on $\Gamma$ also does not make the general finite-population moment functional positive. The signs of the omitted even modes prevent that inference. Full rectangle injectivity, full highest-weight detection, and the determinant scalar remain unresolved.

## Primary sources used

- **[HMP]** Z. Hamaker, E. Marberg, B. Pawlowski, *Schur P-positivity and involution Stanley symmetric functions*, arXiv:1701.02824v4, [primary full text](https://arxiv.org/html/1701.02824v4). The imported facts are the odd-power-sum basis and $P/Q$ normalization in the introduction and Section 2.4, and the dominance expansion explicitly stated in the proof of Corollary 4.42. Their application to the actual operator, alphabet duplication, Hall testing, degree bounds and counts in this note are new deductions here.
- **[Okada]** S. Okada, *Pfaffian Formulas and Schur Q-Function Identities*, arXiv:1706.01029v1; *Advances in Mathematics* 353 (2019), 446–470, [primary full text](https://arxiv.org/html/1706.01029v1). Theorem 4.1, equations (4.1)–(4.3), supplies the standard one-row generating series and Pfaffian definition of the named $Q_\lambda$ functions. No operator-injectivity statement is imported from this source.

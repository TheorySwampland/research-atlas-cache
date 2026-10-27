# Balanced primitive Frobenius forms and their signatures

Date: 2026-10-28 (Asia/Shanghai).

**Status.** The nondegeneracy, canonical splitting, signature, and trace statements below are proved for the displayed general parameters. They concern actual projected powers, with one common witness for all permitted exponents. The critical primitive determinant and the reduced double-collision square remain open. This note extends the balanced case with no additional power of $L$ in [the primitive Frobenius theorem](projected-power-primitive-frobenius.md); it does not repeat the already established ambient rank theorem.

## 1. Statement

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i\partial_{z_i},
$$

where $f$ means linear deletion on the squarefree basis. Let $P_r=\ker f|_{(T_N)_r}$, let $\pi_r$ be the coefficient-orthogonal projection onto $P_r$, and write

$$
\mathcal F_N(v)=[z_1\cdots z_N]v,\qquad
\mu_b(i)=\binom bi-\binom b{i-1}.
$$

Fix $a\ge1$, $N\ge2a$, $k\ge1$, and $c,r\ge0$ with

$$
ka+c+2r=N.
\tag{1}
$$

Put

$$
W=\sum_iw_i z_i,\qquad g=\pi_a(W^a),\qquad M=N-2a+1.
$$

**Theorem 1.** The symmetric form

$$
\mathcal B_{k,c}(x,y)=\mathcal F_N(L^cg^kxy),\qquad x,y\in P_r,
\tag{2}
$$

has the following exact alternatives.

1. If $k=1$ and $a>2r$, its multiplier $L^cg$ is zero for every choice of weights and, more generally, for every $g\in P_a$.
2. If $k=1$ and $a\le2r$, the form is nondegenerate for generic actual weights.
3. If $k\ge2$, the form is nondegenerate for generic actual weights.

For fixed $N,a$, all the nondegeneracy assertions hold on a single nonempty Zariski-open set. This open set meets the real locus with pairwise-distinct weights.

Thus the only zero case in (1) is exactly the first-power obstruction forced by the primitive string. Nondegeneracy of (2) is stronger than injection of multiplication on $P_r$: it proves injection after the additional primitive Frobenius projection.

## 2. The same actual witness works for all exponents

Split the sites into $C,D$ with $|C|=a$, $|D|=N-a$, and choose $W=L_C$. The normalized invariant primitive is

$$
G=\sum_{u=0}^a(-1)^u\binom{M+u-1}{u}L_C^uL_D^{a-u},
\qquad
g=\lambda_aG,\quad
\lambda_a=\frac{(-1)^aa!}{(M+1)_a}\ne0.
\tag{3}
$$

This is the actual projected power, with the scalar and primitive recurrence established in [the earlier Frobenius proof](projected-power-primitive-frobenius.md). Formula (3) is used with its original normalization.

For $0\le u\le a$, the coefficient of $L_C^uL_D^{ka+c-u}$ in $L^cG^k$ is

$$
(-1)^u\binom{\nu+u-1}{u},\qquad \nu=kM-c,
\tag{4}
$$

provided $\nu>0$. Indeed the relevant prefix of the coefficient series is

$$
(1+x)^c(1+x)^{-kM}=(1+x)^{-\nu}.
$$

Terms of $C$ degree greater than $a$ cannot affect that prefix. Terms that vanish because of a Boolean degree bound can be discarded after multiplying; they do not affect the surviving coefficients used below.

If $k=1$, (1) gives $\nu=2r-a+1$, which is positive exactly when $a\le2r$. If $a>2r$, then $c\ge M$ and $L^cg=0$ by primitivity. If $k\ge2$, then

$$
c=N-ka-2r\le N-2a=M-1,
$$

so $\nu=kM-c\ge(k-1)M+1>0$. These are precisely the three cases of the theorem.

## 3. Noncancellation on every primitive pair

For a separate primitive pair of degrees $i,j$, put

$$
A=a-2i,\qquad B=N-a-2j,\qquad t=r-i-j.
$$

It contributes to $P_r(T_N)$ exactly when

$$
0\le t\le\min(A,B).
\tag{5}
$$

For $\alpha\in P_i(T_C)$ and $\beta\in P_j(T_D)$ the global primitive lift is

$$
K(\alpha,\beta)=\sum_{v=0}^t d_vL_C^vL_D^{t-v}\alpha\beta,
\qquad d_0=1,
$$

$$
d_{v+1}=-\frac{(t-v)(B-t+v+1)}{(v+1)(A-v)}d_v.
\tag{6}
$$

Thus $(-1)^vd_v>0$. These pair spaces decompose $P_r$ into distinct $S_C\times S_D$ irreducible types, as in the earlier two-string decomposition. The invariant form (2) is orthogonal between different types.

On one type its coefficient before the two separate primitive Frobenius pairings is $\lambda_a^k$ times

$$
S_{i,j}=\sum_{\substack{0\le u\le a,\ 0\le v,w\le t\\u+v+w=A}}
(-1)^u\binom{\nu+u-1}{u}d_vd_w.
\tag{7}
$$

All summands have sign $(-1)^A$. There is a surviving term with $u=A$, $v=w=0$. Its $D$ degree in the multiplier is $ka+c-A=N-2r-A$, and

$$
ka+c-A\le N-a\quad\Longleftrightarrow\quad i\le r.
$$

The latter follows from (5). After the two source lifts are included the $D$-raising degree is exactly $B$, since $ka+c+2t=A+B$. Consequently the indicated term is not lost to a Boolean degree bound and $S_{i,j}\ne0$.

The separate primitive Frobenius pairings are

$$
\mathcal F_a(L_C^A\alpha\alpha')=(-1)^iA!\langle\alpha,\alpha'\rangle,
\qquad
\mathcal F_{N-a}(L_D^B\beta\beta')=(-1)^jB!\langle\beta,\beta'\rangle.
\tag{8}
$$

They are nondegenerate. Equations (7)-(8) therefore prove nondegeneracy on every primitive pair, hence on all of $P_r$ at the same witness (3). The determinant is polynomial in the actual weights, proving Theorem 1. There are only finitely many admissible $(k,c,r)$ for fixed $N,a$, and the witness works for all of them; their nonvanishing opens have nonempty intersection. Small real perturbations of the witness yield pairwise-distinct weights while retaining all these determinants.

## 4. Exact signature and a universal first-power obstruction to positivity

At the real witness (3), the sign on the pair type $(i,j)$ is

$$
\operatorname{sgn}\mathcal B_{k,c}|_{(i,j)}
=(-1)^{ka+A+i+j}=(-1)^{(k+1)a+i+j}.
\tag{9}
$$

Consequently the positive and negative indices are exactly

$$
b_\pm=\sum_{\substack{(i,j)\text{ satisfying }(5)\\
(-1)^{(k+1)a+i+j}=\pm1}}
\mu_a(i)\mu_{N-a}(j).
\tag{10}
$$

When $r\ge1$, both signs occur: the two types $i=0,j=r$ and $i=0,j=r-1$ are admissible. Indeed $N-a\ge2r$ follows from (1), and their $t$ values are zero and one. Their multiplicities are positive. Hence all the nonzero balanced forms with $r\ge1$ are indefinite at this witness and at nearby distinct real configurations.

For the first power there is a stronger statement applying to every nonzero real primitive multiplier, not merely to this witness.

**Theorem 2.** Suppose $a\le2r$ and $c=N-a-2r\ge0$. Define, for arbitrary $v\in P_a$,

$$
B_v=\pi_r\star\,M_{L^cv}|_{P_r}:P_r\longrightarrow P_r.
\tag{11}
$$

The linear map $v\mapsto B_v$ is injective, every $B_v$ is symmetric, and

$$
\operatorname{tr}B_v=0.
\tag{12}
$$

In particular, for every nonzero real $v\in P_a$, the form $\mathcal F_N(L^cvxy)$ on $P_r$ is indefinite, whether or not it is nondegenerate.

**Proof.** Symmetry follows from the Frobenius product. The map (11) is $S_N$-equivariant. The standard Boolean primitive decomposition identifies $P_a$ with the irreducible two-row Specht module $(N-a,a)$. The map is nonzero by Theorem 1, so its kernel, an invariant subspace of $P_a$, is zero. For the trace, $v\mapsto\operatorname{tr}B_v$ is an invariant linear functional on $P_a$, and $P_a$ contains no trivial summand because $a\ge1$. It therefore vanishes. Equivalently, averaging $v$ over permutations gives a multiple of $L^a$ which is also primitive, hence zero. If $v$ is nonzero and real, $B_v$ is a nonzero real symmetric matrix of trace zero. It must have both positive and negative eigenvalues. $\square$

This excludes proving the critical problem by making one of these first-power auxiliary forms positive definite through a choice of real weights or an overall scalar. It does not obstruct their proved nondegeneracy, or positivity in a different pairing or on a different source space.

## 5. Canonical splitting after the actual multiplier

On the open set of Theorem 1, put $u=L^cg^k$, of degree $N-2r$. Then

$$
\boxed{(T_N)_{N-r}=uP_r\oplus f(T_N)_{N-r+1}.}
\tag{13}
$$

To prove this, linear deletion is self-adjoint for the top Frobenius pairing, so $f(T_N)_{N-r+1}$ is the annihilator of $P_r$ in $(T_N)_{N-r}$. Its dimension is $\binom N{r-1}$, because deletion is injective above the middle degree. The remaining dimension is $\dim P_r$, and (2) is nondegenerate on the multiplier image. This proves the direct sum.

In particular every $x\in(T_N)_{N-r}$ has a unique expression

$$
x=uP_ux+fR_ux,
\qquad
P_ux=B_u^{-1}\pi_r\star x,
\tag{14}
$$

where $B_u=\pi_r\star M_u|_{P_r}$ and $R_ux\in(T_N)_{N-r+1}$. The inverse defining $R_u$ is the fixed inverse of $f$ onto its image. The only varying inverse is the separately proved nondegenerate primitive form. This splitting retains the same actual weights in every occurrence of $g$.

## 6. Consequences at the current collision and critical maps

For the collision notation $|B|=3q$, $G=\pi_qW^q$, and $J=\pi_{q-1}W^{q-1}$, the new statement gives, for $q\ge2$,

$$
\mathcal F_{3q}(LJ\beta\gamma)\quad\text{nondegenerate on }P_q(T_{3q}),
\tag{15}
$$

in addition to the earlier form $\mathcal F_{3q}(G\beta\gamma)$. Both are nondegenerate simultaneously for generic common weights, since each determinant is a nonzero polynomial in that same irreducible parameter space. The canonical splitting (13) applies to $LJ$ as well as to $G$. At $q=1$, $J=1$ and (15) is the usual Boolean Lefschetz form; it is treated directly, outside the hypothesis $a\ge1$ of Theorem 2.

For the original critical $N=3p-1$, $h=\pi_pW^p$, and $p\ge2$, the form

$$
\mathcal F_{3p-1}(Lh\alpha\beta)
\quad\text{on }P_{p-1}(T_{3p-1})
\tag{16}
$$

is generically nondegenerate. Thus

$$
(T_{3p-1})_{2p}=LhP_{p-1}\oplus f(T_{3p-1})_{2p+1}.
\tag{17}
$$

The first-power forms (15), when $q\ge2$, and (16) are trace-free and indefinite at every nonzero real primitive multiplier. They supply genuine inverses and target decompositions, but they do not settle the restriction of $h$ to $P_p$, the graph slope $\Theta_h$, or the actual collision square $\mathcal T_H$. In particular, the first summand in (17) is the image of $Lh$ on $P_{p-1}$; it must not be substituted for the unknown image of $h$ on $P_p$.

## Source and verification boundary

The proof uses the already established actual two-cluster projector, Boolean primitive decomposition, and elementary coefficient identity (4). The standard irreducibility of the Boolean primitive Specht module is the same representation-theoretic input used in the preceding two-cluster notes. No new external rank theorem, finite $(q,N)$ calculation, numerical rank certificate, or independent variation of correlated coefficients is used.

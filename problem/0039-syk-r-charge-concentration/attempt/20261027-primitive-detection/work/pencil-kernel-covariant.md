# Exact kernel covariant of the raw primitive two-form pencil

Date: 2026-10-28 (Asia/Shanghai).

Status: proved, with two explicitly identified primary inputs of Dunkl. For every $s\ge2$, the primitive polynomial kernel generator of the actual raw two-form tensor has degree exactly $2s$. The construction starts with a specified nonsymmetric Jack polynomial, proves its actual Boolean multiplication identity, and extends it polynomially to all symplectic two-forms by matrix powers and Pfaffian invariants.

Consequently a generic actual raw two-form pencil has one right minimal index, equal to $2s$, and no polynomial kernel in any degree below $2s$. This strengthens the earlier bound $d\ge s$. It does not establish injectivity after the actual shared-base and lower-source quotient, or after adding the fixed higher-critical contribution.

**Existing dependencies.** The [top primitive theorem](pencil-top-primitive.md) supplies the actual lower-source elimination, the independently free primitive two-form coefficient pair, the generic-corank-one theorem for the raw tensor, and the earlier polynomial-kernel framework. The [symplectic-line reduction](symplectic-line-pencil.md) supplies the shared-base setting and the exact degree-one pencil test. These are inherited inputs; the generic-corank-one theorem is not independently rechecked here. The new primary inputs are identified precisely in Section 2. No finite parameter example, numerical rank, free-matrix replacement, or stability assumption is used.

## 1. The actual tensor and the result

Let
$$
\dim W=2n=6s+2,\qquad n=3s+1,
$$
and let $L$ be the fixed symplectic Lefschetz form. Put
$$
E=P_L^2W,\qquad X=P_L^{2s}W,\qquad Y=P_L^{2s+2}W.
$$
The actual tensor is
$$
R_\eta:X\longrightarrow Y,\qquad
R_\eta(u)=\pi_Y(\eta\wedge u).
\tag{1}
$$
This is exactly the free lowest-critical coefficient action left by the preceding top primitive reduction, before the target quotient.

**Theorem.** There is an explicitly constructible homogeneous
$\operatorname{Sp}(W)$-equivariant polynomial
$$
\boxed{
\kappa_s:E\longrightarrow X,\qquad
\deg\kappa_s=2s,
}
\tag{2}
$$
whose coordinates have gcd one and which satisfies
$$
R_\eta\kappa_s(\eta)=0\qquad\text{for every }\eta\in E.
\tag{3}
$$
With $S=\mathbb C[E]$, the entire polynomial kernel is
$$
\boxed{\ker_S R=S\,\kappa_s.}
\tag{4}
$$
For a generic actual pair $(\eta_0,\eta_1)\in E^2$,
$$
\boxed{
\ker_{\mathbb C[x,y]}
\bigl(xR_{\eta_0}+yR_{\eta_1}\bigr)
=\mathbb C[x,y]\,
\kappa_s(x\eta_0+y\eta_1).
}
\tag{5}
$$
The displayed generator has no nonconstant common factor and has degree exactly $2s$.

Thus the degree-$m$ homogeneous kernel dimension is exactly
$$
\boxed{\max\{m-2s+1,0\}.}
\tag{6}
$$
The raw polynomial kernel module is $\mathbb C[x,y](-2s)$. In matrix-pencil language, its unique right minimal index is $2s$; no assertion about the other Kronecker blocks is needed.

## 2. Two primary inputs and their specialization

Use the ordinary scalar Dunkl operators on $\mathbb C[a_1,\ldots,a_n]$:
$$
\mathcal D_i^{(k)}
=\partial_{a_i}
+k\sum_{j\ne i}\frac{1-\tau_{ij}^{a}}{a_i-a_j},
\qquad
k_0=-\frac1{s+1}.
\tag{7}
$$
Here $\tau_{ij}^{a}$ interchanges the two indicated weight variables.

The adopted primary statements are:

1. C. F. Dunkl, *Singular polynomials for the symmetric groups*, arXiv:math/0403277v1, Proposition 4 and Proposition 8, together with the equal-entry symmetry stated in Section 4. These give the regular, nonzero monic nonsymmetric Jack polynomial
   $$
   f_0(a)=\zeta^x_{\lambda}(a;k_0),\qquad
   \lambda=(2^s,0^{2s+1}),
   \tag{8}
   $$
   whose $S_n$-orbit is an irreducible singular-polynomial module of type
   $$
   \tau=(2s+1,s).
   \tag{9}
   $$
   Every orbit polynomial is homogeneous of degree $2s$, is annihilated by every operator (7), and $f_0$ is invariant under $S_s\times S_{2s+1}$.

2. C. F. Dunkl, *Singular polynomials and modules for the symmetric groups*, arXiv:math/0501494v1, Theorem 2. For a reduced parameter $-m/q$, a nonzero irreducible singular-polynomial module of type $\sigma$ requires
   $$
   q\mid(\sigma_i+1)\qquad(1\le i<\ell(\sigma)).
   \tag{10}
   $$
   At $k_0=-1/(s+1)$, this excludes the type
   $$
   \tau'=(2s,s+1),
   \tag{11}
   $$
   since $s+1$ does not divide $2s+1=2(s+1)-1$.

The source conditions in the first statement are explicit: in Proposition 8 take the number of variables $N=n=3s+1$, $\mu=2s+1$, and $m=2$. Then
$$
\gcd(m,\mu+1)=2<
\frac{\mu+1}{N-\mu}=\frac{2s+2}{s},
$$
and $-m/(\mu+1)=k_0$. The orbit degree is $m(N-\mu)=2s$. Thus no unspecified Jack specialization or singular-parameter regularity is being assumed.

The PDFs inspected for these exact statements are:

- https://arxiv.org/pdf/math/0403277
- https://arxiv.org/pdf/math/0501494

Only these two specialized facts are imported. The connection with (1), polynomial extension to all two-forms, and gcd argument below are supplied here.

## 3. A concrete Boolean-valued singular polynomial

Let
$$
B_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad
e_i(u)=z_i u,\qquad f_i(z_I)=
\begin{cases}z_{I\setminus\{i\}},&i\in I,\\0,&i\notin I,\end{cases}
$$
$$
L_B=\sum_i e_i,\qquad f_B=\sum_i f_i,\qquad
P_r(B_n)=\ker f_B|_{(B_n)_r}.
\tag{12}
$$
The $S_n$-module $P_r(B_n)$, for $r\le n/2$, is the irreducible two-row representation of type $(n-r,r)$. The standard Boolean Lefschetz decomposition gives
$$
(B_n)_s=P_s(B_n)\oplus L_B(B_n)_{s-1},
\tag{13}
$$
and the second summand has only the types $(n-r,r)$ with $r<s$.

For each $s$-subset $I$, choose a permutation carrying
$I_0=\{1,\ldots,s\}$ to $I$, and let $F_I(a)$ be its action on $f_0$. This is well defined because of the block invariance of (8). Define
$$
\boxed{
K_s(a,z)=\sum_{|I|=s}F_I(a)z_I.
}
\tag{14}
$$
This is a nonzero $S_n$-equivariant polynomial map in the weights, homogeneous of degree $2s$.

The map $(B_n)_s\to\operatorname{span}\{F_I\}$ sending $z_I$ to $F_I$ is equivariant and its image is the type (9). Therefore it annihilates $L_B(B_n)_{s-1}$. Transposing in the squarefree-monomial pairing gives
$$
f_B K_s=0,\qquad K_s(a,-)\in P_s(B_n).
\tag{15}
$$
Every coordinate of $K_s$ is singular:
$$
\mathcal D_i^{(k_0)}K_s=0\qquad(1\le i\le n).
\tag{16}
$$
Also $\sum_i\mathcal D_i^{(k)}=\sum_i\partial_{a_i}$. Hence
$$
K_s(a+c\mathbf1,z)=K_s(a,z).
\tag{17}
$$
In particular its restriction to centered weights is nonzero.

## 4. Exact actual-operator identification

Write $W_a=\sum_i a_i e_i$, and let $\pi_{r}$ denote Boolean primitive projection onto $P_r(B_n)$. The actual diagonal restriction of (1) on the zero-singleton sector is
$$
u\longmapsto\pi_{s+1}(W_a u).
\tag{18}
$$
We now prove that (14) belongs to its kernel; this is the step not supplied by an abstract isotype comparison.

Let $N_i=e_i f_i$ be the Boolean occupation operator, and let $\tau_{ij}^{z}$ permute the pair variables. On $(B_n)_s$,
$$
\tau_{ij}^{z}
=1-N_i-N_j+2N_iN_j+e_if_j+e_jf_i.
$$
Multiplication by $e_i-e_j$ and summation over $j\ne i$ give the exact identity
$$
\boxed{
\sum_{j\ne i}(e_i-e_j)\tau_{ij}^{z}
=(n-2s)e_i-L_B+2L_BN_i.
}
\tag{19}
$$
For example, the individual product is
$$
(e_i-e_j)\tau_{ij}^{z}
=(e_i-e_j)+2e_jN_i-2e_iN_j;
$$
the summed formula follows from $\sum_jN_j=sI$. These are Boolean operator identities in all dimensions, not computations at a finite parameter instance.

For any equivariant polynomial $K(a)$ with values in $P_s(B_n)$, set $F(a)=\pi_{s+1}(W_aK(a))$. The Dunkl product rule gives
$$
\mathcal D_i^{(k)}F
=\pi_{s+1}\!\left(
e_iK+W_a\mathcal D_i^{(k)}K
+k\sum_{j\ne i}(e_i-e_j)\tau_{ij}^{z}K
\right).
\tag{20}
$$
Indeed, equivariance identifies $K(\tau_{ij}a)$ with $\tau_{ij}^{z}K(a)$, while
$$
W_a-W_{\tau_{ij}a}=(a_i-a_j)(e_i-e_j).
$$
Primitive projection kills the last two $L_B$-divisible terms of (19). Applying (20) to $K_s$ and using (16) yields
$$
\mathcal D_i^{(k_0)}F
=\bigl[1+k_0(n-2s)\bigr]\pi_{s+1}(e_iK_s)=0,
\tag{21}
$$
because $n-2s=s+1$.

The map $F$ is equivariant and takes values in the irreducible type
$(n-s-1,s+1)=(2s,s+1)$. If nonzero, its coordinate span would be a nonzero irreducible singular-polynomial module of that type. This is excluded by (10). Consequently
$$
\boxed{\pi_{s+1}(W_aK_s(a))=0.}
\tag{22}
$$
This proves the precise multiplication identity for the actual diagonal tensor.

## 5. The diagonal kernel vector has gcd one

Let $g(a)$ be the homogeneous gcd of the coordinates $F_I$ in (14).
Since $S_n$ permutes these coordinates, $g$ transforms by a one-dimensional character of $S_n$.
If that character were the sign character, every $a_i-a_j$ would divide $g$; hence the Vandermonde would divide $g$. But
$$
\deg g\le2s<
\binom{3s+1}{2}.
$$
Therefore $g$ is symmetric.

Write $K_s=gV$, with the coordinates of $V$ having gcd one. For a symmetric scalar factor, the ordinary Dunkl product rule is
$$
\mathcal D_i^{(k_0)}(gV)
=(\partial_{a_i}g)V+g\,\mathcal D_i^{(k_0)}V.
$$
Equation (16) implies that $g$ divides every coordinate of
$(\partial_{a_i}g)V$. The gcd-one property of $V$ then implies, in the polynomial UFD,
$$
g\mid\partial_{a_i}g\qquad\text{for every }i.
$$
A nonzero derivative has smaller degree than $g$, so all derivatives vanish and $g$ is constant. Thus
$$
\boxed{\gcd_I F_I=1.}
\tag{23}
$$
Translation invariance (17) means that this remains true on the centered weight space: the polynomial ring splits into the centered variables and one mean variable, and every coordinate is independent of the latter.

## 6. Polynomial symplectic extension without a restriction theorem

The following direct construction extends any subset-equivariant polynomial to the actual two-form space.

Represent $L$ by its fixed nonsingular skew matrix $J$ and a two-form $\eta$ by a skew matrix $A$. Set
$$
S_\eta=AJ^{-1},\qquad
\Omega_m(\eta)=S_\eta^{\,m}J\in\Lambda^2W,\qquad m\ge0.
\tag{24}
$$
The matrix in (24) is skew because $S_\eta^T=J^{-1}S_\eta J$. It is a polynomial two-form of coefficient degree $m$, and it transforms covariantly under $\operatorname{Sp}(W)$. In particular $\Omega_0=L$ and $\Omega_1=\eta$.

On a simultaneous Darboux diagonal,
$$
L=\sum_i z_i,\qquad
\eta=\sum_i a_i z_i,\qquad z_i=e_i f_i,
$$
one has
$$
\Omega_m(\eta)=\sum_i a_i^m z_i.
\tag{25}
$$
Define the polynomial invariants $\sigma_j(\eta)$ by
$$
\frac{\operatorname{Pf}(tJ-A)}{\operatorname{Pf}(J)}
=\sum_{j=0}^n(-1)^j\sigma_j(\eta)t^{n-j}.
\tag{26}
$$
Their diagonal values are the ordinary elementary symmetric polynomials $\sigma_j(a)$, and $\sigma_j(\eta)$ has coefficient degree $j$.

For a partition $\nu=(\nu_1,\ldots,\nu_s)$ padded with zeros to length $s$, let $m_r(\nu)$ denote the multiplicity of the part $r$, including zero. Put
$$
\Omega_\nu(\eta)=
\frac{\Omega_{\nu_1}(\eta)\wedge\cdots\wedge\Omega_{\nu_s}(\eta)}
{\prod_{r\ge0}m_r(\nu)!}.
\tag{27}
$$
On the diagonal,
$$
\boxed{
\Omega_\nu(\eta)=
\sum_{|I|=s}m_\nu(a_I)z_I,
}
\tag{28}
$$
where $m_\nu$ is the monomial symmetric polynomial in the selected $s$ eigenvalues. The factorial accounts exactly for repeated exponent assignments among the commuting even factors.

Now the explicit coefficient $f_0=F_{I_0}$ is symmetric separately in
$a_{I_0}$ and $a_{I_0^c}$. The fundamental theorem of symmetric polynomials and
$$
\prod_{i\notin I_0}(1+a_it)
=\frac{\prod_{i=1}^n(1+a_it)}
{\prod_{i\in I_0}(1+a_it)}
$$
express it as
$$
\boxed{
f_0(a)=
\sum_\nu q_\nu(\sigma_1(a),\ldots,\sigma_n(a))\,m_\nu(a_{I_0}).
}
\tag{29}
$$
The expression can be chosen homogeneous, with weighted degree
$\deg q_\nu+|\nu|=2s$, where $\deg\sigma_j=j$. This is an elementary polynomial elimination of the complementary elementary symmetric functions, followed by expansion in monomial symmetric functions.

An explicit global construction is therefore
$$
\boxed{
\widetilde\kappa_s(\eta)
=\sum_\nu q_\nu(\sigma_1(\eta),\ldots,\sigma_n(\eta))
\Omega_\nu(\eta).
}
\tag{30}
$$
It is an $\operatorname{Sp}(W)$-equivariant polynomial of coefficient degree $2s$, and (28)--(29) show that its diagonal restriction is exactly (14). Although the expression (29) need not be unique, (30) is unique: regular semisimple simultaneous Darboux diagonals and their symplectic translates form a dense open of the two-form space.

The contraction of (30) is zero on that dense set by (15), hence zero everywhere. Thus (30) is already primitive and lies in $X$.
Its product equation $R_\eta\widetilde\kappa_s(\eta)=0$ holds on that same dense set by (22), hence holds identically.
Likewise (17) extends to
$$
\widetilde\kappa_s(\eta+cL)=\widetilde\kappa_s(\eta).
\tag{31}
$$
Restrict (30) to the trace-free primitive two-form space $E=P_L^2W$; this gives the $\kappa_s$ of (2).

All extension operations are polynomial. No rational spectral projector, extension across a discriminant, unproved Chevalley restriction assertion, or abstract representation identification is used.

## 7. Global primitivity and the exact degree

The gcd of the coordinates of $\kappa_s$ is a semi-invariant polynomial under $\operatorname{Sp}(W)$: changing the output basis by an invertible matrix preserves the gcd up to a scalar. The connected semisimple group has no nontrivial algebraic characters, so this gcd is invariant.

A nonzero invariant polynomial cannot restrict to zero on the centered diagonal, since symplectic translates of that diagonal are dense in $E$. A nonconstant homogeneous invariant gcd would therefore restrict to a nonconstant common factor of all coordinates of (14) on the centered diagonal. This contradicts (23). Hence the global coordinates have gcd one.

The existing raw-tensor theorem gives rational kernel rank one. Any polynomial kernel is therefore a rational scalar multiple of $\kappa_s$. The UFD argument from the preceding note shows that a rational scalar which gives a polynomial vector has no denominator when the vector coordinates have gcd one. This proves (4).

Since the constructed primitive generator is homogeneous of degree $2s$, the earlier unspecified generator degree is now exactly
$$
\boxed{d=2s.}
\tag{32}
$$

## 8. Generic actual coefficient lines and all section degrees

The common-zero locus of the coordinates of $\kappa_s$ has codimension at least two in $\mathbb P(E)$, by global gcd one. A general projective coefficient line avoids it and also meets the generic-corank-one open.

Consequently the coordinates of
$$
\kappa_s(x\eta_0+y\eta_1)
$$
have no common factor and are homogeneous of degree $2s$. The specialized matrix still has rational kernel rank one. The same UFD argument proves (5), and taking the degree-$m$ piece proves (6).

Equivalently, for a generic raw coefficient pencil the map
$$
X\otimes H^0(\mathcal O(m))
\longrightarrow Y\otimes H^0(\mathcal O(m+1))
$$
has exact image dimension
$$
(m+1)\dim X-\max\{m-2s+1,0\}.
\tag{33}
$$
This gives a complete source-kernel count at every polynomial degree, rather than only another lower bound on the first missing degree.

## 9. What this does and does not control in the actual quotient

Keep the actual base and the actual lower-source injection from the [top primitive theorem](pencil-top-primitive.md). Before taking the base quotient, the eliminated image on the line is the image of
$$
Z\mathcal O(1)\oplus H\mathcal O
\longrightarrow T\mathcal O(1),
\tag{34}
$$
with $Z$ and $H$ as in that theorem. It is pointwise injective on the proved open. At section degree $m$, its image has dimension
$$
(m+2)\dim Z+(m+1)\dim H.
$$
In this comparison the raw target $Y$ is identified with $T=L^{s-1}Y$ by the fixed Lefschetz isomorphism.

For $m<2s$, the raw map (33) is injective. Its kernel after quotienting by (34), if any, is therefore exactly the preimage of the intersection of its actual image with the section image of (34). The theorem computes the raw image dimension, but does not prove that intersection zero.

The fixed higher-critical term in the full remaining map is a further contribution, determined together with the quotient by the same higher critical coefficients. Neither it nor the eliminated image is an independently general matrix subspace. Formula (30) supplies an exact actual kernel covariant and (32) supplies its precise minimal index; they do not remove these shared-parameter intersection obligations.

Thus the remaining degree-one assertion
$$
X\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_{\mathrm{top}}(1))
$$
is still open. No four-coefficient levelness theorem or new complete RC range is claimed.


## Ninth-batch actual-quotient follow-up

The [actual-core theorem](pencil-kernel-core.md) now proves that the $2s+1$ coefficient vectors of the generic raw kernel covariant are independent and that their entire span is detected by every member of the actual pencil after the shared-base quotient, with arbitrary compensation by the previously eliminated source. It gives a further quotient by this linear core. A separate fixed-cone theorem excludes global covariant secant cones up to an explicit dimension budget. These are new actual-map arguments; they are not automatic consequences of the raw minimal index. The remaining degree-one quotient map is still unproved.

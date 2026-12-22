# Rational Vandermonde action of the projected power

Date: 2026-10-27. Source snapshot: `TheorySwampland/syk-r-concentration` at `6a5d7c246b392972ddbc4c51fea1fe70cc464d35`; source was read-only.

Status: the explicit action theorem below is proved by general interpolation and an alternant identity. It gives a nonzero primitive vector with an exact nonzero image for every parameter $p\ge2$. It does not prove the full determinant scalar nonzero. No finite instance, enumeration, numerical rank calculation, or numerical certificate is used.

## Setup

Let $p\ge2$, $m=3p-1$, and

$$
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\quad
f=\sum_i\partial_{z_i},\quad V=\ker(f:T_p\to T_{p-1}).
$$

Let $\pi_p$ be the coefficient-orthogonal projection to $V$, and put

$$
h(a)=\pi_p\left((\sum_i a_i z_i)^p\right),
\qquad M(a)k=h(a)k,
$$

Let $\star$ be monomial complementation, $\star(z_I)=z_{[m]\setminus I}$. Assume that the $a_i$ are pairwise distinct. Define

$$
F(t)=\prod_{i=1}^m(t-a_i),\qquad
R_r(a)=\sum_{|I|=r}\frac{\Delta(a_I)^2}{\prod_{i\in I}F'(a_i)}z_I.
\tag{1}
$$

The squared Vandermonde makes the ordering convention within I immaterial.

## Exact action theorem

For every $p\ge2$ and all pairwise-distinct $a$,

$$
\boxed{\star\bigl(h(a)R_p(a)\bigr)
=-\frac{p!\,p}{2p-1}\,R_{p-1}(a).}
\tag{2}
$$

Both R_p and R_{p-1} are nonzero primitive vectors. In particular, R_p is never a kernel vector of the actual projected-power multiplier on the distinct-weight locus.

### Primitivity

Lagrange interpolation gives

$$
\sum_{i=1}^m\frac{Q(a_i)}{F'(a_i)}=0
\quad (\deg Q\le m-2).
\tag{3}
$$

For a fixed (r-1)-subset K, the coefficient of z_K in fR_r equals

$$
\frac{\Delta(a_K)^2}{\prod_{j\in K}F'(a_j)}
\sum_{i\notin K}\frac{\prod_{j\in K}(a_i-a_j)^2}{F'(a_i)}.
$$

The summand polynomial vanishes at indices in K, so (3) applies whenever 2r-2 <= m-2. This includes r=p and p-1. Every coefficient in (1) is nonzero on the distinct-weight locus, so these vectors are nonzero.

### Coefficient of the projector

For p-subsets I,L, the primitive projector has coefficient

$$
(\pi_p)_{I,L}
=\frac12\frac{(-1)^{p-|I\cap L|}}
{\binom{2p-1}{p-|I\cap L|}}.
\tag{4}
$$

Here is an elementary justification. An invariant matrix of this form takes values in ker f: for a (p-1)-subset K with t=|I intersect K|, the required recurrence is

$$
(p-t)c_{t+1}+(p+t)c_t=0,
$$

which (4) satisfies. It is symmetric and acts as a scalar on the top two-row summand P_p of the Boolean permutation module. Its trace equals one half of binom(m,p), which equals dim P_p because binom(m,p)=2 binom(m,p-1). Thus the scalar is one and the matrix is the orthogonal projector. Equivalently one may obtain (4) from the usual elementary Boolean Lefschetz decomposition.

Consequently the coefficient h_I(a) of z_I is

$$
h_I(a)=\frac{p!}{2}\sum_{r=0}^{p}
\frac{(-1)^{p-r}}{\binom{2p-1}{p-r}}
 e_r(a_I)e_{p-r}(a_{I^c}).
\tag{5}
$$

### Alternant calculation

Fix a (p-1)-subset J and put S=J^c, so |S|=2p. Define

$$
P_J(t)=\prod_{j\in J}(t-a_j),\qquad
B_{S,J}=\prod_{s\in S,j\in J}(a_s-a_j).
$$

An immediate cancellation of Vandermonde factors in (1) gives

$$
[hR_p]_S
=\frac{(-1)^{p(p+1)/2}}{B_{S,J}}\,\mathcal L_S
\left(h_I\prod_{i\in I}P_J(a_i)\right),
\tag{6}
$$

where the divided symmetrization is

$$
\mathcal L_S(G)=
\sum_{\substack{I\subset S\\|I|=p}}
\frac{G(a_I,a_{S\setminus I})}
{\prod_{i\in I,k\in S\setminus I}(a_i-a_k)}.
\tag{7}
$$

For a separately symmetric polynomial G, its divided symmetrization is a symmetric polynomial. This follows by putting terms over the full Vandermonde in the 2p variables: the numerator is alternating and hence divisible by that Vandermonde. The denominator in (7) has degree p^2. Thus terms of total degree below p^2 give zero, and a degree-p^2 input gives a constant.

The input in (6) has degree p+p(p-1)=p^2. Therefore terms involving positive-degree symmetric parameters of S, or positive-degree parameters a_j with j in J, do not contribute. Formally, use the standard Grassmannian alternant rule: in the degree-p^2 coefficient one can set the positive elementary symmetric polynomials of all 2p variables to zero and replace

$$
e_k(a_{S\setminus I})=(-1)^k h_k(a_I),
\qquad \prod_{i\in I}P_J(a_i)=e_p(a_I)^{p-1}.
$$

Here h_k denotes a complete symmetric polynomial. The resulting degree-p^2 coefficient is the coefficient of the rectangular Schur polynomial s_(p^p). This alternant rule follows directly by writing s_lambda as its alternant divided by the p-variable Vandermonde; the divided symmetrization kills every top-degree Schur polynomial except s_(p^p), whose value is 1.

Using (5), the class to evaluate is

$$
\frac{p!}{2}e_p^{p-1}
\sum_{r=0}^{p}\frac{e_rh_{p-r}}{\binom{2p-1}{p-r}}.
\tag{8}
$$

Multiplication by e_p^(p-1) shifts each partition by the rectangle ((p-1)^p). Hence only the coefficient of s_(1^p) in the remaining sum matters. The elementary Pieri identity shows that this column occurs only for r=p and r=p-1, once in each. Thus

$$
\mathcal L_S\left(h_I\prod_{i\in I}P_J(a_i)\right)
=\frac{p!}{2}\left(1+\frac1{2p-1}\right)
=\frac{p!p}{2p-1}.
\tag{9}
$$

Finally,

$$
[R_{p-1}]_J
=\frac{(-1)^{(p-1)(p-2)/2}}{B_{S,J}}.
$$

The ratio of the two signs in this formula and (6) is (-1)^(2p-1)=-1. Equations (6)-(9) prove (2).

## A full structured input subspace

For a symmetric polynomial P in p variables of degree at most p-1 separately in each variable, define

$$
R_p[P](a)=\sum_{|I|=p}
\frac{\Delta(a_I)^2 P(a_I)}{\prod_{i\in I}F'(a_i)}z_I.
\tag{10}
$$

Every such vector is primitive. For fixed K of size p-1 the Lagrange numerator in (3) is now

$$
\prod_{j\in K}(t-a_j)^2P(a_K,t),
$$

whose degree is at most 2p-2+(p-1)=m-2.

The Schur modes P=s_lambda with lambda contained in the rectangle ((p-1)^p) are linearly independent after the substitution (10), for every distinct-weight configuration. Indeed, the alternant formula for s_lambda identifies their coefficient matrix, up to nonzero row factors, with the matrix of the pth exterior power of the m by (2p-1) Vandermonde matrix with exponent columns 0,...,2p-2. That Vandermonde matrix has full column rank; its pth exterior power is injective. Thus these modes span a subspace of dimension

$$
\boxed{\binom{2p-1}{p}}.
\tag{11}
$$

This is strictly smaller than $\dim V=\binom{3p-1}{p-1}$, so it is not a full primitive basis.

## Exact action on the structured subspace

The same cancellation gives an explicit formula on every mode (10):

$$
\boxed{
[\star(hR_p[P])]_J
=-[R_{p-1}]_J\,
\mathcal L_S\left(
 h_I\prod_{i\in I}P_J(a_i)\,P(a_{S\setminus I})
\right).}
\tag{12}
$$

For homogeneous P of degree d, the divided symmetrization in (12) is a polynomial of degree d in the weights, separately symmetric in the sets J and S. The alternating numerator argument proves the removal of all apparent collision poles inside the divided symmetrization. Formula (2) is the case P=1.

Formula (12) supplies a concrete representation-theoretic subproblem for a possible rank lower bound. Independence of the input modes has been proved; independence of their images has not. In particular, no rank lower bound binom(2p-1,p) follows yet. The immediate rank consequence of (2) is only $\operatorname{rank}M\ge1$, with a specifically identified primitive input and image; this is not claimed as an improvement over existing rank lower bounds.

## Relation to the unresolved determinant

The source gives det M(a)=c_p Delta(a)^kappa_p with kappa_p=(2p-1)^(-1) binom(3p-3,p-1). The theorem above does not determine c_p. Its value is that it replaces an unspecified primitive test vector by an exact nonzero image formula, and organizes a nontrivial family of additional primitive directions via classical alternants.

The natural candidate for continuing this branch is to analyze (12) as a correspondence on symmetric polynomial spaces or via a Grassmannian pushforward. An apparent relation to Hermite reciprocity/Foulkes maps must be proved at the level of the actual operator: abstract equality of plethysm dimensions or an isomorphism of representations is insufficient, and ambient symmetric-parameter terms must not be discarded without justification.

## Literature check

No outside theorem beyond standard interpolation, Boolean Lefschetz decomposition, and elementary Schur alternants is required for the proved statements above. Relevant primary context, checked during this continuation, includes:

- D. Grinberg, A. Kirillov, B. Shapiro, *Matching algebras and their Dunkl subalgebras*, arXiv:2609.34260 (2026), https://arxiv.org/abs/2609.34260. This identifies matching-polynomial models with two-row Specht modules and gives the Boolean quotient presentation. It does not prove the needed projected-multiplier rank.
- C. Raicu, S. V. Sam, J. Weyman, F. Yang, *Powers of binary forms and derived Hermite reciprocity*, arXiv:2602.15175 (2026), https://arxiv.org/abs/2602.15175. Potentially relevant to a future actual-operator identification; no theorem from it is asserted to apply here.

## Subsequent exact reduction

The [resultant follow-up](projected-power-rectangle-operator.md) now evaluates (12) on the entire rectangle space. It proves that the complementary-weight dependence cancels exactly and identifies the actual restriction kernel on every distinct-weight configuration with the kernel of one fixed operator $\Psi_p$. This strengthens the action formula without assuming the images of the rectangle inputs are independent; the injectivity of $\Psi_p$ remains open.

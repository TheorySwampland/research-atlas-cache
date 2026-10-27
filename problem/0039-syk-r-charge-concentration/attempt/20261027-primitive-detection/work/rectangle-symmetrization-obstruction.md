# A symmetrization obstruction for the actual rectangle family

Date: 2026-10-28 (Asia/Shanghai). Status: proved uniform method obstruction for every $p\ge3$. The actual rectangle operator's injectivity is not decided here. This note records why one tempting representation-theoretic identification fails, while retaining the exact actual tensor.

## Actual family

Put $n=p-1$ and $W=\mathbb C[t]_{\le n}\simeq\operatorname{Sym}^n\mathbb C^2$. The [established actual family](projected-power-rectangle-operator.md) is

$$
\Phi:\operatorname{Sym}^{n+1}W\otimes W
\longrightarrow
\operatorname{Sym}^{n}(\operatorname{Sym}^{n+2}\mathbb C^2),
$$

$$
\Phi(P\otimes R)(Y)
=\sum_{j=0}^{2n}\mu_j(Y)[x^j]\bigl(P(Y,x)R(x)\bigr),
\qquad
\mu_j(Y)=\frac{e_j(Y\sqcup Y)}{\binom{2n}{j}}.
\tag{1}
$$

Here $Y$ has $n$ variables, and $P$ is symmetric in $n+1$ variables with separate degree at most $n$. Equation (1) is just the linear combination of the already established $\Psi^{(k)}$ components: writing $R(x)=\sum_k r_kx^k$ gives $\Phi(P\otimes R)=\sum_k r_k\Psi^{(k)}P$. In particular, $\Phi(P\otimes1)=\Psi_pP$.

Under the normalized averaging identification of symmetric tensors and symmetric multivariate polynomials, the pure tensor $Q^{n+1}$ corresponds to $P_Q(X)=\prod_iQ(X_i)$. Therefore

$$
\boxed{
\Phi(Q^{n+1}\otimes R)(Y)
=\left(\prod_{i=1}^nQ(y_i)\right)
\sum_{j=0}^{2n}\mu_j(Y)[x^j](Q(x)R(x)).
}
\tag{2}
$$

If $F_Y(t)=\prod_i(t-y_i)$, the first factor is the homogeneous resultant $\operatorname{Res}_{n,n}(F_Y,Q)$. The second is the actual apolar functional determined by the binary square $F_Y^2$. Thus (2), including its normalization, specifies the tensor that any proposed literature identification must reproduce.

## The full family does not factor through ordinary multiplication

Consider ordinary symmetric multiplication

$$
\mathrm{mult}:\operatorname{Sym}^{n+1}W\otimes W
\longrightarrow\operatorname{Sym}^{n+2}W.
\tag{3}
$$

The target in (3) is abstractly isomorphic by Hermite reciprocity to the target in (1). Nevertheless:

**Proposition.** For every $n\ge2$, there is no linear map $H$ from $\operatorname{Sym}^{n+2}W$ to the target of (1) for which

$$
\Phi=H\circ\mathrm{mult}.
\tag{4}
$$

This remains false if $H$ is allowed to be arbitrary, not necessarily equivariant or invertible.

**Proof.** Let $v=1\in W$ and $r=t^2\in W$, which is available for every $n\ge2$. The two tensors

$$
(v^nr)\otimes v,\qquad v^{n+1}\otimes r
$$

have the same image under (3). The first block $v^nr\in\operatorname{Sym}^{n+1}W$ corresponds, under normalized averaging, to

$$
P(X)=\frac1{n+1}\sum_{i=1}^{n+1}X_i^2.
$$

Write $s_1=\sum_i y_i$ and $s_2=\sum_i y_i^2$. Equation (1) gives

$$
\Phi((v^nr)\otimes v)=\frac{s_2+\mu_2}{n+1},
\qquad
\Phi(v^{n+1}\otimes r)=\mu_2.
$$

Since

$$
\mu_2=\frac{2s_1^2-s_2}{n(2n-1)},
$$

the difference is

$$
\boxed{
\Phi((v^nr)\otimes v)-\Phi(v^{n+1}\otimes r)
=\frac{2(ns_2-s_1^2)}{(n+1)(2n-1)}.
}
\tag{5}
$$

Here $ns_2-s_1^2=\sum_{i<j}(y_i-y_j)^2$ is a nonzero polynomial. Thus the images differ, contradicting (4). This proves the proposition without examining any finite physical instance or numerical rank. $\square$

The obstruction is intrinsic to the source-slot symmetry. Changing only the target by any Hermite isomorphism cannot remove it. In particular, injectivity of multiplication by the fixed nonzero vector $1\in W$ does not establish injectivity of the actual $\Psi_p$.

## Precise limit of the obstruction

The proposition concerns the full equivariant family $\Phi$. It does not say that $\Psi_p$ has a kernel. It also does not exclude a different identification restricted to the highest-weight multiplicity spaces.

If a source highest-weight vector has weight $\ell$, then its tensor product with $1\in W$, the highest-weight vector of weight $n$, belongs to the Cartan summand of weight $\ell+n$. Thus the exact translation-invariant kernel problem is a question about the actual maps between these multiplicity spaces. The source-slot defect (5) may also involve lower Clebsch-Gordan summands; it cannot by itself settle those Cartan maps.

The [Schur-positive degree-band theorem](projected-power-degree-band.md) already establishes injectivity for $0\le d\le\lceil p/2\rceil$. The unresolved range consists of higher-degree translation-invariant inputs satisfying the original separate-degree bound.

## A faithful comparison restriction

There is a concrete comparison map whose injectivity can be proved, although its identification with the actual moment operator is missing. For $p\ge3$, define

$$
\mathcal E_pP(Y)=P\!\left(Y,\frac{1}{p-1}\sum_i y_i\right).
$$

Then $\mathcal E_p$ is injective on the full space of symmetric $p$-variable polynomials of separate degree at most $p-1$. Indeed, if its output vanishes, $P$ vanishes on the hyperplane

$$
\ell_p(X)=X_p-\frac1p\sum_iX_i=0.
$$

Symmetry gives divisibility by every $\ell_i$. For $p\ge3$ these are pairwise nonproportional linear polynomials, so their product divides $P$. This product has degree exactly $p$ in each individual variable: its leading coefficient in $X_i$ is $(1-1/p)(-1/p)^{p-1}\ne0$. A nonzero multiple therefore violates the separate-degree bound. Hence $P=0$.

If $P$ is translation invariant, then so is $\mathcal E_pP$. The actual $\Psi_p$ also shares that property, but it is a moment functional rather than evaluation at this center. No factorization of $\Psi_p$ through $\mathcal E_p$ with a proved injective second map has been established. The faithful comparison restriction cannot replace the actual operator.

## Literature boundary

Raicu, Sam, Weyman and Yang, *Powers of binary forms and derived Hermite reciprocity*, arXiv:2602.15175v2, https://arxiv.org/html/2602.15175v2, explicitly distinguish the specified power-variety Foulkes--Howe map from an abstract Hermite isomorphism (Introduction and Section 4.5). Their Theorem 1.4 concerns those specified restriction maps. No identification of (1) with such a map has been proved here. The existence of the representation isomorphism alone is insufficient, and (5) rules out the simplest ordinary-multiplication factorization.

The proof of (5) is self-contained and does not use that paper's theorem. No general injectivity or structural kernel beyond the published degree band is claimed in this note.

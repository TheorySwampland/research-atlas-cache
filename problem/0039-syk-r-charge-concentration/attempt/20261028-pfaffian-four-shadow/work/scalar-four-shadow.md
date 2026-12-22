# A scalar coefficient plane has quadratic shadow at least five

Date: 2026-10-28. Status: the harmonic-factor estimate, scalar-plane
growth theorem, and projection consequence below are proved and have
passed independent analytical cross-review. No complete second-compound
or RC assertion is made.

## 1. Actual scalar modules and statement

Retain the actual body
$Z=E_{2r}\otimes H_2$, $q=2h+1$, $r=h+1$, and the polynomial ring
$S=\operatorname{Sym}(\operatorname{Sym}^2H)$ on the three actual body
two-forms. Write $\mathcal H_d\subset S_d$ for the Cartan summand
$\operatorname{Sym}^{2d}H$ and $\kappa\in S_2$ for the invariant
quadratic. The scalar channel of depth $s=r-a$ is

\[
A_s=M_{a,0}\cong S/\operatorname{Ann}(Q^s),
\tag{1.1}
\]

with the fixed actual dual quadratic $Q$. Its first relation is exactly
$\mathcal H_{s+1}$ in degree $s+1$. In particular

\[
(A_s)_{s-1}=S_{s-1},\qquad (A_s)_s=S_s,\qquad
(A_s)_{s+1}=S_{s+1}/\mathcal H_{s+1}.
\tag{1.2}
\]

These are the full modules, from the
[actual body presentation](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md).
The critical exterior source degree $2r-2$ corresponds to relative
degree $s-1$ in this channel.

**Theorem 1.1.** For every scalar depth $s\ge3$ and every two-plane
$\Pi\subset(A_s)_{s-1}$,

\[
\boxed{\dim(S_2\Pi)\ge5.}
\tag{1.3}
\]

The theorem is about the joint image, not an individual coefficient's
quadratic rank. Individual scalar coefficients of quadratic rank four
do exist, as Section 5 records.

## 2. Harmonic polynomials with a prescribed factor

**Lemma 2.1.** Let $0\ne p\in S_e$ and $d\ge e\ge1$. Then

\[
\boxed{
\dim\bigl(\mathcal H_d\cap pS_{d-e}\bigr)\le d-e+1.
}
\tag{2.1}
\]

If $\kappa$ divides $p$, the intersection is zero.

**Proof.** The actual $\mathrm{SL}_2$ decomposition gives

\[
S_e=\mathcal H_e\oplus\kappa S_{e-2},\qquad
S_d=\mathcal H_d\oplus\kappa S_{d-2}.
\tag{2.2}
\]

The second decomposition proves the assertion when $\kappa\mid p$.
Otherwise the projection of $p$ to the irreducible highest-weight
summand $\mathcal H_e$ is nonzero. Some $\mathrm{SL}_2$ translate has
nonzero coefficient of the highest monomial $x^e$, where
$S=\mathbb C[x,y,z]$ with weights $2,0,-2$ and
$\kappa=xz-y^2$. Indeed the translates of the highest-coefficient
functional span the dual of the irreducible summand.

After that fixed translate, apply the one-parameter diagonal action
$(x,y,z)\mapsto(t^2x,y,t^{-2}z)$ and multiply the polynomial by
$t^{-2e}$. As $t\to\infty$ the resulting projective polynomial tends
to a nonzero multiple of $x^e$. Multiplication by each nonzero
polynomial injects $S_{d-e}$ into $S_d$, so these images form a
continuous family of subspaces of fixed dimension. Intersection
dimension with the fixed invariant $\mathcal H_d$ is upper
semicontinuous. Therefore it suffices to compute the intersection
for $p=x^e$.

The vectors

\[
D^j x^d,\qquad 0\le j\le2d,\qquad
D(x)=2y,\quad D(y)=z,\quad D(z)=0
\tag{2.3}
\]

are a weight basis of $\mathcal H_d$. In $D^j x^d$, the smallest
power of $x$ with nonzero coefficient is $\max(d-j,0)$.
This follows directly by differentiating: the monomials are
$x^{d-j+i}y^{j-2i}z^i$, with
$\max(0,j-d)\le i\le\lfloor j/2\rfloor$, and the coefficient at the
smallest permitted $i$ is nonzero.
The condition of divisibility by $x^e$ is torus-invariant. Since
the weight spaces in (2.3) are one dimensional, its intersection
with $\mathcal H_d$ is spanned precisely by $0\le j\le d-e$.
Its dimension is $d-e+1$, proving (2.1). $\square$

The degeneration preserves the actual invariant quadratic and its
Cartan relation. It does not replace the body relation by an
independent general subspace.

## 3. The exact inverse-system Hilbert values

Choose independent $f,g\in S_{s-1}$ spanning $\Pi$, and set

\[
F=f(\partial)Q^s,\qquad G=g(\partial)Q^s.
\tag{3.1}
\]

Both inverse forms have degree $s+1$, and they are independent by
(1.2). Let

\[
B=S/\bigl(\operatorname{Ann}(F)\cap\operatorname{Ann}(G)\bigr).
\tag{3.2}
\]

This is a standard graded Artinian algebra. Its degree-$i$ dual
is the span of all order-$(s+1-i)$ derivatives of $F$ and $G$.
Consequently the actual scalar apolar model identifies

\[
H_B(s)=\dim S_1\Pi,\qquad
H_B(s-1)=\dim S_2\Pi.
\tag{3.3}
\]

These are joint derivative spans, with all relations of $A_s$
retained, rather than a sum of two individual derivative ranks.

There are no relations in degree $s$ of $A_s$. Thus
$S_1\Pi=S_1f+S_1g$ is an ordinary polynomial subspace. Each summand
has dimension three, and their intersection has dimension at most
one. To see the latter, remove the greatest common divisor of $f,g$.
A nonzero equation $\ell f=m g$ with $\ell,m$ linear forces their
coprime residual factors to be independent linear forms, and then
the intersection is exactly the line of their product times the
common divisor. Hence

\[
\boxed{H_B(s)\ge5.}
\tag{3.4}
\]

Moreover equality holds only when

\[
f=p\ell,\qquad g=pm,\qquad
\deg p=s-2,\quad \ell,m\text{ independent}.
\tag{3.5}
\]

We use Macaulay's growth theorem for standard graded algebras in its
usual binomial form $H_B(n+1)\le H_B(n)^{\langle n\rangle}$; see
Chiantini--Migliore,
[Theorem 2.4(i), p. 3](https://arxiv.org/pdf/1403.1409).
Only the following explicit values are needed:

\[
4^{\langle2\rangle}=5,\qquad
4^{\langle3\rangle}=5,\qquad
4^{\langle n\rangle}=4\quad(n\ge4).
\tag{3.6}
\]

For $n=2$, the binomial expansion is
$4=\binom32+\binom11$; for $n=3$, it is $\binom43$.
For $n\ge4$, use four successive terms $\binom jj=1$.
The same upper bounds apply if the Hilbert value is smaller than
four.

## 4. Proof of Theorem 1.1

Assume for contradiction that $\dim S_2\Pi\le4$.
If $s\ge5$, (3.3) and (3.6), with $n=s-1\ge4$, give
$H_B(s)\le4$, contradicting (3.4).

It remains to handle $s=3,4$. Equations (3.4) and (3.6) force
$H_B(s)=5$, so (3.5) applies. In ordinary polynomial degree $s+1$,
the quadratic products of the plane span

\[
S_2\Pi=p(\ell,m)_3.
\tag{4.1}
\]

Here $(\ell,m)_3=S_2\ell+S_2m$ has dimension nine, since
$S/(\ell,m)$ is a polynomial ring in one variable and $\dim S_3=10$.
Multiplication by $p$ is injective, so the ordinary subspace in
(4.1) also has dimension nine.

Passing to the **actual** target quotient in (1.2), its only possible
kernel is

\[
p(\ell,m)_3\cap\mathcal H_{s+1}
\subset pS_3\cap\mathcal H_{s+1}.
\tag{4.2}
\]

Lemma 2.1 with $d=s+1$ and $e=s-2$ bounds this intersection by four
(or zero when $\kappa\mid p$). Therefore

\[
\dim(S_2\Pi\text{ in }A_s)\ge9-4=5,
\]

the desired contradiction. This treats every scalar depth uniformly
and proves Theorem 1.1. $\square$

## 5. Why individual rank four cannot simply be discarded

In dual variables take

\[
Q=6X^2+Y^2+Z^2,\qquad
F=Q(Y^2-Z^2).
\tag{5.1}
\]

This is a legitimate scalar depth-three inverse form after a fixed
nondegenerate change of the quadratic coordinates: the map
$f\mapsto f(\partial)Q^3/Q$ is an isomorphism on quadratic forms.
Direct differentiation gives

\[
\operatorname{Ann}(F)_2
=\langle yz,\ x^2-y^2-z^2\rangle.
\tag{5.2}
\]

Its two quadrics cut out four reduced points
$[1:\pm1:0]$ and $[1:0:\pm1]$, and the second derivative span
has dimension four. For example it is spanned by
$X^2+Y^2$, $X^2+Z^2$, $XY$, $XZ$.

The example does not contradict Theorem 1.1, which requires an
independent pair with the same bounded joint target. It prevents
replacing that theorem by the false claim that scalar individual
quadratic rank four never occurs.

## 6. Full-body projection consequence for response eight

Let $\mathcal S\subset\mathcal B_+=S_1\Lambda^{2r-4}Z$ be a two-plane
with joint quadratic image $T=S_2\mathcal S$ of dimension at most
five. Let $\pi$ be projection to any actual body type followed by
a linear functional on its full symplectic representation factor.
It commutes with the body action.

**Lemma 6.1.** If $\pi(\mathcal S)\ne0$, the map
$\pi:\mathcal S\to\pi(\mathcal S)$ is injective.

**Proof.** Otherwise choose independent $\alpha,\beta\in\mathcal S$
with $\pi\alpha\ne0$, $\pi\beta=0$.
The inherited
[positive-ideal quadratic floor](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md)
gives $\dim S_2\beta\ge3$ and $\dim S_2(\pi\alpha)\ge3$.
The former subspace lies in the kernel of $\pi:T\to\pi(T)$ and the
latter lies in its image. Thus $\dim T\ge6$, a contradiction.
$\square$

**Corollary 6.2.** If $\dim S_2\mathcal S=4$, every scalar projection
at depth $s\ge3$ is zero.

Indeed any nonzero functional scalar projection would be a two-plane
by Lemma 6.1, and Theorem 1.1 would give quadratic image at least
five. The depth-one bare scalar channel has no intersection with
the positive ideal. Hence a joint-shadow-four plane can have scalar
components only at depth two.

For an actual rank-two raw source with $c(K)=8$, the inherited
correlated inclusion
$D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K$, together with
the previous response-nine closure, forces $\dim S_2\mathcal S=4$.
The
[complete first-interior actual injection](../../20261028-pfaffian-response-nine/work/first-interior-compound.md)
already removes the whole depth-two scalar channel for odd $q\ge9$.
Thus on the common actual-net open:

\[
\boxed{
c(K)=8\quad\Longrightarrow\quad
\text{every scalar body projection of the raw source is zero}.
}
\tag{6.1}
\]

This includes all symplectic multiplicities and arbitrary mixtures.
It is a reduction of a genuine remaining raw stratum. It does not
exclude its positive-second-label coefficients, prove the complete
second compound, or replace the full $\eta$-incidence problem.

# Actual Grassmann pencils in the second-compound source

Date: 2026-10-28. Status: the scalar-channel exclusion and the complete
Grassmann-pencil exclusion for every odd $q\ge9$ below are
proved. These concern actual coefficient-rank-two raw sources. They do
not exclude auxiliary pencils containing a nondecomposable bivector,
and do not prove complete second-compound or RC injectivity.

## 1. Exact setup and conclusion

Write $q=2h+1$, $r=h+1$, and retain the actual ternary alternating net

\[
\Omega=x_1\Omega_1+x_2\Omega_2+x_3\Omega_3,
\qquad S=\mathbb C[x_1,x_2,x_3].
\]

Its variables act by the three fixed body forms on
$Z=E_{2r}\otimes H_2$. Every matrix in what follows is a restriction or
projection of these same three alternating matrices. Put

\[
X_\Omega=\ker\bigl[\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{2r-2}Z\longrightarrow
\Lambda^2U^*\otimes\Lambda^{2r+2}Z\bigr].
\tag{1.1}
\]

A coefficient-rank-two tensor whose auxiliary pencil consists entirely
of decomposable bivectors has the form

\[
a=u\wedge v\otimes\alpha+u\wedge w\otimes\beta,
\qquad u,v,w\text{ independent},\quad\alpha,\beta\text{ independent}.
\tag{1.2}
\]

Such an auxiliary pencil is a line in the Pluecker Grassmannian. We call
it a Grassmann pencil, with no condition that its coefficients be fixed
independently of the net.

**Theorem 1.** On one nonempty actual-net open for every odd $q\ge9$,
any tensor (1.2) in $X_\Omega$ has zero projection to every scalar body
type $V_{\operatorname{Sp}(E)}(2^a)$, $0\le a\le r-1$.

**Theorem 2.** On one nonempty actual-net open for every odd $q\ge9$,
there is no tensor (1.2) in $X_\Omega$.

Theorem 1 applies to the projections of an arbitrary such source,
including sources mixing scalar and non-scalar body types. It is not
only a theorem about tensors supported entirely in scalar types.
Theorem 2 excludes all body channels simultaneously and needs no eta
condition. It combines the sharp body-shadow classification with the
actual binary compound gap, and therefore also covers $q=11,13$ in the
requested first-wall range.

## 2. Inputs and the reduction to a two-form plane

The reference is fixed at
`TheorySwampland/syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.
We retain the following inherited theorems, with their exact scopes:

1. The actual rank-one raw source is absent for odd $q\ge9$, as proved
   in [the coefficient-stratum note](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md).
2. The actual Pfaffian map $P:\mathbb P^2\to\mathbb P(U)$ is an
   embedding on the established generic open. If the common vector
   $[u]$ in (1.2) lies outside this surface, the entire Grassmann-pencil
   source is already excluded by [the auxiliary-pencil note](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
3. The full body decomposition and actual generator/relation module
   are those of [the body decomposition](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md).

It is therefore enough to put $u=P(t)$ for a coefficient point $t$.
Then

\[
F=\Omega u=f_1L_1+f_2L_2,
\quad H_F=\langle f_1,f_2\rangle\subset U^*,
\quad\langle L_1,L_2\rangle=\operatorname{ann}(t),
\tag{2.1}
\]

where both pairs are independent. The actual raw equation is

\[
F\wedge V=0,\qquad
V=\Omega v\,\alpha+\Omega w\,\beta.
\tag{2.2}
\]

For $N=U^*/H_F$, projection of the auxiliary exterior equation gives

\[
L_1\,\overline V=L_2\,\overline V=0,
\qquad \overline V\in N\otimes\Lambda^{2r}Z.
\tag{2.3}
\]

The argument will use this necessary part of the full raw equation.
No independently chosen cochain is substituted for $V$.

## 3. The common annihilator at the body midpoint

In body type $(2^a,1^b)$ put $s=r-a-b$. Its relative source,
middle, and target degrees are

\[
d_-=s+b/2-1,\qquad d_0=s+b/2,\qquad d_+=s+b/2+1.
\tag{3.1}
\]

Only even $b$ occurs. The pair calculation in
[the two-form Koszul note](two-form-koszul.md) proves, for every plane
$\langle L_1,L_2\rangle$, both isotropic and nonisotropic,

\[
M_{a,b}/(L_1,L_2)M_{a,b}
\cong\operatorname{Sym}^bH\otimes
\mathbb C[L_3]/(L_3^{s+1})
\tag{3.2}
\]

as graded vector spaces and modules over the remaining variable. The
fixed determinant twist is unchanged. The perfect body pairing has
relative top degree $2s+b$, so it identifies the common annihilator in
degree $d_0$ with the dual of the quotient in that same degree. Thus

\[
\operatorname{Ann}(L_1,L_2)_{d_0}=
\begin{cases}
\mathbb C p_t,&b=0,\\
0,&b>0.
\end{cases}
\tag{3.3}
\]

The polynomial $p_t$ may depend on the body channel and coefficient
point. Only the displayed dimension is used.

For the scalar case there is an independent short proof which does not
require (3.2). The module $M_{a,0}$ is Gorenstein with socle degree
$2s$, and is freely $S_d$ for $d\le s$. Hence

\[
\dim\frac{(M_{a,0})_s}
{L_1(M_{a,0})_{s-1}+L_2(M_{a,0})_{s-1}}
=\dim\frac{S_s}{(L_1,L_2)S_{s-1}}=1.
\]

Middle-degree duality proves the first line of (3.3) for every $t$.
This includes the conic without continuing a nonisotropic vanishing
statement across it.

## 4. Scalar channels force actual three-to-four compression

Suppose a scalar-type projection of (1.2) is nonzero. Apply a linear
functional to its fixed $\operatorname{Sp}(E)$ factor. Some such
functional gives a nonzero pair

\[
f,g\in S_{s-1}.
\]

The pair is independent. Otherwise its projected raw source would be
a nonzero rank-one tensor
$u\wedge(cv+dw)\otimes f$ in the same actual body channel, contrary to
the inherited rank-one theorem. A fixed nonzero primitive vector embeds
this projected multiplicity calculation back into the exterior body,
so the rank-one theorem applies literally.

Since the middle piece of this scalar module is the free polynomial
space $S_s$, equations (2.3) and (3.3) give an ordinary polynomial
identity

\[
(\pi\Omega v)f+(\pi\Omega w)g=\kappa p_t
\quad\text{in }N\otimes S_s
\tag{4.1}
\]

for one vector $\kappa\in N$; $\pi:U^*\to N$ is the quotient map.
Project further to $N/\mathbb C\kappa$. Every scalar coordinate is a
linear syzygy of $f,g$.

Two independent homogeneous polynomials of equal degree have at most
one independent linear syzygy. Indeed, write $f=da$, $g=db$ with
$a,b$ coprime. Every relation $\ell f+mg=0$ has
$(\ell,m)=c(b,-a)$. If $\deg a>1$, there is no nonzero linear
relation; if $\deg a=1$, the multiplier $c$ is constant. The remaining
case $\deg a=0$ would make $f,g$ proportional and has already been
excluded.

Consequently all coefficient vectors of both $\pi\Omega v$ and
$\pi\Omega w$, modulo $\kappa$, lie in one fixed line. Lifting this
line and adjoining $H_F$ and $\kappa$ gives a fixed auxiliary subspace
$H_0\subset U^*$ with

\[
\boxed{
\Omega_iR\subset H_0\quad(i=1,2,3),
\qquad R=\langle u,v,w\rangle,
\qquad\dim R=3,\quad\dim H_0\le4.}
\tag{4.2}
\]

This is a simultaneous compression of all three original alternating
matrices. It is not a count of the auxiliary parameter space, and it
retains any dependence of $u,v,w,f,g$ on the net.

The generic exclusion of (4.2), reproduced in Section 7, applies for
every odd $q\ge9$. This proves Theorem 1, uniformly over all coefficient
points and all scalar body channels.

## 5. An actual rank-two raw source has linear body shadow at least four

The universal body lower bound is only three; it is sharp even inside
the full positive body ideal. The stronger statement needed here uses
the actual compound equation.

**Lemma.** On the inherited height-three Pfaffian and adjacent-primitive
open, every nonzero coefficient-rank-two raw source
$A\otimes\alpha+B\otimes\beta$ satisfies

\[
\boxed{\dim(S_1\langle\alpha,\beta\rangle)\ge4.}
\tag{5.1}
\]

This lemma does not require $A,B$ to span a Grassmann pencil.

**Proof.** The [sharp body-shadow theorem](body-rank-three.md) proves
that the universal shadow is at least three, and classifies equality:
there is a common singular annihilator $L\alpha=L\beta=0$. Choose
quotient variables $y,z$ for $S_1/\mathbb CL$. The unique additional
linear relation has independent coefficient forms, since a relation
with proportional coefficient forms would give a second independent
body annihilator for a nonzero member of the coefficient plane.
After changing its basis and the binary coordinates, write the relation
as $y\alpha+z\beta=0$. Thus the coefficient module in its first two
degrees identifies with the binary ideal $(y,z)$, with formal notation

\[
\alpha=z e,\qquad\beta=-y e.
\tag{5.2}
\]

The full adjacent-primitive theorem places every raw coefficient in
the actual summed ideal $S_1\Lambda^{2r-4}Z$. The inherited
quadratic rank-at-most-two theorem therefore gives
$\dim(S_2\gamma)\ge3$ for every nonzero
$\gamma\in\langle\alpha,\beta\rangle$. This implies that the
binary cubic presentation has no additional relation. Indeed an extra
nonzero cubic relation would factor as $\ell G$ over $\mathbb C$.
The nonzero member $\gamma=\ell e$ would then be annihilated by the
binary quadratic $G$, making its quadratic image at most two
dimensional, a contradiction. Consequently

\[
S_2\langle\alpha,\beta\rangle
\cong\mathbb C[y,z]_3 e,
\qquad\dim=4.
\tag{5.3}
\]

The complete argument, including the exact body classification and
this quadratic-shadow statement, is recorded in the
[body note](body-rank-three.md). Here (5.3) is used to retain all
coefficient relations in the actual compound equation.

Because $L$ kills both source coefficients, the raw equation becomes,
under (5.2)--(5.3), the literal polynomial identity

\[
\Lambda^2(\Omega|_{L=0})(zA-yB)=0
\quad\text{in }
\Lambda^2U^*\otimes\mathbb C[y,z]_3.
\tag{5.4}
\]

The [binary compound gap](binary-compound-gap.md) says that the
restriction of this same actual net to **every** coefficient line has
no nonzero linear polynomial second-compound kernel for $h\ge3$.
Its proof uses the Pfaffian kernel bundle
$K=\mathcal O_{\mathbb P^1}(-h)$ and the actual symplectic quotient
$Q\cong\mathcal O(1)^h\oplus\mathcal O^h$, giving

\[
\ker\Lambda^2\Omega
\cong K\otimes Q
=\mathcal O(1-h)^h\oplus\mathcal O(-h)^h.
\]

Thus (5.4) forces $zA-yB=0$, contrary to the independent auxiliary
coefficients. The equality case of the universal body bound is
excluded, proving (5.1). $\square$

Equivalently, the literal linear relation space of an actual raw
rank-two coefficient plane has dimension at most two:

\[
\mathcal R(\alpha,\beta)=
\{(L,M)\in S_1\oplus S_1:L\alpha+M\beta=0\},
\qquad\dim\mathcal R(\alpha,\beta)\le2.
\tag{5.5}
\]

## 6. Non-scalar channels also force actual three-to-four compression

Assume (1.2) is a nonzero raw source. Its scalar projections vanish by
Theorem 1. Choose a nonzero projection onto a single $b>0$ body type
and apply a functional on its $\operatorname{Sp}(E)$ factor. Embed
the resulting multiplicity component along a fixed nonzero primitive
vector. This produces actual body coefficients $\alpha',\beta'$ of
degree $2r-2$. They are independent, since dependence would again
give a forbidden rank-one raw source.

The second line of (3.3) and (2.3) now imply

\[
(\pi\Omega v)\alpha'+(\pi\Omega w)\beta'=0
\quad\text{in }N\otimes\Lambda^{2r}Z.
\tag{6.1}
\]

Define the actual coefficient map

\[
N^*\longrightarrow S_1\oplus S_1,
\qquad \lambda\longmapsto
\bigl(\lambda(\pi\Omega v),\lambda(\pi\Omega w)\bigr).
\tag{6.2}
\]

Its image lies in $\mathcal R(\alpha',\beta')$. The projected source
is itself an actual raw rank-two vector, so (5.5) bounds this rank by
two. The dual statement says that all coefficient vectors
of $\pi\Omega v$ and $\pi\Omega w$ lie in a fixed subspace of
$N$ of dimension at most two. Adjoining $H_F$ gives

\[
\boxed{
\Omega_iR\subset H_1\quad(i=1,2,3),
\qquad\dim R=3,\quad\dim H_1\le4.}
\tag{6.3}
\]

This uses the full actual body relation (6.1); it does not replace a
non-scalar module by a free polynomial module. The two-generator
cochain can have nonzero homology in this degree. No claim that it is
exact is needed.

## 7. Generic exclusion of simultaneous compressions

For clarity, we supply a common count for (4.2) and (6.3). Fix
$\dim R=3$, pad the target subspace to dimension $m$, and put
$B=H^\perp\subset U$, $\dim B=q-m$. Stratify by
$j=\dim(R\cap B)$, $0\le j\le3$.

The flag-parameter stratum has dimension

\[
3(q-3)+m(q-m)-j(j+m-3).
\tag{7.1}
\]

For a fixed flag, an alternating matrix has $\Omega R\subset H$
exactly when its alternating form vanishes on $R\wedge B$.
The kernel of $R\otimes B\to\Lambda^2U$ is
$\operatorname{Sym}^2(R\cap B)$, so this imposes

\[
3(q-m)-\frac{j(j+1)}2
\tag{7.2}
\]

independent linear conditions on each original matrix. The three net
coefficients vary independently as alternating matrices, so three
times (7.2), less (7.1), bounds the codimension of the bad-net image.

For $m=4$ the bound is

\[
2q-11-\frac{j(j+1)}2\ge2q-17>0
\qquad(q\ge9).
\tag{7.3}
\]

The Grassmann parameter spaces are projective, so the full compression
incidence projects to a closed subset of net space. Positivity on all
finitely many intersection strata shows that this subset is proper.
Its complement is therefore one nonempty open excluding the relevant
compression for every source-dependent choice of $R,H$.

Intersecting the $m=4$ open with the inherited Pfaffian and rank-one
opens proves Theorem 2. The proof is uniform in $q$ in its stated
range. It is an algebraic dimension estimate on actual original matrix
entries, not a finite matrix-rank experiment.

## 8. Scope and the exact remainder

The inherited outside-Pfaffian-surface theorem, the all-plane
middle-annihilator calculation, the sharp body-shadow classification,
and the actual binary compound gap together remove every Grassmann
auxiliary pencil for odd $q\ge9$. This includes both the conic and the
nonisotropic common-Pfaffian branches, every body channel and every
mixture, and both $q=11,13$ in the user's target range.

The main remaining rank-two branch consists of auxiliary pencils
containing a nondecomposable bivector. Higher coefficient ranks also
remain. Nothing here bounds their actual coefficient-span image or
asserts generic eta injectivity on the entire raw source.

This is a literal raw-kernel result, so neither eta boundaries nor
primitive corrections have been discarded. To pass from a complete
raw eta-cycle exclusion to actual second-compound injectivity one must
still invoke the inherited full cubic-primitive theorem. The corrected
Gaussian differential and its remaining compounds are retained as
described in the preceding attempt's
[transfer note](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md).
The present Grassmann-pencil result alone does not establish the
first-wall kernel equality or the all-$N$ RC claim.

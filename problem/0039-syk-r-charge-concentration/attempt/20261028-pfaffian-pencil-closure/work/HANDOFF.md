# Handoff: the complete Grassmann-pencil branch is closed

Date: 2026-10-28. Read [ATTEMPT.md](../ATTEMPT.md) and
[RESULT.md](../output/RESULT.md). This batch has complete uniform partial
results; full second-compound injectivity, the first wall, and all-$N$
generic RC remain open.

## 1. Do not repeat the closed branch

For every odd $q\ge9$, one generic actual ternary net has **no**
coefficient-rank-two raw source whose auxiliary pencil is wholly
decomposable. This includes every common-Pfaffian point on and off the
body conic, all body channels and their mixtures, and $q=11,13$.
The old first-interior-only stopping boundary has been superseded.

The proof chain is:

1. Any critical body two-plane has linear shadow at least three; equality
   has a common singular body annihilator and no scalar-channel component.
2. In the positive body ideal, that equality case has quadratic shadow
   exactly four. The actual compound equation is then an exact binary
   polynomial identity, with no omitted body relation.
3. Every coefficient line of one height-three actual net has
   $\ker\Lambda^2\Omega=\mathcal O(1-h)^h\oplus\mathcal O(-h)^h$.
   It has no linear polynomial source for $h\ge3$.
4. Consequently every actual rank-two raw source has linear shadow at
   least four. On the common-vector branch this forces a simultaneous
   actual $3\to4$ compression, excluded generically for $q\ge9$.

The exact body-only shadow-three example is still valid. It is the
actual binary compound equation that removes it from the raw kernel.
See [the main proof](common-pfaffian-pencil.md),
[body classification](body-rank-three.md), and
[binary gap](binary-compound-gap.md).

## 2. The remaining rank-two auxiliary task

The remaining auxiliary pencils contain a nondecomposable bivector.
Retain all inherited necessary constraints:

\[
w(A)\ge4\quad(A\ne0),\qquad
c(K)\le9,\qquad c(K)\le3+\min_{A\in K\setminus0}w(A).
\]

The new universal actual-source constraint is
$\dim(S_1\mathcal S)\ge4$. It is not by itself a bound for the actual
Grassmann image of coefficient spans.

One genuine nondecomposable family is now also closed for odd $q\ge11$.
For every Pfaffian tangent three-plane $R_t=\langle u,v,w\rangle$,
$u=P(t)$, all pencils

\[
K=\langle u\wedge v,\ v\wedge w+u\wedge s\rangle,
\qquad s\in U,
\]

have $w(u\wedge v)=4$ and $8\le c(K)\le9$. The required raw bound is
$c(K)\le7$, so they cannot occur. The underlying actual-net theorem is
$\dim\sum_i\Omega_iR_t=6$ simultaneously for all $t$; see
[nondecomposable-pencil.md](nondecomposable-pencil.md).

Do not attempt the false shortcut $c(K)\ge10$ for every nondecomposable
pencil: this just-excluded family is a uniform actual counterexample to
that auxiliary inequality. Its small response does not produce a raw
source.

The general next targets include pencils containing a tangent
decomposable member but a different second-member projection to
$\Lambda^2(U/\mathbb Cu)$, and pencils with no such tangent member.
The $c(K)=9$ case still requires its true body condition
$\dim(S_2\mathcal S)=3$, not merely individual quadratic rank three.

## 3. Useful exact tools, and their scope

The noncollinear length-three scheme lemma in
[body-rank-three.md](body-rank-three.md) annihilates no nonzero
positive-second-label critical component. It applies to every such
scheme, including nonreduced ones. If the remaining actual pencil
equation forces such an ideal to kill a coefficient, this lemma can
be used without deleting body multiplicities.

It does not settle scalar first-interior sources. In that channel the
source is $S_1$, its one-step target is $S_2$, and its two-step target
is $S_3/\mathcal H_3$ of dimension three. A coefficient two-plane can
have linear shadow five and joint quadratic shadow three while lying
in the positive ideal. Thus neither the new linear-growth lower bound
nor the positive-ideal condition alone deletes the $c(K)=9$ stratum.

The binary gap extends to every ordinary compound:

\[
\ker\Lambda^k\Omega|_{\mathbb P^1}
=\bigoplus_j\mathcal O(j-h)^{
\binom hj\binom h{k-1-j}}.
\]

This can be used when an actual body relation supplies an exact
polynomial model through the required target degree. It cannot be
applied to an arbitrary body quotient merely because its coefficients
involve two variables. The present application proves that model
explicitly by the cubic-factor argument.

The complete two-form Koszul module in
[two-form-koszul.md](two-form-koszul.md) is also available. In each
channel its middle cochain obstruction has multiplicity dimension
$2(s+1)$, even when the middle common annihilator is zero. Do not
replace the cochain by an exact sequence.

## 4. Eta, higher coefficient ranks, and the first wall

The inherited first compound is already closed for odd $q\ge7$ in
body degrees at most $q$. The inherited cubic-primitive theorem and
rank-one raw-source exclusion hold for odd $q\ge9$. These remain
starting premises and are not work left to redo.

The arbitrary nondecomposable rank-two source and all coefficient
ranks at least three remain. For generic eta one must still bound their
actual coefficient-span incidence using the full
$\dim(\mathcal S\wedge\Lambda^4W)$ evaluation, retaining the spectator
and all same-matrix relations. The body-plane parameter spaces alone
are not that incidence image.

Only after the full second compound is closed should the saved
[complete corrected-differential bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
be advanced. Its exact Schur residual retains the low images and all
primitive repairs. All required actual compounds being simultaneously
injective is sufficient via one scalar dilation; a single compound's
injectivity is insufficient. No larger-$N$ induction is justified before
the first-wall premise is proved.

The new results use no finite physical-parameter rank tests. They do
not alter the original all-odd-$q$, all-$N$ goal or establish a generic
RC counterexample.

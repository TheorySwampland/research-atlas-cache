# The exact compound gap on every coefficient line

Date: 2026-10-28. Status: proved for every constant-corank-one binary
alternating pencil, and hence simultaneously for every coefficient line
of each actual ternary net on the established height-three Pfaffian open.
The application below removes the smallest linear body shadow from the
actual rank-two raw source. It does not prove the full second compound.

The reference already proves the second-compound splitting for its
specific binary Borel spin pencil and uses it on the $s=0$ null-direction
annihilator; see
[the channel-spectrum note, equations (10g)--(10i)](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-channel-spectrum.md).
That special calculation is an inherited precedent. The extension here
is to every constant-corank-one binary alternating pencil, all its
exterior compounds, every coefficient line of one actual ternary net,
and the exact minimum-shadow application in Section 4. The old Borel
case is not counted as a new theorem.

## 1. Statement for an actual binary pencil

Let $\dim U=2h+1$ and

\[
\Omega(y,z)=y\Omega_y+z\Omega_z
\]

be an alternating matrix of linear forms. Assume its rank is $2h$ at
every point of $\mathbb P^1$. The sheaf map is

\[
\Omega:U\otimes\mathcal O\longrightarrow
U^*\otimes\mathcal O(1).
\tag{1.1}
\]

For every $1\le k\le2h+1$, its actual exterior compound has kernel bundle

\[
\boxed{
\ker(\Lambda^k\Omega)
\simeq\bigoplus_j
\mathcal O(j-h)^{\oplus
\binom hj\binom h{k-1-j}},}
\tag{1.2}
\]

where a binomial coefficient outside $0,\ldots,h$ is zero. Thus there
is no homogeneous polynomial compound source of coefficient degree $d$
when

\[
\boxed{d<h-\min\{k-1,h\}.}
\tag{1.3}
\]

In particular

\[
\boxed{
\ker(\Lambda^2\Omega)
\simeq\mathcal O(1-h)^{\oplus h}
\oplus\mathcal O(-h)^{\oplus h}.}
\tag{1.4}
\]

For $h\ge3$, a literal identity

\[
(\Lambda^2\Omega(y,z))(yA+zB)=0,
\qquad A,B\in\Lambda^2U,
\tag{1.5}
\]

therefore forces $A=B=0$. This is a polynomial identity for one and the
same binary matrix, not a generic statement about its three quadratic
compound coefficients chosen independently.

The exact dimension at arbitrary nonnegative degree $d$ is also fixed:

\[
\dim\ker[(\Lambda^k\Omega)_d]
=\sum_j\binom hj\binom h{k-1-j}
\max\{d+j-h+1,0\}.
\tag{1.6}
\]

Here the kernel is taken on
$\Lambda^kU\otimes\mathbb C[y,z]_d$, with output polynomial degree
$d+k$. Formula (1.6) concerns this ordinary polynomial source only.

## 2. Proof with the original matrix retained

The maximal Pfaffian column $P(y,z)$ has degree $h$, satisfies
$\Omega P=0$, and has no common zero by the constant-rank assumption.
Consequently its image is the entire kernel line subbundle

\[
K\simeq\mathcal O(-h)\subset U\otimes\mathcal O.
\tag{2.1}
\]

Let $Q=(U\otimes\mathcal O)/K$. It is a globally generated vector
bundle of rank $2h$ and degree $h$. Since the original form is
alternating with radical exactly $K$, it descends to a nondegenerate
alternating pairing

\[
Q\otimes Q\longrightarrow\mathcal O(1),
\qquad Q\simeq Q^*\otimes\mathcal O(1).
\tag{2.2}
\]

By the splitting theorem on $\mathbb P^1$, write
$Q\simeq\bigoplus_i\mathcal O(a_i)$. Global generation gives
$a_i\ge0$. Equation (2.2) makes $Q^*\otimes\mathcal O(1)$ globally
generated as well, so $1-a_i\ge0$. Each $a_i$ is therefore zero or one.
The rank and degree then determine the splitting completely:

\[
\boxed{Q\simeq\mathcal O(1)^{\oplus h}\oplus
\mathcal O^{\oplus h}.}
\tag{2.3}
\]

The external input here is only the splitting theorem; see
[Grothendieck, *Sur la classification des fibres holomorphes sur la
sphere de Riemann*, Theorem 2.1, pp. 126--127](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-25.pdf).
The Pfaffian line, the alternating pairing, and the resulting degrees
in (2.1)--(2.3) have all been derived from the actual pencil.

The map (1.1) is injective after quotienting its domain by $K$.
Taking exterior powers, its kernel is consequently the subbundle of
wedges containing this line:

\[
\ker(\Lambda^k\Omega)=K\otimes\Lambda^{k-1}Q.
\tag{2.4}
\]

This follows locally by splitting $U\otimes\mathcal O=K\oplus Q$;
the identification of the kernel in (2.4) is intrinsic. Expand the
exterior power of (2.3) and tensor with (2.1) to obtain (1.2).
Finally, a homogeneous polynomial source of degree $d$ is a section of
$\Lambda^kU\otimes\mathcal O(d)$, and it belongs to the polynomial
kernel exactly when it is a section of the kernel bundle twisted by
$d$. Using $h^0(\mathcal O(n))=\max\{n+1,0\}$ gives (1.3)--(1.6).

This proves the assertions without choosing a Kronecker normal form or
varying compound entries independently. In particular it does not
require a second genericity argument after the constant-rank premise.

## 3. Simultaneity for every line in one actual ternary net

On the inherited height-three open for a ternary net
$\Omega(x_1,x_2,x_3)$, the maximal Pfaffians have no common projective
zero. Its rank is therefore $2h$ at every point of $\mathbb P^2$.
Restriction to any projective coefficient line satisfies the hypothesis
of Section 1.

All conclusions of that section consequently hold for **every** line
of this single net. The line may depend on the net and on an actual
body coefficient plane. There is no union of exceptional line opens to
control: the proof is deterministic for every constant-rank restriction.

For the body application, a nonzero body form $L\in S_1$ defines the
coefficient line $L=0$ in $\mathbb P(S_1^*)$. Quotienting the coefficient
ring by $(L)$ is exactly restriction to this line. The two remaining
matrices in (1.1) are linear combinations of the original three matrices.

## 4. Actual rank-two sources cannot attain linear shadow three

Let $q=2h+1\ge9$, $r=h+1$, and retain the actual body
$Z=E_{2r}\otimes\mathbb C^2$. Write a coefficient-rank-two raw source as

\[
a=A\otimes\alpha+B\otimes\beta,
\quad A,B\text{ independent},\quad\alpha,\beta\text{ independent},
\qquad(\Lambda^2\Omega)a=0.
\tag{4.1}
\]

The inherited adjacent-primitive theorem places its body plane
$\mathcal S=\langle\alpha,\beta\rangle$ in the **full summed** body ideal.
The inherited rank-at-most-two body theorem therefore gives

\[
\dim(S_2\gamma)\ge3
\quad\text{for every }0\ne\gamma\in\mathcal S.
\tag{4.2}
\]

These two inputs and their exact scope are retained in the
[body-shadow proof](body-rank-three.md). They do not assert divisibility
by a particular body form.

Suppose $\dim(S_1\mathcal S)=3$. The new classification in that proof
gives a common singular annihilator $L\mathcal S=0$. Modulo $L$, the
one-dimensional linear relation space has a relation of rank two:
otherwise an additional independent body form would kill one nonzero
member of $\mathcal S$, contradicting symplectic Lefschetz. After
compatible choices of a source basis and a coefficient basis $y,z$,
the relation is

\[
z\alpha=y\beta.
\tag{4.3}
\]

Thus the linear and quadratic body images have the formal presentation
of the two generators $y e,z e$ of a binary ideal, through the relevant
degrees. In degree two of the body action, there is a surjection

\[
\mathbb C[y,z]_3\twoheadrightarrow S_2\mathcal S,
\quad
y^3\mapsto y^2\alpha,\quad
y^2z\mapsto yz\alpha=y^2\beta,
\quad\ldots.
\tag{4.4}
\]

If its kernel contained a nonzero cubic $F$, factor it over $\mathbb C$
as $F=\ell G$ with $\ell$ linear and $G$ quadratic. The nonzero member
$\gamma$ of $\mathcal S$ corresponding to $\ell e$ would then satisfy
$G\gamma=0$. Its entire quadratic action factors through the
three-dimensional binary quadratic space, since $L\gamma=0$; the
additional nonzero relation would give $\dim S_2\gamma\le2$,
contradicting (4.2). Therefore (4.4) is an isomorphism and

\[
\dim S_2\mathcal S=4.
\tag{4.5}
\]

Under this exact identification, the raw equation (4.1) is the literal
polynomial identity

\[
\bigl(\Lambda^2\Omega|_{L=0}\bigr)(yA+zB)=0
\quad\text{in }\Lambda^2U^*\otimes\mathbb C[y,z]_3.
\tag{4.6}
\]

The binary gap (1.5) forces $A=B=0$, a contradiction. This argument
uses the original restriction of the same net and the complete body
relations through the target degree. It is not an inference from the
size of an auxiliary rectangle.

We have proved the following universal necessary condition on the
genuine remaining rank-two raw source:

\[
\boxed{\dim(S_1\mathcal S)\ge4
\quad\text{for every actual rank-two raw source, odd }q\ge9.}
\tag{4.7}
\]

The body-only example with shadow three remains valid. What excludes
it here is the additional actual compound equation (4.6). This is why
the body-only sharpness example does not refute (4.7).

## 5. Scope

Equation (4.7) applies to arbitrary auxiliary pencils, including ones
containing nondecomposable bivectors. For a common-vector pencil, it
reduces the possible linear relation space from dimension three to at
most two. The companion
[common-Pfaffian proof](common-pfaffian-pencil.md) uses this precise
improvement to force the already excluded actual three-to-four matrix
compression, closing the complete Grassmann-pencil branch for odd
$q\ge9$.

No result here removes arbitrary nondecomposable auxiliary pencils or
higher coefficient ranks. The binary formula (1.2) by itself does not
give injectivity after general exterior-body substitution; (4.4)--(4.6)
are the special exact identification making this one application valid.
All eta-cycle conditions, the target cubic primitive, full incoming
images, and higher corrected-differential terms remain as in the saved
actual Pfaffian model.

# Results: complete first-interior injection and response-nine closure

Date: 2026-10-28. These are uniform proved partial results for the actual
Pfaffian-complex route. The full second compound, the first wall, and
generic R-charge concentration remain open.

## 1. Actual objects and the remaining research goal

Write $q=2h+1$, $r=h+1$, $\dim U=q$, and
$Z=E_{2r}\otimes H_2$. The body variables in
$S=\mathbb C[x_1,x_2,x_3]$ act by the three fixed actual invariant
two-forms. Let

\[
\Omega(x)=\sum_{i=1}^3x_i\Omega_i,\qquad
\Omega_i:U\longrightarrow U^*
\]

be one ternary alternating net. Its compound coefficients are always
formed from these same three matrices. On the inherited spectator open,
the full remaining raw second-compound source is

\[
X_\Omega=\ker\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right].
\tag{1.1}
\]

The adjacent-primitive theorem places every coefficient of (1.1) in the
full summed positive ideal

\[
\mathcal B_+=S_1\Lambda^{q-3}Z.
\tag{1.2}
\]

For a coefficient-rank-two tensor
$A_0\otimes\alpha_0+A_1\otimes\alpha_1$, put
$K=\langle A_0,A_1\rangle$ and
$\mathcal S=\langle\alpha_0,\alpha_1\rangle$.
The actual auxiliary coefficient map is

\[
C_K:K\otimes S_2^*\longrightarrow\Lambda^2U^*,
\qquad c(K)=\operatorname{rank}C_K,
\tag{1.3}
\]

and $w(A)=\operatorname{rank}C_{\mathbb CA}$.
The source tensor identifies $K^*$ with $\mathcal S$, and its actual
equation is the inclusion

\[
\operatorname{im}m_{\mathcal S}^*
\subset\ker C_K,\qquad
m_{\mathcal S}:S_2\otimes\mathcal S\longrightarrow\Lambda^{q+3}Z.
\tag{1.4}
\]

These are the literal maps from the
[inherited auxiliary-pencil proof](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
No independent auxiliary response or freely chosen annihilator replaces
(1.4).

The prioritized first wall remains

\[
\ker(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V,
\qquad \dim V=3q+3,\quad q\ge11\text{ odd},
\tag{1.5}
\]

for generic $C\in\Lambda^qV$. The new conclusions below do not yet
prove (1.5).

## 2. Entire first-interior scalar channel: an actual uniform isomorphism

**Theorem A.** For every odd $q\ge9$, a nonempty actual-net open
satisfies

\[
\Lambda^2\Omega:
\Lambda^2U\otimes V_{\operatorname{Sp}(E)}(2^{r-2})\otimes S_1
\xrightarrow{\sim}
\Lambda^2U^*\otimes V_{\operatorname{Sp}(E)}(2^{r-2})
\otimes(S_3/\mathcal H_3).
\tag{2.1}
\]

Here $\mathcal H_3$ is the complete actual harmonic Cartan relation.
This is the body type $(a,b,s)=(r-2,0,2)$, with the full symplectic
multiplicity factor. Thus every element of $X_\Omega$ has zero projection
to the entire first-interior isotypic component, at every coefficient
rank, including arbitrary mixtures with other body types.

The proof in [first-interior-compound.md](../work/first-interior-compound.md)
uses an actual spin-$h$ skew net and then, only where needed, anisotropy
of its three original coefficients. Identifying $S_3/\mathcal H_3$ with
$S_1$ by the Laplacian, its literal multiplicity operator is

\[
T_{jk}=C\delta_{jk}+A_jB_k+A_kB_j,
\quad
A_i=J_i\otimes1,\ B_i=1\otimes J_i,\ C=\sum_iA_iB_i.
\tag{2.2}
\]

All total-spin blocks are computed exactly. Odd blocks have eigenvalue
$F(F+1)-H$, $H=h(h+1)$. Every even interior block has determinant

\[
\frac12\left[L^2-(5H+2)L+6H^2-2H\right],
\qquad L=F(F+1).
\tag{2.3}
\]

Its vanishing would require $(H+14)^2-192$ to be a square. The resulting
finite factorization proves there is no such block for $h\ge4$; this
is an exact arithmetic argument for all $h$, not a list of rank tests.
Both endpoint blocks are also nonzero. If $h$ is even the spin witness
is already invertible. If $h$ is odd, its only kernel is one spin-$h$
copy.

The derivative of actual coefficient anisotropy on that kernel is the
spin-two quadrupole representation with nonzero coefficient

\[
c_h=\frac{3(h-1)(h+2)}{(2h-1)(2h+3)}.
\tag{2.4}
\]

A generic quadrupole is invertible for every $h\ge4$. The potentially
resonant case $h(h+1)=3m^2$ is handled by an explicit nonzero
second-order Schur coefficient under the perturbation
$F_+^2+F_-^2$. Thus even those infinitely recurring arithmetic
resonances are removed by an allowed deformation of the same net.
This gives a genuine determinant witness uniformly in $q$.

The compound preserves body isotypic components, which justifies the
assertion about mixed raw sources. Arbitrary full $\eta$ does not
preserve those components. The connection to $\eta$ uses the inherited
cubic-primitive theorem; it is not an independent blockwise
decomposition of $\eta$-cohomology.

## 3. Exact quadratic-shadow-three classification

**Theorem B.** A two-plane $\mathcal S\subset\mathcal B_+$ satisfies
$\dim(S_2\mathcal S)=3$ if and only if

\[
\boxed{
\mathcal S=v\otimes\Pi,\qquad
0\ne v\in V_{\operatorname{Sp}(E)}(2^{r-2}),\qquad
\Pi\subset S_1,\quad \dim\Pi=2.
}
\tag{3.1}
\]

In particular, the symplectic coefficient is fixed across the plane.
There is no mixing with other scalar depths, positive-second-label
body types, or independent representation coefficients.

The proof has two parts.

First,
[quadratic-net-reduction.md](../work/quadratic-net-reduction.md)
classifies the three-dimensional quadratic annihilator of an
individual coefficient with quadratic image dimension three. If it
has a common factor, it is exactly $L S_1$; body levelness makes
$L$ a singular linear annihilator. Without a common factor, the
number of linear syzygies gives a noncollinear length-three scheme,
a length-two scheme, a single reduced point, or an Artin complete
intersection of three quadrics. The one- and two-point tails are
excluded using full body levelness and the saved two-point theorem.
The length-three lemma removes every positive-second-label component.
The complete-intersection case leaves only three depth-one modules;
Gorenstein duality and the complete projected Cartan relations exclude
the two non-scalar ones. Hence every individual coefficient is either
entirely scalar, or entirely positive-second-label with annihilator
$L S_1$.

Second,
[rank-nine-body.md](../work/rank-nine-body.md)
retains the **fixed common quadratic target** of the whole coefficient
plane. Scalar inverse forms at depth $s\ge3$ are divisible by the fixed
body quadratic. A quadratic-rank-three such inverse form must be a
null power times that quadratic; a projective line cannot consist of
pure powers of degree at least two. Projection to any nonzero scalar
channel is injective on the coefficient plane, so only scalar depth
two can remain. One isotropic member then removes all mixed
positive-second-label projections, and the explicit quadratic action
forces the symplectic coefficient in (3.1) to be fixed.

If all scalar projections vanish, every member has annihilator
$L_\gamma S_1$ with $L_\gamma$ on the smooth body conic. The actual
quadratic-action bundle over $\mathbb P(\mathcal S)$ is

\[
S_2\otimes\mathcal O\longrightarrow
(S_2\mathcal S)\otimes\mathcal O(1),
\tag{3.2}
\]

an everywhere surjection with kernel of rank three and degree $-3$.
That kernel is three copies of the moving annihilator line, so the
line has degree $-1$. But any map from $\mathbb P^1$ to the body
conic has even pullback degree from the coefficient plane. This
contradiction excludes the last case and completes Theorem B.

The locus (3.1) really exists in the actual body. Its exclusion from a
raw kernel therefore needs Theorem A. Body-growth arguments alone
cannot remove it.

### Corollary: the entire response-nine stratum is closed

For every odd $q\ge9$, every actual rank-two raw source on the common
net open must satisfy

\[
\boxed{\dim(S_2\mathcal S)\ge4,\qquad c(K)\le8.}
\tag{3.3}
\]

Indeed a three-dimensional quadratic shadow would place the source in
(2.1), where it is zero. Equation (1.4), whose ambient domain has
dimension twelve, gives the second inequality. In particular the
entire previously remaining $c(K)=9$ rank-two stratum is excluded.

Together with the
[preceding linear-shadow theorem](../../20261028-pfaffian-pencil-closure/work/binary-compound-gap.md),
a genuine rank-two raw source has both
$\dim S_1\mathcal S\ge4$ and $\dim S_2\mathcal S\ge4$.
The sharper inherited necessary inequality
$c(K)\le3+\min_{A\ne0\in K}w(A)$ remains in force.
Neither pair of shadow bounds is a complete coefficient-span incidence
dimension estimate.

There is also a useful exact annihilator refinement: if the quadratic
ideal of a noncollinear length-three scheme kills a nonzero coefficient
in $\mathcal B_+$, that coefficient has one scalar depth and is
$v\otimes L^{s-1}$ for a null $L$. The scheme is necessarily a
curvilinear triple point on the body conic. In fixed inverse-form
coordinates $Q=XZ-Y^2$ its quadratic ideal is
$\langle z^2,yz,2xz+s y^2\rangle$, which distinguishes the depth.
Three reduced noncollinear points kill no nonzero coefficient in
the full positive ideal.

## 4. Larger nondecomposable auxiliary families excluded

Let $P:\mathbb P^2\to\mathbb P(U)$ be the actual Pfaffian embedding.
The whole Grassmann-pencil branch was already closed in the preceding
attempt. The present extension concerns pencils with one decomposable
member and a potentially rank-four second member.

**Theorem C.** For every odd $q\ge11$, no rank-two raw source has
auxiliary pencil $K=\langle A_0,B\rangle$ satisfying
$A_0\wedge B=0$ in either of these cases:

- $A_0=u\wedge v$, where $u=P(t)$ and $v$ is a nonzero Pfaffian tangent
  lift at $t$;
- $A_0=P(t_1)\wedge P(t_2)$, where $t_1\ne t_2$ and the scalar
  linear pairing $\Omega(x)(P(t_1),P(t_2))$ is not identically zero.

The equation $A_0\wedge B=0$ permits every
$B=u\wedge a+v\wedge b$, with unrestricted $a,b\in U$.
For the tangent branch this extends the previously closed family
whose second-member projection was constrained by the tangent
three-plane.

The proof in
[decomposable-member.md](../work/decomposable-member.md)
projects the **actual** raw equation and uses an exact support lemma
for the coefficients of

\[
(xa+yb)\wedge(ze+xc+yd).
\tag{4.1}
\]

Quadratic coefficient span at most three forces the five displayed
vectors to span at most three dimensions. Applied to the net, this
produces a simultaneous actual $3\to5$ compression with a marked
Pfaffian tangent or secant.

The complete skew-form flag count gives positive codimension for odd
$q\ge13$. At $q=11$ certain marked incidence strata have zero
codimension bound. They are treated separately, not discarded.
Each relevant incidence is an irreducible constant-rank linear kernel
bundle. Explicit genuine skew restrictions show a nonempty open where
the projected minors define three distinct reduced noncollinear
points. Such an ideal has zero annihilator on $\mathcal B_+$ by the
body theorem above. Thus a raw source can occur only on a proper
closed subset of those borderline incidences; their image in net
space is proper. This completes the uniform theorem including $q=11$.

The restrictions used to establish that open are witnesses within the
actual marked skew incidence. They are not numerical ranks of physical
exterior matrices, and are not substituted for generic-net hypotheses.

## 5. Exact scope after this batch

The remaining rank-two problem is now concentrated in non-Grassmann
auxiliary pencils with $c(K)\le8$, subject to all the inherited
member-response constraints and the new quadratic-shadow floor.
Important unresolved subfamilies include zero-pairing Pfaffian
secants, pencils with $A_0\wedge B\ne0$ even when $A_0$ is a tangent
or secant bivector, and pencils containing no decomposable member.
All coefficient ranks at least three also remain.

The full generic-$\eta$ incidence still concerns the actual image of
coefficient spans, including the spectator and the exact fourth/third
shadow budget. Theorems A--C remove concrete raw strata; they do not
supply that remaining incidence dimension bound. The inherited
cubic-primitive theorem must still be used when passing from an
equation modulo an $\eta$-boundary to the raw compound equation.

The saved
[complete corrected-differential bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
retains every low incoming image, $\eta$-boundary, primitive repair,
and higher term. Simultaneous injection of all required compounds
implies the first wall by scalar dilation; a single compound only
permits the exact Schur reduction stated there. Its full hypotheses
have not been proved. Larger-$N$ induction is therefore not claimed.

All conclusions here are uniform proofs over $\mathbb C$ for the
stated ranges. They neither give a generic RC counterexample nor use
finite physical-parameter rank calculations as proof.

# Handoff: the two depth-one five-shadow systems are closed

Date: 2026-10-29. Read [RESULT.md](../output/RESULT.md) first.
The full second compound on eta cohomology, the first wall and original
generic RC remain open.

## 1. Do not restart the two rank-two systems

For every odd \(q\ge11\), on one nonempty open of actual ternary
nets, there is no coefficient-rank-two raw source with a nonzero
depth-one \(b=2\) projection of quadratic shadow five.
This has **no response-rank-seven hypothesis**.

Equivalently, in the single multiplicity module
\(M=M_{r-3,2}\), \(r=(q+1)/2\), the actual map

\[
\Lambda^2\Omega:\Lambda^2U\otimes M_1
\longrightarrow\Lambda^2U^*\otimes M_3
\tag{1.1}
\]

is injective on \(\Lambda^2U\otimes\Pi\), simultaneously
for every two-plane \(\Pi\subset M_1\) with
\(\dim S_2\Pi\le5\).

The prior body family \(\mathbb P^1\times\mathbb P^2\) is
real and remains unchanged. Its rank-two actual realizations have
now been excluded. The complete proof is
[transverse-incidence.md, Sections 8--10](transverse-incidence.md).

At \(c(K)=7\), every nonzero body-type/symplectic-functional
projection of a rank-two raw source has rank two and target dimension
five. Therefore its entire depth-one \(b=2\) isotypic component
vanishes, including all multiplicities. At lower responses, the
new theorem excludes the five-shadow subcase; it does not impose
the response-seven identities on larger-shadow planes.

## 2. New actual equations and their reusable scope

For the normal planes

\[
\Pi_\epsilon=\langle\beta,\delta+\epsilon\alpha\rangle,
\quad\epsilon=0,1,
\quad
\alpha=xe^2,\quad\beta=2ye^2+3xef,\quad
\delta=\tfrac13ze^2+2yef+xf^2,
\tag{2.1}
\]

all five equations were retained. Normalize the actual binary
endpoints as \(Z=\Omega_z\) and
\(E=\epsilon Z/2-5\Omega_x/3\); then \(C\) lies in the
whole polarized kernel of \((E,Z)\), inside its Pfaffian span
\(F\), \(\dim F=m=h+1\).

With \(u=f_h\), \(M=\Omega_y|_{\Lambda^2F}\),
\(a=Mu\ne0\), \(R=\ker M\), and
\(N=MCM^{\mathsf T}\), the exact necessary equations include

\[
Q=D_0^{\mathsf T}b^{\mathsf T}
=\tfrac13MC+vu^{\mathsf T},
\qquad N=3a\wedge v,
\qquad Ca=-3(u^{\mathsf T}v)u.
\tag{2.2}
\]

The endpoint equation is essential: it is the zero last row of
\(Q\), not an optional normalization.

The first equation now fixes the formerly apparent freedom in \(v\):

\[
v=\lambda(S+\tfrac{3\epsilon}{4}I)a,
\qquad N=3\lambda a\wedge Sa,
\tag{2.3}
\]

where \(S\) is the regular nilpotent shift in the actual
Pfaffian basis. Since \(a_h=0\), \(a\ne0\), the columns
\(a,Sa\) are independent. Thus \(\lambda,v,b\) are fixed
by \((M,C)\) before the cross block or complementary skew block
of \(\Omega_y\) varies.

The last equation and the second equation fix \(B_{FF}\) modulo
exactly \(u\wedge R\). In the second equation's mixed output
block, quotienting by \(\mathbb Ca\) kills this whole ambiguity.
When \(N\ne0\), the same matrix's complementary skew block
\(K\) must then satisfy an affine equation with linear part

\[
-15\overline v(Kd)^{\mathsf T},\qquad d=D_0a\ne0,
\tag{2.4}
\]

of rank exactly \(h-1\). The binary complement blocks remain
arbitrary. See [full-depth-one-system.md](full-depth-one-system.md).

The free-block theorem applies without a response-rank hypothesis
but requires \(N\ne0\). The zero-sandwich branch is handled
separately by the radical incidence, not by applying (2.4) with
\(\overline v=0\).

## 3. Exact polarized support and all small-parameter cases

For the polarized kernel, write \(e_i=f_{2i}\),
\(o_j=f_{2j+1}\). Its entire coefficient tensor is

\[
C=\sum_{i,j}a_{i+j}e_i\wedge o_j,
\qquad C=\begin{pmatrix}0&H\\-H^{\mathsf T}&0\end{pmatrix},
\quad H_{ij}=a_{i+j}.
\tag{3.1}
\]

[polarized-support.md](polarized-support.md) proves the deficient-middle
binary apolar classification with exact degree range. The unique
length-\(r\) scheme controls rank-\(2r\) support, and the endpoint
lies in that support exactly when the scheme contains infinity.

For rank four the full projective coefficient family has dimension
three, and the endpoint-containing family has dimension two. For
rank six in the required \(h\ge7\) range, the corresponding
endpoint family has dimension four. At \(h=5\), the rank-six
Hankel matrix is full rank, its projective family still has dimension
four, and support is all of \(F\). There is no unique cubic scheme
at this exception.

The only decomposable polarized coefficient containing the endpoint is
\([f_{h-1}\wedge f_h]\); all other decomposable coefficients form
a one-dimensional projective family without that endpoint. They were
included directly in Section 9 of the incidence proof. This is what
removes the need for \(w(C)=5\) or \(c(K)=7\).

For \(N=0\), retain every radical position. In particular:

- rank four requires a two-dimensional Lagrangian radical inside its
  support, with the endpoint zero-pairing conditions included;
- rank two requires the radical to meet its support; when the endpoint
  is outside the support but in support plus radical, the radical lies
  in the resulting three-space and has a smaller parameter family;
- nondegenerate \(M\), allowed when \(m\) is even, can occur only
  with rank-two \(C\), and belongs to the nonzero-sandwich analysis.

On the inherited net open, the new normal-form bad locus has codimension
at least \(m-5=(q-9)/2>0\), after all projective coefficient and three
body-plane parameters. The binary coefficient line varies over the
full dual plane throughout. No finite physical-parameter rank test was
used.

## 4. A concrete next target: the full three-space G_L

The rank-two theorem does not remove a rank-three projected source
using the entire body three-space
\(G_x=\langle\alpha,\beta,\delta\rangle\). Its body shadow
is five, and its actual equation is still the complete system

\[
\begin{aligned}
M_{yy}A-4M_{xy}B+8M_{xx}C&=0,\\
M_{yz}A-(4M_{xz}+\tfrac32M_{yy})B+\tfrac43M_{xy}C&=0,\\
M_{zz}A-\tfrac53M_{xz}C&=0,\\
M_{yz}B-(2M_{xz}+\tfrac13M_{yy})C&=0,\\
M_{zz}B-\tfrac13M_{yz}C&=0.
\end{aligned}
\tag{4.1}
\]

Here \(A,B,C\) are independent auxiliary coefficients. One cannot
set \(A=\epsilon C\), or apply the polarized-kernel theorem to
the third equation, without a new argument. The rank-two normal-form
classification used precisely that dependence; it is not present in
(4.1). The fact that the coefficient space contains the rank-three
body vector \(\alpha\) also does not invoke the earlier theorem,
which concerns tensor coefficient rank two.

There is now a useful consequence for arbitrary full raw sources:
any nonzero projection to this multiplicity module with coefficient
space of dimension at least two and quadratic shadow at most five
must have coefficient rank **three** and its coefficient space must
equal one \(G_L\). The prior body theorem gives containment in a
unique \(G_L\); rank one is inheritedly excluded, and the present
theorem removes rank two. This does not bound the coefficient rank
across all symplectic multiplicities.

## 5. Other remaining strata

Keep the following unfinished pieces explicit:

1. Depth-one rank-two planes with joint quadratic shadow at least six,
   possible at lower auxiliary response ranks.
2. The \(b=2\) channels of depths \(s\ge2\). The exact null-power
   lift coordinates from the previous attempt remain available, but
   their low-shadow coefficient geometry is not classified here.
3. Higher positive second labels. At response seven, any nonzero
   \(b\ge4\) projection still has constant individual quadratic
   rank five, with every auxiliary pencil member of response rank six.
4. The scalar null-power branch
   \(v\otimes(A\otimes L^{s-1}+B\otimes g)\), \(s\ge3\),
   and scalar planes without a rank-three member. The curvilinear
   triple-point annihilator is not \(LS_1\).
5. General coefficient ranks at least three and the actual
   coefficient-span-image dimension bounds.

The positive-label rank-three-member theorem from the previous
attempt remains valid for **all** rank-two raw sources and all odd
\(q\ge11\), without \(A\wedge B=0\). The all-rank raw shadow
floor remains five. The present theorem does not increase that floor
to six globally.

## 6. Eta and the complete first-wall differential are still required

The inherited first-compound injection holds for odd \(q\ge7\),
in body degrees at most \(q\), on actual eta cohomology with the
full incoming image. The complete cubic-primitive elimination and
rank-one raw exclusion hold for odd \(q\ge9\).

Use that cubic-primitive theorem before replacing an eta-boundary
equation by a literal raw equation. Full eta does not preserve the
body projections used above. Its exact evaluation rank is

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4 Z)
+\dim(\mathcal S\wedge\Lambda^3 Z).
\tag{6.1}
\]

One still needs the actual image-stratum inequalities
\(\dim\Sigma_{t,r}(\Omega)<r\), or another full raw-cycle
argument. The present auxiliary incidence is not that eta incidence.

Only after the full second compound is handled should the proof move
to the exact higher Schur residual. The saved
[transfer bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
shows that simultaneous injection of all required compounds
\(k=1,\ldots,h\) for one actual pair gives the first-wall equality
under one scalar dilation, while retaining all repairs and incoming
images. Injectivity of the second compound alone does not supply
the remaining hypotheses. A uniform later-wall induction is a further
obligation after the first wall.

## 7. Files and review

- [Main result](../output/RESULT.md)
- [Source and scope audit](../source-audit.md)
- [Independent analytical review](review-block-incidence.md)
- [Hankel support theorem](polarized-support.md)
- [Complete matrix-block theorem](full-depth-one-system.md)
- [Full actual-net incidence](transverse-incidence.md)

All new writes are confined to this attempt. No previous attempt or
problem statement was changed. No complete RC proof or generic RC
counterexample is asserted.

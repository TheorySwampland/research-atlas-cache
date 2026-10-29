# Handoff: rank-three members closed, two depth-one five-shadow systems remain

Date: 2026-10-29. Start with [RESULT.md](../output/RESULT.md).
The first-wall equality and original generic RC remain open.

## 1. Do not restart the newly closed positive-label branch

For every odd \(q\ge11\), a coefficient-rank-two actual raw
source cannot have a positive-second-label coefficient of individual
quadratic multiplication rank three. This has **no** \(c(K)\)
or joint-shadow hypothesis. See
[rank-three-integration.md](rank-three-integration.md).

The former \(A\wedge B\ne0\) gap is closed in this entire
branch. The proof retains all actual four-response secants and
tangents, both scalar pairings, and tangent directions transverse
to the singular body line. The essential new inputs are:

- [middle-divisibility.md](middle-divisibility.md): a nonzero
  \(I_{\Gamma,2}\)-annihilated middle vector in \(LM_s\)
  forces \(L^2\in I_{\Gamma,2}\), at every depth.
- [response-seven-auxiliary.md](response-seven-auxiliary.md): if
  \(w(B)=4\) and a coefficient line contains the support of
  its scheme, a response of \(A\) on that line lying in the
  complete response span \(R_B\) forces \(A\in\mathbb CB\).
- The inherited middle-hyperplane/trace theorem removes responses
  five, and levelness removes responses six. Full common-annihilator
  injection removes the remaining zero middle vector.

The two uses of rank must not be conflated: the theorem is about
tensor coefficient rank **two** with an individual coefficient of
quadratic multiplication rank **three**. It does not exclude a
tensor of coefficient rank three.

The older all-coefficient-rank raw shadow floor remains
\(\dim S_2\mathcal S\ge5\) for odd \(q\ge9\). No new
global shadow floor of six is asserted.

## 2. A remaining rank-three member is exactly a scalar null-power branch

If any rank-two raw source has an individual rank-three member,
its entire source is now scalar. The already proved scalar
classification, together with rank-one projections, gives

\[
a=v\otimes\bigl(A\otimes L^{s-1}+B\otimes g\bigr),
\qquad s\ge3,\quad L\text{ singular},\quad
g\in S_{s-1}\setminus\mathbb C L^{s-1}.
\tag{2.1}
\]

There is one depth and one full symplectic vector \(v\).
The fixed curvilinear length-three ideal of the null power
determines the depth. See the original
[rank-nine-body.md, Sections 3--4](../../20261028-pfaffian-response-nine/work/rank-nine-body.md)
and Section 4 of [the new integration](rank-three-integration.md).

That scalar raw equation is not closed. Its quadratic annihilator
is a curvilinear triple-point ideal, not \(LS_1\); do not apply
the positive-label line argument to it. Bare and first-interior
scalar depths one and two have already been removed.

## 3. The response-seven identities and positive projections

For \(a=A\otimes\alpha+B\otimes\beta\), write
\(K=\langle A,B\rangle\), \(\mathcal S=\langle\alpha,\beta\rangle\).
The exact actual inclusion remains

\[
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\]

At \(c(K)=7\), and only there for the following equalities,

\[
\dim S_2\mathcal S=5,\qquad D_a=\ker C_K,
\qquad w(B)=1+\rho(\alpha).
\tag{3.1}
\]

The complementary pairing in (3.1) is fixed by the actual source
tensor and remains valid after source basis changes.

If the source has a nonzero positive-label projection, all
auxiliary members have \(w\ge5\) and all full coefficients
have \(\rho\ge4\). If it has any nonzero \(b\ge4\)
projection, the stronger conclusion is

\[
w(D)=6\quad(0\ne D\in K),\qquad
\rho(\gamma)=5\quad(0\ne\gamma\in\mathcal S).
\tag{3.2}
\]

This uses the old absence of individual quadratic rank four
in a higher positive label, plus the new absence of rank three.

Every nonzero body-type/symplectic-functional projection of a
rank-two source has rank two: rank-one raw projections are forbidden.
At response seven its target is again exactly five dimensional,
so (3.1) applies with the same auxiliary \(K\).

For \(c(K)\le6\), keep only the inclusion. The new rank-three
exclusion still applies, but the equality and precise rank
correlation in (3.1) do not transfer.

## 4. Complete depth-one b=2 coefficient geometry

The full proof [five-shadow-planes.md](five-shadow-planes.md)
classifies the entire determinantal scheme

\[
\{\Pi\in\operatorname{Gr}(2,M_1):\dim S_2\Pi\le5\}
\simeq\mathbb P^1\times\mathbb P^2.
\tag{4.1}
\]

Every such plane belongs to a unique three-space \(G_L\),
where \(L\) is singular. Normalize \(L=x\) and use

\[
\alpha=xe^2,\qquad
\beta=2ye^2+3xef,\qquad
\delta=\tfrac13ze^2+2yef+xf^2.
\tag{4.2}
\]

Then \(G_x=\langle\alpha,\beta,\delta\rangle\), with fixed
joint quadratic target dimension five. In \(G_x\), individual
rank is five off \(\langle\alpha,\beta\rangle\), four on
that line except \(\alpha\), and three at \(\alpha\).

After the actual rank-three-member exclusion, every nonzero
rank-two depth-one five-shadow projection is exactly one of
the two body orbits

\[
\boxed{\Pi_\epsilon=\langle\beta,\delta+\epsilon\alpha\rangle,
\qquad\epsilon=0,1.}
\tag{4.3}
\]

The full table, exact Cartan identities, unique Borel-fixed
plane, tangent equations and global smoothness proof are saved.
Do not spend another turn treating arbitrary body planes at
this depth or assuming all their coefficients have rank at most four.

The same body theorem says any coefficient space of dimension
at least two and shadow at most five in this one multiplicity
module is contained in one \(G_L\), hence has dimension at
most three. It does not give a dimension-three bound for the
full coefficient space across all symplectic multiplicities.
An actual rank-three projected tensor may use the entire
\(G_L\); it has not been removed.

## 5. The two exact same-net systems

Use the literal expansion

\[
\Lambda^2\Omega=x^2M_{xx}+xyM_{xy}+xzM_{xz}
+y^2M_{yy}+yzM_{yz}+z^2M_{zz}.
\]

For \(B\otimes\beta+C\otimes(\delta+\epsilon\alpha)\),
all five equations are

\[
\begin{aligned}
-4M_{xy}B+(8M_{xx}+\epsilon M_{yy})C&=0,\\
-(4M_{xz}+\tfrac32M_{yy})B+
(\tfrac43M_{xy}+\epsilon M_{yz})C&=0,\\
(\epsilon M_{zz}-\tfrac53M_{xz})C&=0,\\
M_{yz}B-(2M_{xz}+\tfrac13M_{yy})C&=0,\\
M_{zz}B-\tfrac13M_{yz}C&=0.
\end{aligned}
\tag{5.1}
\]

The third equation is a nonsquare polarization. Set
\(Z=\Omega_z\), \(Z'=\epsilon Z/2-5\Omega_x/3\).
The new [polarized kernel theorem](polarized-binary-kernel.md)
puts \(C\) in an explicit \(h\)-dimensional subspace of
\(\Lambda^2F_\ell\), \(\ell=\{y=0\}\).
In endpoint-adapted Pfaffian coordinates it has basis

\[
C_j=\sum_{i=\max\{0,2j+1-h\}}^j
(-1)^i f_i\wedge f_{2j+1-i},\qquad0\le j<h.
\tag{5.2}
\]

The basis depends on the two endpoints \(Z,Z'\). A scalar
change of the binary variables must be applied to the original
matrices as well; it does not free the other compound coefficients.

At response seven, \(w(C)=5\). A decomposable vector of
(5.2) is a Pfaffian secant or tangent and has four responses,
so the remaining \(C\) is nondecomposable.

## 6. New transverse restrictions on those systems

Let \(M=\Omega_y|_{\Lambda^2F_\ell}\) and
\(u=\ker\Omega_z\). The last two equations of (5.1) imply
the exact identity

\[
MC M^{\mathsf T}
=3\bigl((Mu)v^{\mathsf T}-v(Mu)^{\mathsf T}\bigr)
\tag{6.1}
\]

for a covector \(v\); see
[transverse-binary-residual.md](transverse-binary-residual.md).
The full skew blocks on the complement of \(F_\ell\) were
retained in deriving it. Nondegenerate \(M\) is impossible
for a response-seven source.

On a further common actual-net open, the full coefficient-line
incidence gives the following exact remaining possibilities:

| Parity | \(\dim\ker M\) | Alternating rank of \(C\) |
| --- | ---: | ---: |
| \(q\equiv1\pmod4\) | 1 | 4 |
| \(q\equiv3\pmod4\) | 2 | 4 or 6 |

In the first row, the endpoint \(u\) and radical line are
both in \(\operatorname{supp}C\). This makes classification
of the rank-four portion of (5.2), with its correlated radical,
a concrete next step. In the second row, the singular transverse
forms occur on a proper locus of dimension at most one in the
**full dual coefficient plane**.

Do not replace this last locus by finitely many null-body
directions. The singular form \(L=x\) defining \(G_L\)
and the polarized binary line \(y=0\) are different objects;
the latter also varies with the coefficient plane. Its pullback
to the three-dimensional plane family may be two dimensional.

The first two equations of (5.1), and all unused components
of its other equations, remain to be imposed. Neither the rank
bound nor the displayed h-dimensional auxiliary kernel proves
their joint injectivity. The radical is a function of the same
original matrix as its Pfaffian support, not an independent flag.

## 7. Other unfinished source strata

The following remain open and should be kept in the work plan:

1. The two full depth-one systems (5.1), particularly the correlated
   rank-four or rank-six degeneracies above.
2. Depths \(s\ge2\) in \(b=2\), and higher positive labels
   subject to the constant-rank condition (3.2).
3. The scalar null-power branch (2.1) and scalar planes without
   a rank-three member.
4. Lower response strata \(c(K)\le6\) and unrestricted tensor
   coefficient ranks at least three. The complete three-space
   equation at depth one is (9.2) of the body note.

The exact [second and third null-power lifts](null-power-lifts.md)
are available, with dimensions \(3n-1\) and \(6n-4\),
\(n=s+1\). Their complete relation-vector coordinates use
only degrees before the first Cartan syzygy; multiplying further
and canceling that map requires a fresh degree check.

## 8. Eta and the corrected first-wall differential

The inherited \(k=1\) actual eta-cohomology injection applies
for odd \(q\ge7\), in body degrees at most \(q\).
Full cubic-primitive elimination and coefficient-rank-one raw
exclusion apply for odd \(q\ge9\). The all-required-compound
common-annihilator theorem applies only on that specified
source subspace.

The full eta evaluation rank is still

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\tag{8.1}
\]

Actual coefficient-span-image strata must still be bounded
against (8.1). Full eta does not preserve the body projections
used above. Use the complete cubic-primitive theorem before
passing from an eta-boundary equation to a raw equation.

The [saved transfer bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
retains the original incoming image, actual lower-compound target
image, every primitive repair and the complete corrected
differential. Simultaneous complete injections of all compounds
\(1\le k\le h\) imply the first wall. Only completing \(k=2\)
would still leave the full higher Schur residual.

No first-wall vanishing premise for larger \(N\) has been
established. No finite physical-parameter rank checks were used,
and no complete generic RC theorem or generic counterexample is
claimed by this attempt.

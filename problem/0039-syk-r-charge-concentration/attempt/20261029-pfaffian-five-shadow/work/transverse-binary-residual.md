# Transverse skew restrictions in the two depth-one residual systems

Date: 2026-10-29. Status: the exact block identity, uniform radical
bounds, and auxiliary-rank restrictions below are proved. The two
complete same-net systems remain unsolved.

## 1. Retain the complete five equations

Take a coefficient-rank-two source of response rank seven whose
depth-one \(b=2\) projection is nonzero. The new
[body classification](five-shadow-planes.md) and
[rank-three exclusion](rank-three-integration.md) put its projected
coefficient plane, by an actual body \(\operatorname{SL}_2\)
change, into exactly one of the forms

\[
\langle\beta,\delta+\epsilon\alpha\rangle,
\qquad \epsilon\in\{0,1\}.
\tag{1.1}
\]

Write the auxiliary coefficients as \(B,C\), and retain the
literal coefficient convention

\[
\Lambda^2\Omega=
x^2M_{xx}+xyM_{xy}+xzM_{xz}
+y^2M_{yy}+yzM_{yz}+z^2M_{zz}.
\tag{1.2}
\]

The five equations are precisely (9.3) of the body note. The
third gives

\[
\left(\epsilon M_{zz}-\frac53M_{xz}\right)C=0.
\tag{1.3}
\]

The [complete polarized binary kernel](polarized-binary-kernel.md)
therefore puts \(C\) in an explicit \(h\)-dimensional subspace
of \(\Lambda^2F\), where

\[
F=F_\ell,\qquad \ell=\{y=0\},\qquad \dim F=h+1,
\qquad h=(q-1)/2.
\tag{1.4}
\]

The endpoint matrices are \(Z=\Omega_z\) and
\(Z'=\epsilon Z/2-5\Omega_x/3\). This is a nonsquare
polarization, with its factor of two retained. Put \(Y=\Omega_y\)
and let

\[
M=Y|_{\Lambda^2F}:F\longrightarrow F^*.
\tag{1.5}
\]

Changing the transverse coefficient matrix by a combination of
the two binary matrices does not change this restriction,
because both binary matrices are zero on \(\Lambda^2F\).
Changing its scale only scales \(M\). Thus its rank and radical
are intrinsic to this net and coefficient line.

The projection has target dimension five. The exact response-seven
correlation, applied to its rank-four coefficient \(\beta\), gives

\[
\boxed{w(C)=5.}
\tag{1.6}
\]

This equality is used only under \(c(K)=7\); none of the
following response-seven deductions is asserted for \(c(K)\le6\).

## 2. Every decomposable vector in the polarized kernel is a secant or tangent

**Lemma 2.1.** For a constant-corank-one binary pencil on dimension
\(2h+1\), \(h\ge2\), a nonzero decomposable bivector in
\(\ker\mathcal P(X,Z)\) is a Pfaffian secant or tangent bivector
of its binary Pfaffian curve.

**Proof.** Let \(C=u\wedge v\), with support plane \(D\).
Its actual binary response has the form

\[
(\Lambda^2(yX+zZ))C=y^2A+z^2B.
\tag{2.1}
\]

Suppose \(A,B\) are independent. The map from the coefficient
line to \(\mathbb P\langle A,B\rangle\) is a degree-two map.
A general fiber consists of two distinct, linearly independent
coefficient directions. At each, the image of \(D\) is the same
two-space \(H\), namely the support of the common nonzero
response. Linear combinations of those two matrices imply
\(XD+ZD=H\). This space is fixed, so every response in (2.1)
belongs to the single line \(\Lambda^2H\), contrary to
independence of \(A,B\).

Thus (2.1) is one fixed nonzero bivector times a scalar quadratic.
It is not identically zero: the binary compound kernel has no
constant section when \(h\ge2\). Its zero scheme has length two.
For a corank-one map the scheme of zeros of the image of
\(u\wedge v\) is the inverse image of \(\mathbb P(D)\) under
the Pfaffian map. Locally normalize one component of the kernel
vector in \(D\) to one; the wedge coordinates in the quotient
are exactly its components outside \(D\), up to units. This
checks the scheme statement, including a double point.

The binary Pfaffian map is the complete degree-\(h\) curve and
separates every length-two scheme. Hence \(D\) is precisely
the secant or tangent span of that zero scheme. \(\square\)

On the actual ternary four-response open for odd \(q\ge11\),
these bivectors have response rank four. Consequently (1.6)
implies

\[
\boxed{\operatorname{rank}C\ge4.}
\tag{2.2}
\]

The rank here is the alternating matrix rank of the auxiliary
bivector, not its response rank and not a body coefficient rank.

## 3. An exact identity from the last two equations

Choose \(U=F\oplus G\), with \(\dim G=h\), and an endpoint
basis so that the actual matrix \(Z\) has block form

\[
Z=\begin{pmatrix}0&-D^{\mathsf T}\\D&K\end{pmatrix},
\qquad D=(I_h\ \ 0),\qquad K^{\mathsf T}=-K.
\tag{3.1}
\]

Its radical is \(\mathbb C u\), where \(u\in F\) is the
last basis vector. The block \(K\) is arbitrary and is retained.
Write

\[
Y=\begin{pmatrix}M&-T^{\mathsf T}\\T&K_Y\end{pmatrix}.
\tag{3.2}
\]

The last equation of the full system is

\[
(\Lambda^2Z)B=\frac13\mathcal P(Y,Z)C.
\tag{3.3}
\]

Since \(C\in\Lambda^2F\), the right side has no
\(\Lambda^2F^*\) component. The corresponding component on
the left is \(\Lambda^2(D^{\mathsf T})\) applied to
\(B_{GG}\), and is injective. Thus

\[
B=\begin{pmatrix}B_{FF}&b\\-b^{\mathsf T}&0\end{pmatrix}.
\tag{3.4}
\]

Use the ordinary skew-matrix convention in which a compound is
\(ZBZ^{\mathsf T}\). The \(F^*\otimes G^*\) block of
(3.3) is

\[
D^{\mathsf T}b^{\mathsf T}D^{\mathsf T}
=\frac13MC D^{\mathsf T}.
\tag{3.5}
\]

Since the image of \(D^{\mathsf T}\) is the annihilator of
\(u\), there is a covector \(v\in F^*\), written as a
column in this basis, with

\[
Q:=D^{\mathsf T}b^{\mathsf T}
=\frac13MC+v u^{\mathsf T}.
\tag{3.6}
\]

The penultimate equation is

\[
\mathcal P(Y,Z)B
=2\mathcal P(\Omega_x,Z)C+\frac13(\Lambda^2Y)C.
\tag{3.7}
\]

Its first term on the right has no \(\Lambda^2F^*\) component,
because both \(\Omega_x,Z\) vanish on \(\Lambda^2F\).
Its full \(F^*\)-block is therefore exactly

\[
-M Q^{\mathsf T}+Q M^{\mathsf T}
=\frac13MC M^{\mathsf T}.
\tag{3.8}
\]

Substitution of (3.6), using \(C^{\mathsf T}=-C\), yields

\[
\boxed{
MC M^{\mathsf T}
=3\bigl((Mu)v^{\mathsf T}-v(Mu)^{\mathsf T}\bigr).}
\tag{3.9}
\]

All blocks eliminated in this calculation were forced to vanish
by previous exact equations. In particular, neither \(K\) nor
\(K_Y\) nor the other components of (3.7) were assumed zero.

**Corollary 3.1.** A response-seven source in either depth-one
normal form cannot have nondegenerate \(M\).

**Proof.** If \(M\) is invertible, (3.9) gives
\(C=3u\wedge M^{-1}v\). This is decomposable (and nonzero,
because the source has rank two), contradicting (2.2).
Equivalently, its intersection with the polarized kernel is the
endpoint Pfaffian tangent. \(\square\)

## 4. Uniform radical bounds over every coefficient line

For a coefficient line \(\ell\), let \(M_\ell\) be its
transverse restriction on \(F_\ell\), as in (1.5). Put
\(m=h+1\).

**Proposition 4.1.** On one nonempty open of actual ternary nets,
simultaneously for every coefficient line,

\[
\boxed{
\begin{array}{ll}
m\text{ odd}:&\operatorname{corank}M_\ell=1,\\
m\text{ even}:&\operatorname{corank}M_\ell\in\{0,2\}.
\end{array}}
\tag{4.1}
\]

When \(m\) is even, the singular-line locus is a proper closed
subset of the full dual coefficient plane, of dimension at most one.

**Proof.** Fix \(\ell\) and its two actual matrices in the
constant-rank open. Their Pfaffian span \(F_\ell\) is fixed.
The original transverse skew matrix restricts surjectively to
\(\Lambda^2F_\ell^*\). A skew form on an \(m\)-space with
corank at least \(k\), with the appropriate parity, has
codimension \(k(k-1)/2\): choosing a \(k\)-plane in its
radical and a skew form on the quotient gives dimension

\[
k(m-k)+\binom{m-k}{2}
=\binom m2-\frac{k(k-1)}2,
\tag{4.2}
\]

with equality on exact-corank-\(k\) forms.

The coefficient line parameter space has dimension two. For odd
\(m\), the corank-at-least-three bad-net incidence therefore
has codimension at least \(3-2=1\). For even \(m\), the
corank-at-least-four incidence has codimension at least
\(6-2=4\). The Pfaffian span varies algebraically with the
constant-rank net and line, and rank conditions are closed.
Projectivity of the line parameter space makes their bad-net
images closed in the inherited open. Removing those images
proves (4.1).

For even \(m\), nondegeneracy at one fixed coefficient line
is also a nonempty open condition, because its transverse skew
form is arbitrary. Intersect with this open. The singular-line
locus is then closed and proper in the two-dimensional dual
plane, so has dimension at most one. \(\square\)

The binary line \(\ell=\{y=0\}\) in normal coordinates is
not the line \(L=0\) attached to the singular form defining
\(G_L\). It also changes with the coefficient plane. Thus a
curve in the full dual coefficient plane must not be replaced
by finitely many body directions. Pullback to the three-dimensional
body-plane family can have dimension two.

## 5. Exact auxiliary ranks still possible at response seven

Intersect the new open with the point-line nonvanishing open,
so \(M_\ell u\ne0\) for every Pfaffian endpoint on its line.
Put \(R=\ker M\). Equation (3.9) says that the image of
\(C\) in \(\Lambda^2(F/R)\) has rank at most two. Deleting
\(\dim R\) rows and the same columns from an alternating
matrix lowers rank by at most \(2\dim R\). Therefore

\[
\operatorname{rank}C\le2+2\dim R.
\tag{5.1}
\]

Combine (2.2), Corollary 3.1 and Proposition 4.1. For every odd
\(q\ge11\), any surviving response-seven depth-one source has

\[
\boxed{
\begin{array}{c|c|c}
q&\dim\ker M&\operatorname{rank}C\\\hline
q\equiv1\pmod4&1&4\\
q\equiv3\pmod4&2&4\text{ or }6.
\end{array}}
\tag{5.2}
\]

In the first row there is a further intrinsic support statement:

\[
\boxed{u\in\operatorname{supp}C,\qquad
R\subset\operatorname{supp}C.}
\tag{5.3}
\]

Indeed \(C\) has rank four. If the radical line were disjoint
from its support, quotienting by it would preserve rank four,
contradicting (3.9). Hence \(R\) lies in the support. The
quotient bivector cannot be zero: the rank-drop inequality
\(\operatorname{rank}C\le\operatorname{rank}\overline C+2\dim R\)
would otherwise contradict rank four and \(\dim R=1\).
Thus (3.9) is a nonzero wedge containing \(Mu\).
Its support is contained in the image of \(\operatorname{supp}C\)
under \(M\), which puts \(u\) in
\(\operatorname{supp}C+R=\operatorname{supp}C\).

These restrictions leave genuine alternating-kernel possibilities.
They are not a solution of the other components of (3.3), (3.7),
or the first two equations of the original five-equation system.
The transverse radical and the Pfaffian support are functions of
the same actual matrices; they may not be positioned independently.
Their full correlated incidence remains a next research problem.

No statement here removes scalar body channels, higher depths,
lower response ranks, higher tensor coefficient ranks, or the
complete eta coefficient-span incidence. All fourth and third
exterior shadows, incoming images and primitive corrections in
the first-wall problem remain in force.

# Actual transverse incidence, including the zero-sandwich stratum

Date: 2026-10-29. Status: the coefficient-rank-two depth-one
five-shadow raw source is excluded for every odd \(q\ge11\),
without a response-rank hypothesis. The proof combines the exact
fixed-source codimensions below with the complementary skew-block
conditions from the complete actual system.

## 1. The same binary pencil and transverse skew matrix

Use the preceding
[transverse block calculation](../../20261029-pfaffian-five-shadow/work/transverse-binary-residual.md).
Thus

\[
q=2h+1,\qquad m=h+1,\qquad F=F_\ell,\qquad
u=\ker Z\in F,\qquad M=Y|_{\Lambda^2F}.
\tag{1.1}
\]

Here \(Z\) and the other endpoint matrix are two fixed actual members
of the ternary net. Their Pfaffian span is the fixed \(m\)-space \(F\).
The original third skew matrix restricts surjectively to
\(\Lambda^2F^*\); its other skew blocks are retained.

For a response-seven coefficient-rank-two raw source with a nonzero
depth-one \(b=2\) projection, the earlier body theorem gives one of
the two complete five-equation systems. Its distinguished auxiliary
coefficient \(C\) lies in the polarized kernel, has response rank
five, and has alternating rank at least four. On the inherited open,

\[
\begin{array}{c|c|c}
m&\dim\ker M&\operatorname{rank}C\\\hline
\text{odd}&1&4\\
\text{even}&2&4\text{ or }6.
\end{array}
\qquad Mu\ne0.
\tag{1.2}
\]

Nondegenerate \(M\) in the even case was already excluded by the
sandwich identity and response rank five. These restrictions concern
this actual source stratum; they do not transfer to lower response
rank merely by repeating the notation.

Write \(S=\operatorname{supp}C\), let \(\omega_C\) be the inverse
symplectic form on \(S\), and put \(R=\ker M\).

## 2. The endpoint equation retained by the rectangular block

The last-equation calculation gives

\[
Q=D^{\mathsf T}b^{\mathsf T}
=\frac13MC+v u^{\mathsf T},\qquad
D=(I_h\ \ 0),\qquad u=f_h,
\tag{2.1}
\]

and the sandwich identity

\[
N:=MCM^{\mathsf T}
=3\bigl((Mu)v^{\mathsf T}-v(Mu)^{\mathsf T}\bigr).
\tag{2.2}
\]

The image of \(Q\) is contained in the annihilator of \(u\).
Multiplying (2.1) on the left by \(u^{\mathsf T}\) and transposing
therefore gives the additional exact equation

\[
\boxed{CMu=-3(u^{\mathsf T}v)u.}
\tag{2.3}
\]

The vector \(v\) is the same one as in (2.2).

Because \(Mu\ne0\) and the left side of (2.2) belongs to
\(\Lambda^2\operatorname{im}M\), necessarily
\(v\in\operatorname{im}M\): its image in
\(\operatorname{im}M\otimes(F^*/\operatorname{im}M)\) is
\(3Mu\otimes\overline v\). Write \(v=Mw\). Then

\[
C-3u\wedge w\in R\wedge F.
\tag{2.4}
\]

Choose a basis \(r_1,\ldots,r_k\) of \(R\), and express

\[
C=3u\wedge w+\sum_{i=1}^k r_i\wedge z_i.
\tag{2.5}
\]

As \(Mr_i=0\), equation (2.3) becomes

\[
\boxed{M(u,z_i)=0\qquad(1\le i\le k).}
\tag{2.6}
\]

Conversely, (2.5)--(2.6), with \(v=Mw\), imply (2.2)--(2.3).
For dimension counts, the coefficient 3 can be absorbed into \(w\).
Different choices in the displayed decomposition do not change the
intrinsic equations.

## 3. Quotient rank and fixed-source codimensions

Let \(\overline C\) be the image on \(F/R\), and put

\[
D_0=R\cap S,\qquad d=\dim D_0,\qquad
j=\operatorname{rank}(\omega_C|_{D_0}).
\]

Then

\[
\operatorname{rank}\overline C=\dim S-2d+j.
\tag{3.1}
\]

Indeed, the inverse form identifies the image of covectors vanishing
on \(D_0\) with \(D_0^{\perp_{\omega_C}}\). Its image modulo
\(D_0\) has dimension \((\dim S-d)-(d-j)\).

For a fixed \(k\)-plane \(R\), forms with radical exactly \(R\)
are the nondegenerate open of

\[
\Lambda^2(F/R)^*,\qquad\dim=\binom{m-k}{2}.
\tag{3.2}
\]

If the radical family has dimension \(a\) and the endpoint equations
impose \(b\) independent linear conditions on this quotient form,
the fixed-\((C,u)\) locus has codimension at least

\[
\binom m2-\binom{m-k}{2}-a+b.
\tag{3.3}
\]

This parametrizes the same transverse skew matrix by its radical
and quotient form. It does not replace its radical by an independent
flag.

All quotient spaces below have dimension at least four. The stated
one or two zero-pairing conditions with a fixed nonzero vector allow
nondegenerate forms: pair that vector with an unused basis vector,
and complete the remaining vectors to symplectic pairs. Consequently
the fiber counts below are exact on the indicated open strata.

### 3.1. Odd m: radical one and bivector rank four

The rank-two quotient forces \(R\subset S\). Its support is
\(R^{\perp_{\omega_C}}/R\), so containment of the image of \(u\)
requires

\[
u\in S,\qquad R\subset u^{\perp_{\omega_C}},
\qquad R\ne\mathbb Cu.
\tag{3.4}
\]

The radical ranges over an open subset of a projective plane.
For a generator \(r\), the independent isotropic vectors \(u,r\)
extend to a Darboux basis, and

\[
C=u\wedge w+r\wedge z.
\tag{3.5}
\]

There is one independent condition \(M(u,z)=0\), because \(u,z\)
remain independent modulo \(R\). Formula (3.3) gives

\[
\boxed{\operatorname{codim}=m-2.}
\tag{3.6}
\]

The locus is empty if \(u\notin S\).

### 3.2. Even m: radical two and bivector rank six

Formula (3.1) forces \(R\subset S\), with \(R\) isotropic for
\(\omega_C\), and gives a rank-two quotient. The support contains
the image of \(u\) precisely when

\[
u\in R^{\perp_{\omega_C}}\subset S,\qquad u\notin R.
\tag{3.7}
\]

An isotropic two-plane in \(u^\perp\), disjoint from \(\mathbb Cu\),
projects to a Lagrangian plane in the symplectic four-space
\(u^\perp/\mathbb Cu\). The latter family has dimension three:
in graph coordinates its matrices are symmetric two-by-two matrices.
Lifting adds two parameters, so the radical family has dimension five.

Extend the Lagrangian space \(\langle u,R\rangle\) to a Darboux
basis:

\[
C=u\wedge w+r_1\wedge z_1+r_2\wedge z_2.
\tag{3.8}
\]

The two independent conditions are \(M(u,z_1)=M(u,z_2)=0\).
Thus

\[
\boxed{\operatorname{codim}=2m-6.}
\tag{3.9}
\]

This locus is empty if \(u\notin S\).

### 3.3. Even m: rank four with one-dimensional radical intersection

Suppose \(D_0=R\cap S\) is a line. The quotient has rank two.

If \(u\in S\), then \(D_0\subset u^{\perp_{\omega_C}}\) and
\(D_0\ne\mathbb Cu\). Choosing \(D_0\) takes two parameters.
Extending it to \(R\), with \(R\cap S=D_0\), adds \(m-2\):
these are lines in \(F/D_0\) outside \(S/D_0\). The radical
family has dimension \(m\). The expression
\(C=u\wedge w+d_0\wedge z\) leaves the one independent condition
\(M(u,z)=0\), so

\[
\boxed{u\in S:\quad\operatorname{codim}=m-2.}
\tag{3.10}
\]

If \(u\notin S\), quotient-support containment says

\[
R=\langle d_0,u-s\rangle,\qquad
[d_0]\in\mathbb P(S),\qquad
0\ne[s]\in d_0^{\perp_{\omega_C}}/\mathbb Cd_0.
\tag{3.11}
\]

Here \(s\) varies in a vector space of dimension two; its class is
nonzero exactly because \(u\notin R\). The radical family has
dimension \(3+2=5\). Write \(C=s\wedge w+d_0\wedge z\) and
substitute \(s=u-(u-s)\). The endpoint equations are

\[
M(u,w)=M(u,z)=0.
\tag{3.12}
\]

These are independent, since \(u,w,z\) are independent modulo
\(R\). Hence

\[
\boxed{u\notin S:\quad\operatorname{codim}=2m-6.}
\tag{3.13}
\]

### 3.4. Even m: radical two inside the rank-four support

Suppose \(R\subset S\) is nondegenerate for \(\omega_C\).
The quotient has rank two, so \(u\in S\), with \(u\notin R\).
Split

\[
S=R\oplus T,\qquad T=R^{\perp_{\omega_C}}.
\tag{3.14}
\]

The radical planes form an open subset of \(\operatorname{Gr}(2,S)\),
of dimension four. If \(u\notin T\), write \(u=r+t\) with
both components nonzero. Since \(M\) kills \(R\), the vector
\(CMu\) is a scalar multiple of \(t\). It can be a scalar multiple
of \(u\) only when it is zero. The resulting one condition is
\(M|_{\Lambda^2T}=0\), and the codimension is \(2m-6\).

If \(u\in T\), the radical planes have dimension two: they are
the nondegenerate two-planes in the three-space \(u^\perp\),
transverse to its radical \(\mathbb Cu\). The endpoint equation
is automatic, giving codimension \(2m-5\).

The remaining case \(R\subset S\) isotropic is exactly the
zero-sandwich stratum.

## 4. Uniform exclusion of the zero-sandwich stratum

If \(N=0\), then (2.2) and \(Mu\ne0\) give \(v\in\mathbb CMu\).
Consequently \(u^{\mathsf T}v=0\), and (2.3) becomes

\[
CMu=0\quad\Longleftrightarrow\quad M(u,S)=0.
\tag{4.1}
\]

By (1.2) and (3.1), this occurs only for even \(m\), rank-four
\(C\), and a Lagrangian radical two-plane \(R\subset S\).
The radical family has dimension three.

If \(u\in S\), necessarily \(u\notin R\). Equation (4.1)
imposes one scalar condition on the quotient form: the plane
\(S/R\), containing the image of \(u\), must be isotropic.
If \(u\notin S\), there are two independent conditions. Thus

\[
\boxed{
\begin{array}{c|c}
\text{endpoint position}&\text{fixed-}(C,u)\text{ codimension}\\\hline
u\in S&2m-5\\
u\notin S&2m-4.
\end{array}}
\tag{4.2}
\]

The [polarized support theorem](polarized-support.md) proves that
the projective rank-four polarized coefficient family has dimension
three; its endpoint-containing subfamily has dimension two. These
statements include \(h=5\).

The complete body coefficient-plane family has dimension three.
Allowing it and \([C]\), the bad-net codimensions are therefore
at least

\[
(2m-5)-2-3=2m-10,\qquad
(2m-4)-3-3=2m-10.
\tag{4.3}
\]

For \(q\ge11\), we have \(m\ge6\), so both are positive.

**Theorem 4.1.** For every odd \(q\ge11\), a nonempty open of
actual ternary nets has no response-seven, coefficient-rank-two
source with a nonzero depth-one \(b=2\) projection and
\(MCM^{\mathsf T}=0\).

The entire Lagrangian radical family was counted before imposing
the quotient-form conditions. No radical parameter is missing.

## 5. The uniform tail from the necessary equations alone

Sections 3--4 give the following complete bounds:

\[
\begin{array}{c|c|c|c}
m&\operatorname{rank}C&\text{endpoint position}
&\operatorname{codim}\text{ in }\Lambda^2F^*\\\hline
\text{odd}&4&u\in S&m-2\\
\text{even}&4&u\in S&m-2\\
\text{even}&4&u\notin S&2m-6\\
\text{even}&6&u\in S&2m-6.
\end{array}
\tag{5.1}
\]

All other endpoint positions are impossible. In the middle two
rows the bound includes every radical intersection, including
the zero-sandwich case.

The projective dimensions of the corresponding polarized source
families are

\[
2,\quad2,\quad3,\quad4.
\tag{5.2}
\]

For rank six this uses the endpoint-containing length-three
support scheme when \(h\ge7\). At \(h=5\), the polarized
Hankel matrix is three by three; its full-rank stratum still has
projective dimension four and support all of \(F\). No unique
cubic support scheme is asserted there.

Adding three for the body coefficient plane gives bad-net
codimension bounds

\[
\begin{array}{c|c|c}
m&\operatorname{rank}C\text{ and position}&\text{bound}\\\hline
\text{odd}&4&m-7\\
\text{even}&4,\ u\in S&m-7\\
\text{even}&4,\ u\notin S&2m-12\\
\text{even}&6&2m-13.
\end{array}
\tag{5.3}
\]

For odd \(m\ge9\) and even \(m\ge8\), all are positive.

**Theorem 5.1.** For every odd \(q\ge15\), a nonempty open of
actual ternary nets has no response-seven, coefficient-rank-two
raw source with a nonzero depth-one \(b=2\) projection.

This uses the polarized equation, the needed blocks of the last
two equations, and the endpoint equation (2.3). At \(q=11,13\),
the nonzero-sandwich strata need additional actual equations.

## 6. Why the count is an actual-net incidence

The body classification gives two normal coefficient planes acted
on by the same body \(\operatorname{SL}_2\), of dimension three.
For an upper bound, parametrize either orbit by this group; any
stabilizer overcount only increases the bound.

For each group element, apply its invertible linear change to the
three original net matrices. Fix the two binary members. Their
Pfaffian span, endpoint, polarized kernel and support strata are
then fixed actual objects. The third original skew matrix has an
arbitrary restriction \(M\) to that span. The displayed
codimensions are consequently literal fiber codimensions in the
original matrix parameter space. The remaining cross and
complementary skew blocks are free for this argument and remain
part of the original equations.

The support and radical conditions are algebraic. The finite rank
stratification gives constructible incidences. A strict dimension
bound makes the closure of each image a proper subset of net
parameter space. Remove those finitely many subsets and intersect
the inherited actual-net open. Irreducibility makes the resulting
open nonempty.

In particular, the polarized coefficient line is never fixed
globally or replaced by finitely many body directions. All three
dimensions of the coefficient-plane family have been included.

## 7. Scope and additional complete equations

Theorems 4.1 and 5.1 concern raw coefficient-rank-two sources at
response rank seven with the specified body projection. They do
not bound the complete eta coefficient-span image. The full
fourth and third exterior shadows, eta boundaries, incoming image,
primitive corrections and higher corrected terms remain part of
the first-wall problem.

Additional first- and second-equation conditions are proved in
[full-depth-one-system.md](full-depth-one-system.md). Their use in
the residual incidence must retain or explicitly eliminate the
freedom in \(v\), in \(B_{FF}\), and in the same complementary
skew block. None of those further conditions is implicit in the
numerical bounds above.

## 8. Closure at response seven for all odd q at least 11

The [complete-equation theorem](full-depth-one-system.md), Section 5,
adds \(h-1=m-2\) independent conditions in the complementary
skew block \(K\) whenever \(N\ne0\). This is after the binary
matrices, \(M,C\), and the cross block \(T\) have been fixed.
The first equation fixes \(v\) uniquely; the remaining ambiguity
in \(B_{FF}\) disappears in the specified output quotient. There
is consequently no parameter for either of them to subtract from
that fiber codimension.

Adding this free-block codimension to (5.3) gives

\[
\begin{array}{c|c|c}
m&\operatorname{rank}C\text{ and position}
&\text{bad-net codimension when }N\ne0\\\hline
\text{odd}&4&2m-9\\
\text{even}&4,\ u\in S&2m-9\\
\text{even}&4,\ u\notin S&3m-14\\
\text{even}&6&3m-15.
\end{array}
\tag{8.1}
\]

All are strictly positive for \(m\ge6\). The exceptional full-rank
Hankel coefficient family at \(h=5\) has dimension four, as
already accounted for in (5.2); it gives the positive lower bound
three in the last row. The \(N=0\) branch was excluded by
Theorem 4.1.

**Theorem 8.1.** For every odd \(q\ge11\), there is a nonempty
open of actual ternary nets on which no coefficient-rank-two raw
source of response rank seven has a nonzero depth-one \(b=2\)
projection.

This proves joint injectivity on the specified source stratum
using all five equations. It is not an assertion about an
independently chosen compound matrix or about generic eta cohomology.

## 9. Decomposable auxiliary coefficients without a response-rank hypothesis

The preceding argument used response rank seven to obtain
\(w(C)=5\) and hence exclude rank-two auxiliary bivectors.
The deterministic complete-equation theorem itself makes no
response-rank assumption. We now handle that omitted auxiliary
rank directly.

Fix one of the two normal body planes and suppose that \(C\)
is nonzero of alternating rank two. Write \(D_C=\operatorname{supp}C\);
the notation distinguishes this support plane from the matrix
\(D_0\) in the complete-system note. The polarized support theorem
with Hankel rank one proves that the projective family of such
\(C\) is one-dimensional. Exactly one of its members contains
the endpoint \(u\) in its support:

\[
[C_*]=[f_{h-1}\wedge f_h].
\tag{9.1}
\]

This also follows directly: if \(C=u\wedge w\), then
\(\mathcal P(E,Z)C=Eu\wedge Zw=0\), which forces
\(w\in\langle f_{h-1},f_h\rangle\).

Unlike (1.2), the uniform radical possibilities here retain
nondegenerate \(M\) when \(m\) is even. The complete list is
corank one for odd \(m\), and corank zero or two for even \(m\).

### 9.1. Nonzero sandwich

If \([C]\ne[C_*]\), then \(u\notin D_C\). The endpoint equation
\(CMu\in\mathbb Cu\), with its left side in \(D_C\), forces

\[
CMu=0,\qquad M(u,D_C)=0.
\tag{9.2}
\]

These are two independent linear conditions on the unrestricted
space \(\Lambda^2F^*\): \(u\) is independent from the two-plane
\(D_C\). We need not add a separate degeneracy codimension
for \(M\), since this lower bound holds on the full affine
space. The complementary skew block contributes another
\(m-2\) independent conditions when \(N\ne0\). Subtracting
one for \([C]\) and three for the body plane leaves

\[
2+(m-2)-1-3=m-4>0.
\tag{9.3}
\]

For \([C]=[C_*]\), ignore any conditions on \(M\). There is no
coefficient-family parameter to subtract. The complementary
skew block alone leaves

\[
(m-2)-3=m-5>0.
\tag{9.4}
\]

These bounds include the nondegenerate \(M\) stratum. Both
are positive for \(m\ge6\).

### 9.2. Zero sandwich

If \(N=0\), then \(M\) cannot be nondegenerate. Let
\(k=\dim R\), equal to one or two according to the parity.
The zero image of the decomposable bivector is equivalent to

\[
R\cap D_C\ne0.
\tag{9.5}
\]

As before, the endpoint equation requires \(M(u,D_C)=0\),
and \(u\notin R\).

For \(k=1\), the radical is a line in \(D_C\), a family
of dimension one. If \(u\in D_C\), the endpoint equation
is automatic on the quotient because both vectors project to
the same one-dimensional space. The fixed-\(C\) codimension
is \(m-2\). If \(u\notin D_C\), it imposes one independent
condition on the quotient form, giving codimension \(m-1\).

For \(k=2\), first suppose \(R\cap D_C\) is a line.
Choose that line and then extend it to \(R\), obtaining
dimension \(1+(m-2)=m-1\). If \(u\in D_C\), the endpoint
equation is again automatic and the codimension is \(m-2\).

If \(u\notin D_C\) and \(u\notin D_C+R\), the one
independent condition \(M(u,(D_C+R)/R)=0\) raises that bound
to \(m-1\). The exceptional case \(u\in D_C+R\) must
be counted separately: it forces

\[
R\subset D_C+\mathbb Cu,
\tag{9.6}
\]

so the radical family is an open subset of
\(\operatorname{Gr}(2,3)\), of dimension two. The endpoint
equation is then automatic, but the codimension is the larger

\[
\binom m2-\binom{m-2}{2}-2=2m-5\ge m-1.
\tag{9.7}
\]

Finally, if \(R=D_C\), necessarily \(u\notin D_C\), and
the codimension is \(2m-3\), also larger than \(m-1\).

We have therefore included every radical position and obtained

\[
\begin{array}{c|c|c}
\operatorname{rank}C=2,\ N=0
&\text{fixed-}C\text{ codimension in }\Lambda^2F^*
&\text{projective coefficient dimension}\\\hline
u\in D_C&m-2&0\\
u\notin D_C&m-1&1.
\end{array}
\tag{9.8}
\]

In either row, subtracting the coefficient dimension and three
body-plane parameters leaves \(m-5>0\).

**Proposition 9.1.** For every odd \(q\ge11\), a nonempty open
of actual ternary nets admits no solution of either complete
rank-two depth-one normal-form system whose distinguished
auxiliary coefficient \(C\) is decomposable.

This proposition does not use \(c(K)=7\), nor the identity
\(w(C)=1+\rho(\beta)\).

## 10. The full rank-two depth-one five-shadow exclusion

Suppose a rank-two raw source has a depth-one \(b=2\) coefficient
plane with joint quadratic shadow five. The inherited rank-one
raw exclusion makes every nonzero such projection have coefficient
rank two. The inherited positive-label rank-three-member exclusion
removes the body point \(\alpha\) from that plane. The complete
body classification therefore puts it in one of the two normal
forms used throughout this note. These steps do not require
response rank seven.

For a source in either normal form, the sandwich identity and
the uniform radical bound imply

\[
\operatorname{rank}C\le 2+2\dim R.
\tag{10.1}
\]

If \(M\) is nondegenerate, the sandwich identity makes \(C\)
decomposable, which Proposition 9.1 excludes. If its corank is
one or two, the only remaining alternating ranks are four and
six. All fixed-source counts in Sections 3--8 apply to those
ranks without requiring a response-rank equality: their proofs
use the rank, the polarized kernel, the complete equations and
the uniform radical open. The role of response seven in the
earlier argument was solely to remove the decomposable option
and guarantee the five-shadow normal form. Those two issues
have now been addressed directly.

**Theorem 10.1.** For every odd \(q\ge11\), on a nonempty open
of actual ternary nets, there is no nonzero coefficient-rank-two
raw source whose nonzero depth-one \(b=2\) projection has
joint quadratic shadow five.

Equivalently, every rank-two raw coefficient plane in that
one multiplicity module has joint quadratic shadow at least
six. This is a statement about the actual raw kernel on the
specified module, not about all body planes: the body
five-shadow planes themselves still form
\(\mathbb P^1\times\mathbb P^2\).

Theorem 8.1 is the response-seven consequence, because its
rank-two projected target is forced to have dimension five.
The stronger theorem also removes the five-shadow subcase at
lower response ranks. It does not remove depth-one planes with
larger shadow, higher depth, other second labels, scalar
channels, or tensors of coefficient rank at least three.
In particular, the full three-space \(G_L\), whose body shadow
is five, still requires its own actual coefficient-rank-three
analysis.

The bounds also quantify the remaining exceptional net locus.
On the inherited actual-net open, the locus admitting a solution
of either rank-two normal-form system has codimension at least

\[
\boxed{m-5=\frac{q-9}{2}.}
\tag{10.2}
\]

Indeed the decomposable cases (9.3)--(9.4) and (9.8) have
minimum \(m-5\); the rank-four zero-sandwich bound is
\(2m-10\), and every bound in (8.1) is at least
\(m-5\) for \(m\ge6\). This is a uniform lower bound
for the codimension, not an assertion that any of the remaining
exceptional loci is nonempty or has the predicted exact dimension.



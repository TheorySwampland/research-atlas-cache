# Binary-line rigidity of every actual four-response member

Date: 2026-10-29. Status: the uniform actual-net open, response-space
contraction theorem, and line-rigidity theorem below are proved. The
application removes a specified rank-three positive-label coefficient
branch without an auxiliary wedge hypothesis. It does not prove the
complete second compound or generic RC.

## 1. Statement and actual notation

Let \(q=2h+1\), let \(\dim U=q\), and let

\[
\Omega(t)=t_0\Omega_0+t_1\Omega_1+t_2\Omega_2
\]

be an actual alternating net. Work on the inherited nonempty open
where every projective coefficient value has rank \(2h\). Its kernel
line is \(\mathbb CP(t)\). For a coefficient line
\(\ell\subset\mathbb P^2\), put

\[
F_\ell=\operatorname{span}\{P(t):t\in\ell\}\subset U.
\tag{1.1}
\]

For a Pfaffian point \(u=P(p)\), define its actual first-order image

\[
H_u=\operatorname{span}\{\Omega_0u,\Omega_1u,\Omega_2u\}
\subset U^*.
\tag{1.2}
\]

For \(B\in\Lambda^2U\), distinguish the two flattenings of its
actual response tensor:

\[
M_B(t)=\Lambda^2\Omega(t)B,
\qquad R_B=\operatorname{im}C_B\subset\Lambda^2U^*,
\qquad W_B\subset S_2.
\tag{1.3}
\]

Thus \(R_B\) is the coefficient-vector span, \(W_B\) is the scalar
coordinate span, and \(\dim R_B=\dim W_B=w(B)\). They are not
identified with one another.

**Theorem 1.1 (actual line rigidity).** For every odd \(q\ge11\),
one nonempty open of actual nets has the following property,
simultaneously for every choice below. Let \(w(B)=4\), and let
\(\Gamma\) be its length-two Pfaffian secant or tangent scheme.
If a coefficient line \(\ell\) contains the set-theoretic support
of \(\Gamma\), then

\[
\boxed{
M_A|_\ell\in R_B\otimes H^0(\ell,\mathcal O_\ell(2))
\quad\Longrightarrow\quad A\in\mathbb CB.}
\tag{1.4}
\]

There is no assumption \(A\wedge B=0\), and for a tangent scheme
its tangent direction need not belong to \(\ell\).

The classification of all four-response members is the preceding
[actual-net theorem](../../20261029-pfaffian-middle-four/work/actual-four-response.md).
If \(B\) is already known to be such a secant or tangent member
with \(w(B)=4\), the new argument itself only needs odd \(q\ge9\).

## 2. The full Pfaffian curve on every coefficient line

We first record two deterministic consequences of the inherited
[binary bundle theorem](../../20261028-pfaffian-pencil-closure/work/binary-compound-gap.md).
They hold on every line of any constant-corank-one net.

Restrict to \(\ell\simeq\mathbb P^1\). The exact kernel and quotient
of the actual alternating pencil are

\[
0\longrightarrow\mathcal O(-h)
\xrightarrow{P}U\otimes\mathcal O
\longrightarrow Q\longrightarrow0,
\qquad Q\simeq\mathcal O(1)^h\oplus\mathcal O^h.
\tag{2.1}
\]

Dualizing and taking sections gives a surjection

\[
U^*\longrightarrow H^0(\ell,\mathcal O(h)),
\tag{2.2}
\]

because \(H^1(Q^*)=0\). Therefore the restricted Pfaffian system
is the complete degree-\(h\) system. In particular

\[
\boxed{\dim F_\ell=h+1,\qquad
P|_\ell\text{ is a rational normal curve in }\mathbb P(F_\ell).}
\tag{2.3}
\]

Let \(X,Z\) span the two matrices on this line. For two distinct
coefficient points \(s,t\in\ell\), both

\[
\Omega(s)(P(s),P(t))=0,
\qquad \Omega(t)(P(s),P(t))=0.
\]

The two coefficient vectors are independent. Hence
\(X(P(s),P(t))=Z(P(s),P(t))=0\). Bilinearity and (2.3) now give

\[
\boxed{X|_{\Lambda^2F_\ell}=Z|_{\Lambda^2F_\ell}=0.}
\tag{2.4}
\]

This uses the same binary pencil throughout; no additional matrix
entries or independent Pfaffian system are introduced.

The space \(H_{P(p)}\) has dimension exactly two. It has dimension
at most two because \(\Omega(p)P(p)=0\). A smaller dimension would
give a second independent coefficient direction killing \(P(p)\);
the Pfaffian map would then be constant on a coefficient line,
contradicting (2.3).

## 3. A uniform point-line nonvanishing theorem

**Proposition 3.1.** For every odd \(q\ge9\), on a nonempty open
of actual nets,

\[
\boxed{
H_{P(p)}\not\subset F_\ell^\perp
\quad\text{for every coefficient flag }p\in\ell.}
\tag{3.1}
\]

Equivalently, the Pfaffian curve on \(\ell\) is not annihilated
by the entire first-order image of any of its own points.

**Proof.** The space of flags \(p\in\ell\subset\mathbb P^2\) has
dimension three. Fix such a flag and choose coefficient coordinates
so that the line is spanned by \(X,Z\), with \(Y\) transverse to it.
Keep \(X,Z\) fixed in their constant-corank-one open. Then
\(F=F_\ell\) and \(u=P(p)\in F\) are fixed. By (2.4), the failure
of (3.1) is exactly

\[
Y(u,F)=0.
\tag{3.2}
\]

Restriction of an arbitrary alternating form on \(U\) to \(F\) is
surjective onto \(\Lambda^2F^*\). Evaluation at \(u\ne0\) has
image \(\operatorname{ann}_{F^*}(u)\), of dimension \(h\).
Consequently (3.2) imposes exactly \(h\) independent linear
conditions on the original transverse matrix \(Y\).

Writing \(G=(\Lambda^2U^*)^3\) for net space, the full bad incidence
over these flags therefore has dimension at most

\[
\dim G+3-h.
\tag{3.3}
\]

This argument is valid on finite coefficient-coordinate charts;
changing the transverse matrix by a binary combination does not
change (3.2), by (2.4). The subspace \(F_\ell\) is algebraic in the
net and the line: it is the image of the degree-\(h\) coefficient
map, whose rank is the constant \(h+1\) by (2.2). Thus the bad
incidence is closed over the inherited constant-rank net open.
The flag variety is projective, so its image is closed in that open.

For \(h\ge4\), (3.3) is strictly smaller than net space. Removing
the image gives the required nonempty open, with bad-net codimension
at least \(h-3\). The count includes the point and the line, both
of which may depend on the net and on a future body coefficient.
\(\square\)

In particular, for any fixed flag \(p\in\ell\), the function
\(t\mapsto P(t)|_{H_{P(p)}}\) is nonzero on a nonempty open of
\(\ell\). For finitely many support points one intersects these
nonempty opens. This is the only generic property added to the
inherited four-response classification.

## 4. Exact contraction of the actual response four-space

For \(u\in U\), denote contraction on \(\Lambda^2U^*\) by
\(\iota_u\). The next two calculations involve the complete
response space \(R_B\), not merely responses obtained on one line.

### 4.1 A reduced Pfaffian secant

Let \(B=u\wedge v\), where \(u=P(p_0)\) and \(v=P(p_1)\),
\(p_0\ne p_1\). Put \(H_0=H_u\), \(H_1=H_v\). Both have
dimension two. Since \(R_B\subset\Lambda^2(H_0+H_1)\) has
dimension four, their sum cannot have dimension at most three.
Thus \(H_0\cap H_1=0\), and

\[
\boxed{R_B=H_0\wedge H_1\simeq H_0\otimes H_1.}
\tag{4.1}
\]

For any \(r\in U\) with nonzero evaluations on both \(H_i\),
the two components of contraction in the direct sum
\(H_0\oplus H_1\) vanish independently. Therefore

\[
\boxed{
\ker(\iota_r|_{R_B})
=\ker(r|_{H_0})\wedge\ker(r|_{H_1}),
\qquad \dim\ker(\iota_r|_{R_B})=1.}
\tag{4.2}
\]

This does not impose a nonzero scalar pairing
\(\Omega_i(u,v)\). The zero-pairing secant is included.

### 4.2 A Pfaffian tangent

Let \(B=u\wedge v\) be a tangent bivector at \(u=P(p)\).
Choose coefficient coordinates with \(p=[0:0:1]\), and scale its
tangent lift so that

\[
\Omega u=xf+yg,
\qquad \Omega v=zf+xa+yb.
\tag{4.3}
\]

The four coefficient vectors of the actual compound are

\[
g\wedge f,\quad f\wedge a,\quad
f\wedge b+g\wedge a,\quad g\wedge b.
\tag{4.4}
\]

They span \(R_B\), and are independent because \(w(B)=4\).
Consequently \(f,g,a,b\) are independent: otherwise the response
space would belong to the second exterior power of a space of
dimension at most three. Also \(H_u=\langle f,g\rangle\).

Take \(r\in U\), and write its four evaluations as
\(F=f(r),G=g(r),A=a(r),D=b(r)\). An arbitrary vector of the same
space, replacing the first generator by \(f\wedge g\), is

\[
Q=u_0 f\wedge g+u_1 f\wedge a
+u_2(f\wedge b+g\wedge a)+u_3g\wedge b.
\]

Its contraction has coefficients

\[
\begin{array}{c|c}
f&-u_0G-u_1A-u_2D\\
g&u_0F-u_2A-u_3D\\
a&u_1F+u_2G\\
b&u_2F+u_3G.
\end{array}
\tag{4.5}
\]

If \((F,G)\ne(0,0)\), the last two equations have rank two in
\((u_1,u_2,u_3)\). Their solutions form one line. Once they
vanish, the first two equations satisfy their necessary relation
\(FQ_f+GQ_g=0\); the nonzero coefficient vector \((-G,F)\) of
\(u_0\) solves them uniquely. Hence

\[
\boxed{
r|_{H_u}\ne0\quad\Longrightarrow\quad
\dim\ker(\iota_r|_{R_B})=1.}
\tag{4.6}
\]

The coordinate choice in (4.3) follows the tangent direction of
\(\Gamma\), and need not follow the coefficient line \(\ell\)
used later. Thus (4.6) retains tangent directions transverse to
that line.

## 5. Proof of line rigidity

Intersect the point-line open of Proposition 3.1 with the preceding
four-response classification open. Let \(\ell\) contain the support
of \(\Gamma\). By Proposition 3.1 and Section 4, for a general
\(t\in\ell\),

\[
\dim\ker(\iota_{P(t)}|_{R_B})=1.
\tag{5.1}
\]

The vector \(M_B(t)\) belongs to this kernel because
\(\Omega(t)P(t)=0\). It is nonzero at a general point: its
projective zero scheme is precisely \(\Gamma\), by the actual
four-response theorem. Thus the line in (5.1) is
\(\mathbb CM_B(t)\).

If (1.4)'s premise holds, \(M_A(t)\) also belongs to (5.1).
There is consequently a rational function \(\lambda\in\mathbb C(\ell)\)
such that

\[
\Lambda^2\Omega(t)\bigl(A-\lambda(t)B\bigr)=0.
\tag{5.2}
\]

The literal kernel of the exterior square of a corank-one linear
map is its kernel line wedged with its domain. Equation (5.2) is
therefore exactly

\[
A-\lambda(t)B\in P(t)\wedge U.
\tag{5.3}
\]

Suppose \(A,B\) are independent. If \(\lambda\) is constant,
the fixed nonzero bivector in (5.3) has a two-dimensional support
containing \(P(t)\) for general \(t\). This contradicts
\(\dim F_\ell=h+1\ge4\).

If \(\lambda\) is nonconstant, the decomposability equation

\[
\bigl(A-\lambda(t)B\bigr)\wedge
\bigl(A-\lambda(t)B\bigr)=0
\]

holds at infinitely many values of \(\lambda\). Its polynomial
coefficients give \(A\wedge A=A\wedge B=0\), since
\(B\wedge B=0\). Thus every member of the pencil is decomposable.
The two independent supporting planes of \(A\) and \(B\) meet in
a line and span a fixed three-space \(R\subset U\).
Every nonzero member \(A-\lambda(t)B\) has support in \(R\).
Equation (5.3) forces \(P(t)\in R\) for general \(t\), again
contradicting (2.3).

Both alternatives are impossible, so \(A\in\mathbb CB\).
This proves Theorem 1.1. The wedge equation appeared only as a
consequence inside an impossible alternative; it was never assumed.

## 6. The exact raw-source application

Let an actual rank-two source be

\[
a=A\otimes\alpha+B\otimes\beta,
\qquad M_A\alpha+M_B\beta=0.
\tag{6.1}
\]

Suppose \(w(B)=4\) and a nonzero body coefficient satisfies

\[
\operatorname{Ann}_2(\alpha)=L S_1.
\tag{6.2}
\]

Project the complete raw equation to
\(\Lambda^2U^*/R_B\). Every scalar coordinate of the resulting
quadratic polynomial \(\overline M_A\) belongs to (6.2).
Consequently

\[
\boxed{M_A|_{\{L=0\}}\text{ takes its values in }R_B.}
\tag{6.3}
\]

If the length-two scheme of \(B\) has support on \(L=0\),
Theorem 1.1 makes \(A,B\) dependent, a contradiction. Therefore

\[
\boxed{
\text{No rank-two raw source satisfies (6.2), }w(B)=4,
\text{ and }\operatorname{Supp}\Gamma\subset\{L=0\}.}
\tag{6.4}
\]

This is valid for every odd \(q\ge11\), includes both scalar
pairings for reduced secants, and includes every tangent direction.
It uses the entire response span of the same actual matrix, rather
than an independent four-space.

The new [middle divisibility theorem](middle-divisibility.md) proves
the required support condition whenever a nonzero \(b=2\) middle
projection of \(L\beta\) is killed by the actual four-response
ideal. Specifically it proves \(L^2\in I_{\Gamma,2}\), which is
equivalent to the stated support condition for a length-two scheme.
It also identifies the genuine transverse tangent lifts; (6.4)
excludes their actual raw-source realization in this branch without
discarding them as body vectors.

For a rank-three coefficient entirely in positive second labels,
the inherited coefficient theorem supplies its unique singular
\(L\), with \(L\alpha=0\) and (6.2). The raw equation multiplied
by \(L\) gives \(W_B(L\beta)=0\). Positive labels \(b\ge4\)
have zero middle annihilator for this length-two ideal, by the
preceding full module theorem. If all positive-label middle
projections vanish, the corresponding projected raw source has
a common annihilator and is removed by the inherited full binary
window injection. Otherwise a \(b=2\) projection invokes the
middle divisibility theorem and then (6.4).

This explains the new closure of the positive-label rank-three
coefficient branch. The integration note is responsible for checking
the full source decomposition and the scope of any scalar component.
No scalar rank-three coefficient is assigned (6.2) without its own
proof, and no full eta-boundary equation is projected to body types.

## 7. What this does and does not establish

The prior response-seven identity says that a coefficient of
quadratic rank three has a complementary actual member with exactly
four responses. Theorem 1.1 and (6.4) remove the previously open
\(A\wedge B\ne0\) branch whenever that coefficient has the stated
positive-label singular-annihilator form. A common wedge condition
is unnecessary for this new argument.

The theorem does not claim that \(c(K)\le7\) alone forces
\(A\wedge B=0\). Its premise is the stronger, actual line
restriction (6.3), obtained from the body coefficient's complete
annihilator. General quadratic-rank-five coefficient planes,
scalar branches, lower response strata, higher coefficient ranks,
and full eta coefficient-span incidence still require separate
arguments.

All three original alternating matrices remain correlated. The
incidence in Proposition 3.1 counts their genuine free transverse
skew entries after fixing the actual binary pencil. The proof
uses no finite physical-parameter rank tests and asserts no
first-wall, larger-dimension induction, complete RC theorem, or
generic counterexample.

# Integration: the whole four-shadow source is absent

Date: 2026-10-29. Status: proved from the three new companion proofs
and the stated inherited actual-net inputs. The second compound on
full eta cohomology, the first-wall kernel equality, and generic RC
remain open.

## 1. The literal source and the common open

Put

\[
q=2h+1,\qquad r=h+1,\qquad
\dim U=q,\qquad Z=E_{2r}\otimes H_2,\qquad
W=Z\oplus\mathbb C\zeta.
\]

The three body forms act through \(S=\mathbb C[x,y,z]\). On the
inherited spectator open the entire remaining raw second-compound
source is

\[
X_\Omega=
\ker\!\left[
\Lambda^2\Omega:\Lambda^2U\otimes\Lambda^{2r-2}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{2r+2}Z
\right].
\tag{1.1}
\]

For a nonzero tensor \(a\in X_\Omega\), let \(\mathcal S_a\) be its
full body coefficient space and put \(T_a=S_2\mathcal S_a\). These
are the actual spaces of the tensor, with all symplectic
multiplicities and mixtures included.

For each fixed odd \(q\ge9\), retain the finite intersection of the
already established actual-net opens giving:

- no coefficient-rank-one raw source;
- the summed positive-ideal condition on every coefficient;
- the complete bare and first-interior scalar compound injections;
- injection on a full common body annihilator, at every coefficient
  rank;
- the complete spectator reduction and the response floor
  \(w(A)\ge4\) for every nonzero auxiliary bivector.

The scalar plane theorem for depths at least three and the
higher-second-label four-shadow theorem are the preceding
[scalar](../../20261028-pfaffian-four-shadow/work/scalar-four-shadow.md)
and
[null-window/higher-label](../../20261028-pfaffian-four-shadow/work/quadratic-shadow-four.md)
proofs. The newly completed second-label-two plane theorem is
[four-shadow-pencils.md](four-shadow-pencils.md).

All these opens are in the same irreducible space of three original
alternating matrices. Their finite intersection is nonempty; no
independent compound parameters are introduced.

## 2. New all-coefficient-rank shadow floor

**Theorem 2.1.** For every odd \(q\ge9\), on the common actual-net
open, every nonzero raw second-compound source satisfies

\[
\boxed{\dim(S_2\mathcal S_a)\ge5.}
\tag{2.1}
\]

This excludes the entire joint-shadow-at-most-four source at
**every** coefficient rank, not just coefficient rank two.

**Proof.** Suppose \(\dim T_a\le4\). The inherited all-rank
higher-label theorem removes the projection of \(a\) to every
channel with second label \(b\ge4\). Its proof retains the complete
null-annihilator window and every symplectic multiplicity.

Now take a projection to one remaining body module \(M_{a,b}\),
followed by an arbitrary linear functional on its symplectic factor.
Because the body action preserves these factors, the projected
tensor is still a literal raw source for the same matrix
\(\Omega\). Its coefficient space has quadratic target of
dimension at most four.

A nonzero projection cannot have coefficient rank one. Such a
tensor can be embedded back into the full body with any fixed
nonzero vector of that symplectic type, contradicting the inherited
actual rank-one raw-source theorem.

For scalar label \(b=0\), the depth-one and depth-two projections
are already zero by the complete bare and first-interior compound
theorems. At depth \(s\ge3\), a nonzero projection therefore has
coefficient rank at least two. Choose a two-plane in its coefficient
space. The scalar-plane theorem gives quadratic target dimension at
least five, a contradiction.

For label \(b=2\), the summed positive-ideal condition leaves only
depths \(s\ge1\). Again a nonzero projection has coefficient rank
at least two. The new full second-label-two plane theorem gives
quadratic target dimension at least five, another contradiction.

Every nonzero body projection has been excluded. Linear
functionals separate each finite-dimensional symplectic factor,
so the original tensor is zero. This proves (2.1). \(\square\)

The proof is an exclusion of actual projected sources. It does
not claim that arbitrary body coefficient spaces have the same
floor after deleting their low scalar types, and it never deletes
an eta boundary by projecting to body types.

## 3. The exact new response-seven interface

For a coefficient-rank-two raw source write

\[
a=A\otimes\alpha+B\otimes\beta,\qquad
K=\langle A,B\rangle,\qquad
\mathcal S=\langle\alpha,\beta\rangle.
\]

Retain the actual response map and the transpose of actual body
multiplication:

\[
C_K:K\otimes S_2^*\longrightarrow\Lambda^2U^*,
\qquad c(K)=\operatorname{rank}C_K,\qquad
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\tag{3.1}
\]

The same source tensor identifies \(K^*\) with \(\mathcal S\);
that identification is not replaced by an independent choice.
Since the domain of \(C_K\) has dimension twelve, (2.1) gives

\[
c(K)\le7.
\tag{3.2}
\]

The numerical response bound was already known after response-eight
closure. The new content is that its four-shadow branch is gone.
At response seven the remaining interface is now exactly

\[
\boxed{c(K)=7\quad\Longrightarrow\quad
\dim T_a=5,\qquad D_a=\ker C_K.}
\tag{3.3}
\]

This gives more than a dimension comparison. If
\(\rho(\alpha)=\dim(S_2\alpha)\), then projection of \(D_a\) to
the \(A\) coordinate has rank \(\rho(\alpha)\). Equality in
(3.3) identifies its projection kernel with
\(B\otimes\ker C_B\). Therefore

\[
\boxed{w(B)=1+\rho(\alpha),\qquad
w(A)=1+\rho(\beta).}
\tag{3.4}
\]

Every nonzero coefficient in this plane has quadratic rank three,
four, or five. Equation (3.4) applies after any change of source
basis and refers to the corresponding actual complementary
auxiliary member. In particular, a rank-three coefficient forces
a four-response complementary bivector, a rank-four coefficient
forces five responses, and a rank-five coefficient forces six.

For \(c(K)\le6\), (3.1) remains only an inclusion. The equality
(3.3) and the exact formulas (3.4) cannot be transferred to that
larger-kernel case.

## 4. A stronger actual restriction on every second-label-two projection

The final proposition of
[four-shadow-pencils.md](four-shadow-pencils.md) proves a useful
additional source exclusion without a joint-shadow hypothesis.
For odd \(q\ge9\), no coefficient-rank-two raw source in a single
complete \(b=2\) module can have every nonzero coefficient of
individual quadratic rank at most four.

Here is its exact application to mixed sources. Suppose a
coefficient-rank-two source has a nonzero projection to one
depth \(s\ge1\) and one symplectic functional. The projected
coefficient rank is two, because rank one is already excluded.
The proposition gives

\[
\boxed{
\text{the general coefficient of every such nonzero projection
has quadratic rank at least five.}}
\tag{4.1}
\]

The algebraic reason is concrete. All-rank-three planes have one
common null form and are excluded by the full binary-window
injection. A line generically in the non-null rank-four coefficient
surface cannot exist because that surface pulls the projective
hyperplane bundle back to \(\mathcal O_{\mathbb P^2}(s+1)\).
A line generically in the null rank-four surface must be

\[
\alpha_s=x^s e^2,\qquad
\gamma_s=2s x^{s-1}y e^2+3x^s ef.
\tag{4.2}
\]

Its five independent quadratic outputs include \(z^2\alpha_s\)
and \(z^2\gamma_s\). In the projected raw equation those two
outputs impose separately

\[
(\Lambda^2\Omega_z)A=(\Lambda^2\Omega_z)B=0.
\tag{4.3}
\]

Constant corank one puts both \(A,B\) in \(P(z)\wedge U\).
The entire auxiliary pencil is then Grassmann and is excluded
by the saved full Grassmann-pencil theorem. This retains the
same net and the full five-output equation.

In the response-seven stratum, if any such projection is nonzero,
its general coefficient has rank exactly five, since the total
joint target has dimension five. Hence the general full coefficient
also has rank five, and the general auxiliary member has six
responses by (3.4). This assertion is conditional on a nonzero
second-label-two projection; it is not a classification of the
other body types in the five-shadow stratum.

## 5. The actual four-response locus is now completely identified

The independent actual-net proof
[actual-four-response.md](actual-four-response.md) gives, for
every odd \(q\ge11\), on another common nonempty open,

\[
\boxed{
w(B)=4
\iff B\text{ is a Pfaffian secant or tangent bivector},
\qquad W_B=I_{\Gamma,2},\quad\operatorname{length}\Gamma=2.}
\tag{5.1}
\]

The scheme \(\Gamma\) is respectively two distinct coefficient
points or one double point with its tangent direction retained.
This is not an assumed decomposability of low-response bivectors.

The proof first classifies every quadratic relation pencil
without a square, including repeated discriminant roots and the
constant-rank-two pencil. Each type forces either an even-dimensional
\(k\to k+1\) compression or, in the maximal auxiliary rank, an
actual \(3\to4\) compression. The former has uniform bad-net
codimension at least three for odd \(q\ge11\); the latter
contradicts the inherited actual-net theorem. The maximal-rank
argument uses the actual Pfaffian evaluations on all four
length-three scheme types, including both punctual schemes.

A square relation then makes \(B\) decomposable with a Pfaffian
point in its support. A literal two-column minor computation
excludes a single transverse point and proves the secant/tangent
classification and the precise ideal in (5.1).

Thus any response-seven source having a rank-three coefficient
has a complementary member of exactly the form (5.1), by (3.4).
If its other member additionally satisfies \(A\wedge B=0\), the
preceding tangent/secant theorems already exclude the source.
The extra wedge equation is not a consequence of (3.3) or
(5.1) established here; \(A\wedge B\ne0\) remains a real branch.

The auxiliary four-response locus is parametrized by length-two
coefficient schemes. Its small parameter dimension is not, by
itself, a bound on the actual coefficient-span image in eta
incidence. All body fibers still have to be included.

## 6. What the middle obstruction becomes for an actual four-response member

The new
[middle-four-annihilator.md](middle-four-annihilator.md) classifies
all four-dimensional quadratic relation spaces on the \(b=2\)
middle module, rather than replacing them by generic four-spaces.
Combining it with (5.1) removes its base-point-free and
one-reduced-point cases from the actual four-response problem.

For \(M_{a,2}\) of depth \(s\ge1\), put \(n=s+1\). Let
\(p_0,p_1\) be the binary quadratics corresponding to the two
coefficient directions defining \(\Gamma\).

- For a reduced secant, the middle annihilator is zero at every
  \(s\ge2\). At \(s=1\) it is one dimensional exactly when the
  two distinct quadratics \(p_0,p_1\) share a linear factor;
  otherwise it is zero.
- For a tangent scheme, write
  \(\Gamma=(p_0+\epsilon p_1)\), \(\epsilon^2=0\).
  At every \(s\ge1\) the middle annihilator is exactly
  \[
  \{(g_0,g_1)\in(\operatorname{Sym}^2H^*)^2:
  p_0g_0+p_1g_1=0\}.
  \tag{6.1}
  \]
  Its dimension is \(1+\deg\gcd(p_0,p_1)\), hence one or two.
  The tangent direction is essential in this formula.

These are multiplicity dimensions; the full symplectic factor
is retained.

There is also a useful consequence for higher positive second
labels.

**Proposition 6.1.** If \(W=I_{\Gamma,2}\) for any length-two
scheme \(\Gamma\subset\mathbb P^2\), then

\[
\boxed{
\operatorname{Ann}_{(M_{a,2c})_{s+c}}(W)=0
\qquad(c\ge2).}
\tag{6.2}
\]

**Proof.** Put \(R=S/(W)\). Since a length-two plane scheme has
one linear equation and one quadratic equation on its supporting
line, \(R_j=H^0(\Gamma,\mathcal O_\Gamma(j))\) for \(j\ge2\);
the natural restriction map is already surjective for \(j\ge1\).
In degree \(n=s+c\ge2\), the complete actual body presentation
after quotienting by \(W\) reads

\[
R_{c-1}\otimes\operatorname{Sym}^{2s+2c+2}H
\longrightarrow
R_{s+c}\otimes\operatorname{Sym}^{2c}H
\longrightarrow(M_{a,2c}/WM_{a,2c})_{s+c}
\longrightarrow0.
\tag{6.3}
\]

Sheafify the complete relation map, which is onto since the body
module has finite length. Restrict it to the entire finite scheme
\(\Gamma\). Taking sections is exact. Both coefficient restrictions
in (6.3) are onto, and the target restriction is an isomorphism;
the first degree is \(c-1\ge1\). Thus the map in (6.3) is onto
and its cokernel is zero. Actual graded duality, whose complementary
degrees sum to \(2s+2c\), identifies the dual cokernel with the
annihilator in the same middle degree. This proves (6.2),
including every nonreduced tangent scheme. \(\square\)

In a positive-second-label residual equation \(L\alpha=0\) and
\(W_B(L\beta)=0\), (6.2) makes every \(b\ge4\) projection of
both coefficients lie in the same \(L\)-annihilator. The full
common-annihilator injection then removes the corresponding
projected raw source. Only the \(b=2\) middle exceptions just
listed can remain in that positive-label branch. No such
statement is asserted for scalar body coefficients.

The base-point-free examples in the middle note remain valuable:
they prove that a body-only four-space vanishing argument would
have been false, even when the source is \(L\beta\). The actual
response classification, not their omission, is what now removes
them from generic actual nets.

## 7. Eta incidence and the complete first-wall differential are still retained

The all-rank shadow floor (2.1) concerns multiplication by the
three body forms. It is not the fourth exterior shadow needed
for eta incidence. That rank is still exactly

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z),
\tag{7.1}
\]

with the second summand carrying the spectator \(\zeta\).
The actual constructible coefficient-span image
\(\Sigma_{t,R}(\Omega)\) still has to satisfy
\(\dim\Sigma_{t,R}(\Omega)<R\) on every remaining stratum.
No dimension bound for all five-shadow, lower-response, or
higher-coefficient-rank strata is supplied by (2.1).

The inherited \(k=1\) injection holds for odd \(q\ge7\) in
body degrees at most \(q\), with its actual incoming eta image.
For odd \(q\ge9\), the full cubic-primitive theorem reduces a
second-compound image equal to an eta boundary to the raw
intersection (1.1) with the full eta-cycle condition. Full eta
does not preserve the body decomposition used above.

The saved
[corrected differential bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
retains the entire incoming image, primitive corrections, actual
lower-compound target images, and every higher Gaussian term.
Full simultaneous injections of all required compounds would
imply the first wall by scalar dilation. The new theorems are
not those full injections. A single compound, even if completed,
would leave the exact higher Schur residual.

The present continuation therefore proves a uniform improvement
inside the actual route, with a precise smaller response-seven
boundary. It proves no first-wall kernel equality, larger-\(N\)
induction, complete generic RC statement, or generic counterexample.

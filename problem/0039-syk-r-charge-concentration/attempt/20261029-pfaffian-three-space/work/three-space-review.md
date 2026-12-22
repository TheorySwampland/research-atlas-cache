# Independent review of the complete three-space witnesses

Date: 2026-10-29. Status: the two witnesses were independently checked
by a researcher who did not write either primary proof. No finite
physical-parameter rank sample was used.

This review checks [the equivariant witness](depth-one-representation.md)
by a different coefficient calculation, and also checks the independent
[binary degeneration](binary-degeneration.md). The simultaneous theorem
comes from the equivariant witness and its projective incidence argument;
the fixed-space degeneration alone does not exchange quantifiers.

## 1. The actual alternating net and the highest-vector reduction

For this review write \(N=2h\), and use the monomial basis
\(v_i=u^{N-i}v^i\), \(0\le i\le N\), of the auxiliary
\(U=\operatorname{Sym}^{N}\mathbb C^2\). Thus

\[
Ev_i=i v_{i-1},\qquad Fv_i=(N-i)v_{i+1},\qquad
Hv_i=(N-2i)v_i.
\tag{1.1}
\]

The invariant form can be normalized explicitly as

\[
\langle v_i,v_j\rangle=0\quad(i+j\ne N),\qquad
\langle v_i,v_{N-i}\rangle=\frac{(-1)^i}{\binom Ni}.
\tag{1.2}
\]

Since \(N\) is even it is symmetric and nondegenerate. The
formulas (1.1)--(1.2) verify skew-adjointness of \(E,F,H\).
Consequently \(\Omega=xF-yH-zE\), after the fixed identification
by this form, is one actual alternating net.

The body raising action \(E_B y=x\), \(E_B z=2y\)
cancels the auxiliary commutator:

\[
E_B\Omega+[E,\Omega]
=-xH-2yE+xH+2yE=0.
\tag{1.3}
\]

The lowering and Cartan checks give the same diagonal invariance.
The fixed form identifies the dual auxiliary action with the usual
action, so no contragredient sign is omitted. Every compound still
comes from the same three alternating maps.

On \(G_x=\langle\alpha,\beta,\delta\rangle\), the raising
action is \(0,5\alpha,4\beta/3\), with weights \(4,2,0\).
The restricted kernel is therefore stable under the raising operator
and Cartan torus. Any nonzero kernel would contain a highest weight
vector. Put \(R=E_1+E_2\), \(D=F_1+F_2\). Its coefficients
must satisfy

\[
RC=0,\qquad RB=-\frac43C,
\qquad RA=-5B.
\tag{1.4}
\]

The auxiliary highest weights in \(\Lambda^2U\) differ by four.
In particular, the possible highest addition to either of the required
one-step preimages in (1.4) has a weight which is absent. This verifies
the uniqueness used in the main proof. No relation between \(A\)
and \(C\) has been imposed.

## 2. A separate monomial coefficient check for C nonzero

Use the alternating tensor realization of \(\Lambda^2U\). Its
highest vectors are, for odd \(k=1,3,\ldots,N-1\),

\[
w_k=\sum_{i=0}^{k}(-1)^i\binom ki
v_i\otimes v_{k-i}.
\tag{2.1}
\]

The coefficient of \(v_0\otimes v_k\) is one. The auxiliary
highest weight is \(\ell=2(N-k)>0\), so (1.4) gives

\[
C=w_k,\qquad B=-\frac4{3\ell}Dw_k.
\tag{2.2}
\]

Here normalizing \(C\) is harmless; the fourth actual raw equation
does not involve \(A\). We compute one coefficient of that equation
directly, rather than using the full affine-chart identities of the
main proof.

The coefficients of \(Dw_k\) at the two positions which can
contribute to \(v_0\otimes v_k\) after
\(H_1E_2+E_1H_2\) are

\[
[v_0\otimes v_{k+1}]Dw_k=N-k,
\qquad
[v_1\otimes v_k]Dw_k=-(k-1)(N-k).
\tag{2.3}
\]

These formulas include \(k=1\); the second coefficient is then
zero, as antisymmetry requires. Therefore

\[
\begin{aligned}
[v_0\otimes v_k](H_1E_2+E_1H_2)Dw_k
&=2(N-k)\bigl(N+k(k-1)\bigr),\\
[v_0\otimes v_k](F_1E_2+E_1F_2)w_k
&=-k(N-k+1),\\
[v_0\otimes v_k]H_1H_2w_k
&=N(N-2k).
\end{aligned}
\tag{2.4}
\]

For example, the middle identity comes from the coefficient
\(-k\) of \(v_1\otimes v_{k-1}\), followed by
\(E_1F_2\). This argument also covers the endpoint \(k=1\)
without duplicating a wedge basis vector.

The fourth complete equation at this actual net is

\[
(H_1E_2+E_1H_2)B
+2(F_1E_2+E_1F_2)C-\frac13H_1H_2C=0.
\tag{2.5}
\]

Substitution gives its coefficient at \(v_0\otimes v_k\):

\[
\boxed{-\frac{N(N+4)+2k(2N-k+1)}3.}
\tag{2.6}
\]

It is nonzero for every allowed positive integer \(N,k\).
With \(J=N-k\) and \(N=2h\), (2.6) is exactly
\(\frac23[J(J+1)-6h(h+1)]\), as in the main proof.
One nonzero coefficient already rules out \(C\ne0\); no
assumption about the other coefficients of the output is needed.

## 3. The other two highest-vector cases

If \(C=0\), \(B\ne0\), the last raw equation gives
\(E_1E_2B=0\). For the highest vector (2.1),
\(E_1E_2w_k\ne0\) when \(k\ge3\), and it is zero
when \(k=1\). Thus

\[
B=w_1=v_0\otimes v_1-v_1\otimes v_0,
\qquad
A=-\frac52(v_0\otimes v_2-v_2\otimes v_0).
\tag{3.1}
\]

Unlike the main proof, which uses the first raw equation here,
one may use the second. Its coefficient at
\(v_0\otimes v_1\) is

\[
-5N-4N-\frac32N(N-2)
=\boxed{-\frac32N(N+4)}\ne0.
\tag{3.2}
\]

If only \(A\) is nonzero, the third equation similarly forces
\(A=w_1\). The first equation then has coefficient

\[
\boxed{N(N-2)}=4h(h-1)\ne0\qquad(h\ge2).
\tag{3.3}
\]

This independently excludes all three exhaustive cases, with the
same precise range as the main theorem. The needed depth-one module
first occurs at \(h=2\), so no nonexistent smaller body channel
has been added to the statement.

## 4. Simultaneous directions and the actual generic open

The body null conic is one \(\operatorname{SL}_2\) orbit, and
\(G_{g x}=gG_x\). The single actual net above is diagonally
equivariant. Its injection on \(G_x\) therefore transports to
every \(G_L\) using that same net. This is stronger than having
a different generic open for each fixed \(L\).

The bundle \(\mathcal G\) of the three-spaces is the image of
\(\mathcal O_{\mathbb P^1}(-2)\otimes\operatorname{Sym}^2H\)
under a fixed invertible equivariant linear map, hence is a genuine
rank-three subbundle of the trivial \(M_1\)-bundle. Its projective
source bundle is projective. The vanishing of the actual compound
on a source line is closed and polynomial in the original net
coefficients. Consequently its projection to net space is closed.
The explicit simultaneous witness lies outside this projection,
so its complement is nonempty and open.

This checks the required quantifier order: the open is independent
of the null direction. Intersecting it with the previously proved
nonempty net opens is legitimate by irreducibility. It is not
necessary to assert that the special spin net already satisfies
each separate inherited generic hypothesis.

Tensoring the injective map with the full symplectic multiplicity
factor is exact. The stronger assertion about an arbitrary full
raw source of shadow at most five uses the inherited rank-one raw
exclusion, whose range is \(q\ge9\); that range is correctly
kept separate from the \(q\ge5\) three-space witness.

## 5. Independent audit of the two-step degeneration

The canonical binary maps in the companion note have radicals
\(f_0\) and \(f_h\). Their square-kernel and mixed equations
give exactly

\[
C_0\in\mathbb C(f_0\wedge f_1),\quad
B_0\in\mathbb C(f_h\wedge f_{h-1}),\quad
A_0\in f_h\wedge U.
\tag{5.1}
\]

This zeroth-order kernel has dimension \(q+1\). The first-order
first and last equations, contracted respectively with \(f_0\)
and \(f_h\), remove \(B_0\) and \(C_0\). The explicit
columns used for this step remain distinct at \(h=2\), and
\(g_1^*\) exists there.

The first-order second equation retains the genuine repair \(B_1\)
and gives exactly the two-space for \(A_0\) and the stated
three scalar parameters \(s,\tau,\kappa\). At order two, the
first equation, contracted with \(f_0\), reads

\[
s f_1^*-\tau g_{h-1}^*-4\kappa g_{h-2}^*=0.
\tag{5.2}
\]

Its three coefficients are independent for every \(h\ge2\).
The \(C_2\) term vanishes in this contraction because \(f_0\)
is the exact radical of the original matrix \(X\), not because
the correction was set to zero. All least-valuation coefficients
then vanish, contradicting the normalization of a formal kernel.
This verifies injection over \(\mathbb C(t)\), hence the fixed-
three-space rank witness. Its stated fixed-direction scope is correct.

## 6. Boundary of the three-space witnesses

The new argument removes the full \(G_L\) coefficient space,
including coefficient rank three. It does not identify \(G_L\)
with the whole nine-dimensional multiplicity source. Larger-shadow
sources, higher depths, other labels, scalar channels, the full eta
coefficient-span image and all higher corrected terms remain separate
obligations. In particular no eta boundary, incoming image or primitive
correction is removed by the two witnesses alone.

## 7. Independent check of the higher-depth Borel geometry

The subsequent [higher-depth proof](higher-depth-shadow.md) was also
read in full. The following points were checked directly against
the complete Cartan presentation, without assuming a classification
of all higher-depth planes.

First, the relation image in degree \(s+2\) is the injective
sum \(V_{2s+6}\oplus V_{2s+4}\oplus V_{2s+2}\). If the
invariant quadratic \(\Delta=xz-y^2\) killed a source highest
vector, its weight would have to be \(2s+2\). The unique
source line at this weight is \(\alpha_s\), and its image
is \(-y^2\alpha_s\ne0\) in the full null-annihilator window.
The source and target dimensions agree. This verifies the claimed
\(\Delta\)-isomorphism at every positive depth.

The three displayed highest relations divisible by \(x^2\)
give exactly \(\alpha_s,\theta_s,\zeta_s\) for \(s\ge2\).
For the third relation, its coefficients of
\(x^{s+1}ze^2,x^sy^2e^2,x^{s+1}yef,x^{s+2}f^2\)
are respectively

\[
2s^2+8s+7,\quad -2(s+1)(s+3),\quad -2,\quad 1,
\tag{7.1}
\]

which agrees with \(x^2\zeta_s\). The annihilator argument
for \(\theta_s,\zeta_s\) retains the entire module: a second
Borel-stable annihilator would force either the forbidden
\(\Delta\) or \(xy\); the latter is ruled out by injectivity
of multiplication by \(y\) in the full null window. Thus
their annihilator really is exactly \(\mathbb Cx^2\).

The complete \(x^2\)-kernel basis has nonnegative weights.
After the Weyl exchange, a positive-weight source cannot be killed
by \(z^2\). This proves the new-output assertions in all plane
chains except the explicitly isolated \(s=2\), weight-zero
case. At that exception the two claimed kernel vectors are precisely
the Weyl transforms of the two zero-weight basis vectors in the
\(x^2\)-kernel. Their raising images give the coefficient equations
\(b=-3c/4\), \(a=175c/4\), and \(120c=c\), so that
case contributes no additional plane.

The unique Borel-fixed five-shadow plane is consequently
\(\Pi_s=\langle\alpha_s,\beta_s\rangle\). Its target
inverse image has only the highest line \(\alpha_s\). A third
Jordan-chain vector would have positive weight \(2s-2\), hence
a nonzero \(z^2\) image below the lowest target weight. This
checks that the full inverse image is exactly \(\Pi_s\), and
that a Borel-fixed three-space of shadow five cannot exist. The
projective Borel degeneration then excludes every such three-space,
without turning uniqueness of the fixed plane into a false global
plane classification.

The further multiplicity argument was checked as well. Every nonzero
single-module functional projection of a coefficient space of
dimension at least three and shadow at most five must be injective
on source and target. It therefore cannot land in a line or plane.
Only depth one remains; preservation of individual annihilators fixes
the three lines \(\alpha,\beta,\delta\), and their shared output
\(y^2\alpha=-xy\beta/4=x^2\delta/8\) forces all three source
scalars to agree. Thus the fixed symplectic factor in that body
classification is retained, rather than assumed.

## 8. Independent check of the actual all-depth five-shadow theorem

The [all-depth actual-net proof](all-depth-five-shadow.md) uses the
same spin net, and was checked separately from the body geometry.
On \(\Pi_s\), the exact five rows are

\[
\begin{gathered}
HH P+(s+3)FH Q=0,\qquad
HE P+((s+3)FE-\tfrac32HH)Q=0,\\
EE P=0,\qquad HE Q=0,\qquad EE Q=0.
\end{gathered}
\tag{8.1}
\]

In particular the coefficient \(s+3\) comes from the actual
relation \(x\beta_s=-(s+3)y\alpha_s\); the mixed compound
signs have not been adjusted independently. The raising action is
\(E_B\beta_s=(2s+3)\alpha_s\).

For a highest raw vector with \(Q\ne0\), the equation
\(EEQ=0\) forces the top auxiliary highest vector \(Q=w_1\).
The unique preimage is

\[
P=-\frac{2s+3}{2}
(v_0\otimes v_2-v_2\otimes v_0).
\tag{8.2}
\]

As an independent alternative to the first-row scalar in the main
proof, the coefficient of \(v_0\otimes v_1\) in the second
row of (8.1) is

\[
\begin{aligned}
&-(2s+3)N-(s+3)N-\tfrac32N(N-2)\\
&\qquad=\boxed{-\tfrac32N(N+2s+2)
=-6h(h+s+1)}\ne0.
\end{aligned}
\tag{8.3}
\]

This verifies the same all-depth nonvanishing independently. When
\(Q=0\), the scalar is again \(N(N-2)\ne0\).

The rank-one step uses a highest vector of the **entire restricted
raw kernel**. For \(\theta_s\) or \(\zeta_s\), the exact
annihilator \(\mathbb Cx^2\) makes the other five outputs
independent, so \(HH P=EE P=0\) are necessary conditions.
The full restricted kernel is Borel-stable; one can therefore choose
\(P\) highest, force \(P=w_1\) using \(EE\), and contradict
\(HH P=N(N-2)P\). This does **not** assume that the common
kernel of \(HH,EE\) on the whole auxiliary representation is
zero. At depth one the invariant line \(\kappa_0\) has rank
six, so it is correctly omitted from the rank-at-most-five line
locus.

The map \(\Phi_a:S_2\otimes A^*\to M^{(s)}_{s+2}\)
has entries linear in the complete tensor \(a\). Hence the
condition \(\operatorname{rank}\Phi_a\le5\) is closed,
including all coefficient-rank drops. For the fixed equivariant
net its intersection with the projective raw kernel is Borel-stable.
A Borel-fixed tensor line has a Borel-stable coefficient space:
the invertible auxiliary action does not alter its span. The
classification of the fixed coefficient lines, planes and possible
three-space is therefore exhaustive. No arbitrary tensor has been
replaced by unrelated decomposable tensors.

The same fixed net avoids this closed incidence at every positive
depth. Proper projection supplies a generic open for each depth;
the finite physical intersection \(1\le s\le h-1\) is nonempty
and contains that same witness. Applying arbitrary functionals to
the full symplectic factors preserves the actual raw equation and
cannot increase the quadratic shadow. Thus the entire positive-depth
\(b=2\) projection vanishes, with no coefficient-rank restriction.

Finally, equation (16) of the original
[adjacent-primitive proof](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md)
was checked for its exact range: the adjacent \(s=0,b=2\)
module is generically injective for \(h\ge2\). Its later
\(h\ge3\) condition belongs to combination with the bare scalar
channel. Intersecting the adjacent open with the new positive-depth
open therefore gives the stated entire \(b=2\) conclusion for
every odd \(q\ge5\). The same special spin net need not witness
both opens. The ambient framed-net space is irreducible, so their
nonempty intersection is legitimate.

This strengthened result removes all second-label-two projections
from raw sources of global quadratic shadow at most five. It leaves
larger shadows, scalar and higher-label channels, the full eta
coefficient-span incidence and the complete corrected differential.

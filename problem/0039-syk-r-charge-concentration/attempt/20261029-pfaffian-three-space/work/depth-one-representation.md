# A uniform spin witness on the complete depth-one three-space

Date: 2026-10-29. Status: the complete three-space injection below is
proved for every odd \(q\ge5\). The proof uses one equivariant actual
net and every auxiliary coefficient of the three-space. It does not
assert injection on the entire nine-dimensional multiplicity source.

## 1. Statement and the actual body module

Put \(q=2h+1\), \(r=h+1\), and let
\(M=M_{r-3,2}\) be the actual body multiplicity module of second label
two and depth one. It occurs when \(h\ge2\). Its critical and target
spaces are

\[
M_1=S_1\otimes\operatorname{Sym}^2H,\qquad M_3,
\qquad \dim M_1=\dim M_3=9,
\quad S=\mathbb C[x,y,z].
\tag{1.1}
\]

Retain the conventions

\[
E_B y=x,\quad E_B z=2y,\quad E_B f=e,
\qquad
F_B x=2y,\quad F_B y=z,\quad F_B e=f.
\tag{1.2}
\]

The complete body relations are the coefficients of
\((x+2ty+t^2z)^2(e+tf)^2\). The preceding
[body calculation](../../20261029-pfaffian-five-shadow/work/five-shadow-planes.md)
defines

\[
\alpha=xe^2,\qquad
\beta=2ye^2+3xef,\qquad
\delta=\tfrac13ze^2+2yef+xf^2,
\quad G_x=\langle\alpha,\beta,\delta\rangle.
\tag{1.3}
\]

For a null body form \(L\), its complete equivariant family is
\(G_L=\mathcal F(L\otimes\operatorname{Sym}^2H)\), where
\(\mathcal F\) acts on the three irreducible summands of
\(\operatorname{Sym}^2H\otimes\operatorname{Sym}^2H\) by
\(1,1/5,1/10\). Every \(G_L\) is an actual translate of \(G_x\)
and has quadratic shadow five.

**Theorem 1.1.** For every integer \(h\ge2\), there is a nonempty
Zariski open of actual ternary alternating nets such that, simultaneously
for every null \([L]\),

\[
\boxed{
\ker\!\left[
\Lambda^2\Omega:\Lambda^2U\otimes G_L
\longrightarrow\Lambda^2U^*\otimes M_3
\right]=0.}
\tag{1.4}
\]

There is no tensor coefficient-rank restriction in (1.4). In particular,
the three independent auxiliary coefficients of the complete \(G_L\)
source are retained. Tensoring by the entire symplectic factor
\(V_{\operatorname{Sp}(E)}(2^{r-3},1^2)\) preserves this injection.

## 2. One equivariant actual net

Take

\[
U=\operatorname{Sym}^{2h}\mathbb C^2,
\qquad E=u\partial_v,\quad F=v\partial_u,
\quad H=u\partial_u-v\partial_v.
\tag{2.1}
\]

Thus \([E,F]=H\), \([H,E]=2E\), and \([H,F]=-2F\).
Since \(2h\) is even, \(U\) has a nondegenerate invariant symmetric
bilinear form. The operators \(E,F,H\) are skew-adjoint for this form,
so each gives an alternating map \(U\to U^*\) after that fixed
identification. Choose the actual net

\[
\boxed{\Omega(x,y,z)=xF-yH-zE.}
\tag{2.2}
\]

No coefficient of its compound is independent of these three maps.
The invariant identification of the target with \(U\) changes no
kernel.

The tensor (2.2) is invariant under the diagonal body and auxiliary
\(\mathfrak{sl}_2\). For example, applying the body raising derivation
and the auxiliary commutator gives

\[
x[E,F]-xH-y[E,H]-2yE=0.
\tag{2.3}
\]

The lowering and Cartan identities follow in the same way. Therefore
the actual compound, with the complete body quotient, commutes with
the diagonal \(\mathfrak{sl}_2\) action on source and target.

The body three-space is stable under the raising operator and the
Cartan torus:

\[
E_B\alpha=0,\qquad E_B\beta=5\alpha,
\qquad E_B\delta=\tfrac43\beta,
\tag{2.4}
\]

and its three weights are respectively \(4,2,0\).
Although \(G_x\) need not be stable under lowering, (2.4) is enough
to find a highest vector in any nonzero restricted kernel.

## 3. The entire five-equation system at this net

On the two auxiliary tensor factors, use subscripts \(1,2\) for the
operators in (2.1). Products such as \(E_1F_2+F_1E_2\) preserve
the alternating summand \(\Lambda^2U\). The fixed net gives

\[
\begin{array}{c|c}
\text{literal compound coefficient}&\text{auxiliary operator}\\\hline
M_{xx}&F_1F_2\\
M_{xy}&-(F_1H_2+H_1F_2)\\
M_{xz}&-(F_1E_2+E_1F_2)\\
M_{yy}&H_1H_2\\
M_{yz}&H_1E_2+E_1H_2\\
M_{zz}&E_1E_2.
\end{array}
\tag{3.1}
\]

For \(A\otimes\alpha+B\otimes\beta+C\otimes\delta\), the
complete raw equations are therefore

\[
\begin{aligned}
H_1H_2A+4(F_1H_2+H_1F_2)B+8F_1F_2C&=0,\\
(H_1E_2+E_1H_2)A
+\bigl(4(F_1E_2+E_1F_2)-\tfrac32H_1H_2\bigr)B
-\tfrac43(F_1H_2+H_1F_2)C&=0,\\
E_1E_2A+\tfrac53(F_1E_2+E_1F_2)C&=0,\\
(H_1E_2+E_1H_2)B
+2(F_1E_2+E_1F_2)C-\tfrac13H_1H_2C&=0,\\
E_1E_2B-\tfrac13(H_1E_2+E_1H_2)C&=0.
\end{aligned}
\tag{3.2}
\]

These are exactly the five equations of the actual body multiplication
table. It will suffice to contradict necessary equations in each
possible highest-vector case. No unproved implication between
arbitrarily chosen compound entries is used.

## 4. All auxiliary highest vectors

Use polynomial coordinates \((u_1,v_1),(u_2,v_2)\) on the two
copies of \(U\), and set

\[
\Delta=u_1v_2-v_1u_2.
\]

The alternating auxiliary representation contains each odd spin once:

\[
\Lambda^2U=\bigoplus_{J=1,3,\ldots,2h-1}V_J.
\tag{4.1}
\]

Explicit highest vectors are

\[
v_J=\Delta^{n}(u_1u_2)^J,
\qquad n=2h-J\text{ odd},\quad n\ge1.
\tag{4.2}
\]

Each polynomial has degree \(2h\) in both pairs, is antisymmetric,
is killed by \(E_1+E_2\), and has Cartan weight \(2J\).
The generated summands exhaust \(\Lambda^2U\), since their
dimensions sum to
\(\sum_{J\text{ odd}}(2J+1)=h(2h+1)\).
In particular there is no auxiliary highest vector of any even spin.

Put \(R=E_1+E_2\) and \(D=F_1+F_2\). If a nonzero kernel
in \(\Lambda^2U\otimes G_x\) existed, its stability under the
diagonal raising operator and Cartan torus would supply a nonzero
highest weight vector of the form \((A,B,C)\). By (2.4), it obeys

\[
RC=0,\qquad RB=-\tfrac43C,
\qquad RA=-5B.
\tag{4.3}
\]

There are three exhaustive cases, according to the last nonzero
coefficient in this ordered triple. The absence of even auxiliary
highest spins makes the relevant preimages in (4.3) unique.

## 5. The case C is nonzero

Here \(C\) is a nonzero multiple of \(v_J\) for an odd
\(1\le J\le2h-1\). Normalize the multiple to one. Since
\(RDv_J=2Jv_J\), and a free highest addition to \(B\) would
have the forbidden auxiliary spin \(J-1\), equation (4.3) gives

\[
\boxed{C=v_J,\qquad B=-\frac{2}{3J}Dv_J.}
\tag{5.1}
\]

No formula or restriction on \(A\) is needed for this case: the
fourth equation of (3.2) does not involve it.

Here is an explicit uniform calculation of that equation. Set
\(u_1=u_2=1\), \(t_i=v_i\), and

\[
s=t_1+t_2,\qquad d=t_2-t_1.
\tag{5.2}
\]

Substitution into this affine chart is injective on polynomials of
the fixed two homogeneous degrees. The auxiliary operators become

\[
E_i=\partial_{t_i},\qquad
F_i=2h\,t_i-t_i^2\partial_{t_i},\qquad
H_i=2h-2t_i\partial_{t_i}.
\tag{5.3}
\]

The vectors in (5.1) become

\[
C=d^n,\qquad Dv_J=Jsd^n,\qquad B=-\tfrac23sd^n.
\tag{5.4}
\]

Ordinary differentiation, with \(2h=J+n\), gives

\[
\begin{aligned}
H_1H_2(d^n)
&=(J^2-n)d^n-n(n-1)s^2d^{n-2},\\
(F_1E_2+E_1F_2)(d^n)
&=\left(-Jn-\frac{n(n+1)}2\right)d^n
+\frac{n(n-1)}2s^2d^{n-2},\\
(H_1E_2+E_1H_2)(sd^n)
&=2(J+n)d^n+2n(n-1)s^2d^{n-2}.
\end{aligned}
\tag{5.5}
\]

For example
\(H_1E_2+E_1H_2=4h\partial_s-2sE_1E_2\),
which gives the last identity directly. Terms with \(n(n-1)\)
vanish when \(n=1\); no negative power is then retained.

In the fourth equation of (3.2), the \(s^2d^{n-2}\) terms
cancel exactly. Its remaining value is

\[
\begin{aligned}
&-\frac{J^2+6Jn+4J+3n^2+6n}{3}\,C\\
&\hspace{1cm}=
\boxed{\frac23\bigl(J(J+1)-6h(h+1)\bigr)C.}
\end{aligned}
\tag{5.6}
\]

The scalar is nonzero. Indeed \(J\le2h-1\) gives
\(J(J+1)\le(2h-1)2h<6h(h+1)\). Thus no highest
kernel vector can have \(C\ne0\).

## 6. The case C is zero but B is nonzero

Now \(B=v_J\) up to a nonzero scalar, and the unique preimage
in (4.3) is

\[
\boxed{A=-\frac5{2J}Dv_J,\qquad C=0.}
\tag{6.1}
\]

The last equation of (3.2) becomes \(E_1E_2v_J=0\). But

\[
E_1E_2v_J=
\begin{cases}
-n(n-1)\Delta^{n-2}(u_1u_2)^{J+2},&n\ge3,\\
0,&n=1.
\end{cases}
\tag{6.2}
\]

Consequently \(n=1\) is necessary, so \(J=2h-1\). In
the chart (5.2), equations (6.1) become

\[
B=d,\qquad A=-\tfrac52sd.
\tag{6.3}
\]

The two required identities at this endpoint are

\[
\begin{aligned}
H_1H_2(sd)&=(J-3)(J+1)sd,\\
(F_1H_2+H_1F_2)(d)&=J(J+1)sd.
\end{aligned}
\tag{6.4}
\]

Therefore the first equation of (3.2) equals

\[
\boxed{
\frac32(J+1)(J+5)sd=6h(h+2)sd\ne0.}
\tag{6.5}
\]

This excludes the whole second case, including its upper auxiliary
endpoint.

## 7. The case only A is nonzero

In this case \(A=v_J\) up to scale. The third equation of
(3.2) is \(E_1E_2A=0\). Equation (6.2) again forces
\(n=1\) and \(J=2h-1\). The first equation then reads

\[
\boxed{H_1H_2A=(J^2-1)A=4h(h-1)A\ne0,}
\tag{7.1}
\]

where the final inequality uses exactly \(h\ge2\).

The three cases exhaust every possible highest vector in a nonzero
restricted kernel. Hence the actual net (2.2) is injective on
\(\Lambda^2U\otimes G_x\) for every \(h\ge2\).

## 8. All null directions and the generic actual-net open

The body group acts transitively on the conic of null lines, and
\(G_{g x}=gG_x\). The single net (2.2) is diagonally
\(\operatorname{SL}_2\)-equivariant. A kernel vector for its
restriction to any \(G_L\) could therefore be transported to
a kernel vector over \(G_x\), which has just been excluded.
Thus **one and the same actual net** works for every null \([L]\).

This simultaneous witness yields a simultaneous generic open. More
explicitly, let \(\mathcal N\) be the affine space of framed actual
ternary alternating nets. Over the null conic \(\mathbb P^1\),
the three-spaces form a rank-three subbundle

\[
\mathcal G\simeq\mathcal O_{\mathbb P^1}(-2)
\otimes\operatorname{Sym}^2H
\subset M_1\otimes\mathcal O_{\mathbb P^1}.
\tag{8.1}
\]

Consider the projective bundle \(\mathbb P(\Lambda^2U\otimes
\mathcal G)\). The zero condition for the actual compound defines
a closed incidence in its product with \(\mathcal N\). Projection
to \(\mathcal N\) is proper, because the projective bundle is
projective. Its image is the closed set of nets with a nonzero
kernel on at least one \(G_L\). The net (2.2) lies outside that
image. Its complement is the required nonempty Zariski open in
Theorem 1.1.

The net parameter space is irreducible. This new open can therefore
be intersected with any of the previously established nonempty actual
net opens. The argument does not require the spin witness itself to
satisfy every separate generic condition used elsewhere in the project.

## 9. Consequence for complete low-shadow projections

The prior body theorem says that every subspace
\(\mathcal S\subset M_1\) with
\(\dim\mathcal S\ge2\) and \(\dim S_2\mathcal S\le5\)
is contained in a unique \(G_L\). Theorem 1.1 therefore excludes
every raw source having such a coefficient space, with arbitrary
coefficient rank. This includes the whole coefficient-rank-three
\(G_L\) case left open by the previous continuation.

For odd \(q\ge9\), intersect also the inherited rank-one raw
exclusion open. Then any full raw source whose complete coefficient
span has quadratic shadow at most five has **zero entire depth-one
\(b=2\) isotypic projection**, with no tensor coefficient-rank
restriction. Indeed apply an arbitrary functional to the symplectic
factor. A nonzero projected coefficient space has rank at least two
by the rank-one theorem, has shadow at most five, and is therefore
contained in a \(G_L\), contradicting Theorem 1.1. Every functional
projection vanishes, so the whole component vanishes.

The companion [all-depth proof](all-depth-five-shadow.md) strengthens
this consequence with a new rank-one argument: for every odd
\(q\ge5\), the entire \(b=2\) projection at all depths
vanishes for every full raw source of quadratic shadow at most five.
Its Corollary 7.1 includes depth zero by intersecting the established
adjacent-primitive open. The inherited \(q\ge9\) argument above
is thus no longer the best range or depth coverage of this attempt.

Full eta does not preserve these body projections. The conclusion is
about the actual raw compound and must be used after the saved cubic
primitive theorem when passing from an eta-boundary equation. It does
not substitute a body projection for that primitive argument.

## 10. Scope and verification

The proof is uniform in \(h\) and in every allowed auxiliary spin
\(J\). The identities (5.5)--(7.1) are polynomial differential
identities with symbolic \(h,J,n\), not ranks at finitely many
physical parameter values. The primary researcher independently
rederived the equivariance, the three highest-vector cases and all
three decisive nonzero coefficients.

The theorem proves an actual simultaneous injection on the complete
three-space family \(G_L\), including independent \(A,B,C\).
It does not assert injection on all of \(M_1\), on higher-depth
or other body modules, on the full eta second compound, or on the
complete corrected first-wall differential. The separate
[all-depth five-shadow theorem](all-depth-five-shadow.md) extends
the small-shadow raw-source conclusion to every second-label-two
depth, with the exact limits recorded there. The original first-wall
kernel equality and all-\(q\), all-\(N\) generic RC remain open.

# Degree-two normalization and quadratic conductor

Date: 2026-10-28 (Asia/Shanghai). Status: new derived result with complete arguments under the hypotheses stated below, pending independent mathematical review. The general deformation-finiteness proposition remains unresolved.

Fourth-batch continuation: [vertical conductor descent](type-iii-vertical-conductor.md) proves \(Z=\tau^*Z_0\), with \(\mathcal O_{C^{\mathrm n}}(-Z_0)\) contained in the image-curve conductor, even when \(C\) is singular. It also identifies the singular image with the image of the multiplicity-at-least-three locus of \(E\).

Fifth-batch continuation: [the normalization differential](type-iii-normalization-differential.md) gives \(c_2E=4(t-1)-2a+z\) and \(c_2E\ge8(g-1)-4\eta(C)\), removing the free section term from an actual lower bound. It also proves that a smooth entire image forces \(Z=0\). Thus the higher vertical exponents treated formally below are excluded in that global sector; the old formulas remain valid, with \(b=0\).


**Sixth-batch strengthening.** The [Hilbert-degeneration theorem](type-iii-hilbert-degeneration.md) proves analytic unibranchness of every actual degree-two image and rules out vertical degeneration over all smooth image points, even when the global image is singular. It extends the differential estimate to \(c_2E\ge-2-4\eta(C)\); \(\eta=0\) forces the smooth-image case treated here.

Seventh-batch continuation: [smoothness of the moving Hilbert branch](type-iii-smooth-image.md) proves that the image in this actual degree-two Type III setting is always smooth. Thus the quadratic-flatness criterion below is automatically satisfied, the vertical conductor vanishes, and the displayed Chern formula reduces to \(c_2E=8(g-1)+3r\ge-2\). The previous singular-image remainder in this precise sector is closed.

## Result

Let \(f:X\to Y\) be an actual primitive projective crepant type-III contraction from a smooth projective threefold with \(K_X\simeq\mathcal O_X\). Let \(E\) be its exceptional prime and \(C=f(E)_{\mathrm{red}}\) its integral image curve. This note treats **degree-two Stein type**: the normalization of the generic conic \(E_\eta\) has a quadratic constant-field extension of \(\mathbb C(C)\).

Write

\[
\nu:S=E^{\mathrm n}\longrightarrow E,\qquad
\pi:S\longrightarrow T,\qquad
\tau:T\longrightarrow C^{\mathrm n},
\]

where \(T\) is the connected smooth Stein curve and \(\deg\tau=2\). Put \(g=g(C^{\mathrm n})\), \(t=g(T)\), and let \(r\) be the total ramification degree of \(\tau\). The following statements hold.

1. The normalized surface \(S\) is already smooth and \(\pi:S\to T\) is a \(\mathbb P^1\)-bundle. No resolution or vertical blowdown correction is needed in degree two.
2. The conductor divisor on \(S\) has the form

\[
\Delta=D+\pi^*Z,
\tag{Q1}
\]

where \(D\) is a section, \(Z\) is an effective integral divisor on \(T\), \(b=\deg Z\), and \(d=D^2\). With \(\delta=p_a(C)-g\), the exact identities reduce to

\[
\boxed{E^3=4(1-t)-d-2b,}
\]

\[
\boxed{c_2(X)E=4(g-1)-12\delta+4r+2d+4b.}
\tag{Q2}
\]

3. Let \(\mathscr D\subset E\) be the full conductor subscheme, and let \(q:\Delta\to\mathscr D\) be the finite conductor morphism. Then

\[
\boxed{
C\text{ is smooth}
\quad\Longleftrightarrow\quad
q_*\mathcal O_\Delta
\text{ is locally free of rank two over }\mathcal O_{\mathscr D}.}
\tag{Q3}
\]

This criterion uses the full conductor schemes, including nilpotents and vertical components.

4. In the equivalent sectors of (Q3), the actual embedding \(E\subset X\) supplies the additional normal-bundle identity

\[
\boxed{2d=4g-4-r-b.}
\tag{Q4}
\]

Consequently

\[
\boxed{
E^3=10(1-g)-\frac32(r+b),\qquad
c_2(X)E=8(g-1)+3(r+b)\geq-2.}
\tag{Q5}
\]

The derivation of this formula allows arbitrary higher-order vertical degeneration of the rank-two conic, without assuming semismoothness or log canonicity of \((X,E)\). The fifth-batch differential comparison further proves that the actual projective smooth-image sector has \(b=0\), so only the ordinary crossing and pinch exponents survive there.

If \(c_2(X)E<0\) in this sector, the only possibility is

\[
g=0,\quad r=2,\quad b=0,\quad
S\simeq\mathbb F_3,\quad D^2=-3,\quad
(E^3,c_2E)=(7,-2).
\tag{Q6}
\]

Thus the remaining degree-two obstruction is concentrated at singular image points, equivalently where the actual conductor algebra fails to be a finite locally free quadratic algebra.

## Input from the earlier normalization argument

The [normalization note](type-iii-conductor.md) supplies

\[
f_*\mathcal O_E=\mathcal O_C,\qquad
R^if_*\mathcal O_E=0\ (i>0),
\tag{Q7}
\]

\[
2E^3+c_2(X)E=12(1-p_a(C)).
\tag{Q8}
\]

It also proves that \(E^{\mathrm n}\) has rational singularities. The generic curve \(E_\eta\) is an integral Gorenstein genus-zero conic. Degree-two Stein type means this conic becomes a pair of lines over the quadratic field defining \(T\).

Let

\[
L=-\nu^*(E|_E).
\]

Exceptional negativity makes \(L\) ample relative to \(S\to T\). Its degree on the generic fiber is one, because the dualizing sheaf of the generic conic restricts to \(\mathcal O_{\mathbb P^1}(-1)\) on each normalized line.

## The normalization is a projective-line bundle

The normal surface \(S\) is Cohen–Macaulay. Its map to the smooth curve \(T\) is flat: a base uniformizer is a nonzerodivisor on the integral surface, and torsion-free modules over a discrete valuation ring are flat. Every fiber is therefore a Cohen–Macaulay curve.

The Hilbert polynomial with respect to the relatively ample line bundle \(L\) is constant in this flat family. On the generic fiber it is \(m+1\). Hence, for every closed fiber \(F\),

\[
\deg(L|_F)=1,\qquad \chi(\mathcal O_F)=1.
\tag{Q9}
\]

Write its fundamental cycle as \(F=\sum_i m_iF_i\). Every \(\deg(L|_{F_i})\) is a positive integer, so

\[
\sum_i m_i\deg(L|_{F_i})=1.
\]

There is exactly one component, its multiplicity is one, and its \(L\)-degree is one. Thus \(F\) is generically reduced. Cohen–Macaulayness excludes embedded associated points, so \(F\) is reduced everywhere. It is an integral projective curve of arithmetic genus zero, and consequently \(F\simeq\mathbb P^1\).

Flatness and smoothness of all geometric fibers now make \(\pi\) smooth. Since \(T\) is smooth, \(S\) is smooth. Cohomology and base change applied to \(L\) give a rank-two vector bundle \(V=\pi_*L\); fiberwise evaluation is the complete \(\mathcal O_{\mathbb P^1}(1)\) system, so

\[
S\simeq\mathbb P_T(V).
\tag{Q10}
\]

This establishes the first assertion without a local classification of exceptional surface singularities.

## The conductor divisor

Normalization duality for the Gorenstein surface \(E\) gives

\[
\nu^*K_E=K_S+\Delta,\qquad \Delta\geq0.
\tag{Q11}
\]

Its degree on a fiber is

\[
\Delta F=\nu^*K_EF-K_SF=-1-(-2)=1.
\]

The horizontal part of \(\Delta\) therefore has one component, with coefficient and degree both one. It is a section \(D\) of \(\pi\); every vertical prime is a whole fiber of the bundle. This proves (Q1).

On the section, adjunction gives \(K_SD=2t-2-d\). Thus

\[
(K_S+D+\pi^*Z)^2=4(1-t)-d-2b.
\]

Together with (Q8) and Riemann–Hurwitz,

\[
t=2g-1+\frac r2,
\]

this proves (Q2). In particular, the former quantity \(q=\sum a_j^2\) vanishes in the actual degree-two sector; it is not an additional source of compensation.

## The conductor criterion

Let \(I\) be the common conductor ideal. On \(S\),

\[
I\mathcal O_S=\mathcal O_S(-D-\pi^*Z).
\]

This line bundle restricts to \(\mathcal O_{\mathbb P^1}(-1)\) on every fiber. Therefore

\[
R\pi_*\mathcal O_S(-D-\pi^*Z)=0,
\qquad
R\pi_*\mathcal O_\Delta=\mathcal O_T.
\tag{Q12}
\]

Since \(I\) is also an ideal on \(E\), equation (Q12), the finite normalization, and (Q7) give

\[
Rf_*\mathcal O_{\mathscr D}=\mathcal O_C.
\tag{Q13}
\]

### A locally free quadratic conductor forces a smooth image

Suppose \(q_*\mathcal O_\Delta\) is locally free of rank two over \(\mathcal O_{\mathscr D}\). In characteristic zero every such unital algebra has the canonical conjugation

\[
a\longmapsto\operatorname{Tr}(a)-a.
\]

Its invariant subsheaf is precisely \(\mathcal O_{\mathscr D}\). Push the involution forward to \(C\). Equations (Q12)–(Q13) identify the resulting finite algebra and its invariants as

\[
(\tau_*\mathcal O_T)^\iota=\mathcal O_C,
\tag{Q14}
\]

where the notation includes the finite map \(C^{\mathrm n}\to C\). On the generic fields, \(\iota\) is the nontrivial involution of the quadratic extension.

The finite algebra \(\tau_*\mathcal O_T\) is normal. Invariants of a normal algebra under a finite group are normal: an element integral over the invariant ring is integral over the normal algebra, belongs to it, and remains invariant. Equation (Q14) therefore implies that \(C\) is normal, hence smooth.

This argument works after restricting to any open subset of \(C\). Thus a singular image point requires a failure of the locally free rank-two property somewhere on the conductor above it.

### A smooth image gives a locally free quadratic conductor

Assume \(C\) is smooth. The Cartier surface \(E\) is Cohen–Macaulay and flat over \(C\). Its fibers are Gorenstein curves with \(h^0(\mathcal O_F)=1\), \(h^1(\mathcal O_F)=0\), and ample anticanonical bundle of degree two. These claims follow from (Q7), flat base change, relative adjunction, and relative ampleness of \(-E\).

The plane-conic assertion also holds for the nonreduced fibers needed here. If \(F=\sum m_iF_i\), positivity and degree two give
\(\sum m_i\deg(-\omega_F|_{F_i})=2\). Every reduced component has \(H^1(\mathcal O_{F_i})=0\) by the quotient sequence, hence is \(\mathbb P^1\). There are three possible cycles: one reduced \(\mathbb P^1\), two reduced \(\mathbb P^1\)'s, or a double \(\mathbb P^1\). In the second case connectedness and \(\chi(\mathcal O_F)=1\) give intersection length one. In the third case Cohen–Macaulayness makes the nilradical square-zero and a line bundle on the reduction; its Euler characteristic is zero, so it is \(\mathcal O_{\mathbb P^1}(-1)\). The square-zero extension is unique since \(H^1(T_{\mathbb P^1}\otimes\mathcal O(-1))=0\), giving the ordinary plane double line. In all three cases \(-\omega_F\) is the very ample conic line bundle with three sections and vanishing \(H^1\).

Cohomology and base change therefore make the relative anticanonical system a relative embedding of \(E\) as a quadratic hypersurface in a \(\mathbb P^2\)-bundle over \(C\).

The generic quadratic form has rank two. At every base point the form has a unit coefficient, because the fiber is a plane conic rather than an entire plane. Diagonalization over the complete discrete valuation ring therefore gives

\[
x^2-z^a y^2=0,\qquad a\geq0,
\tag{Q15}
\]

with the third homogeneous coordinate giving the radical. In a chart at the vertex section, \(z,x,y\) are smooth ambient coordinates. Off that section, the same expression is used with \(y\) a unit.

The conductor algebra can be calculated directly.

If \(a=2k\), put \(A=\mathbb C[[z,y]]\). The normalization is \(A\oplus A\), and the image ring consists of pairs whose difference is divisible by \(z^ky\). Its conductor is

\[
(z^ky)A\oplus(z^ky)A.
\]

Consequently the conductor quotient map is

\[
A/(z^ky)\longrightarrow
A/(z^ky)\oplus A/(z^ky),
\tag{Q16}
\]

which is free of rank two.

If \(a=2k+1\), use \(z=s^2\). The normalization is
\(\overline A=\mathbb C[[s,y]]=A\oplus As\), and the image ring is

\[
R=A\oplus A(s z^k y).
\]

Its conductor is \(z^ky\,\overline A\). Hence

\[
R/I=A/(z^ky),\qquad
\overline A/I=
A/(z^ky)\oplus sA/(z^ky),
\tag{Q17}
\]

again free of rank two. These descriptions include the ordinary crossing and ordinary pinch cases \(a=0,1\), and every higher \(a\).

Faithfully flat completion detects local freeness, so (Q16)–(Q17) prove the converse in (Q3). The same argument also proves the pointwise statement

\[
\operatorname{Sing}C
=f\!\left(
\{x\in\mathscr D:
q_*\mathcal O_\Delta
\text{ is not locally free of rank two at }x\}
\right)
\tag{Q18}
\]

as a statement about underlying sets. For the converse inclusion, the nonfree locus is closed and its map to \(C\) is proper. If there were no failure above a given point, a neighborhood of that point would satisfy the quadratic hypothesis, and the invariant-ring argument would make that neighborhood normal.

## Ambient adjunction controls the section

Continue to assume \(C\) is smooth. The radical of the relative quadratic form in (Q15) is a line subbundle, so its vertex defines a smooth section

\[
\Gamma\simeq C\subset E\subset X.
\]

The horizontal conductor section \(D\simeq T\) maps to \(\Gamma\) by the double cover \(\tau\). Let

\[
N=N_{\Gamma/X},\qquad A=N_{D/S}.
\]

Adjunction in the smooth \(K\)-trivial threefold gives

\[
\det N\simeq K_\Gamma,\qquad
\deg(\det N)=2g-2,\qquad
\deg A=d.
\tag{Q19}
\]

The differential of the normalization induces a line map

\[
A\longrightarrow\tau^*N.
\]

The involution \(\iota\) of \(T/C\) supplies the second line map
\(\iota^*A\to\tau^*N\). Generically they are the two distinct tangent directions of the conic branches. Their wedge is a nonzero section

\[
w\in H^0\!\left(
T,\,
\tau^*\det N\otimes A^{-1}\otimes(\iota^*A)^{-1}
\right).
\tag{Q20}
\]

The local conic form calculates its entire zero divisor.

For \(a=2k\), the two local sheets have branch directions

\[
(z^k,1),\qquad(-z^k,1).
\]

The wedge vanishes to order \(k\) on each sheet. The vertical conductor also has coefficient \(k\) on each corresponding fiber. There is no ramification at either point.

For \(a=2k+1\), the normalized coordinate is \(z=s^2\), and the branch directions are

\[
(s^{2k+1},1),\qquad(-s^{2k+1},1).
\]

The wedge vanishes to order \(2k+1\). The conductor has vertical coefficient \(2k\), and the ramification divisor has coefficient one.

Hence, globally,

\[
\operatorname{div}(w)=R_\tau+Z.
\tag{Q21}
\]

These are intrinsic tangent directions in \(X\). The conic embedding into a projective bundle gives the same local computation: both embeddings are embeddings of the same hypersurface germ into a smooth threefold, so the induced conormal and normal-direction maps differ only by invertible coordinate changes. In particular their vanishing orders agree.

Taking degrees in (Q20)–(Q21) gives

\[
r+b=2(2g-2)-2d,
\]

which is (Q4). Substitution into (Q2), with \(\delta=0\), gives (Q5).

## The lower bound and the negative case

The double cover \(T\to C\) is connected. If \(g=0\), Riemann–Hurwitz gives \(r=2g(T)+2\geq2\). If \(g\geq1\), the term \(8(g-1)\) is already nonnegative. Equation (Q5) therefore gives \(c_2E\geq-2\).

The integer \(r\) is even by Riemann–Hurwitz. Equation (Q4) also shows that \(r+b\), and hence \(b\), is even. Thus, for \(g=0\), the smallest possible \(r+b\) is two, giving \(c_2E=-2\); the next possible value is four, already giving \(c_2E=4\). Negative Chern degree therefore forces

\[
g=0,\quad r=2,\quad b=0,\quad t=0,\quad d=-3.
\]

A \(\mathbb P^1\)-bundle over \(\mathbb P^1\) with an irreducible section of self-intersection \(-3\) is \(\mathbb F_3\), and that section is its negative section. This proves (Q6). The conductor has no vertical component, and the double cover has two simple branch points; the ordinary crossing and pinch geometry is recovered as a consequence in this negative sector.

This conclusion contrasts with the degree-one low-type theorem, where negative Chern degree still permits the arithmetic-genus branch with negative cube. Here the smooth-image/quadratic-conductor negative sector has the single cubic value seven.

## The degree-two Euler transport term

The [directed-flop Euler identity](flop-defect-transport.md) also has an exact degree-two version, with a different sign structure. Suppose a finite smooth elementary flop path is nonpositive against the transforms of its eventual exceptional prime and ends at the present \(E\). For the seed normalization quotient \(Q_0\) and its resolution defect \(p_0\), use the notation

\[
\mathfrak d(E_0)=\chi(Q_0)-p_0.
\]

The seed surface resolution is birational to \(S\), hence has Euler characteristic \(1-t\). The endpoint has \(\chi(\mathcal O_E)=1-g-\delta\). Telescoping the same local gains as in the transport note therefore gives

\[
\boxed{
\delta+\sum_jG_j
=t-g+\mathfrak d(E_0)
=g-1+\frac r2+\mathfrak d(E_0),
\qquad
G_j=\sum_{\ell\ge1}n_{j,\ell}
\binom{a_j\ell+1}{3}\ge0.
}
\tag{Q22}
\]

Here \(a_j=-E_j\gamma_j\ge0\) uses the primitive integral flop class. The cover-genus term is intrinsic and cannot be dropped. A normal seed only sets \(\chi(Q_0)=0\); it does not make the right side nonpositive. Thus the degree-one normal-seed argument cannot be transferred to this sector by changing notation.

There is a stronger exclusion if the seed is already Du Val. The discrepancy comparison in [Du Val transport](flop-duval-budget.md), §3, preserves normality under every nonpositive elementary flop. Its endpoint is then normal and cannot have degree-two Stein type. This exclusion does not require the detailed simple-flop width bookkeeping of that note.

## What remains

The historical boundary in the following paragraphs is refined by the fifth-batch differential theorem. The section term has an exact differential expression; bounding \(\eta(C)\) or the divisorial nonimmersion now suffices for a uniform degree-two Chern estimate. Smooth analytic branches already give the bound \(-8\). Arbitrary branch multiplicities and the full deformation-finiteness problem remain uncontrolled.

The unrestricted degree-two formula (Q2) still has the section term \(d\) when \(C\) is singular. The argument does not prove that the full conductor map is always locally free of rank two.

The obstruction now has an independent scheme-theoretic description. At every unresolved singular image point, the actual finite conductor algebra must fail the quadratic flatness condition. This can be tested from a finite presentation of \(q_*\mathcal O_\Delta\), including its Fitting ideals; it cannot be decided from the generic double cover or the reduced conductor alone.

No implication is asserted from reduced support, generic degree two, or a set-theoretic involution to (Q3). A generic involution need not extend through nonflat or nonreduced conductor gluing. Likewise, taking an invariant subring of \(\mathcal O_T\) before proving that the actual conductor is quadratic would assume precisely the missing conclusion.

The next useful task is to bound this nonquadratic conductor defect using the hypersurface embedding \(E\subset X\), or to prove that it cannot occur for the relevant selected endpoints. Equations (Q3)–(Q5) then supply the endpoint Chern bound and positive-cube information without another conic classification.

The full deformation-finiteness problem, a universal prime-divisor Chern bound, and all dependent unrestricted shortcuts remain open.

## Reference

* [Type-III normalization](type-iii-conductor.md); generic-conic dichotomy, rational normalized surface, conductor duality, and arithmetic-genus identity.
* [Degree-one conductor type](conductor-type.md); the complementary low-local-type Chern theorem and the distinction between a repaired Chern bound and positive cube.
* [The Stacks Project, Curves of genus zero, Lemma 53.10.3](https://stacks.math.columbia.edu/tag/0C6L); the proper Gorenstein genus-zero curve/conic identification. The relative argument above uses its fiberwise form with relative ampleness.
* [J. Kollár, Duality and normalization, arXiv:1811.00042](https://arxiv.org/abs/1811.00042); conductor duality in (Q11) and the common conductor ideal.
* [P. M. H. Wilson, Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds, arXiv:alg-geom/9707008](https://arxiv.org/abs/alg-geom/9707008); classical conic-sector comparison. Its universal smooth-image assertion is not used here: smoothness is either an explicit hypothesis or a consequence of the full conductor criterion.
* [G. Brown and M. Wemyss, arXiv:2610.31073v1, Remark 9.17](https://arxiv.org/html/2610.31073v1); the reason smoothness of an arbitrary type-III image must not be assumed.

No accepted OpenAI input theorem is required for this note.

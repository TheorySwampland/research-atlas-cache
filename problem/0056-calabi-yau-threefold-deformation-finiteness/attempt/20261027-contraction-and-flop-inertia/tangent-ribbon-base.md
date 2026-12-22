# A ribbon base excludes the positive-normal remainder

Date: 2026-10-28 (Asia/Shanghai). Status: fifth-batch proposed proof, pending independent mathematical review. The argument uses the full base scheme of the actual global polarization and the previously established quotient-index lemma. It closes the positive-normal remainder with smooth connected reductions in the retained common-point kernel setting. It does not prove that every Calabi--Yau threefold admits such a kernel or solve universal deformation finiteness.


**Sixth-batch continuation.** The [general full-base theorem](tangent-full-base.md) now removes all smooth-support and local-planarity restrictions from the \(L^3\le98\) bounded/fibered conclusion in the actual kernel sector. The present ribbon proof remains an independent stronger \(b\le9\) result in its stated local case. [Planar full bases](tangent-planar-base.md) extends that stronger conclusion to bases nonreduced along every component.

Seventh-batch continuation: [the full-fiber theorem](tangent-fiber-base.md) extends the large-base exclusion beyond ribbons: any nonreduced or nonplanar canonical full base forces \(b\le9,\ L^3\le18\). The ribbon blowup below is an explicit earlier proof in its stated sector. The original trace thickening \(B_0\) must still be distinguished from its canonical full base \(Q_0\).

## Result and exact hypotheses

Retain the actual common-point source's canonical ample model

\[
\varphi:Y\longrightarrow W,\qquad L=\varphi^*A,
\]

where \(Y\) is smooth projective with \(K_Y\simeq\mathcal O_Y\) and \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\), \(W\) is normal canonical Gorenstein with trivial canonical bundle and the inherited strict Calabi--Yau cohomology, and \(A\) is ample Cartier. Assume the source numerical and generation package

\[
A^3=L^3=2b,\qquad
h^0(W,kA)=\frac b3k^3+\left(\frac{2b}3+2\right)k
\quad(k>0),\qquad |2A|\text{ free}.
\tag{R1}
\]

Suppose \(|A|\) has a unique base point \(p\), which is cDV, and

\[
\varphi^{-1}(p)_{\mathrm{red}}=D\simeq\mathbf P^1.
\tag{R2}
\]

Let \(J\) be its full base ideal on \(W\). Assume its full pullback base scheme on \(Y\) is a ribbon \(R\) on \(D\):

\[
J\mathcal O_Y=I_R,\qquad
\mathcal O_R=\mathcal O_D\oplus\mathcal O_D(-1),
\qquad\mathcal O_D(-1)^2=0,
\qquad L|_R\simeq\mathcal O_R.
\tag{R3}
\]

The word *full* is essential: (R3) is an equality of ideals, not merely equality of reduced supports or a colength estimate. It implies global generation of \(I_R\otimes L\).

**Ribbon-base theorem.** Under (R1)--(R3),

\[
\boxed{b\le9,\qquad L^3\le18.}
\tag{R4}
\]

No nonfibered assumption is required in this theorem.

**Positive-normal application.** In the actual kernel setting, suppose residue concentration occurs on a component satisfying (P1)--(P2) of [positive normal](tangent-positive-normal.md). Then its canonical ribbon is the full base scheme, so (R4) applies, even if other connected exceptional components exist.

**Smooth-support corollary.** If every connected reduction of the full exceptional scheme \(B\) is smooth, then

\[
\boxed{Y\text{ admits a nontrivial fibration, or }
b\le49\text{ and }L^3\le98.}
\tag{R5}
\]

No normal-type list, transverse-curvilinearity condition or independence of quadratic initial forms is imposed. Singular or reducible connected reductions remain outside this corollary.

## 1. The canonical ribbon is the actual base scheme

First verify the application, rather than assuming a hypothetical ribbon is automatically a global base scheme.

The source [Hilbert--Burch sequence][source] gives three actual global sections of \(L\) generating \(I_B\otimes L\). Thus the full \(|L|\) base ideal contains \(I_B\), and there are no base points outside \(B\). The [trace restriction][trace] identifies the image of \(H^0(Y,L)\) in \(H^0(B,\mathcal O_B)\) with \(\ker\ell\).

Suppose \(\ell\) is residue evaluation on the positive-normal component \(B_0\). Set \(A_0=H^0(B_0,\mathcal O_{B_0})\). On that component the image is \(\mathfrak m_{A_0}\); on every other connected component it contains the unit. Consequently the full base scheme is confined to \(B_0\), with ideal modulo \(I_{B_0}\) exactly

\[
\mathfrak m_{A_0}\mathcal O_{B_0}.
\tag{R6}
\]

The [positive-normal trace theorem](tangent-positive-normal.md) computes the quotient by this ideal scheme-theoretically:

\[
\mathcal O_{B_0}/\mathfrak m_{A_0}\mathcal O_{B_0}
=\mathcal O_D\oplus\mathcal O_D(-1),
\qquad\mathcal O_D(-1)^2=0.
\tag{R7}
\]

Therefore the full base ideal on \(Y\) is precisely \(I_R\). The source gives \(L|_{B_0}=\mathcal O_{B_0}\), so its restriction to \(R\) is trivial. Its [canonical-model calculation][vertex] gives the unique base point \(p\), its cDV property, and the fact that the support of the corresponding connected component of \(B\) is the entire reduced fiber. Hence (R2)--(R3) hold. This uses the actual section images, not only the socle-three or colength-four statement.

We now prove the ribbon-base theorem independently of how the ribbon was obtained.

## 2. The ribbon conormal and its blowup

The ribbon nilradical is a quotient

\[
I_D/I_D^2\longrightarrow\mathcal O_D(-1).
\]

Locally lift its generator to a transverse parameter \(u\), and choose a complementary parameter \(v\). The ribbon ideal is

\[
I_R=(v,u^2).
\tag{R8}
\]

Thus \(R\subset Y\) is a codimension-two regular immersion. Write

\[
\mathcal F_R=I_R/I_R^2.
\]

Since \(\deg N_{D/Y}=-2\), the kernel of the ribbon quotient of \(N_{D/Y}^{\vee}\) has degree three. The conormal sequence on \(D\) is

\[
0\longrightarrow\mathcal O_D(-2)
\longrightarrow\mathcal F_R|_D
\longrightarrow\mathcal O_D(3)\longrightarrow0.
\tag{R9}
\]

The end terms need not split. Global generation of \(I_R\otimes L\), together with \(L|_R=\mathcal O_R\), makes \(\mathcal F_R|_D\) globally generated. It has rank two and degree one, so

\[
\boxed{\mathcal F_R|_D\simeq\mathcal O_D\oplus\mathcal O_D(1).}
\tag{R10}
\]

No formal linearization of the ambient \((1,-3)\) neighborhood is used.

Blow up the full ribbon ideal:

\[
\beta:\Omega=\operatorname{Bl}_R Y\longrightarrow Y,
\qquad I_R\mathcal O_\Omega=\mathcal O_\Omega(-G).
\tag{R11}
\]

In local coordinates \((z,u,v)\), the two charts are

\[
v=s u^2\quad\text{(smooth)},\qquad
u^2=t v\quad\text{(a hypersurface in }(z,u,v,t)\text{)}.
\tag{R12}
\]

The second is an \(A_1\) surface singularity times a smooth curve. Thus \(\Omega\) is normal Gorenstein with canonical, hence rational, singularities. Its singular locus has dimension one. Let \(F=G_{\mathrm{red}}\). On the first chart \(G=(u^2)\), while on the second \(G=(v)\) and \(u^2=tv\). At the generic point of \(F\), these equations give

\[
\boxed{G=2F.}
\tag{R13}
\]

The exceptional projective bundle of a regular immersion is \(G=\mathbf P_R(\mathcal F_R)\). Consequently

\[
F=\mathbf P_D(\mathcal F_R|_D)
\simeq\mathbf P_{\mathbf P^1}(\mathcal O\oplus\mathcal O(1))
=\mathbb F_1.
\tag{R14}
\]

Here \(G\) is the nonreduced Cartier exceptional divisor, and \(F\) is its reduced prime support.

Using the fixed nowhere vanishing volume form on \(Y\), the first chart gives

\[
\beta^*(dz\wedge du\wedge dv)
=u^2\,dz\wedge du\wedge ds.
\]

Equality at the generic exceptional point determines the canonical Weil divisor on the normal \(\Omega\). Therefore

\[
\boxed{K_\Omega=G=2F.}
\tag{R15}
\]

## 3. Exact moving intersection numbers

The ribbon has \(\chi(\mathcal O_R)=1\). Adjunction gives \(\det N_{R/Y}=\omega_R\), whose degree is \(-2\). The regular-immersion blowup formula, valid for this full nonreduced lci center, gives

\[
G^3=-\deg N_{R/Y}=2.
\tag{R16}
\]

Equivalently, let \(\xi=c_1(\mathcal O_{\mathbf P_D(\mathcal F_R|_D)}(1))\) on \(F\). Its square is \(\int_F\xi^2=\deg(\mathcal F_R|_D)=1\), while \(G|_F=-\xi\). Thus \(G^3=2\int_F(-\xi)^2=2\), retaining the doubled fundamental cycle. See [Stacks, the regular-immersion blowup formula][blowup] for the exceptional projective bundle. All mixed intersections of \(\beta^*L\) with positive powers of \(G\) vanish, because \(L|_R\) is trivial. Put

\[
M=\beta^*L-G.
\tag{R17}
\]

This is the globally generated moving line bundle of the full system. Its section space is the original one:

\[
h^0(\Omega,M)=h^0(Y,L)=b+2.
\]

The exact intersection numbers are

\[
\boxed{M^3=2b-2,\qquad M^2G=2,\qquad G^3=2.}
\tag{R18}
\]

For the section-space identification, every original section vanishes along the full ideal \(I_R\); conversely multiplication by the exceptional section embeds \(H^0(M)\) in \(H^0(\beta^*L)=H^0(L)\). The first statement is therefore equality, not a count of a smaller subsystem.

Assume for contradiction that \(b>9\). Then \(M\) is nef and big. Let

\[
h:\Omega\longrightarrow Z\subset\mathbf P^{b+1}
\tag{R19}
\]

be its morphism, of generic degree \(n\). The image has dimension three and is nondegenerate. The elementary minimum-degree inequality gives \(\deg Z\ge b-1\). Thus

\[
2b-2=M^3=n\deg Z\ge n(b-1),
\qquad n\in\{1,2\}.
\tag{R20}
\]

## 4. A section curve rules out generic degree one

Take the intersection \(C\) of two general members of \(|M|\). It avoids the one-dimensional singular locus of \(\Omega\): two general sections of a generated line bundle have no common zero on that fixed curve. Bertini therefore makes \(C\) smooth.

It is connected. Indeed, canonical singularities and Kawamata--Viehweg vanishing give

\[
H^i(\Omega,K_\Omega+kM)=0\quad(i>0,\ k>0).
\]

Gorenstein Serre duality gives \(H^i(\Omega,-kM)=0\) for \(i=0,1,2\). The Koszul resolution of \(C\) then gives \(H^0(\mathcal O_C)=\mathbf C\). Thus \(C\) is smooth integral. We also use \(H^1(\mathcal O_\Omega)=0\), inherited from \(Y\) because both varieties have rational singularities and are birational.

The exact restriction dimension is useful. Twist that Koszul resolution by \(M\):

\[
0\longrightarrow\mathcal O_\Omega(-M)
\longrightarrow\mathcal O_\Omega^{\oplus2}
\longrightarrow I_C\otimes M\longrightarrow0.
\]

The same vanishings give \(h^0(I_C M)=2\) and \(H^1(I_C M)=0\). Hence

\[
h^0(C,M|_C)=b,
\tag{R21}
\]

and restriction from \(H^0(\Omega,M)\) is onto. In particular the image of \(C\) spans the expected \(\mathbf P^{b-1}\).

Adjunction and (R15), (R18) give

\[
2g(C)-2=(K_\Omega+2M)M^2
=2+2(2b-2)=4b-2,
\]

so

\[
\boxed{g(C)=2b,\qquad\deg M|_C=2b-2.}
\tag{R22}
\]

If \(n=1\), a general such \(C\) maps birationally to an integral nondegenerate curve of degree \(2b-2\) in \(\mathbf P^{b-1}\). Its normalization is \(C\). Castelnuovo's genus bound says

\[
g(C)\le\pi(2b-2,b-1)=b.
\tag{R23}
\]

For the displayed value, write \((2b-2)-1=2((b-1)-1)+1\); the usual formula is \(\binom22(b-2)+2=b\). This applies for \(b\ge4\), in particular here. It contradicts (R22). The classical irreducible-curve genus bound, recalled in [Eisenbud--Green--Harris, §1][castelnuovo], is all that is used; no claim about a conjectural higher Castelnuovo bound enters.

It follows that

\[
\boxed{n=2,\qquad\deg Z=b-1.}
\tag{R24}
\]

Thus \(Z\) is a variety of minimal degree, and is normal and rational.

## 5. The exact base multiplicity and regular involution

Three general sections of \(A\) have total intersection number \(A^3=2b\). Away from the unique base point they give \(n\deg Z=M^3=2b-2\) points with multiplicity. At \(p\), general linear combinations of the global generators form a parameter reduction of the \(\mathfrak m_p\)-primary ideal \(J\); since \(W\) is Cohen--Macaulay, their local intersection length equals its Hilbert--Samuel multiplicity. Consequently

\[
\boxed{e(J)=A^3-n\deg Z=2.}
\tag{R25}
\]

This is an equality for the full base ideal. It does not follow from the earlier colength-four estimate alone.

The quadratic function-field extension in (R24) gives a birational involution \(\sigma\) of \(Y\). A birational selfmap of a smooth projective \(K\)-trivial variety is an isomorphism in codimension one: on a smooth graph resolution the two pullbacks of the holomorphic volume form differ by a scalar, so their exceptional divisor supports coincide. Since \(\sigma\) fixes the rational map \(|L|\), it preserves the strict transform of a general divisor in \(|L|\), and hence the line bundle class \(L\).

It therefore acts on the whole section ring \(\bigoplus_{k\ge0}H^0(Y,kL)\), and descends to a regular involution of its canonical ample model \(W\). Its quotient is birational to the rational minimal-degree \(Z\), so is rational. Choose the linearization of \(A\) for which every section of \(A\) is invariant.

## 6. The inherited index lemma has all its hypotheses

We use exactly the index lemma reformulated in [the three-connected polarization note](tangent-curve-polarization.md#the-quotient-index-dichotomy-needs-only-the-retained-data), from the pinned [quotient-index proof][index]. Its hypotheses are:

- normal canonical Gorenstein projective \(K\)-trivial \(W\), with the strict cohomology inherited from a smooth crepant source;
- ample Cartier \(A\), the Hilbert function (R1), and generation of \(2A\);
- exactly one cDV base point \(p\), with \(e(J)\le2\);
- a regular involution fixing the projective \(|A|\)-map, with rational quotient.

They have now all been supplied. The original reduced-exceptional proof used reducedness to establish \(e(J)\le2\) from its minor parameter ideal. Equation (R25) replaces that input. No later character or equivariant Riemann--Roch step of that lemma requires reduced \(B\).

The lemma says either \(b\le9\), or the equivariant germ at the base point has the form

\[
W:\ t^2+f(x,y,z)=0,\qquad
\sigma(x,y,z,t)=(-x,-y,-z,t),\qquad
f(-x,-y,-z)=f(x,y,z).
\tag{R26}
\]

For precision, its canonical character is negative because the quotient is rational with rational singularities. If the fiber character of \(A_p\) is positive, the descended polarization is Cartier, and the lemma's Hilbert-polynomial calculation gives a canonical Gorenstein Fano quotient of degree \(8b\le72\). If it is negative, the fixed support at \(p\) is isolated. The singular cDV cover then has three negative and one positive ambient tangent directions. Global invariant sections are odd in the three negative coordinates, so their base ideal lies in \((x,y,z)\). Multiplicity monotonicity and (R25) force the fixed-scheme length to be two; equivariant preparation gives (R26). The lemma's equivariant Euler-characteristic calculation excludes the hypothetical smooth negative-character cover.

This paragraph records the dependency and its scope. It is not a new proof of the cited singular Lefschetz theorem or of the canonical Gorenstein Fano classification.

Since we assumed \(b>9\), (R26) applies. Its quadratic part has rank at least two. If it had rank one, the even function \(f\) would begin in degree at least four. A general surface section would then have rank-one quadratic part and no residual cubic after completing the square. Such a surface is not Du Val: the \(A\)-type equations have quadratic rank at least two, while every rank-one \(D\) or \(E\) equation has a nonzero cubic transverse to the square. This elementary jet check uses the ADE equation list in [Reid][ade]. Therefore

\[
Q=\{t^2+f_2(x,y,z)=0\}\subset\mathbf P^3
\tag{R27}
\]

is a reduced quadric. It may be reducible or singular. No isolated-singularity assumption on \(W\) is needed.

## 7. The normalized blowup gives incompatible orders of the same ideal

Let \(\mathfrak m=\mathfrak m_{W,p}\). The cDV hypersurface has multiplicity two, so

\[
e(J)=e(\mathfrak m)=2,\qquad J\subseteq\mathfrak m.
\]

The local ring is formally equidimensional. Rees' multiplicity theorem, with exactly this hypothesis, yields

\[
\overline J=\overline{\mathfrak m}=\mathfrak m.
\tag{R28}
\]

The maximal ideal is integrally closed; a unit cannot satisfy an integral equation over it. This is the same Rees application as in [the earlier polarization proof](tangent-curve-polarization.md#the-normal-quadratic-blowup-and-its-exact-charge), whose reference states the precise criterion.

Blow up the ordinary maximal ideal at \(p\):

\[
\gamma:W'=\operatorname{Bl}_pW\longrightarrow W.
\]

Locally this is the strict transform of the multiplicity-two hypersurface in the blowup of its smooth four-dimensional ambient germ. It is a hypersurface, hence \(S_2\). At the generic point of every exceptional component, the quadratic equation (R27) is smooth, since that quadric is reduced. Thus \(W'\) is regular at these generic points. Away from the exceptional divisor it is the normal \(W\). Serre's criterion proves that \(W'\) is normal.

Consequently \(W'\) is already the normalized blowup of \(\mathfrak m\), and (R28) identifies it with the normalized blowup of \(J\). Its exceptional Cartier divisor \(E\) is the reduced quadric \(Q\), with

\[
J\mathcal O_{W'}=\mathfrak m\mathcal O_{W'}=\mathcal O_{W'}(-E).
\tag{R29}
\]

For the ideal equality, work where \(\mathfrak m\mathcal O_{W'}=(g)\). Since \(\mathfrak m\) is integral over \(J\), the generator \(g\) is integral over \(J\mathcal O_{W'}\). Dividing its integral equation by the corresponding power of \(g\) shows that \(1\) is integral over \(g^{-1}J\mathcal O_{W'}\). The constant term of that equation then makes this last ideal the unit ideal. Thus \(J\mathcal O_{W'}=(g)\), as claimed. Equality of integral closures is not being substituted for equality on an arbitrary birational model.

In particular every exceptional prime on \(W'\) has \(J\)-valuation one.

On the other hand, (R3) and (R11) give

\[
J\mathcal O_\Omega=\mathcal O_\Omega(-G)
=\mathcal O_\Omega(-2F).
\tag{R30}
\]

The universal property of the blowup, followed by normalization, gives a proper birational morphism

\[
\Omega\longrightarrow W'
\]

over \(W\). Normality of \(\Omega\) supplies the normalization factorization. By (R2), the only prime divisor on \(\Omega\) mapping to \(p\) is \(F\): the original fiber on \(Y\) is just the curve \(D\), and its ribbon blowup has exactly the one prime exceptional support in (R14).

A proper birational morphism between normal varieties is an isomorphism at the generic point of every divisor on the target. Choose an exceptional prime of \(W'\). Its strict transform on \(\Omega\) must therefore be \(F\), and its divisorial valuation must agree with that of \(F\). Equation (R29) gives order one for \(J\), whereas (R30) gives order two. This is impossible. If the quadric has two prime components, the same strict-transform argument already requires two exceptional prime divisors upstairs; the valuation contradiction works by choosing either one.

The argument does not require \(\Omega\to W'\) to be finite. The contradiction proves that \(b>9\) is impossible, establishing (R4).

## 8. Closing the smooth-support sector

Suppose all connected reductions of \(B\) are smooth, and consider a nonfibered example with \(b>49\). The corrected [small-incidence isolation theorem](tangent-small-incidence.md) forces \(B\) itself to be connected with exactly the positive-normal data (P1)--(P2): its reduced support is a \((1,-3)\)-curve, its two Hessian degrees are one, its transverse length equals \(b\), and each Hessian inverse has one section.

Residue concentration holds because \(b>9\). Sections 1--7 therefore give \(b\le9\), a contradiction. This proves (R5). The dependent and vanishing quadratic-jet sectors no longer require separate closure for this corollary. The [auxiliary ribbon-neighborhood calculation](tangent-ribbon-neighborhood.md) records independent local consequences of the actual base ideal, including \(I_B\subseteq I_R^2\), but none of them is needed to replace a missing step in the global contradiction above.

## Scope and verification boundary

The new conclusion concerns actual nodal common-point ideal kernels with the retained codimension-two, Hessian, source-cohomology and ample-model hypotheses. It gives no existence theorem for such a kernel on an arbitrary Calabi--Yau threefold. Connected reductions that are singular or reducible still require separate arguments. The unrestricted deformation-finiteness problem, the higher-type type-III conductor deficit, and the remaining uniform marked-flop problems are not settled.

The new mechanism depends on the full scheme \(R\), not on an assumed multiplicity-two singularity from a colength bound. The steps are explicit: actual sections identify the ribbon; its lci blowup gives a doubled exceptional valuation; a section-curve genus calculation forces degree two; the inherited index lemma forces a reduced quadratic tangent cone; and the normalized blowup then assigns a different order to the same full base ideal. No ambient formal linearization or realization of an abstract local algebra is assumed.

## References

[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[vertex]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-canonical-vertex.md
[index]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-quotient-index.md
[blowup]: https://stacks.math.columbia.edu/tag/0FVA
[castelnuovo]: https://www.numdam.org/item/AST_1993__218__187_0.pdf
[ade]: https://arxiv.org/abs/alg-geom/9602006

- [Stacks Project, Lemma 42.59.11][blowup], regular-immersion blowup and its projective normal-cone bundle. The center is the full lci ribbon.
- [D. Eisenbud, M. Green and J. Harris, *Higher Castelnuovo theory*, §1][castelnuovo], for the classical genus bound for irreducible nondegenerate curves. Only the explicit numerical value (R23) is used.
- [M. Reid, *Chapters on Algebraic Surfaces*][ade], for the Du Val equation list and its quadratic/cubic-jet consequence. The prior polarization note also links Reid's short dedicated ADE manuscript.
- Rees' multiplicity criterion, the equivariant quotient-index lemma and minimal-degree classification are cited with their hypotheses in [the earlier polarization note](tangent-curve-polarization.md). The source quotient-index argument was checked here specifically for its dependence on reducedness; this is not a new independent verification of all its external theorem inputs.

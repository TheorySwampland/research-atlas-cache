# Transposed ideal kernels give a bounded birational presentation of the source

Date: 2026-10-28 (Asia/Shanghai). Status: eighth-batch exploration, using the retained actual common-point kernel package and the established parameter-side bound. This note proves a new conditional **birational boundedness** statement for the source threefolds. It does not upgrade that conclusion to boundedness or to finitely many of the specified smooth deformation classes.

## 1. The new conclusion and its exact scope

Retain the actual setting of the pinned [common-point theorem][common] and [source-constraint theorem][constraint]. Thus \(X,Y\) are smooth connected projective strict Calabi--Yau threefolds, and

\[
\Phi=\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X)
\tag{D1}
\]

is an actual Fourier--Mukai equivalence. The projection \(\mathcal Z\to Y\) is a flat family of connected reduced nodal curves, smooth in general. Every member contains one fixed source point \(x_0\in X\). The full maximal-minor scheme \(B\subset Y\) at that point has codimension two. In particular, the retained conclusions include

\[
\begin{gathered}
E=N^\vee,\qquad L=\det N,\qquad
0\longrightarrow E\longrightarrow\mathcal O_Y^{\oplus3}
\longrightarrow I_B\otimes L\longrightarrow0,\\
L\text{ nef and big},\qquad |2L|\text{ free},\qquad
L|_B\simeq\mathcal O_B,\\
b=h^0(B,\mathcal O_B)=\chi(\mathcal O_B),\qquad
L^3=2b,\qquad h^0(Y,L)=b+2.
\end{gathered}
\tag{D2}
\]

All the additional upstream hypotheses needed to obtain the established alternative

\[
Y\text{ fibered}\quad\text{or}\quad b\le49
\tag{D3}
\]

remain in force when (D3) is invoked. The proof below itself only uses (D1)--(D2) and the explicit bound on \(b\).

**Theorem.** The source threefolds \(X\) in (D1)--(D2) with \(1\le b\le49\) form a birationally bounded collection. More precisely, there are finitely many projective families of integral varieties over finite-type complex bases such that every such \(X\) is birational to one of their fibers.

Consequently, the theorem applies whenever the actual parameter threefold \(Y\) is nonfibered. It also applies to fibered parameters for which the supplied \(b\) is at most 49. It does **not** cover the sources of fibered parameters with unbounded supplied \(L^3\), merely from the fact that the underlying fibered \(Y\)'s themselves are bounded.

For a fixed pair \((Y,L)\) and an upper bound on \(b\), the same proof gives only finitely many birational equivalence classes of actual sources. It does not count the smooth minimal models inside each such birational class.

The key intermediate statement is concrete. For a dense open \(U\subset X\), the transposed incidence curves \(D_x:=\mathcal Z_x\subset Y\) satisfy

\[
[D_x]\equiv L^2-[B],\qquad
\chi(\mathcal O_{D_x})=-b,\qquad
p_a(D_x)=b+1,\qquad
L\cdot D_x=2b.
\tag{D4}
\]

The cycle equality in (D4) is a numerical equality. No rational-equivalence equality between the classes of all fibers is needed. The family defines an open immersion of \(U\) into a three-dimensional irreducible component of a bounded relative Hilbert scheme. Moreover, \(U\) can be chosen to contain every codimension-one point of \(X\): its complement has dimension at most one. The transposed point objects are ordinary rank-one sheaves away from a finite set of common points; their only remaining non-ideal sheaf fibers have divisorial torsion.

## 2. The transpose of the ideal kernel is also an equivalence

Write \(P=I_{\mathcal Z}\), and let

\[
\Theta=\Phi_P^{X\to Y}:D^b(X)\longrightarrow D^b(Y)
\tag{D5}
\]

denote the transform using the **same** kernel, with its projections reversed. This functor is an equivalence. Here is the duality calculation, including the shifts.

For \(V=X,Y\), put \(\mathbb D_V=R\mathcal Hom_V(-,\mathcal O_V)\). Since both dimensions are three and both canonical bundles are trivial, the inverse of (D1) has kernel \(P^\vee[3]\), with the projections reversed. Grothendieck duality for the projection with fiber \(X\) gives

\[
\mathbb D_Y\circ\Phi^{-1}\circ\mathbb D_X
\simeq\Phi_P^{X\to Y}=\Theta.
\tag{D6}
\]

Indeed, dualizing the factor \(P^\vee[3]\) contributes \(P[-3]\), and the relative dualizing complex contributes \([3]\); the shifts cancel. The left side is a composite of two contravariant duality equivalences and one covariant equivalence, proving the assertion.

In particular,

\[
\Theta(\mathcal O_x)=Lj_x^*P=:A_x,
\qquad
\operatorname{Ext}^i_Y(A_x,A_{x'})
\simeq\operatorname{Ext}^i_X(\mathcal O_x,\mathcal O_{x'}).
\tag{D7}
\]

Thus distinct source points give nonisomorphic objects, and the Kodaira--Spencer map for the point family is an isomorphism

\[
T_xX\xrightarrow{\sim}\operatorname{Ext}^1_Y(A_x,A_x).
\tag{D8}
\]

This is a symmetry of the integral functor. It does not assert that \(\mathcal Z\to X\) is flat everywhere, or that its special fibers satisfy the original nodal common-point package.

## 3. The full transposed nonflat locus has dimension at most one

**Transposed-fiber lemma.** Let \(q:\mathcal Z\to X\) be the projection opposite to the original flat nodal family. Then \(\mathcal Z\) is an integral local complete intersection fourfold, and \(q\) is dominant. Define the closed subsets

\[
\Sigma=\{x\in X:\dim\mathcal Z_x\ge2\},\qquad
F=\{x\in X:\mathcal Z_x=Y\}.
\tag{D9a}
\]

The following assertions hold:

1. \(\dim\Sigma\le1\), and \(F\) is finite. The elements of \(F\) are exactly the source points belonging to every original curve.
2. For \(U=X\setminus\Sigma\), the morphism \(q\) is flat over \(U\), and every \(\mathcal Z_x\) is a pure one-dimensional local complete intersection in \(Y\). In particular \(U\) contains every codimension-one point of \(X\).
3. Every \(A_x=Lj_x^*P\) has cohomological amplitude contained in \([-1,0]\). If \(x\notin F\), it is an ordinary rank-one coherent sheaf \(M_x\). The original ideal sheaf \(P\), as a sheaf on \((X\setminus F)\times Y\), is flat over \(X\setminus F\).
4. For \(x\in U\), one has \(M_x=I_{\mathcal Z_x}\). For \(x\in\Sigma\setminus F\), the sheaf \(M_x\) has nonzero divisorial torsion. More precisely, the largest divisorial part of \(\mathcal Z_x\) is an effective Cartier divisor \(S_x\subset Y\), and there are a locally complete-intersection curve \(C_x\subset Y\), possibly empty, and an invertible sheaf \(T_x\) on \(S_x\) such that

\[
I_{\mathcal Z_x}=I_{C_x}(-S_x),\qquad
0\longrightarrow T_x\longrightarrow M_x
\longrightarrow I_{C_x}(-S_x)\longrightarrow0.
\tag{D9b}
\]

Here \(T_x\) is precisely the torsion subsheaf. In particular it has pure dimension two; no additional lower-dimensional torsion is being suppressed.

**Proof.** A smooth connected geometric curve is integral. The original family is flat and proper, and its general fibers are smooth and connected, so its geometric generic fiber is integral. Flatness over the integral \(Y\) then implies that \(\mathcal Z\) is integral; see [Stacks, Lemma 31.11.7][integral-flat]. Algebraically, flatness injects each affine coordinate ring into its tensor product with the function field of the base. The latter is a domain, so the former is a domain. This also explains why no vertical component or hidden nilpotent component can be inserted.

The nodal fibers are local complete intersections of codimension two in the smooth source threefold. Together with flatness, this makes \(\mathcal Z\hookrightarrow X\times Y\) a relative regular immersion of codimension two. Thus \(\mathcal Z\) is Cohen--Macaulay of dimension four. Dominance of \(q\) follows from (D7): if its proper closed image omitted a nonempty open subset of \(X\), all points in that open subset would transform to \(\mathcal O_Y\). Properness then also makes \(q\) surjective.

Upper semicontinuity of fiber dimension for the proper \(q\) makes \(\Sigma\) closed. Its generic fiber has dimension one, so \(\Sigma\ne X\). If an irreducible subset \(V\subset\Sigma\) had dimension at least two, the fiber-dimension inequality would give

\[
\dim q^{-1}(V)\ge\dim V+2\ge4.
\]

This contradicts the fact that \(q^{-1}(V)\) is a proper closed subset of the integral fourfold \(\mathcal Z\). Hence \(\dim\Sigma\le1\). A closed subscheme of the integral threefold \(Y\) has dimension three only if its defining ideal is zero. Consequently \(F=\{x:\dim\mathcal Z_x\ge3\}\). It is closed, and the same argument with \(\dim V+3\) shows that \(\dim F\le0\). Thus \(F\) is finite.

If \(x\notin\Sigma\), the fiber is nonempty and has dimension one. Locally it is cut out on the smooth \(Y\) by the restrictions \(a,b\) of the two regular equations of \(\mathcal Z\). The ideal \((a,b)\) has height two, so \(a,b\) is a regular sequence. Thus the fiber is a pure local complete-intersection curve. At closed points of this fiber, the Cohen--Macaulay total space has dimension four, the regular base has dimension three, and the fiber has dimension one. [Miracle flatness][miracle-flat] applies. The flat locus is open, and these neighborhoods cover every fiber over \(U\), so \(q\) is flat over \(U\).

Locally near \(\mathcal Z\), the ideal \(P\) has the Koszul presentation

\[
0\longrightarrow\mathcal O\xrightarrow{(-g,f)}
\mathcal O^{\oplus2}\longrightarrow P\longrightarrow0.
\tag{D9c}
\]

Its derived restriction to \(\{x\}\times Y\) is represented in degrees \(-1,0\) by

\[
R\xrightarrow{(-b,a)}R^{\oplus2},\qquad R=\mathcal O_{Y,y}.
\tag{D9d}
\]

The local ring \(R\) is a domain. When \(x\notin F\), the fiber ideal is not zero on any nonempty open subset of the integral \(Y\), so \(a,b\) cannot both vanish identically as elements of \(R\). The map in (D9d) is injective. This proves that \(A_x=M_x\) is a rank-one sheaf. It also proves \(\operatorname{Tor}_1^{\mathcal O_X}(P,k(x))=0\); the [local criterion for flatness][local-flat] proves flatness of \(P\) over \(X\setminus F\).

For \(x\notin\Sigma\), regularity of the pair \(a,b\) identifies the cokernel in (D9d) with the ideal \((a,b)\), giving

\[
A_x=I_{D_x},\qquad D_x:=\mathcal Z_x,\qquad x\in U.
\tag{D9}
\]

For the remaining case \(x\in\Sigma\setminus F\), use that regular local rings are factorial. Write

\[
a=h a',\qquad b=h b',\qquad\gcd(a',b')=1.
\tag{D9e}
\]

At a point on the divisorial part, \(h\) is a nonunit. The pair \((a',b')\) generates either the unit ideal or a height-two complete-intersection ideal. The natural map from the cokernel of (D9d) to \((a,b)\subset R\) has kernel

\[
\frac{R(-b',a')}{R(-h b',h a')}\simeq R/(h).
\tag{D9f}
\]

Its quotient is the torsion-free rank-one module \((a,b)=h(a',b')\). Therefore (D9f) is exactly the torsion submodule. The local gcd divisors glue to \(S_x\), the residual ideals \((a',b')\) glue to \(I_{C_x}\), and the kernels glue to an invertible \(\mathcal O_{S_x}\)-module \(T_x\). Each local module \(R/(h)\) is Cohen--Macaulay of dimension two. This proves (D9b) and the purity assertion. \(\square\)

The finite set \(F\) is exactly where the transposed point object ceases to be an ordinary sheaf: for \(x\in F\), both restricted equations vanish, and its two cohomology bundles are the conormal bundle at that constant section in degree zero and its determinant in degree minus one, as in (D10). Finiteness here is for each individual \(X\); it is not a uniform bound on \(\#F\), and it does not give the original \(x_0\)'s codimension-two gradient hypothesis or volume bound at every other common point.

Thus the distinction is precise: \(\mathcal O_{\mathcal Z}\) fails to be flat only above \(\Sigma\), whereas the ideal sheaf \(P\) remains flat over \(\Sigma\setminus F\) and acquires impure rank-one fibers there. Fixed numerical class or Hilbert polynomial of these impure sheaves does not establish their boundedness.

Neither connectedness nor nodality of the curves over \(U\) is needed. Their arithmetic genus below means \(1-\chi(\mathcal O_{D_x})\), without an added connectedness assumption.

## 4. The common-point object fixes the generic curve polynomial

At the original common point \(x_0\), the local Koszul calculation in [the pinned common-point theorem, equations (21)--(22)][common] gives

\[
\mathcal H^{-1}(A_{x_0})=\det E=L^{-1},\qquad
\mathcal H^0(A_{x_0})=E.
\tag{D10}
\]

This is not a splitting assertion. Nevertheless, its equality in the Grothendieck group is exact:

\[
[A_{x_0}]=[E]-[L^{-1}]
=3[\mathcal O_Y]-[I_B\otimes L]-[L^{-1}].
\tag{D11}
\]

The restrictions of the perfect kernel \(P\) to points of the connected \(X\) have constant numerical class. For example, after tensoring by any fixed vector bundle on \(Y\), proper perfect pushforward to \(X\) has locally constant Euler characteristic. Equivalently, the topological Chern character of the restriction is constant along paths in the connected complex manifold \(X\).

Taking the codimension-two Chern character in (D11) gives

\[
\operatorname{ch}_2(A_{x_0})=-L^2+[B].
\tag{D12}
\]

For \(x\in U\), equation (D9) gives \(\operatorname{ch}_2(A_x)=-[D_x]\), proving the first equality in (D4).

The Euler characteristic can be computed without choosing a representative of the degree-three Chern character. Strictness gives \(\chi(\mathcal O_Y)=0\). Nef-big vanishing and (D2) give \(\chi(L)=b+2\), while \(L|_B\simeq\mathcal O_B\) gives

\[
\chi(I_B\otimes L)=(b+2)-b=2.
\]

Therefore \(\chi(E)=-2\). Serre duality in dimension three gives \(\chi(L^{-1})=-(b+2)\), so

\[
\chi(A_{x_0})=-2+(b+2)=b.
\tag{D13}
\]

Constancy of Euler characteristic and (D9) imply

\[
\chi(\mathcal O_{D_x})
=\chi(\mathcal O_Y)-\chi(I_{D_x})=-b.
\tag{D14}
\]

Finally \(L\cdot[B]=0\), hence \(L\cdot D_x=L^3=2b\). This proves every assertion in (D4).

For any ample Cartier bundle \(H\) on \(Y\), effectiveness of the full curve cycle \([B]\) gives the useful inequality

\[
1\le H\cdot D_x=H\cdot L^2-H\cdot[B]\le H\cdot L^2.
\tag{D15}
\]

All generic multiplicities of \(B\) are retained in this inequality. Its validity does not require \(B\) to be reduced, irreducible or smooth.

## 5. Bounded pairs supply a uniform ample degree

An underlying bounded family of \(Y\)'s alone would not bound \(H\cdot L^2\) for arbitrary choices of \(L\). Here the actual generation and volume statements give more.

Choose a general smooth divisor \(D\in|2L|\), and put \(\Delta=D/2\). Then

\[
(Y,\Delta)\text{ is klt},\qquad
K_Y+\Delta\sim_{\mathbf Q}L\text{ is nef and big},\qquad
(K_Y+\Delta)^3=2b.
\tag{D16}
\]

[Martinelli--Schreieder--Tasin, Theorem 6][mst] applies in dimension three, with coefficient set \(\{1/2\}\), separately to each of the 49 possible volumes. It gives boundedness of the **pairs** \((Y,D)\), not only of their underlying varieties.

After finite stratification, these pairs occur in finitely many smooth projective families \(\mathcal Y\to T\) with relative Cartier divisors \(\mathcal D\). Choose a relatively very ample bundle \(H\) on each family. The intersection number

\[
H\cdot L^2=\tfrac14H\cdot D^2
\tag{D17}
\]

is constant on each connected stratum. Thus there is one finite integer \(K\) for all the chosen families such that \(H\cdot L^2\le K\). The existence of \(K\), rather than an effective value, is sufficient.

This step does not require a global choice of a square root of \(\mathcal O_{\mathcal Y}(\mathcal D)\). The numerical identity (D17) already supplies the needed uniform bound.

By (D14)--(D15), the Hilbert polynomial of every transposed curve is one of the finitely many polynomials

\[
P_{d,b}(n)=dn-b,
\qquad 1\le d\le K,\quad 1\le b\le49.
\tag{D18}
\]

The corresponding finite union of relative Hilbert schemes

\[
\mathscr H=\coprod_{d,b}
\operatorname{Hilb}^{P_{d,b}}(\mathcal Y/T)
\tag{D19}
\]

is projective over a finite-type base and is itself of finite type.

## 6. The source open set is an open Hilbert locus

Fix one actual kernel and its parameter \(Y\). The flat family over \(U\) defines

\[
j:U\longrightarrow\operatorname{Hilb}^{P_{d,b}}(Y).
\tag{D20}
\]

It is injective on geometric points by (D7): an isomorphism of ideal sheaves identifies their double-dual embeddings in \(\mathcal O_Y\) up to a scalar and therefore identifies their subschemes; conversely equal subschemes give equal transformed point objects. The same conclusion holds after extension of the ground field, because the equivalence and its convolution identities base change.

Here is a tangent-and-dimension proof of the required open immersion. It records more than a tangent injection. At \(x\in U\), write \(I=I_{D_x}\). Since \(D_x\) has codimension two and \(Y\) is smooth and connected,

\[
\operatorname{Hom}(I,I)=\operatorname{Hom}(I,\mathcal O_Y)=\mathbf C.
\]

The first equality also follows directly from the equivalence. Applying \(\operatorname{Hom}(I,-)\) to \(0\to I\to\mathcal O_Y\to\mathcal O_{D_x}\to0\) gives an injection

\[
T_{[D_x]}\operatorname{Hilb}(Y)
=\operatorname{Hom}(I,\mathcal O_{D_x})
\lhook\joinrel\longrightarrow\operatorname{Ext}^1(I,I).
\tag{D21}
\]

The reason is that \(\operatorname{Hom}(I,I)\to\operatorname{Hom}(I,\mathcal O_Y)\) is an isomorphism. The composite of the differential of (D20) with (D21) is precisely (D8), an isomorphism of three-dimensional spaces. Hence both maps in that composite are isomorphisms.

The map \(j\) is quasi-finite, and its image has dimension three. The Hilbert local ring at every image point consequently has Krull dimension at least three and embedding dimension exactly three. It is regular of dimension three. Thus both source and target are smooth of dimension three along the image, and \(j\) has invertible differential there. It is étale. An étale universally injective morphism is an open immersion. This proves the assertion.

There is also the usual moduli interpretation: rank-one torsion-free sheaves with fixed trivial determinant are ideal sheaves of subschemes of codimension at least two, and their fixed-determinant deformation functor is the Hilbert functor. The rank-one identification is used in [Thomas, Corollary 3.40][thomas], with fixed-determinant deformation theory developed in Section 3. Here \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), so fixing the determinant adds no infinitesimal choices or obstructions. The point-object deformation functor under \(\Theta\) is the smooth three-dimensional point functor of \(X\). The explicit argument (D21) avoids relying on a pointwise identification of moduli sets as a substitute for this deformation assertion.

Because \(U\) is irreducible and open in the Hilbert scheme along its image, its reduced closure is a three-dimensional irreducible component. It is projective and birational to \(X\).

## 7. Extracting finitely many families of birational representatives

Every such component occurs as a geometric fiber component of the single finite-type projective morphism (D19), for one of finitely many parameter families.

Geometric irreducible fiber components of a finite-type projective morphism form a bounded collection after finite stratification and finite covers. To see the point explicitly, work first over an integral base. After a finite extension of its function field, all components of the geometric generic fiber are defined and geometrically irreducible. Spread their reduced closures over the normalization of an open base. Shrink so that the closures are flat with geometrically integral fibers and together exhaust the fiber components. The needed generic persistence and component-count statements are [Stacks, Section 37.27][components]. Repeat on the lower-dimensional complement. Noetherian induction terminates, producing finitely many projective families of integral components.

Applying this construction to (D19) proves the theorem in Section 1. It proves **birational** boundedness of the actual smooth sources. The Hilbert components may be singular; a claim that each original \(X\) is a crepant resolution of one of these components is not part of the argument.

For a fixed \((Y,L)\), fix any ample \(H\). Equations (D15)--(D18) leave finitely many Hilbert polynomials and hence finitely many relevant Hilbert components. This proves the stated fixed-pair finiteness of birational classes without invoking a general Fourier--Mukai partner-finiteness conjecture.

## 8. Why this does not yet give finitely many smooth deformation classes of sources

There are two distinct gaps, and neither is removed by countability.

First, a smooth projective variety birational to one of the bounded Hilbert components need not carry a nef-big Cartier bundle of uniformly bounded cube. Pulling an ample bundle back through a rational birational correspondence gives a movable class on a smooth minimal model; it is not automatically nef on the original \(X\). The relative crepant-model theorem in the preceding boundedness note applies to morphisms to its specified ample targets, not to arbitrary birational models of the new Hilbert components.

Second, one bounded inverse point object is insufficient to place the whole source in a finite-type moduli space of objects. The scalar-rigidified moduli space of simple perfect complexes can be nonseparated. Different proper open point loci can share a common open neighborhood and give different birational compactifications. The common-point object does not specify a compactification by itself.

The actual common-point objects are bounded in the present \(b\le49\) sector. One can strengthen the bounded pair construction to bounded \((Y,L)\) by taking square roots of \(\mathcal O(D)\): after finite smooth strata, \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\) makes the relative Picard space étale, and the square-root classes, when nonempty, form finite étale torsors under the finite group of two-torsion line bundles. Taking finitely many further finite-type étale charts realizes the relevant universal line bundles; no globally trivial Picard gerbe is assumed. The three gradient sections lie in finite-dimensional relative spaces of sections of \(L\); their kernel in (D2), after flattening, gives a bounded family of bundles \(E\). Moreover, the triangle

\[
E[1]\longrightarrow F_{x_0}\longrightarrow\mathcal O_Y
\xrightarrow{\alpha}E[2]
\tag{D22}
\]

has \(\dim H^2(E)=1\) and \(\alpha\ne0\), so its nonzero extension is unique up to isomorphism for the chosen \(E\). This bounded distinguished-object statement is useful, but it does not bound the objects associated to **all** points of \(X\).

The lemma in Section 3 now localizes the unbounded part of a possible whole point family: the Hilbert construction covers \(X\setminus\Sigma\), where \(\dim\Sigma\le1\). On \(\Sigma\setminus F\), the missing objects are the impure rank-one sheaves (D9b); at the finite common-point set \(F\), they are two-term complexes. Only the selected common-point object was uniformly bounded above. The lemma supplies neither a uniform bound on all common-point presentations nor bounds on the divisors and torsion sheaves in (D9b).

The pinned [relative generator-finiteness theorem][relative-generator] already supplies an exact sufficient upgrade. For a bounded parameter family with a fixed relative generator \(G\), it requires

\[
\max_{x\in X}\sum_j
\dim\operatorname{Ext}^j_Y\bigl(G,\Theta(\mathcal O_x)\bigr)
\le C
\tag{D23}
\]

uniformly for a suitable equivalence. Its conclusion is finiteness for precisely the smooth projective deformation relation of the problem. The theorem above bounds generic ideal-sheaf objects, and the construction (D22) bounds the distinguished common-point object. It does not control every special transposed fiber and therefore does not prove (D23).

The pinned [bounded-pair generator theorem][pair-generator] proves a uniform optimized bound when **both** families of varieties are already bounded. Applying it with the present \(X\)'s would assume the missing conclusion. It cannot be used in the reverse direction from a bounded family of \(Y\)'s alone.

## 9. What the general partner theorems actually provide

The following primary results delimit the general shortcut. None replaces the actual-kernel argument above.

| Input | Exact useful conclusion | Missing step here |
| --- | --- | --- |
| [Anel--Toën, Theorem 0.3 / Corollary 7.1][anel] | A fixed complex linear derived category has at most countably many smooth projective geometric realizations, up to isomorphism. Their Theorem 0.2 gives countability inside a finite-type miniversal family. | Countability is not finiteness or quasi-compactness. Allowing a bounded family of categories does not repair the gap. |
| [Favero, Theorem 1][favero] | Finiteness follows under two extra conditions on the cohomological autoequivalence representation: its kernel is \(2\mathbf Z\times\operatorname{Aut}^0\ltimes\operatorname{Pic}^0\), and its image has finitely many conjugacy classes of maximal unipotent subgroups; arithmeticity gives the latter condition. This yields the abelian-variety result. | Neither representation hypothesis has been established for these strict CY threefolds. |
| [Bridgeland--Maciocia, Corollary 1.2][bm], including the K3 result recalled in [Huybrechts, Remark 10.11][huybrechts] | A fixed smooth minimal complex projective surface has finitely many Fourier--Mukai partners. In the K3 case the proof uses its weight-two Hodge lattice and the derived Torelli theorem. | This is a surface theorem; it is not a threefold partner-finiteness theorem. |
| [Morimura, Proposition 3.3 and Theorem 4.1][morimura] | A specified equivalence between strict Calabi--Yau manifolds of dimension greater than two extends over common algebraic versal deformations, after the stated local shrinking. | Local deformation of a pair does not give global proper specialization of all partners or a uniform bound on all point objects. The pinned relative-generator note already uses the valid local consequence. |

General smooth-projective partner finiteness is false: [Lesieutre's theorem][lesieutre] constructs infinitely many nonisomorphic derived-equivalent rational threefolds by blowing up eight-point configurations in \(\mathbf P^3\). These are not strict Calabi--Yau examples and do not prove infinitely many smooth deformation classes. Their role here is only to prevent an appeal to an unrestricted partner-finiteness theorem.

The relevant derived invariants were already isolated in the pinned [derived-moduli criterion][derived-criterion]. Strictness and both Hodge numbers are preserved. A Fourier--Mukai equivalence preserves the polarized integral Hodge structure on \(H^3/\mathrm{tors}\) in this threefold setting; it also preserves the finite torsion subgroup of topological \(K^1\), which controls the possible abelianizations of the fundamental group and Brauer groups. Consequently the bounded parameter sector already forces finitely many Hodge-number pairs and bounded abelian torsion possibilities for its sources. These data do not supply a bounded ample selector on the source or control its cup-product cubic and nef cone.

The pinned criterion also proves that, for one fixed strict source, every allowed smooth deformation class contains only finitely many partners. Thus even replacing ordinary partner finiteness by finiteness of their smooth deformation classes is not an automatic weaker bridge in a fixed category. The present note makes no new claim of unconditional partner finiteness.

## 10. Resulting research target

The new result replaces an arbitrary derived-equivalent source by a bounded **birational presentation** when the actual supplied parameter volume is bounded. Its proof uses the full ideal-kernel geometry, the common-point Koszul class, and the positivity of the full exceptional curve cycle. A general derived equivalence has none of these three inputs automatically.

A further advance can now take either of two concrete forms: control the smooth minimal models of these particular Hilbert components, or bound the entire transposed point family as in (D23). The latter has been reduced to the impure sheaves on \(\Sigma\setminus F\), a locus of dimension at most one, and the two-term objects at the finite common-point set. Sources paired only with fibered parameters of unbounded supplied volume require an additional argument before even this presentation applies. No universal kernel-existence mechanism or unrestricted CY threefold finiteness assertion follows.

## References and primary checks

[common]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-curve-kernel-common-point.md
[constraint]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[relative-generator]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md
[pair-generator]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-bounded-pair-generator-uniformity.md
[derived-criterion]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-counterexample-construction.md
[mst]: https://arxiv.org/pdf/1610.08932
[thomas]: https://arxiv.org/pdf/math/9806111
[components]: https://stacks.math.columbia.edu/tag/0553
[integral-flat]: https://stacks.math.columbia.edu/tag/0BCM
[miracle-flat]: https://stacks.math.columbia.edu/tag/00R4
[local-flat]: https://stacks.math.columbia.edu/tag/00MK
[anel]: https://arxiv.org/pdf/math/0611545
[favero]: https://arxiv.org/pdf/0712.0201
[bm]: https://arxiv.org/pdf/1909.08968
[huybrechts]: https://homepage.mi-ras.ru/~akuznet/homalg/Huybrechts_Fourier-Mukai_transforms.pdf
[morimura]: https://arxiv.org/pdf/2203.04901
[lesieutre]: https://arxiv.org/pdf/1311.0056

- MST, arXiv:1610.08932v5, Theorem 6, printed p. 3: the theorem bounds klt pairs of fixed dimension, fixed nef-big adjoint volume and coefficients in a DCC subset of \([0,1)\cap\mathbf Q\). The bounded-pair conclusion, not merely Corollary 10 for underlying varieties, is used in (D16)--(D17).
- Thomas, arXiv:math/9806111v4, Section 3 and Corollary 3.40, printed p. 26: the rank-one fixed-determinant interpretation of Hilbert schemes and the accompanying deformation theory. The independent tangent-and-dimension argument (D21) establishes the open immersion needed here.
- Stacks, Section 37.27, especially Lemmas 37.27.5--37.27.7: generic persistence and constructibility of geometric irreducible fiber components.
- Stacks, Lemmas 31.11.7, 10.128.1 and 10.99.7: flatness over an integral base with integral generic fiber; miracle flatness with the regular-base, Cohen--Macaulay-total-space and dimension hypotheses; and the local Tor criterion for flatness. These are used only for the transposed-fiber lemma.
- Anel--Toën, arXiv:math/0611545v3, Theorems 0.2--0.3, printed pp. 2--3; Favero, arXiv:0712.0201v3, Theorem 1, printed pp. 1--2; Lesieutre, arXiv:1311.0056v1, main theorem, printed p. 1; Morimura, arXiv:2203.04901v1, Theorem 1.1 and the stated versal-family construction: the exact dimensions and additional hypotheses were checked rather than extrapolated from the titles.
- Bridgeland--Maciocia, *Complex surfaces with equivalent derived categories*, Math. Z. 236 (2001), 677--697; the author-uploaded arXiv:1909.08968v1, Theorem 1.1 and Corollary 1.2, printed p. 2, provide the directly checked primary statement for the surface-finiteness entry. The Huybrechts reference records the familiar K3 specialization; it is not used as a threefold theorem.

The retained upstream actual-kernel package is an input to this continuation. The new deductions are the transposed-fiber structure, the fixed numerical curve class, and the bounded birational presentation; no independent audit of the upstream package is claimed.

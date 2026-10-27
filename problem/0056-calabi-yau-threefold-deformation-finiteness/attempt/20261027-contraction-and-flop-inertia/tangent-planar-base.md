# A locally planar full base and the polarization bound

Date: 2026-10-28 (Asia/Shanghai). Status: sixth-batch proposed deduction in the retained actual common-point kernel setting, pending independent mathematical review. The companion [full-base theorem](tangent-full-base.md) now obtains the general bounded/fibered conclusion without planarity. This note retains an independent explicit blowup proof and the stronger bound \(b\le9\) for planar bases nonreduced along every component. Reducible supports are allowed. Neither result establishes kernel existence for arbitrary Calabi--Yau threefolds.

Seventh-batch continuation: [full base as contraction fiber](tangent-fiber-base.md) proves that for \(b>9\) the canonical full base must be a reduced nodal rational chain. Consequently any nonreduced or nonplanar full base already forces \(b\le9,\ L^3\le18\), without an initial planarity or nonfibered hypothesis. The explicit planar blowup below remains useful independently.

## Result and precise scope

Keep the actual common-point setup and its canonical ample model

\[
\varphi:Y\longrightarrow W,\qquad L=\varphi^*A.
\]

In particular, \(Y\) is smooth projective with trivial canonical bundle and \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\); \(W\) is normal canonical Gorenstein with \(K_W\simeq\mathcal O_W\) and the corresponding cohomology; \(\varphi\) is crepant; \(A\) is ample Cartier; and

\[
A^3=L^3=2b,\qquad
h^0(W,kA)=\frac b3k^3+\left(\frac{2b}3+2\right)k
\quad(k>0),\qquad |2A|\text{ is free}.
\tag{PB1}
\]

For \(b>9\), the actual trace package supplies a residue-selected connected component \(B_0\) of the full minor scheme \(B\). Write

\[
A_0=H^0(B_0,\mathcal O_{B_0}),\qquad
\mathfrak n=\operatorname{rad} A_0.
\]

The algebra \(A_0\) is local with residue field \(\mathbf C\), and \(H^1(\mathcal O_{B_0})=0\). The full base scheme of \(|L|\) is

\[
R=\operatorname{Spec}_{B_0}
\bigl(\mathcal O_{B_0}/\mathfrak n\mathcal O_{B_0}\bigr).
\tag{PB2}
\]

It satisfies \(L|_R=\mathcal O_R\), and its reduced support is the entire reduced fiber of \(\varphi\) over the unique cDV base point \(p\in W\). If \(J\) is the full base ideal on \(W\), then

\[
J\mathcal O_Y=I_R.
\tag{PB3}
\]

The equality (PB3) follows from the three actual minor sections generating \(I_B L\), together with the exact restriction image \(\ker\ell\): its image on \(B_0\) is \(\mathfrak n\), and it contains the unit on every other connected factor. This is the same full-ideal argument as in [the ribbon-base note](tangent-ribbon-base.md#1-the-canonical-ribbon-is-the-actual-base-scheme).

We impose the following explicit local hypothesis:

> **Planar full base.** At every closed point of \(R\), its actual embedded ideal in the smooth threefold has analytic coordinates \((x,y,z)\) in which
> \[
> I_R=(z,f(x,y)),\qquad 0\ne f\in\mathbf C\{x,y\}.
> \tag{PB4}
> \]

The function \(f\) may be reducible or have repeated factors. Equivalently, the full base is a locally planar Cohen--Macaulay curve embedded in \(Y\). Cohen--Macaulayness is automatic by the strengthened lemma below, so the additional condition is precisely embedding dimension at most two everywhere. Requiring only that its *reduction* be planar would be weaker and is not sufficient here.

**Planar-base theorem.** Under (PB1)--(PB4),

\[
\boxed{Y\text{ admits a nontrivial fibration, or }
b\le49\text{ and }L^3\le98.}
\tag{PB5}
\]

If, in addition, \(R\) is generically nonreduced on **every** irreducible component, then the stronger conclusion is

\[
\boxed{b\le9,\qquad L^3\le18.}
\tag{PB6}
\]

The second statement does not require a nonfibered assumption. The first includes a reduced nodal rational tree as the full base, with no restriction on its number of irreducible components. It also includes nonreduced planar bases on reducible trees. The statement is conditional on the actual full ideal (PB3), not a construction or realizability assertion for every such abstract curve.

## 1. The full base always has one global function

The following elementary fact is useful without any planarity assumption.

**Lemma.** Let \(B_0\) be a nonempty connected proper scheme of dimension one over \(\mathbf C\), with \(H^1(\mathcal O_{B_0})=0\), and let \(A_0=H^0(\mathcal O_{B_0})\) be local. If \(R\) is the quotient in (PB2), then

\[
\boxed{H^0(R,\mathcal O_R)=\mathbf C,\qquad
H^1(R,\mathcal O_R)=0,\qquad\chi(\mathcal O_R)=1.}
\tag{PB7}
\]

**Proof.** Choose a finite vector-space generating set of \(\mathfrak n\). The ideal \(\mathcal K=\mathfrak n\mathcal O_{B_0}\) is a quotient of \(\mathcal O_{B_0}^{\oplus s}\). If \(\mathcal V\) is the kernel, then

\[
H^1(\mathcal O_{B_0})^{\oplus s}=0,
\qquad H^2(\mathcal V)=0,
\]

so \(H^1(\mathcal K)=0\). The sequence

\[
0\longrightarrow\mathcal K\longrightarrow\mathcal O_{B_0}
\longrightarrow\mathcal O_R\longrightarrow0
\]

therefore makes \(A_0\to H^0(\mathcal O_R)\) surjective. Its kernel contains \(\mathfrak n\), while \(R\) is nonempty because \(\mathfrak n\) is nilpotent. The kernel cannot contain the unit, so it equals \(\mathfrak n\). This proves the first assertion. The same sequence and \(H^2(\mathcal K)=0\) give the second. No flatness of \(B_0\to\operatorname{Spec}A_0\), cohomological base-change theorem or retraction to its reduction was used. \(\square\)

In the actual setup the lemma also implies that \(R\) is Cohen--Macaulay. Its support is the pure one-dimensional support of \(B_0\). Any nonzero finite-support subsheaf of \(\mathcal O_R\) would provide a nonzero element of \(H^0(\mathcal O_R)=\mathbf C\) vanishing outside finitely many points, which is impossible. Thus there are no embedded points. The full proof and its subsequent universal socle bound are in [the full-base note](tangent-full-base.md#1-canonical-closed-fibers-have-genus-zero-and-no-embedded-points).

The arithmetic genus is therefore zero even for a nonreduced or reducible full base. The lemma does not prove local planarity.

## 2. Planarity gives a canonical blowup

Under (PB4), \(R\subset Y\) is a regular immersion of codimension two. Let

\[
\beta:\Omega=\operatorname{Bl}_R Y\longrightarrow Y,
\qquad I_R\mathcal O_\Omega=\mathcal O_\Omega(-G).
\tag{PB8}
\]

For the ideal \((z,f(x,y))\), the two blowup charts are

\[
z=s f(x,y),\qquad tz=f(x,y).
\tag{PB9}
\]

The first chart is smooth, with coordinates \((x,y,s)\). The second is a hypersurface in four smooth coordinates. If \(f\) has a nonzero linear term, it is smooth as well. Otherwise it is a \(cA_{m-1}\) hypersurface, where \(m=\operatorname{ord} f\). One can see the Du Val slice directly: choose a general linear relation between \(x\) and \(y\) on which the order of \(f\) is \(m\); the slice is analytically \(tz=x^m\) after absorbing a unit. These \(cA\) hypersurfaces are normal Gorenstein canonical even when \(f\) is nonreduced and their singular locus is a curve. The explicit class \(uv=f(x,y)\) and the inclusion of cDV in Gorenstein canonical singularities are recorded in [Wemyss, §§2.2 and 6][cdv], with Reid's original references.

For an elementary normality check, the hypersurface singular locus lies in

\[
t=z=0,\qquad f=f_x=f_y=0.
\]

It has dimension at most one, including when \(f\) has repeated factors. The hypersurface is a domain, satisfies \(S_2\), and is regular in codimension one. Thus the blowup is normal. Its canonical singularities are rational, and its singular locus has dimension at most one.

Use the fixed nowhere vanishing volume form of \(Y\). On the first chart,

\[
dx\wedge dy\wedge dz
=f(x,y)\,dx\wedge dy\wedge ds.
\]

Every exceptional prime meets this chart: the exceptional divisor of a regular immersion is the projective normal-cone bundle over \(R\). Hence the order calculation determines the full canonical divisor:

\[
\boxed{K_\Omega=G.}
\tag{PB10}
\]

This retains the full multiplicity of \(f\). In particular it does not replace the possibly nonreduced exceptional Cartier divisor by its reduction.

## 3. The exact intersection numbers use the full base

By (PB7), \(\chi(\mathcal O_R)=1\). Since \(R\) is lci and \(K_Y\) is trivial, adjunction gives

\[
\det N_{R/Y}\simeq\omega_R,\qquad
\deg\omega_R=-2\chi(\mathcal O_R)=-2.
\]

The regular-immersion blowup formula, including its scheme multiplicities, gives

\[
G^3=-\deg N_{R/Y}=2.
\tag{PB11}
\]

Indeed \(G=\mathbf P_R(I_R/I_R^2)\), with \(\mathcal O_G(G)=\mathcal O_G(-1)\); the projective-bundle formula is valid on this nonreduced base. See [Stacks, Lemma 42.59.11][blowup] for the normal-cone bundle. Degree on a Cohen--Macaulay curve is taken in the Riemann--Roch sense, or equivalently against its full fundamental cycle.

Put

\[
M=\beta^*L-G.
\tag{PB12}
\]

Because \(I_R\) is the *full* base ideal, \(M\) is globally generated and

\[
h^0(\Omega,M)=h^0(Y,L)=b+2.
\]

All mixed intersections of \(\beta^*L\) and positive powers of \(G\) vanish, since \(L|_R\) is trivial. Therefore

\[
\boxed{M^3=2b-2,\qquad M^2G=2.}
\tag{PB13}
\]

Assume \(b>9\). Then \(M\) is nef and big, and its morphism has a nondegenerate three-dimensional image

\[
h:\Omega\longrightarrow Z\subset\mathbf P^{b+1}.
\]

If its generic degree is \(n\), the minimum-degree inequality gives

\[
2b-2=n\deg Z\ge n(b-1),\qquad n\in\{1,2\}.
\tag{PB14}
\]

## 4. Sectional genus forces the degree-two map

Intersect two general members of \(|M|\) to obtain \(C_M\). They have no common zero on the fixed at most one-dimensional singular locus of \(\Omega\), and Bertini on the smooth locus makes \(C_M\) smooth.

It is connected, and the complete restriction of \(M\) has the expected dimension. Here are the relevant vanishings, so no connectedness or completeness assertion is hidden. Kawamata--Viehweg vanishing on the canonical Gorenstein \(\Omega\), together with Serre duality, gives

\[
H^i(\Omega,-kM)=0\quad(0\le i\le2,\ k>0).
\]

Also \(H^1(\mathcal O_\Omega)=0\), by rational singularities and birational invariance from \(Y\). The untwisted Koszul sequence of \(C_M\) gives \(H^0(\mathcal O_{C_M})=\mathbf C\). Its twist by \(M\) gives

\[
h^0(I_{C_M}M)=2,\qquad H^1(I_{C_M}M)=0,
\qquad h^0(C_M,M|_{C_M})=b.
\tag{PB15}
\]

Thus \(C_M\) is smooth integral and its image spans \(\mathbf P^{b-1}\). Adjunction, (PB10), and (PB13) yield

\[
\boxed{g(C_M)=2b,\qquad\deg M|_{C_M}=2b-2.}
\tag{PB16}
\]

If \(n=1\), a general \(C_M\) maps birationally onto an integral nondegenerate curve of degree \(2b-2\) in \(\mathbf P^{b-1}\). Castelnuovo gives

\[
g(C_M)\le\pi(2b-2,b-1)=b
\]

for \(b\ge4\), contradicting (PB16). This is the classical genus bound recalled in [Eisenbud--Green--Harris, §1][castelnuovo]. Consequently

\[
\boxed{n=2,\qquad\deg Z=b-1.}
\tag{PB17}
\]

No numerical three-connectedness assertion for the source tangent curve is used. The smooth section \(C_M\) belongs to the blowup of the full base, a different model from the original blowup of the full minor scheme.

## 5. The inherited quotient and branch argument now applies

Three general global sections of \(A\) form a parameter reduction of the \(\mathfrak m_p\)-primary full base ideal \(J\). Their total intersection is \(2b\), and the moving intersection is \(M^3=2b-2\). Since \(W\) is Cohen--Macaulay,

\[
\boxed{e(J)=2.}
\tag{PB18}
\]

The quadratic extension supplied by (PB17) gives a birational involution of \(Y\). It is an isomorphism in codimension one by comparison of its holomorphic volume form on a common resolution, preserves \(L\), and therefore acts on the section ring. It descends to a regular involution of \(W\); its quotient is rational because the minimal-degree image \(Z\) is rational.

These are exactly the data required by [the quotient-index dichotomy](tangent-curve-polarization.md#the-quotient-index-dichotomy-needs-only-the-retained-data): the numerical package (PB1), the unique cDV base point, \(e(J)\le2\), the regular involution fixing the projective \(|A|\)-map, and a rational quotient. If its Cartier alternative occurs, it already gives \(b\le9\).

Otherwise its equivariant cDV form has a reduced quadratic tangent cone. Rees' multiplicity theorem identifies \(\overline J=\mathfrak m_p\). The ordinary blowup

\[
\gamma:W'=\operatorname{Bl}_pW\longrightarrow W
\]

is normal, its exceptional divisor \(E_p\) is a reduced quadric, and

\[
J\mathcal O_{W'}=\mathcal O_{W'}(-E_p),\qquad
K_{W'}=E_p,\qquad E_p^3=2.
\tag{PB19}
\]

All of these implications were proved with their hypotheses in [the polarization note](tangent-curve-polarization.md#the-normal-quadratic-blowup-and-its-exact-charge); they do not require the original \(B\) to be reduced. The ideal equality, rather than just equality of integral closures, is also justified explicitly in [the ribbon proof, §7](tangent-ribbon-base.md#7-the-normalized-blowup-gives-incompatible-orders-of-the-same-ideal).

The Stein double cover of the minimal-degree image then has an effective even divisor \(\Delta\), of hyperplane degree two, and reduced branch divisor

\[
R_{\mathrm{br}}\sim-2K_Z+\Delta,
\qquad
\left(Z,\frac{R_{\mathrm{br}}-\Delta}{2}\right)\text{ klt}.
\tag{PB20}
\]

The klt subpair follows from the volume-form discrepancies on the original smooth \(Y\), so it does not require a new singularity assertion about \(W'\). The [existing minimal-image branch bound](tangent-curve-polarization.md#completion-of-the-branch-bound) gives either a nontrivial fibration or \(b\le49\). In the smooth-scroll case its descent uses the connected reduced quadric on \(W'\), not the number of components of \(R\). This completes (PB5).

This section reuses the precisely stated upstream quotient-index and branch theorems. It is not an independent reproof of their singular Lefschetz, Fano-classification or scroll-discrepancy inputs. The new contribution is that (PB7) and (PB4) supply their degree-two and multiplicity inputs for reducible full bases.

## 6. Nonreduced generic multiplicities give a stronger obstruction

Let \(D_j\) be the irreducible components of \(R_{\mathrm{red}}\), and \(m_j\) the generic multiplicities of \(R\) along them. Near the generic point of \(D_j\), planarity gives

\[
I_R=(z,u^{m_j}).
\]

The first blowup chart is \(z=s u^{m_j}\), so the corresponding prime exceptional divisor \(F_j\) has

\[
\operatorname{ord}_{F_j}(J)=m_j.
\tag{PB21}
\]

There are no other exceptional primes of \(\beta\): its exceptional divisor is the projective normal-cone bundle of a regular immersion, hence has one prime support over each \(D_j\). Nor is there an original divisor on \(Y\) over \(p\), since that fiber has dimension one. Thus these are all primes on \(\Omega\) mapping to \(p\).

For \(b>9\), (PB19) and the universal property of the normalized blowup give a proper birational morphism \(\Omega\to W'\) over \(W\). A target exceptional prime has a strict transform which is one of the \(F_j\), and the two normal models have the same valuation at its generic point. Every target exceptional prime in (PB19) has \(J\)-order one. Therefore at least one \(m_j\) equals one.

If every \(m_j\ge2\), this is impossible, proving (PB6). More precisely, if the tangent quadric has two distinct prime components, their strict transforms require at least two distinct multiplicity-one components of the full base. We do not claim that all remaining \(F_j\) must dominate a divisor on \(W'\); some may be exceptional for \(\Omega\to W'\).

The earlier split \(\mathcal O_{\mathbf P^1}(-1)\)-ribbon is the special case of one component with \(m_1=2\). The argument now permits reducible planar full bases and arbitrary generic multiplicities.

## 7. Relation to the general full-base theorem

The full-base quotient always has (PB7) and is Cohen--Macaulay, but this does not show that it always satisfies (PB4). Even if every reduced component is a smooth rational curve and the component--singular-point incidence graph is a tree, a spatial triple point has embedding dimension three; nonreduced thickenings can also have embedding dimension three at nodes or smooth support points.

The companion [full-base theorem](tangent-full-base.md) removes this condition for the general bounded/fibered conclusion. Its universal socle estimate gives a colength bound; Lech's inequality makes an arbitrary smooth principalization big; and smooth sectional Clifford plus Castelnuovo supply the required double map. It does not assert local planarity or normality of an arbitrary raw blowup.

The present note remains useful for the stronger conclusion (PB6), which follows directly from the explicit divisor orders and requires only \(b>9\), rather than the general argument's initial \(b>30\) bigness step. The [rational-tree note](tangent-rational-tree.md) retains independent constraints on the original tangent graph. The universal deformation-finiteness problem remains open because existence of the actual kernel or another bounded selector has not been proved for all Calabi--Yau threefolds.

## References and checks

[cdv]: https://arxiv.org/pdf/2103.16990
[blowup]: https://stacks.math.columbia.edu/tag/0FVA
[castelnuovo]: https://www.numdam.org/item/AST_1993__218__187_0.pdf

- M. Reid, *Minimal models of canonical 3-folds*, Adv. Stud. Pure Math. 1 (1983), 131--180, for cDV and canonical singularities; the exact \(uv=f(x,y)\) statement, including repeated factors, and the canonical/rational implications are recorded in [M. Wemyss, *A lockdown survey on cDV singularities*, §§2.2 and 6][cdv]. Only these local facts are used from that reference.
- [Stacks Project, Lemma 42.59.11][blowup], for the exceptional projective normal-cone bundle of a regular immersion.
- [D. Eisenbud, M. Green and J. Harris, *Higher Castelnuovo theory*, §1][castelnuovo], for the classical irreducible-curve genus bound, with the same numerical substitution as in the fifth-batch ribbon proof.
- [Polarization](tangent-curve-polarization.md) and [ribbon base](tangent-ribbon-base.md) state the retained quotient-index, multiplicity and branch dependencies. The proof checks their new inputs rather than claiming a fresh audit of the entire source program.

The local chart calculation, the global-function lemma, the scheme multiplicities in the intersection formula and the ordinary-blowup valuation comparison are explicit above. No numerical experiment or formal ambient splitting is used as a substitute for these arguments.

# The natural vertex quotient identifies the full base with a contraction fiber

Date: 2026-10-28 (Asia/Shanghai). Status: seventh-batch proposed deductions in the retained actual nodal codimension-two common-point ideal-kernel setting. The key natural-map identity was checked against the pinned canonical-vertex proof. These results do not establish the existence of such a kernel on an arbitrary Calabi--Yau threefold.

## 1. Retained setting and new conclusions

Use the actual kernel and its canonical ample model, with exactly the upstream hypotheses of [the full-base theorem](tangent-full-base.md). Thus

\[
\varphi:Y\longrightarrow W,\qquad L=\varphi^*A,
\tag{K1}
\]

where \(Y\) is a smooth connected projective strict Calabi--Yau threefold, \(W\) is normal Gorenstein canonical, \(K_Y=\varphi^*K_W\), \(R\varphi_*\mathcal O_Y=\mathcal O_W\), and \(A\) is ample Cartier. The actual three gradient-minor sections define a codimension-two lci curve

\[
B=\coprod_i B_i\subset Y
\]

and a zero-dimensional parameter complete intersection \(T\subset W\), with

\[
B=Y\times_W T
\tag{K2}
\]

scheme-theoretically. Each \(B_i\) has \(H^1(\mathcal O_{B_i})=0\); its reduced support is the whole one-dimensional fiber over \(p_i=\varphi(B_i)\). Each \(p_i\) is cDV. Put

\[
A_i=H^0(B_i,\mathcal O_{B_i}),\qquad
\mathfrak n_i=\operatorname{rad} A_i,\qquad
b_i=\dim_{\mathbf C} A_i,\qquad b=\sum_i b_i.
\]

The supplied polarization satisfies

\[
A^3=L^3=2b,\qquad h^0(W,A)=b+2,
\tag{K3}
\]

with the full Hilbert polynomial and generation of \(2A\) retained as in the earlier notes. For \(b>9\), the actual trace is residue evaluation on one connected factor \(A_0\), and the full base ideal \(J\) of \(|A|\) is supported at the unique point \(p=p_0\).

The additional input used here is already an explicit part of the pinned source, not a new existence assumption. Let

\[
P_i=\mathcal O_{W,p_i},\qquad I_i\subset P_i
\]

be the ideal of the three actual minor sections in a local frame. The canonical-vertex calculation proves

\[
0\longrightarrow A_i^*\longrightarrow P_i/I_i
\xrightarrow{\rho_i}A_i\longrightarrow0,
\tag{K4}
\]

and expressly identifies \(\rho_i\) with the **natural algebra map** obtained by restricting functions to \(B_i=V(I_i\mathcal O_Y)\). This naturality is essential. An unrelated abstract square-zero extension would not suffice.

The conclusions are as follows.

1. For every connected factor, its canonical closed fiber is the entire scheme-theoretic contraction fiber:
   \[
   \boxed{Q_i:=B_i/\mathfrak n_i\mathcal O_{B_i}
   =Y\times_W\operatorname{Spec}k(p_i).}
   \tag{K5}
   \]
2. In the concentrated-residue case,
   \[
   \boxed{J\mathcal O_Y=\mathfrak m_p\mathcal O_Y=I_{Q_0},\qquad
   \overline J=\mathfrak m_p,\qquad e(J)=e(P)\le2.}
   \tag{K6}
   \]
   The first two equalities precede any sectional argument. The socle bound and Lech's inequality are not needed to start the moving-volume proof.
3. For every \(b>9\), the complete moving map has degree two and minimal-degree image; moreover
   \[
   \boxed{e(J)=2.}
   \tag{K7}
   \]
   The previously retained quotient-index and branch theorems therefore give the same global alternative
   \[
   \boxed{Y\text{ admits a nontrivial fibration, or }
   b\le49\text{ and }L^3\le98.}
   \tag{K8}
   \]
4. More strongly, if \(b>9\), the canonical full base \(Q=Q_0\) is a **reduced nodal chain of smooth rational curves**. Every irreducible component \(D\) of this chain has
   \[
   \boxed{N_{D/Y}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2}
   \quad\text{or}\quad
   \mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-2).}
   \tag{K9}
   \]
   In particular, if the canonical full base is nonreduced anywhere, nonplanar anywhere, or is not such a reduced chain, then
   \[
   \boxed{b\le9,\qquad L^3\le18.}
   \tag{K10}
   \]
   This exclusion does not assume that \(Y\) is nonfibered. It removes the planarity hypothesis and the requirement that every generic component be nonreduced from the earlier planar-base obstruction.
5. In the large case, the base ideal downstairs is exactly the local fixed-scheme ideal from the inherited involution normal form. In suitable analytic coordinates,
   \[
   P^{\mathrm{an}}=
   \mathbf C\{x,y,z,t\}/(t^2+f(x,y,z)),\qquad
   \sigma(x,y,z,t)=(-x,-y,-z,t),
   \]
   \[
   \boxed{J^{\mathrm{an}}=(x,y,z),\qquad
   \operatorname{length}(P/J)=2.}
   \tag{K11}
   \]

The word “canonical” in the closed fiber \(Q_i\) refers to the quotient by all global nilpotent functions of \(B_i\). The assertion that this quotient is reduced in the large selected case does **not** assert that the original degeneracy curve \(B_0\) is reduced.

## 2. The natural algebra quotient determines the scheme fiber

Fix \(i\) and work over a sufficiently small neighborhood of \(p_i\) containing no other point of \(\operatorname{Supp}T\). Write \(P,I,A_B,\mathfrak n\) for the corresponding objects, and \(\mathfrak m\) for the maximal ideal of \(P\).

The natural map \(P/I\to A_B\) in (K4) is a surjection of local \(\mathbf C\)-algebras. It induces the identity on their residue fields. Consequently

\[
\rho(\mathfrak m)=\mathfrak n.
\tag{K12}
\]

This is surjectivity onto the actual global functions on \(B\), not merely onto their values on \(B_{\mathrm{red}}\). Extending the two ideals to \(B\) gives

\[
\mathfrak n\mathcal O_B=\mathfrak m\mathcal O_B.
\]

Since \(I_B=I\mathcal O_Y\subset\mathfrak m\mathcal O_Y\), the ideal of the quotient \(Q=B/\mathfrak n\mathcal O_B\) in \(Y\) is

\[
I_Q=I_B+\mathfrak m\mathcal O_Y
=\mathfrak m\mathcal O_Y.
\tag{K13}
\]

Thus \(Q\) is exactly the scheme-theoretic fiber. This proves (K5). No flatness of \(B\to\operatorname{Spec}A_B\), identification of \(A_B\) with a transverse local algebra, or change to the reduced support is used.

For clarity, the source of (K4) is the following actual construction. The three minor sections form a regular sequence downstairs, but their pullback has the lci excess curve \(B\). Its Koszul homology is \(\mathcal O_B\) in degree zero and \(\omega_B\) in degree minus one after the supplied trivialization. Pushing forward this actual Koszul complex using \(R\varphi_*\mathcal O_Y=\mathcal O_W\), \(H^1(\mathcal O_B)=0\), and curve duality produces (K4). The resulting quotient is induced by the degree-zero restriction map, which is why (K12) applies. These are equations (11), (18) and (21) of the pinned [canonical-vertex note][vertex].

In the residue-selected case, the restriction of all global sections of \(L\) to \(B_0\) generates \(\mathfrak n_0\), while on every other connected factor it generates the unit. The three actual minor sections already generate \(I_B L\). Therefore the earlier exact full-base calculation gives

\[
J\mathcal O_Y=I_{Q_0}.
\tag{K14}
\]

Combining (K13) and (K14) proves the first equality of (K6) on a neighborhood of the entire proper fiber.

## 3. Equality after pullback gives multiplicity at most two

Every valuation ring of the function field of \(W\) centered at \(p\) has a center on \(Y\), by the valuative criterion for properness of \(\varphi\). Equality of the two extended ideals in (K6) therefore gives

\[
v(J)=v(\mathfrak m_p)
\tag{K15}
\]

for every such valuation, in particular for every divisorial valuation. Away from \(p\), both ideals are the unit ideal. The valuative criterion for integral closure gives

\[
\overline J=\overline{\mathfrak m_p}=\mathfrak m_p.
\tag{K16}
\]

The maximal ideal is integrally closed: reducing an integral equation modulo \(\mathfrak m_p\) shows that an element integral over it belongs to it. Hilbert--Samuel multiplicity is unchanged on replacing an \(\mathfrak m\)-primary ideal by its integral closure. Hence

\[
e(J,P)=e(\mathfrak m_p,P)=e(P).
\tag{K17}
\]

The cDV germ has multiplicity two if singular and multiplicity one if smooth. This proves \(e(J)\le2\) without using the numerical bound \(\dim\operatorname{Soc}(A_0)\le4\).

Alternatively, choose a common principalization of the identical extended ideals on \(Y\). The two normalized blowups then have the same valuative orders, yielding (K16) directly. Equality of ideal pullbacks is being used; equality only of their supports would not imply (K15).

The precise references are [Swanson--Huneke, Theorem 6.8.3 and Proposition 6.8.4][integral] for the valuative criterion and its restriction to valuation rings centered at the maximal ideal, and Proposition 11.2.1 for invariance of multiplicity under integral closure. Only the easy direction “same integral closure implies same multiplicity” is needed here. No converse use of Rees' equidimensional multiplicity theorem is required for (K17).

## 4. The moving map has degree two already for \(b>9\)

This section records the short passage from the new multiplicity bound to the previously required global map. It reuses the smooth-principalization and sectional calculation in [the full-base note](tangent-full-base.md), with the initial estimate replaced by (K17).

Choose a smooth projective principalization

\[
\beta:\widetilde Y\longrightarrow Y,\qquad
J\mathcal O_{\widetilde Y}=\mathcal O_{\widetilde Y}(-G),\qquad
M=\beta^*L-G.
\]

The complete moving system is free, and

\[
h^0(M)=b+2,\qquad
M^3=2b-e(J)\in\{2b-1,2b-2\}.
\tag{K18}
\]

The intersection identity is the full-ideal moving-intersection formula: three sufficiently general global sections give a parameter reduction of \(J\) at \(p\), with local intersection multiplicity \(e(J)\), and their remaining intersection is the moving one. Three general moving hyperplanes avoid the image of the exceptional divisor, so they add no moving intersection point there. The formula holds before asserting bigness.

For \(b>9\), (K18) is positive. Thus \(M\) is nef and big. The pulled-back volume form makes \(K_{\widetilde Y}\) effective. A smooth complete intersection \(C\) of two general members of \(|M|\) is connected, and restriction is complete:

\[
h^0(C,M|_C)=b.
\tag{K19}
\]

Indeed Kawamata--Viehweg vanishing and Serre duality give \(H^i(-kM)=0\) for \(i\le2\), \(k>0\); the two Koszul sequences and \(H^1(\mathcal O_{\widetilde Y})=0\) give connectedness and (K19). Set \(d=M^3\) and \(\kappa=K_{\widetilde Y}M^2\ge0\). Adjunction gives

\[
g(C)=1+d+\kappa/2\ge d+1.
\tag{K20}
\]

Let \(n\) be the generic degree of the moving map and \(Z\subset\mathbf P^{b+1}\) its nondegenerate three-dimensional image. Since \(\deg Z\ge b-1\), equation (K18) implies \(n\le2\).

If \(n=1\), the general sectional curve maps birationally to a nondegenerate curve of degree \(d\) in \(\mathbf P^{b-1}\). The classical Castelnuovo bound contradicts (K20):

| \(e(J)\) | \(d\) | Lower bound for \(g(C)\) | Castelnuovo upper bound |
| --- | --- | --- | --- |
| \(1\) | \(2b-1\) | \(2b\) | \(b+2\) |
| \(2\) | \(2b-2\) | \(2b-1\) | \(b\) |

These substitutions hold for \(b\ge5\). Hence \(n=2\). The parity of \(d=2\deg Z\) excludes \(e(J)=1\), proving

\[
n=2,\qquad e(J)=2,\qquad\deg Z=b-1.
\tag{K21}
\]

Thus even the smooth sectional Clifford inequality is no longer needed to improve a preliminary multiplicity estimate. Its proof in the sixth batch remains valid, but (K17) supplies the stronger input at the start.

The quadratic extension gives the birational involution; the volume-form argument makes it an isomorphism in codimension one, preservation of the complete \(|L|\)-map gives preservation of \(L\), and its action on the section ring descends to \(W\). Its quotient is rational because the minimal-degree image is rational. These are precisely the inputs to the retained quotient-index lemma. Its Cartier branch gives \(b\le9\); the remaining branch has the equivariant cDV equation and reduced quadratic tangent cone stated below. The same retained minimal-image branch theorem proves (K8). No hypothesis in that inherited package is weakened by this note.

## 5. The base ideal is the length-two fixed ideal

Assume \(b>9\). The Cartier quotient alternative is excluded, so the inherited quotient-index theorem gives

\[
P^{\mathrm{an}}=\mathbf C\{x,y,z,t\}/(t^2+f(x,y,z)),
\qquad f(-x,-y,-z)=f(x,y,z),
\tag{K22}
\]

with involution \((x,y,z,t)\mapsto(-x,-y,-z,t)\). The fixed-scheme ideal

\[
I_\sigma=(x,y,z)
\]

is a parameter ideal with colength two. In a local eigenframe for \(A\), invariant global sections are odd functions. Consequently

\[
J\subseteq I_\sigma.
\tag{K23}
\]

In a Cohen--Macaulay three-dimensional local ring over an infinite field, a minimal reduction \(K\subseteq J\) generated by three general elements has, by [Swanson--Huneke, Proposition 11.2.2][integral],

\[
\operatorname{length}(P/K)=e(K)=e(J)=2.
\]

Thus

\[
2=\operatorname{length}(P/K)
\ge\operatorname{length}(P/J)
\ge\operatorname{length}(P/I_\sigma)=2.
\]

All inclusions are equalities. This proves (K11), in analytic coordinates or equivalently after completion. In particular the full base downstairs is a length-two scheme, while its pullback is the one-dimensional \(Q\) from (K5).

This does not assert \(J=\mathfrak m_p\). In fact the singular cDV point has embedding dimension four, whereas \(J=I_\sigma\) has three minimal generators and colength two. The equality is instead

\[
J\mathcal O_Y=\mathfrak m_p\mathcal O_Y,
\]

as already proved before the index calculation.

## 6. A reduced quadratic tangent cone gives an exact lc ideal pair

Here is the local fact that will force reducedness and planarity upstairs.

**Lemma.** Let \((V,o)\subset(\mathbf A^4,0)\) be a normal hypersurface germ of multiplicity two whose projectivized tangent cone is a reduced quadric. Then

\[
\boxed{(V,\mathfrak m_o^{\,2})\text{ is log canonical near }o.}
\tag{K24}
\]

Here \(\mathfrak m_o^{\,2}\) denotes the ideal pair with exponent two: its log discrepancy is \(A_V(v)-2v(\mathfrak m_o)\). This notation is not an assertion that the boundary is a Cartier divisor.

**Proof.** Blow up the origin of the smooth fourfold:

\[
\eta:\mathcal U=\operatorname{Bl}_0\mathbf A^4\longrightarrow\mathbf A^4,
\qquad E\simeq\mathbf P^3.
\]

Write \(V'\) for the strict transform. Since \(\operatorname{mult}_0V=2\),

\[
K_{\mathcal U}=\eta^*K_{\mathbf A^4}+3E,\qquad
\eta^*V=V'+2E.
\]

The transform of the ideal pair \((\mathbf A^4,V+2\mathfrak m_0)\) is consequently

\[
(\mathcal U,V'+E).
\tag{K25}
\]

The restriction \(V'|_E\) is the reduced tangent quadric. The pair \((\mathbf P^3,V'|_E)\) is log canonical: a rank-four quadric is smooth; a rank-three quadric has the ordinary quadratic cone singularity; a rank-two quadric is the union of two transverse planes. The rank-three assertion can also be checked by blowing up its vertex in the smooth ambient threefold: its multiplicity is two, the exceptional boundary coefficient is zero, and its strict transform is smooth.

Apply inversion of adjunction first to the smooth Cartier divisor \(E\subset\mathcal U\). It makes (K25) log canonical near \(E\). Applying inversion of adjunction again to the normal Cartier divisor \(V\subset\mathbf A^4\) gives (K24). Both applications are precisely [Ein--Mustaţă, Theorem 1.1][inversion]; no inversion theorem for a nonnormal Cartier divisor is invoked. \(\square\)

The ordinary quadratic blowup supplies a divisor of log discrepancy two and maximal-ideal order one, so in the retained branch the threshold is in fact exactly

\[
\operatorname{lct}_p(W;\mathfrak m_p)=2.
\tag{K26}
\]

The inherited non-Cartier equation has a reduced quadratic tangent cone, so the lemma applies. Crepancy of \(Y\to W\) and (K6) now give

\[
\boxed{(Y,I_Q^{\,2})\text{ is log canonical near }Q.}
\tag{K27}
\]

Equivalently, every divisorial valuation over that neighborhood satisfies

\[
A_Y(v)\ge2v(I_Q).
\tag{K28}
\]

This is an actual ideal-pair restriction supplied by the global kernel and its involution, rather than an assumption about arbitrary exceptional curves.

## 7. The ideal pair forces a reduced locally planar curve

The canonical closed-fiber argument already proves

\[
H^0(\mathcal O_Q)=\mathbf C,\qquad H^1(\mathcal O_Q)=0,
\qquad Q\text{ is pure one-dimensional and Cohen--Macaulay}.
\tag{K29}
\]

For reference, the proof needs no base-change theorem. The ideal \(\mathfrak n_0\mathcal O_{B_0}\) is a quotient of finitely many copies of \(\mathcal O_{B_0}\); since \(H^1(\mathcal O_{B_0})=0\) and there is no second cohomology on a curve, its \(H^1\) vanishes. The quotient has \(H^0=\mathbf C\) and \(H^1=0\). A nonzero finite-support subsheaf of \(\mathcal O_Q\) would give a nonzero global section vanishing off finitely many points, contradicting \(H^0(\mathcal O_Q)=\mathbf C\). This excludes embedded points and proves Cohen--Macaulayness.

Fix a closed point \(y\in Q\). The valuation from blowing up the smooth threefold \(Y\) at \(y\) has log discrepancy three. Equation (K28) gives

\[
3\ge2\operatorname{ord}_y(I_Q).
\]

Since the ideal is proper at \(y\), its order is exactly one. There is therefore a function \(u\in I_Q\) with nonzero differential at \(y\). It cuts out a smooth local surface. In its regular two-dimensional local ring, the residual ideal has height one and a Cohen--Macaulay one-dimensional quotient. It is principal, by Auslander--Buchsbaum or the height-one unmixed-ideal property of a regular surface. Thus

\[
I_Q=(u,f(v,w))
\tag{K30}
\]

in local analytic coordinates. This proves local planarity without assuming reducedness first.

At the generic point of any component of the support, the transverse completed regular local ring is two-dimensional and the ideal in (K30) has the form

\[
(u,v^m),\qquad m\ge1.
\]

The divisorial weighted valuation with weights \((m,1)\) has

\[
A_Y=m+1,\qquad v(I_Q)=m.
\]

The inequality (K28) gives \(m+1\ge2m\), hence \(m=1\). Thus \(Q\) is generically reduced on every component. A Cohen--Macaulay curve has no embedded associated points, so a generically reduced Cohen--Macaulay curve is reduced. This proves reducedness everywhere, including the junctions of components.

This argument explains why neither a generically nonreduced component nor a nonplanar isolated junction can survive in the large branch. The generic weighted valuation and the closed-point ordinary blowup detect different obstructions.

## 8. Genus zero and the conormal determinant force a chain

By (K29), the reduced connected curve \(Q\) has arithmetic genus zero. Its normalization formula is

\[
0=p_a(Q)=\sum_D g(\widetilde D)
+\sum_q\bigl(\delta_q-(r_q-1)\bigr)
+b_1(\mathcal G),
\tag{K31}
\]

where \(\mathcal G\) is the bipartite component--singular-point incidence graph. Every term is nonnegative. Equality makes every component smooth rational, makes the incidence graph a tree, and makes each singularity the equal-residue seminormal gluing of its smooth branches. Local planarity permits at most two such branches, so the singularities are ordinary nodes. This is the same explicit normalization argument used in [the rational-tree note](tangent-rational-tree.md); the possible spatial triple is now excluded by (K30).

The fiber ideal is generated near the whole proper \(Q\) by finitely many functions from \(\mathfrak m_p\), and in fact by the three functions in (K11). Since \(Q\subset Y\) is now a regular immersion of codimension two, its conormal bundle is globally generated:

\[
\mathcal O_Q^{\oplus3}\twoheadrightarrow I_Q/I_Q^2.
\]

Taking determinants and using adjunction gives

\[
\det(I_Q/I_Q^2)=\omega_Q^{-1}
\quad\text{globally generated}.
\tag{K32}
\]

If \(D\simeq\mathbf P^1\) meets the rest of the nodal tree in \(v_D\) points, then

\[
\deg(\omega_Q^{-1}|_D)=2-v_D\ge0.
\]

Thus \(v_D\le2\). A connected tree with all component valencies at most two is a chain. This proves the large-case assertion and its contrapositive (K10).

The normal-type assertion (K9) follows without a classification of cA minimal models. On a component \(D\), the globally generated rank-two conormal of the full chain has degree \(2-v_D\). Hence the restriction of its dual, \(N_{Q/Y}|_D\), is

\[
\begin{cases}
\mathcal O(-1)^2\text{ or }\mathcal O\oplus\mathcal O(-2),&v_D=0,\\
\mathcal O\oplus\mathcal O(-1),&v_D=1,\\
\mathcal O^2,&v_D=2.
\end{cases}
\tag{K33}
\]

At a node, local equations are \(I_Q=(w,uv)\), while one component has ideal \((w,u)\). The map on its conormals is \(\operatorname{diag}(1,v)\). Globally this yields an injection

\[
N_{D/Y}\hookrightarrow N_{Q/Y}|_D
\tag{K34}
\]

with a torsion quotient of length \(v_D\). The bundles on the right have no positive-degree line subbundle. Thus neither does \(N_{D/Y}\). Its degree is minus two by adjunction on the smooth rational curve in the smooth \(K\)-trivial threefold. Its only possible splitting types are exactly those in (K9).

## 9. What the stronger local restriction still does not bound

The canonical full base \(Q\) and the full original degeneracy scheme \(B_0\) remain different objects. The new theorem makes \(Q\) reduced in the large branch; it does not bound the nilpotent length of \(A_0\), the length of a reduced chain, or the number of other connected factors of \(B\).

There is an instructive local compatibility check, strengthening the previously recorded pagoda warning. For any odd \(n\ge3\), consider

\[
W_n=\{xy=z^2-t^{2n}\},\qquad
\sigma(x,y,z,t)=(-x,-y,z,-t).
\tag{K35}
\]

The involution changes the canonical form by minus one, has a length-two fixed scheme, and has reduced rank-three quadratic tangent cone. Put

\[
J=(x,y,t),\qquad I=(x,y,t^n).
\tag{K36}
\]

All three generators of \(I\) are odd when \(n\) is odd. The standard projective small resolution has charts

\[
x=a,\quad z=au+t^n,\quad y=au^2+2ut^n
\]

and its companion chart, with overlap \(v=u^{-1}\), \(c=u^2a+2ut^n\). Hence

\[
I\mathcal O_{Y_n}=(a,t^n),\qquad
B_n\simeq\mathbf P^1\times\operatorname{Spec}\mathbf C[t]/(t^n),
\]

\[
J\mathcal O_{Y_n}=\mathfrak m\mathcal O_{Y_n}=(a,t),\qquad
Q_n\simeq\mathbf P^1.
\tag{K37}
\]

The natural algebra quotient is explicitly

\[
P/I\simeq\mathbf C[z,t]/(z^2,t^n)
\longrightarrow A_n=\mathbf C[t]/(t^n),\qquad z\mapsto0,
\tag{K38}
\]

whose kernel \(zA_n\) is square-zero and isomorphic to \(A_n^*\). Moreover \(P/J=\mathbf C[z]/(z^2)\), so \(\operatorname{length}(P/J)=e(J)=2\).

The dual-module identification is equivariant for odd \(n\): the functional taking the coefficient of \(t^{n-1}\) is invariant under \(t\mapsto-t\), and its perfect multiplication pairing identifies \(zA_n\) with \(A_n^*\), since \(z\) is fixed. The involution exchanges the two small resolutions obtained from the factors \(z-t^n\) and \(z+t^n\); it does not lift regularly to the chosen \(Y_n\). On its \(U\)-chart the induced birational involution is

\[
(a,u,t)\dashrightarrow
\left(-a,-u-\frac{2t^n}{a},-t\right).
\]

Thus regularity holds on \(W_n\), while the action on the selected small resolution is only birational, exactly as permitted by the retained hypotheses.

The conormal transition for \(B_n\) is

\[
\begin{pmatrix}c\\t^n\end{pmatrix}
=
\begin{pmatrix}u^2&2u\\0&1\end{pmatrix}
\begin{pmatrix}a\\t^n\end{pmatrix},
\]

giving \(N_{B_n/Y_n}=\mathcal O_{\mathbf P^1}(-1)^2\otimes A_n\) and \(h^0(N_{B_n/Y_n})=0\), exactly as in the pinned [nonreduced-trace calculation][width]. Thus arbitrary odd width is compatible even with the natural quotient, the exact length-two odd base ideal, and a reduced canonical closed fiber.

This is a local compatibility model, not a compact projective Calabi--Yau example or a Fourier--Mukai equivalence. In particular no global complete linear system, actual trace functional, or proper universal family on one fixed source has been constructed. It prevents an unjustified deduction of a universal width bound from the new local restriction alone.

## 10. Consequences for the research reduction

The new proof replaces the sixth-batch initial chain

\[
\operatorname{Soc}(A_0)\text{ bounded}
\Longrightarrow\operatorname{length}(P/J)\le5
\Longrightarrow e(J)\le60
\Longrightarrow M\text{ big for }b>30
\]

by the exact identity

\[
\boxed{P/I\twoheadrightarrow A_0\text{ naturally}
\Longrightarrow J\mathcal O_Y=\mathfrak m_p\mathcal O_Y
\Longrightarrow e(J)=e(P)\le2.}
\tag{K39}
\]

The universal socle calculation remains an independent valid restriction on every connected trace algebra, with its full-fiber degree budget. It is simply no longer needed for the moving-map argument. The same is true of the sixth-batch Lech estimate and Clifford improvement: they are valid but now avoidable in this actual natural-quotient setting.

The stronger necessary structure is precise: an actual kernel with \(b>9\) has a singular cDV base point with the inherited index-two involution, a length-two full base downstairs, and a reduced nodal rational chain upstairs with only \((-1,-1)\) and \((0,-2)\) component normals. Failure of any of those large-branch conditions forces the explicit small-volume bound (K10), subject to the unchanged actual-kernel hypotheses.

The global kernel-existence problem remains. This note does not place arbitrary projective Calabi--Yau threefolds in the common-point ideal-kernel sector, remove the everywhere-nodal or codimension-two hypotheses, or bound all supplied kernels by \(b\le9\). In the surviving chain branch, the inherited global minimal-image argument still gives (K8), and the width example explains why a further restriction must use more global geometry.

## References and scope of verification

[vertex]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-canonical-vertex.md
[width]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-nonreduced-trace.md
[integral]: https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf
[inversion]: https://arxiv.org/pdf/math/0301164

- The pinned [canonical-vertex note][vertex], equations (11), (18), (21), for the scheme pullback, the natural surjective algebra map, and its connected local factor. The natural map was checked directly in its Koszul proof.
- I. Swanson and C. Huneke, *Integral Closure of Ideals, Rings, and Modules*, [author-hosted text][integral], Theorem 6.8.3 and Proposition 6.8.4, printed p. 140, for the valuative criterion and restriction to rank-one discrete valuation rings centered at a maximal ideal; Propositions 11.2.1 and 11.2.2, printed p. 226, for multiplicity under integral closure and the colength of a minimal reduction in a Cohen--Macaulay ring. The main argument only uses the forward multiplicity implication.
- L. Ein and M. Mustaţă, *Inversion of adjunction for local complete intersection varieties*, Amer. J. Math. 126 (2004), 1355--1365, [Theorem 1.1][inversion]. Both divisors along which adjunction is invoked are normal; the possibly reducible quadric appears only as an effective boundary on smooth \(\mathbf P^3\).
- The smooth-sectional Castelnuovo substitutions, the retained quotient-index theorem, the reduced quadratic tangent cone, and the minimal-image branch bound are exactly those documented in [full base](tangent-full-base.md) and [polarization](tangent-curve-polarization.md). Their new inputs are supplied here; their upstream source dependencies are not independently replaced.
- The pagoda charts and full normal-bundle calculation are from the pinned [width note][width], with the odd parameter ideal (K36) chosen here to retain the local involution character. No realization of a global kernel is claimed.

The proof of (K5)--(K17), the two explicit inversion-of-adjunction applications, the point and generic weighted valuations, and the normal-bundle injections are the new mathematical arguments of this note. They await external mathematical review.

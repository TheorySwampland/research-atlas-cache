# Small first-image fibers are actual source curves of bounded degree

Date: 2026-10-29 America/Los_Angeles (2026-10-30 UTC). Continuation through own commit 63896698cb0034c601d9660212cc57204727f4d1. This note identifies the reduced small fibers with actual source curves and gives a base-length budget for them. It separately records the negative-curve obstruction obtained from \(P-3F\). Neither construction gives a smaller complete movable volume.

## 1. Setup and distinctions between the two ordinary blowups

Retain the actual finite-curvilinear minimum-selector branch:
\[
X\text{ smooth strict CY},\quad H\text{ integral nef-big},\quad
I=\mathfrak b_{|H|},\quad B_0=V(I),\quad
I_p=(x,y,z^{k_p}),
\]
\[
V=H^3,\qquad \Delta=\ell(B_0)=\sum_p k_p>0,\qquad
r=h^0(X,H).
\tag{1.1}
\]
The full Cartier ample model is \(f:X\to T\), \(H=f^*A\). In the current high-volume residual \(f\) is small. It is an isomorphism near the finite base, as already proved.

Keep both ordinary blowups:
\[
\beta_X:\mathcal X_X=\operatorname{Bl}_I X\to X,\qquad
\beta_T:\mathcal X_T=\operatorname{Bl}_{\mathfrak b_A}T\to T.
\]
They are normal in this curvilinear branch. The induced morphism
\(\psi:\mathcal X_X\to\mathcal X_T\) is \(f\) away from the base and is an isomorphism near the exceptional planes. Thus \(\psi\) is small in the stated residual. There are morphisms
\[
b_X=b_T\psi:\mathcal X_X\to Y,\qquad
b_T:\mathcal X_T\to Y
\tag{1.2}
\]
to the normalized first image. The previously proved actual-atomicity theorem makes \(b_T\), hence also \(b_X\), small. Their nontrivial fibers are one-dimensional and have finite image.

Write on \(\mathcal X_X\)
\[
P_X=\beta_X^*H,\quad E_X\text{ the Cartier exceptional divisor},
\quad L_X=P_X-E_X=b_X^*B.
\tag{1.3}
\]
The same notation with subscript \(T\) applies to \(\mathcal X_T\). The actual canonical identities are
\[
K_{\mathcal X_X}=2E_X,\qquad K_{\mathcal X_T}=2E_T.
\tag{1.4}
\]
The complete source sections embed each reduced exceptional plane as a linear plane; therefore neither \(b_X\) nor \(b_T\) contracts a curve contained in its exceptional divisor.

There is an important distinction. On \(\mathcal X_T\), every contracted curve has
\[
E_T C=A\cdot(\beta_T)_*C>0.
\]
On \(\mathcal X_X\), some contracted curves can come from the original small ample-model contraction \(f\). Those curves have \(H\)-degree and canonical degree zero. The count below controls the positive-degree components; it does not bound the number of these pre-existing null components.

The normality assumption on \(Y\) is used for connectedness of fibers. No \(\mathbf Q\)-Gorenstein hypothesis on \(Y\) occurs.

## 2. A reduced ordinary-graph fiber descends without normalization

The following elementary observation is the useful new source identification.

### Lemma 2.1

Let a complete linear system of a line bundle \(H\) on a normal projective variety have finite base \(B_0\). Suppose its ordinary blowup is normal and maps birationally to the normalized first image. Let \(C_y\) be a reduced one-dimensional fiber, and suppose that no component of \(C_y\) lies in the exceptional divisor. Give
\[
D_y=\beta_X(C_y)\subset X
\]
the reduced scheme structure. Then
\[
\boxed{\beta_X|_{C_y}:C_y\xrightarrow{\sim}D_y.}
\tag{2.1}
\]
The actual restriction map
\[
H^0(X,H)\longrightarrow H^0(D_y,H|_{D_y})
\]
has rank exactly one. Its nonzero image section \(\sigma_y\) is a nonzerodivisor on the reduced curve, and
\[
\boxed{
I\mathcal O_{D_y}=(\sigma_y),\qquad
B_0\cap D_y=\operatorname{div}_{D_y}(\sigma_y).
}
\tag{2.2}
\]
In particular \(B_0\cap D_y\) is an effective Cartier divisor on the source curve.

**Proof.** Choose a basis \(s_0,\ldots,s_{r-1}\) of the complete system, with the zeroth coordinate of the raw image point of \(y\) nonzero. After scaling, write that point as
\([1:\lambda_1:\cdots:\lambda_{r-1}]\). On the fiber, the moving sections satisfy
\[
s_i^{L_X}=\lambda_i s_0^{L_X}.
\]
Multiplication by the canonical exceptional section gives
\[
\beta_X^*s_i=\lambda_i\beta_X^*s_0
\quad\text{on }C_y.
\]
The map to \(D_y\) is generically an isomorphism on every component: the base is finite and no component lies in the exceptional divisor. Reducedness therefore implies
\[
s_i|_{D_y}=\lambda_i s_0|_{D_y}
\]
as actual sections on the entire reduced curve.

Set \(\sigma_y=s_0|_{D_y}\). It is nonzero at every generic point, because \(s_0^{L_X}\) is nowhere zero on the fiber and the exceptional section is generically nonzero on every component. On a reduced curve this makes it a nonzerodivisor. All generators of the actual evaluation ideal restrict to its scalar multiples, with \(s_0\) itself among the generators. This proves (2.2) and the rank-one statement.

The universal property of the ordinary blowup now gives a lift
\[
\iota:D_y\longrightarrow\mathcal X_X
\]
over \(X\), because \(I\mathcal O_{D_y}\) is invertible. Both \(\iota\beta_X|_{C_y}\) and the inclusion of \(C_y\) are lifts of the same map to \(X\), and the pulled-back base ideal is again an effective Cartier divisor. Uniqueness in the blowup universal property makes them equal. Moreover \(b_X\iota\) equals \(y\) on a dense open of each reduced component, hence on all of \(D_y\). Thus \(\iota\) factors through the reduced fiber and is inverse to \(\beta_X|_{C_y}\). \(\square\)

The normality of the **ordinary** blowup is significant here. Replacing an arbitrary ordinary graph by its finite normalization can partially normalize its curve fibers. The argument is not being asserted for an arbitrary normalized Rees graph without the ordinary-graph hypothesis.

### Proposition 2.2: exact source criterion for a positive small fiber

In the actual branch, \(b_T\) has a nontrivial fiber if and only if there exists an integral source curve \(C\subset X\) with
\[
\boxed{H\cdot C>0,\qquad
\operatorname{rank}\{H^0(X,H)\to H^0(C,H|_C)\}=1.}
\tag{2.3}
\]
Every such curve satisfies
\[
\boxed{H\cdot C=\ell(B_0\cap C)\le\Delta.}
\tag{2.4}
\]

**Proof.** A positive-degree component of a \(b_X\)-fiber has (2.3) by Lemma 2.1. A curve in a nontrivial \(b_T\)-fiber lifts to such a component because its \(A\)-degree is positive.

Conversely, rank one and finite base imply that the restricted evaluation ideal on \(C\) is generated by one section of \(H|_C\) nonzero at the generic point. It is invertible, so \(C\) lifts to the ordinary blowup. The raw first map is constant there. Since the normalized-to-raw map is finite, the image of the connected curve in the normalized image is also a point. Its positive \(H\)-degree prevents \(\psi\) from contracting it; hence it supplies a curve in a \(b_T\)-fiber. The zero divisor of the restricted section is the scheme-theoretic intersection with \(B_0\), proving (2.4). \(\square\)

This criterion concerns the **actual restriction rank**, not the intrinsic dimension \(h^0(C,H|_C)\). The latter can exceed one. Historical results for curves with one intrinsic section cannot be applied to every small fiber by dropping that distinction.

## 3. The whole reduced fiber has a base-length budget

For a nontrivial fiber of \(b_X\), put \(C_y=(b_X^{-1}(y))_{\mathrm{red}}\) and let \(D_y\subset X\) be the source curve of Lemma 2.1. Proper birationality to normal \(Y\) gives connected fibers. The finite dimension of the fibers and the absence of contracted curves inside \(E_X\) make \(D_y\) a connected reduced pure curve.

Let \(\Pi_p\subset Y\) be the embedded image of the reduced exceptional plane over \(p\). From (2.2),
\[
\boxed{
e_y:=H[D_y]=E_X[C_y]
=\ell(B_0\cap D_y)
\le\sum_{p:\,y\in\Pi_p}k_p\le\Delta.
}
\tag{3.1}
\]
For each individual base point,
\[
\boxed{\ell((B_0\cap D_y)_p)\le k_p.}
\tag{3.2}
\]
Indeed the intersection is a closed subscheme of the original Artin base. Any source base point on \(D_y\) lifts to the fiber and to its exceptional plane, so its image is \(y\in\Pi_p\).

Every positive-degree component has integral \(H\)-degree at least one. Consequently
\[
\boxed{
\#\{\text{positive-\(H\)-degree components of }C_y\}\le e_y\le\Delta,
\qquad K_{\mathcal X_X}[C_y]=2e_y\le2\Delta.
}
\tag{3.3}
\]
All components of a \(b_T\)-fiber have positive degree, so (3.3) bounds their entire reduced component count. The statements are for reduced fibers. They do not replace a possibly nonreduced scheme fiber by its fundamental cycle with multiplicities.

### Independent scheme-theoretic check on the exceptional divisor

Let \(\mathcal E_p\) be the whole Cartier exceptional scheme over the Artin point \(B_{0,p}\), not just its reduced plane. Since the curvilinear ideal is a regular sequence,
\[
\mathcal E_p\simeq\mathbf P^2_{B_{0,p}}.
\]
Choose three actual global sections generating \(I\) at \(p\). Nakayama makes their restrictions a basis of \(I/I^2\) over the Artin base. The corresponding projection of the raw first-image coordinates restricts on \(\mathcal E_p\) to the standard map
\[
\mathbf P^2_{B_{0,p}}\longrightarrow\mathbf P^2_{\mathbf C}.
\]
Every fiber of this map is \(B_{0,p}\). Therefore the **full scheme** intersection
\[
b_X^{-1}(y)\cap\mathcal E_p
\]
is a closed subscheme of \(B_{0,p}\). It is empty or a curvilinear Artin scheme of length at most \(k_p\). This verifies the local length budget without presuming that the full small fiber is reduced.

## 4. Local source geometry at the base

The source curve \(D_y\) is locally planar at every \(p\in B_0\cap D_y\). If \(k_p=1\), it is smooth at \(p\), and
\[
\ell((B_0\cap D_y)_p)=1.
\tag{4.1}
\]

To prove this, let \(\lambda_y:H^0(X,H)\to\mathbf C\) denote the functional defining the rank-one restriction. All sections in \(\ker\lambda_y\) vanish on \(D_y\). At the base point the first-jet map has rank at least two: it has rank two for \(k_p>1\) and rank three for \(k_p=1\), because the sections generate the actual ideal \((x,y,z^{k_p})\). Restricting that map to a codimension-one subspace lowers its rank by at most one.

Thus a section vanishing on \(D_y\) has nonzero differential at \(p\). The curve lies in the smooth surface it cuts out, so the reduced pure curve germ is planar. For \(k_p=1\), two such sections have independent differentials. Their intersection is a smooth curve germ containing \(D_y\), forcing equality of the reduced one-dimensional germs. The restricted maximal ideal then has colength one, proving (4.1).

There is also a statement about the full fiber at a reduced base point. The ordinary blowup is smooth near its exceptional plane, and \(b_X\) embeds that plane. Two local functions from \(Y\) have independent differentials along the plane and cut a smooth curve in the blowup. A positive-dimensional scheme fiber through that point is a closed subscheme of this regular one-dimensional germ with one-dimensional support; its defining ideal must be zero. Hence the full fiber is reduced and smooth there and meets the plane transversely.

For \(k_p>1\), no global smoothness, reducedness, or rationality of the fiber is deduced. The transverse \(A_{k_p-1}\) singularities and possible curve singularities remain in the problem.

## 5. What actual atomicity adds to the degree budget

The pinned section-atomic Serre theorem supplies the scheme-level implication
\[
2\operatorname{rank}\{H^0(X,H)\to H^0(D,H|_D)\}<r-1
\quad\Longrightarrow\quad H^1(D,H|_D)=0
\tag{5.1}
\]
for every source subscheme of dimension at most one. This is an additional historical deduction from the actual section-atomic hypothesis, not a consequence of normality of \(Y\). Its pending-review status is retained.

For \(r\ge4\), Lemma 2.1 puts \(D_y\) in (5.1). Therefore
\[
H^1(D_y,H|_{D_y})=0,\qquad
h^0(D_y,H|_{D_y})=e_y+1-p_a(D_y).
\]
The section \(\sigma_y\) is nonzero, and \(D_y\) is connected and reduced. Hence
\[
\boxed{0\le p_a(D_y)\le e_y\le\Delta.}
\tag{5.2}
\]
For each integral positive-degree source component \(C\), the same reasoning gives
\[
\boxed{p_a(C)\le H\cdot C\le\Delta.}
\tag{5.3}
\]
No lci assumption on that entire curve is needed: a nonzero intrinsic section is already supplied by the rank-one restriction, while (5.1) applies to arbitrary curve schemes.

The old atomic curve-effectivity and one-section incidence results did not bound all rank-one fibers, because they distinguished actual restriction rank from intrinsic section dimension. The present new ingredient is the actual-fiber identification and the equality \(H[D_y]=\ell(B_0\cap D_y)\); (5.1) is reused, not reproved or advertised as new.

These bounds do not force genus zero. Even genus zero would not exclude a \(K\)-positive small contraction to a non-\(\mathbf Q\)-Gorenstein target. Nor does (5.2) identify the finite sheaf \(R^1g_*\mathcal O_Z\) with the cohomology of the reduced fiber: formal and nonreduced contributions remain.

## 6. A different source curve forced by \(P-3F\)

Return to the chosen smooth point principalization
\[
p:Z\to X,\quad P=p^*H=M+F,\quad K_Z=2F.
\]
The finite-base intersection identities are
\[
P^2F=PF^2=0,\qquad F^3=\Delta.
\]
Assume
\[
V>27\Delta.
\tag{6.1}
\]
Then \(D=P-3F=M-K_Z\) has \(D^3=V-27\Delta>0\). If it were nef, it would be nef and big, so Kawamata--Viehweg vanishing would give \(H^1(Z,M)=0\), contradicting the exact identity \(h^1(Z,M)=\Delta>0\).

There is consequently an integral curve \(C\subset Z\) with \(D\cdot C<0\). It is not \(p\)-exceptional: on such a curve, \(P\cdot C=0\) and \(-F\cdot C=M\cdot C\ge0\). Put \(C_0=p(C)\). The map has generic degree one, and
\[
q=F\cdot C\in\mathbf Z_{>0},\qquad e=H\cdot C_0=P\cdot C,
\]
\[
\boxed{q\le e<3q.}
\tag{6.2}
\]
Here the lower inequality is \(M\cdot C\ge0\). On the normalization \(\nu:\widetilde C_0\to C_0\),
\[
q=\sum_{x\in\widetilde C_0,\ \nu(x)\in B_0}
\operatorname{ord}_x(I\mathcal O_{\widetilde C_0}),
\tag{6.3}
\]
so the curve actually passes through the original base.

For every integer \(j\ge2\),
\[
(P-(j+1)F)\cdot C=e-(j+1)q<0.
\]
Every nonzero actual section in
\[
W_j=H^0(X,H\otimes I^{j+1})
\]
must therefore vanish on \(C_0\). The same curve is fixed for all these nonzero systems. This is a direct necessary common-curve condition, obtained before choosing a residual Nadel divisor.

Equivalently the nef threshold of the **actual base ideal**
\[
\varepsilon_I(H)=\sup\{t\ge0:P-tF\text{ is nef}\}
\]
satisfies
\[
\boxed{1\le\varepsilon_I(H)<3.}
\tag{6.4}
\]
The closedness of the nef cone gives the strict upper endpoint. This is a special-base Seshadri-type threshold, not the historical proper-quartic MMP recovery threshold \(\tau\). Under \(\Delta\le26m^3-1\), \(V\ge m^4\), the condition (6.1) is guaranteed by \(m\ge702\).

### Why the two curve budgets cannot be silently combined

The curve in (6.2) need not satisfy \(M\cdot C=0\). If \(e=q\), its image is a rank-one first-image curve and the degree budget of Sections 2--3 applies. If \(e>q\), it can have a nonconstant first image, and no bound \(e\le\Delta\) follows from (6.2).

In particular \(q\) is the order of the pulled-back ideal on the normalization, not automatically \(\ell(B_0\cap C_0)\). When \(I\mathcal O_{C_0}\) is not invertible, those numbers can differ. The invertibility established in Lemma 2.1 is exactly what licenses the base-length formula for a small fiber.

The vanishing/Seshadri mechanism in this section is standard. The deduction records its actual common-curve consequence in this unit. A targeted check of the current own notes and the cited historical curve/neighborhood notes found no identical \(P-3F\) statement; no exhaustive historical priority claim is made. The new mixed-Nadel source theorem provides a stronger every-base-point covering statement for its own \(j>2\), \(\dim W_j\ge2\) scope.

## 7. Remaining source-recovery obstruction

The ordinary curvilinear first-image defect is now constrained by actual source curves, not merely by auxiliary intersection numbers:

- a nontrivial \(b_T\)-fiber is detected by a positive-degree source curve with rank-one actual restriction;
- its entire reduced source curve has degree at most the original base length, and each local contribution is at most the corresponding curvilinear thickness;
- actual atomicity, through the already proved scheme-cohomology theorem, bounds its arithmetic genus by that same source degree;
- in the larger-volume scope (6.1), some actual source curve has normalized base-ideal ratio strictly below three and is fixed in all the high-jet systems \(W_j\), \(j\ge2\).

None of these statements excludes the surviving rational or low-genus curves, proves that \(b_T\) is an isomorphism, or removes the finite base. They do not eliminate mixed Rees configurations in the general positive-dimensional-base branch. No complete integral big movable source divisor outside the present \(H\)-ray has been constructed. In particular there is no subcritical recovery estimate for \(\tau\), no uniform bound for \(V\), no global Hodge or birational boundedness theorem, and no deformation-finiteness conclusion for all smooth models.

## Sources and audit

- Current own work/curvilinear-small-image.md: the normal ordinary blowup, exceptional planes, \(K=2E\), actual smallness, and the distinction from the full ample model.
- Current own work/rees-support-localization.md: localized support and the unresolved mixed-Rees branch. Its normalized-graph hypotheses are deliberately not substituted for the ordinary-graph hypothesis of Lemma 2.1.
- Current own work/jet-nef-effective-stabilization.md: the chosen principalization, exact degree-one cohomology, and jet-system source accounting.
- Pinned reference TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892, research/calabi-yau-threefold-hodge-bounds/work/section-atomic-serre-cohomology.md, blob abcd3d0edee89e1236d43af44ac5acac070d5166, read in full: (5.1), with its section-count and scheme-theoretic hypotheses.
- The same reference, atomic-selector-curve-effectivity.md, read in full, and one-section-base-curve-obstruction.md, blob d0e935593f28925c52e5a052861244df6dd9e59d, read in full: the prior intrinsic one-section scope and actual ideal-power arguments. Those hypotheses are not silently imposed on every rank-one restriction curve here.
- [Stacks Project, Tag 0806](https://stacks.math.columbia.edu/tag/0806), Lemma 31.33.5: the universal property of the ordinary blowup, including uniqueness when the pulled-back center is effective Cartier. Read directly.
- [Stacks Project, Tag 0FVA](https://stacks.math.columbia.edu/tag/0FVA), proof of Lemma 42.59.11: regular-immersion exceptional divisor as the projectivized conormal bundle. Read directly.
- [Stacks Project, Tag 03GX](https://stacks.math.columbia.edu/tag/03GX), Stein factorization, and [Tag 0BFP](https://stacks.math.columbia.edu/tag/0BFP), normal-target finite-fiber criterion. Read directly.
- The Kawamata--Viehweg input is the already audited smooth nef-big theorem used throughout the current attempt. Section 6 applies it to \(M-K_Z=P-3F\), not to the possibly non-\(\mathbf Q\)-Gorenstein first image.

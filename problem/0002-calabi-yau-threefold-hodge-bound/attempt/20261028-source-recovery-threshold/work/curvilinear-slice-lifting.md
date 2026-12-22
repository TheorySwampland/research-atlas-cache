# Curvilinear thickness forces genuine quadratic-weight slice deformations

Date: 2026-10-30 UTC. Eighth continuation, based on own commit 05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc. Status: a new algebraic deduction from the actual finite-curvilinear trace model, pending independent mathematical review. It constructs deformations of the actual three-linear-section ring, not deformations of the full CY cone. Its final consequence retains the higher cotangent cohomology needed to lift them.

## 1. Scope and result

Use the actual nonfibred minimum-selector sector of the current attempt. Let \(H\) be the integral nef-big selector on the smooth strict CY threefold \(X\), and put
\[
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad V=H^3.
\]
Assume the actual complete degree-one base is finite curvilinear:
\[
B=\coprod_{p=1}^s B_p,\qquad
\mathcal O(B_p)=A_p\simeq\mathbf C[z_p]/(z_p^{k_p}),
\qquad \Delta=\ell(B)=\sum_p k_p.
\tag{1.1}
\]
The branch may be obtained from \(\delta_2=0\) using the previously audited free-double input. No new Du Val or orbifold HN input is needed for the construction below. We retain the actual trace/Koszul description proved in `finite-base-cubic-recovery.md`.

Once that trace description is available, the construction does not use section atomicity, the RNC exclusion, or numerical minimality again. It applies to any actual three-section quotient with the coefficient spaces in (2.1); the present minimum-selector branch is the intended geometric application.

Choose three sufficiently general sections \(s_1,s_2,s_3\in R_1\), forming a regular sequence, and set
\[
S=R/(s_1,s_2,s_3).
\tag{1.2}
\]
Then there exists a linear injection, depending on the displayed choices,
\[
\boxed{
\bigoplus_{p=1}^s A_p/(z_p^{k_p-1})
\longhookrightarrow T_S^1(-2).
}
\tag{1.3}
\]
For \(k_p=1\), its summand is zero. In particular
\[
\boxed{\dim T_S^1(-2)\ge\Delta-s\ge k_*-1,\qquad k_*=\max_p k_p.}
\tag{1.4}
\]
These are genuine graded first-order deformations of the actual ring \(S\); no arbitrary Artin tangent is lifted. There is also an explicit all-orders algebraic slice deformation for one direction at each point with \(k_p\ge2\).

If the additional historical full-cone criterion is adopted so that \(T_R^1(-2)=0\), then
\[
\boxed{
\Delta-s\le
3\dim T_R^2(-3)+3\dim T_R^3(-4)+\dim T_R^4(-5).
}
\tag{1.5}
\]
Thus nonreduced finite bases force a nonzero member of this explicit higher-cohomology window. The conclusion is a lifting-obstruction constraint, not a construction of a negative tangent of \(R\).

## 2. The actual one-dimensional ring inside a finite trace algebra

The complete intersection of the three sections on \(X\) splits as
\[
T=B\sqcup\Gamma,
\]
where \(\Gamma\) is the reduced residual complementary section in the birational-isomorphism open. Put
\[
D=H^0(T,\mathcal O_T)=A_B\oplus A_\Gamma,
\qquad A_B=\prod_p A_p,\qquad A_\Gamma\simeq\mathbf C^d.
\]
Choose a trivialization of \(H|_T\), and denote its formal degree-one symbol by \(t\). The adjunction trace \(\omega_T\simeq3H|_T\) gives a Frobenius functional
\[
\tau:D\to\mathbf C,
\qquad (a,b)\longmapsto\tau(ab)
\text{ nondegenerate}.
\]
The previously proved Koszul calculation identifies \(S_n\) with the following subspaces \(F_nt^n\subset D t^n\):
\[
\begin{aligned}
F_0&=\mathbf C\cdot1_D,\\
F_1&=(0,U),\\
F_2&=A_B\oplus U^\perp,\\
F_3&=\ker\tau,\\
F_n&=D\quad(n\ge4).
\end{aligned}
\tag{2.1}
\]
Here \(U\subset A_\Gamma\) is the actual degree-one evaluation space, and the perpendicular is for the trace pairing on \(A_\Gamma\). These identifications respect multiplication. They use the actual parameter-ideal equality at every base point, which ensures that all of \(F_1\) vanishes on \(B\). They are not asserted for a general finite base with a nonzero residual parameter ideal.

For completeness, there is no hidden vertex kernel in this description. The full ring is Cohen--Macaulay of dimension four, and the three parameters are regular, so \(S\) has depth one. Hence its map to the graded sections on the finite projective scheme \(T\) is injective. The vanishing and trace calculations give exactly the images in (2.1).

This ring is not the Artin quotient obtained by subsequently killing a quadratic parameter. We shall alter its actual multiplication while preserving its entire underlying graded module.

## 3. A Frobenius normalization of finite-algebra deformations

Let \((A,\tau_A)\) be any finite-dimensional commutative Frobenius algebra over \(\mathbf C\), with pairing \(\langle a,b\rangle=\tau_A(ab)\). Suppose
\[
\mu_\varepsilon(a,b)=ab+\varepsilon\phi(a,b),\qquad \varepsilon^2=0,
\]
is a commutative associative first-order deformation with the same unit. Thus \(\phi\) is symmetric, obeys the associativity cocycle identity, and satisfies \(\phi(1,a)=0\).

Define the symmetric bilinear form
\[
b(a,b)=\tau_A(\phi(a,b)).
\]
Nondegeneracy defines a unique linear operator \(D_\phi:A\to A\) by
\[
\langle D_\phi a,b\rangle=\frac12 b(a,b).
\tag{3.1}
\]
Because \(b(1,a)=0\), one has
\[
D_\phi1=0,\qquad \tau_A(D_\phi a)=0.
\tag{3.2}
\]
Transport multiplication by the unit-preserving vector-space automorphism \(1+\varepsilon D_\phi\). Its new first-order term is
\[
\phi'(a,b)=
\phi(a,b)+D_\phi(ab)-(D_\phi a)b-a(D_\phi b).
\tag{3.3}
\]
It represents the same finite-algebra deformation. Equations (3.1)--(3.2) give
\[
\boxed{\tau_A(\phi'(a,b))=0\quad\text{for every }a,b\in A.}
\tag{3.4}
\]
Indeed the two final terms have traces \(b(a,b)/2\) each, while the middle term has trace zero. Associativity and the unit condition are preserved by the change of basis. This is a first-order normalization, not a claim that all such deformations integrate with a fixed trace to every order.

Apply this separately to every factor \(A_p\), and extend the resulting cocycles by zero to \(D\). Their values are supported on \(B\), and the total trace of every value is zero. The construction is linear in the chosen first-order deformation.

## 4. The quadratic-weight deformation of the actual slice

Take one such normalized cocycle \(\phi'\) on \(D\). Give \(\varepsilon\) weight two. On the free \(\mathbf C[\varepsilon]/(\varepsilon^2)\)-module
\[
\widetilde S=S\otimes\mathbf C[\varepsilon]/(\varepsilon^2)
\]
define, for \(a\in F_n\) and \(b\in F_m\),
\[
(at^n)*(bt^m)
=ab\,t^{n+m}+\varepsilon\phi'(a,b)t^{n+m-2}.
\tag{4.1}
\]
The right side belongs to \(\widetilde S\) in every degree:

- If \(n=0\) or \(m=0\), unit normalization makes the correction zero.
- If \(n=1\) or \(m=1\), its base component vanishes by \(F_1=(0,U)\), so the correction is zero.
- For \(n=m=2\), the correction lies in \(A_B\subset F_2\).
- For \(\{n,m\}=\{2,3\}\), it is supported on \(B\) and has trace zero, so lies in \(F_3\).
- For \(n,m\ge2\) and \(n+m\ge6\), the correction lies in \(F_{n+m-2}=D\).

These exhaust the low-degree possibilities. Symmetry and the cocycle identity make (4.1) commutative and associative. Its unit is unchanged. Flatness follows from the displayed free module, and reduction modulo \(\varepsilon\) is exactly \(S\). Finite generation follows by lifting finitely many homogeneous generators of \(S\) and inducting on weight, since \(\deg\varepsilon>0\).

Thus (4.1) is an actual graded first-order deformation of \(S\) with parameter weight two, representing a class in \(T_S^1(-2)\). This is precisely the ordinary cotangent-complex classification of first-order algebra deformations; a primary reference is Stacks Project, Lemma 92.16.1, https://stacks.math.columbia.edu/tag/08SM . The explicit multiplication above supplies flatness and compatibility directly, rather than assuming a lifting theorem.

## 5. Nonzero classes and their independent thickness count

For \(A_p=\mathbf C[z]/(z^k)\), the hypersurface cotangent presentation gives
\[
T_{A_p}^1=A_p/(kz^{k-1})\simeq A_p/(z^{k-1}).
\tag{5.1}
\]
Represent its basis by the flat first-order algebras
\[
z^k=\varepsilon z^j,
\qquad 0\le j\le k-2.
\tag{5.2}
\]
The free basis is \(1,z,\ldots,z^{k-1}\). Form their multiplication cocycles and apply Section 3. This gives \(k-1\) candidates in (4.1).

Choose \(q=at^2\in S_2\) with \(a\in D^\times\), and normalize its base component to \(a|_B=1\). This follows directly from \(F_2=A_B\oplus U^\perp\): on \(B\) choose \(1\), and on \(\Gamma\) choose a general nowhere-zero member of \(U^\perp\). The latter exists because \(U\) has no common zero on \(\Gamma\) and \(U^2\subset U^\perp\), so this subspace is contained in none of the finitely many coordinate hyperplanes. Then
\[
S[q^{-1}]=D[t,t^{-1}].
\tag{5.3}
\]
To see the full Laurent variable, not merely an even Laurent subring, use \(F_4=F_5=D\). For \(d\in D\),
\[
d=\frac{da^2t^4}{q^2},\qquad
t=\frac{a^2t^5}{q^2},\qquad
t^{-1}=\frac{a^3t^5}{q^3}.
\]
Every displayed numerator belongs to \(S\), by \(F_4=F_5=D\). Equivalently, after obtaining \(D\) and \(t\) inside the localized algebra, one can use \(at/q\) there; its numerator need not belong to the original unlocalized \(S\).

Localizing the deformation (4.1) at \(q\), and then at the idempotent of the factor \(p\), gives the corresponding deformation of \(A_p[t,t^{-1}]\), with parameter replaced by \(\varepsilon t^{-2}\). There is no hidden localization assumption here: because \(a|_B=1\) and the cocycle is unit-normalized and supported on \(B\), multiplication by \(a\), \(a^{-1}\), or \(q\) has no correction. The displayed Laurent recovery therefore works in the deformed algebra too. The vector-space normalization from Section 3 becomes an isomorphism after the same localization. Thus its local cotangent class is exactly
\[
z^j t^{-2}\in
\bigl(A_p/(z^{k-1})\bigr)[t,t^{-1}].
\tag{5.4}
\]
These classes are nonzero and independent. A globally trivial deformation of \(S\) would become trivial on this localization, so their original classes are independent in \(T_S^1(-2)\). Different base points have disjoint idempotent factors and remain independent. This proves (1.3)--(1.4).

The hypersurface calculation in (5.1) is elementary: the relation \(z^k\) may be assigned any value in \(A_p\), and changing the lift of \(z\) changes that value by a multiple of \(kz^{k-1}\). The general lci cotangent-complex presentation is recorded in Stacks Project, Section 92.14, https://stacks.math.columbia.edu/tag/08SH .

### One explicit integrated slice direction at every thick point

The unit direction \(z^k=\varepsilon\), for \(k\ge2\), can be made explicit to all orders. Choose the local Frobenius trace to be the coefficient of \(z^{k-1}\). This is allowed after changing the trivialization of \(H|_{B_p}\): any Frobenius functional differs from that coefficient functional by a unit multiplier, and a unit in the complex Artin algebra has a cube root, matching the third power in the adjunction trace.

On the free \(\mathbf C[\varepsilon]\)-module with basis \(1,z,\ldots,z^{k-1}\), multiplication modulo \(z^k-\varepsilon\) is linear in \(\varepsilon\). Its correction has powers at most \(z^{k-2}\), so the trace of the correction is zero. The same formula (4.1) is therefore associative over \(\mathbf C[\varepsilon]\), not only modulo \(\varepsilon^2\), and preserves all the spaces (2.1). This can also be checked by embedding in the free \(\mathbf C[\varepsilon,t,t^{-1}]\)-module with basis \(1,z,\ldots,z^{k-1}\) and relation \(z^k=\varepsilon t^{-2}\). The underlying module of the graded subalgebra is exactly \(S\otimes\mathbf C[\varepsilon]\), so it is flat.

Finite generation over \(\mathbf C[\varepsilon]\) holds to all orders. Lift finitely many homogeneous algebra generators of \(S\). For a homogeneous element of total weight \(N\), first express its reduction modulo \(\varepsilon\) as a polynomial in those lifts. The difference is \(\varepsilon\) times an element of weight \(N-2\). Induction on \(N\) terminates, because every division by the positive-weight parameter lowers the nonnegative weight by two. Hence these finitely many lifts, together with \(\varepsilon\), generate the entire algebra. It is therefore a flat graded algebraic deformation of the actual slice. On its punctured \(p\)-component it is
\[
z^k=\varepsilon t^{-2},
\]
which is reduced and smooth there for \(\varepsilon\ne0\).

This integrated family is still a family of \(S\), not a deformation or Fano extension of \(R\). The other \(k-2\) first-order directions have not been asserted to admit an all-orders deformation satisfying the graded low-degree closure.

### Weight two is the highest weight for this supported multiplication construction

One cannot simply give the same parameter a larger weight in order to move the lifting problem into the already known high-weight vanishing range. Suppose a deformation of the same form changes only multiplication on \(A_B\), keeps (2.1) as its graded coefficient spaces, and has parameter weight \(q\ge3\). Multiplying two arbitrary base-supported members of \(F_2\) would require
\[
\phi(A_B,A_B)\subseteq A_B\cap F_{4-q}.
\]
For \(q=3\), this intersection is zero because \(F_1\) vanishes on \(B\). For \(q=4\), it is zero because \(F_0\) consists of diagonal constants on \(B\sqcup\Gamma\), and \(\Gamma\ne\varnothing\). For \(q>4\), the target degree is negative and zero. Thus this supported multiplication cocycle must be zero. Weight two is sharp for the explicit construction above. This statement does not exclude other deformations which simultaneously change the residual-component multiplication or the embedded trace filtration.

## 6. Exact location of the full-ring lifting cost

The regular quotient has cotangent triangle
\[
L_R\otimes_R^{\mathbf L}S
\longrightarrow L_S
\longrightarrow S(-1)^{\oplus3}[1].
\tag{6.1}
\]
Applying derived Hom into \(S\) reverses the triangle. The relevant exact order is
\[
\operatorname{Hom}_R(L_R,S)
\longrightarrow S(1)^{\oplus3}
\longrightarrow T_S^1
\longrightarrow\operatorname{Ext}_R^1(L_R,S)
\longrightarrow0.
\tag{6.2a}
\]
Indeed \(R\operatorname{Hom}_S(S(-1)^{\oplus3}[1],S)=S(1)^{\oplus3}[-1]\), whose only cohomology is in Ext degree one. Its weight \(-2\) part is \(S_{-1}^{\oplus3}=0\), and its Ext degree two is zero. Thus both kernel and cokernel of the middle comparison vanish in this weight, giving
\[
T_S^1(-2)\simeq\operatorname{Ext}_R^1(L_R,S)_{-2}.
\tag{6.2}
\]
The triangle and regular-quotient identification are the primary statements in Stacks Tags 08QR and 08SH.

Resolve \(S\) over \(R\) by the three-variable Koszul complex. The finite-column spectral sequence is
\[
E_1^{-p,j}=
T_R^j(-2-p)^{\oplus\binom3p}
\quad\Longrightarrow\quad
\operatorname{Ext}_R^{j-p}(L_R,S)_{-2},
\qquad 0\le p\le3.
\tag{6.3}
\]
The terms of total degree one are
\[
T_R^1(-2),\qquad
T_R^2(-3)^{\oplus3},\qquad
T_R^3(-4)^{\oplus3},\qquad
T_R^4(-5).
\tag{6.4}
\]
Every associated graded piece of the abutment is a subquotient of its indicated \(E_1\)-term. Consequently (1.4) gives the unconditional necessary inequality
\[
\Delta-s\le
\dim T_R^1(-2)+3\dim T_R^2(-3)
+3\dim T_R^3(-4)+\dim T_R^4(-5).
\tag{6.5}
\]
Its specialization when \(T_R^1(-2)=0\) is (1.5). No claim about degeneration or a natural direct-sum splitting is made. In particular the last two groups are higher cotangent cohomology, not two additional pieces of \(T_R^2\).

The old cusp-lifting note already identified this spectral sequence for weight minus six. The new point here is that the actual curvilinear trace model constructs a \(\Delta-s\)-dimensional family of nonzero weight-minus-two **slice** classes, making the low-weight window in (6.4) necessarily nonempty whenever the base is nonreduced and the full cone is negatively rigid.

For the current large-volume sector, the separately conditional orbifold HN theorem plus full-cone bridge gives \(T_R^1(-m)=0\) for \(m\ge2\) once the required ample model and \(x=V^{1/4}\ge136\) are available. The existing small-model construction begins at \(x\ge168\); the stronger \(x\ge327\) all-negative cutoff is unnecessary for (1.5). The finite-base theorem \(T_R^2(-m)=0\) for \(m\ge7\) does not affect the three lower weights in (6.4).

If a future argument proved the simultaneous vanishing of the three groups on the right of (1.5), it would force \(\Delta=s\), meaning every curvilinear point is reduced. It would not itself make \(s=0\). More generally, a uniform bound for their displayed weighted sum would bound \(\Delta-s\) and hence \(k_*\).

## 7. Boundaries and source ledger

This note gives no unconditional bound for \(k_*\), \(\Delta\), or \(V\). It constructs no actual CY minimum-selector example with nonempty finite base. The ring \(S\) and its trace data come from the assumed actual source; their deformations are not replacements for the source. In particular no auxiliary moving cube is compared with the minimum integral movable volume. The original source-recovery threshold \(\tau\), global Hodge/birational boundedness, and deformation finiteness of all smooth models remain separate.

Current own-unit inputs, read directly at the continuation based on **05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc**:

- `work/finite-base-cubic-recovery.md`: actual regular triples, \(T=B\sqcup\Gamma\), trace images in every degree, \(q_3=\Delta\), and recovery of all local curvilinear algebras from degrees two and four.
- `work/curvilinear-small-image.md` and `work/curvilinear-cohomology-budget.md`: distinguish the full CY ample model from the normalized first image, and record the independent \(\lambda\) and thickness constraints. Their first-image results are not used to infer cotangent lifting.
- `work/low-chern-cone-cutoff.md`: precise conditional full-cone negative cutoffs and their additional HN/bridge dependencies.

Historical same-unit references, all in **TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892**:

- `research/calabi-yau-threefold-hodge-bounds/work/finite-base-cusp-tangent-lifting-barrier.md`, blob **0a3e8843a4d951a47a6c9e12f5a6fd4cdc839239**: the existing cusp quotient and regular-slice cotangent comparison, including all higher groups for three cuts. Read in full; the present note does not claim this lifting barrier as new.
- `research/calabi-yau-threefold-hodge-bounds/work/finite-base-multiplication-and-deformation.md`, blob **b5e46e2f34b1aaec0dcc26b0620505daa3189c2b**: relative multiplication detects finite-base persistence but does not force global deformation nonvanishing.
- `research/calabi-yau-threefold-hodge-bounds/work/curvilinear-base-parameter-square-zero.md`, blob **be7778848d876a6427fb56d5abb18b41cf56945a**: actual smooth curvilinear parameter ideals have no residual parameter thickening; the multiplicity-two variant does not itself produce a negative tangent.
- `research/calabi-yau-threefold-hodge-bounds/work/finite-base-degree-seven-obstruction-vanishing.md`, blob **2f96e218c8ddb786e5d6cdede898c3b80c282edf**: its full-ring cutoff concerns weights at most minus seven, and therefore does not remove (6.4).
- `research/calabi-yau-threefold-hodge-bounds/work/finite-base-multiplicity-sextic-vanishing.md`, blob **ed24be3354146689859ef18b652cfb34f540f0f3**: checked to avoid confusing a top-weight vanishing theorem with a forcing theorem.

Primary source statements opened directly: Stacks Project, https://stacks.math.columbia.edu/tag/08SM (first-order algebra deformations), https://stacks.math.columbia.edu/tag/08QR (cotangent transitivity), and https://stacks.math.columbia.edu/tag/08SH (regular quotient and lci presentation). The new Frobenius normalization, graded closure, and nontriviality arguments are proved explicitly above rather than attributed to those references.

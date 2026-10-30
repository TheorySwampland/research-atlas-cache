# Surviving exceptional surfaces control every remaining first-image defect

Date: 2026-10-30 UTC. Continuation of the actual source-recovery attempt through 05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc. This note strengthens the general first-image analysis by localizing every remaining defect over surviving exceptional surfaces and bounding its divisorial part.

## 1. What is new, and the two layers of hypotheses

Use the actual normalized first-image graph from general-first-image-contraction.md:
\[
\beta:\mathcal B=\operatorname{Norm}\operatorname{Bl}_{J}T\to T,\qquad
b:\mathcal B\to Y,
\]
\[
P=\beta^*A,\qquad M=b^*B,\qquad F=P-M=\sum_i b_iE_i\ge0.
\tag{1.1}
\]
Here \(T,Y,\mathcal B\) are normal projective threefolds; both \(\beta\) and \(b\) are projective birational; \(A,B\) are ample Cartier; \(F\) is effective Cartier, \(-F\) is \(\beta\)-ample; and the combined map
\[
(\beta,b):\mathcal B\longrightarrow T\times Y
\]
is finite. The \(E_i\) are the actual Rees exceptional divisors over a source base of codimension at least two. All \(b_i\) are positive integers.

Separate two hypotheses carefully.

- **Graph layer:** the data in (1.1), with the preceding finiteness, do not need minimum selection, CY singularities of \(\mathcal B\), or a Du Val theorem. The negativity arguments in §§2–4 operate at this layer.
- **Actual selector layer:** the current source \(X\) is smooth strict CY, \(H\) is the actual minimum selector, \(f:X\to T\) is small, and actual section atomicity holds. The earlier defect and section-count inequalities supply the already proved exclusion of non-\(\beta\)-exceptional \(b\)-contracted primes. This layer is needed to convert the graph statements into smallness criteria and counts for *all* remaining \(b\)-exceptional divisors.

Write
\[
d=M^3>0,\qquad V=P^3=H^3,\qquad \Delta=V-d,
\]
and
\[
e_i=PME_i+M^2E_i\in\mathbf Z_{>0},\qquad
\Delta=\sum_i b_i e_i.
\tag{1.2}
\]
The strict positivity in (1.2) is already established using the finite graph map. The only possible image dimensions for \(E_i\) under \(b\) are one and two.

Call an index **surviving** if \(\dim b(E_i)=2\), and **contracted** if \(\dim b(E_i)=1\). For notation only, split the Weil divisor
\[
F=F_{\rm surv}+F_{\rm exc}.
\tag{1.3}
\]
The individual terms in (1.3) need not be \(\mathbf Q\)-Cartier. No intersection or negativity argument below assumes that they are.

The new results are:

1. \(b\) is an isomorphism away from the images of the surviving exceptional surfaces. Every remaining exceptional image curve lies inside at least one such surface image.
2. Every connected component of the actual Rees support contains a surviving divisor. In particular, a single isolated Rees divisor cannot be contracted by \(b\).
3. Under the actual selector hypotheses, a base whose Rees support has only one prime in each connected component makes \(b\) small. This includes a reduced integral local-complete-intersection curve base, and suitable disjoint unions, not just finite curvilinear bases.
4. The common exceptional-image kernel only needs restriction to surviving divisors, improving its rank cost from \(3\Delta\) to \(3\alpha\), where \(\alpha=FM^2\).
5. The total weighted budget of the remaining divisorial contractions is at most
   \[
   \Delta_{\rm exc}\le V-\sqrt{Vd}
   =\frac{\Delta}{1+\sqrt{d/V}}
   =(\tfrac12+o(1))\Delta.
   \]
   This last asymptotic is only in the original residual \(\Delta/V\to0\).

None of these results constructs a new CY source class or proves \(V\) bounded.

## 2. Relative ampleness and the precise negativity input

### Lemma 2.1

Both \(P\) and \(F\) are \(b\)-ample. In particular, for every irreducible \(b\)-contracted curve \(C\),
\[
F\cdot C=P\cdot C>0.
\tag{2.1}
\]

**Proof.** On \(T\times Y\to Y\), the pullback of \(A\) from \(T\) is relatively ample. Its pullback under the finite graph morphism is \(P\), hence \(P\) is \(b\)-ample. Tensoring with the pullback of \(\mathcal O_Y(-B)\) does not change relative ampleness, and \(F=P-b^*B\). This proves the claim.

Equivalently, the finite graph ensures that \(\beta\) cannot also contract a curve contracted by \(b\). Thus \(P\cdot C=A\cdot\beta_*C>0\), and \(M\cdot C=0\). \(\square\)

We use the standard negativity lemma only in the following form:

> If \(h:Z\to U\) is proper birational between normal varieties and \(D\) is an \(h\)-exceptional \(\mathbf R\)-Cartier divisor that is \(h\)-nef, then \(D\le0\).

A directly checked primary statement is Fujino, *Fundamental Theorems for the Log Minimal Model Program*, Lemma 4.16(1), printed p. 740 / PDF p. 14. Apply it with the divisor denoted \(B=-D\) there. The hypotheses require no canonical or \(\mathbf Q\)-Gorenstein target.

## 3. Every non-isomorphism is supported over a surviving exceptional surface

Set
\[
\mathcal H=\bigcup_{\dim b(E_i)=2}b(E_i)\subset Y,\qquad
U=Y\setminus\mathcal H.
\tag{3.1}
\]
This is a finite union of closed surfaces, hence a proper closed subset when nonempty.

### Theorem 3.1

At the graph layer,
\[
\boxed{b^{-1}U\longrightarrow U\text{ is an isomorphism}.}
\tag{3.2}
\]
Moreover,
\[
\boxed{b(\operatorname{Supp}F)=\mathcal H.}
\tag{3.3}
\]
Consequently every contracted image curve \(b(E_i)\) is contained in at least one surviving surface image \(b(E_j)\), and
\[
\operatorname{NonIso}(b)\subseteq\mathcal H.
\tag{3.4}
\]

**Proof.** Restrict the **whole Cartier divisor** \(F\) to \(b^{-1}U\). Its surviving components disappear there, so its remaining support is \(b_U\)-exceptional. It remains effective Cartier and \(b_U\)-ample, hence \(b_U\)-nef. The negativity lemma gives
\[
F|_{b^{-1}U}\le0.
\]
Effectivity makes this restriction zero.

Thus \(P=M=b^*B\) on \(b^{-1}U\). The divisor \(P\) is \(b\)-ample by Lemma 2.1, whereas \(b^*B\) is trivial on every fiber. A positive-dimensional proper fiber contains a curve, on which these two statements are incompatible. All fibers over \(U\) are therefore finite. Proper birationality to the normal target \(U\) now makes \(b_U\) an isomorphism.

The same restriction calculation says that no point of \(\operatorname{Supp}F\) lies over \(U\), so \(b(\operatorname{Supp}F)\subseteq\mathcal H\); the opposite containment is the definition of \(\mathcal H\). This proves (3.3). Each contracted image curve is irreducible and lies in a finite union of closed surfaces, so it lies in one of them. \(\square\)

The theorem includes the case with no surviving divisor: then \(U=Y\), forcing \(F=0\) and \(b\) an isomorphism. The previous point-unloading argument already showed that a nonzero defect cannot have *all* components contracted. The present result is a local support statement controlling every remaining image curve and every non-isomorphism point.

No Cartier property of \(F_{\rm surv}\), \(F_{\rm exc}\), or the surface images on \(Y\) has been invoked.

## 4. Connected Rees configurations cannot disappear completely

Let
\[
Z_1,\dots,Z_c
\]
be the connected components of \(\operatorname{Supp}F\), and let \(F_a\) be the sum of the terms of \(F\) supported on \(Z_a\).

### Cartier audit for the splitting

Each \(F_a\) is an effective Cartier divisor, although individual \(E_i\) may not be \(\mathbf Q\)-Cartier. Indeed the \(Z_a\) are pairwise disjoint closed subsets. On
\[
\mathcal B\setminus\bigcup_{h\ne a}Z_h
\]
use the Cartier divisor \(F\), and on \(\mathcal B\setminus Z_a\) use the zero Cartier divisor. On their overlap, all of \(F\)'s support is absent, so these Cartier divisors agree. They glue to \(F_a\).

### Theorem 4.1

Every nonempty \(Z_a\) contains a surviving \(E_i\).

**Proof.** Suppose all its prime components were \(b\)-exceptional. We show that \(F_a\) is \(b\)-nef.

For a \(b\)-contracted curve \(C\) not contained in \(Z_a\), an effective Cartier divisor not containing \(C\) has nonnegative degree on it. Hence \(F_a\cdot C\ge0\). If \(C\subset Z_a\), every other \(F_h\) restricts trivially to \(C\), because their supports are disjoint. Thus
\[
F_a\cdot C=F\cdot C=P\cdot C>0
\]
by Lemma 2.1. This proves nefness.

The divisor \(F_a\) would now be nonzero, effective Cartier, \(b\)-exceptional and \(b\)-nef, contrary to the negativity lemma. \(\square\)

Every contracted Rees divisor is therefore connected, through a chain of intersecting Rees divisors, to a surviving one. In particular it must meet another Rees divisor. Neither this statement nor Theorem 3.1 asserts that a particular contracted divisor must directly intersect the particular surviving divisor whose image contains its image curve.

### Corollary 4.2: an actual smallness criterion

Assume the actual selector layer, including the already proved exclusion of non-\(\beta\)-exceptional contracted primes. If each connected component of \(\operatorname{Supp}F\) has exactly one prime component, then \(b\) is small.

Indeed Theorem 4.1 makes all those prime components surviving, and the prior theorem excludes every other exceptional prime of \(b\).

This criterion does not assert that such a base vanishes. The surviving divisors are still extracted over the original CY source. Smallness of \(\mathcal B\to Y\) does not make \(Y\) a crepant CY flop model of \(X\).

### A positive-dimensional-base application with checked hypotheses

Suppose the actual base ideal on \(T\) is precisely the ideal of a reduced integral curve \(C\) regularly immersed in codimension two. Its ordinary blowup has exceptional divisor
\[
\mathbf P(\mathcal I_C/\mathcal I_C^2)\longrightarrow C,
\]
an integral projective-line bundle over \(C\). At its generic point the ordinary blowup is regular, because both \(T\) and the reduced curve are smooth at the generic point of \(C\). Finite normalization is therefore an isomorphism there.

Any prime of the normalized blowup over the ordinary exceptional divisor must map onto that divisor: finite morphisms preserve dimension. The generic isomorphism permits exactly one such prime. Thus the actual Rees support has one component, and Corollary 4.2 proves \(b\) small.

The same proof works componentwise for disjoint reduced integral regularly immersed curves and other disjoint base pieces already known to have a single Rees prime, such as the previously proved curvilinear point ideals. Ordinary positive powers of the curve ideal give the same blowup by the Veronese description and only change its coefficient in \(F\).

The assumptions “reduced integral” and “regularly immersed” are substantive. We do not assert that an arbitrary nonreduced local-complete-intersection ideal has a single Rees valuation, nor that a reducible connected curve base has only one exceptional prime after normalization.

## 5. The exceptional-image kernel only sees the surviving surfaces

Define the integral nonnegative defect
\[
\alpha:=FM^2
=\sum_{\dim b(E_i)=2} b_i M^2E_i.
\tag{5.1}
\]
The contracted divisors have \(M^2E_i=0\), so they contribute nothing to (5.1).

Let \(W_F\subset H^0(\mathcal B,M)=H^0(X,H)\) be the kernel of restriction to all reduced \(E_i\), as in the preceding first-image note. By Theorem 3.1,
\[
b(F_{\rm red})=\bigcup_{\rm surv}b(E_i).
\]
Since these sections come from \(H^0(Y,B)\), vanishing along every surviving \(E_i\) is already equivalent to vanishing along all of \(F_{\rm red}\). Thus
\[
\boxed{
W_F=
\ker\left[
H^0(\mathcal B,M)\longrightarrow
\bigoplus_{\rm surv}H^0(E_i,M|_{E_i})
\right].
}
\tag{5.2}
\]

The surface-image degree bound gives
\[
\boxed{
\operatorname{codim}W_F
\le\sum_{\rm surv}(M^2E_i+2)
\le3\alpha.
}
\tag{5.3}
\]
Here \(M^2E_i\) is a positive integer for every surviving \(E_i\), and \(b_i\ge1\). Consequently
\[
\boxed{\dim W_F\ge r-3\alpha,\qquad
0\le\alpha\le\Delta.}
\tag{5.4}
\]
For nonempty base, \(\alpha\ge1\). More precisely Theorem 4.1 gives
\[
c\le\#\{\text{surviving primes}\}\le\alpha,
\tag{5.5}
\]
where \(c\) is the number of connected Rees configurations.

This refines the prior \(r-3\Delta\) estimate. In particular the earlier source-prime exclusion argument can be applied under the weaker actual condition \(r-3\alpha\ge2\): its required kernel is the same space, and any non-\(\beta\)-exceptional contracted prime has image in \(\mathcal H=b(F_{\rm red})\).

The refinement also explains why merely making this kernel large does not exclude the remaining Rees contractions. Its vanishing along a contracted \(E_i\) is already forced by the surviving surface images; it supplies no new source-prime divisor. The trace of \(E_i\) on the source is zero as a divisor, because its center is a curve. Actual atomicity cannot be applied by pretending that this codimension-two center is a positive source divisor.

Whenever \(\dim W_F\ge2\), its moving source trace is still exactly \(H\), with complete volume \(V\). In the Hodge residual and with at least six sections, the earlier surface/curve-image arguments give three-dimensional image and
\[
M_{W_F}^3\ge\dim W_F-3\ge r-3\alpha-3.
\tag{5.6}
\]
This remains linear in \(V\) in the actual asymptotic range. The strengthened kernel is not a new sublinear source-volume construction.

## 6. At most half the original defect can support the remaining divisorial contractions

Define the actual integer
\[
\Delta_{\rm exc}
:=\sum_{\dim b(E_i)=1}b_iPME_i.
\tag{6.1}
\]
Every summand is positive. With the previously proved rational-image result,
\[
PME_i=\nu_i(A\cdot C_i)(B\cdot D_i),
\quad C_i=\beta(E_i),\quad D_i=b(E_i),
\quad \operatorname{Norm}D_i\simeq\mathbf P^1,
\tag{6.2}
\]
where \(\nu_i\ge1\) is the degree of the finite product correspondence. Rationality of \(D_i\) is not used to deduce any rationality of the other fibers.

Since
\[
\Delta=PMF+M^2F=PMF+\alpha,
\]
and all other mixed terms are nonnegative,
\[
\Delta_{\rm exc}\le PMF=\Delta-\alpha.
\tag{6.3}
\]

The historical mixed-intersection estimate gives a sharper explicit bound. It is independent of any \(F\le K\) or Du Val input: \(P^2F=0\) implies
\[
P^2M=V,\qquad PM^2=d+\alpha.
\]
On a smooth resolution, restrict the nef divisors \(P,M\) to a general smooth member of the generated \(|M|\). The surface Hodge index theorem gives
\[
(PM^2)^2\ge(P^2M)M^3=Vd.
\]
Thus
\[
\alpha\ge\sqrt{Vd}-d.
\tag{6.4}
\]
Combining (6.3)–(6.4) proves the new budget for the remaining divisorial contractions:
\[
\boxed{
\Delta_{\rm exc}
\le V-\sqrt{Vd}
=\frac{\Delta}{1+\sqrt{d/V}}.
}
\tag{6.5}
\]
The Hodge-index inequality itself is already in graded-normalization-cohomology.md; its application to the separately identified contracted-prime budget is the present refinement.

Under the actual source-prime exclusion theorem, all remaining \(b\)-exceptional primes occur in (6.1). Hence
\[
\boxed{
\#\{\text{\(b\)-exceptional primes}\}
\le\Delta_{\rm exc}
\le\left\lfloor V-\sqrt{Vd}\right\rfloor.
}
\tag{6.6}
\]
In the actual residual, \(\Delta<26m^3\) and \(V\ge m^4\), so \(\Delta/V\to0\) along any hypothetical sequence with \(V\to\infty\). Equation (6.5) becomes
\[
\Delta_{\rm exc}\le(\tfrac12+o(1))\Delta.
\]
For the uniform range \(m\ge468\), one can retain the concrete bound
\[
\Delta_{\rm exc}
<\frac{\Delta}{1+\sqrt{17/18}},
\tag{6.7}
\]
since \(\Delta/V<26/468=1/18\).

The original sublinear defect estimate is used only to state the asymptotic or numerical versions of (6.5). The exact theorem (6.5) does not iterate that estimate on a new variety.

## 7. Source recovery and the remaining gap

The support and connected-configuration results need only the normal graph layer. They neither require nor establish \(\mathbf Q\)-Gorenstein, canonical, or rational singularities of \(\mathcal B\) or \(Y\). In particular no canonical contraction theorem or \(K\)-negative ray-length theorem has been used.

If the separately qualified Du Val input is added, it still gives \(F_Z\le K_Z\) on the smooth source resolution and the known recovery endpoint for the original \(H\)-series. That inequality does not change the divisor-class trace of the large kernel: it remains \(H\). The actual original first-image volume is \(d=V-\Delta\), already asymptotic to \(V\). No small auxiliary budget is supplied by the present kernel or by merely replacing a contraction target with a rational curve.

There are now concrete possibilities for further progress:

- prove that the actual base has one Rees prime in each connected support component, which would close all remaining divisorial contractions of \(b\);
- control the mixed configurations where contracted Rees divisors meet configurations containing surviving ones, subject to the incidence statement (3.4) and weighted budget (6.5);
- produce an actual source divisor outside the present \(H\)-ray construction and control its complete movable volume.

Even a proof that \(b\) is small would not by itself eliminate the surviving extracted divisors, the original base defect, or the source-volume recovery cost. These distinctions prevent a single first-image refinement from being promoted to global Hodge or birational boundedness, or to deformation finiteness of all smooth models.

## 8. Sources and evidence status

- O. Fujino, [Fundamental Theorems for the Log Minimal Model Program](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf), Publ. RIMS 47 (2011), 727–789, Lemma 4.16(1), printed p. 740 / PDF p. 14. The normal-variety, proper-birational, and nef Cartier hypotheses were read directly. Its sign is used with \(B=-D\), not with \(B=D\).
- [Stacks Project, Lemma 29.38.7, Tag 0892](https://stacks.math.columbia.edu/tag/0892), for preservation of ampleness under finite pullback, applied over affine opens of \(Y\).
- [Stacks Project, Lemma 42.59.11, Tag 0FVA](https://stacks.math.columbia.edu/tag/0FVA), whose proof explicitly identifies the exceptional divisor of a regular-immersion blowup with the projectivized conormal bundle. This is the only regular-immersion fact used in the positive-dimensional-base application.
- Current general-first-image-contraction.md: the actual graph, first-image birationality, rank bounds, source-prime exclusion, positive integral budgets, and rationality of remaining image curves.
- Current graded-normalization-cohomology.md, §6: the earlier mixed Hodge-index inequality reused in (6.4).
- Current degree-one-point-unloading.md, §6: the earlier global observation that some residual exceptional divisor survives when the base defect is nonzero. The local support theorem and connected-component criterion above strengthen that observation.

All actual selector and inherited-proof qualifications remain unchanged. The optional Du Val input is explicitly separated and is unnecessary for every new theorem in this note.


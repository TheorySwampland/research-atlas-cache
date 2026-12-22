# Two abelian pencils: an actual full-class selector and the shared-divisor obstruction

Date: 2026-10-30 (Asia/Shanghai). Status: a proved geometric entry criterion for
the full fixed-birational-class problem, together with an obstruction to a
regular pencil-moving descent. The general unbounded-cost regime is still
open.

The canonical-cover theorem used below is already established in the
reference; the infinite-fundamental-group splitting is classical. The new
entry criterion combines two actual pencils and identifies exactly when their
product has no divisorial fibres. It then supplies an isomorphism marking and
coefficient one, rather than a postulated bound for an optimized threshold.

## 1. Two actual pencils produce a surface-valued Chern-null contraction

Let \(Y\) be a smooth strict projective Calabi–Yau threefold. Let
\[
f_i:Y\longrightarrow C_i\simeq\mathbb P^1,\qquad i=1,2,
\tag{1}
\]
be contractions whose general fibres are abelian surfaces. Write \(F_i\) for
their numerical fibre classes and suppose that their rays are different.
These are morphisms on the same smooth model, not rational maps obtained by
transporting a pencil through an arbitrary flop.

**Proposition 1.** The Stein factorization of \((f_1,f_2)\) gives
\[
Y\xrightarrow{h}B\xrightarrow{\pi}\mathbb P^1\times\mathbb P^1,
\tag{2}
\]
where \(B\) is a normal projective surface, \(\pi\) is finite, and \(h\) is a
\(c_2\)-contraction. Moreover, \(h\) is equidimensional if and only if no prime
divisor on \(Y\) is vertical for both pencils.

**Proof.** If the image of \((f_1,f_2)\) had dimension one, its normalization
would map finitely onto each \(C_i\). Connectedness of the fibres of \(f_1\)
forces the first finite map to have degree one: otherwise a general fibre of
\(f_1\) would be a disconnected union of fibres of the Stein factor.
The same holds for \(f_2\). Thus the two pencils would agree up to an
isomorphism of their bases, contrary to the hypothesis on their rays.
Consequently the image is the whole product, and (2) has the asserted
dimensions.

The divisor
\[
L=F_1+F_2=h^*\pi^*\mathcal O(1,1)
\tag{3}
\]
is semiample of numerical dimension two. The pullback
\(\pi^*\mathcal O(1,1)\) is ample because \(\pi\) is finite. For a smooth general
fibre \(S_i\), adjunction and its trivial normal bundle give
\[
c_2(Y)F_i=c_2(S_i)=0.
\tag{4}
\]
Hence \(c_2(Y)L=0\), which is precisely the required \(c_2\)-contraction
condition.

A two-dimensional component of a fibre of \(h\) is a prime divisor sent to a
point by both \(f_i\). Conversely, such a prime is sent to a finite fibre of
\(\pi\), hence to a point of \(B\), and is a two-dimensional component of a
fibre of \(h\). There are no zero-dimensional fibres of a dominant morphism
from a threefold to a surface. This proves the final assertion. \(\square\)

Thus the relevant extra geometric input is the absence of a **common
vertical prime**, not merely the existence of two numerical null rays.

## 2. The inherited canonical-cover theorem

We use the complete argument in the reference's
[quotient-zero-contraction.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/quotient-zero-contraction.md).
Its primary input is
[Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*, §3, immediately
before Theorem (3.6)](https://arxiv.org/pdf/math/9909175#page=27):
the base \(B\) of a surface-valued \(c_2\)-contraction is klt, has torsion
canonical class, and its global index-one cover
\[
q:T\longrightarrow B
\tag{5}
\]
is a finite cyclic cover, étale in codimension one, with \(T\) a normal K3
surface or an abelian surface. The theorem applies to \(K_Y\sim0\) and
\(h^1(Y,\mathcal O_Y)=0\); simple connectivity is not an assumption.

For completeness, the implication needed here is short. Suppose that \(h\)
in (2) is equidimensional. Normalize the main component of
\(Y\times_B T\), obtaining a finite map \(p:\widetilde Y\to Y\).
Connected fibres of \(h\) make the function field of \(B\) algebraically
closed in that of \(Y\). The index-one extension is therefore linearly
disjoint from the latter field, so this main component is connected and has
the degree of \(q\).

The cover \(q\) is étale off finitely many base points. Equidimensionality
makes their inverse image in \(Y\) have codimension at least two.
[Purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB)
therefore makes \(p\) étale everywhere. In particular, \(\widetilde Y\) is
smooth with trivial canonical bundle. The nonzero two-form on
\(T_{\mathrm{reg}}\) pulls back and extends across the codimension-two
preimage of \(T_{\mathrm{sing}}\). It is nonzero by dominance in
characteristic zero. Hodge symmetry and Serre duality imply
\[
h^1(\widetilde Y,\mathcal O_{\widetilde Y})
=h^2(\widetilde Y,\mathcal O_{\widetilde Y})
=h^{2,0}(\widetilde Y)>0.
\tag{6}
\]
Thus \(\pi_1(\widetilde Y)\), and hence \(\pi_1(Y)\), is infinite.

We have not applied purity through a divisorial fibre. Such fibres are
exactly the obstruction isolated in Proposition 1.

## 3. Infinite fundamental group gives an isomorphism marking

**Lemma 2.** A smooth projective Calabi–Yau threefold with a finite étale
cover by an abelian threefold or by \(S\times E\), with \(S\) a K3 surface and
\(E\) an elliptic curve, admits no small projective birational contraction.
Consequently every smooth minimal model in its birational class is
isomorphic to it.

**Proof.** Suppose \(a:Y\to W\) were a small projective birational
contraction. Let \(p:V\to Y\) be the stated finite étale cover and take the
Stein factorization of \(a\circ p\):
\[
V\xrightarrow{\widetilde a}\widetilde W\longrightarrow W.
\tag{7}
\]
The second map is finite and the first is projective birational. Over the
locus where \(a\) is an isomorphism, \(\widetilde a\) is an isomorphism too.
Its exceptional locus therefore has codimension at least two. A contracted
rational curve of \(a\) lifts to rational curves on \(V\), since its
normalization is \(\mathbb P^1\) and the cover is étale.

An abelian variety has no rational curves, excluding the first covering
type. On \(S\times E\), every rational curve is contained in
\(S\times\{e_0\}\); write its image as \(C\times\{e_0\}\). All
\(C\times\{e\}\), for \(e\in E\), are algebraically and numerically
equivalent. If one is contracted by \(\widetilde a\), all have degree zero
against the pullback of an ample divisor on \(\widetilde W\), so all are
contracted. The exceptional locus then contains \(C\times E\), a divisor,
contradicting smallness.

Finally, birational maps between the stipulated smooth minimal
threefolds factor into flops, as in the flop-connectivity input already used
throughout this attempt. A nontrivial such factorization would start with a
small contraction of \(Y\), which has just been excluded. \(\square\)

The required finite étale splitting for every smooth strict CY3 with
infinite fundamental group is the classical Beauville decomposition in
dimension three; see
[Oguiso–Sakurai, §§0, 2](https://arxiv.org/pdf/math/9909175).
No assertion about a merely quasi-étale singular quotient is substituted
for this smooth étale cover.

Consequently every smooth strict CY3 with infinite fundamental group
already has a unique ordinary smooth birational model. The two-pencil
criterion below detects this situation using actual morphisms on the seed.

**Theorem 3 (full-class selector from two pencils).** If \(Y\) has two
nonproportional abelian surface pencils with no common vertical prime
divisor, every smooth strict projective CY3 birational to \(Y\) is
isomorphic to \(Y\).

In particular, for the original seed \(Z=Y\) and any very ample integral
\(H\), every such model \(X\) admits an actual isomorphism marking
\(\phi:X\to Z\) and an effective member
\[
T\in|\phi^*H|,\qquad (X,T)\ \text{lc}.
\tag{8}
\]
Thus \(\varepsilon(Z,H)=1\) is valid for the entire birational class.

**Proof.** Proposition 1 and §2 give infinite fundamental group. Apply the
finite étale splitting and Lemma 2. Choose any smooth member of the very
ample system \(|H|\) and transport it through an isomorphism. This choice
of a smooth member is a construction in this special class, not an added
normality or smoothness requirement on the general research target.
\(\square\)

If a different marked smooth seed is already given in the same birational
class, Lemma 2 makes it isomorphic as well, so the conclusion still applies
to its original unscaled very ample system. The actual lc-member bridge
then applies automatically; choosing an isomorphism eliminates all
virtual flop corrections.

## 4. Finite fundamental group forces a shared divisor

The contraposition is useful for deciding whether a proposed regular
pencil switch can solve the remaining selection problem:
\[
\pi_1(Y)\text{ finite}
\quad\Longrightarrow\quad
\text{every pair of distinct abelian pencils has a common vertical prime}.
\tag{9}
\]

Only finitely many primes of a fixed pencil can participate in (9).
Indeed, if a fibre has irreducible reduced support \(E\), even when the
fibre itself is multiple, its numerical class is proportional to \(F\).
If \(E\) were also vertical for a second pencil \(F'\), then
\(FF'A=0\) for an ample \(A\). On a smooth sufficiently ample surface
section, the nonzero nef restrictions of \(F,F'\) have square zero.
The Hodge index theorem makes orthogonal such classes proportional;
injectivity of numerical restriction gives proportionality on \(Y\).
This contradicts the distinct-ray hypothesis. Hence every common prime
is a component of a reducible fibre. The union
\(\mathcal E_f\) of these components is finite, because the fibration is
smooth over the complement of finitely many points.

**Corollary 4 (periodic-divisor obstruction).** Assume that
\(\pi_1(Y)\) is finite. If \(g\in\operatorname{Aut}(Y)\) has an infinite
orbit on the ray of an abelian surface pencil \(f\), some member of
\(\mathcal E_f\) is periodic under \(g\). After replacing \(g\) by a
positive power, a prime divisor \(E\in\mathcal E_f\) is fixed and is
vertical for every pencil in that power-orbit.

**Proof.** For every nonzero integer \(n\), \(F\) and \(g^{n*}F\) are
nonproportional. By (9), they have a common vertical prime, which belongs
to both \(\mathcal E_f\) and \(g^{n*}\mathcal E_f\). There are finitely
many ordered pairs of primes in \(\mathcal E_f\). For some pair
\((E_i,E_j)\), the equality \(g^{n*}E_i=E_j\) therefore holds at two
distinct integers \(n\), giving a nonzero period of \(E_i\).
A positive power fixes \(E_i\). Applying that power to the original
fibre containing \(E_i\) proves the last assertion. \(\square\)

In particular, if all fibres of an abelian pencil are irreducible, a
finite-fundamental-group seed admits no second distinct abelian pencil,
and every regular automorphism preserves its ray. More generally, an
infinite regular orbit must retain the stated common vertical geometry.

This does not exclude an absolute **birational** switch: the transform
of a nef fibre class by a nonregular selfmap need not be nef, so it does
not automatically give two morphisms on one model. Nor does a common
vertical divisor alone bound its flop corrections. Those are genuine
remaining gaps.

## The separate base-null-ray issue

The construction here starts from two actual morphisms. Producing one of
them from a nef isotropic base class requires an additional argument.
[elliptic-kernel.md, Lemma 3](elliptic-kernel.md) supplies it in the actual
CY3 base setting using Ambro's effective klt boundary, strictness,
Riemann–Roch and surface log abundance. The non-torsion rational-surface
warning and its precise reconciliation are retained in
[elliptic-null-ray-gap.md](elliptic-null-ray-gap.md); nefness alone is
not used as a semiampleness theorem.

## Scope at the three finiteness layers

Theorem 3 covers an entire fixed birational class, so the inherited
alternating deformation/birational-component comparison applies to this
class. The bounded-base-Chern theorem of the preceding batch covers
many additional sectors, including the shared-divisor case when its
cost is bounded.

Neither result supplies bounded representatives across all birational
classes. The finite-fundamental-group case with common vertical primes,
nonregular pencil changes, and unbounded optimized horizontal cost
remains outside this new full-class criterion. Consequently no global
smooth deformation-finiteness claim is made.



## Sixth-batch continuation

The shared-divisor branch is refined in [persistent-branch-localization.md](persistent-branch-localization.md): a fixed finite set of ramified prime valuations persists through arbitrary smooth markings and meets every flopping curve. [nonregular-pencil-return.md](nonregular-pencil-return.md) extends the periodic-prime obstruction from regular automorphisms to arbitrary actual birational selfmaps whenever infinitely many iterates return to actual pencils.

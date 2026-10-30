# Absolute model selection from bounded fibre Chern values

Date: 2026-10-29. Third batch of the same attempt. Status: a proved bounded-fibre-Chern sector for arbitrary fibrewise birational symmetry, including nonregular maps. It supplies a finite actual atlas and members of the original unscaled hyperplane systems. It does not bound the fibre Chern value for every smooth model of an arbitrary seed.

The key change from the preceding K3 collar is that a relative reducer need not preserve an absolute splitting or keep an ample class near the fibre ray. Instead, it places that class in a fixed rational cone with lineality equal to the base-pullback space. A bound on the Chern restriction to that space makes the cone usable in a shifted integer antichain argument. Thus the absolute lift cocycle need not be bounded in this sector.

**Fourth-batch continuation.** [kernel-translation.md](kernel-translation.md) handles the additional kernel of every abelian surface fibration over a curve by actual regular translations. [elliptic-kernel.md](elliptic-kernel.md) treats an extra elliptic kernel by a proved semiample class on its surface base and an actual abelian surface pencil. Together they remove hypothesis (1.1) from the finite-sector conclusion for every nontrivial fibration of a strict CY3. The theorem and proof below retain their original, useful kernel-equality scope.

## 1. Geometric hypotheses and statement

Let \(f:Y\to B\) be a projective contraction, where \(Y\) is a smooth strict projective Calabi–Yau threefold and \(0<\dim B<3\). Write
\[
V=N^1(Y)_{\mathbb R},\qquad
W=N^1(Y/B)_{\mathbb R},\qquad
q:V\longrightarrow W,\qquad
C=\overline{\operatorname{Mov}}(Y).
\]
The substantive numerical-kernel hypothesis is
\[
\ker q=f^*N^1(B)_{\mathbb R}=:K.
\tag{1.1}
\]
It holds for every K3 fibration over a curve, as proved in [relative-marking.md](relative-marking.md), without a finite or virtually regular group assumption. It also holds in the finite fibrewise-group situation of [marking-selection.md](marking-selection.md). It is not automatic for elliptic or abelian fibrations with generic \(\operatorname{Pic}^0\) directions.

Fix an ample integral divisor \(A_B\) on \(B\), put \(L=f^*A_B\), and fix an integer \(M\ge0\). For a compatible marking \(\phi:X\dashrightarrow Y\), put
\[
c_\phi(D)=c_2(X)\cdot\phi^*D.
\]
The class \(L\) is nonbig and semiample on \(Y\); its transform need not be nef on \(X\).

**Theorem 1.** Under (1.1), the collection
\[
\mathcal X_{f,M}
=\{X:\text{some marking }\phi:X\dashrightarrow Y
               \text{ satisfies }c_\phi(L)\le M\}/\simeq
\tag{1.2}
\]
is finite. The theorem allows every element of \(\operatorname{Bir}(Y/B)\), including nonregular maps. No bound on its cardinality or its regular subgroup's index is imposed.

Given any fixed marking \(\psi:Y\dashrightarrow Z\) and any very ample integral \(H\) on \(Z\), there are a finite list of chosen markings \(\theta_i:X_i\dashrightarrow Z\), one general \(S\in|H|\), and a positive rational \(\varepsilon_{f,M}\) such that every ordinary model in (1.2) admits an actual marking \(\theta\) with
\[
T=\theta_*^{-1}S\in|\theta^*H|,
\qquad (X,\varepsilon_{f,M}T)\text{ log canonical}.
\tag{1.3}
\]
Neither normality nor smoothness of \(T\) is required.

This is a theorem for each prescribed finite bound \(M\), rather than a definition of an optimized threshold together with a positivity assumption. Its marking reduction and the reason for the finite atlas are constructed below.

## 2. A finite relative cone and actual absolute lifts

The relative cone theorem of [Li, arXiv:2309.04673v1, Theorem 1.3 and the proof of Corollary 6.3](https://arxiv.org/pdf/2309.04673) applies in relative dimension at most two. It supplies a rational polyhedral cone
\[
Q\subseteq\operatorname{Mov}(Y/B)
\tag{2.1}
\]
in the actual relative movable cone, whose fibrewise birational translates cover the rational relative movable classes. We use this actual-cone statement, not only a weak fundamental domain in an unspecified closure. No pointedness assumption on the relative cone is needed here.

Choose finitely many relatively movable Cartier divisors whose numerical classes generate \(Q\), after taking positive multiples. Twisting each by a sufficiently large ample pullback from \(B\) makes it globally movable: global generation of the corresponding coherent direct image does not create a divisorial base component. Denote the resulting actual globally movable integral divisors by
\[
L_1,\ldots,L_r,\qquad
Q=\operatorname{Cone}(q(L_1),\ldots,q(L_r)).
\tag{2.2}
\]
The twists are chosen for this finite list only.

Set
\[
P=K+\operatorname{Cone}(L_1,\ldots,L_r).
\tag{2.3}
\]
It is rational polyhedral, with the whole vector space \(K\) among its allowed directions. In particular it need not lie in the effective or movable cone. This is intentional: the proof will control Chern evaluation on both signs of a basis of \(K\).

Let \(A_X\) be an integral ample divisor on a supplied marked model \(X\), and let \(A\in V\) be its strict transform. Then \(A\) is integral, big movable on \(Y\), and \(q(A)\) is a rational actual relative movable class. By (2.1), choose an actual \(g\in\operatorname{Bir}(Y/B)\) so that
\[
q(g^*A)\in Q.
\tag{2.4}
\]
Since the class \(g^*A\) is an actual transform of the same ample divisor on the same ordinary model, changing the marking to
\[
\phi'=g^{-1}\circ\phi
\tag{2.5}
\]
puts its marked ample chamber through \(g^*A\). Equation (1.1) and (2.2) imply
\[
g^*A\in P.
\tag{2.6}
\]
Indeed subtracting a nonnegative combination of the \(L_i\) with the same relative class leaves an element of \(K\). Its coefficients may have either sign; no control of this absolute lift is being assumed.

The group is over \(B\), so every pullback from \(B\) is fixed. Consequently
\[
c_{\phi'}|_K=c_\phi|_K,\qquad
c_{\phi'}(L)=c_\phi(L)\le M.
\tag{2.7}
\]
This invariant bounded restriction is what replaces the invariant splitting used in the preceding virtually regular K3 result.

## 3. A bounded base value gives finitely many Chern restrictions

Choose ample integral Cartier classes \(A_1,\ldots,A_k\) forming a real basis of \(N^1(B)_{\mathbb R}\), and set \(F_a=f^*A_a\). Such a basis exists because the ample cone is open and rational Cartier classes span \(N^1(B)\).

Choose integers \(n_a>0\) so that \(n_aA_B-A_a\) is ample. Both \(F_a\) and \(n_aL-F_a\) belong to \(C\). Movable Chern nonnegativity, valid on every marked smooth model, gives
\[
0\le c_{\phi'}(F_a)
\le n_a c_{\phi'}(L)
\le n_aM.
\tag{3.1}
\]
These are integral values. Thus only finitely many restrictions \(c_{\phi'}|_K\) can occur.

This step requires bounding one ample base-pullback value, not choosing independent bounds on all base directions. It also explains why extra generic-\(\operatorname{Pic}^0\) kernel directions cannot silently be included: the two movable classes used in (3.1) need not control those directions.

## 4. The shifted antichain

For a selected marked chamber meeting \(P\), record the vector
\[
\mathbf v_\phi=
\bigl(
 c_\phi(F_a),\ n_aM-c_\phi(F_a)\ (1\le a\le k);
 c_\phi(L_i)\ (1\le i\le r)
\bigr)
\in\mathbb Z_{\ge0}^{\,2k+r}.
\tag{4.1}
\]
Nonnegativity of the last coordinates follows because every \(L_i\) is actually movable. The two coordinates for each \(F_a\) express its bounded value using a fixed shift.

Suppose two distinct selected compatible marked chambers satisfy
\(\mathbf v_\phi\ge\mathbf v_\eta\) coordinatewise. The two opposite coordinates in (4.1) force
\[
c_\phi|_K=c_\eta|_K,
\qquad
c_\phi(L_i)\ge c_\eta(L_i)\quad\text{for every }i.
\tag{4.2}
\]
Choose a rational class \(A'\in P\) ample on the \(\phi\)-model. Write
\[
A'=k'+\sum_i a_iL_i,\qquad
k'\in K,\quad a_i\ge0.
\]
The signs of the coefficients in \(k'\) do not matter because the two Chern restrictions agree there. Hence (4.2) gives
\[
c_\phi(A')\ge c_\eta(A').
\tag{4.3}
\]
On the \(\eta\)-model, \(A'\) is big movable. Direct \(A'\)-negative smooth flops to its ample \(\phi\)-model. Distinct marked chambers require at least one negative step, and the Chern transformation then gives the strict reverse inequality
\[
c_\eta(A')>c_\phi(A').
\tag{4.4}
\]
This contradiction also rules out equal vectors for distinct chambers.

Thus (4.1) is an injective antichain of nonnegative integer vectors. Dickson's lemma makes it finite. Each ordinary model in (1.2) admits the actual re-marking (2.5), so this finite set of marked chambers covers all of them. This proves Theorem 1's finiteness statement.

Equivalently, fix each of the finitely many Chern restrictions in (3.1) in turn and apply the antichain argument just to the nonnegative \(c_\phi(L_i)\). This shows directly why an unbounded signed absolute lift causes no problem once its Chern restriction is fixed.

There is no use of a universal lower bound for \(c_2\) on arbitrary prime divisors. Nor is (2.3) declared effective. Its nonmovable directions are controlled by the bounded restriction and the equalities forced in (4.2).

## 5. Actual members and the requested numerical bridge

For the finitely many resulting marked representatives, compose their markings with \(\psi:Y\dashrightarrow Z\). On a common log resolution for each complete transported system, write
\[
r_i^*\theta_i^*H=p_i^*H+\sum_E b_{iE}E,\qquad
K_{W_i}-r_i^*K_{X_i}=\sum_E a_{iE}E.
\]
The \(b_{iE}\) are nonnegative integers and \(a_{iE}+1>0\). Choose \(S\in|H|\) in the finite common Bertini open set and take
\[
\varepsilon_{f,M}
=\min\left(
\{1\}\cup
\left\{\frac{a_{iE}+1}{b_{iE}}:b_{iE}>0\right\}
\right)>0.
\tag{5.1}
\]
The strict transforms of that actual seed member give (1.3). This is exactly the original unscaled system; the auxiliary ample \(A_X\) used in (2.4) only selects the marking.

The reference's actual-pair specialization then gives
\[
q_j\le\lfloor2/\varepsilon_{f,M}\rfloor
\tag{5.2}
\]
for the selected hyperplane histories. The finite seed budget bounds the first-twist cohomology and Chern correction as in [model-finiteness.md](model-finiteness.md).

Formula (5.1) is a construction from a proved finite atlas. The antichain argument itself does not give an explicit maximum hyperplane degree from \(M\), and no such effective numerical formula is claimed. The theorem is nevertheless independent of assuming a positive optimized lc threshold or a finite ordinary-model list in advance.

## 6. K3 interpretation: bounded horizontal cost

For a K3 fibration over a curve, take \(L=F\), the class of a general fibre. Then \(c_2(Y)F=24\) and (1.1) always holds. In the common numerical wall notation, orient actual wall classes \(\beta\) by an ample seed divisor. Since \(F\) is nef on \(Y\), every seed-effective orientation satisfies \(F\beta\ge0\). The inherited inversion formula gives
\[
c_\phi(F)
=24+2\sum_{\beta\in I_\phi}w_\beta(F\beta).
\tag{6.1}
\]
The right-hand correction counts only walls horizontal over the base; vertical walls have \(F\beta=0\). Both \(w_\beta\) and a positive \(F\beta\) are positive integers. Therefore
\[
c_\phi(F)\le24+2N
\quad\Longrightarrow\quad
\sum_{\beta\in I_\phi,\ F\beta>0}w_\beta(F\beta)\le N.
\tag{6.2}
\]

**Corollary.** For every fixed \(N\), bounded horizontal first moment (6.2), with arbitrary intervening vertical modifications, allows only finitely many ordinary smooth models and supplies an actual original-system lc coefficient after re-marking.

This is stronger than the exact relative sector: \(N>0\) allows the transformed fibre class to be nonnef and the original map to the base to be rational. Horizontal \(H\)-degrees are not bounded directly by (6.2); the relative reduction and shifted antichain are the mechanism that controls them after choosing new markings.

The equality case \(N=0\) is exactly the relative-model locus. Every crossed wall is then \(F\)-trivial, so the history is over the base and the rational map extends. The more general support/morphism/contact equivalence is developed separately in [local-wall-geometry.md](local-wall-geometry.md).

In particular, if \(X_n\) are pairwise nonisomorphic, then for **every** choice of markings \(\phi_n:X_n\dashrightarrow Y\),
\[
c_{\phi_n}(F)\longrightarrow\infty.
\tag{6.3}
\]
Otherwise an infinite subsequence would lie in one finite collection (1.2). The minimum over all markings is attained because these values are nonnegative integers, and it too must diverge along such a sequence. This conclusion allows re-marking by the whole birational group, not only the subgroup preserving the displayed fibration: any marking with a bounded value would already put the ordinary model in (1.2).

Thus any genuine fixed-seed counterexample starting from a K3-fibred birational representative must have unbounded horizontal fibre cost after **all** choices of marking. Infinite vertical flops or repeatedly marked copies of one model do not supply such a counterexample.

## 7. Remaining bridge

The theorem removes nonregularity of the fibrewise group from the bounded-fibre-Chern sector. It does not establish a bound on (6.1) for every ordinary model. Finding such a bound, or another geometric mechanism covering the remaining unbounded horizontal sector, is still necessary for arbitrary fixed-seed selection.

For elliptic or abelian fibrations, the same theorem applies whenever (1.1) is separately proved. If the numerical kernel is larger, the relative cone theorem does not control its extra Chern coordinates or their transformation under translations; that issue is retained.

A bound valid for at least one marking of every smooth model would give a global fixed-seed selector and hence, by the reference's established closure theorem, a bounded alternating deformation/birational component. The present finite sectors alone do not give that coverage. Bounded representatives across all birational classes and global smooth deformation finiteness remain separate unresolved layers.

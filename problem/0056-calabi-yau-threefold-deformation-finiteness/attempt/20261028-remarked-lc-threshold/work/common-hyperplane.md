# One seed hyperplane for every marked model

Date: 2026-10-28. Status: a simultaneous actual-member construction. It removes the need to choose a new seed hyperplane when the smooth model or its marking changes, while leaving the uniform marking problem open.

## Statement

Fix a smooth strict projective Calabi–Yau threefold Z over the complex numbers and a very ample integral divisor H. For a marked smooth model (X,phi), write D_phi=phi^*H for strict transform and

\[
\tau(X,\phi)=\max_{T\in|D_\phi|}\operatorname{lct}(X,T),
\qquad
\sigma_H(X)=\max_{\phi:X\dashrightarrow Z}\tau(X,\phi).
\tag{1}
\]

Both maxima are justified in [the finite-sector theorem](model-finiteness.md); their existence is not assumed here.

**Simultaneous-member theorem.** There exists one very general smooth connected S in |H| such that, for every compatible marked smooth model (X,phi), its actual strict transform T_phi satisfies

\[
\boxed{\operatorname{lct}(X,T_\phi)=\tau(X,\phi).}
\tag{2}
\]

Consequently, for every unmarked smooth model X, some marking phi attains

\[
\boxed{\sigma_H(X)=\operatorname{lct}(X,\phi^{-1}_*S).}
\tag{3}
\]

The same S is used in (3) for all X. The transformed surfaces may be nonnormal, and their thresholds may still tend to zero on genuinely different models. The theorem is a construction of actual divisors, not a claim that a canonical surface ring controls their conductor.

## A finite geometric sector

First consider a finite set of compatible marked models (X_i,phi_i). Resolve each map and its complete transported system on a smooth W_i:

\[
r_i:W_i\longrightarrow X_i,\qquad
p_i:W_i\longrightarrow Z,
\]

\[
r_i^*D_i=p_i^*H+F_i,
\qquad F_i=\sum_E f_{i,E}E\ge0,
\qquad
K_{W_i}-r_i^*K_{X_i}=\sum_E a_{i,E}E.
\tag{4}
\]

Choose further blowups so that the exceptional divisor and F_i have simple normal crossings. The common section space is exactly H^0(Z,H), because the marking is an isomorphism in codimension one. Therefore p_i^*|H| is the moving part of the pulled-back complete system, not a substitute linear subsystem.

For each i, Bertini applied on W_i and to every stratum of its fixed normal-crossing divisor gives a nonempty Zariski open U_i in |H| with the following property. If S is in U_i, then p_i^*S is smooth, contains no exceptional component, and is transverse to the fixed divisor. Its pushforward T_i to X_i is the strict transform of S, with

\[
r_i^*T_i=p_i^*S+F_i.
\tag{5}
\]

The condition of containing no exceptional component is legitimate: S need not avoid every exceptional center of positive dimension, but can avoid containing any such center; point centers can be avoided entirely. Additional intersections over finitely many points do not change (5).

On this log resolution the coefficient-one moving divisor gives the cap at one. The remaining thresholds are precisely the fixed exceptional ratios, so

\[
\operatorname{lct}(X_i,T_i)
=\min\left\{1,\frac{a_{i,E}+1}{f_{i,E}}: f_{i,E}>0\right\}
=\tau(X_i,\phi_i).
\tag{6}
\]

Every special member has vanishing at least f_{i,E} on E and therefore cannot improve any binding exceptional ratio. The smooth moving part has multiplicity one, proving that (6) is the maximum over the original effective members.

The finite intersection of the U_i and the smooth connected hyperplane locus on Z is nonempty. It supplies one actual S and one positive rational coefficient

\[
\varepsilon_{\mathcal A}
=\min_i\tau(X_i,\phi_i)>0
\tag{7}
\]

for any supplied finite geometric atlas A of marked models. In particular this applies to the finite-degree atlas of [model-finiteness.md](model-finiteness.md) and the fibration-face atlas of [marking-selection.md](marking-selection.md). Formula (7) uses finitely many explicit log-resolution ratios; it is not an assumed lower bound over an unknown infinite collection.

## Passing to every marked model

For every integer m at least one, let A_m be the set of compatible marked models admitting an actual member with log canonical coefficient 1/m. By the finite-sector theorem,

\[
|\mathcal A_m|\le 2^{r_{2m}}<\infty.
\tag{8}
\]

Every marked model belongs to some A_m: its nonzero base ideal has positive lct on the smooth X, and a general member has the positive coefficient in (6). Hence

\[
\{\text{compatible marked smooth models of }Z\}
=\bigcup_{m\ge1}\mathcal A_m
\tag{9}
\]

is countable. Choose one representative and one log resolution for each of these countably many classes. The preceding construction produces a nonempty Zariski open U_i for each representative.

Over C, the complement of a countable union of proper Zariski closed subsets of projective space is nonempty and dense. For example, apply the Baire theorem to its compact complex topology, where every proper algebraic closed subset is nowhere dense. Choose S in the intersection of all the U_i and the smooth connected hyperplane locus. Equation (6) then holds simultaneously for every representative.

If another marked model is compatibly isomorphic to a chosen representative, its transform of this same S is the pullback of the representative's transform under that isomorphism. Its threshold is unchanged. This proves (2) for every marked model. The already attained marking maximum gives (3).

Only a very general S is asserted for the countably infinite collection. A single Zariski open set for all marked models is not claimed. For any finite sector, the stronger finite-open assertion above does hold.

## Effect on the original selection question

With this one fixed S, the desired fixed-seed assertion is equivalent to finding epsilon(Z,H)>0 such that each unmarked model X has a marking with

\[
(X,\varepsilon\,\phi^{-1}_*S)\quad\text{log canonical}.
\tag{10}
\]

The proof has actually supplied S and has shown that no exceptional special choice of a member can outperform its transform for a fixed marking. What remains is entirely the choice of marking as X changes. Equation (10) is not proved for arbitrary seeds.

The finite-sector theorem also shows that the set of marking-wise optimal threshold values has only finitely many values above any positive number. Thus any infinite set of different values can accumulate only at zero. The same conclusion holds for the optimized values in (3), and every infinite sequence of pairwise nonisomorphic models has optimized thresholds tending to zero. The simultaneous S makes this potential escape a statement about actual transforms of one fixed smooth surface, while preserving the distinction between different models and repeated markings.

The reference's `general-lc-selection.md` proves that these transformed surfaces can retain the entire canonical ring of S while their conductor corrections grow. Fixing S therefore removes a choice variable but adds no conductor bound. No conclusion about bounded representatives across all birational classes, or about global smooth deformation finiteness, follows from the simultaneous-member theorem alone.

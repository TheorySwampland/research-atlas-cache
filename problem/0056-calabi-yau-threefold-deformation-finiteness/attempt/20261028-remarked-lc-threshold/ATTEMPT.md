# Actual lc members after changing the marking

## Goal

For a fixed smooth strict projective Calabi–Yau threefold \(Z\) and a very ample integral divisor \(H\), seek \(\varepsilon(Z,H)>0\) such that every smooth strict projective \(X\) birational to \(Z\) admits an actual marking \(\phi:X\dashrightarrow Z\) and an effective
\[
T\in|\phi^*H|,\qquad (X,\varepsilon T)\ \text{log canonical}.
\]
Here \(\phi^*H\) means strict transform. Markings may be replaced, and \(T\) need not be normal or smooth. The fixed-birational-class question is kept separate from bounded representatives covering all birational classes and from the original global smooth deformation-finiteness problem.

## Route

Construct actual members using generic Du Val elephants and the base divisor on a common resolution; compare their valuative cost with the virtual first moment through directed complete-local refinements; count positive-threshold marked sectors by the seed's finite set of low-degree rays; and produce geometric marking atlases near actual fibration faces.

## Status

Completed research batch: **progress; the unrestricted fixed-seed positive lower bound remains open**. The reference is pinned to [535f63b](https://github.com/ACACIA0047/calabi-yau-threefold/commit/535f63be490220aa2c32d32dcb444323f30d7892); the working-repository intake was [00a6537](https://github.com/ACACIA0047/research-cache/commit/00a653727ca9a942994dd60e4f560813fb56fb67). The original problem, current handoff, four requested proofs and relevant earlier attempt were read before this continuation. Only this new attempt directory is changed.

## Conclusion

An actual lc member can now be constructed with coefficient \(\min\{1,5/(16S)\}\) from the original virtual first moment \(S\), including reducible extremal links; positive-threshold sectors have a direct finite marked-model bound, and a geometric fibration collar gives a real marking selector on its covered sector. What remains is to prevent the minimized cost from diverging across genuinely different models of an arbitrary fixed seed.

## Main result: from Chern cost to an actual member

For any marking \(\phi:X\dashrightarrow Z\), put \(D=\phi^*H\). Retain the reference's directed history and its virtual moments
\[
S_\phi=\sum_jq_j
=\frac{c_2(X)D-c_2(Z)H}{2},
\qquad
G_\phi=\sum_jq_j^3=H^3-D^3.
\]
The \(q_j\) include virtual multiplicities. The first expression is nonnegative and integral.

The new local and refinement arguments give
\[
\boxed{\exists\,T\in|D|:\quad
\left(X,\min\left\{1,\frac5{16S_\phi}\right\}T\right)
\text{ is lc}.}
\]
The coefficient is interpreted as one when \(S_\phi=0\). This is the original unscaled complete linear system.

The proof has three geometric steps.

1. For a smooth simple flop of length \(\ell\), compare the positive and negative restrictions of an actual auxiliary section on the same generic Du Val partial resolution. On its full minimal resolution the exceptional cycle is exactly
   \[
   z_i=2mq(A^{-1})_{iv_\ell}.
   \]
   Exact Cartan inversion gives
   \[
   (C_1,\ldots,C_6)=(1,4,12,24,48,60),
   \qquad F_L(v)\le C_\ell q A(v).
   \]
   The constants are independent of analytic width. Inversion of adjunction gives the threefold inequality, and the auxiliary multiple \(m\) cancels.
2. Refine each original reducible fibre over its completed local contraction base into a negative-directed finite chain of regular simple flops. These intermediate models need not globalize to projective threefolds. The actual local \(R^1\) length is constant under a simultaneous ordinary-curve deformation; Leray then gives
   \[
   S_\phi=\sum_i q_i\sum_{d=1}^{\ell_i}d\,n_{i,d}.
   \]
   The formal use of inversion of adjunction is justified by ADE polynomial approximation and lct continuity, rather than assumed.
3. Toda's \(n_{i,d}\ge1\) gives
   \[
   \sum_i C_{\ell_i}q_i\le\frac{16}{5}S_\phi.
   \]
   Crepancy lets the valuation inequalities add. The endpoint system \(|H|\) is free, so the telescoping divisor is exactly the pulled-back base divisor of \(|D|\). A general actual member on a log resolution proves the displayed bound.

The proof is in [local-elephant.md](work/local-elephant.md) and [local-refinement.md](work/local-refinement.md). The independent length-one calculation in [lc-geometry.md](work/lc-geometry.md) retains the sharper estimate
\[
\operatorname{lct}(X,T)\ge
\min\left\{1,
\left(\sum_i\frac{n_iq_i}{n_i+1}\right)^{-1}\right\}
\ge\min\{1,2/S_\phi\}
\]
when the supplied directed history consists of length-one links of widths \(n_i\).

### An attained numerical marking now produces an actual pair

The inherited integer minimization supplies a marking attaining
\[
\lambda_H(X)=
\min_\phi\bigl(c_2(X)\phi^*H-c_2(Z)H\bigr)=2\min_\phi S_\phi.
\]
The new construction turns this marking into a member and proves, for the optimized actual threshold,
\[
\boxed{\sigma_H(X)\ge
\min\left\{1,\frac5{8\lambda_H(X)}\right\},}
\]
with coefficient one if \(\lambda_H(X)=0\).

This is a quantitative conversion from an attained numerical selector to an actual pair. No uniform upper bound for \(\lambda_H(X)\) over all models is assumed or established.

## The numerical bridge works in both directions

The requested forward bridge is retained with its actual-pair hypothesis:
\[
(X,cT)\text{ lc}
\quad\Longrightarrow\quad
q_j\le Q=\lfloor2/c\rfloor.
\]
Let \(N_Z(\beta)\) be the seed genus-zero coefficient, summed over numerical torsion as in the reference, and put
\[
B_Q=\sum_{0<H\beta\le Q}(H\beta)\max\{N_Z(\beta),0\}.
\]
Only finitely many classes contribute. Coefficientwise invariance off the crossed ray and nonrepetition of an oriented ray give
\[
S_\phi\le B_Q,\qquad
h^1(X,D)\le\frac{Q^2-1}{6}B_Q,
\]
\[
h^1(X,2D)\le\frac{4Q^2-1}{3}B_Q,\qquad
c_2(X)D-c_2(Z)H\le2B_Q.
\]

The new construction supplies the quantitative reverse passage:
\[
\boxed{\text{a selected }Q\text{-truncated history}
\quad\Longrightarrow\quad
\exists T\in|D|,\
\left(X,\min\{1,5/(16B_Q)\}T\right)\text{ lc}.}
\]
If \(B_Q=0\), use coefficient one. Thus a geometric degree selector would now construct the requested members with a coefficient expressed in seed data. The existence of a degree selector for every model of an arbitrary seed is still open.

## Direct finite model count

Let \(r_Q\) be the number of positive numerical rays containing a class \(\beta\) with \(0<H\beta\le Q\) and \(N_Z(\beta)>0\). It is finite by bounded-degree stable maps.

The inherited inversion-set/Chern formula determines each \(Q\)-truncated endpoint Chern covector by a subset of these rays. Distinct compatible marked ample chambers have distinct Chern covectors. Consequently
\[
\boxed{\#\mathcal M_Q(Z,H)\le2^{r_Q},}
\]
and, for \(0<c\le1\),
\[
\boxed{
\#\{(X,\phi):\exists T\in|\phi^*H|,\ (X,cT)\text{ lc}\}/\simeq_Z
\le2^{r_{\lfloor2/c\rfloor}}.
}
\]
Compatible marked equivalence means an isomorphism \(u:X\to X'\) with \(\phi=\phi'\circ u\). Forgetting the marking can only decrease the count.

This is a direct fixed-seed conclusion. It does not need a movable boundedness theorem or a period map. [model-finiteness.md](work/model-finiteness.md) gives the proof and credits the reference's existing wall-moment and Chern-separation inputs.

It follows that \(\sigma_H(X)\) is an attained positive rational maximum, and every positive superlevel contains only finitely many ordinary model types. Hence every sequence of pairwise nonisomorphic models satisfies
\[
\sigma_H(X_n)\longrightarrow0.
\]
Attainment alone also follows from ACC; the additional result here is the finite geometric sector and its explicit count. Bad repeated markings of one model do not satisfy this sequence hypothesis.

There is also [one very general seed hyperplane](work/common-hyperplane.md) \(S_0\in|H|\) whose transform realizes the marking-wise maximum simultaneously on every compatible marked model. This uses countability from the finite sectors and countably many Bertini open sets. It removes the member-choice variable without giving any conductor bound.

## A geometric marking selector

[marking-selection.md](work/marking-selection.md) repairs a dependency in the historical fibration argument.

Suppose an actual marked smooth model has a contraction \(f:Y\to B\), with \(0<\dim B<3\) and finite \(\operatorname{Bir}(Y/B)\). Near every real ample pullback \(f^*A\), the closed movable cone agrees with a rational polyhedral cone generated by **actual effective movable divisors**. The effective-cone chamber theorem of Gachet–Lin–Stenger–Wang therefore gives finitely many approaching marked ample chambers.

This avoids the disputed universal prime bound \(c_2E\ge-6\). It repairs this collar only, not the old Chern–Dickson claim for arbitrary cones in the closed pseudoeffective cone.

The finite list is a genuine geometric marking atlas. Resolve its transported base ideals, choose one common general seed hyperplane, and take the minimum of the finitely many positive discrepancy-to-multiplicity ratios. This constructs a positive coefficient and an actual member for every ordinary model admitting a marking in the collar.

A further sufficient theorem combines these collars with integer Chern minimization: if the contact directions of the reduced dual Chern forms are covered by proved finite-chamber neighborhoods, compactness and the positive pairing away from that cover bound the remaining minimizing Chern heights. This produces a finite marking atlas and actual lc members globally for such a seed. The contact-cover hypothesis is a geometric condition; it is not verified here for every seed.

## Continuation

The local singularity-construction interface is now quantitative. The next step should target the still-uncontrolled **selection of markings**.

1. Extend the actual fibration collar mechanism to faces with infinite fibrewise birational group. Relative finite model types alone do not control the absolute transverse lifts; a real reduction by selfmaps with control of that lift is needed.
2. Address reduced nonbig contact directions not lying in any known actual fibration face, particularly irrational ones. Produce a geometric neighborhood or a selfmap that strictly improves the relevant Chern height. Do not import the withdrawn universal prime estimate.
3. A proposed counterexample must provide pairwise nonisomorphic smooth models for one fixed \((Z,H)\), surviving all changes of marking. The known high-degree repeated-marking examples do not do this.
4. After fixed-seed selection, still check global coverage by bounded representatives and the separate deformation/model-realization passage. No seed-volume bound was obtained in this batch.

## Proof map and source

| Note | Role |
|---|---|
| [local-elephant.md](work/local-elephant.md) | Actual local section, exact Cartan cycle, and width-independent simple-flop bound |
| [local-refinement.md](work/local-refinement.md) | General reducible links, directed complete-local refinement, local \(R^1\) flatness, formal adjunction, and moment compatibility |
| [lc-geometry.md](work/lc-geometry.md) | Sharper explicit arbitrary-width length-one construction |
| [model-finiteness.md](work/model-finiteness.md) | Finite marked sectors, Boolean count, actual threshold maxima and cohomology budget |
| [common-hyperplane.md](work/common-hyperplane.md) | A simultaneous actual member on finite sectors and one very general seed member for all markings |
| [marking-selection.md](work/marking-selection.md) | Effective fibration collar, actual finite atlas, mixed geometric/Chern selector and remaining escape |
| [source.md](work/source.md) | Pinned intake, the four requested proofs, primary references and the retained dependency correction |

The fixed-birational-class layer has advanced. Bounded representatives across all birational classes and the original global smooth deformation-finiteness assertion remain unproved.

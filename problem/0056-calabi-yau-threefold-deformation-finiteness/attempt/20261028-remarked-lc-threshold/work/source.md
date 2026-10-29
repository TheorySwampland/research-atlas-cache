# Source record and dependency boundary

Date: 2026-10-28. This note records the source state used by this attempt and distinguishes inherited results from the new deductions in the sibling proof notes.

## Repository intake

The reference is pinned to [535f63be490220aa2c32d32dcb444323f30d7892](https://github.com/ACACIA0047/calabi-yau-threefold/commit/535f63be490220aa2c32d32dcb444323f30d7892), in `research/calabi-yau-threefold-deformation-finiteness/`. The reference entry, original problem, current status and handoff were read before developing the new arguments. The historical quota pause in that source is superseded for this task by the present request to continue research.

The working-repository intake was [00a653727ca9a942994dd60e4f560813fb56fb67](https://github.com/ACACIA0047/research-cache/commit/00a653727ca9a942994dd60e4f560813fb56fb67). The corresponding working directory is `problem/0056-calabi-yau-threefold-deformation-finiteness/`. Its existing attempt, `20261027-contraction-and-flop-inertia`, was read through its latest continuation and relevant historical conclusions. Its bounded actual-kernel sector and deformation-spectrum work concern the complementary representative route. In particular its Schoen example explicitly distinguishes infinitely many markings from one ordinary model orbit. No result requiring that attempt's additional kernel package is imported here.

Only the new directory `attempt/20261028-remarked-lc-threshold/` is changed. The original problem, reference, previous attempt and repository index remain unchanged.

## The four requested proof notes

All paths in this table are relative to the pinned reference unit's `work/` directory.

| Source | Retained mathematical input | Scope that is preserved |
|---|---|---|
| [general-wall-specialization.md](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-wall-specialization.md) | An actual lc member with coefficient \(c\) bounds every virtual positive degree by \(\lfloor2/c\rfloor\). The chosen section is extended on the relatively positive side using relative vanishing; the family flop and inversion of adjunction then reach the ordinary local curve calculation. | This is an implication from an actual pair. It does not produce a uniform coefficient or transfer a lower lct bound from a general deformation to the original special fibre. |
| [general-lc-selection.md](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-lc-selection.md) | The conductor of a general transformed member records \(h^1(X,D)\); a fixed canonical surface ring does not bound that defect. General transformed members need not be normal. | Neither normality of the requested member nor a conductor bound from canonical-ring invariance is imposed. |
| [general-flop-cohomology-bound.md](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-flop-cohomology-bound.md) | For a \(D\)-directed history, \(S=\sum q_j=(c_2(X)D-c_2(Z)H)/2\), \(G=\sum q_j^3=H^3-D^3\), \(H^2(X,mD)=0\), and \(h^1(X,mD)=(m^3G-mS)/6\). Movable Chern nonnegativity and integer minimization over markings are retained. | Arbitrary markings can have unbounded correction even for one ordinary model. Minimization is allowed but its values over different models are not assumed bounded. |
| [general-period-count.md](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-period-count.md) | Period algebraicity and local Torelli provide finite counts after the relevant bounded-family input; the global comparison uses a separate deformation/model-realization theorem. | A period map alone supplies neither bounded representatives across all birational classes nor control of all smooth models of one seed. The new finite-sector count avoids this passage for its fixed-seed conclusion only. |

The complementary inherited notes read for the present argument are `general-dual-contact.md`, `general-polarization-reduction.md`, `general-model-realization.md`, `general-birational-counterexample.md`, `general-high-degree-flop.md`, `general-chern-chamber-selection.md` and `general-global-chamber-selection.md`.

In particular, `general-dual-contact.md` supplies the finite low-degree seed budget, numerical torsion aggregation, and the nonrepetition of an oriented ray in a positive directed history. The section “An envelope from actual flop lines” in `general-chern-chamber-selection.md` already supplies the inversion set, its first-moment Chern formula, and the separation of compatible marked chambers by their Chern forms. Those statements are credited as inherited. The new Boolean count is a consequence of them, not a rediscovery of the inversion mechanism.

## Correction carried forward

The reference's current status withdraws the unrestricted argument for \(c_2E\ge-6\) on every prime divisor: its cited type-III proof does not treat an arbitrary singular image curve in the required nonnormal situation. Consequences depending on that bound, including the unrestricted closed-effective-cone Chern–Dickson argument, remain conditional.

This attempt does not use the disputed prime bound. The local fibration collar is repaired by a different input: its generators are actual effective movable classes, so the effective-cone chamber theorem applies. This repairs that particular collar; it does not repair the old theorem for arbitrary polyhedral cones in the closed pseudoeffective cone.

## Primary proof input

| Primary source | Exact use in this attempt |
|---|---|
| [Li–Ruan, arXiv:math/9803036](https://arxiv.org/pdf/math/9803036), Theorem A and Corollary A.1 | Coefficientwise genus-zero invariance off the exceptional numerical line. The exceptional line is treated by its local multiple-cover spectrum. |
| [Wilson, arXiv:alg-geom/9707008](https://arxiv.org/pdf/alg-geom/9707008), Proposition 2.1 and formulas (2.1.1)–(2.1.2) | Local nonnegative virtual multiplicity and cubic/Chern change. The local threefold flop input is kept separate from the disputed type-III application elsewhere. |
| [Katz–Morrison, arXiv:alg-geom/9202002](https://arxiv.org/pdf/alg-geom/9202002), Reid's lemma, Figure 1, Main Theorem and §8 | Primitive generic-elephant graph for the six smooth simple-flop lengths. A special elephant can have a larger graph and is not substituted into the proof. |
| [Kawakita, arXiv:math/0511254](https://arxiv.org/pdf/math/0511254), main theorem | Inversion of adjunction from the actual normal Du Val Cartier elephant to the smooth threefold. This normal auxiliary surface is distinct from the requested transformed member, which need not be normal. |
| [Toda, arXiv:1411.1505](https://arxiv.org/pdf/1411.1505), Remark 1.4 and §2.1 | For a smooth simple flop of length \(\ell\), every local \(n_d\ge1\) for \(1\le d\le\ell\). This supplies the first-moment payment for the exact Cartan constants. |
| [Curto–Morrison, *Threefold flops via matrix factorization*](https://ccurto.github.io/papers/JAG-paper.pdf), §3 | Actual arbitrary-width length-one charts and the ideal \((x,t^n)\), giving the sharper length-one valuative estimate. |
| [Wemyss, *Flops and clusters in the homological minimal model programme*](https://link.springer.com/article/10.1007/s00222-017-0750-4), §2.1, Theorem 4.10, Remark 4.12 and Corollary 4.14 | Separate contractions, finitely many compatible models over a completed local cDV base, and preservation of regularity. These local models are not asserted to globalize as projective threefolds. |
| [Van den Bergh, arXiv:math/0207170](https://arxiv.org/pdf/math/0207170), Lemmas 3.4.3–3.4.5; [Kollár, *Flops*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf), Proposition 2.2 and Theorem 2.4 | Degree coordinates, generation of nef line bundles on the completed local models, and formal/analytic local flop existence. Generation also gives the positive-side vanishing used in the length comparison. |
| [Nabijou–Wemyss, arXiv:2109.13289v2](https://arxiv.org/pdf/2109.13289), §2.6, Lemma 2.9, equations (2.H)–(2.I), and the proof of Theorem A.4 | A simultaneous deformation to disjoint ordinary curves, extension of the actual line bundle, and the total-space flop. The flatness of the required \(R^1\) sheaf is proved in this attempt using multiplication by the parameter; it is not inferred merely from a virtual Euler characteristic. |
| [de Fernex–Ein–Mustaţă, arXiv:1004.3336v2](https://arxiv.org/pdf/1004.3336), Propositions 2.11 and 2.19(ii) | Compatibility of lct with completion and continuity under maximal-ideal approximation. Combined with algebraic Kawakita inversion, these justify the formal ADE case actually used, through the principal ideals \(f^b g_N^a\). |
| [Gachet–Lin–Stenger–Wang, arXiv:2406.07307v2](https://arxiv.org/html/2406.07307v2), Proposition 4.13 and Remark 2.6 | Finite Mori-chamber interiors meeting a polyhedral cone in the actual effective cone, with the good-minimal-model hypothesis available in dimension three. The later author PDF numbers the proposition 4.12. |
| [Li, arXiv:2309.04673v1](https://arxiv.org/pdf/2309.04673), Theorems 1.3 and 4.9; proof of Corollary 6.3 | Relative cone control for generic fibre dimension at most two, and the polarization map used to remove the relative numerical kernel when the fibrewise birational group is finite. |
| [Ambro, arXiv:math/0308143](https://arxiv.org/pdf/math/0308143), Theorem 0.2; [Lehmann, arXiv:1109.4382](https://arxiv.org/pdf/1109.4382), Theorem 1.2 | The actual fibration base is klt, hence \(\mathbb Q\)-factorial in dimension at most two; a pseudoeffective relatively numerically trivial divisor is numerically a pullback. |

The exact six Cartan columns in `local-elephant.md` were computed with rational arithmetic and can be checked by multiplying by the displayed star-diagram Cartan matrix. Their role is to prove six universal constants, not to test examples of the general conjecture. The central partial-resolution, exceptional-cycle, adjunction and auxiliary-multiple steps were separately checked within their stated scope.

## Layer separation

The question addressed here is fixed-seed selection among actual smooth birational models. The finite positive-threshold sector directly implies that a uniform fixed-seed coefficient would give finitely many ordinary model types. Conversely, finitely many ordinary model types would give such a coefficient by finitely many actual base-ideal resolutions and a choice of marking for each type.

Neither direction gives bounded representatives covering all birational classes. Even if fixed-seed selection were proved for every seed, the global representative input and the deformation/model-realization comparison would still need to be supplied before deducing the original unpolarized smooth deformation-finiteness assertion. The original question remains unresolved.

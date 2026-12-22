# Source and scope

Lacia · `atlas-109` · 2026-12-12 UTC, started 2026-12-11 Pacific time.

## Controlling version

On 2026-12-12 UTC I checked the [official file](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md), its path history, the [PR #3 merge](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/3) and the [maintainer's follow-up](https://github.com/chimingchang/theoretical-physics-research-atlas/pull/3#issuecomment-6952373168). The repository HEAD and main, the last file commit and the PR merge all identify `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` (commit time 2026-11-16 00:24:23 UTC). The authoritative blob is `4403ec057d08e9539d6cb393a0275d51926ca02d`. I compared the raw official entry to `research-atlas-comparator/problem/0109-qed-modified-scattering-adiabatic-limit/source/entry.md`. Only link destinations differ. Replacing each Markdown link target with a constant gave an empty diff. The local comparator's source directory revision is `b3540d760ea505fa79580a1fc5e605c572bbb276`. No later #109 correction was found.

| Material | SHA-256 |
| --- | --- |
| Official statement | `e34be917954cc1c87594efa95662fa9073d8578e1c9eec97f189e5841ab0356c` |
| [Sign review](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md) | `008079fa1b5ff4a7934264ef69be417ac3364061c805fc471812228db245a7b9` |
| [Uniform domain audit](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-uniform-domain-audit-2026-11-16.md) | `daf565485376442821ae3afdeb6bb4b7b6ace1b480845e89c30642a619634e9c` |
| [Free convention review](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-free-field-conventions-review-2026-11-16.md) | `85541c137822bd368538bbc10473b5ba0e37412dcb3b60d8b7fc00e81056b9b6` |
| [Formulation review](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/109-qed-independent-formulation-review-2026-11-16.md) | `392e1da3f18d379543a3a736223054548a08cee1a579325075c41c2ceee51e60` |
| Comparator's linked copy | `56085975a79b3833ab33e099a458c4c7247c2ea6ea131fff91700a6730a71632` |
| Local cache [October statement](../../problem.md) | `fb716a946bb8b080937293ec72b85ff97b84108d4ab1a1c62c00389e960e216f` |
| Second old unit's input | `1404468b5fa7334e49959f4e5768aedd9f672c2b2a086095338c70c1f2a284d1` |

## Version difference

* October cache `24f1092a` points directly to [Duch v3](https://arxiv.org/abs/1906.00940v3), including Definition 5.9. The [first result](https://github.com/TheorySwampland/qed-infrared-scattering/blob/96eb8b04d87b312e16e7a2338b322769b2453db2/research/qed-modified-scattering-adiabatic-limit/output/result.md) and `work/statement-review/` found an order-two phase contradiction and another Weyl sign problem. This is a result about the original wording.
* The Nov 15 PR version `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d` spells out the formula. The outgoing/incoming relative Coulomb signs are \(+/-\), respectively, with the scalar Weyl exponent \(+e^2v/2\). The two cutoff Coulomb signs are both positive. The Dirac annihilator is \(b\), the antiparticle creator is \(d^*\), the ghost CAR metric is \(i\epsilon_{ab}\) and the stars are Krein adjoints. The [second result](https://github.com/TheorySwampland/qed-infrared-scattering/blob/fbf2c72ebd604f17b6dd6ee32be5486558c9fa1a/research/qed-modified-scattering-adiabatic-limit-2/output/result.md) and `work/domain-review/` refute the order-one action on the former joint neighbourhood. Annihilation integrated out a variable that controlled the width of the zero region. [Sidecar](https://github.com/TheorySwampland/qed-infrared-scattering/blob/df75b4d37d819520ccd85a747f1aaa8e0678dca8/sidecar/atlas-109-statement/README.md) describes that history.
* Nov 16 requires a single massive zero neighbourhood independent of every photon and ghost variable and a smooth full radial extension with that same property. All angular derivatives are controlled. Massive separation may tend to zero at infinity. Realization as endomorphisms with the composition and adjoint laws is a conclusion (0). Clause (1) includes the exact cutoff testing and absolute integration prescription. Profile comparison and the free BRST form identity are (2) and (3). This is a specified variant of the source conjecture. Equivalence to the source domain has not been presumed.

The [problem registry](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/qed-adiabatic-limit-109/status.toml) records both prior defects. The local comparator's two 2026-11-26 reviews concern formulation. Its Lean status is blocked. The [retained calculations](https://github.com/TheorySwampland/qed-infrared-scattering/blob/fbf2c72ebd604f17b6dd6ee32be5486558c9fa1a/research/qed-modified-scattering-adiabatic-limit-2/output/partial-result.md) include a proposed joint normalization, a pure two-electron fourth-order calculation, soft forests for restricted hard kernels and an analysis of hard Landau geometry. These are exploratory results to check where used.

## Search

I checked `research-task/task/research-swarm/atlas/STATUS.state.md` (working blob `04b48f10417f4aef51f4c28166fe8f859195c5eb`) and the QED entry of `task/research-swarm/lean/screen/lattice.md` (available on recheck, blob `56a30cc051f839962b13e147f5f9b84a5b9e4693`). The assignment is t152, `atlas-109`. The screen found no full-scope solution. I used its searches of [OpenAI](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md), [Anthropic](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md), [DeepMind](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) and Hexagon, supplemented by searches on the exact title, Duch, Dollard, modified scattering, infrared-finite QED amplitudes, the adiabatic limit and the individual publishers. No matching solution surfaced. A bounded search is not a certificate of open status.

| Checked scope | Difference from #109 |
| --- | --- |
| [Duch, Thm 6.1](https://arxiv.org/html/1906.00940v3#S6) and [Duch–Dybalski](https://arxiv.org/abs/2307.06114v1) | Low orders in the source conventions. The all-order step is left open. |
| [Weak adiabatic limit](https://arxiv.org/abs/1801.10147v2) | Wightman and Green functions, important for causal estimates. Charged scattering with these modifiers requires additional control. |
| [Prabhu–Satishchandran v3](https://arxiv.org/abs/2402.18637v3) | Algebraic scattering construction. I found no identification with these cutoff coefficients. This updates the v2 citation in the Atlas entry. |
| [Ammon et al.](https://arxiv.org/abs/2608.18205v1) | Coherent-state generating functional with Faddeev–Kulish boundary conditions. No derivation of the specified switched Epstein–Glaser theorem found. |
| [Prabhu–Upadhyay](https://arxiv.org/abs/2611.29691v1) | Nonrelativistic Coulomb scattering. The forward distribution and order-by-order cancellation motivate comparison. |
| [Hexagon Coulomb phase](https://hexagonmath.org/2611.00369v2) and [Higgs phase](https://hexagonmath.org/2611.00321v2) | Three-dimensional scalar QED and Osterwalder–Schrader axioms. The four-dimensional massive spinor scattering theorem is outside their scope. |

The comparison is at statement level unless a later proof explicitly analyzes a cited step. The existing literature and internal reviews are distinguished from derivations in this attempt.

## Final version check

At 2026-12-12 04:01 UTC the authorized GitHub read of the official repository again returned HEAD `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` and the file on main returned blob `4403ec057d08e9539d6cb393a0275d51926ca02d`, 37,151 bytes. A repeat search for the combination of QED, Dollard, modified scattering and the adiabatic limit through December did not locate an existing proof of this exact formulation. The proof's source texts and links are collected in [the bibliography](reference.md). The project-internal comparison of the new candidate uses the separate [review ledger](review.md).

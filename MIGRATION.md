# Migration

On 2026-12-19 the research repositories moved from the GitHub organization `ACACIA0047` to [TheorySwampland](https://github.com/TheorySwampland). Names and commits are unchanged.

Files pinned by recorded hashes, patches and raw records in this repository keep the old addresses. For a repository that TheorySwampland now holds, read `https://github.com/ACACIA0047/<name>` in them as `https://github.com/TheorySwampland/<name>`.

## Link

Files whose SHA-256 or Git blob hash is recorded elsewhere keep their original bytes, so some of their relative links no longer open:

* `problem.md` of a problem marked `verbatim` in [PROBLEM.toml](PROBLEM.toml): read its links from `research/problems/` of the Atlas at the registered commit, to which [PROBLEM.out.md](PROBLEM.out.md) links.
* `work/flow.md` and `work/periodic-block-flow.md` of `problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/`: read `../output/<name>` as `<name>` in [`20261205-periodic-block-flow/` at commit `38bcfd5`](https://github.com/TheorySwampland/research-atlas-cache/tree/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow). The local data was removed on 2026-12-23.
* The links in `work/proof.md` of `problem/0013-three-dimensional-ising-limit/attempt/20261214-ising-i-qft/` start at the root of the workspace. Read `research-atlas-cache/<path>` as `<path>` in this repository, and the others by the next rule. Its Wick rotation reference at line 1100 now points to `constructive-qft--comparator/QFTInfra/Reconstruction/WickRotation/Challenge.lean`, formerly `QFTInfra/WickRotationReconstruction/Challenge.lean` inside that repository.
* Relative links that leave this repository lead to other repositories in the same workspace. Read `<path>/Topic/<name>/`, `<path>/Lean/<name>/` or `<path>/<name>/` as `https://github.com/TheorySwampland/<name>`, if that repository is public.

## Constructive QFT

On 2026-12-29 the private repository `ACACIA0047/constructive-qft-comparator` became `ACACIA0047/constructive-qft--comparator`. In the research workspace, read `Lean/constructive-qft-comparator` as `constructive-qft--comparator` at the workspace root.

The frozen files for problem 13 keep their original links. In the renamed repository, use the following versions.

| Historical source | Commit and path |
| --- | --- |
| Scaling limit, including sections C and D | `e07f0cf` · `problem/ising-3d/scaling-limit/statement.zh.md` |
| Earlier Chinese statement | `3cb1ac6f` · `problem/ising-3d/scaling-limit/statement.zh-Hans.md` |
| Osterwalder–Schrader axioms | `847c926` · `lean/ConstructiveQFT/OsterwalderSchraderAxiom/README.md` |
| Magnetization field | `81a2b07` · `QFTModel/Ising3D/QuantumFieldTheory/Definition.lean`, line 139 |
| Wick rotation | `81a2b07` · `QFTInfra/WickRotationReconstruction/Challenge.lean`, line 21 |

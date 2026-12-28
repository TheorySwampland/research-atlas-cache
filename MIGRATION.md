# Migration

On 2026-12-19 the research repositories moved from the GitHub organization `ACACIA0047` to [TheorySwampland](https://github.com/TheorySwampland). Names and commits are unchanged.

Files pinned by recorded hashes, patches and raw records in this repository keep the old addresses. For a repository that TheorySwampland now holds, read `https://github.com/ACACIA0047/<name>` in them as `https://github.com/TheorySwampland/<name>`.

Some pinned files under `problem/0013-three-dimensional-ising-limit/` also link to paths in `constructive-qft-comparator` that were reorganized on 2026-12-14. Read them at commit `e07f0cf` for `problem/ising-3d/scaling-limit/`, and at `847c926` for `lean/ConstructiveQFT/`.

## Link

Files whose SHA-256 or Git blob hash is recorded elsewhere keep their original bytes, so some of their relative links no longer open:

* `problem.md` of a problem marked `verbatim` in [PROBLEM.toml](PROBLEM.toml): read its links from `research/problems/` of the Atlas at the registered commit, to which [PROBLEM.out.md](PROBLEM.out.md) links.
* `work/flow.md` and `work/periodic-block-flow.md` of `problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/`: read `../output/<name>` as `<name>` in [`20261205-periodic-block-flow/` at commit `38bcfd5`](https://github.com/TheorySwampland/research-atlas-cache/tree/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow). The local data was removed on 2026-12-23.
* The links in `work/proof.md` of `problem/0013-three-dimensional-ising-limit/attempt/20261214-ising-i-qft/` start at the root of the workspace. Read `research-atlas-cache/<path>` as `<path>` in this repository, and the others by the next rule. Its Wick rotation reference at line 1100 now points to `Lean/constructive-qft-comparator/QFTInfra/Reconstruction/WickRotation/Challenge.lean`, formerly `QFTInfra/WickRotationReconstruction/Challenge.lean` inside that repository.
* Relative links that leave this repository lead to other repositories in the same workspace. Read `<path>/Topic/<name>/`, `<path>/Lean/<name>/` or `<path>/<name>/` as `https://github.com/TheorySwampland/<name>`, if that repository is public.

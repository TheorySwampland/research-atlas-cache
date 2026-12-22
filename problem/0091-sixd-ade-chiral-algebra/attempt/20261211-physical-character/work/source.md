# 题面与证据

核对时间为 2026-12-12 02:42–02:48 UTC，工作机本地 2026-12-11。只对题号 91 作判断。

## 题面

* [官方固定版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/91-sixd-ade-chiral-algebra.md)　默认分支 HEAD `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，2026-11-16 00:24:23 UTC。文件提交历史查到 `5ff16bd6818b9a5ffcea50b57e4ba8f09d3f8111`，2026-10-22 15:05:05 UTC。Git blob `a43d4528c63c26bd2fa67bff00fa8f8ce763e3b8`，SHA-256 `00e99a901b78adc6c52b92045ea1d3f97a14d51021fa7969688b4f763f13d87b`。通过 GitHub contents API 按固定提交取回，逐字节 `cmp` 与[缓存](../../../problem.md)一致。
* [官方准入复核 #91](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/sixd-q-cohomology-admission-audit-2026-10-22.md#91-exact-ade-w-algebra-identification)　核对了 $k+h^\vee=-1$、根长、中心荷、实际强生成及重数。该路径的提交记录、仓内题名和勘误文件名，以及 GitHub issue 与 PR 中本题文件名、标题、`problem 91` 和 `#91` 的搜索，均未见另行改题的记录。
* 缓存登记的版本为 `9f02d640540885f540e920559bab8e689f8b3e2d`。旧单元 `input/README.md` 锁定 `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d`，comparator `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` 的 `source/entry.md` 指向 `c239c9dc470205da00724fa3d3b5600855714993`。后两份仅将相对链接展开到 fork 固定提交，数学差异为空。comparator 于 2026-11-26 的两条评审只核对形式化说明，`Blocked` 指对象定义尚缺。

目标固定在相互作用 ADE 共形原点、无缺陷无通量无质心张量的真空局域算符，取 BRvR (2.5) 的 $\widetilde Q_{\mathbf1}-S_{\mathbf3}$，除去物理零范数，保留全纯导数。须同时证明到单主量子 DS 代数的共形同构与实际半 BPS Casimir 像的强生成；允许同次数换基和低次乘积修正。半 BPS 指派已给。题面没有列为输入的事项包括全局指标公式、强生成、无额外受保护态和物理态对任一计算模型的忠实性。

## 本机旧结论

* `research-task` 在 `04c8d54a0360cb69a1a367f75580c1c4d5343076` 的 [status](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/6d-w-algebra-91/status.toml) 记 `Partial`。同目录 [review](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/6d-w-algebra-91/review.md) 只读记录至 `1bab2f9`，不含证明复核。
* 后来的 [`30f74d7` 汇总](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/output/ade-identification.md) 为**全 ADE 条件论证，尚待独立复核**。本地仓 HEAD `40394af41ee22401c38d279a604837a892f67327` 下该单元未变。按要求直接复用已完成的 OPE 比较、主代数单性、物理 PBW 下界及其余条件推导。
* [物理 PBW 定理](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/physical-pbw-theorem.md) 使余下的谱任务精确化为普通维数上界
$$
\dim_{\mathbb C} V_h \le [q^h]P_{\mathfrak g}(q),\qquad
P_{\mathfrak g}(q)=\prod_i\prod_{j\ge0}(1-q^{d_i+j})^{-1},\qquad h\in\tfrac12\mathbb Z_{\ge0}.
$$
该表述包含半整数权的消失。[原指标路线](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/exceptional-global-index.md) 要求真空、背景及超对称 Casimir 归一化在内的球面分解，且三片均为六维 UV 完备的物理 BPS 超特征标。任选五维小瞬子处方、有限阶检验或只确认 Weyl 积分均不足。另需核对局域超对称 Ward 与下降、正规张量支匹配、D 型外自同构。

## 查重

* 启动时 `research-task/task/research-swarm/atlas/STATUS.state.md` 中本题标为只补物理输入。数十秒后 `task/research-swarm/lean/screen/algebra.md` 可读，核对了该文件 Restricted Scope 及 Source Check。记录时文件 Git blob 分别为 `cdcd77dc76f08371cf2bdf350d6a814e7be4f474` 与 `27c4e7c52f7bbcb7879f0fd76a209f4f78d393b7`（查重文件当时尚未提交）。
* 复用上述查重的目录审查，另核对在线 HEAD 与其固定版一致。[OpenAI](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[Anthropic](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md)、[Google DeepMind](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md) 均未定位到覆盖本题的证明。另查 [Hexagon](https://hexagonmath.org/api/v1/works?q=chiral+algebra) 的 `chiral algebra`、`W-algebra`、`six-dimensional`、`M5-brane`、`Drinfeld-Sokolov`，及 [INSPIRE 的 BRvR 引用](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A1288726%20and%20date%20%3E%202026-07-01)。检索有覆盖范围和收录时滞。
* [BRvR v2](https://arxiv.org/abs/1404.1079v2) Conjecture 1 与 [Woolley v5](https://arxiv.org/abs/2506.08094v5) 不能作为该猜想的证明。[Okazaki v1](https://arxiv.org/abs/2612.01663v1) 从 M2 指标提出 A 型及 D 型公式。[Bullimore–Mouland 短文](https://arxiv.org/abs/2612.04211v1) 与[详文](https://arxiv.org/abs/2612.04212v1) 提出含自由张量的 M5 指标，证明提案的若干极限及单张量检验。提案等于物理指数的步骤仍有开放处，且没有覆盖全部 ADE 的实际 OPE 和物理强生成。无已核定的精确外部解答。

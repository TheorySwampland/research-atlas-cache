# 题面与来源

## 版本

2026-12-12 02:41 UTC，以 `git ls-remote --symref` 与 GitHub API 内容比对。[官方主分支](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5) 的提交时间为 2026-11-16 00:24 UTC。[英文题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/25-martin-sequence-completeness.md) 最近一次路径提交为 `2488fbb697a7dd542e85dccd35baa1ad87614cc2`，日期为 2026-10-08。其 Git blob 为 `0e0d2a50ac0a59a7bb475f70f9a31cb8a54d1cee`，7170 字节，与本仓 [problem.md](../../problem.md) 相同。[主表](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/hep-th-open-problems-significance-2026-09-28.md#problem-25) 仍列 A，Supported open。对该题名的 issue 和 PR 检索、11 月 15 日及 16 日文献状态复查和待验证清单均未发现本题更正或改列。

[比较仓](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0025-martin-sequence-completeness) 的 `source/entry.md` 与旧研究单元输入逐字节相同，引用 `CAMELLYA8000/...@c239c9dc470205da00724fa3d3b5600855714993`，相对官方只改了链接。比较仓的 `period_eq_iff_martin_sequence_eq` 采用 [Panzer–Yeats v2](https://arxiv.org/abs/2304.05299v2) 定理 1.3，把复制边标号后对全部边作无序的 $2r$ 棵生成树划分，与定义 1.1 数值一致。2026-11-26 两次 pass 均是陈述复核，Lean 仍为 `sorry`。

图为至少三个顶点的有限无向四正则多重图，每个非平凡二分至少跨四边，恰四边时有单点岸。取任意删点图 $H$、任意固定边参数为一的正实射影图表，$P$ 为互补树多项式 $\Psi_H$ 的负二次幂积分。比较两个 $P$ 的通常实数相等与所有 $r\ge 1$ 上 $M(G^{[r]})$ 的相等。无等顶点数前提。记 $m=2|V(G)|-4$，则 $[\prod x_e^r]\Psi_H^{2r}=(2r)!M(G^{[r]})/(r!)^m$，比较时必须保留规模因子。

## 本机证据

* [控制面](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/martin-sequence-25) 为 Partial。评估 `review.md` 针对 `6609d35` 和当时工作文件，明确未复核证明。
* [旧单元最终稿](https://github.com/TheorySwampland/phi4-period/blob/2796d0a6b1a2daf54a443d3acbfb8a8ffa1cb220/research/martin-sequence-completeness/output/report.md) 给出全序列恢复整个正 Mellin 族的鞍点论证、负整数插值、$P_{8,30}/P_{8,36}$ 的全指标证书及直接周期证明。反方向明示未完成。旧稿的三角乘积表明即使只取 $K_5$ 与八面体，跨规模的全称命题也要求 $\log(20\zeta(5))/\log(6\zeta(3))$ 无理。这里先按旧稿结论和论证引用，未据评估将其升为外部复核。
* [查重状态](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/atlas/STATUS.state.md) 将本题列作 field 可派发，警示不能以有限前缀代替全序列。启动时 `task/research-swarm/lean/screen/field.md` 本地未出现，当前提交中也未找到。

## 公开查重

2026-12-12 02:43 UTC 已读新落盘的 `research-task/task/research-swarm/lean/screen/field.md` 本题条目（读时工作树 blob `e8867762153ebafff1ac0eafb4f01308d8533fb7`）。其结论也是放行，未将旧稿当作完整解答。对照的公开仓 HEAD 与该筛查一致。

* [OpenAI](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 的目录及 [形式化索引](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)、[Anthropic](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、[Google DeepMind](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Combinatorics/Graph/Symanzik.lean) 未找到完整命题。后者的图多项式理论尚不涉及由单点周期得到各指标。OpenAI 与 GDM 的 GitHub 递归树结果有截断，故同时使用筛查的目录记录。Hexagon 站内 [Martin sequence](https://hexagonmath.org/search?q=Martin+sequence)、[Martin invariant](https://hexagonmath.org/search?q=Martin+invariant) 和 [Feynman periods](https://hexagonmath.org/search?q=Feynman+periods) 当时返回零项。这些检索不能排除漏检。
* [Panzer–Yeats v2](https://arxiv.org/abs/2304.05299v2) 猜想 1.10 及推论 5.20、5.22 分别是原题与已证的序列公式和递推性质。[McGill 摘要](https://www.math.mcgill.ca/bpym/events/2025AGCFI.html) 和 [Mainz 第 35 页](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf#page=35) 涉及恢复方向。即使接受完整恢复，也不够推出反向。
* 官方题面引用 [Schnetz 五扭转 v1](https://arxiv.org/abs/2505.02578v1)，已更新为 [v2](https://arxiv.org/abs/2505.02578v2)，2026-02-24。连同 [自对偶](https://doi.org/10.1007/JHEP06%282026%29127) 和 [Graphical functions by examples](https://doi.org/10.1088/1361-6471/aea4cc)，均提供局部恒等式或具体图的进展，未给出全体实周期重合的分类。
* [aiXiv 的综合标题](https://aixiv.online/problems/algebraic-independence-of-and-odd-zeta-values) 容易误读。被标为解决的条目只主张 $\zeta(5)$ 无理，未给出 $\zeta(3),\zeta(5)$ 的代数独立性。[Wei–Wei](https://arxiv.org/abs/2612.03572) 的矩表示及有条件结论也不排除上述正整数幂重合。本文不依赖这些无理性主张。

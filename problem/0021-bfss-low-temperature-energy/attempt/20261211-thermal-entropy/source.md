# BFSS #21 证据记录

## 题面核对

2026-12-12 02:39–02:44 UTC。先查 [research-task](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/bfss-21) 的 `status.toml`、`review.md` 及 [旧单元](https://github.com/TheorySwampland/bfss-matrix-model/tree/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy-2) 的入口、输入索引、原文与结果。登记仅含题名、类型、编号。10 月 26 日的 25% 是历史主观评估，评估者注明没有独立重证整条推导。

* [官方题卡](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/21-bfss-low-temperature-energy.md)所在 `main` 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，提交时间 2026-11-16 00:24:23 UTC，该路径末次改动为 `2488fbb697a7dd542e85dccd35baa1ad87614cc2`，2026-10-08 05:02:59 UTC。以 `git ls-remote`、GitHub 仓库树、文件内容和路径提交 API 互校。匿名 raw 请求返回 404，内容 API 可读。题卡 Git blob 为 `f67f52adf89fc6bb7e464e39d2b8a8c7891b49df`，SHA-256 为 `01f9b965b72cb1f2037a888a83d3bc55b9c7d3325d39fa80bab530b1c26a6ca0`。
* 本仓启动时 `74480ac7e22f0ea43e7bb7ff5936769b1eea1f59` 的[题面](../../problem.md)与官方文件逐字节相同。旧单元输入引用 `CAMELLYA8000` 副本 `a5bb99673778f7c67bf9b8126ac7dc0559afe355`，[comparator 的来源](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0021-bfss-low-temperature-energy)引用 `c239c9dc470205da00724fa3d3b5600855714993`。仅将这两份中副本指向 `research/` 的绝对文档链接恢复为 `../` 后，全文差异均为空。
* 官方 [9 月 29 日审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/a-grade-review-2026-09-29.md)和 [10 月 8 日审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/full-current-significance-review-2026-10-08.md#problem-21)对应已澄清的版本。检索官方树的勘误路径、11 月 15、16 日文献审查及 BFSS 汇总中与 #21 对应的条目、仓库 issue / PR 中题卡文件名、BFSS 与 temperature、infrared prescription，未发现更新本题的勘误。
* comparator 标注 `Drafted`、`Open`、`None`。2026-11-26 的两条 AI 通过记录审查的是命题转写，后一指纹 `6e93928ba072fb56`。[Challenge 与 Definition](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0021BfssLowTemperatureEnergy)以 $N=n+2$、$y=N^{1/3}x$ 表示全秩与耦合，原算符变为 $N^{-1/3}h_N+N^{1/3}m^2|y|^2/2$。逐级 min–max 带重数，能量和配分函数用普通收敛级数，三个极限及系数与题卡相符。挑战定理留有 `sorry`，此处没有进行 Lean 实施。

## 查重与文献

本机 `research-task/task/research-swarm/atlas/STATUS.state.md` 启动时将 #21 放行，随后标为在研。`task/research-swarm/lean/screen/spectral.md` 启动瞬间尚未出现，02:41 UTC 已读取其 #21 查重行、段落和上游来源，工作树 blob `cc87f778977d087e910c608e50d3a2b08cd8786e`。下表区分论文或目录声称的结果与本次核对的适用范围。检索未命中不构成排他证明。

| 来源 | 结论与适用范围 |
| --- | --- |
| [OpenAI 目录 270](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/overview.tex#L635) | 论文主张未形变有限秩核唯一、相对 $SU(2)$ 有无穷多正本征值。固定秩结论无法给出所需的 $N^2$ 阶热态数。[MassiveCoercivity](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/BFSS/MassiveCoercivity.lean#L28-L40) 的前三向有交叉项，质量也不同。 |
| [Anthropic](https://www.anthropic.com/research/claude-black-hole-physics)、[formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、[四维 SYM 文章](https://hexagonmath.org/2611.00175v1) | 黑洞相关弱耦合结果对象不同。核过仓库版本和文件名，未找到目标定理。 |
| Google DeepMind [PaperLib](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819)、[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec) | 版本与查重记录相同。复用查重组年度论文仓检查，另查目录、路径及网页。PaperLib 递归树响应被截断，未作全库排除。 |
| [Hexagon](https://hexagonmath.org/search?q=BFSS) | 目录查询 BFSS、D0-brane、D0 branes、matrix quantum mechanics 各显示 0 条。 |
| [Catterall–Wiseman v1](https://arxiv.org/abs/0909.4947v1)、[Kadoh–Kamata v1](https://arxiv.org/abs/1503.08499v1)、[Pateloudis 等 v2](https://arxiv.org/abs/2210.04881v2) | 对应标量处方建议、引力系数和 BMN 数值证据。 |
| [Dias–Santos v1](https://arxiv.org/abs/2510.07379v1)、[Herderschee 等 v1](https://arxiv.org/abs/2611.25022v1) | 引力局域化相及低温弦修正预测均未从题卡正则化热迹导出顺序极限。 |
| [Bajaj 等 v1](https://arxiv.org/abs/2611.14512v1)、[Sanjurjo 等 v1](https://arxiv.org/abs/2611.17325v1) | 两个 D0 的固定秩研究，不控制全秩热态数。 |

## 本机结果的证据等级

* [8.2 结果入口](https://github.com/TheorySwampland/bfss-matrix-model/blob/c45a2abd2b4a6be62133d1b745aed043fb39ada8/research/bfss-low-temperature-energy-2/output/status.md)及[热迹上界](https://github.com/TheorySwampland/bfss-matrix-model/blob/c45a2abd2b4a6be62133d1b745aed043fb39ada8/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md)报告 $Z\le e^{C_{\beta_0}N^2}m^{-9(N-1)}$，$0<m\le1,\ \beta\ge\beta_0>0$。此长证明保留原有待复核等级。凡采用处明确列为输入。
* [更早单元](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/output/status.md)的相关分块下界经其内部复核，给出顺序谱熵下界 $\gtrsim u^{3/4}$ 和压力下界 $\gtrsim\beta^{-3}$，较只用稀疏单块的 $\beta^{-6}$ 更强。单侧前向秩连续性不足以累积至任意倍秩。
* [10 月 27 日尝试](../20261027-gibbs-confinement/ATTEMPT.md)所在路径末次提交 `f6d78d1b50b038870c717a2a617c6b940d15be7b`。已有[有序计数与压力](../20261027-gibbs-confinement/work/ordered-counting-pressure.md)、[全秩桥接](../20261027-gibbs-confinement/work/all-rank-coefficient-bridge.md)、带荷筛选和上、下包络分别相等的结果。未获得两包络彼此相等。低能态数的 $9/14$ 律仍是条件输入。旧记录不充当本次独立验证。

以上核对未发现精确解答或反例。后续只把各材料中用到的具体论断带入证明。

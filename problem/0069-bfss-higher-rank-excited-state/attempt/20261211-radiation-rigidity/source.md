# 原题与查重

初查时间为 2026-12-12 02:40–02:45 UTC。工作目录日期按洛杉矶时间。范围只及 #69，外部工作按所列版本的实际陈述使用，未将目录命中或作者声明视作独立证明。

## 版本核对

* [Atlas 官方题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/69-bfss-higher-rank-excited-states.md)来自 `chimingchang/theoretical-physics-research-atlas` 的 `main`，查询时 HEAD 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，提交时间 2026-11-16 00:24:23 UTC。该文件路径的唯一修改为 [50c1be5](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/50c1be51bad9af3e672864efeec9765d2c15d13b)，2026-10-09。[官方审查记录](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/hep-th-bfss-excited-states-research-2026-10-09.md) 的 blob 为 `581bfd581576f9b55a00e8dbe5572bc8e3ae9b03`。查询上游树、说明与 issue / PR 中有关本题的项，未找到更正数学命题的勘误。
* 官方文件的 Git blob 为 `c65ff2c174c3dcef0e6596f68858f9c2366b02c6`。[本机缓存](../../problem.md) 的 Git blob 相同，另以 GitHub contents 返回值解码比对，逐字节一致，SHA-256 为 `9934e81df9e5adf0fa26c0d1587602045f71b5e4406833ac5c4c168da22b68b1`。
* [Comparator 题面](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0069-bfss-higher-rank-excited-state/source/entry.md) 引用的上游版本为 `c239c9dc470205da00724fa3d3b5600855714993`。[旧单元输入](https://github.com/ACACIA0047/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-higher-rank-excited-states/input/69-bfss-higher-rank-excited-states.md) 引用 `56822bf8fe13e9d92d914d7c75507fa7cf489705`。两者只改写了链接目标，去掉 Markdown 链接目标后的全文与缓存相同，数学差异为空。
* [Comparator 主声明](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0069BfssHigherRankExcitedState/Challenge.lean) 及共用 `Foundation/BFSS.lean` 已静态核对。量词含每个合法 frame，物理核心取规范等变的光滑紧支撑场，三个有序项系数为 $-1/2,-1/4,-1/2$，在环境 $L^2$ 乘积内取图闭包。闭的规范单态空间包含图的两分量。两条 2026-11-26 的 AI 题面复核通过，后一指纹 `d6bd76e9ffbcb453`。当前状态 `Drafted`，主定理含 `sorry`，没有执行 Lean。

## 命题

令 $H_N=h_N$ 为原题闭包，$P_N=\sigma_p(H_N)\cap(0,\infty)$。需判定

$$
\forall N\in\mathbb Z_{\ge3}\quad\forall L>0\quad
\exists E>L,\ \exists u\in D(H_N),\quad \|u\|=1,\quad H_Nu=Eu.
$$

选择下一截止值为前一能量加一便得到发散严格递增序列。否定式为存在一个这样的 $N$ 及有限 $L>0$ 使 $P_N\subset(0,L]$。这允许 $P_N$ 为空。一个固定能窗的排除、一个秩的正例、连续谱全覆盖、任意精度准模或低秩碎片的乘积都不能单独决定该式。

## 本机证据

* [任务登记和复核](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/bfss-69/review.md) 的 `status.toml` 只有名称、类型和编号。2026-10-26 复核维持当时约 30% 的主观进度，未独立重证。
* [旧单元](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/STATUS.md) 的结果按待复核研究推导处理。第 1 批给出普通旋转类型的非紧性以及 $N\ge5$ 时 superspin 与颜色共轭各扇区的连续通道。第 60 批主张在固定 $N,M$ 下，所有 $E\in[0,M]$ 本征态的 $\langle X\rangle^{1/2}$ 范数一致受控，因而含阈值总重数有限。后者若成立，原题等价于每个指定秩正点子空间无限维。第 108 批得到若干通道加权提取等估计，完整匹配仍缺失。
* [旧尝试一](../20261027-threshold-boundary/ATTEMPT.md) 给出高角动量阈值、受约束局部快模间隙与力模型估计。[旧尝试二](../20261128-embedded-channel/ATTEMPT.md) 在 `bf8c05f80cfb6ef18dab8468a131e19e17d329eb` 给出 $SU(3)$ 近井窗剔除有限维核心后的补算子无本征值，以及依赖 Qi 交换子输入的非阈值边界矩阵判据。其精确隧穿振幅、矩阵是否奇异和全部高能扇区均未判定。这里按旧稿主张列出，不假设它们已获独立验证。
* [查重总表](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/zoo/atlas/STATUS.state.md) 将 #69 标为可派发。启动后同步出现的 `research-discussion/zoo/lean/screen/spectral-b.md` 于 02:43 UTC 核对，读取时的 Git blob 为 `472561004a7173ac0cea0663a2df41f2dbf5b2bf`。其 #69 条目区分了阈值外局部有限性和含阈值有限性的本机推导，均不足以决定原题。

## 外部证据

* [OpenAI 目录第 270 组](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md#L6806-L6833) 在 `231fff3d84657fd4e36282e32c099d048bbe6b68` 有两篇相关预印本。[全秩定理](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf) 关于零能态唯一性，[正能定理](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf) 的 Theorem 1.1 关于 $SU(2)$，采用旋转扇区紧性。检查目录和原单元收录的 `adc7f12` 输入，后续若引用具体引理则单列依赖。
* [Bajaj–Lin v2](https://arxiv.org/abs/2611.14512v2) 与 [Sanjurjo–Zikopoulos v2](https://arxiv.org/abs/2611.17325v2) 讨论两体激发态及表示保护。后一文关于更高秩一般保护失效的讨论不能推出无嵌入态。
* [Qi v1](https://arxiv.org/abs/2611.31649v1) 的 Theorem 3.1 给出固定秩散射完备性，通道允许每个低秩的全部内部点谱。式 (4.20)–(4.21) 的 Mourre 估计及其应用给出阈值集外局部有限性，保留了紧余项。该结论和包含整个纯点子空间的散射分解相容。[Qi 的后续文章](https://arxiv.org/abs/2612.15944v1) 研究两体解离。以上均为论文陈述。
* 复用查重记录的 DeepMind PaperLib、Superhuman、Cogentic 等目录检索，并复查 [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88)、[Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) 的公开树路径，核对 [PaperLib 2026](https://github.com/google-deepmind/formal-papers-2026/tree/704d409a167f1834d9c4b31e8c03bba27373ed83) 版本。[Hexagon API](https://hexagonmath.org/api/v1/works?q=BFSS) 的 `q=BFSS`、`D0-brane`、`supermembrane` 均返回 0 个结果。以 BFSS、higher rank、positive eigenvalues、normalizable、point spectrum、SU(3)、finite rank scattering 等组合查网页和论文，未发现精确覆盖本题的解答。该检索有范围限制。

## 再核对

2026-12-12 08:13–08:18 UTC 再查 #69 题名、BFSS 正点谱、[OpenAI 汇总](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/overview.tex)及 Qi 的散射结论，未发现补足量词的新解。Atlas 的匿名网页与匿名 API 当次无法读取，通过本机 GitHub CLI 两项只读查询核实 `main` 仍为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`、本题文件仍为 `c65ff2c174c3dcef0e6596f68858f9c2366b02c6`，OpenAI 数学库 `main` 仍为上列 `231fff3d`。

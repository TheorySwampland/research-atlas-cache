# 来源核对

2026-12-12 04:17–04:21 UTC。此处仅记录检索证据，未命中不代表不存在未公开或异名的解答。

## 题目

* 官方 [Atlas 主分支](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5)与指定提交相同。[第 101 题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/101-ads4-boundary-f-inequality.md)的 Git blob 为 `c83c4a2ecebad06f41585bdcbd2441d2674b187d`，与缓存逐字相同。旧单元 `input/101-ads4-boundary-f-inequality.md` 的差异仅为链接重写。官方仓的 issue 与 PR 检索词 “boundary F” 未命中。
* 题设的极限次序是先在固定径向墙处去除固有长度正则，再取径向有限部分。光滑 $S^3$ 及其光滑共形代表上的相对实部 Weyl 不变。端点保留全部缝合扇区。未假定一般拓扑、锥角背景或任意开切口处均有同样的泛函极限。

## 物理文献

* [Bason 等，2512.18392v1](https://arxiv.org/abs/2512.18392)，核版本仍为 v1。一般 massive-bulk 不等式为猜想，证明在 AdS$_2$。按题名、编号、作者、订正和相关关键词检索，未见把该证明推广至题设的订正。
* [Casini、Salazar Landea、Torroba，2303.16935v2 §5.3 与 §7](https://arxiv.org/html/2303.16935v2#S7)，另核[期刊版](https://doi.org/10.1007/JHEP07(2023)004)。三维的相对熵普适项包含模能量。第 7 节将不可逆性论述推广至一般 AdS 量子场论，未给出到本题实球常数的识别。
* [2603.10117v1](https://arxiv.org/html/2603.10117v1#S4.SS3)的体流及体内球与本题固定体的边界流不同。[2603.09799v2](https://arxiv.org/abs/2603.09799)否定整条流上的某球插值单调性，不否定端点排序。[2608.02447v3 §VI.1](https://arxiv.org/html/2608.02447v3#S6.SS1)研究可精确计算的一族标量流。
* [INSPIRE 的 Bason 论文](https://inspirehep.net/literature/3094769)所列引用，以公开 API 的 `refersto:recid:3094769` 取 10 项。最近的 [2611.34705v1](https://arxiv.org/abs/2611.34705) 是 AdS$_2$ 界面。[2607.04417v2](https://arxiv.org/abs/2607.04417)涉及 Neumann 标量的一圈计算，修订更正中间的 $L^2$ 因子。[2604.15420v1](https://arxiv.org/abs/2604.15420)是长程 CFT 线上的极值和微扰结果。[2612.00938v1](https://arxiv.org/abs/2612.00938)是二维边界与缺陷的正度量。
* 新路线参考[de Sitter 不可逆性](https://arxiv.org/abs/2411.08961)与[de Sitter 谱表示](https://arxiv.org/abs/2306.00090)。前者处理 dS 自身的场论，后者须核对谱假设和接触项。两者均不能直接当作本题的缺失比较。

## 交叉检索

复用本机 `research-task/task/research-swarm/lean/{review/solved-blocked,screen/foundation,screen/upstream}.md` 的逐项筛查与先前记录，另核公开默认分支、题录或增量。

| 来源 | 本次核验 | 适用范围 |
| --- | --- | --- |
| [OpenAI](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) | HEAD 与已筛版本相同 | 未见此题的全解。 |
| [Anthropic](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) | HEAD 与已筛版本相同 | [Hawking–Page 论文](https://hexagonmath.org/2611.00175v1)关乎弱耦合热相变。 |
| [Google DeepMind](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 和 [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88) | 两个 HEAD 均未变 | 已有 Gibbs 与块矩阵引理，未覆盖场论极限。 |
| [Hexagon](https://hexagonmath.org/api/v1/works) | 遍历 34 页，去重 3335 项 | 以 AdS、反德西特全称、边界自由能、不可逆性、F 定理与论文编号宽筛后核题名。 |
| [Palomar](https://data.palomar-registry.org/api/v1/results) | 第 2520 版共 2577 项，本次筛最新一页 25 项，复用第 2515 版全筛 | 未见命中。仅为增量核对。 |

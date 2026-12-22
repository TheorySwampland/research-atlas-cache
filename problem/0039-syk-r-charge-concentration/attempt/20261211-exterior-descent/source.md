# SYK #39 的题面及证据边界

核对时间为 2026-12-12 UTC，工作端 atlas-39。下文的“报告”沿用来源所述的范围和审阅状态。Lacia 对源文件及题面作了比对，未重验前批的有限域证书。

## 权威题面

* [作者仓第 39 题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/39-syk-r-charge-concentration.md) 的默认分支头是 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16），该文件末次修改是 `2488fbb697a7dd542e85dccd35baa1ad87614cc2`（2026-10-08）。直接取该版本的原始正文与 [缓存](../../problem.md) 逐字节相等，SHA-256 为 `94647a812952bbe1b11c92790e2daf3b3196503dff1fa9ce89d8b648663fe645`，Git blob 为 `5de820b563aabd05349ef78960659ab521edf5a7`。仓树的同题路径及 errata、correction 文件名检索和作者仓同题关键词的 issue、PR 检索未见改变命题的勘误。
* 缓存登记取自 `9f02d640540885f540e920559bab8e689f8b3e2d`，旧单元 4 的输入取自 `a5bb99673778f7c67bf9b8126ac7dc0559afe355`，[比较仓](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0039-syk-r-charge-concentration) 的输入取自 `c239c9dc470205da00724fa3d3b5600855714993`。后两份输入只把相对链接定位到相应提交。原始猜想文件的 SHA-256 为 `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`，与作者题卡所记一致。
* 比较仓的 [声明](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0039SykRChargeConcentration/Challenge.lean) 采用单个非零多项式的非消失集。复仿射空间的非空开集含非空主开集，故此改写等价。两条 2026-11-26 评审通过的是声明，证明仍空缺。

给定奇数 $q\ge3$ 和 $N\ge q$，记 $E^j=\Lambda^j\mathbb C^N$，越界为零，$C\in E^q$。定义 $Z^j=\ker(C\wedge-:E^j\to E^{j+q})$，$B^j=C E^{j-q}$，$H^j=Z^j/B^j$。每对 $(q,N)$ 须有一个非空稠密 Zariski 开集，在全系数空间同时实现下式。若 $0\le a<q$ 且 $\chi_a=\sum_{j\equiv a\bmod q}(-1)^{(j-a)/q}\binom Nj\ne0$，则该剩余类在 $[0,N]$ 内离 $N/2$ 最近的唯一次数 $p_a$ 满足 $\dim H^{p_a}=|\chi_a|$，同类其余次数均为零。

## 查重

本机 [登记及复核](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/syk-39) 为 Partial。核对 research-task 中 `task/research-swarm/atlas/STATUS.state.md` 的 #39 行、`task/research-swarm/lean/review/partial-spectral.md` 的 #39 节和 `task/research-swarm/lean/screen/spectral.md` 的 #39 筛查（首次读到的 SHA-256 为 `1e1b0affb60ef1cada4e6506304462fa0d72ef5da28a5c02209cbfc8e147411c`）。本端为 atlas-39。未发现同题重复研究端。

* 论文方面，[Chang–Chen–Sia–Yang v3](https://arxiv.org/html/2412.06902v3#S1.SS1) 给有限见证转泛型的依据，其超荷混沌猜想有大维数条件。[Chryssanthacopoulos–Vegh 最新 v2](https://arxiv.org/html/2608.12160v2#A1.SS1) 于 2026-10-16 更新，晚于题卡所引 v1。附录 A.1 仍将秩公式作为猜想。[Lundqvist–Nicklasson §5](https://arxiv.org/html/1803.03563v1#S5) 的 $(q,N,p)=(11,21,5)$ 在平局的零指标剩余类，不能用来反驳 RC。[Boij–Lundqvist §5](https://arxiv.org/html/2608.22823v1#S5) 讨论两个二次生成元。
* 沿用协调筛查，并复查最新分支头。[OpenAI](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68)、[Anthropic](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、Google DeepMind 的 [Formal Papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 与 [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec) 同筛查版本。另查 OpenAI 手稿目录与形式化清单、[Hexagon](https://hexagonmath.org/search?q=SYK) 的 SYK、Sachdev、R-charge concentration、exterior algebra、odd forms、fortuity、generic principal 以及公开文献关键词。未检出原题的完整证明或反例。筛查无法排除未收录或不同题名的工作。

## 已有报告

作者合作仓的两个研究分支头与固定来源一致。[第一分支第 21 项](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md) 报告三次情形的全维数构造，依赖有限种子的相容性证书。[第二分支第 74 项](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/output/RESULT.md) 报告在 $N>3q$ 时泛型 $H^{j\le q}=0$，核心平衡张量论证有专项复核，未做全依赖独立审计。

按[本机第二单元合并表](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/output/RESULT.md#L665-L679) 避开下列已报告覆盖范围。$(7,24)$ 有独立复核，$(9,32)$ 仍待独立全审。

| $q$ | 已报告的完整 RC 维数 $N$ | 首个缺口 |
| --- | --- | --- |
| $3$ | 全部 $N\ge3$ | 无 |
| $5$ | $5$ 至 $41$ 及 $43,45,47,49,51,53,55$ | $42$ |
| $7$ | $7$ 至 $39$ 及 $41$ | $40$ |
| $9$ | $9$ 至 $33$ 及 $35,37,39,41,43$ | $34$ |
| 奇 $q\ge11$ | $q$ 至 $3q+2$ | $3q+3$ |

[缓存旧尝试](../20261029-pfaffian-borel-closure/ATTEMPT.md) 和[旧单元 4](https://github.com/TheorySwampland/syk-r-concentration/blob/a42dac06734be1d72ff0bcf7d43b5d7f0ef4a23c/research/syk-r-charge-concentration-4/output/RESULT.md) 研究特定辅助算子的核与复形转移。旧单元 4 的 2026-11-16 评估只审核记录。其原始二阶复合矩阵的部分通道单射不蕴含经过边界商与高阶修正的单射。全参数问题仍需处理一般 $p\ge q+1$，首个统一缺口为 $N=3q+3$ 的 $H^{q+1}$，该边界的首个未覆盖参数为 $(11,36)$。

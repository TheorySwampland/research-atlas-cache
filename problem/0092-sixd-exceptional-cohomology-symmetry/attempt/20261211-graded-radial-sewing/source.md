# 题面、公开来源与复用记录

核对时间为 2026-12-12 UTC，工作目录按洛杉矶本地开始日 2026-12-11 命名。检索结论只及下列公开版本与可检索描述，不作首创性声明。实际核对未找到已覆盖原题的外部解答。

## 题面

* [Atlas #92 上游](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/92-sixd-exceptional-cohomology-symmetry.md)与[镜像](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/92-sixd-exceptional-cohomology-symmetry.md) 默认分支均核到 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。05:39 UTC 复查上游未变。对[缓存题面](../../problem.md)运行 `git hash-object`，与两端同为 `9c2d169059e1b130880148bb6e93362c416ecc0d`。缓存总表所记提交较早，题面文件本身相同。公开 issue/PR 中以 `sixd`、`exceptional`、`92` 检索未发现更新本题的修订。
* [准入审计的 #92 段](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/sixd-q-cohomology-admission-audit-2026-10-22.md#L37-L51) 将目标限定为表示存在性，并给出 `Status uncertain`。核对了[初始调研](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/sixd-q-cohomology-research-2026-10-19.md)的版本及[评估规则](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/evaluation-criteria-v2-2026-09-28.md)的范围说明。
* 比对条件同时包含每一单 ADE 实际相互作用理论、无缺陷和额外自由张量、保留后裔的物理零态商、指定极小超荷与残余作用、物理宇称、原代数直和、指定正则代数嵌入、真空及逐向量光滑性。未要求例外流的 OPE 实现、所有跨块三点矩阵元、穿孔模、指标或另一种超荷的手征代数鉴定。

## 作者及版本

| 来源 | 核对与差别 |
| --- | --- |
| [Raghavendran–Williams v1](https://arxiv.org/abs/2210.07910v1) | §3.2.1 及式 (3.17) 给嵌入和超引力表示，有限五膜的局域算符模型仍为全息提议。没有把每个实际 ADE 上同调认同为该模型。 |
| [Hahner–Raghavendran–Saberi–Williams v2](https://arxiv.org/abs/2410.08176v2) | §6.4.2 给平直空间上扭曲的局域超代数。它本身不构造指定物理空间上的逐向量算符。 |
| [Saberi–Williams 作者主页](https://brianrwilliams.github.io/)和[实时 PDF](https://brianrwilliams.github.io/papers-for-website/e36.pdf) | 定理 4.10、命题 5.5 的实现针对自由张量，11 月版首页仍把一般理论的局域流作用列作猜想。更强猜想的状态不足以判定较弱的本题。 |
| [Okazaki v1](https://arxiv.org/abs/2612.01663v1)、[Bullimore–Mouland v1](https://arxiv.org/abs/2612.04211v1) | 12 月的指标公式，前者含 D 型推广，后者给单膜和若干极限的证明。没有构造所问的全 ADE 表示。 |
| [Woolley v1](https://arxiv.org/abs/2612.00104v1)、[六维超共形自举](https://arxiv.org/abs/1507.05637v1) | 相关的是受保护相关函数、应力多重态和运动学，均未给出本题的模延拓。 |
| [Kac–Rudakov II](https://arxiv.org/abs/math-ph/0012050v1) | §1、§7 的正则代数、生成元及诱导模结构为已知结果。单个抽象诱导模是否可约不能判定物理残余商的关系核是否稳定。 |
| [INSPIRE 全息论文](https://inspirehep.net/literature/2165680)、[局域代数论文](https://inspirehep.net/literature/2839009) | 以 `refersto:recid:2165680`、`refersto:recid:2839009` 核了 8 条及 11 条引用题录。包括[五膜全息研究](https://inspirehep.net/literature/2832307)、[十一维超引力](https://arxiv.org/abs/2506.02246)、[四维全纯扭曲的延拓](https://arxiv.org/abs/2509.16737)。未见同一理论族、同一物理模上的证明。 |

**同址改稿。** 以下固定版本取自 `cc9f507/PRIOR.md`，本端另外重新哈希本机早期 PDF 和实时文件。

| 日期 | 文件与 SHA-256 |
| --- | --- |
| 2026-09-02 | [79 页版本](https://raw.githubusercontent.com/brianrwilliams/brianrwilliams.github.io/0f1e4b2c391490fb1874d556ab96115af24214e0/papers-for-website/e36.pdf) · `0e783d22a92b7fc2fa12319b56b98a7885e5a1860e5533ddb62c617befa08f1a` |
| 2026-11-25 | [68 页版本](https://raw.githubusercontent.com/brianrwilliams/brianrwilliams.github.io/acdc2ed02fb4612773cf7c7aac835a5ecd274414/papers-for-website/e36.pdf) · `6cdaf072b80b65295dbf10d460c46325f00b2aaa3edf69108df73823e6d33312` |

9 月 §5.4 在 (5.43) 后的中心余循环用语和 (5.44) 态空间构造在 11 月版同节不再按原文出现。常向量场和常奇一形式的 Euler 权分别为 $-1,-1/2$，正则性不等于 Euler 权非负。本端的严格括号来自诱导模的商，未以这一句话或其删改判定量子异常。

**勘误边界。** 查了上述材料的版本记录、作者页及题名搭配 `erratum`、`corrigendum` 的检索结果，另核 [Chen 等](https://doi.org/10.1007/JHEP07(2026)025)、[Córdova 等](https://doi.org/10.1007/JHEP03(2019)163)、[Buican 等](https://doi.org/10.1007/JHEP11(2016)091)、[Drukker 等](https://doi.org/10.1007/JHEP03(2021)261) 的 INSPIRE 与 Crossref 题录关系，未见改变本证所用公式的正式勘误。具体版本变化中，[Buican 等 v4](https://arxiv.org/abs/1606.00810v4) 的记录含五维分类修订，[Pappadopulo 等 v3](https://arxiv.org/abs/1208.6449v3) 修过误差估计中的常数。这里不用该估计，也不用按字符表作短表示筛选。[Córdova 等摘要](https://arxiv.org/abs/1612.00809v1) 说明一般多重态算法的猜想性质，正文第 4–5 节已单独证明用到的低层结论。

## 公开结果目录

本端重新取各仓默认提交及下述公开目录。范围是题录、摘要、列出的形式化项目和选读的研究结果。未全量构建，也未把检索无命中当作数学证明。

| 来源 | 版本与本端核对范围 |
| --- | --- |
| OpenAI | [手稿目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)和[形式化索引](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)，`231fff3d`，376 组共 736 篇手稿。 |
| Anthropic | [formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md)，`6bb031d7`，6 个列明项目，另查 Hexagon 与官网搜索。 |
| Google DeepMind | [formal-papers](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md)与 [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md)，[公开目录](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) 24,807 项，SHA-256 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`。超共形字符命中为 [N=4 模](https://arxiv.org/abs/2301.04028v2)。 |
| [Hexagon](https://hexagonmath.org/api/v1/works) | `limit=100` 顺游标扫描 34 页，3,341 个不同标识，含题名、摘要、评论、arXiv 号、标签及链接。05:39 UTC 首页比对至 `2612.01364`，另核新增 17 项题名，合计 3,358。 |
| [Palomar](https://data.palomar-registry.org/api/v1/results) | 补查 revision 2525 的 104 页 2,581 个不同标识的公开题名和摘要，其中 1 条为简写，另核 revision 2526 新增题名。 |

检索词按来源组合，包括 `E(3|6)`、`E(3,6)`、`osp(6|2)`、`exceptional symmetry`、`holomorphic twist`、`holomorphic cohomology`、`superconformal`、`6d (2,0)`、`M5-brane`、`Schur index`、`chiral algebra` 和三项题引 arXiv 编号。对大型目录去标点筛查并人工剔除宽匹配。也查了三家机构网页和上述作者的论文。未公开、未索引或采用不同术语的作品仍可能遗漏。

## 本机论证的取舍

* [旧稿 ba5abea](https://github.com/TheorySwampland/sixd-chiral-algebra/tree/ba5abeafa97e73d44df94899c013d0d6796f4dd6/research/sixd-exceptional-cohomology-symmetry) 的 `output/report.md` 为先前肯定结论，文件对象 `f1c3d60e931c4e686c508bce08cf05a8386daafc`。`work/stress-mode-route.md` 的轮廓关系需要真正的中间态控制，单靠非负分次只限制已存在的输出。`work/stress-current-identification.md` 的自由因子化映射与物理后裔的逐场比较，以及 `work/stress-ope-closure.md` 从三点唯一性到所有物理残余荷的认同，未被本端核定为完整桥梁。此处撤去这些依赖，不宣称旧结论为假。
* 沿用同一旧单元 `work/algebra-extension.md` 中的共用负部、PBW 诱导与零态稳定问题，也沿用 `work/topology-reduction.md` 的旋转界及 Taylor 权。改进是只以单个循环模的有限维次数片作正交分解，并以一次奇元与常奇元的**数值配对**逐字长验证整个关系核。无需旧稿的 Schur 逆命题、残余短表示穷举和自由张量构造。
* [独立审阅稿 cc9f507](https://github.com/TheorySwampland/sixd-chiral-algebra/tree/cc9f50773060efcb7ea2f7845cab4495b26e9ac3/sidecar/regular-exceptional-symmetry) 的 `tex/algebra.tex` 给五维符号约定，`sphere.tex`、`ward.tex` 给下降、梯度补全通量、特殊超荷，`reconstruction.tex` 在式 (4.5) 前后给混合括号的代数计算，`taylor.tex` 给双输入截断，`PRIOR.md` 提供版本线索。正文按三点配对重证这些步骤中需要的部分。该稿 `collision.tex` 与本文[缝合复核](sewing.md)仅关涉加强结论。没有把该稿定理 1.1 的全部输入直接重命名为题设。
* 本端增加了式 (3)–(5) 的配对判据及物理应用，式 (8a)–(8c) 的总流 Casimir 选择、[仅用平移通量的补证](translation.md)、以及 [式 (S1)–(S6)](sewing.md) 的径向核极限和积分后投影。各项均有纸面论证。是否已在其他文献出现不由本次检索决定。
* 本机 `research-task/problem/6d-e-3-6-92/status.toml` 与 `review.md` 仅作历史定位。`research-task/task/research-swarm/lean/review/exceptional-update.md`、`exceptional-descent.md` 的复核版本 SHA-256 前缀分别为 `dd6f9e3e7bf9`、`d0612985b539`。后两份对本端早稿 `b24b0b93` 复核，不代表对之后增加的两次 Casimir 投影或积分后缝合给出认可。其提示的宇称正交性、紧致权格依据、PBW 满射定义域均已明写，补充文件随本次尝试交付。

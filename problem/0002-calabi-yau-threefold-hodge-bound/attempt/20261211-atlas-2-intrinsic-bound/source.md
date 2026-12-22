# 原题与查重

## 题面核对

读取日为 2026-12-12 UTC。官方 [chimingchang/theoretical-physics-research-atlas 的 #2](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/02-calabi-yau-threefold-hodge-bounds.md) 以查询时的默认分支 HEAD `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 UTC）为准。GitHub 提交与文件接口、`git ls-remote` 和本机 TopicRef 镜像相符。该文件最近修改为 [2488fbb](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/2488fbb697a7dd542e85dccd35baa1ad87614cc2)（2026-10-08 UTC）。检查文件历史、仓内修订及审计索引和针对本题的 issue 检索，未发现改变 #2 数学命题的勘误。9 月澄清显式写出全称量词之前的一个常数。

| 副本 | 版本和核对结果 |
| --- | --- |
| [本仓题面](../../problem.md) | 与官方逐字节相同，SHA-256 为 `b1ef0bd514ec116105ebda608345585e0b39d527adaebc2c0936b08883b39207`。 |
| [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0002-calabi-yau-threefold-hodge-bound) | 上游副本指向 `c239c9dc470205da00724fa3d3b5600855714993`。将该提交的 research 绝对链接还原为相对链接后逐字节一致。2026-11-26 两条 AI 审核通过的是题意翻译。`uniform_hodge_bound` 保留先 $B$ 后 $X$，用两组 Čech 张成元的总数表述维数和，证明仍为 `sorry`。 |
| [旧单元输入](https://github.com/TheorySwampland/calabi-yau-threefold/blob/c99777d0022a745a1a16983f1bd947eb0161e86a/research/calabi-yau-threefold-hodge-bounds-3/input/README.md) | 旧题上游 `56822bf8fe13e9d92d914d7c75507fa7cf489705`。同样还原链接后逐字节一致。 |

实质量词是 $\exists B\ge0\,\forall X$。无极化、次数、基本群或纤维化限制。复射影与两项结构层消失给出 $\rho(X)=b_2(X)=h^{1,1}(X)$，平凡典范和连通性给出 $b_3(X)=2+2h^{2,1}(X)$。因此分别找两个绝对上界即足够。

## 本机依据

* [登记及评估](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/cy3-2) 为 Partial。`review.md` 的 2026-10-29 和 11-02 条目区分了来源汇总与数学复核。[第三单元](https://github.com/TheorySwampland/calabi-yau-threefold/blob/c99777d0022a745a1a16983f1bd947eb0161e86a/research/calabi-yau-threefold-hodge-bounds-3/output/result.md) 的末批结果仍声明待独立复核。
* [第一单元](https://github.com/TheorySwampland/calabi-yau-threefold/blob/6c94ae85aed1347994052877bfdab9eee6f09a1c/research/calabi-yau-threefold-hodge-bounds/output/result.md) 记录单连通、$\rho>40$ 且无小收缩时有纤维化。旧稿后续在数值半丰沛性等输入下处理最小可动体积和一些特殊构造。第三单元的辅助 $M^3\le26$ 不控制 $K_TM^2$，故未界住 $\min (2M^3+K_TM^2)$。其经过特定过渡链的 Hodge 不等式仍需端点及节点关系的控制。
* [第二单元的条件中间界](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/conditional-top-form-hodge-bound.md) 依赖下列 OpenAI 秩定理，用一般变形的体积形式生成全部有理三次上同调。该条件推论已有，旧评估未接受其外部秩输入。本端不把它计为新成果。
* `research-task/task/research-swarm/atlas/STATUS.state.md` 的 #2 行从可派发更新到在研。`task/research-swarm/lean/screen/algebra.md` 启动检查时尚未出现，随后已读到 2026-12-12 版，SHA-256 `ee348950a2f964a21cd910922f4f8c3d52dc0e719be66d54f3d465e12c2f2f01`。该表与 `task/research-swarm/lean/review/partial-algebra.md`、`task/research-swarm/lean/screen/upstream.md` 的 #2 记录未标为已解决。题面审核和局部引理都不等于全题验证。交付核对时，查重表本题行为“全题候选”，指向本端首稿。三份分段报告的版本和范围见[复核记录](review.md)。

## 论文及公开证明

下列“核对”指已对照原件、版本与所引量词。除另有证明记录，不表示全文已独立复核。

* [Engel–Filipazzi–Greer–Mauri–Svaldi, 2507.00973v1](https://arxiv.org/pdf/2507.00973v1)，定义 2.1 (CY) 与推论 1.2、8.3。所需情形中的低次全纯形式消失由 Hodge 对称给出。存在到曲线或曲面的纤维化即在有界族内。把有限型族分层，在光滑射影部分用光滑适当基变换即得 Betti 界。任一光滑射影 flop 模型满足此条件也足够，光滑射影双有理 CY 的 Betti 数保持。PDF SHA-256 `f15d20626f103938e81a3af9732a3b3744b3477e71e4325ddc23ce21641ddf6c`。
* [Kai Xu, 2611.30618v1](https://arxiv.org/pdf/2611.30618v1)，2026-11-23。PDF 标题为 *Picard-rank bounds for Calabi–Yau threefolds and the Integral Anosov Conjecture*。定理 1.3 无条件给出有限个标记 nef 室且无纤维化 flop 模型时的绝对 Picard 界。定理 1.4 适用于每个非零闭可动类均大时。定理 1.1 的全局版本另需 Integral Anosov 猜想及高秩下的几何条件。有限个未标记同构类本身不足以调用 1.3。PDF SHA-256 `6f1a6eed4929be5fc8c6ba6ab61aa673b7b9474d637b39061f71d32ef7a201d8`。
* [Kanazawa, 2609.17513v3](https://arxiv.org/pdf/2609.17513v3)，2026-11-16。Atlas 仍引用 v1。v3 定理 5.10 的差值界仍含非常充沛次数，未覆盖所求和。
* [OpenAI, Uniform indices for semi-log-canonical log Calabi–Yau pairs](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026)，2026-10-05，定理 5.1 与引理 4.1。`openai/math` HEAD `231fff3d84657fd4e36282e32c099d048bbe6b68`。PDF SHA-256 `588f61707a03040f0265823b76aa32e17f238bfed772f79bdcd8f9867746a126` 与旧单元相同。论文声称控制含最高型的最小有理 Hodge 子结构，须留意其低维有理像假设。它未声称控制 $H^2$。另查 [Uniform Pluricanonical Iitaka Fibrations](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026) 第 6 节和数值半丰沛性条目。
* 核对 [OpenAI 目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 及 Lean 清单、[Anthropic](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、[Google DeepMind](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/formalization.yaml) 的公开条目。检索 Hexagon 的 [Calabi](https://hexagonmath.org/search?q=Calabi)、[Hodge numbers](https://hexagonmath.org/search?q=Hodge%20numbers)、[Picard number](https://hexagonmath.org/search?q=Picard%20number) 及 threefold，另查 arXiv 论文题名、摘要与全文。此次未定位到覆盖原题的公开解答。此为检索结果，不断言不存在。

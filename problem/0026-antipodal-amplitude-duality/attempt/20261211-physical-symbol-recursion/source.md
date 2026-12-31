# 题面与证据

## 版本

2026-12-12 02:40 UTC 核对 [chimingchang 官方主分支快照](https://github.com/chimingchang/theoretical-physics-research-atlas/tree/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5) 与本机 TopicRef 镜像，均为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。[题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/26-antipodal-amplitude-duality.md) 最近改动为 `2488fbb697a7dd542e85dccd35baa1ad87614cc2`，Git blob 为 `525731e85d22e1130078e1402ca756d716cd6e83`。直接读取官方文件与 [cache 副本](../../problem.md) 的 SHA-256 均为 `474884041acf8ed5ce9e2a667845e48d56b14136cf905335fc455d189911d8cd`。

* 题面在 [2026-09-29 审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/a-grade-review-2026-09-29.md) 后明确先取有限限制，再取最大符号。固定归一化，偶权反足运算只有反序。两个指定函数可用 MPL 表示也在待证范围。此澄清已写入本机各副本。
* [10 月 8 日复核](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/full-current-significance-review-2026-10-08.md#problem-26) 明确区分簇代数的运动学映射与积分后的系数等式。该快照的 announced-resolutions 及 #26 相关记录无新增修正。官方仓 issue 和 PR 全文检索 `antipodal`、`"Problem 26"` 均无命中。
* 旧单元输入锁定 `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d`，comparator 的 source/entry.md 锁定 `c239c9dc470205da00724fa3d3b5600855714993`，来自 CAMELLYA8000 镜像。两者与 cache 逐行差异仅为站内链接改写，数学版本相同。

## 本机复核

* research-task 的 `04c8d54a` 下 `problem/antipodal-duality-26/status.toml` 只登记名称、种类和题号。research-task 的 `task/research-swarm/atlas/STATUS.state.md` 启动时从可派发更新为在研，明确将有限阶与完整命题分列。启动时 `task/research-swarm/lean/screen/field.md` 尚未出现。
* research-atlas-comparator 的 `72201c4d` 下本题 statement.md、review.toml 与 status.toml 将形式化列为受阻。2026-11-26 复核通过了两环表格张量比较的范围说明，继而移除 TwoLoopSymbol。该比较以两端已给出的符号为输入。
* Topic/planar-n4-amplitude 旧单元 `research/antipodal-amplitude-duality` 最近一次提交为 `98a594a`。其 STATUS.md 报告未解决，未经过独立整体验证。work/qbar-dilog-factor-review.md 复核的是有限源的二重对数因子及 $\delta_{2,2}$。欧氏正则性推导依赖微扰图表示和一般点红外消去。多粒子 OPE、边界重建、微分源与割的匹配各有物理前提。有限权重的秩、候选终端约束和七环或更高阶数据均不足以作全阶输入。

## 查重更新

2026-12-12 02:43 UTC 已见 research-task 的 `task/research-swarm/lean/screen/field.md`，所读版本 SHA-256 为 `b5439619aada5ee652d8405ff297cb6373f709a160ade37157d9563bdda104b5`。本题条目标为放行，要求保持三项完整目标。下列核查覆盖该条及本次新增检索。

* [OpenAI 数学资料](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints) 的论文目录、[Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、[Google DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 及 [2026 分仓](https://github.com/google-deepmind/formal-papers-2026/tree/704d409a167f1834d9c4b31e8c03bba27373ed83) 的路径、题名及站点检索未定位到完整命题。大库递归树有截断，已分读 OpenAI 的 preprints 子树。GDM 的 [GoncharovIntegral.lean](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/MultipleZeta/GoncharovIntegral.lean#L277-L315) 给出已知多重多对数在收敛域的求导等引理，前提是已给定该函数。此处只读定理，未运行 Lean。Hexagon 的 [antipodal duality](https://hexagonmath.org/search?q=antipodal+duality)、[form factors](https://hexagonmath.org/search?q=form+factors) 和 [six-gluon](https://hexagonmath.org/search?q=six-gluon) 三次目录搜索均返回 0 项。
* [Dixon 等](https://arxiv.org/abs/2112.06243v2) 给出到七环的证据。[Dixon–Liu](https://arxiv.org/abs/2308.08199) 在八环使用了对偶边界。[He、Jing、Li 的数据说明](https://doi.org/10.5281/zenodo.22800071) 覆盖二至九环的六点 MHV 振幅符号，已通过 [DataCite 元数据](https://api.datacite.org/dois/10.5281/zenodo.22800071) 核对该范围。
* [Anthropic 的报告](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)、[Cosmic9](https://smsharma.io/cosmic-nine-loops/)、[方法说明](https://smsharma.io/cosmic-nine-loops/validation/method_and_validation.md) 和 [Zenodo 数据说明](https://zenodo.org/records/22949278) 区分了两种构造。五重余积构造双向使用对偶，既预测形状因子尾空间，又固定振幅在判别式面上的符号。另一条振幅直接自举与之比较了用于确定七重余积文件的 107053 个非零系数，其中 3401 个只作双素数比较。此为作者报告的有限阶交叉检验。本次核对范围和假设，未重新计算数据。
* [He–Liu 的簇代数映射](https://arxiv.org/abs/2609.04839v1) 给出两个边界的对应。[周期 $\bar q$ 方程](https://arxiv.org/abs/2610.30633v1) 给出候选递推及有限阶核对。[广义鱼网自对偶 v2](https://arxiv.org/abs/2610.00803v2) 于 11 月 23 日修订，目标为鱼网族。[Hsu–Huang 12 月 10 日预印本](https://arxiv.org/abs/2612.17237v1) 证明的是 NMHV 尾项簇邻接，不能指定积分后 MHV 的全部系数。
* [INSPIRE 原文引文索引](https://inspirehep.net/literature?sort=mostrecent&q=refersto%3Arecid%3A1989026) 此次返回 77 条。近期的 [七环六点 NMHV](https://arxiv.org/abs/2612.16365v1)、[非平面三点形状因子](https://arxiv.org/abs/2611.08878v1) 也未得到本题。未发现完整解答只表述上述查重范围。

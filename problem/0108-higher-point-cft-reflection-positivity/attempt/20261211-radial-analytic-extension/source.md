# Atlas #108 版本与证据

## 原题

2026-12-12 02:41 UTC 用 `git ls-remote --symref` 和 GitHub 的 commit、tree、blob、path history 接口检查 [chimingchang 官方题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/108-higher-point-cft-reflection-positivity.md)。

* `main` 当时为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，提交于 2026-11-16 UTC。本题的文件历史只返回 `9f02d640540885f540e920559bab8e689f8b3e2d`，2026-10-26 UTC。按 108、题名及勘误文件名检查版本树，按 108 和 reflection positivity 检索该仓 issue 与 PR，未发现题面勘误。
* 官方 blob `15353a00174e959352fca001797ee9808b2f1850` 和本仓 [problem.md](../../problem.md) 逐字节相同，SHA-256 为 `d0d37feefecd89bc8dbafadf15917ffae51ffd612f5a2c435c823e3d23a1b1a3`，启动时本仓 HEAD `74480ac7e22f0ea43e7bb7ff5936769b1eea1f59`。
* [Comparator 原文](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0108-higher-point-cft-reflection-positivity/source/entry.md) 和 [旧单元输入](https://github.com/TheorySwampland/euclidean-cft-axiom/blob/b323f9187bb702b390f8b5c112c6f950adf42139/research/higher-point-cft-reflection-positivity/input/108-higher-point-cft-reflection-positivity.md) 相同，SHA-256 为 `1edea116fc9fb563de31c18bae14d0f3661cdadf2be48b98bf8df4435d80d97e`。差异只在第 3、11 行的索引和审计链接改指 CAMELLYA8000 镜像 `c239c9dc470205da00724fa3d3b5600855714993`。数学内容无差异。
* 权威输入是 [Kravchuk–Qiao–Rychkov v2 §2.3](https://arxiv.org/html/2104.02090v2#S2.SS3)，伴随按 §2.2–2.3，反射导数和张量各处理一次。[§3](https://arxiv.org/html/2104.02090v2#S3) 是至多两次插入的基础。[附录 B](https://arxiv.org/html/2104.02090v2#A2) 阐明第一次截断的系数依赖使二次截断的正交性不足，讨论了更强的充分条件。原题不加入这些条件。

## 本机

* [状态](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/reflection-positivity-108/status.toml) 记 Partial。[评估](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/reflection-positivity-108/review.md) 只读至旧稿 `331565a`，明确未核验推导。
* [旧稿最终批次](https://github.com/TheorySwampland/euclidean-cft-axiom/blob/b323f9187bb702b390f8b5c112c6f950adf42139/research/higher-point-cft-reflection-positivity/README.md) 报告了分离谱场对、Gaussian 因子及四维流等受限结果。其抽象负核缺完整 CFT 数据。这里把这些视作研究材料，使用关键引理时另核条件。
* [Comparator 说明](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0108-higher-point-cft-reflection-positivity/statement.md) 区分 Main 和 SixPoint，后者只限测试词长，输入仍为全点层级。[复核](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0108-higher-point-cft-reflection-positivity/review.toml) 通过的是题意形式化，最近指纹 `0552329bf2c3bf55`，未提供证明。
* 启动时 `research-task/task/research-swarm/atlas/STATUS.state.md` 中 #108 属 field，标可派发，注明涂抹与谱分离配对的范围区别。此时 `task/research-swarm/lean/screen/field.md` 尚未落盘。`task/research-swarm/lean/review/partial-field.md` 对 #108 的建议是将点态正性传至涂抹，此步以点态正性为前提。

## 外部查重

2026-12-12 02:43 UTC 复查时 [field.md 的 #108 节](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/screen/field.md#reflection-positivity-108) 已出现，所读文件 blob `464edca1126446557bde21badb6eae4fe1724bae`，结论为放行。下列版本与该记录所用版本用只读远程 HEAD 核对一致。

* [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68)、[Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、[DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819)、[superhuman](https://github.com/google-deepmind/superhuman/tree/cec5818b73529a492d37c2cdc09e45d21dd368a0)、[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec)。题录筛选复用 field 记录，并按题名、KQR、OPE 及反射正性检索。高斯测度的[反射正性](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2308.01051/Papers/arxiv_2308_01051/GaussianReflectionPositivity.lean) 和给定 Hilbert 向量后的[核构造](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/PositiveDefinite/Aronszajn.lean) 没有从单对 OPE 得出任意乘积向量。
* Hexagon 动态题录复查 [reflection positivity](https://hexagonmath.org/search?q=reflection+positivity)、[operator product expansion](https://hexagonmath.org/search?q=operator+product+expansion)、[higher-point reflection positivity](https://hexagonmath.org/search?q=higher-point+reflection+positivity)、[Euclidean CFT](https://hexagonmath.org/search?q=Euclidean+CFT)、[Kravchuk Qiao Rychkov](https://hexagonmath.org/search?q=Kravchuk+Qiao+Rychkov)。后三组为零命中。
* 复读 [2611.07004v1](https://arxiv.org/html/2611.07004v1) 的输入，其自举把 Gram 正性作为条件，包括 Ising 相关应用。[2609.37949v2](https://arxiv.org/html/2609.37949v2) 用任意簇按能量投影的强分解，不能直接施用于 KQR 的两场假设。[2407.18222v2](https://arxiv.org/html/2407.18222v2) 的二维顶点代数和 [2312.11660v2](https://arxiv.org/html/2312.11660v2) 的共线六点自举亦未给出本题推论。

未找到覆盖原题的现成证明或反例。查重是对公开可见索引和所列版本的检索，不排除漏检。

## 后续比较

2026-12-12 05:37 UTC 进一步查到 Henriques 与 Tener 于 12 月 9 日发布的 [Integrable VOAs v1，§5.2](https://arxiv.org/html/2612.14770v1#S5.SS2)。该文以二维手征 VOA 的可积性为前提，由相切环域算子的有界性获得多项式能量界。其命题 5.9 和定理 5.10 提供了可比较的目标，未给出本题的弱公理推论。[Kac 等](https://arxiv.org/abs/2610.29878)处理共形顶点代数及其正能量模的幺正性，亦非此处的高维单对 OPE 层级。[Nagano 与 Terashima](https://arxiv.org/abs/2101.04090)讨论柱面上真空标量交换子的紫外奇性，需区分等时场的可积核与包含时间微分的等时交换子。

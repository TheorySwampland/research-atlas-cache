# 原题与查重

洛杉矶时间 2026-12-11，UTC 2026-12-12。端名 `atlas-1`。以下区分题面、文献、以往研究和本次推导。未发现覆盖全题的已有证明或反例。检索不能排除未收录结果。

## 题面核对

以 [chimingchang 官方第 1 题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/01-lin-pei-divisibility.md) 为准。启动时直接查询官方 main，得到 a722fedb9ed234a86b93970e30ffcc32a6a0c9f5，提交时间 2026-11-16 09:24:23 UTC+9。该条目 Git blob 为 6f28f2542365672cf20da177d012d2df368e78c4，SHA-256 为 e35723c1c7d5e51b760ab8023fc68f048fcca2c578babad5e9bcd3d9930cc13f，与[本题缓存](../../../problem.md)逐字节一致。官方[九月审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/a-grade-review-2026-09-29.md)、[十月评估](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/full-current-significance-review-2026-10-08.md#problem-1)、[十一月复查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/literature-status-audit-2026-11-15.md)与次日跟进未给本题另一个修正版。

* [旧研究单元](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/input/README.md)固定镜像 a5bb99673778f7c67bf9b8126ac7dc0559afe355。
* [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0001-lin-pei-divisibility/statement.md)固定镜像 c239c9dc470205da00724fa3d3b5600855714993。两份源文件将相对链接改为带提交的绝对链接，逐项还原后均与官方相同。Comparator 的 Main 草案有三次题面复核，末次指纹为 4af190c0157d75ff。其弱模表述由 CFT 型加有理与 $C_2$ 余有限推出正则性来衔接，[Abe–Buhl–Dong](https://arxiv.org/html/math/0204021) 定理 4.5、推论 5.7。题面复核没有核验原题证明。
* 与 [Lin–Pei v2，猜想 1](https://arxiv.org/html/2112.10724v2) 相比，Atlas 指定强有理的情形，明确 $n$ 为正整数，并固定真空平移。对复数域上简单、自反、有理、$C_2$ 余有限、CFT 型且只有自身一个不可约模（按同构计）的 VOA，设 $c=24n$，$Z_V=\sum_{m\ge0}(\dim V_m)q^{m-n}$。原题是
\[
\frac {24}{\gcd(24,2n)}\mid D,\qquad D=[q^0] Z_V=\dim V_n,
\]
即 $12\mid nD$。不附加幺正性、实结构、整格、指定子代数或 TMF 提升。

## 本机证据

* [登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/lin-pei-1/status.toml)和[复核](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/lin-pei-1/review.md)均保留部分结论。[首个单元](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/output/result.md)所记内部通过的结果包括全部 framed VOA、$V_1$ 有级别 1 或 2 的单因子和若干非 framed 族。任意单因子级别 $k$ 有 $24\mid kD$。对准初级的单个 Ising 向量，部分能量迹给 $3\mid D$。含 $U_{3A}$ 的适当嵌入已有 $12\mid D$。不重复逐族验证。
* [第三个单元](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/output/result.md)的算术特化、整数模型与有限精度商保留了原迹，但商的整对偶缝合尚缺。全亏格二 Fourier 系数整性有实际反例。所选二次量为 $\mathcal T_2=nD^2/12$，其普遍整性未证明。后期推导多由作者自核，不能整体标作独立通过。
* 2026-12-05 [同题记录](../../20261205-marked-isogeny-trace/ATTEMPT.md)（aaaadc042e20933ddd242fac1866bc005fe34598）证明允许多项式格包含在真实特征标整张成中。原题要的是反向包含。其[构造](../../20261205-marked-isogeny-trace/work/virtual-character.md)中的实际循环置换 orbifold 公式可复用。
* 启动时查看research-task 的 task/research-swarm/atlas/STATUS.state.md 的本题行，状态从启动核对更新为在研，端为 t149。task/research-swarm/lean/screen/algebra.md 在启动后出现，已复查其第 1 题与上游筛查，读取时 SHA-256 为 c24e596a5e5d36ce0da216312debdd8af55ae8baf2fb55ad478b6a7eba79499a。该记录放行一般情形。

## 公开结果

本次独立查询三家默认分支的提交，与筛查所用版相同。复用筛查对论文、形式化清单和适用范围的判断，并按题名和结论补查。

* [OpenAI](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 第 280 组在幺正强有理假设下构造共形网，没有给出这里的系数整除。旧单元自带的 2026-09-25 论文来自更早的 1581d4c。
* [Anthropic](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) 的形式化清单与[黑洞物理论文](https://www.anthropic.com/research/claude-black-hole-physics)未识别出适用的算术实现定理。[Google DeepMind](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md)的[相关有理性结论](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2303.12268/Papers/arxiv_2303_12268/Rationality.lean#L716-L724)依赖幺正性，结论是本题已假定的有理性。
* 使用 [Hexagon API](https://hexagonmath.org/api/v1/works?q=topological+modular+forms) 检索 Lin-Pei、holomorphic VOA、vertex operator、vertex operator algebra、topological modular forms、chiral CFT。[2611.00909v1](https://hexagonmath.org/2611.00909v1) 的三个例子中仅 $c=96$ 落入本题，TMF 相关上界仍是条件推理。
* [INSPIRE 1994087](https://inspirehep.net/literature/1994087) 当时列出 26 篇引用。检索原题、两个作者、holomorphic VOA、TMF 和 divisibility 等组合并对照引用题录。[Lin v3](https://arxiv.org/abs/2207.14076v3)处理 Monster 构造。[Yoshida v1](https://arxiv.org/abs/2609.17359v1)和[Pei v1](https://arxiv.org/abs/2610.33165v1)涉及超对称指数，不能把任意玻色 VOA 的 $D$ 当成已知满足对应整除性的指数。

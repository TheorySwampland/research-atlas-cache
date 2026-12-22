# 题面和证据

2026-12-11 美西时间开题，UTC 2026-12-12 02:40–02:45 核对。所有判定限于当时可查材料。没有对未公开结果作推断。

## 依据

* [官方题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/98-xxx-stationary-kpz-scaling.md) 取官方仓 main 的 HEAD，git ls-remote 与本机 TopicRef/theoretical-physics--problem-atlas--chimingchang 的提交均为 a722fedb9ed234a86b93970e30ffcc32a6a0c9f5（2026-11-16）。此路径最后改动为 eb4ebec9ae173e165f84626d1c5d55e6ce439015（2026-10-23）。在固定提交中查 #98 相关记录，并搜仓内公开 issue 和 PR 的标题、正文、评论中的 98 或 XXX、stationary KPZ，未发现改变题意的勘误。
* [本机题面](../../problem.md) 与官方 git 对象内容逐字节相同，SHA-256 为 fde951b00335e811a01270925465392119bc8ef0c546d1c3165a3c4a741d0173。旧单元引 4d6e859aab4cba3611afec312d6fb643a829ba1d，comparator 引 c239c9dc470205da00724fa3d3b5600855714993。两份副本在第 3、7、109 行把相对链接改为固定提交链接，数学内容无差异。
* [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0098-xxx-stationary-kpz-scaling) 的状态为 Drafted，2026-11-26 两次 pass 审查的是陈述，第二次指纹 14043d5f24238474。周期链长 n+3，每键为 $\mathrm{Swap}/2-I/4$，全空间迹除以 $2^{n+3}$。Challenge.lean 有未证目标，额外显式列出热力学极限、逐时空间绝对可和与平稳剖面的解析数据。这里以官方数学陈述为准。
* 在 $\tau$ 为自旋 $1/2$ 无限链的无穷温乘积归一迹、$\alpha_t(A)=e^{itH}Ae^{-itH}$ 为局域相互作用确定的动力学的记号下，先固定 $x,t$ 取周期环长趋于无穷，再检验 $F_x(t)=4\tau(\alpha_t(S_x^z)S_0^z)$。不用有界的全链哈密顿量，也不投影到总磁化为零的子空间。

唯一待判定的命题为存在同一个 $a>0$，使每个 $\varphi\in\mathcal S(\mathbb R;\mathbb C)$ 都有

$$
\lim_{t\to+\infty}\sum_{x\in\mathbb Z}F_x(t)\varphi(x/(a t^{2/3}))
=\int\varphi(u)\sqrt v\,f_{\rm PS}(\sqrt v\,u)\,du .
$$

按 [Prähofer–Spohn v2](https://arxiv.org/pdf/cond-mat/0212519v2) 的式 (3.27)–(3.42) 与 (1.8)，$f_{\rm PS}(y)=\tfrac14\partial_y^2\int s^2\,dF_y(s)$，$v=\int y^2 f_{\rm PS}(y)\,dy$。微观 $F_x$ 允许有符号。不能用未控的二阶矩、等时涨落、全计数统计或拟合曲线替代此式，亦不能把 $a$ 换成慢变函数。

## 本机记录

* [登记和复核](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/xxx-98) 的 status.toml 仅登记题名、类别、编号。review.md 中 11 月 2 日和 16 日的评估分别截止 7b7fd2f 和 ffb75ec，均未作独立数学复核。已读旧单元入口、交接和报告有关段落，以及 [前次尝试](../20261030-current-spectrum/ATTEMPT.md) 的状态。该尝试在旧单元中固定于 e2eebb6，现目录后续的 f6d78d1 是仓名替换。
* [旧单元](https://github.com/TheorySwampland/xxx-spin-chain/tree/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling) 最后提交 ab41c25，晚于第二次评估。其输运候选界以 $M_2(t)=\sum x^2F_x(t)$ 记为 $ct^{5/7}(\log t)^{-1/4}\le M_2(t)\le Ct^{12/7}$，在 $[T,2T]$ 取平均下界为 $cT^{8/7}(\log T)^{-1/7}$。大于 $t^{6/7}$ 的尺度冻结。引用这些结论时保留候选状态，使用的关键输入另核验。半经典方案缺物理时钟与大辅助自旋比较及所选经典流的轮廓。Sakai 方案依赖外部有限温度表示和端点识别，末批给出原一阶指数增长与跨阶抵消，固定阶绝对估计无法外推到临界极限。
* research-task 的 task/research-swarm/atlas/STATUS.state.md 登记 t14y（atlas-98）。task/research-swarm/lean/screen/lattice.md 在开题数分钟内可用，读取时 SHA-256 为 9d02d83324c3eabb87f26bd5c5d3d008352cf360c011890b6dfd77342739068e。其 XXX 条和 task/research-swarm/lean/review/partial-lattice.md 均未报告完整覆盖。

## 新文献及可复用范围

* [Kethepalli、Urilyon、De Nardis，2611.33274v1](https://arxiv.org/html/2611.33274v1) 于 2026-11-24 上线。式 (1)–(2) 研究经典多物种点粒子气体，等向点引入有效截止，又以涨落流体力学研究示踪粒子。第 5 页讨论把确定精确 Prähofer–Spohn 函数列为未完成问题。可借用处理不同快慢粒子耦合的想法，未建立量子动力学等价。此前 [2212.03696v5](https://arxiv.org/abs/2212.03696v5) 更新了题面所引 v3 的双模理论，仍基于有效动力学与矩阵乘积态计算。
* [Hexagon 2611.01358v1](https://hexagonmath.org/2611.01358v1) 研究周期 XXX Bethe 方程的交数计数，奇异根部分有条件，未处理动态形状因子求和。[2611.00983v1](https://hexagonmath.org/2611.00983v1) 证明主张针对 Brownian 驱动的单粒子 QSSEP，窗口位置 $t^{3/4}$、宽度 $t^{1/2}$，其鞅问题和 Markov 对偶需新的微观联系。站内另搜 KPZ、XXX、Heisenberg、superdiffusion。
* 对照 [OpenAI 文稿](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 及 Lean 清单、[Anthropic 清单](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) 和 [DeepMind 目录](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md)，三个提交与此次远端 HEAD 一致。OpenAI 的局域动力学可参考有限体积收敛方法，相关磁体的谱隙和静态热力学结果未识别长时全迹两点函数。DeepMind 的 [XXXBetheAnsatz](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Algebra/QuantumGroup/XXXBetheAnsatz.lean) 给出有限链作用式，[KPZSpaces](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/SpinGlassConformalKPZ/KPZSpaces.lean) 处理给定 Hastings–McLeod 解的若干性质。这里只查过题意、文稿或定义，未在本任务重新编译或认证上游 Lean。

查重结论限于检索范围。当前的实质缺口仍是指定连续时间量子链的两点函数在 $x\sim t^{2/3}$ 上的精确分布极限。

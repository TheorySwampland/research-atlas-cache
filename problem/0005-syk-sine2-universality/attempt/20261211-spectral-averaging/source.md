# 题面与复核范围

## 原题

2026-12-12 02:40 UTC 用 Git 核实 [chimingchang/theoretical-physics-research-atlas](https://github.com/chimingchang/theoretical-physics-research-atlas) 的 HEAD 指向 main，提交 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16）。[官方英文题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/05-syk-sine2-universality.md) 的 Git blob 是 `bd4be1fc0694618c1d7bd75a28d2807bbd90d047`，与 [cache](../../problem.md) 逐字节相同，SHA-256 为 `078ee26ff3a5bff6f1b87bc9f43cfdca67802f8db436844bd9150bc653fe2bbc`。

* 相对于[修订前存档 §5](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/archive/hep-th-open-problems-significance-2026-09-28-v2-before-round3.md#problem-5)，明确 $k\ge1$ 以排除未定义的 $N=2$，用固定 $N$ 的 Poisson 边界值替换仅按几乎处处等价定义的密度点值，增加最终有限正性，写明不可约表示、宇称算子、核对角值和依分布收敛的 vague 拓扑。
* 核对过 [9 月 29 日勘误表](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/a-grade-review-2026-09-29.md)、[10 月 8 日评述](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/full-current-significance-review-2026-10-08.md#problem-5) 和题内 10 月 9 日更新。11 月 [15 日审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/literature-status-audit-2026-11-15.md) 与 [16 日后续](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/literature-status-followup-2026-11-16.md) 未检出本题新改动。
* [comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0005-syk-sine2-universality) 的 source/entry.md 与[旧单元输入](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/input/05-syk-sine2-universality.md) 均固定于镜像 `c239c9d`。两者 SHA-256 同为 `68e030461d0c5ac9aff7584a6c2f57da4df8c88a1163c2c3571e6759c60f3263`。与官方仅链接写法不同，数学内容无差异。
* `central_sine_limit` 取 $k=j+1$，Jordan–Wigner 表示的偶 Hamming 重量基，零点处平均迹按正宇称维数归一。对非负连续紧支撑函数要求 Laplace 泛函收敛至正弦核的 Fredholm 展开。Sine 矩阵是单位向量的 Gram 矩阵，行列式在 $[0,1]$，故展开绝对收敛。2026-11-26 两条审查通过的是题面翻译，证明位置仍有 `sorry`。

## 量词

令 $M=\binom N4$，$D=2^{N/2-1}$，$Q_A=-\gamma_{a_1}\gamma_{a_2}\gamma_{a_3}\gamma_{a_4}$，四个指标递增。所有谱量均限于 $P=(-i)^{N/2}\prod_i\gamma_i$ 的 $+1$ 块。独立实标准高斯 $J_A$ 给出 $H=M^{-1/2}\sum_A J_A Q_A$。先取

$$
c_N=\lim_{\eta\downarrow0}\frac1{\pi D}\mathbb E\operatorname{Tr}\frac{\eta}{H^2+\eta^2 I}.
$$

在 $k\to\infty$ 时考察 $\sum_j\delta_{D c_N\lambda_j}$ 的全分布（含重数），目标核为 $\sin(\pi(x-y))/(\pi(x-y))$。题面不要求 $c_N$ 收敛到指定常数。用候选尺度代替 $c_N$ 需另证渐近等价。

## 历史结果

* [控制面](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/syk-sine2-5/status.toml) 指向[第十五批总结](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/output/RESULT.md)。[2026-11-16 评估](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/syk-sine2-5/review.md) 针对较早的 `01099a6` 及工作文件，且明言未复核证明。
* 旧稿通过可构造积分、径向平均和横截零点得到 $c_N\in(0,+\infty]$，用纯态四次期望下界在 $N=10,18$ 排除无穷。$N=26$ 已有所有四次期望均为零的态。不能沿用全体纯态梯度下界。
* [旧稿圈方程归约](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/stationary-window.md) 依赖两条尚无证明的微观协方差收缩估计及尺度匹配，转移律的多项式精度不提供这些估计。
* 启动时 research-task/task/research-swarm/atlas/STATUS.state.md 中本题为可派发，随后登记 `t14c`。02:41 UTC 查 `task/research-swarm/lean/screen/spectral.md` 未见文件或本地 Git 历史。可用的 `task/research-swarm/lean/review/partial-spectral.md` 本题段落重申旧稿边界，并指出广义 Wigner 的结果不能套用。

## 本轮查重

2026-12-12 02:47 UTC 复查，`research-task/task/research-swarm/lean/screen/spectral.md` 已补齐，读取时 Git blob `cc87f778977d087e910c608e50d3a2b08cd8786e`。第 7、25 行准许继续，所引官方提交与上文相符。本轮同时检查 arXiv 题名和摘要的 SYK 与 Sachdev 检索、微观谱统计关键词、下列资料和定理适用范围。未找到恰好解决原题的证明或反例。这一结论有检索范围限制。文献的定理陈述与版本经过核对，未独立重审其整篇证明，也未运行 Lean。

| 来源 | 可用结论与边界 |
| --- | --- |
| [Benigni–Cipolloni v3 (2026-09-14)](https://arxiv.org/html/2608.03771v3)，定理 1.4 | 正宇称块可用，固定四次给出 $\eta\ge(\log N)^\varepsilon\sqrt{\alpha_{N,4}}$ 的介观控制，其中 $\alpha_{N,4}\sim16/N$。不能取 $\eta\downarrow0$ 或直接读出 $D^{-1}$ 尺度统计。 |
| [He v1 (2026-09-28)](https://arxiv.org/html/2609.35024v1)，定理 1.1 和[自由能论文 v4](https://arxiv.org/abs/2607.18998v4) | 前者在预先固定的确定性方向上离域，也涵盖可积的二次模型。后者讨论热力学与谱边缘。 |
| [Bourgade–Huang v2 (2026-09-09)](https://arxiv.org/html/2607.07617v2#S1.Thmtheorem9)，定理 1.9 | 与旧稿所引 v1 的定理比对，增加每个参数处截断变换具有所有有限正阶矩的条件。对 $s(w)=\sum_j(\pi Dd_N\lambda_j-w)^{-1}$ 由 $\lvert s(w)\rvert\le D/\lvert\Im w\rvert$ 保证。仍须证明任意阶、两半平面紧集上一致的归一化圈方程误差。其极限强度为 $1/\pi$，最后点坐标需除以 $\pi$。 |
| [Guionnet–Huang–Wang v1 (2026-12-06)](https://arxiv.org/html/2612.10014v1)，定理 1.4 及第 5、6 节 | 固定不可复合自伴非交换多项式作用在独立 Wigner 矩阵上，允许排除有限个内部能量。用双预解式控制固定个数的观测量，继而导出微观圈方程。四次协方差算子若在 Clifford 正交基上直接展开，有 $D^2$ 个方向。 |
| OpenAI [固定度正则图](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/build/sections/01-introduction.tex#L144-L216) 与[弱 Anderson 扰动](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/01-introduction.tex#L147-L217)，`231fff3` | 论文的有限能级标记极限、保分布低秩交换和极限内增大交换数可供对照。SYK 中单独重采样一个系数差为满秩，条件高斯标记和尾控制没有直接来源。 |
| [Anthropic](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) 及 [Google DeepMind](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/RandomMatrixUniversality/BulkUniversality.lean#L75-L90) | 前者目录未见对应条目。后者的体谱定理要求 `IsAsymptoticWignerMatrix`。本题的矩阵元共享耦合，协方差秩至多 $M\ll D^2$。 |
| Hexagon [2611.01076v1](https://hexagonmath.org/2611.01076v1)、[2611.00295v1](https://hexagonmath.org/2611.00295v1) | 查询 SYK 命中质量形变及有限阶迹、JT 及 SYK 数值实验，未覆盖本题。 |

上表中的模式计数还有定量限制。以 $\tau=D^{-1}\operatorname{Tr}$ 定义矩阵内积，四次共轭平均 $\mathcal S(X)=M^{-1}\sum_A Q_AXQ_A$ 的算子 Hilbert–Schmidt 范数平方为 $D^2/M$，因为两次共轭复合的算子迹为 $|\operatorname{Tr}Q_AQ_B|^2=D^2\mathbf1_{A=B}$。故若 $\kappa$ 遍历其特征值，有 $\sum|\kappa|\ge\sum\kappa^2=D^2/M$。直接对每个模式取绝对值有指数损耗。

## 后续本地结果对齐

* 2026-12-12 05:35 UTC，按 t13y 的指引核对 t14q（atlas-63）与 t16z（paper-5）直接回传的 #5 可用数学信息。按 Owner 的边界未打开其它题目的目录。t14q 将其传播证明归于 cache 提交 `23be99a4`，报告对预先固定的算子范数至多一的标记 $A$ 有 $\mathbb E|\tau(Ae^{it\sqrt N H})|^2=O(N^{-\infty})$，时间 $t_0\le |t|\le N^{2-\epsilon}$，上确界在期望外。其长时间变量与本轮 $B=\sqrt N H$ 相同，原题 $H$ 的时间是 $\sqrt N t$，块上维数和归一化一致。该端还报告至原始宽度 $N^{-5/2+\zeta}$ 的局部律和分布函数修正。此为直接通信的陈述与证明思路，未把外部稿件列为经本端逐行核实。
* [单副本传播](escape.md) 保留通信中的高斯系数 Fourier 变换、动量观测量、四次对合多项式和双曲正切函数，把标量迹的平方直接放到 Plancherel 公式内。文中从头核算速度、嵌套交换子、带宽和指数尾，所得时间包括 $c_0 N^2$ 的固定倍数，标记迹平方为 $O(\exp(-cN^{1/4}))$。[端点局部律](endpoint.md) 用本轮的短时间弦图和二阶导数估计作衔接。较早的[双预解式证明](block.md) 独立于这条路线，并保留有标记的转移信息。

## 再次核对

2026-12-12 08:28 UTC 再查官方 HEAD，仍为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。本地 cache 与 comparator 的题面 SHA-256 仍与上表一致。查重筛选文件的 blob 仍为 `cc87f778977d087e910c608e50d3a2b08cd8786e`，登记仍为本端在研。[本地独立复核](https://github.com/ACACIA0047/research-task/blob/075a6480f6519af7b56b6c09c2260d9d6691f01e/task/research-swarm/lean/review/syk-density.md) 的文件 blob 为 `7a567689a99e46073ebb57b05603d3e43f5f54f6`。该记录已复核本轮 `c90a7bd7` 的两条 Ward 恒等式与等号论证，确认此前的固定尺寸整数核算和夹界有理数核算已有复算记录。其复核范围止于相应版本，不能用来为后来的动量传播、最窄精确介观律、全态转移或原题背书。

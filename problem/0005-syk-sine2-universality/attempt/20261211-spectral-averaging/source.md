# 题面与复核范围

## 原题

2026-12-12 02:40 UTC 用 Git 核实 [chimingchang/theoretical-physics-research-atlas](https://github.com/chimingchang/theoretical-physics-research-atlas) 的 HEAD 指向 main，提交 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16）。[官方英文题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/05-syk-sine2-universality.md) 的 Git blob 是 `bd4be1fc0694618c1d7bd75a28d2807bbd90d047`，与 [cache](../../problem.md) 逐字节相同，SHA-256 为 `078ee26ff3a5bff6f1b87bc9f43cfdca67802f8db436844bd9150bc653fe2bbc`。

* 相对于[修订前存档 §5](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/archive/hep-th-open-problems-significance-2026-09-28-v2-before-round3.md#problem-5)，明确 $k\ge1$ 以排除未定义的 $N=2$，用固定 $N$ 的 Poisson 边界值替换仅按几乎处处等价定义的密度点值，增加最终有限正性，写明不可约表示、宇称算子、核对角值和依分布收敛的 vague 拓扑。
* 核对过 [9 月 29 日勘误表](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/a-grade-review-2026-09-29.md)、[10 月 8 日评述](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/full-current-significance-review-2026-10-08.md#problem-5) 和题内 10 月 9 日更新。11 月 [15 日审查](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/literature-status-audit-2026-11-15.md) 与 [16 日后续](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/literature-status-followup-2026-11-16.md) 未检出本题新改动。
* [comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0005-syk-sine2-universality) 的 source/entry.md 与[旧单元输入](https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/input/05-syk-sine2-universality.md) 均固定于镜像 `c239c9d`。两者 SHA-256 同为 `68e030461d0c5ac9aff7584a6c2f57da4df8c88a1163c2c3571e6759c60f3263`。与官方仅链接写法不同，数学内容无差异。
* `central_sine_limit` 取 $k=j+1$，Jordan–Wigner 表示的偶 Hamming 重量基，零点处平均迹按正宇称维数归一。对非负连续紧支撑函数要求 Laplace 泛函收敛至正弦核的 Fredholm 展开。Sine 矩阵是单位向量的 Gram 矩阵，行列式在 $[0,1]$，故展开绝对收敛。2026-11-26 两条审查通过的是题面翻译，证明位置仍有 `sorry`。

## 量词

令 $M=\binom N4$，$D=2^{N/2-1}$，$Q_A=-\gamma_{a_1}\gamma_{a_2}\gamma_{a_3}\gamma_{a_4}$，四个指标递增。所有谱量均限于 $P=(-i)^{N/2}\prod_i\gamma_i$ 的 $+1$ 块。独立实标准高斯 $J_A$ 给出 $H=M^{-1/2}\sum_A J_A Q_A$。先取

$$
c_N=\lim_{\eta\downarrow0}\frac1{\pi D}\mathbb E\operatorname{Tr}\frac{\eta}{H^2+\eta^2 I}.
$$

在 $k\to\infty$ 时考察 $\sum_j\delta_{D c_N\lambda_j}$ 的全分布（含重数），目标核为 $\sin(\pi(x-y))/(\pi(x-y))$。题面不要求 $c_N$ 收敛到指定常数。用候选尺度代替 $c_N$ 需另证渐近等价。

## 历史结果

* [控制面](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/syk-sine2-5/status.toml) 指向[第十五批总结](https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/output/RESULT.md)。[2026-11-16 评估](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/syk-sine2-5/review.md) 针对较早的 `01099a6` 及工作文件，且明言未复核证明。
* 旧稿通过可构造积分、径向平均和横截零点得到 $c_N\in(0,+\infty]$，用纯态四次期望下界在 $N=10,18$ 排除无穷。$N=26$ 已有所有四次期望均为零的态。不能沿用全体纯态梯度下界。
* [旧稿圈方程归约](https://github.com/ACACIA0047/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/stationary-window.md) 依赖两条尚无证明的微观协方差收缩估计及尺度匹配，转移律的多项式精度不提供这些估计。
* 启动时 research-discussion/zoo/atlas/STATUS.state.md 中本题为可派发，随后登记 `t14c`。02:41 UTC 查 `zoo/lean/screen/spectral.md` 未见文件或本地 Git 历史。可用的 `zoo/lean/review/partial-spectral.md` 本题段落重申旧稿边界，并指出广义 Wigner 的结果不能套用。

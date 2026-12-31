# 出处与查重

## 题面版本

2026-12-12 02:40–02:44 UTC 启动核对。以 [chimingchang 官方条目](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/64-ising-energy-diffusion.md) 为准。`git ls-remote` 和 GitHub API 对应的 `main` 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 00:24:23 UTC），文件历史最新一项为 `910426d7740b4e0619e1a30ddbe3ef35f5fa4212`（2026-10-09）。核对了官方 blob、文件历史、根 README 中的本题和勘误标记、文件树中勘误类名称及公开 issue/PR 的本题关键词，未发现本题勘误。

* [本机缓存](../../problem.md) 与官方 blob `e6085a655fb1db216ea55c6828f8fba2e1a5e180` 字节相同。SHA-256 为 `12c43d56b6b733f3d67880fa71bbc76bd6d629ba57413e79893bd615693da264`。
* [旧输入](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/input/64-ising-energy-diffusion.md) 和 [comparator 原文](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0064-ising-energy-diffusion/source/entry.md) 的 SHA-256 同为 `2f1aaf0b1fa77d94f523764434015a482f161305b4fb80f3b01ceba2b84eab93`。与官方的差异仅为两行中的四个相对链接展开到 CAMELLYA8000 的 `c239c9dc470205da00724fa3d3b5600855714993`，数学内容一致。
* [Comparator 说明](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0064-ising-energy-diffusion/statement.md) 和 [Lean 声明](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/ResearchAtlas/Atlas0064IsingEnergyDiffusion/Challenge.lean) 明写存在 $C,S,D$。在开盒 $[-n,n]$ 中保留两端的场、去除越界键，逐点取归一迹关联的热力学极限，再取空间和与扩散极限。有限程动力学的局域范数收敛及有限时空尾界给出与原题的等价性。2026-11-26 两条声明复核为 pass，末条指纹 `857938e6657ad7ad`。声明仍为 Drafted，证明处有 `sorry`。

## 本机记录

* [登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/ising-diffusion-64/status.toml) 只有题名、类型和编号。[旧评估](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/ising-diffusion-64/review.md) 看了 `2c4b1c4` 及部分工作稿，明确未复核证明。它指出有限参数界不能解决长时问题。
* [旧单元最终报告](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/output/report.md) 晚于该次评估所指快照。核对 [谱归约](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/memory-kernel.md) 中的连续性方程、Schur 补及对称谱测度紧性后，沿用下节的入口。有限支撑计算、文献综述与其它长稿未逐一独立复核。
* 启动时 `research-task/task/research-swarm/atlas/STATUS.state.md` 的 #64 行指向闭链双标度缺口。已核对 `task/research-swarm/lean/review/partial-lattice.md` 的 Ising Diffusion 节。`task/research-swarm/lean/screen/lattice.md` 在首次检查后出现，02:43 UTC 已读其 #64 节和检索范围（当时 Git blob `56a30cc051f839962b13e147f5f9b84a5b9e4693`）。没有找到同题全解主张。

## 可复用结论

取内积对第二变量线性，平移在动量空间为 $e^{ik}$，$L_k=[H,\cdot]_k$。对称密度 $e=e_0$，$j=j_0$，
$$
j_x=g(Y_x Z_{x+1}-Z_{x-1}Y_x),\qquad
iL_ke=(1-e^{ik})j,\qquad
s(k)=\|e\|_k^2=1+(g^2+h^2)\cos^2(k/2).
$$
有 $\langle e,j\rangle_k=0$，$\|j\|_k^2=2g^2$，$s(0)=\chi=3.77812025$。令 $Q$ 压去 $e$，$K_k=QL_kQ|_{e^\perp}$。对 $\lambda>0$，
$$
M(k,\lambda)=\frac{\langle j,(\lambda-iK_k)^{-1}j\rangle_k}{s(k)},\qquad
\int_0^\infty e^{-\lambda t}\frac{S(k,t)}{s(k)}\,dt
=\frac{1}{\lambda+4\sin^2(k/2)M(k,\lambda)}.
$$
反射与迹给出时间偶性，能量的归一化时间谱是对称概率测度。因此所有 $z>0$ 的 $M(k,k^2z)\to D\in(0,\infty)$ 等价于原题。正向用频率除以 $k^2$ 后的概率测度收敛到尺度 $D$ 的 Cauchy 分布，逆向用有界收敛。守恒已给出 $\kappa=0$。

用零动量的不变投影 $P_0$ 表示，扩散必须有 $P_0 j=0$。旧稿的 Euler 尺度速度方差为 $\|P_0j\|^2/\chi$，有限参数证书报告 $\|P_0j\|^2/\|j\|^2\le0.26536701638274324$。端点可观测性和附加耗散下的界均不能直接控制原链的 $k^2z$ 窗口。这里未把零动量的 Abel 极限、二阶矩增长、无附加局部守恒量、无流原子或有限窗口界当作充分条件。

## 上游范围

本次对官方及作者目录按描述、模型名、参数和输运量检索，并利用上述本机筛查。以下为有范围的查重，不能证明所有公开文献中都不存在解答。

* [OpenAI 目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 与 [Lean 清单](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)。同仓的 [铁磁交换热力学极限](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/Heisenberg/ThermodynamicDynamics.lean) 可供局域极限构造参考。
* [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) 的说明和文件目录未见同题。Google DeepMind 的 [Lieb–Robinson 模块](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/SpinChain/LiebRobinson.lean) 可用于有限时间传播界。OpenAI 和 DeepMind 的整树 API 有截断，另查具体清单或模块，两者的 HEAD 均与本机筛查所锁版本一致。
* Hexagon 站内 [energy diffusion](https://hexagonmath.org/search?q=energy+diffusion)、[tilted-field](https://hexagonmath.org/search?q=tilted-field) 在本次查询均为 0 项。[2612.00535v2](https://hexagonmath.org/2612.00535v2) 讨论无挫折自旋环谱隙。
* [Žnidarič](https://arxiv.org/html/2505.15521v3) §III.4.2 有同参数数值，[Yi-Thomas 等](https://arxiv.org/abs/2310.06886v2) 是算法比较，[Zanoci–Swingle](https://arxiv.org/abs/2012.11601) 使用开系统。[Ampelogiannis–Doyon](https://arxiv.org/abs/2501.07749v3) 的耗散链下界和 [Chalker–Hahn](https://arxiv.org/abs/2510.02198v3) 的随机大局域维数弱耦合研究与目标有不同的动力学假设。
* [Chiba](https://arxiv.org/abs/2307.16703) 排除指定范围内非平凡的有限支撑守恒量。该结论本身未排除涨落 Hilbert 空间中的无限平方可和尾。针对 mixed-field Ising、quasilocal charge、Hamiltonian diffusion、energy current 与 hydrodynamic limit 的补查未找到本题的严格联合极限或反例。


## 再核

2026-12-12 05:30 UTC 再查官方 HEAD 仍为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，本题 blob 仍为 `e6085a655fb1db216ea55c6828f8fba2e1a5e180`。本机筛查仍列 #64 为在研。[Cao 的正路径计数](https://arxiv.org/pdf/2012.06544#page=4) 处理倾斜 Ising 链的高频矩增长，其对单个 Pauli 字的正性不能直接用于反射奇的电流差，也不控制零频窗口。[Anand 等的张量计算](https://arxiv.org/abs/2610.40776v1) 给高温输运预测，未提供本题的解析联合极限。继续按原题研究。

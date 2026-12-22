# 题面和查重

核对时间为 2026-12-12 02:40–02:44 UTC，启动日期按洛杉矶本地时间为 2026-12-11。查重是有范围的检索，未发现精确解答不等于证明文献中没有解答。

## 版本

* [Atlas 官方条目](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/63-syk-strong-subsystem-eth.md)所据的 main HEAD 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 00:24:23 UTC）。用远端 HEAD、GitHub tree 与内容 API、本机同提交的 TopicRef 镜像交叉核对。该文件的最后修改是 `910426d7740b4e0619e1a30ddbe3ef35f5fa4212`，Git blob 为 `534f458011827cab9c7d2b3d2f72915dc552a344`。官方总表本题一行仍为 Supported open。官方文件历史、树中勘误条目及仓内 issue/PR 检索（SYK 与 ETH，或 63）未发现针对本题的更正。
* [本仓只读题面](../../problem.md)与官方原文逐字节相同，SHA-256 为 `b4ef87b16afeccfd0aaf1b87e9416b50f747cb8b6a2e22c9fed84141aaebccb2`。[旧单元输入](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/input/63-syk-strong-subsystem-eth.md)与 [comparator 的 source/entry.md](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0063-syk-strong-subsystem-eth/source/entry.md)一致，所引旧版为 c239c9dc470205da00724fa3d3b5600855714993。差异只有三处相对链接改成固定版本链接。
* [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0063-syk-strong-subsystem-eth) 的 2026-11-26 两项 AI 复核均针对题面。Lacia 对读了声明、定义和共用 SYK 定义。Lean 取 $j=k-1$，在 $n\le m$ 处补值 $2$，不影响固定 $m$ 的极限。声明留有 `sorry`。没有在此次尝试中运行或修改 Lean。

## 数学目标

设 $N=8k+2,\ n=N/2,\ M=\binom N4$。使用题面次序的 Jordan–Wigner Majorana 算符。记 $\Gamma_S=i^{|S|(|S|-1)/2}\prod_{a\in S}^{\uparrow}\gamma_a$，于是

$$
 H=M^{-1/2}\sum_{|I|=4}J_I\Gamma_I,\qquad
 J_I\ \text{独立且服从}\ \mathcal N(0,1),\qquad P=Z^{\otimes n}.
$$

对固定 $m\ge 1$ 和 $n>m$，在所有满足 $P\psi=\psi$、$\|\psi\|=1$、$H\psi=E\psi$、$E\in[-1,1]$ 的向量上取 $\|\operatorname{Tr}_{m+1,\ldots,n}|\psi\rangle\langle\psi|-2^{-m}I\|_1$ 的上确界 $\Delta_{N,m}$，空带记 $2$。包括简并空间的相干叠加。对每个 $\varepsilon>0$，须证明 $\Pr(\Delta_{N,m}>\varepsilon)\to0$ 或严格否证。

## 本机记录

* [登记与评估](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/syk-eth-63) 的 status.toml 只登记问题。review.md 评估至 03024d7 和并入 c4f9598 的部分工作，自述未独立复核证明。其批评是指数个精确本征态仍未受控，固定阶平均量无法弥合此缺口。
* [旧单元截至 411fd04](https://github.com/TheorySwampland/syk-r-concentration/tree/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth) 的最新入口为 output/report.md 和 work/continuation.md。output/handoff.md 只记较早暂停。旧稿自报单模上界严格小于 $1/\sqrt 2$，仍为正常数，还给出了有限时间近似本征态的阻碍。对这些分支未作独立认证，本次证明不默认它们成立。
* 已核对 [work/selected-subsystem-eth.md](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/selected-subsystem-eth.md) 中的条件球面步骤。固定其余 $s-1$ 个正交方向后，最后方向上的期望值是长度至多一的向量与 $N-s+1$ 维均匀单位向量的内积。长度界来自一组两两反对易的 Hermitian 对合。以球面偶矩估计矩母函数，再用局部 Clifford 展开和并集界，得到 $2K_m k_N \exp[-(N-2m+1)\varepsilon^2/(2K_m)]$，其中 $K_m=2^{2m-1}-1$，$k_N$ 为旋转不变选态族的大小上限。此处空选集取零。取全带并集时指数代价为 $N(\log 2)/2+O(1)$，小 $\varepsilon$ 下无效。
* 已读 research-task 的 task/research-swarm/atlas/STATUS.state.md 中 #63 的放行与 t14q 分派记录、task/research-swarm/lean/review/partial-spectral.md 的 #63 评估和 2026-12-12 的 task/research-swarm/lean/screen/spectral.md（启动后落盘，读取版本 SHA-256 为 `1e1b0affb60ef1cada4e6506304462fa0d72ef5da28a5c02209cbfc8e147411c`）。这些记录没有给出全带结论。

## 外部检索

本轮重查以下仓的远端 HEAD，均与分组查重所用版本一致。复用其目录筛查，另外检索了 SYK、Sachdev–Ye–Kitaev、strong subsystem ETH、Majorana、eigenvectors、eigenstate thermalization、central-band 和 Atlas 标题。区分论文陈述、形式化范围和本题的证明。

* [OpenAI 手稿目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/overview.tex)和[形式化目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)未定位到本命题。[Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) 的 ETH 指指数时间假设。
* [Google DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 与 [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec) 未定位到完整解答。[Hamiltonians.lean](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.07956/Papers/arxiv_2309_07956/Hamiltonians.lean#L420-L467) 使用守粒子数的复费米子模型。单个球面内积的集中界适用于上述选态步骤。
* [Hexagon 2611.01076v1](https://hexagonmath.org/2611.01076v1) 研究含二次项的质量形变和占据记忆。[Hexagon 2611.00295v1](https://hexagonmath.org/2611.00295v1) 的 SYK 部分是谱统计的数值检验。
* [Benigni–Cipolloni v3](https://arxiv.org/abs/2608.03771v3) 的中观局部律及 [He v1](https://arxiv.org/abs/2609.35024v1) 的确定方向去局域化没有给出秩为维数固定比例的局部投影权重。[Cai–Zhan–Zlokapa v2](https://arxiv.org/abs/2610.05953v2) 更新了旧单元的 v1，研究 Gibbs 采样器。[Saha v1](https://arxiv.org/abs/2611.40470v1) 数值检验全 ETH 的圈矩。[Tsuji v1](https://arxiv.org/abs/2611.22391v1) 的强 ETH 证明适用于 Singer 循环 Clifford 电路。这些范围均不蕴含 #63。

## 补充检索

2026-12-12 03:10 UTC 复查了静态 SYK 的严格动力学、随机费米高斯态和随机矩阵本征向量文献。[Ma–Li–Deng](https://arxiv.org/abs/2611.20958) 给出热扰乱时间的下界。[Turkeshi–Sierant–Tarabunga](https://arxiv.org/abs/2609.15739) 给出随机费米高斯态分阶系数的分布，可对照本次真空下界。[Lami](https://arxiv.org/abs/2611.05479) 研究随机高斯态的测量概率，[Negari 等](https://arxiv.org/abs/2610.01860) 研究费米高斯态的近似和协方差约束。没有从这些结果得到原题的全带结论。本次角度估计的上界允许任意输入态。

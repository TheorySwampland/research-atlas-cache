# 题面与复核

## 固定版本

2026-12-12 02:41 UTC 读取 [chimingchang 主仓 #99](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/99-hull-strominger-global-uniqueness.md)。主分支 HEAD 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 UTC），该文件历史只见 [2026-10-22 UTC 提交](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/eb4ebec9ae173e165f84626d1c5d55e6ce439015)。[主表 #99](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/hep-th-open-problems-significance-2026-09-28.md#problem-99)仍列 Supported open。检查了仓库目录中的勘误文件名、该题文件的历史、说明和主表中有关本题的记录，并以 Strominger、Aeppli、99 筛查官方 issues 和 PR，未见适用于本题的勘误。

* 官方文件 blob `247ee20a00c3216fbd89ad6063e3f40d509cb9a0`，与[本机题面](../../problem.md)的 SHA-256 均为 `3ac56ddcbd45655d916d0c7433066e652b072d10c714058b574b9ca28b290fbc`。
* 逐行差分仅见页首第 3、7 行中的相对链接改为固定提交的绝对链接。Comparator 的 [source/entry.md](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/problem/0099-hull-strominger-global-uniqueness/source/entry.md) 指向 CAMELLYA8000 镜像 `c239c9dc470205da00724fa3d3b5600855714993`，旧单元 [input](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/input/README.md) 指向 `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d`。数学内容无差异。
* [Comparator 复核](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/problem/0099-hull-strominger-global-uniqueness/review.toml)（2026-11-26 两项 pass）核对了题意、量词、Chern 曲率、符号和背景算子。[形式化状态](https://github.com/ACACIA0047/research-atlas-comparator/blob/main/problem/0099-hull-strominger-global-uniqueness/status.toml)为 Blocked。复核对象没有包含原题证明。

## 范围

令 \(D=(X,J,\Omega,\kappa,E,s,\omega_0,h_0)\) 如原题，\(A=i\partial\bar\partial\)，\(a=\alpha'>0\)。两曲率都取未知度量的 Chern 曲率，\(R\) 无 HYM 约束。所有解都要满足

\[
d(\|\Omega\|_\omega\omega^2)=0,\quad
F_h\wedge\omega^2=0,\quad
A\omega=a(\operatorname{Tr}R_\omega^2-\operatorname{Tr}F_h^2),
\quad |s|_{\det h}=1,\quad [\omega-B_0A\omega]_A=[\omega_0]_A.
\]

最后一式只在已用反常方程后写成此形，保留固定的背景算子。由 \(AB_0=1\) 在实恰当的 \((2,2)\) 形式上成立、\(B_0\) 的像垂直于 \(\ker A\)，以及 Kähler 背景上的 Aeppli 调和理论，该条件等价于 \(H_{\omega_0}\omega=\omega_0\)。这也可直接用调和 \((2,2)\) 形式配对验证。轨道群保持 \(\Omega,\omega_0,s,h_0\)。否证要求同一 \(D\) 及 \(a_j\downarrow 0\)，每一 \(a_j\) 有至少两个不同轨道（使用局部存在）。

## 旧结果

[任务登记](https://github.com/ACACIA0047/research-task/blob/main/problem/hull-strominger-99/status.toml)与[旧单元总结](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/STATUS.md)（该单元末次提交 `40e91567579efe7f94cd92fe01f39ab50d7dee23`）均标未决。旧单元声明没有独立复核。以下只复用适用范围内的推导。

* [有界集唯一性](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/local-boundary.md)用扭率能量、零耦合刚性、HYM 相对度量的最大值原理及局部逆算子。阈值依赖统一正下界与 \(C^{2,\beta}\) 界。该依赖正是原题不提供的条件。
* [环面覆盖](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/torus-covering.md)把一例非平坦环面解变为固定数据反例序列。旧单元的受限族排除与失败的离散搜索没有排除一般的非平坦解。
* [K3 乘积约化](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/elliptic-k3.md)与[局部管形构造](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/curved-fixed-source-tube.md)尚缺同一几何源在紧流形上的整体匹配。

## 查重记录

启动时[总表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/atlas/STATUS.state.md)中本题属 algebra 组，可派发。2026-12-12 02:41 UTC 分组文件 `task/research-swarm/lean/screen/algebra.md` 尚未落盘。

### 补核

02:43 UTC 已能读取[分组记录中 #99 的 Release 说明](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/screen/algebra.md)（读取时文件 SHA-256 为 `c24e596a5e5d36ce0da216312debdd8af55ae8baf2fb55ad478b6a7eba79499a`），结论和主表一致。另作以下限定检索，均未见完全覆盖。目录、关键词和引用数据库都有漏收可能。

* 核对 [OpenAI math 目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、README 和 overview.tex，按 Strominger、Aeppli、heterotic、Fu–Yau 筛查，未发现相应题名或摘要。[已识别 Chern 连接材料](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Geometry/PrescribedRicci/ChernConnection.lean)按分组复核限于 Kähler 背景。GitHub 全树接口对该仓返回截断，未用它作完整性证据。
* [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)的清单与树路径均无对应条目。确认 [Google DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 版本，筛查[开放目录](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json)共 24,807 项标题，Strominger、Aeppli、heterotic 只命中异质弦 Gepner 模型。
* [Hexagon 接口](https://hexagonmath.org/api/v1/works?q=Strominger&limit=100)中 Strominger、Aeppli、heterotic 分别返回 0、1、1 项。后两项分别为 `2611.00851v2` 和 `2610.00446v1`，主题是复六球及 Dwork 五次三维簇上的振动模式，不涉及本题全局唯一性。
* [Wu, arXiv:2607.15804v1](https://arxiv.org/abs/2607.15804) 的作者源码和版本页核对到 v1。Remark 1.3 和 第 6 节第 1 项明留唯一性，第 4 节 的隐函数定理给出局部支。[INSPIRE](https://inspirehep.net/literature/3181533)当时记录为零引用。对 2026-07-17 后 INSPIRE 全文含 Hull-Strominger 的记录及网络关键词作补查。[Suan, arXiv:2610.15009](https://arxiv.org/abs/2610.15009)的结论是带小性条件的耦合流延拓，不能由此推出所有静态解均在同一邻域。
* [Collins–Picard–Yau](https://arxiv.org/abs/2211.03784) 给规定平衡类的构造和椭圆区的光滑性。[García-Fernández 等, Proposition 4.11](https://arxiv.org/abs/1803.01873v3) 需要解额外路径方程，[Theorem 6.20](https://arxiv.org/abs/2004.11399v4) 是带条件的无穷小结果，均另需类与连接的比较。[Futaki 障碍](https://doi.org/10.1515/crelle-2025-0008)使用指定平衡类及额外切丛瞬子方程。上述差异均影响应用。
